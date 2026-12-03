import { createHash } from 'node:crypto'
import { existsSync, readFileSync } from 'node:fs'
import { resolve } from 'node:path'

const root = resolve(import.meta.dirname, '..')
const read = (path) => readFileSync(resolve(root, path), 'utf8')
const digest = (value) => createHash('sha256').update(value).digest('hex')
export const whitePaperRelease = JSON.parse(read('docs/i18n/white-paper-release.json'))

export function paperPdfName(version, locale = 'en') {
  const tag = version.startsWith('0.') ? version.slice(2) : version
  return `Cosmo-Local-Credit-CLC-White-Paper-v${tag}${locale === 'en' ? '' : `-${locale}`}.pdf`
}

export function keepsPreviousPaperSource(locale, route, registry = whitePaperRelease) {
  return locale !== 'en' && Boolean(registry.source.routes[route]) && registry.locales[locale]?.status === 'pending'
}

export function supersedesPaperSource(route, hash, registry = whitePaperRelease) {
  return registry.source.previousRoutes[route]?.sha256 === hash
}

export function paperReviewEntry(locale, route) {
  const state = whitePaperRelease.locales[locale]
  if (state?.status !== 'current' || !state.reviewReport) return null
  const report = JSON.parse(read(`docs/i18n/${state.reviewReport}`))
  if (report.status !== 'review-complete') return null
  return report.pages[route] ?? null
}

export function validateWhitePaperRelease(locales, registry = whitePaperRelease) {
  const errors = []
  const englishContext = JSON.parse(read('docs/i18n/live-service.en.json'))
  function catalogUnits(value, prefix = '') {
    return Object.entries(value).flatMap(([key, item]) => typeof item === 'string'
      ? [[`${prefix}${key}`, item]] : catalogUnits(item, `${prefix}${key}.`))
  }
  const requiredContext = catalogUnits(englishContext)
  const english = read('docs/pages/white-paper/index.mdx')
  if (!english.includes(`**Version:** ${registry.source.version}`) || !english.includes(`**Date:** ${registry.source.publicationDate}`)) errors.push('English publication metadata differs from its release registry')
  if (Object.keys(registry.locales).sort().join(',') !== [...locales].sort().join(',')) errors.push('White Paper release locale set differs')
  for (const [route, entry] of Object.entries(registry.source.routes)) {
    if (digest(read(`docs/pages/${entry.source}`)) !== entry.sha256) errors.push(`${route}: current White Paper source hash is stale`)
  }
  for (const [route, entry] of Object.entries(registry.source.allPaperSources)) {
    if (digest(read(`docs/pages/${entry.source}`)) !== entry.sha256) errors.push(`${route}: frozen English publication changed`)
  }
  for (const [name, hash] of Object.entries(registry.source.previousPdfSha256)) {
    const path = resolve(root, 'docs/public/white-paper', name)
    if (!existsSync(path) || digest(readFileSync(path)) !== hash) errors.push(`${name}: previous publication was changed`)
  }
  for (const [name, hash] of Object.entries(registry.source.previousTexSha256 ?? {})) {
    const path = resolve(root, 'white-paper/archive/v0.9', name)
    if (!existsSync(path) || digest(readFileSync(path)) !== hash) errors.push(`${name}: archived publication source was changed`)
  }
  for (const locale of locales) {
    const state = registry.locales[locale]
    if (!state || !['current', 'pending'].includes(state.status)) { errors.push(`${locale}: incomplete publication release state`); continue }
    const prefix = locale === 'en' ? '' : `${locale}/`
    const manifest = locale === 'en' ? null : JSON.parse(read(`docs/i18n/translation-manifest.${locale}.json`))
    if (state.status === 'pending') {
      if (state.version !== registry.source.previousVersion) errors.push(`${locale}: pending publication changed version`)
      for (const [route, entry] of Object.entries(registry.source.routes)) {
        if (digest(read(`docs/pages/${prefix}${entry.source}`)) !== state.reviewedTargets[route] ||
            manifest.pages[route].sourceSha256 !== state.reviewedSources[route]) errors.push(`${route}: ${locale} pending publication changed without review`)
      }
      continue
    }
    if (state.version !== registry.source.version || !state.reviewReport) { errors.push(`${locale}: current publication lacks version/review`); continue }
    const report = JSON.parse(read(`docs/i18n/${state.reviewReport}`))
    if (report.status !== 'review-complete' || report.locale !== locale || report.version !== state.version) errors.push(`${locale}: incomplete publication review`)
    const catalog = `docs/i18n/live-service.${locale}.json`
    if (!existsSync(resolve(root, catalog)) || digest(read(catalog)) !== report.contextSha256) errors.push(`${locale}: reviewed service-context catalog changed`)
    else {
      const actual = catalogUnits(JSON.parse(read(catalog)))
      if (actual.map(([key]) => key).sort().join('|') !== requiredContext.map(([key]) => key).sort().join('|')) errors.push(`${locale}: service-context keys differ`)
      const byKey = new Map(actual)
      for (const [key, source] of requiredContext) {
        const target = byKey.get(key)
        const placeholders = (value) => (value.match(/\{[a-zA-Z]+\}/g) ?? []).sort().join('|')
        if (!target?.trim() || placeholders(target) !== placeholders(source)) errors.push(`${locale}: incomplete service-context unit ${key}`)
      }
    }
    if (locale !== 'en') {
      if (!report.units?.length || report.units.some(unit => !unit.source || !unit.translation || !unit.backTranslation) ||
          report.manualReview?.unitsReviewed !== report.units.length ||
          report.manualReview?.lowConfidenceUnitsReviewed !== report.units.filter(unit => unit.similarity < 0.45).length) errors.push(`${locale}: final publication unit review is incomplete`)
      if (digest(read(`docs/i18n/messages/${locale}.json`)) !== report.splashSha256) errors.push(`${locale}: reviewed splash catalog changed`)
    }
    for (const [route, entry] of Object.entries(registry.source.routes)) {
      const reviewed = report.pages[route]
      const target = digest(read(`docs/pages/${prefix}${entry.source}`))
      if (reviewed?.sourceSha256 !== entry.sha256 || reviewed?.sha256 !== target ||
          (manifest && (manifest.pages[route].sourceSha256 !== entry.sha256 || manifest.pages[route].locales[locale].sha256 !== target))) errors.push(`${route}: ${locale} publication review hashes are stale`)
    }
    for (const [route, entry] of Object.entries(registry.source.allPaperSources)) {
      const reviewed = report.fullPaperSources?.[route]
      const target = digest(read(`docs/pages/${prefix}${entry.source}`))
      if (reviewed?.sourceSha256 !== entry.sha256 || reviewed?.sha256 !== target ||
          (manifest && manifest.pages[route].sourceSha256 !== entry.sha256)) errors.push(`${route}: ${locale} full publication does not match the frozen English edition`)
    }
    const pdf = resolve(root, 'docs/public/white-paper', paperPdfName(state.version, locale))
    const tex = resolve(root, 'white-paper', `clc_white_paper${locale === 'en' ? '' : `_${locale}`}.tex`)
    if (!existsSync(pdf) || digest(readFileSync(pdf)) !== report.pdfSha256 ||
        !existsSync(tex) || digest(readFileSync(tex)) !== report.texSha256) errors.push(`${locale}: reviewed TeX/PDF artifact is missing or changed`)
  }
  return errors
}
