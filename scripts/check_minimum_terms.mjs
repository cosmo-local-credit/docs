import assert from 'node:assert/strict'
import { existsSync, readFileSync } from 'node:fs'

const read = file => readFileSync(file, 'utf8')
const locales = JSON.parse(read('docs/i18n/production-locales.json')).current
const marker = 'id="minimum-voucher-and-pool-terms"'
for (const locale of new Set(['en', ...locales])) {
  const prefix = locale === 'en' ? '' : locale + '/'
  const html = read('docs/dist/' + prefix + 'governance/terms/index.html')
  assert.equal(html.split(marker).length, 2, 'Expected one supplement for ' + locale)
  const start = html.indexOf(marker)
  const end = html.indexOf('</section>', start)
  const supplement = html.slice(start, end)
  const section2 = html.indexOf('id="2-')
  const section3 = html.indexOf('id="3-')
  assert.ok(section2 > 0 && section2 < start && end > start && end < section3, locale)
  for (const text of ['lang="en"', 'Minimum Voucher and Pool Terms', '28 December 2026',
    'the minimum terms prevail', 'Previously acquired rights', 'Section 24']) {
    assert.ok(supplement.includes(text), locale + ' missing ' + text)
  }
  for (const kind of ['voucher', 'pool']) {
    const url = '/governance/' + kind + '-terms/v1/'
    assert.ok(supplement.includes('href="' + url + '"'), locale + ' missing ' + url)
    assert.ok(existsSync('docs/dist' + url + 'index.html'))
    assert.ok(!read('docs/dist' + url + 'index.html').includes(marker))
  }
}
console.log('Verified the dated supplement after Section 2 and both minimum terms links.')
