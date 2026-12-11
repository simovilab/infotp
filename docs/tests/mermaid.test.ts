import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { test } from 'node:test'
import { render } from 'pele'

test('renders the documentation Mermaid flowchart with Pele', async () => {
  const markdown = await readFile(new URL('../content/2.desarrollo/5.nomenclatura.md', import.meta.url), 'utf8')
  const source = markdown.match(/^```mermaid\s*\n([\s\S]*?)^```/m)?.[1]
  assert.ok(source, 'The documentation should contain a Mermaid diagram')

  const result = render(source)
  assert.equal(result.type, 'flowchart')
  assert.match(result.svg, /<svg\b[^>]*class="pele pele-flowchart"/)
  assert.match(result.svg, /class="pele-edge"/)
})
