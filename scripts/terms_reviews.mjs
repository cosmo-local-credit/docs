import { createHash } from 'node:crypto'
import { existsSync, readFileSync } from 'node:fs'
import { resolve } from 'node:path'

const root = resolve(import.meta.dirname, '..')
const read = path => readFileSync(resolve(root, path), 'utf8')
const hash = text => createHash('sha256').update(text).digest('hex')
const linesWithoutNotice = text => {
  const lines = text.replace(/\n$/, '').split('\n')
  if (!lines[2]?.startsWith('> **')) throw new Error('Controlling-English notice missing')
  lines.splice(2, 2)
  return lines
}

export function validateTermsReview(locale, report) {
  const errors = []
  const check = (value, message) => { if (!value) errors.push(`${locale}: ${message}`) }
  const source = read('docs/pages/governance/terms.md')
  const target = read(`docs/pages/${locale}/governance/terms.md`)
  const manifest = JSON.parse(read(`docs/i18n/translation-manifest.${locale}.json`)).pages['/governance/terms']
  check(report.status === 'review-complete' && report.locale === locale, 'Terms follow-up review incomplete')
  check(report.sourceSha256 === hash(source), 'Approved English Terms source changed')
  check(report.sha256 === hash(target), 'Reviewed Terms target changed')
  check(manifest.locales[locale].sha256 === report.sha256, 'Terms manifest target differs from its review')
  check(manifest.sourceSha256 === report.reviewedBodySourceSha256, 'Terms body source cannot be refreshed by a notice-only review')
  const snapshot = JSON.parse(read(report.previousTarget))
  check(hash(snapshot.text) === snapshot.sha256 && snapshot.sha256 === report.previousSha256, 'Previous Terms text was not preserved exactly')
  const notice = target.split('\n')[2]
  check(notice === report.notice.after && snapshot.text.split('\n')[2] === report.notice.before, 'Terms notice evidence changed')
  check(notice.includes('](/governance/terms)') && !notice.includes('<a '), 'English-source link must render as Markdown')
  const ui = JSON.parse(read(`docs/i18n/ui/${locale}.json`)).legal
  check(notice.startsWith(`> **${ui.translationTitle.replace(/\.$/, '')}`), 'Terms notice must use the reviewed convenience title')
  const current = linesWithoutNotice(target), previous = linesWithoutNotice(snapshot.text)
  if (report.scope === 'notice-only') {
    check(JSON.stringify(current) === JSON.stringify(previous), 'A notice-only review changed the legal body')
    check(report.manualReview?.legalBodyUnchanged === true, 'Legal body preservation not reviewed')
  } else if (report.scope === 'approved-source-reconciliation') {
    check(report.reviewedBodySourceSha256 === hash(source), 'Reconciled Terms must follow the approved current English body')
    const original = JSON.parse(read(report.previousSource))
    check(hash(original.text) === original.sha256 && original.sha256 === report.previousSourceSha256, 'Previous English Terms source changed')
    const english = source.replace(/\n$/, '').split('\n'), before = original.text.replace(/\n$/, '').split('\n')
    check(current.length === english.length && report.lineOrigins?.length === english.length, 'Terms line coverage differs')
    const covered = new Set()
    for (const [index, origin] of (report.lineOrigins ?? []).entries()) {
      if (origin.previousLine) {
        check(english[index] === before[origin.previousLine-1] && current[index] === previous[origin.previousLine-1], `Retained Terms line ${index+1} changed`)
      } else if (origin.blank) {
        check(!english[index]?.trim() && !current[index]?.trim(), `Terms blank line ${index+1} changed`)
      } else {
        const unit = report.units?.[origin.unit]
        covered.add(origin.unit)
        check(unit?.source === english[index] && unit?.translation === current[index], `Terms unit ${index+1} differs from reviewed text`)
        check(Boolean(unit?.backTranslation?.trim() && unit?.reviewDecision?.trim()), `Terms unit ${index+1} is unreviewed`)
      }
    }
    check(covered.size === report.units?.length && report.manualReview?.unitsReviewed === report.units?.length, 'Terms units are not completely reviewed')
    check(report.manualReview?.lowConfidenceUnitsReviewed === report.units?.filter(u => u.similarity < .45).length, 'Terms checking-model discrepancies are not adjudicated')
  } else check(false, 'Unknown Terms follow-up scope')
  return errors
}

export function reviewedTermsSuccessor(name, predecessor, actual) {
  const match = name.match(/^docs\/pages\/([^/]+)\/governance\/terms\.md$/)
  if (!match) return false
  const path = `docs/i18n/terms-review.${match[1]}.json`
  if (!existsSync(resolve(root,path))) return false
  try {
    const report = JSON.parse(read(path))
    return report.previousSha256 === predecessor && report.sha256 === actual && validateTermsReview(match[1], report).length === 0
  } catch { return false }
}
