import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { existsSync, readFileSync } from 'node:fs'
import { relative, resolve } from 'node:path'
import { headingData } from './heading_data.mjs'
import { reviewedTermsSuccessor } from './terms_reviews.mjs'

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

export function currentProductionPage(locale, route, registry = productionAlignment) {
  const state = registry.locales[locale]
  if (locale === 'en' || state?.status !== 'current' || !registry.source.routes[route] || !state.reviewReport) return null
  const path = resolve(root, 'docs/i18n', state.reviewReport)
  if (!existsSync(path)) return null
  const report = JSON.parse(readFileSync(path, 'utf8'))
  return report.status === 'review-complete' ? report.pages?.[route] ?? null : null
}

export function localizedProductionLinks(text, locale) {
  const headings = JSON.parse(read('docs/i18n/heading-map.json'))
  return text.replace(/\]\((\/(?:introduction|protocol|governance)\/[^)]+)\)/g, (_match, path) => {
    const [route, hash] = path.split('#')
    const index = headings[route]?.en.indexOf(hash) ?? -1
    const anchor = index >= 0 ? headings[route][locale][index] : hash
    return `](/${locale}${route}${anchor ? '#' + anchor : ''})`
  })
}

// Match bookmarks through their English source headings, not array position:
// a reviewed inserted subsection must not redirect later bookmarks to it.
export function reviewedProductionHeadingPairs(previousEnglish, english, previousTarget, target, units) {
  const oldSource = headingData(previousEnglish), source = headingData(english)
  const before = headingData(previousTarget), after = headingData(target)
  assert.deepEqual(before.map(h => h.level), oldSource.map(h => h.level), 'Previous translation heading parity')
  assert.deepEqual(after.map(h => h.level), source.map(h => h.level), 'Current translation heading parity')
  const matched = new Set()
  let previousIndex = -1
  const pairs = oldSource.map((heading, index) => {
    const next = source.findIndex(h => h.slug === heading.slug && h.level === heading.level)
    assert.ok(next > previousIndex, `Removed, reordered or renamed source heading requires explicit reconciliation: ${heading.slug}`)
    previousIndex = next
    matched.add(next)
    return { before: before[index], after: after[next] }
  })
  source.forEach((heading, index) => {
    if (matched.has(index)) return
    assert.ok(units.some(unit => {
      const original = headingData(unit.source), translated = headingData(unit.translation)
      return unit.reviewDecision?.trim() && original.length === 1 && translated.length === 1 &&
        original[0].slug === heading.slug && original[0].level === heading.level &&
        translated[0].slug === after[index].slug && translated[0].level === after[index].level
    }), `New source heading needs a directly reviewed translation unit: ${heading.slug}`)
  })
  return pairs
}

function withoutPolicyNotice(text, route) {
  const lines = text.replace(/\n$/, '').split('\n')
  if (route === '/governance/privacy') {
    assert.ok(lines[2]?.startsWith('> **'), 'Controlling-English privacy notice missing')
    lines.splice(2, 2)
  }
  return lines
}

