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


def month_coordinates(start_date, project_month):
    absolute_month = (
        start_date.year * 12
        + (start_date.month - 1)
        + (project_month - 1)
    )

    year = absolute_month // 12
    month = absolute_month % 12 + 1

    return year, month


def start_month_date(start_date, project_month):
    year, month = month_coordinates(
        start_date,
        project_month,
    )

    return date(year, month, 1)


def delivery_month_date(start_date, project_month):
    year, month = month_coordinates(
        start_date,
        project_month,
    )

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

    expected_end = delivery_month_date(
        start_date,
        duration,
    )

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
  $startMonthField: String!,
  $deliveryMonthField: String!,
  $plannedStartField: String!,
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

          itemKindValue: fieldValueByName(
            name: $itemKindField
          ) {
            ... on ProjectV2ItemFieldSingleSelectValue {
              name
            }
          }

          startMonthValue: fieldValueByName(
            name: $startMonthField
          ) {
            ... on ProjectV2ItemFieldNumberValue {
              number
            }
          }

          deliveryMonthValue: fieldValueByName(
            name: $deliveryMonthField
          ) {
            ... on ProjectV2ItemFieldNumberValue {
              number
            }
          }

          plannedStartValue: fieldValueByName(
            name: $plannedStartField
          ) {
            ... on ProjectV2ItemFieldDateValue {
              date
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


CLEAR_FIELD_MUTATION = """
mutation(
  $projectId: ID!,
  $itemId: ID!,
  $fieldId: ID!
) {
  clearProjectV2ItemFieldValue(
    input: {
      projectId: $projectId
      itemId: $itemId
      fieldId: $fieldId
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
    fields_config = github["fields"]

    after = None

    result = {
        "id": None,
        "title": None,
        "fields": {},
        "items": [],
    }

    while True:
        data = graphql(
            PROJECT_QUERY,
            {
                "organization": github["organization"],
                "projectNumber": int(
                    github["project_number"]
                ),
                "after": after,
                "itemKindField": fields_config[
                    "item_kind"
                ],
                "startMonthField": fields_config[
                    "start_month"
                ],
                "deliveryMonthField": fields_config[
                    "delivery_month"
                ],
                "plannedStartField": fields_config[
                    "planned_start"
                ],
                "plannedTargetField": fields_config[
                    "planned_target"
                ],
            },
        )

        organization = data.get("organization")

        if organization is None:
            raise RuntimeError(
                "Cannot access organization."
            )

        project = organization.get("projectV2")

        if project is None:
            raise RuntimeError(
                "Cannot access configured GitHub Project."
            )

        if result["id"] is None:
            result["id"] = project["id"]
            result["title"] = project["title"]

            for field in project["fields"]["nodes"]:
                field_id = field.get("id")
                field_name = field.get("name")

                if field_id and field_name:
                    result["fields"][field_name] = {
                        "id": field_id,
                        "type": field["__typename"],
                    }

        result["items"].extend(
            project["items"]["nodes"]
        )

        page_info = project["items"]["pageInfo"]

        if not page_info["hasNextPage"]:
            break

        after = page_info["endCursor"]

    return result


def optional_integer_field(data, field_name):
    if not data:
        return None

    value = data.get("number")

    if value is None:
        return None

    number = float(value)

    if not number.is_integer():
        raise RuntimeError(
            f"{field_name} must be an integer, "
            f"received {value}."
        )

    return int(number)


def get_products(project, config, duration):
    required_kind = config["sync"][
        "product_item_kind"
    ]

    products = {}

    for item in project["items"]:
        content = item.get("content")

        if not content:
            continue

        kind_data = item.get("itemKindValue")
        kind = (
            kind_data.get("name")
            if kind_data
            else None
        )

        if kind != required_kind:
            continue

        title = content.get("title") or ""
        match = PRODUCT_CODE_RE.match(title)

        if not match:
            raise RuntimeError(
                "An item marked as Product does not "
                f"start with a CxPx code: {title}"
            )

        code = match.group(1)

        start_month = optional_integer_field(
            item.get("startMonthValue"),
            f"{code} Start month",
        )

        delivery_month = optional_integer_field(
            item.get("deliveryMonthValue"),
            f"{code} Delivery month",
        )

        if delivery_month is None:
            raise RuntimeError(
                f"{code} has no Delivery month."
            )

        if not 1 <= delivery_month <= duration:
            raise RuntimeError(
                f"{code} Delivery month "
                f"{delivery_month} is outside "
                f"1-{duration}."
            )

        if start_month is not None:
            if not 1 <= start_month <= duration:
                raise RuntimeError(
                    f"{code} Start month "
                    f"{start_month} is outside "
                    f"1-{duration}."
                )

            if start_month > delivery_month:
                raise RuntimeError(
                    f"{code} Start month "
                    f"({start_month}) cannot be later "
                    f"than Delivery month "
                    f"({delivery_month})."
                )

        planned_start_data = item.get(
            "plannedStartValue"
        )

        planned_target_data = item.get(
            "plannedTargetValue"
        )

        products[code] = {
            "item_id": item["id"],
            "title": title,
            "start_month": start_month,
            "delivery_month": delivery_month,
            "current_start": (
                planned_start_data.get("date")
                if planned_start_data
                else None
            ),
            "current_target": (
                planned_target_data.get("date")
                if planned_target_data
                else None
            ),
        }

    expected = int(
        config["sync"]["expected_product_count"]
    )

    if len(products) != expected:
        raise RuntimeError(
            f"Expected {expected} products, "
            f"but found {len(products)}."
        )

    return products


def update_date(
    project_id,
    item_id,
    field_id,
    value,
):
    graphql(
        UPDATE_DATE_MUTATION,
        {
            "projectId": project_id,
            "itemId": item_id,
            "fieldId": field_id,
            "date": value,
        },
    )


def clear_field(
    project_id,
    item_id,
    field_id,
):
    graphql(
        CLEAR_FIELD_MUTATION,
        {
            "projectId": project_id,
            "itemId": item_id,
            "fieldId": field_id,
        },
    )


def natural_code_key(code):
    match = re.fullmatch(
        r"C(\d+)P(\d+)",
        code,
    )

    return (
        int(match.group(1)),
        int(match.group(2)),
    )


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: python scripts/sync_roadmap.py "
            "project/roadmap.yml",
            file=sys.stderr,
        )
        return 2

    config = load_config(sys.argv[1])

    start_date, duration = validate_project_dates(
        config
    )

    project = get_project(config)

    fields = config["github"]["fields"]

    planned_start_field = project["fields"].get(
        fields["planned_start"]
    )

    planned_target_field = project["fields"].get(
        fields["planned_target"]
    )

    if not planned_start_field:
        raise RuntimeError(
            f"Project field "
            f"'{fields['planned_start']}' not found."
        )

    if not planned_target_field:
        raise RuntimeError(
            f"Project field "
            f"'{fields['planned_target']}' not found."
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

    actions = []

    for code in sorted(
        products,
        key=natural_code_key,
    ):
        product = products[code]

        target = delivery_month_date(
            start_date,
            product["delivery_month"],
        ).isoformat()

        if product["start_month"] is not None:
            planned_start = start_month_date(
                start_date,
                product["start_month"],
            ).isoformat()
        else:
            planned_start = None

        start_status = "OK"
        target_status = "OK"

        if planned_start is None:
            if product["current_start"] is not None:
                start_status = "CLEAR"
                actions.append(
                    {
                        "type": "clear_start",
                        "code": code,
                        "item_id": product["item_id"],
                    }
                )
        elif product["current_start"] != planned_start:
            start_status = "UPDATE"
            actions.append(
                {
                    "type": "update_start",
                    "code": code,
                    "item_id": product["item_id"],
                    "date": planned_start,
                }
            )

        if product["current_target"] != target:
            target_status = "UPDATE"
            actions.append(
                {
                    "type": "update_target",
                    "code": code,
                    "item_id": product["item_id"],
                    "date": target,
                }
            )

        print(
            f"{code:5} "
            f"start_month="
            f"{str(product['start_month'] or '-'):>2} "
            f"planned_start="
            f"{str(planned_start or '-'):10} "
            f"[{start_status}]  "
            f"delivery_month="
            f"{product['delivery_month']:2} "
            f"planned_target={target} "
            f"[{target_status}]"
        )

    print()
    print(
        f"{len(actions)} field change(s) required."
    )

    if dry_run:
        print(
            "DRY RUN: no Project fields were modified."
        )
        return 0

    if not actions:
        print("Nothing to update.")
        return 0

    print()

    for action in actions:
        if action["type"] == "update_start":
            update_date(
                project["id"],
                action["item_id"],
                planned_start_field["id"],
                action["date"],
            )

            print(
                f"Updated {action['code']} "
                f"Planned start → {action['date']}"
            )

        elif action["type"] == "clear_start":
            clear_field(
                project["id"],
                action["item_id"],
                planned_start_field["id"],
            )

            print(
                f"Cleared {action['code']} "
                "Planned start"
            )

        elif action["type"] == "update_target":
            update_date(
                project["id"],
                action["item_id"],
                planned_target_field["id"],
                action["date"],
            )

            print(
                f"Updated {action['code']} "
                f"Planned target → {action['date']}"
            )

    print()
    print("Roadmap synchronization completed.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
