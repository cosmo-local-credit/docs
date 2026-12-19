import assert from 'node:assert/strict'
import { readFileSync, writeFileSync } from 'node:fs'
import { chromium } from 'playwright'

const origin = process.env.CLC_DOCS_PREVIEW_URL || 'http://127.0.0.1:43217'
const registry = JSON.parse(readFileSync('docs/i18n/production-alignment.json'))
const locales = Object.keys(registry.locales)
const results = { date: '19 December 2026', docsCommit: 'uncommitted completion candidate', softwareCommit: '3cb4f439539f51551a28d1ef7c371124b98aefc3', routes: [], software: [], errors: [] }
results.mobile = []
const save = () => writeFileSync('/tmp/clc-candidate-docs-verification.json', JSON.stringify(results, null, 2) + '\n')
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] })
try {
  for (const [index, locale] of locales.entries()) {
    const theme = index % 2 ? 'dark' : 'light'
    const context = await browser.newContext({ viewport: { width: 1440, height: 950 }, locale: locale === 'en' ? 'en-US' : locale, colorScheme: theme })
    await context.addInitScript(({locale,theme}) => { localStorage.setItem('clc.docs.locale', locale); localStorage.setItem('vocs.theme', theme) }, {locale,theme})
    const page = await context.newPage()
    page.on('pageerror', error => results.errors.push({locale, error: String(error)}))
    for (const route of ['/', '/governance/privacy', '/governance/terms']) {
      const pathname = (locale === 'en' ? '' : '/' + locale) + route
      const response = await page.goto(origin + pathname, {waitUntil: 'networkidle', timeout: 45000})
      assert.equal(response.status(), 200, pathname)
      await page.waitForSelector('.locale-selector__trigger:visible')
      await page.evaluate(() => { const base = document.querySelector('base'); if (base) base.href = location.origin + '/' })
      assert.equal(await page.locator('html').getAttribute('lang'), locale)
      assert.equal(await page.locator('html').getAttribute('dir'), locale === 'ar' ? 'rtl' : 'ltr')
      assert.equal(await page.locator('html').evaluate(e => e.classList.contains('dark')), theme === 'dark')
      assert.equal(await page.locator('h1').count(), 1)
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1))
      if (route !== '/') {
        assert.ok((await page.locator('.vocs_Content').innerText()).includes('1.1'))
        if (locale !== 'en' && await page.locator(`.vocs_Content a[data-english-source="true"][href="${route}"][hreflang="en"]`).count() !== 1) results.errors.push({locale, route, error: "Controlling-English link is missing from the rendered page"})
        if (route.endsWith('privacy')) {
          assert.equal(await page.locator('[data-production-update="pending"]').count(), 0)
          assert.equal(await page.locator('.vocs_Content table').count(), 4)
          if (locale === 'en') assert.ok((await page.locator('.vocs_Content').innerText()).includes('19 December 2026'))
        }
      }
      results.routes.push({locale, pathname, status: response.status(), theme, lang: locale, direction: locale === 'ar' ? 'rtl' : 'ltr'})
      save()
    }
    if (locale !== 'en') {
      const source = page.locator('.vocs_Content a[data-english-source="true"][href="/governance/terms"]')
      await source.focus(); await page.keyboard.press('Enter'); await page.waitForSelector('html[lang="en"]')
      assert.equal(await page.evaluate(() => localStorage.getItem('clc.docs.locale')),locale,'Source visit changed saved locale')
      results.routes[results.routes.length-1].englishSourceKeyboard = true
      await page.goto(origin+'/'+locale+'/governance/terms',{waitUntil:'networkidle'})
      await page.evaluate(() => { const base = document.querySelector('base'); if (base) base.href = location.origin + '/' })
    }
    await page.locator('.vocs_DesktopSearch_search').click()
    const input = page.locator('input[type="search"],input.vocs_SearchDialog_searchInput').first()
    await input.fill('Grassroots')
    await page.waitForFunction(() => document.querySelectorAll('[role="dialog"] ul[role="listbox"] > li > a[href]').length > 0)
    const hrefs = await page.locator('[role="dialog"] ul[role="listbox"] > li > a[href]').evaluateAll(es => es.map(e => e.getAttribute('href')))
    assert.ok(hrefs.every(href => locale === 'en' ? !/^\/(?:ar|zh|dz|de|es|fil|fr|hi|it|nl|pt|sr|uk|sw)(?:\/|-)/.test(href) : href.startsWith('/'+locale+'/')), 'Mixed-language search')
    results.routes[results.routes.length-1].localizedSearch = true
    save()
    await context.close()
    console.log(locale + ': candidate splash, Privacy v1.1, Terms v1.1, theme and localized search verified')
  }
  for (const locale of ['ar', 'dz', 'hi', 'zh-Hant', 'de', 'uk', 'fr', 'fil', 'nl-BE']) {
    for (const theme of ['light', 'dark']) {
      const context = await browser.newContext({viewport: {width: 320, height: 900}, locale, colorScheme: theme})
      await context.addInitScript(({locale, theme}) => {
        localStorage.setItem('clc.docs.locale', locale)
        localStorage.setItem('vocs.theme', theme)
      }, {locale, theme})
      const page = await context.newPage()
      page.on('pageerror', error => results.errors.push({locale, viewport: 320, error: String(error)}))
      for (const route of ['/governance/terms', '/governance/privacy', '/white-paper']) {
        const response = await page.goto(origin + '/' + locale + route, {waitUntil: 'networkidle'})
        assert.equal(response.status(), 200)
        await page.waitForSelector('.locale-selector__trigger:visible')
        await page.evaluate(async () => {
          const base = document.querySelector('base'); if (base) base.href = location.origin + '/'
          await document.fonts.ready
        })
        assert.equal(await page.locator('html').getAttribute('lang'), locale)
        assert.equal(await page.locator('html').getAttribute('dir'), locale === 'ar' ? 'rtl' : 'ltr')
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `${locale} mobile ${route}: horizontal overflow`)
        if (route === '/governance/terms') {
          const menu = page.locator('.mobile-site-navigation > button')
          await menu.focus(); await page.keyboard.press('Enter')
          await page.waitForSelector('.mobile-site-navigation__panel:visible')
          const home = page.locator('.mobile-site-navigation__home')
          assert.equal(new URL(await home.getAttribute('href'), origin).pathname, '/' + locale + '/')
          assert.equal(await home.innerText(), 'Cosmo-Local Credit')
          assert.equal(await page.locator('.mobile-site-navigation__panel a[aria-current="page"]').count(), 1)
          await page.keyboard.press('Escape')
          await page.waitForFunction(() => document.activeElement === document.querySelector('.mobile-site-navigation > button'))
          const language = page.locator('.locale-selector__trigger:visible')
          await language.focus(); await page.keyboard.press('Enter')
          await page.waitForSelector('.locale-selector__menu:visible')
          assert.equal(await page.locator('.locale-selector__menu [role="option"]').count(), 17)
          await page.waitForFunction(() => document.activeElement?.classList.contains('locale-selector__menu'))
          await page.keyboard.press('ArrowDown'); await page.keyboard.press('Escape')
          await page.waitForFunction(() => document.activeElement === document.querySelector('.site-controls--mobile .locale-selector__trigger'))
          // Escape also works if focus is on the trigger while the list is open.
          await page.keyboard.press('Enter')
          await page.waitForFunction(() => document.activeElement?.classList.contains('locale-selector__menu'))
          await language.focus(); await page.keyboard.press('Escape')
          await page.waitForFunction(() => !document.querySelector('.locale-selector__menu') && document.activeElement === document.querySelector('.site-controls--mobile .locale-selector__trigger'))
          const outline = page.locator('.mobile-page-outline__trigger')
          await outline.click()
          await page.waitForSelector('.mobile-page-outline__panel:visible')
          const entry = page.locator('.mobile-page-outline__panel a').nth(1)
          const anchor = new URL(await entry.getAttribute('href'), origin).hash
          await entry.click()
          await page.waitForFunction(hash => location.hash === hash, anchor)
          assert.equal(await page.locator('.mobile-page-outline__panel').count(), 0)
          await page.evaluate(() => window.scrollTo(0, 1200))
          await page.waitForFunction(() => Math.abs(document.querySelector('.site-controls--mobile').getBoundingClientRect().top) < 2)
        }
        if (route === '/governance/privacy') {
          assert.equal(await page.locator('.vocs_Content table').count(), 4)
          await page.locator('.vocs_Content table').first().scrollIntoViewIfNeeded()
          await page.screenshot({path: `/tmp/clc-completion-${locale}-privacy-320-${theme}.png`, fullPage: false})
        }
        if (route === '/white-paper') {
          const note = page.locator('[data-production-update="publication"]')
          assert.equal(await note.getAttribute('lang'), locale)
          assert.equal(await note.getAttribute('dir'), locale === 'ar' ? 'rtl' : 'ltr')
          const destination = await note.locator('a').first().getAttribute('href')
          assert.ok(destination.startsWith('/' + locale + '/introduction/concepts#'))
          await note.scrollIntoViewIfNeeded()
          await page.screenshot({path: `/tmp/clc-completion-${locale}-paper-320-${theme}.png`, fullPage: false})
        }
        assert.equal(await page.evaluate(() => localStorage.getItem('clc.docs.locale')), locale)
        assert.equal(await page.locator('html').evaluate(e => e.classList.contains('dark')), theme === 'dark')
        results.mobile.push({locale, pathname: '/' + locale + route, width: 320, theme, status: 'passed'})
        save()
      }
      await context.close()
    }
    console.log(`${locale}: narrow mobile Terms, Privacy, localized paper notes, menus, outline and focus verified in both themes`)
  }
  const links = new Set()
  for (const {source} of Object.values(registry.source.routes)) {
    const text = readFileSync('docs/pages/'+source, 'utf8')
    for (const match of text.matchAll(/https:\/\/software\.cosmolocal\.credit\/[^\s)"<>]+/g)) links.add(match[0])
  }
  const page = await browser.newPage()
  for (const url of links) {
    const response = await page.goto(url,{waitUntil:'domcontentloaded', timeout:45000})
    assert.equal(response.status(),200,url)
    const anchor = decodeURIComponent(new URL(url).hash.slice(1))
    if (anchor) assert.ok(await page.evaluate(id => Boolean(document.getElementById(id)),anchor),url)
    results.software.push({url,status:response.status(),anchor: anchor || null});save()
  }
  assert.deepEqual(results.errors, [])
  results.status = 'passed';save()
  console.log('Verified '+results.routes.length+' candidate routes, '+locales.length+' locale-isolated searches, '+results.mobile.length+' narrow mobile checks and '+results.software.length+' software destinations.')
} catch(error) {
  results.status = 'failed';results.failure = String(error);save();throw error
} finally { await browser.close() }
