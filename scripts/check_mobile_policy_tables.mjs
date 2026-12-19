import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import {writeFileSync} from 'node:fs';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const docs=process.env.CLC_DOCS_PREVIEW_URL||'http://localhost:4173';
const locales=(process.env.CLC_TABLE_LOCALES||'en,fr,de,ar,dz,zh').split(',');
assert.ok(locales.every(locale=>/^[a-z]{2,3}(?:-[A-Za-z]{2,4})?$/.test(locale)), 'Invalid table-review locale');
const results=[];
try {
 for(const locale of locales) for(const width of [320,390]) for(const theme of ['light','dark']) {
  const context=await browser.newContext({viewport:{width,height:950},locale:locale==='en'?'en-US':locale,colorScheme:theme});
  await context.addInitScript(({locale,theme})=>{localStorage.setItem('clc.docs.locale',locale);localStorage.setItem('vocs.theme',theme)},{locale,theme});
  const page=await context.newPage();
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  await page.goto(docs+(locale==='en'?'':'/'+locale)+'/governance/privacy',{waitUntil:'networkidle'});
  await page.evaluate(async()=>{await document.fonts.ready});
  assert.equal(await page.locator('html').getAttribute('lang'),locale);
  assert.equal(await page.locator('html').getAttribute('dir'),locale==='ar'?'rtl':'ltr');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  const tables=page.locator('.vocs_Content table');assert.equal(await tables.count(),4);
  let wrapped=0,scrolled=0;
  for(const table of await tables.all()) {
   const cols=await table.locator('thead th').count();
   const geometry=await table.evaluate(e=>({client:e.clientWidth,scroll:e.scrollWidth,dir:getComputedStyle(e).direction,overflow:getComputedStyle(e).overflowX}));
   if(cols===2) {
    assert.ok(geometry.scroll<=geometry.client+1,`${locale} ${width} ${theme}: prose table scrolls`);
    const label=await table.locator('tbody tr').first().locator('td').first().boundingBox();
    assert.ok(label.width>=110,`${locale}: label column collapsed`);wrapped++;
   } else if(geometry.scroll>geometry.client+1) {
    assert.ok(['auto','scroll'].includes(geometry.overflow));
    const moved=await table.evaluate(e=>{e.scrollLeft=getComputedStyle(e).direction==='rtl'?-e.scrollWidth:e.scrollWidth;return Math.abs(e.scrollLeft)>1});
    assert.ok(moved,`${locale}: wide table cannot be panned`);scrolled++;
   }
  }
  assert.equal(wrapped,3);
  assert.deepEqual(errors,[]);
  if(width===320&&theme==='light') {
   await tables.first().scrollIntoViewIfNeeded();
   await page.screenshot({path:`/tmp/clc-mobile-policy-${locale}-${width}-${theme}.png`});
  }
  results.push({locale,width,theme,wrappedTables:wrapped,scrollableWideTables:scrolled});
  await context.close();
 }
 writeFileSync('/tmp/clc-mobile-policy-tables.json',JSON.stringify({results,errors:[]},null,2)+'\n');
 console.log(`Passed ${results.length} phone/table/script/theme checks, including actual panning of wider tables.`);
} finally {await browser.close()}
