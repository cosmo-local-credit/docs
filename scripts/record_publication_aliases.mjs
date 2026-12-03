import assert from 'node:assert/strict'
import { readFileSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { headingData } from './heading_data.mjs'

// Run before promotion. Heading text can change in a reviewed new edition;
// preserve published bookmarks only when section order/levels still agree.
const root = resolve(import.meta.dirname, '..')
const workspace = resolve(process.argv[2])
const report = JSON.parse(readFileSync(resolve(workspace, 'final-review.json')))
assert.equal(report.status, 'review-complete')
const path = resolve(root, 'docs/i18n/heading-aliases.json')
const registry = JSON.parse(readFileSync(path))
let changed = 0
for (const [route, source] of Object.entries(report.sources)) {
  const before = headingData(readFileSync(resolve(root, 'docs/pages', report.locale, source), 'utf8'))
  const after = headingData(readFileSync(resolve(workspace, 'pages', source), 'utf8'))
  assert.deepEqual(before.map(h => h.level), after.map(h => h.level), `${route}: section changes require an explicit reviewed bookmark mapping`)
  const key = `/${report.locale}${route}`
  const aliases = registry[key] ?? {}
  for (let i = 0; i < before.length; i++) {
    const old = before[i].slug, current = after[i].slug
    if (old === current) continue
    const inherited = aliases[old] ?? []
    delete aliases[old]
    const additions = [old, ...inherited].filter(id => !after.some(h => h.slug === id))
    if (additions.length) aliases[current] = [...new Set([...(aliases[current] ?? []), ...additions])]
    changed++
  }
  if (Object.keys(aliases).length) registry[key] = aliases
}
writeFileSync(path, JSON.stringify(registry, null, 2) + '\n')
console.log(`Preserved bookmarks for ${changed} revised ${report.locale} headings.`)
