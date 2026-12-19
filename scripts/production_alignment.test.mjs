import assert from 'node:assert/strict'
import test from 'node:test'
import { readFileSync } from 'node:fs'
import { currentProductionPage, digest, localizedProductionLinks, productionAlignment, reviewedEnglishSource, reviewedProductionHeadingPairs, reviewedPublicationSuccessor, reviewedTrainingSuccessor, reviewedSnapshot, supersedesProductionSource, validateProductionAlignment, validateProductionLocale } from './production_alignment.mjs'

test('current English and preserved pending translations are independently validated', () => {
  assert.deepEqual(validateProductionAlignment(), [])
})

test('stale current English hashes cannot be hidden behind preserved review sources', () => {
  const changed = structuredClone(productionAlignment)
  changed.source.routes['/introduction/concepts'].sha256 = '0'.repeat(64)
  assert.ok(validateProductionAlignment(changed).some((error) => error.includes('English production source changed')))
})

test('translations cannot be promoted or given current hashes without review', () => {
  const changed = structuredClone(productionAlignment)
  const locale = Object.keys(changed.locales).find(code => code !== 'en' && changed.locales[code].status === 'pending') ?? 'fr'
  changed.locales[locale].status = 'current'
  delete changed.locales[locale].reviewReport
  changed.locales[locale].pages['/introduction/concepts'].sourceSha256 = changed.source.routes['/introduction/concepts'].sha256
  const errors = validateProductionAlignment(changed)
  assert.ok(errors.some((error) => error.includes('promotion requires')))
})

test('notice locale sets must match review states even after every locale is current', () => {
  const changed = structuredClone(productionAlignment)
  const locale = Object.keys(changed.locales).find(code => code !== 'en')
  // Deliberately leave the real notice registry unchanged. Flipping a review
  // state must fail regardless of how many languages are still pending.
  changed.locales[locale].status = changed.locales[locale].status === 'current' ? 'pending' : 'current'
  assert.ok(validateProductionAlignment(changed).some(error => error.includes('locale set differs')))
})

test('a completed locale requires every changed line and its independent review', () => {
  const locale = Object.keys(productionAlignment.locales).find(code => productionAlignment.locales[code].status === 'current')
  if (!locale) return
  const report = JSON.parse(readFileSync(new URL(`../docs/i18n/${productionAlignment.locales[locale].reviewReport}`, import.meta.url)))
  assert.deepEqual(validateProductionLocale(locale), [])
  const missing = structuredClone(report)
  missing.units[0].backTranslation = ''
  assert.ok(validateProductionLocale(locale, productionAlignment, missing).some(error => error.includes('back-translation missing')))
  const changed = structuredClone(report)
  changed.units[0].translation = 'An unreviewed claim'
  assert.ok(validateProductionLocale(locale, productionAlignment, changed).some(error => error.includes('does not match reviewed')))
  assert.ok(currentProductionPage(locale, '/governance/privacy'))
})

test('reviewed links preserve the corresponding localized section', () => {
  const link = localizedProductionLinks('[Limits](/introduction/concepts#values-credit-limits-and-fees)', 'fr')
  assert.equal(link, '[Limits](/fr/introduction/concepts#valeurs-crédit-limites-et-frais)')
  assert.equal(localizedProductionLinks('[API](https://software.cosmolocal.credit/contracts/pools)', 'fr'), '[API](https://software.cosmolocal.credit/contracts/pools)')
})

test('reviewed inserted headings preserve later bookmarks and require actual review', () => {
  const oldEnglish = '# Privacy\n\n## Providers\n\n## Rights\n'
  const english = '# Privacy\n\n## Providers\n\n### Current service register\n\n## Rights\n'
  const previous = '# 隱私\n\n## 提供者\n\n## 權利\n'
  const translated = '# 隱私\n\n## 提供者\n\n### 目前的服務登錄表\n\n## 權利\n'
  const units = [{ source: '### Current service register', translation: '### 目前的服務登錄表', reviewDecision: 'Complete source-heading meaning checked.' }]
  const pairs = reviewedProductionHeadingPairs(oldEnglish, english, previous, translated, units)
  assert.equal(pairs.length, 3)
  assert.equal(pairs[2].before.slug, '權利')
  assert.equal(pairs[2].after.slug, '權利')
  assert.throws(() => reviewedProductionHeadingPairs(oldEnglish, english, previous, translated, []), /directly reviewed translation unit/)
  assert.throws(() => reviewedProductionHeadingPairs(oldEnglish, english, previous, translated, [{ ...units[0], reviewDecision: '' }]), /directly reviewed translation unit/)
  assert.throws(() => reviewedProductionHeadingPairs(oldEnglish, '# Privacy\n\n## Providers\n', previous, '# 隱私\n\n## 提供者\n', []), /Removed, reordered or renamed/)
  assert.throws(() => reviewedProductionHeadingPairs(oldEnglish, english, previous, translated.replace('### 目前', '## 目前'), units), /Current translation heading parity/)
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

test('a resumed publication requires its exact recorded predecessor and reviewed successor', () => {
  const path = 'docs/pages/dz/white-paper/index.mdx'
  const original = productionAlignment.frozenFiles[path], actual = digest(readFileSync(new URL('../'+path, import.meta.url)))
  assert.ok(reviewedPublicationSuccessor(path, original, actual))
  assert.equal(reviewedPublicationSuccessor(path, '0'.repeat(64), actual), false)
  assert.equal(reviewedPublicationSuccessor(path, original, '0'.repeat(64)), false)
  assert.equal(reviewedPublicationSuccessor('docs/pages/governance/terms.md', original, actual), false)
  assert.equal(reviewedPublicationSuccessor('docs/public/white-paper/Cosmo-Local-Credit-CLC-White-Paper-v9-dz.pdf', original, actual), false)
})

test('training follow-ups cannot exempt legal text or an unmatched export', () => {
  const path = 'video-scripts/en/clc-social-video-script.docx'
  const original = productionAlignment.frozenFiles[path], actual = digest(readFileSync(new URL('../'+path, import.meta.url)))
  assert.ok(reviewedTrainingSuccessor(path, original, actual))
  assert.equal(reviewedTrainingSuccessor(path, '0'.repeat(64), actual), false)
  assert.equal(reviewedTrainingSuccessor(path, original, '0'.repeat(64)), false)
  assert.equal(reviewedTrainingSuccessor('docs/pages/governance/terms.md', original, actual), false)
})
