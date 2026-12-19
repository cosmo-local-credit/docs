import assert from 'node:assert/strict'
import { readFileSync, writeFileSync } from 'node:fs'
import { chromium } from 'playwright'

const docs = process.env.CLC_DOCS_PREVIEW_URL || 'http://localhost:4173'
const software = process.env.CLC_SOFTWARE_PREVIEW_URL || 'http://localhost:4174'
const registry = JSON.parse(readFileSync(new URL('../docs/i18n/production-alignment.json', import.meta.url)))
const selected = process.env.CLC_REVIEW_LOCALE
const locales = selected ? [selected] : ['en', 'fr', 'ar', 'dz', 'de', 'zh']
const browser = await chromium.launch({ executablePath: process.env.CLC_CHROME_PATH || '/usr/bin/google-chrome', args: ['--no-sandbox'] })
const results = []
const errors = []
const softwareLinks = new Set()

try {
  for (const width of [390, 1440]) for (const theme of ['light', 'dark']) {
    for (const locale of locales) {
      const context = await browser.newContext({ viewport: { width, height: 950 }, locale: locale === 'en' ? 'en-US' : locale, colorScheme: theme })
      await context.addInitScript(({ locale, theme }) => {
        localStorage.setItem('clc.docs.locale', locale)
        localStorage.setItem('vocs.theme', theme)
      }, { locale, theme })
      const page = await context.newPage()
      page.on('pageerror', (error) => errors.push(String(error)))
      const routes = locale === 'en' || selected ? Object.keys(registry.source.routes) : ['/governance/privacy', '/introduction/concepts']
      for (const route of routes) {
        const pathname = (locale === 'en' ? '' : `/${locale}`) + route
        const response = await page.goto(docs + pathname, { waitUntil: 'networkidle' })
        assert.equal(response.status(), 200, pathname)
        await page.waitForSelector('.locale-selector__trigger:visible')
        // Vocs emits the canonical production base; preview tests exercise
        // navigation on their local origin, as the publication smoke test does.
        await page.evaluate(async () => {
          const base = document.querySelector('base')
          if (base) base.href = location.origin + '/'
          await document.fonts.ready
        })
        assert.equal(await page.locator('html').getAttribute('lang'), locale)
        assert.equal(await page.locator('html').getAttribute('dir'), locale === 'ar' ? 'rtl' : 'ltr')
        assert.equal(await page.locator('html').evaluate((element) => element.classList.contains('dark')), theme === 'dark')
        assert.equal(await page.locator('h1').count(), 1)
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `${pathname} ${width}: overflow`)
        const links = await page.locator('.vocs_Content a[href^="https://software.cosmolocal.credit/"]').evaluateAll((elements) => elements.map((element) => element.getAttribute('href')))
        links.forEach((link) => softwareLinks.add(link))
        if (locale === 'en') {
          if (route === '/governance/privacy') {
            const content = await page.locator('.vocs_Content').innerText()
            assert.ok(content.includes('Version: 1.1') && content.includes('Email and phone are optional'))
            assert.ok(content.includes('Public profile') && content.includes('Authorized Voucher holder lists'))
            assert.ok(!content.includes('at least one email address or phone number'))
            await page.screenshot({ path: `/tmp/clc-production-privacy-${width}-${theme}.png` })
          }
        } else if (registry.locales[locale].status === 'current') {
          assert.equal(await page.locator('[data-production-update="pending"]').count(), 0)
          if (route === '/governance/privacy') {
            const english = page.locator('.vocs_Content a[data-english-source="true"][href="/governance/privacy"]')
            assert.equal(await english.count(), 1)
            assert.equal(await english.getAttribute('hreflang'), 'en')
            const tables = page.locator('.vocs_Content table')
            const source = readFileSync(new URL('../docs/pages/governance/privacy.md', import.meta.url), 'utf8')
            const expectedTables = (source.match(/^\|[^\n]*\n\|\s*---/gm) ?? []).length
            assert.equal(await tables.count(), expectedTables)
            await page.screenshot({ path: `/tmp/clc-production-${locale}-privacy-${width}-${theme}.png`, fullPage: false })
            for (const table of await tables.all()) {
              const box = await table.boundingBox()
              assert.ok(box.width <= width + 1, `${locale}: Privacy table exceeds viewport`)
              const geometry = await table.evaluate(element => ({ client: element.clientWidth, scroll: element.scrollWidth, overflow: getComputedStyle(element).overflowX }))
              if (geometry.scroll > geometry.client + 1) assert.ok(['auto', 'scroll'].includes(geometry.overflow), `${locale}: clipped table is not scrollable`)
              const columns = await table.locator('thead tr th').count()
              if (width <= 720 && columns === 2) {
                assert.ok(geometry.scroll <= geometry.client + 1, `${locale}: prose table requires horizontal scrolling`)
                const label = await table.locator('tbody tr').first().locator('td').first().boundingBox()
                assert.ok(label.width >= 110, `${locale}: prose table label column is too narrow`)
              }
            }
            if (width < 1081) {
              await tables.first().scrollIntoViewIfNeeded()
              await page.screenshot({ path: `/tmp/clc-production-${locale}-privacy-table-${width}-${theme}.png`, fullPage: false })
            }
            await english.focus()
            await page.keyboard.press('Enter')
            await page.waitForSelector('html[lang="en"]')
            assert.equal(await page.evaluate(() => localStorage.getItem('clc.docs.locale')), locale, 'English source visit overwrote saved language')
            await page.goto(docs + pathname, { waitUntil: 'networkidle' })
            await page.evaluate(() => { const base = document.querySelector('base'); if (base) base.href = location.origin + '/' })
          }
          if (route === '/introduction/concepts') {
            const headings = page.locator('h2[id], h2 .vocs_Heading_slugTarget[id]')
            const id = await headings.last().getAttribute('id')
            await page.goto(docs + pathname + '#' + encodeURIComponent(id), { waitUntil: 'networkidle' })
            assert.equal(decodeURIComponent(new URL(page.url()).hash.slice(1)), id)
          }
        } else {
          const note = page.locator('[data-production-update="pending"]')
          assert.equal(await note.count(), 1)
          assert.equal(await note.getAttribute('lang'), 'en')
          const english = note.locator(`a[href="${route}"]`)
          assert.equal(await english.getAttribute('hreflang'), 'en')
          assert.equal(await english.getAttribute('data-english-source'), 'true')
          await english.evaluate((element) => element.focus())
          await page.keyboard.press('Enter')
          await page.waitForSelector('html[lang="en"]')
          assert.equal(new URL(page.url()).pathname.replace(/\/$/, ''), route)
          assert.equal(await page.evaluate(() => localStorage.getItem('clc.docs.locale')), locale, 'English source visit overwrote the saved locale')
        }
        results.push({ site: 'docs', locale, route, width, theme })
      }
      if (selected) {
        if (width <= 1080) await page.locator('.site-controls__mobile-actions button[aria-haspopup="dialog"]').click()
        else await page.locator('.vocs_DesktopSearch_search').click()
        const input = page.locator('input[type="search"],input.vocs_SearchDialog_searchInput').first()
        await input.waitFor({ state: 'visible' })
        await input.fill(process.env.CLC_REVIEW_QUERY || 'Grassroots')
        await page.waitForFunction(() => document.querySelectorAll('[role="dialog"] ul[role="listbox"] > li > a[href]').length > 0)
        const hrefs = await page.locator('[role="dialog"] ul[role="listbox"] > li > a[href]').evaluateAll(elements => elements.map(element => element.getAttribute('href')))
        assert.ok(hrefs.every(href => href.startsWith(`/${locale}/`)), `${locale}: mixed-language search`)
        await page.keyboard.press('Escape')
        assert.equal(await page.evaluate(() => localStorage.getItem('clc.docs.locale')), locale)
        assert.equal(await page.evaluate(() => localStorage.getItem('vocs.theme')), theme)
      }
      await context.close()
    }
    // A locale changes participant copy, not the already reviewed software
    // site's UI. Verify every emitted software link/anchor below instead of
    // repeating its six browser journeys for every language and theme.
    if (selected) continue
    const context = await browser.newContext({ viewport: { width, height: 950 }, colorScheme: theme })
    const page = await context.newPage()
    page.on('pageerror', (error) => errors.push(String(error)))
    for (const route of ['/contracts/pools', '/contracts/routing', '/core-api/authentication', '/core-api/resources-and-visibility', '/core-api/messaging', '/eth-indexer/']) {
      const response = await page.goto(software + route, { waitUntil: 'networkidle' })
      assert.equal(response.status(), 200, route)
      assert.equal(await page.locator('h1').count(), 1)
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `software ${route} ${width}: overflow`)
      results.push({ site: 'software', route, width, theme })
    }
    await page.screenshot({ path: `/tmp/clc-production-software-${width}-${theme}.png` })
    await context.close()
  }
  const context = await browser.newContext()
  for (const href of softwareLinks) {
    const target = new URL(href)
    const response = await context.request.get(software + target.pathname)
    assert.equal(response.status(), 200, href)
    if (target.hash) assert.ok((await response.text()).includes(`id="${decodeURIComponent(target.hash.slice(1))}"`), `missing software anchor ${href}`)
  }
  await context.close()
  assert.deepEqual(errors, [])
  const record = JSON.stringify({ results, softwareLinks: [...softwareLinks], errors,
    searchQuery: selected ? process.env.CLC_REVIEW_QUERY || 'Grassroots' : null }, null, 2) + '\n'
  writeFileSync('/tmp/clc-production-browser.json', record)
  if (selected) writeFileSync(`/tmp/clc-production-${selected}-browser.json`, record)
  console.log(`Passed ${results.length} production page/locale/theme/viewport checks and ${softwareLinks.size} software destinations; ${selected ? `${selected} locale-isolated search and persistent settings verified` : 'English-source keyboard navigation preserves locale preference'}.`)
} finally { await browser.close() }