export function validateProductionLocale(locale, registry = productionAlignment, reviewedReport = null) {
  const errors = []
  const check = (condition, message) => { if (!condition) errors.push(`${locale}: ${message}`) }
  const state = registry.locales[locale]
  check(Boolean(state.reviewReport), 'promotion requires a completed sequential translation review report')
  if (!state.reviewReport || !existsSync(resolve(root, 'docs/i18n', state.reviewReport))) return errors.length ? errors : [`${locale}: missing review report`]
  const report = reviewedReport ?? JSON.parse(read(`docs/i18n/${state.reviewReport}`))
  check(report.locale === locale && report.status === 'review-complete', 'translation review is incomplete')
  check(report.revisionDate === registry.revisionDate, 'translation review revision differs')
  for (const key of ['appCommit', 'coreCommit', 'protocolCommit']) check(report.source?.[key] === registry.source[key], `${key}: review source differs`)
  check(JSON.stringify(Object.keys(report.pages ?? {}).sort()) === JSON.stringify(Object.keys(registry.source.routes).sort()), 'all eight revised routes must be reviewed')
  check(report.units?.length > 0 && report.manualReview?.unitsReviewed === report.units?.length, 'every changed unit needs direct meaning/clarity review')
  const low = report.units?.filter(u => u.similarity < .45) ?? []
  check(report.manualReview?.lowConfidenceUnitsReviewed === low.length, 'low-confidence unit review is incomplete')
  check(report.manualReview?.legalBoundaryReview === true, 'privacy factual/legal distinctions need review')
  check(low.every(u => u.reviewDecision?.trim()), 'low-confidence decisions must be recorded per unit')
  const manifest = JSON.parse(read(`docs/i18n/translation-manifest.${locale}.json`))
  const coveredUnits = new Set()
  for (const [route, entry] of Object.entries(registry.source.routes)) {
    const page = report.pages?.[route]
    const prior = state.pages?.[route]
    const source = read(`docs/pages/${entry.source}`)
    const target = read(`docs/pages/${locale}/${entry.source}`)
    check(page?.sourceSha256 === entry.sha256 && page?.sha256 === digest(target), `${route}: current translation/source hashes differ`)
    check(manifest.pages[route]?.sourceSha256 === entry.sha256 && manifest.pages[route]?.locales[locale]?.sha256 === digest(target), `${route}: manifest differs from completed review`)
    check(manifest.pages[route]?.locales[locale]?.review?.report === state.reviewReport, `${route}: manifest omits the production review`)
    check(page?.previousSourceSha256 === prior?.sourceSha256 && page?.previousSha256 === prior?.sha256, `${route}: historical review provenance differs`)
    if (!page?.previousTarget) { check(false, `${route}: previous translation not preserved`); continue }
    const oldTarget = reviewedSnapshot(page.previousTarget)
    check(digest(oldTarget) === prior.sha256, `${route}: previous translation changed`)
    const oldSource = reviewedSnapshot(entry.reviewedSnapshots[prior.sourceSha256])
    const englishLines = source.replace(/\n$/, '').split('\n')
    const targetLines = withoutPolicyNotice(target, route)
    const oldLines = withoutPolicyNotice(oldTarget, route)
    const oldEnglish = oldSource.replace(/\n$/, '').split('\n')
    check(targetLines.length === englishLines.length && page.lineOrigins?.length === englishLines.length, `${route}: line coverage differs`)
    for (const [index, origin] of (page.lineOrigins ?? []).entries()) {
      if (origin.previousLine) {
        check(englishLines[index] === oldEnglish[origin.previousLine - 1] && targetLines[index] === oldLines[origin.previousLine - 1], `${route}:${index + 1}: retained translation/source changed outside reviewed units`)
      } else if (origin.blank) {
        check(!englishLines[index]?.trim() && !targetLines[index]?.trim(), `${route}:${index + 1}: literal coverage is not blank`)
      } else {
        coveredUnits.add(origin.unit)
        const unit = report.units?.[origin.unit]
        check(unit?.route === route && unit?.line === index + 1 && unit?.source === englishLines[index] && unit?.translation === targetLines[index], `${route}:${index + 1}: changed unit does not match reviewed source/translation`)
        check(Boolean(unit?.backTranslation?.trim()) && Number.isFinite(unit?.similarity), `${route}:${index + 1}: independent back-translation missing`)
      }
    }
  }
  check(coveredUnits.size === report.units?.length, 'review units and changed-line coverage differ')
  return errors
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

// The production audit remains an immutable record of its own scope. A later,
// explicitly reviewed publication may supersede only its own paper, TeX and
// splash artifacts, with the exact predecessor hash retained in its report.
// This never exempts Terms, policies, archived editions or production guides.
export function reviewedPublicationSuccessor(name, predecessor, actual) {
  const publication = JSON.parse(read('docs/i18n/white-paper-release.json'))
  for (const [locale, state] of Object.entries(publication.locales)) {
    if (locale === 'en' || state.status !== 'current' || !state.reviewReport) continue
    const report = JSON.parse(read(`docs/i18n/${state.reviewReport}`))
    if (report.previousArtifacts?.[name] !== predecessor || report.status !== 'review-complete' ||
        report.version !== state.version || report.manualReview?.unitsReviewed !== report.units?.length ||
        !report.units?.length || report.units.some(unit => !unit.backTranslation || !unit.reviewDecision?.trim())) continue
    if (name === `docs/i18n/messages/${locale}.json`) return actual === report.splashSha256
    if (name === `white-paper/clc_white_paper_${locale}.tex`) return actual === report.texSha256
    for (const [route, source] of Object.entries(publication.source.allPaperSources)) {
      if (name === `docs/pages/${locale}/${source.source}`) {
        return report.pages?.[route]?.sha256 === actual &&
          report.pages[route].sourceSha256 === source.sha256
      }
    }
  }
  return false
}

export function reviewedTrainingSuccessor(name, predecessor, actual) {
  if (!/^video-scripts\/(?:README\.md|en\/clc-[a-z-]+\.(?:md|docx))$/.test(name)) return false
  const path = 'video-scripts/review.2026-12-19.json'
  if (!existsSync(resolve(root, path))) return false
  const report = JSON.parse(read(path)), entry = report.files?.[name]
  if (report.status !== 'review-complete' || entry?.previousSha256 !== predecessor || entry.sha256 !== actual || !entry.reviewDecision) return false
  if (!name.endsWith('.docx')) return true
  const source = name.replace(/\.docx$/, '.md'), reviewed = report.files[source]
  return entry.markdown === source && entry.sourceSha256 === digest(read(source)) &&
    entry.plainTextSha256 === reviewed?.plainTextSha256 && Boolean(entry.plainTextSha256)
}

export function validateProductionAlignment(registry = productionAlignment) {
  const errors = []
  const check = (condition, message) => { if (!condition) errors.push(message) }
  check(registry.status === 'english-review-ready', 'Production revision is not ready for English review')
  check(registry.locales.en?.status === 'review-ready', 'English production review is incomplete')
  for (const [name, hash] of Object.entries(registry.frozenFiles)) {
    const actual = digest(readFileSync(resolve(root, name)))
    check(actual === hash || reviewedPublicationSuccessor(name, hash, actual) || reviewedTrainingSuccessor(name, hash, actual) || reviewedTermsSuccessor(name, hash, actual), `${name}: frozen publication, legal text, script, or splash changed without a reviewed successor`)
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
      check(['pending', 'current'].includes(state.status), `${locale}: invalid sequential translation status`)
      if (state.status === 'current') continue
      const prior = state.pages?.[route]
      const manifest = JSON.parse(read(`docs/i18n/translation-manifest.${locale}.json`))
      const target = read(`docs/pages/${locale}/${entry.source}`)
      check(prior?.sha256 === digest(target), `${locale}${route}: pending translation changed without review`)
      check(manifest.pages[route]?.sourceSha256 === prior?.sourceSha256, `${locale}${route}: pending source review was overwritten`)
      check(manifest.pages[route]?.locales[locale]?.sha256 === prior?.sha256, `${locale}${route}: pending target review was overwritten`)
    }
  }
  let pendingSeen = false
  for (const [locale, state] of Object.entries(registry.locales)) {
    if (locale === 'en') continue
    if (state.status === 'pending') pendingSeen = true
    if (state.status === 'current') {
      check(!pendingSeen, `${locale}: previous languages must complete before promotion`)
      errors.push(...validateProductionLocale(locale, registry))
    }
  }
  const locales = JSON.parse(read('docs/i18n/production-locales.json'))
  const current = Object.entries(registry.locales).filter(([locale, state]) => locale !== 'en' && state.status === 'current').map(([locale]) => locale)
  check(JSON.stringify(locales.current) === JSON.stringify(current), 'Production notice locale set differs from completed reviews')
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
