import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { relative, resolve } from 'node:path'

const root = resolve(import.meta.dirname, '..')
export const productionAlignment = JSON.parse(readFileSync(resolve(root, 'docs/i18n/production-alignment.json'), 'utf8'))
export const digest = (value) => createHash('sha256').update(value).digest('hex')
const read = (path) => readFileSync(resolve(root, path), 'utf8')

// JSON preserves intentional Markdown hard-break spaces byte-for-byte without
// introducing trailing whitespace into a newly tracked archive file.
export function reviewedSnapshot(path) {
  const value = read(path)
  if (!path.endsWith('.json')) return value
  const snapshot = JSON.parse(value)
  assert.equal(digest(snapshot.text), snapshot.sha256, `${path}: preserved source payload changed`)
  return snapshot.text
}

export function keepsPreviousProductionSource(locale, route) {
  return locale !== 'en' && Boolean(productionAlignment.source.routes[route]) &&
    productionAlignment.locales[locale]?.status === 'pending'
}

// A changed source has its own current review. An older legal/translation
// review must still be verified against its exact preserved English source.
export function reviewedEnglishSource(path, expectedHash) {
  const actualPath = resolve(root, path)
  const actual = readFileSync(actualPath, 'utf8')
  if (digest(actual) === expectedHash) return actual
  const source = relative(resolve(root, 'docs/pages'), actualPath).replaceAll('\\', '/')
  const entry = Object.values(productionAlignment.source.routes).find((item) => item.source === source)
  const snapshot = entry?.reviewedSnapshots?.[expectedHash]
  assert.ok(snapshot, `${source}: no preserved English source for review ${expectedHash}`)
  assert.equal(digest(actual), entry.sha256, `${source}: current English source differs from its production review`)
  const previous = reviewedSnapshot(snapshot)
  assert.equal(digest(previous), expectedHash, `${source}: preserved English review source was changed`)
  return previous
}

export function supersedesProductionSource(route, expectedHash) {
  const entry = productionAlignment.source.routes[route]
  return Boolean(entry?.reviewedSnapshots?.[expectedHash]) &&
    digest(read(`docs/pages/${entry.source}`)) === entry.sha256
}

export function validateProductionAlignment(registry = productionAlignment) {
  const errors = []
  const check = (condition, message) => { if (!condition) errors.push(message) }
  check(registry.status === 'english-review-ready', 'Production revision is not ready for English review')
  check(registry.locales.en?.status === 'review-ready', 'English production review is incomplete')
  for (const [name, hash] of Object.entries(registry.frozenFiles)) {
    check(digest(readFileSync(resolve(root, name))) === hash, `${name}: frozen publication, legal text, script, or splash changed`)
  }
  for (const [route, entry] of Object.entries(registry.source.routes)) {
    check(digest(read(`docs/pages/${entry.source}`)) === entry.sha256, `${route}: English production source changed after review`)
    check(entry.reviewStatus === 'review-ready' && entry.evidence?.length > 0, `${route}: factual review evidence missing`)
    check(entry.reviewedSnapshots?.[entry.previousSha256] === entry.previousSource, `${route}: predecessor is not preserved`)
    for (const [hash, path] of Object.entries(entry.reviewedSnapshots ?? {})) {
      check(digest(reviewedSnapshot(path)) === hash, `${route}: historical English review source changed`)
    }
    for (const [locale, state] of Object.entries(registry.locales)) {
      if (locale === 'en') continue
      check(state.status === 'pending', `${locale}: promotion requires the sequential translation review workflow`)
      const prior = state.pages?.[route]
      const manifest = JSON.parse(read(`docs/i18n/translation-manifest.${locale}.json`))
      const target = read(`docs/pages/${locale}/${entry.source}`)
      check(prior?.sha256 === digest(target), `${locale}${route}: pending translation changed without review`)
      check(manifest.pages[route]?.sourceSha256 === prior?.sourceSha256, `${locale}${route}: pending source review was overwritten`)
      check(manifest.pages[route]?.locales[locale]?.sha256 === prior?.sha256, `${locale}${route}: pending target review was overwritten`)
    }
  }
  check(digest(read('docs/i18n/production-notices.json')) === registry.noticeSha256, 'Current implementation notice changed after review')
  const privacy = read('docs/pages/governance/privacy.md')
  for (const line of [
    `**Version: ${registry.privacy.version}**`,
    `**Publication date: ${registry.privacy.publicationDate}**`,
    `**Effective date: ${registry.privacy.effectiveDate}**`,
  ]) check(privacy.includes(line), `Privacy revision is missing ${line}`)
  check(!privacy.includes('at least one email address or phone number'), 'Privacy retains mandatory-contact wording')
  check(!privacy.includes('exact username or full phone number'), 'Privacy retains phone recipient lookup')
  const contractGuide = read('docs/pages/protocol/smart-contracts.md')
  check(!contractGuide.includes('maximum balance of a particular Voucher'), 'Current contract guide retains an absolute holding cap')
  return errors
}
