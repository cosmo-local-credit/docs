import assert from 'node:assert/strict'
import test from 'node:test'
import { keepsPreviousPaperSource, paperPdfName, supersedesPaperSource, validateWhitePaperRelease, whitePaperRelease } from './white_paper_release.mjs'

const locales = Object.keys(whitePaperRelease.locales)

test('publication filenames retain exact major versions and legacy URLs', () => {
  assert.equal(paperPdfName('1.00'), 'Cosmo-Local-Credit-CLC-White-Paper-v1.00.pdf')
  assert.equal(paperPdfName('1.00', 'fr'), 'Cosmo-Local-Credit-CLC-White-Paper-v1.00-fr.pdf')
  assert.equal(paperPdfName('0.9', 'zh'), 'Cosmo-Local-Credit-CLC-White-Paper-v9-zh.pdf')
})

test('a new publication supersedes only its recorded source predecessor', () => {
  assert.equal(supersedesPaperSource('/white-paper', whitePaperRelease.source.previousRoutes['/white-paper'].sha256), true)
  assert.equal(supersedesPaperSource('/white-paper', '0'.repeat(64)), false)
  assert.equal(supersedesPaperSource('/governance/terms', '0'.repeat(64)), false)
})

test('pending editions stay pinned without affecting legal routes or English', () => {
  const registry = structuredClone(whitePaperRelease)
  registry.locales.fr.status = 'pending'
  assert.equal(keepsPreviousPaperSource('fr', '/white-paper', registry), true)
  assert.equal(keepsPreviousPaperSource('fr', '/governance/terms', registry), false)
  assert.equal(keepsPreviousPaperSource('en', '/white-paper', registry), false)
})

test('published artifacts and all current review records match the actual tree', () => {
  assert.deepEqual(validateWhitePaperRelease(locales), [])
})

test('a preserved v0.9 artifact cannot silently change', () => {
  const changed = structuredClone(whitePaperRelease)
  changed.source.previousPdfSha256[Object.keys(changed.source.previousPdfSha256)[0]] = '0'.repeat(64)
  assert.ok(validateWhitePaperRelease(locales, changed).some((error) => error.includes('previous publication was changed')))
})
