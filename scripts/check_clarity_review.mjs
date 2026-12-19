import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { literalStrongMarkers } from './heading_data.mjs'
import { keepsPreviousSoftwareSource, softwareDocsRollout } from './software_reference_rollout.mjs'
import { keepsPreviousPaperSource, paperReviewEntry, supersedesPaperSource, whitePaperRelease } from './white_paper_release.mjs'
import { currentProductionPage, reviewedEnglishSource, reviewedSnapshot, supersedesProductionSource } from './production_alignment.mjs'

const root = resolve(import.meta.dirname, '..')
const read = (path) => readFileSync(resolve(root, path), 'utf8')
const json = (path) => JSON.parse(read(path))
const hash = (text) => createHash('sha256').update(text).digest('hex')
const report = json('docs/i18n/clarity-review.zh.json')
const rollout = json('docs/i18n/english-review-rollout.json')
const manifest = json('docs/i18n/translation-manifest.zh.json')
const softwareReview = json('docs/i18n/software-review.zh.json')
const expected = [
  '/governance/terms', '/governance/privacy', '/white-paper',
  '/white-paper/executive-summary', '/white-paper/chapter-17-legal-compliance-note',
]
const built = process.argv.includes('--built')

assert.equal(report.status, 'review-complete', 'Chinese clarity review is unfinished')
assert.equal(rollout.locales.zh.status, 'current', 'Chinese clarity rollout is not current')
assert.deepEqual(Object.keys(report.pages).sort(), expected.sort(), 'Incomplete five-page review')
assert.equal(report.units.length, report.manualReview.unitCount, 'Review unit count differs')
const lowConfidence = report.units.filter((unit) => unit.similarity < report.manualReview.lowConfidenceThreshold)
assert.equal(lowConfidence.length, report.manualReview.lowConfidenceUnitsReviewed, 'Unreviewed low-confidence units')
for (const unit of report.units) {
  assert.ok(report.pages[unit.route] && unit.source && unit.translation && unit.backTranslation, 'Incomplete review unit')
}
for (const [route, entry] of Object.entries(report.pages)) {
  const source = supersedesProductionSource(route, entry.sourceSha256)
    ? reviewedEnglishSource(`docs/pages/${entry.source}`, entry.sourceSha256)
    : read(`docs/pages/${entry.source}`)
  const translated = read(`docs/pages/zh/${entry.source}`)
  const production = currentProductionPage('zh', route)
  if (production) {
    assert.equal(hash(translated), production.sha256, `${route}: production translation changed`)
    // The original source/review remains historical evidence; the complete
    // production gate proves the exact retained target and every new unit.
    assert.equal(hash(source), entry.sourceSha256, `${route}: historical reviewed English changed`)
    assert.equal(production.previousSourceSha256, entry.sourceSha256, `${route}: historical source provenance changed`)
    assert.equal(hash(reviewedSnapshot(production.previousTarget)), entry.sha256, `${route}: historical reviewed Chinese changed`)
    continue
  }
  if (supersedesPaperSource(route, entry.sourceSha256)) {
    assert.equal(hash(source), whitePaperRelease.source.routes[route].sha256, `${route}: new publication source changed`)
    if (keepsPreviousPaperSource('zh', route)) {
      assert.equal(hash(translated), entry.sha256, `${route}: pending publication changed`)
    } else {
      const current = paperReviewEntry('zh', route)
      assert.ok(current, `${route}: new publication review missing`)
      assert.equal(current.sha256, hash(translated), `${route}: new publication translation changed`)
      assert.equal(current.sourceSha256, hash(source), `${route}: new publication English source changed`)
    }
    continue
  }
  assert.equal(hash(source), entry.sourceSha256, `${route}: reviewed English source changed`)
  assert.equal(hash(translated), entry.sha256, `${route}: reviewed Chinese text changed`)
  assert.equal(entry.sourceSha256, rollout.source.routes[route].sha256, `${route}: approved source differs`)
  assert.equal(manifest.pages[route].locales.zh.review.report, 'clarity-review.zh.json', `${route}: missing manifest review`)
  assert.equal(literalStrongMarkers(translated).length, 0, `${route}: unrendered emphasis`)
  assert.ok(report.units.some((unit) => unit.route === route), `${route}: no back-translation evidence`)
  if (built && ['/governance/terms', '/governance/privacy', '/white-paper'].includes(route)) {
    const html = read(`docs/dist/zh${route}/index.html`)
    const anchors = html.match(/<a\b[^>]*>/g) ?? []
    assert.ok(anchors.some((anchor) =>
      anchor.includes(`href="${route}"`) &&
      anchor.includes('data-english-source="true"') &&
      /hreflang="en"/i.test(anchor),
    ), `${route}: emitted controlling-English source link is missing`)
  }
}
const covered = new Set(Object.keys(report.pages))
for (const [route, entry] of Object.entries(report.precedingReview.routes)) {
  const current = paperReviewEntry('zh', route)
  if (current && softwareDocsRollout.source.liveServiceRevision?.routes?.[route]) {
    const source = manifest.pages[route].source
    assert.equal(hash(read(`docs/pages/${source}`)), current.sourceSha256, `${route}: current reviewed English changed`)
    assert.equal(hash(read(`docs/pages/zh/${source}`)), current.sha256, `${route}: current reviewed Chinese changed`)
    assert.ok(softwareReview.followUpReviews?.some((review) =>
      review.previousPages?.[route]?.sourceSha256 === entry.sourceSha256 &&
      review.previousPages?.[route]?.sha256 === entry.sha256), `${route}: preceding review history missing`)
    covered.add(route)
    continue
  }
  assert.deepEqual(entry, softwareReview.pages[route], `${route}: preceding review changed`)
  const source = manifest.pages[route].source
  const production = currentProductionPage('zh', route)
  if (production) {
    assert.equal(hash(reviewedEnglishSource(`docs/pages/${source}`, entry.sourceSha256)), entry.sourceSha256, `${route}: preceding reviewed English changed`)
    assert.equal(production.previousSourceSha256, entry.sourceSha256, `${route}: preceding source provenance changed`)
    assert.equal(hash(reviewedSnapshot(production.previousTarget)), entry.sha256, `${route}: preceding reviewed Chinese changed`)
    assert.equal(hash(read(`docs/pages/zh/${source}`)), production.sha256, `${route}: current production Chinese changed`)
    covered.add(route)
    continue
  }
  if (keepsPreviousSoftwareSource('zh', route)) {
    assert.equal(softwareDocsRollout.locales.zh.reviewedSources[route], entry.sourceSha256, `${route}: preceding reviewed source differs`)
    assert.equal(manifest.pages[route].sourceSha256, entry.sourceSha256, `${route}: pending translation source changed`)
  } else {
    assert.equal(hash(read(`docs/pages/${source}`)), entry.sourceSha256, `${route}: preceding English source changed`)
  }
  assert.equal(hash(read(`docs/pages/zh/${source}`)), entry.sha256, `${route}: preceding Chinese text changed`)
  covered.add(route)
}
assert.deepEqual([...covered].sort(), Object.keys(rollout.source.routes).sort(), 'Nine-route review coverage is incomplete')
console.log(`Verified Chinese clarity review: ${covered.size} routes, ${report.units.length} independently back-translated units${built ? ', emitted English-source links' : ''}.`)
