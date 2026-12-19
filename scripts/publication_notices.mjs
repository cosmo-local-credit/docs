import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'

const root = resolve(import.meta.dirname, '..')
const read = path => JSON.parse(readFileSync(resolve(root, path), 'utf8'))
export const noticeCatalog = read('docs/i18n/production-publication-notices.json')
export const noticeReviews = read('docs/i18n/production-publication-notices.review.json')
export const noticeLinks = read('docs/i18n/production-publication-links.json')

export function validatePublicationNotices(catalog = noticeCatalog, reviews = noticeReviews, links = noticeLinks) {
  const errors = []
  const check = (value, message) => { if (!value) errors.push(message) }
  const copy = read('docs/i18n/production-notices.json')
  const source = { ...copy.publication, date: copy.date }
  const hash = createHash('sha256').update(JSON.stringify(source)).digest('hex')
  const locales = Object.keys(read('docs/i18n/white-paper-release.json').locales)
  const headings = read('docs/i18n/heading-map.json')['/introduction/concepts']
  const heading = headings.en.indexOf('values-credit-limits-and-fees')
  check(catalog.sourceSha256 === hash && reviews.sourceSha256 === hash, 'Dated English implementation note changed without translation review')
  check(JSON.stringify(catalog.locales.en) === JSON.stringify(source), 'English implementation note must remain exact')
  check(JSON.stringify(Object.keys(catalog.locales).sort()) === JSON.stringify([...locales].sort()), 'Implementation-note locale coverage differs')
  check(Object.keys(reviews.locales).length === locales.length - 1, 'Implementation-note review coverage differs')
  for (const locale of locales) {
    const target = catalog.locales[locale]
    check(Boolean(target) && JSON.stringify(Object.keys(target).sort()) === JSON.stringify(Object.keys(source).sort()), `${locale}: incomplete note keys`)
    check(Object.values(target ?? {}).every(value => typeof value === 'string' && value.trim()), `${locale}: empty note`)
    const path = `${locale === 'en' ? '' : '/' + locale}/introduction/concepts#${headings[locale]?.[heading]}`
    check(heading >= 0 && links[locale] === path, `${locale}: implementation link must reach the equivalent localized heading`)
    if (locale === 'en') continue
    const report = reviews.locales[locale]
    check(report?.status === 'review-complete' && report.sourceSha256 === hash, `${locale}: implementation note is unreviewed`)
    check(report?.units?.length === Object.keys(source).length && report?.manualReview?.unitsReviewed === report?.units?.length, `${locale}: incomplete unit review`)
    check(report?.manualReview?.lowConfidenceUnitsReviewed === report?.units?.filter(u => u.similarity < .45).length, `${locale}: low-confidence checks not adjudicated`)
    for (const key of Object.keys(source)) {
      const unit = report?.units?.find(unit => unit.key === key)
      check(unit?.source === source[key] && unit?.translation === target?.[key], `${locale}.${key}: source/target differs from reviewed unit`)
      check(Boolean(unit?.backTranslation?.trim() && unit?.reviewDecision?.trim()), `${locale}.${key}: independent check or direct review missing`)
    }
  }
  return errors
}
