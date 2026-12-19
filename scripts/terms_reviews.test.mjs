import assert from 'node:assert/strict'
import test from 'node:test'
import { readFileSync } from 'node:fs'
import { validateTermsReview, reviewedTermsSuccessor } from './terms_reviews.mjs'

const report = JSON.parse(readFileSync(new URL('../docs/i18n/terms-review.ar.json', import.meta.url)))
test('a Terms notice correction preserves its exact legal body and approved English source', () => {
  assert.deepEqual(validateTermsReview('ar', report), [])
  assert.ok(reviewedTermsSuccessor('docs/pages/ar/governance/terms.md', report.previousSha256, report.sha256))
  for (const key of ['sourceSha256', 'sha256', 'previousSha256', 'reviewedBodySourceSha256']) {
    const invalid = structuredClone(report); invalid[key] = '0'.repeat(64)
    assert.ok(validateTermsReview('ar', invalid).length)
  }
})

test('notice evidence and body-preservation review cannot be silently changed', () => {
  const invalid = structuredClone(report)
  invalid.notice.after += ' An unreviewed condition.'
  assert.ok(validateTermsReview('ar', invalid).some(e => e.includes('notice evidence')))
  const missing = structuredClone(report)
  missing.manualReview.legalBodyUnchanged = false
  assert.ok(validateTermsReview('ar', missing).some(e => e.includes('preservation')))
  assert.equal(reviewedTermsSuccessor('docs/pages/ar/governance/privacy.md', report.previousSha256, report.sha256), false)
  assert.equal(reviewedTermsSuccessor('docs/pages/ar/governance/terms.md', '0'.repeat(64), report.sha256), false)
})

test('a targeted definition correction must account for retained lines and every reviewed unit', () => {
  const corrected = JSON.parse(readFileSync(new URL('../docs/i18n/terms-review.fr.json', import.meta.url)))
  assert.deepEqual(validateTermsReview('fr', corrected), [])
  assert.ok(reviewedTermsSuccessor('docs/pages/fr/governance/terms.md', corrected.previousSha256, corrected.sha256))
  for (const mutate of [
    r => { r.units[0].translation += ' Une obligation ajoutée.' },
    r => { delete r.units[0].reviewDecision },
    r => { delete r.units[0].backTranslation },
    r => { r.lineOrigins[0].previousLine = 2 },
    r => { r.manualReview.unitsReviewed = 0 },
    r => { r.previousSourceSha256 = '0'.repeat(64) },
  ]) {
    const invalid = structuredClone(corrected); mutate(invalid)
    assert.ok(validateTermsReview('fr', invalid).length)
  }
})
