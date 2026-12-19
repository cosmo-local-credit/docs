import assert from 'node:assert/strict'
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { resolve, dirname } from 'node:path'
import { headingData, literalStrongMarkers } from './heading_data.mjs'
import { digest, localizedProductionLinks, productionAlignment, reviewedProductionHeadingPairs, reviewedSnapshot } from './production_alignment.mjs'

// The candidate is reviewed outside public routes. Validate its complete
// provenance and changed-line coverage before writing any published file.
const root = resolve(import.meta.dirname, '..')
const workspace = resolve(process.argv[2] ?? '')
const read = path => readFileSync(path, 'utf8')
const json = path => JSON.parse(read(path))
const save = (path, value) => {
  mkdirSync(dirname(path), { recursive: true })
  writeFileSync(path, JSON.stringify(value, null, 2) + '\n')
}
const report = json(resolve(workspace, 'final-review.json'))
const locale = report.locale
const state = productionAlignment.locales[locale]
assert.equal(state?.status, 'pending', 'Only the next pending locale may be promoted')
const queue = Object.keys(productionAlignment.locales).filter(code => code !== 'en')
assert.ok(queue.slice(0, queue.indexOf(locale)).every(code => productionAlignment.locales[code].status === 'current'), 'Complete earlier locales first')
assert.equal(report.status, 'review-complete', 'Complete direct manual review before promotion')
assert.equal(report.manualReview?.unitsReviewed, report.units.length)
assert.equal(report.manualReview?.lowConfidenceUnitsReviewed, report.units.filter(u => u.similarity < .45).length)
assert.equal(report.manualReview?.legalBoundaryReview, true)
assert.ok(report.units.every(u => u.source && u.translation && u.backTranslation && Number.isFinite(u.similarity)))
assert.deepEqual(Object.keys(report.pages).sort(), Object.keys(productionAlignment.source.routes).sort())
const manifestPath = resolve(root, `docs/i18n/translation-manifest.${locale}.json`)
const manifest = json(manifestPath)
const policiesPath = resolve(root, 'docs/i18n/policy-locales.json')
const policies = json(policiesPath)
const policy = policies.locales[locale]
const privacyEdition = json(resolve(workspace, 'privacy-edition.json'))
const aliasesPath = resolve(root, 'docs/i18n/heading-aliases.json')
const aliases = json(aliasesPath)
const files = []
for (const [route, source] of Object.entries(productionAlignment.source.routes)) {
  const page = report.pages[route]
  const english = read(resolve(root, 'docs/pages', source.source))
  const previous = read(resolve(root, 'docs/pages', locale, source.source))
  const candidate = read(resolve(workspace, 'pages', source.source))
  assert.equal(digest(english), source.sha256)
  assert.equal(page.sourceSha256, source.sha256)
  assert.equal(digest(previous), state.pages[route].sha256)
  assert.equal(page.previousSha256, digest(previous))
  assert.equal(page.previousSourceSha256, manifest.pages[route].sourceSha256)
  assert.equal(digest(candidate), page.sha256)
  assert.ok(!/@@CLCUNIT|CLCTRANSLATE|XxOpaque/.test(candidate))
  assert.deepEqual(literalStrongMarkers(candidate), [], `${route}: candidate contains unrendered emphasis`)
  const previousEnglish = reviewedSnapshot(source.reviewedSnapshots[page.previousSourceSha256])
  const after = headingData(candidate)
  const headingPairs = reviewedProductionHeadingPairs(previousEnglish, english, previous, candidate, report.units.filter(unit => unit.route === route))
  assert.deepEqual(after.map(h => h.level), headingData(english).map(h => h.level), `${route}: heading parity`)
  for (const url of new Set(english.match(/https?:\/\/[^\s)>"']+/g) ?? [])) assert.ok(candidate.includes(url), `${route}: missing external URL ${url}`)
  for (const token of new Set([...english.matchAll(/`([^`\n]+)`/g)].map(m => m[1]))) assert.ok(candidate.includes(`\`${token}\``), `${route}: missing literal ${token}`)
  const oldEnglish = previousEnglish.replace(/\n$/, '').split('\n')
  const oldLines = previous.replace(/\n$/, '').split('\n')
  const lines = candidate.replace(/\n$/, '').split('\n')
  const englishLines = english.replace(/\n$/, '').split('\n')
  if (route === '/governance/privacy') {
    assert.ok(lines[2].includes('](/governance/privacy)'), 'Controlling English source missing')
    lines.splice(2, 2); oldLines.splice(2, 2)
    const edition = privacyEdition
    assert.equal(edition?.version, '1.1', 'Privacy locale metadata needs version 1.1')
    for (const [key, value] of [['sourceVersion', edition.version], ['englishPublicationDate', edition.sourcePublicationDate], ['translationPublicationDate', edition.translationPublicationDate]]) {
      assert.ok(candidate.includes(`**${policy.metadata[key]}${policy.metadataSeparator ?? ': '}${value}**`), `${route}: invalid ${key}`)
    }
  }
  assert.equal(lines.length, englishLines.length, `${route}: line alignment`)
  assert.equal(page.lineOrigins.length, lines.length, `${route}: complete provenance`)
  page.lineOrigins.forEach((origin, index) => {
    if (origin.previousLine) {
      assert.equal(englishLines[index], oldEnglish[origin.previousLine - 1], `${route}:${index + 1}: unchanged source differs`)
      assert.equal(lines[index], oldLines[origin.previousLine - 1], `${route}:${index + 1}: unreviewed target change`)
    } else if (origin.blank) {
      assert.equal(lines[index].trim(), '')
      assert.equal(englishLines[index].trim(), '')
    } else {
      const unit = report.units[origin.unit]
      assert.equal(unit.route, route)
      assert.equal(unit.line, index + 1)
      assert.equal(unit.source, englishLines[index])
      // Only locale prefixes/heading destinations are normalized after the
      // language review. Preserve the exact model input for auditability.
      const text = localizedProductionLinks(unit.translation, locale)
      assert.equal(text, lines[index], `${route}:${index + 1}: final text differs from review`)
      unit.backTranslationInput = unit.translation
      unit.translation = lines[index]
    }
  })
  const key = `/${locale}${route}`
  for (const pair of headingPairs) {
    const old = pair.before.slug, current = pair.after.slug
    if (old === current) continue
    const pageAliases = aliases[key] ??= {}
    const inherited = pageAliases[old] ?? []
    delete pageAliases[old]
    pageAliases[current] = [...new Set([...(pageAliases[current] ?? []), old, ...inherited])].filter(id => !after.some(h => h.slug === id))
  }
  page.previousTarget = `docs/i18n/revisions/production-2026-12-19/${locale}/${source.source}.json`
  files.push({ route, source: source.source, candidate, previous, page })
}

// All candidate checks passed. Preserve the exact earlier publication and
// update only the one reviewed language, never the pending locales' hashes.
const reportName = `production-review.${locale}.json`
for (const { route, source, candidate, previous, page } of files) {
  save(resolve(root, page.previousTarget), { sha256: digest(previous), text: previous })
  writeFileSync(resolve(root, 'docs/pages', locale, source), candidate)
  const entry = manifest.pages[route]
  entry.sourceSha256 = page.sourceSha256
  entry.locales[locale].sha256 = page.sha256
  entry.locales[locale].review = { status: 'review-complete', report: reportName, date: report.revisionDate,
    units: report.units.filter(u => u.route === route).length, method: report.method }
}
state.status = 'current'
state.reviewReport = reportName
save(resolve(root, 'docs/i18n', reportName), report)
save(manifestPath, manifest)
policy.revisions ??= {}
policy.revisions['/governance/privacy'] = privacyEdition
save(policiesPath, policies)
save(aliasesPath, aliases)
save(resolve(root, 'docs/i18n/production-alignment.json'), productionAlignment)
save(resolve(root, 'docs/i18n/production-locales.json'), {
  current: queue.filter(code => productionAlignment.locales[code].status === 'current'),
})
const softwarePath = resolve(root, 'docs/i18n/software-docs-rollout.json')
const software = json(softwarePath)
software.locales[locale].status = 'current'
save(softwarePath, software)
console.log(`${locale}: all eight reviewed production revisions promoted. Run heading checks, the complete build and browser review before a release handoff.`)
