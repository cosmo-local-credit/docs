import assert from 'node:assert/strict'
import test from 'node:test'
import { productionAlignment, reviewedEnglishSource, reviewedSnapshot, supersedesProductionSource, validateProductionAlignment } from './production_alignment.mjs'

test('current English and preserved pending translations are independently validated', () => {
  assert.deepEqual(validateProductionAlignment(), [])
})

test('stale current English hashes cannot be hidden behind preserved review sources', () => {
  const changed = structuredClone(productionAlignment)
  changed.source.routes['/introduction/concepts'].sha256 = '0'.repeat(64)
  assert.ok(validateProductionAlignment(changed).some((error) => error.includes('English production source changed')))
})

test('pending translations cannot be promoted or given current hashes without review', () => {
  const changed = structuredClone(productionAlignment)
  changed.locales.fr.status = 'current'
  changed.locales.fr.pages['/introduction/concepts'].sourceSha256 = changed.source.routes['/introduction/concepts'].sha256
  const errors = validateProductionAlignment(changed)
  assert.ok(errors.some((error) => error.includes('promotion requires')))
  assert.ok(errors.some((error) => error.includes('source review was overwritten')))
})

test('historical legal review reads require an exact registered predecessor', () => {
  const entry = productionAlignment.source.routes['/governance/privacy']
  assert.equal(reviewedEnglishSource(`docs/pages/${entry.source}`, entry.previousSha256), reviewedSnapshot(entry.previousSource))
  assert.ok(reviewedSnapshot(entry.previousSource).includes('**Grassroots Economics Foundation**  \n'), 'Historical Markdown hard breaks were not preserved')
  assert.ok(supersedesProductionSource('/governance/privacy', entry.previousSha256))
  assert.throws(() => reviewedEnglishSource(`docs/pages/${entry.source}`, '0'.repeat(64)), /no preserved English source/)
})

test('older policy translations are checked against their own recorded English edition', () => {
  const route = '/governance/privacy'
  const source = productionAlignment.source.routes[route].source
  for (const locale of ['zh-Hant', 'fil', 'nl-BE']) {
    const hash = productionAlignment.locales[locale].pages[route].sourceSha256
    const prior = reviewedEnglishSource(`docs/pages/${source}`, hash)
    assert.ok(prior.includes('**Version: 1.0**'))
    assert.ok(!prior.includes('**Version: 1.1**'))
  }
})

test('published artifacts and legal texts remain hash protected', () => {
  const changed = structuredClone(productionAlignment)
  changed.frozenFiles['docs/pages/governance/terms.md'] = '0'.repeat(64)
  assert.ok(validateProductionAlignment(changed).some((error) => error.includes('frozen publication, legal text')))
})
