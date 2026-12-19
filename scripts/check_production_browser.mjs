import assert from 'node:assert/strict'
import { readFileSync, writeFileSync } from 'node:fs'
import { chromium } from 'playwright'

const docs = process.env.CLC_DOCS_PREVIEW_URL || 'http://localhost:4173'
const software = process.env.CLC_SOFTWARE_PREVIEW_URL || 'http://localhost:4174'
const registry = JSON.parse(readFileSync(new URL('../docs/i18n/production-alignment.json', import.meta.url)))
const browser = await chromium.launch({ executablePath: process.env.CLC_CHROME_PATH || '/usr/bin/google-chrome', args: ['--no-sandbox'] })
const results = []
const errors = []
const softwareLinks = new Set()

try {
  for (const width of [390, 1440]) for (const theme of ['light', 'dark']) {
    for (const locale of ['en', 'fr', 'ar', 'dz', 'de', 'zh']) {
      const context = await browser.newContext({ viewport: { width, height: 950 }, locale: locale === 'en' ? 'en-US' : locale, colorScheme: theme })
      await context.addInitScript(({ locale, theme }) => {
        localStorage.setItem('clc.docs.locale', locale)
        localStorage.setItem('vocs.theme', theme)
      }, { locale, theme })
      const page = await context.newPage()
      page.on('pageerror', (error) => errors.push(String(error)))
      const routes = locale === 'en' ? Object.keys(registry.source.routes) : ['/governance/privacy', '/introduction/concepts']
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
        if (locale === 'en') {
          const links = await page.locator('.vocs_Content a[href^="https://software.cosmolocal.credit/"]').evaluateAll((elements) => elements.map((element) => element.getAttribute('href')))
          links.forEach((link) => softwareLinks.add(link))
          if (route === '/governance/privacy') {
            const content = await page.locator('.vocs_Content').innerText()
            assert.ok(content.includes('Version: 1.1') && content.includes('Email and phone are optional'))
            assert.ok(content.includes('Public profile') && content.includes('Authorized Voucher holder lists'))
            assert.ok(!content.includes('at least one email address or phone number'))
            await page.screenshot({ path: `/tmp/clc-production-privacy-${width}-${theme}.png` })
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
      await context.close()
    }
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
  writeFileSync('/tmp/clc-production-browser.json', JSON.stringify({ results, softwareLinks: [...softwareLinks], errors }, null, 2) + '\n')
  console.log(`Passed ${results.length} production page/locale/theme/viewport checks and ${softwareLinks.size} software destinations; pending English-source keyboard navigation preserves locale preference.`)
} finally { await browser.close() }
