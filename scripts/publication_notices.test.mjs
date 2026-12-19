import assert from 'node:assert/strict'
import test from 'node:test'
import { noticeCatalog, noticeReviews, noticeLinks, validatePublicationNotices } from './publication_notices.mjs'

test('dated implementation notes require exact source, target and independent review evidence', () => {
  assert.deepEqual(validatePublicationNotices(), [])
  const cases = [
    (catalog) => { catalog.locales.fr.body += ' Les transferts sont bloqués.' },
    (catalog) => { delete catalog.locales.ar },
    (catalog) => { catalog.locales.en.body = 'A changed English claim.' },
    (_catalog, reviews) => { delete reviews.locales.dz.units[1].reviewDecision },
    (_catalog, reviews) => { delete reviews.locales.nl.units[1].backTranslation },
    (_catalog, _reviews, links) => { links.fr = '/introduction/concepts#values-credit-limits-and-fees' },
  ]
  for (const mutate of cases) {
    const catalog = structuredClone(noticeCatalog), reviews = structuredClone(noticeReviews), links = structuredClone(noticeLinks)
    mutate(catalog, reviews, links)
    assert.ok(validatePublicationNotices(catalog, reviews, links).length)
  }
})
