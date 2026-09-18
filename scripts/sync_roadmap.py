#!/usr/bin/env python3

import calendar
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

import yaml


GRAPHQL_URL = "https://api.github.com/graphql"
PRODUCT_CODE_RE = re.compile(r"^(C\d+P\d+)\b")


def graphql(query, variables=None):
    token = os.environ.get("GH_TOKEN")

    if not token:
        raise RuntimeError("GH_TOKEN is not configured.")

    payload = json.dumps(
        {
            "query": query,
            "variables": variables or {},
        }
    ).encode("utf-8")

    request = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "infotp-roadmap-sync",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request) as response:
            result = json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8")

        raise RuntimeError(
            f"GitHub API request failed: HTTP {error.code}\n{body}"
        ) from error

    if result.get("errors"):
        raise RuntimeError(
            "GitHub GraphQL error:\n"
            + json.dumps(result["errors"], indent=2)
        )

    return result["data"]


def load_config(path):
    with Path(path).open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def parse_date(value):
    return date.fromisoformat(str(value))


def delivery_date(start_date, delivery_month):
    """
    Month 1 is the calendar month containing the project start date.

    Example:
        start = 2026-09-01
        delivery_month = 3
        result = 2026-11-30
    """

    absolute_month = (
        start_date.year * 12
        + (start_date.month - 1)
        + (delivery_month - 1)
    )

    year = absolute_month // 12
    month = absolute_month % 12 + 1

    last_day = calendar.monthrange(year, month)[1]

    return date(year, month, last_day)


def validate_project_dates(config):
    project = config["project"]

    start_date = parse_date(project["start_date"])
    end_date = parse_date(project["end_date"])
    duration = int(project["duration_months"])

    if start_date.day != 1:
        raise ValueError(
            "project.start_date must be the first day of a month."
        )

    expected_end = delivery_date(start_date, duration)

    if expected_end != end_date:
        raise ValueError(
            "Project configuration is inconsistent: "
            f"{duration} months starting at {start_date} "
            f"ends at {expected_end}, not {end_date}."
        )

    return start_date, duration


PROJECT_QUERY = """
query(
  $organization: String!,
  $projectNumber: Int!,
  $after: String,
  $itemKindField: String!,
  $deliveryMonthField: String!,
  $plannedTargetField: String!
) {
  organization(login: $organization) {
    projectV2(number: $projectNumber) {
      id
      title

      fields(first: 100) {
        nodes {
          __typename

          ... on ProjectV2Field {
            id
            name
            dataType
          }

          ... on ProjectV2SingleSelectField {
            id
            name
          }

          ... on ProjectV2IterationField {
            id
            name
          }
        }
      }

      items(first: 100, after: $after) {
        nodes {
          id

          content {
            __typename

            ... on Issue {
              title
              number

              repository {
                nameWithOwner
              }
            }

            ... on DraftIssue {
              title
            }
          }

          itemKindValue: fieldValueByName(name: $itemKindField) {
            ... on ProjectV2ItemFieldSingleSelectValue {
              name
            }
          }

          deliveryMonthValue: fieldValueByName(
            name: $deliveryMonthField
          ) {
            ... on ProjectV2ItemFieldNumberValue {
              number
            }
          }

          plannedTargetValue: fieldValueByName(
            name: $plannedTargetField
          ) {
            ... on ProjectV2ItemFieldDateValue {
              date
            }
          }
        }

        pageInfo {
          hasNextPage
          endCursor
        }
      }
    }
  }
}
"""


UPDATE_DATE_MUTATION = """
mutation(
  $projectId: ID!,
  $itemId: ID!,
  $fieldId: ID!,
  $date: Date!
) {
  updateProjectV2ItemFieldValue(
    input: {
      projectId: $projectId
      itemId: $itemId
      fieldId: $fieldId
      value: {
        date: $date
      }
    }
  ) {
    projectV2Item {
      id
    }
  }
}
"""


def get_project(config):
    github = config["github"]

    organization = github["organization"]
    project_number = int(github["project_number"])

    fields_config = github["fields"]

    after = None

    result_project = {
        "id": None,
        "title": None,
        "fields": {},
        "items": [],
    }

    while True:
        data = graphql(
            PROJECT_QUERY,
            {
                "organization": organization,
                "projectNumber": project_number,
                "after": after,
                "itemKindField": fields_config["item_kind"],
                "deliveryMonthField": fields_config["delivery_month"],
                "plannedTargetField": fields_config["planned_target"],
            },
        )

        organization_data = data.get("organization")

        if organization_data is None:
            raise RuntimeError(
                f"Cannot access organization '{organization}'."
            )

        project = organization_data.get("projectV2")

        if project is None:
            raise RuntimeError(
                f"Cannot access Project #{project_number}."
            )

        if result_project["id"] is None:
            result_project["id"] = project["id"]
            result_project["title"] = project["title"]

            for field in project["fields"]["nodes"]:
                field_id = field.get("id")
                field_name = field.get("name")

                if field_id and field_name:
                    result_project["fields"][field_name] = {
                        "id": field_id,
                        "type": field["__typename"],
                    }

        result_project["items"].extend(
            project["items"]["nodes"]
        )

        page_info = project["items"]["pageInfo"]

        if not page_info["hasNextPage"]:
            break

        after = page_info["endCursor"]

    return result_project


