import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { resolve } from 'node:path'
import { headingData } from './heading_data.mjs'
import { keepsPreviousPaperSource, paperReviewEntry, supersedesPaperSource, whitePaperRelease } from './white_paper_release.mjs'
import { currentProductionPage, reviewedEnglishSource } from './production_alignment.mjs'

const root = resolve(import.meta.dirname, '..')
const registry = JSON.parse(readFileSync(resolve(root, 'docs/i18n/heading-aliases.json')))
const rollout = JSON.parse(readFileSync(resolve(root, 'docs/i18n/software-docs-rollout.json')))
const clarityReview = JSON.parse(readFileSync(resolve(root, 'docs/i18n/clarity-review.zh.json')))
const built = process.argv.includes('--built')
let count = 0
for (const [path, aliases] of Object.entries(registry)) {
  const [, locale, ...segments] = path.split('/')
  const route = '/' + segments.join('/')
  assert.ok(rollout.locales[locale], `${path}: unknown locale`)
  const reviewed = locale === 'zh' && clarityReview.status === 'review-complete' && clarityReview.pages[route]
  const publicationReview = paperReviewEntry(locale, route)
  const productionReview = currentProductionPage(locale, route)
  const source = rollout.source.routes[route]?.source ?? reviewed?.source ??
    (publicationReview && whitePaperRelease.source.routes[route]?.source) ?? productionReview?.source
  assert.ok(source, `${path}: aliases require a controlled, completed review`)
  if (publicationReview) {
    const sha256 = (file) => createHash('sha256').update(readFileSync(file)).digest('hex')
    const prior = reviewedEnglishSource(resolve(root, 'docs/pages', source), publicationReview.sourceSha256)
    assert.deepEqual(headingData(readFileSync(resolve(root, 'docs/pages', source), 'utf8')), headingData(prior), `${path}: current English heading correspondence changed`)
    assert.equal(sha256(resolve(root, 'docs/pages', locale, source)), productionReview?.sha256 ?? publicationReview.sha256, `${path}: publication/production translation changed`)
  }
  if (reviewed) {
    const sha256 = (file) => createHash('sha256').update(readFileSync(file)).digest('hex')
    const publication = supersedesPaperSource(route, reviewed.sourceSha256)
    const current = publication && !keepsPreviousPaperSource(locale, route) ? paperReviewEntry(locale, route) : null
    const expected = publication ? whitePaperRelease.source.routes[route].sha256 : reviewed.sourceSha256
    const prior = reviewedEnglishSource(resolve(root, 'docs/pages', source), expected)
    assert.deepEqual(headingData(readFileSync(resolve(root, 'docs/pages', source), 'utf8')), headingData(prior), `${path}: current English heading correspondence changed`)
    assert.equal(sha256(resolve(root, 'docs/pages', locale, source)), productionReview?.sha256 ?? (current ? current.sha256 : reviewed.sha256), `${path}: reviewed translation changed`)
  }
  const ids = new Set(headingData(readFileSync(resolve(root, 'docs/pages', locale, source), 'utf8')).map(h => h.slug))
  const previousIds = new Set()
  const html = built ? readFileSync(resolve(root, 'docs/dist', path.slice(1), 'index.html'), 'utf8') : ''
  for (const [canonical, previous] of Object.entries(aliases)) {
    assert.ok(ids.has(canonical), `${path}: unknown current heading ${canonical}`)
    assert.ok(Array.isArray(previous) && previous.length, `${path}: no previous heading`)
    for (const id of previous) {
      assert.ok(typeof id === 'string' && id && !ids.has(id) && !previousIds.has(id), `${path}: conflicting old heading ${id}`)
      previousIds.add(id)
      if (built) assert.ok(html.includes(`id="${id}"`), `${path}: old heading absent from HTML ${id}`)
      count++
    }
  }
}
console.log(`Verified ${count} legacy heading aliases${built ? ' in emitted HTML' : ''}.`)
