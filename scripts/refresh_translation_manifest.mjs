#!/usr/bin/env node

import { createHash } from 'node:crypto'
import { readFileSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { keepsPreviousSoftwareSource, softwareDocsRollout } from './software_reference_rollout.mjs'
import { keepsPreviousPaperSource } from './white_paper_release.mjs'
import { keepsPreviousProductionSource } from './production_alignment.mjs'

const root = resolve(import.meta.dirname, '..')
const locale = process.argv[2] ?? 'fr'
const manifestPath = join(root, `docs/i18n/translation-manifest.${locale}.json`)
const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'))
const glossary = JSON.parse(readFileSync(join(root, 'docs/i18n/glossary.json'), 'utf8'))
const englishReviewRollout = JSON.parse(
  readFileSync(join(root, 'docs/i18n/english-review-rollout.json'), 'utf8'),
)
const sha256 = (value) => createHash('sha256').update(value).digest('hex')

manifest.sourceAppCommit = glossary.sourceAppCommit

for (const [route, entry] of Object.entries(manifest.pages)) {
  const english = readFileSync(join(root, 'docs/pages', entry.source), 'utf8')
  const translated = readFileSync(join(root, 'docs/pages', locale, entry.source), 'utf8')
  const pendingEnglishReview = !softwareDocsRollout.source.routes[route] &&
    englishReviewRollout.locales[locale]?.status === 'pending' &&
    englishReviewRollout.source.routes[route]
  if (!pendingEnglishReview && !keepsPreviousProductionSource(locale, route) && !keepsPreviousSoftwareSource(locale, route) && !keepsPreviousPaperSource(locale, route)) entry.sourceSha256 = sha256(english)
  entry.locales[locale].sha256 = sha256(translated)
}

writeFileSync(manifestPath, `${JSON.stringify(manifest, null, 2)}\n`)
console.log(`Refreshed source and ${locale} hashes for ${Object.keys(manifest.pages).length} pages.`)