def get_products(project, config, duration):
    required_kind = config["sync"]["product_item_kind"]

    products = {}

    for item in project["items"]:
        content = item.get("content")

        if not content:
            continue

        item_kind_data = item.get("itemKindValue")
        item_kind = (
            item_kind_data.get("name")
            if item_kind_data
            else None
        )

        if item_kind != required_kind:
            continue

        title = content.get("title") or ""

        match = PRODUCT_CODE_RE.match(title)

        if not match:
            raise RuntimeError(
                "A Project item marked as Product does not begin "
                f"with a CxPx code: '{title}'"
            )

        code = match.group(1)

        if code in products:
            raise RuntimeError(
                f"Duplicate product code found: {code}"
            )

        delivery_data = item.get("deliveryMonthValue")

        if not delivery_data:
            raise RuntimeError(
                f"{code} has no Delivery month."
            )

        raw_month = delivery_data.get("number")

        if raw_month is None:
            raise RuntimeError(
                f"{code} has no Delivery month."
            )

        month_float = float(raw_month)

        if not month_float.is_integer():
            raise RuntimeError(
                f"{code} has a non-integer Delivery month: "
                f"{raw_month}"
            )

        month = int(month_float)

        if month < 1 or month > duration:
            raise RuntimeError(
                f"{code} has Delivery month {month}, "
                f"outside the project duration 1-{duration}."
            )

        current_target_data = item.get(
            "plannedTargetValue"
        )

        current_target = (
            current_target_data.get("date")
            if current_target_data
            else None
        )

        products[code] = {
            "item_id": item["id"],
            "title": title,
            "delivery_month": month,
            "current_target": current_target,
        }

    expected_count = int(
        config["sync"]["expected_product_count"]
    )

    if len(products) != expected_count:
        raise RuntimeError(
            f"Expected {expected_count} products, "
            f"but found {len(products)}."
        )

    return products


def update_target_date(
    project_id,
    item_id,
    field_id,
    target_date,
):
    graphql(
        UPDATE_DATE_MUTATION,
        {
            "projectId": project_id,
            "itemId": item_id,
            "fieldId": field_id,
            "date": target_date,
        },
    )


def natural_code_key(code):
    match = re.fullmatch(r"C(\d+)P(\d+)", code)

    if not match:
        return (999, 999)

    return (
        int(match.group(1)),
        int(match.group(2)),
    )


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: "
            "python scripts/sync_roadmap.py "
            "project/roadmap.yml",
            file=sys.stderr,
        )

        return 2

    config = load_config(sys.argv[1])

    start_date, duration = validate_project_dates(
        config
    )

    project = get_project(config)

    planned_target_field_name = (
        config["github"]["fields"]["planned_target"]
    )

    planned_target_field = project["fields"].get(
        planned_target_field_name
    )

    if not planned_target_field:
        raise RuntimeError(
            f"Project field '{planned_target_field_name}' "
            "was not found."
        )

    products = get_products(
        project,
        config,
        duration,
    )

    dry_run = os.environ.get(
        "DRY_RUN",
        "false",
    ).lower() in {
        "1",
        "true",
        "yes",
    }

    print()
    print(f"Project: {project['title']}")
    print(f"Start date: {start_date}")
    print(f"Duration: {duration} months")
    print()
    print("Products read directly from GitHub Project:")
    print()

    changes = []

    for code in sorted(
        products,
        key=natural_code_key,
    ):
        product = products[code]

        target = delivery_date(
            start_date,
            product["delivery_month"],
        ).isoformat()

        current = product["current_target"]

        status = (
            "OK"
            if current == target
            else "UPDATE"
        )

        print(
            f"{code:5} "
            f"month={product['delivery_month']:2} "
            f"target={target} "
            f"current={current or '-':10} "
            f"{status}"
        )

        if current != target:
            changes.append(
                {
                    "code": code,
                    "item_id": product["item_id"],
                    "target": target,
                }
            )

    print()
    print(
        f"{len(changes)} product(s) require an update."
    )

    if dry_run:
        print(
            "DRY RUN: no Project fields were modified."
        )
        return 0

    if not changes:
        print("Nothing to update.")
        return 0

    print()
    print("Updating Planned target...")

    for change in changes:
        update_target_date(
            project["id"],
            change["item_id"],
            planned_target_field["id"],
            change["target"],
        )

        print(
            f"Updated {change['code']} "
            f"→ {change['target']}"
        )

    print()
    print(
        f"Successfully updated "
        f"{len(changes)} product(s)."
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
