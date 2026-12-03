import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { resolve } from 'node:path'

const root = resolve(import.meta.dirname, '..')
const read = (path) => readFileSync(resolve(root, path), 'utf8')
const rollout = JSON.parse(read('docs/i18n/software-docs-rollout.json'))
const publication = JSON.parse(read('docs/i18n/white-paper-release.json'))
const home = read('docs/dist/index.html')
const homeText = home.replace(/<[^>]*>/g, '')
assert.ok(home.includes('Cosmo-Local Credit is live.'), 'Splash must identify the live App')
assert.ok(home.includes('about-overview__attribution'), 'Splash operator attribution missing')
assert.ok(home.includes('href="https://grassecon.org"'), 'GEF organization link missing')
assert.ok(homeText.includes('Original CLC software © 2026 Grassroots Economics Foundation.'), 'Software copyright attribution missing')

let chapters = 0
for (const file of readdirSync(resolve(root, 'docs/pages/white-paper'))) {
  if (!/\.mdx?$/.test(file) || file === 'archive.md') continue
  const slug = file.replace(/\.mdx?$/, '')
  const path = slug === 'index' ? 'white-paper' : `white-paper/${slug}`
  const html = read(`docs/dist/${path}/index.html`)
  assert.ok(html.includes('data-live-service-context="true"'), `${path}: live/proposed reading context missing`)
  assert.ok(html.includes('href="https://cosmolocal.credit"') && html.includes('href="https://grassecon.org"'), `${path}: App/GEF context links missing`)
  chapters++
}
assert.ok(!read('docs/dist/white-paper/archive/index.html').includes('data-live-service-context="true"'), 'Archived publication must retain its historical context')
const archive = read('docs/dist/white-paper/archive/index.html')
for (const name of Object.keys(publication.source.previousPdfSha256)) {
  assert.ok(archive.includes(`href="https://docs.cosmolocal.credit/white-paper/${name}"`), `${name}: prior edition is not linked in the rendered archive`)
}
for (const locale of Object.keys(rollout.locales).filter((locale) => locale !== 'en')) {
  const html = read(`docs/dist/${locale}/white-paper/index.html`)
  assert.ok(html.includes('software-reference-note'), `${locale}: previously reviewed note disappeared`)
  assert.equal(html.includes('data-live-service-context="true"'), publication.locales[locale].status === 'current', `${locale}: live context differs from publication review state`)
  if (publication.locales[locale].status === 'current') {
    const catalog = JSON.parse(read(`docs/i18n/messages/${locale}.json`))
    const splash = read(`docs/dist/${locale}/index.html`)
    assert.ok(splash.replace(/<[^>]*>/g, '').includes(catalog.footer.lineage), `${locale}: translated copyright missing from splash`)
    assert.ok(splash.includes('about-overview__attribution') && splash.includes('href="https://grassecon.org"'), `${locale}: localized operator byline missing`)
    assert.ok(html.includes(`href="/white-paper/Cosmo-Local-Credit-CLC-White-Paper-v1.00-${locale}.pdf"`), `${locale}: emitted download does not match its current PDF`)
    for (const file of readdirSync(resolve(root, 'docs/pages/white-paper'))) {
      if (!/\.mdx?$/.test(file) || file === 'archive.md') continue
      const slug = file.replace(/\.mdx?$/, '')
      const path = slug === 'index' ? `${locale}/white-paper` : `${locale}/white-paper/${slug}`
      assert.ok(read(`docs/dist/${path}/index.html`).includes('data-live-service-context="true"'), `${path}: reviewed localized context missing`)
    }
  }
}
console.log(`Verified live-service attribution on the splash and ${chapters} English White Paper pages; localized context follows each reviewed publication.`)
