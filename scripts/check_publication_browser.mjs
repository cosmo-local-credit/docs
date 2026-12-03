import { chromium } from 'playwright'
import fs from 'node:fs'
import assert from 'node:assert/strict'
const locale=process.argv[2]||'en',prefix=locale==='en'?'':'/'+locale,origin=process.env.CLC_DOCS_PREVIEW_URL||'http://localhost:4173';
const browser=await chromium.launch({executablePath:process.env.CLC_CHROME_PATH||'/usr/bin/google-chrome',args:['--no-sandbox']});const checks=[],errors=[]
const catalog=JSON.parse(fs.readFileSync(new URL('../docs/i18n/messages/'+locale+'.json',import.meta.url),'utf8'));
try{for(const width of [390,1440])for(const theme of ['light','dark']){
 const context=await browser.newContext({viewport:{width,height:950},locale:locale==='en'?'en-US':locale,colorScheme:theme});
 await context.addInitScript(({locale,theme})=>{localStorage.setItem('clc.docs.locale',locale);localStorage.setItem('vocs.theme',theme)},{locale,theme});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(String(e)));
 for(const route of ['/','/introduction/getting-started','/protocol/overview','/governance/mechanics','/white-paper','/white-paper/executive-summary','/white-paper/chapter-17-legal-compliance-note','/white-paper/archive']){
  const response=await page.goto(origin+prefix+route,{waitUntil:'networkidle'});assert.equal(response.status(),200);await page.waitForSelector('.locale-selector__trigger:visible');
  await page.evaluate(async()=>{const b=document.querySelector('base');if(b)b.href=location.origin+'/';await document.fonts.ready});
  assert.equal(await page.locator('html').getAttribute('lang'),locale);assert.equal(await page.locator('html').getAttribute('dir'),locale==='ar'?'rtl':'ltr');
  assert.equal(await page.locator('html').evaluate(e=>e.classList.contains('dark')),theme==='dark');assert.equal(await page.locator('h1').count(),1);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${locale} ${width}: overflow ${route}`);
  if(route==='/'){
   assert.equal(await page.locator('.about-overview__actions a').count(),4);assert.equal(await page.locator('.about-overview__attribution a').getAttribute('href'),'https://grassecon.org');
   assert.ok((await page.locator('.about-footer').innerText()).includes(catalog.footer.lineage),'translated copyright missing');
   const box=await page.locator('.about-overview h1').boundingBox();assert.ok(box.x>=0&&box.x+box.width<=width+1&&box.height<150,`${locale}: clipped title`);
  }else{
   const text=await page.locator('.vocs_Content').first().innerText();assert.ok(!text.includes('**'),`${locale}: raw emphasis ${route}`);
   if(route.startsWith('/white-paper')&&route!=='/white-paper/archive'){
    const note=page.locator('[data-live-service-context="true"]');assert.equal(await note.count(),1);assert.equal(await note.locator('a[href="https://grassecon.org"]').count(),1);
    await page.emulateMedia({media:'print'});assert.equal(await note.evaluate(e=>getComputedStyle(e).display),'none');await page.emulateMedia({media:'screen'});
    if(route==='/white-paper'){const name='Cosmo-Local-Credit-CLC-White-Paper-v1.00'+(locale==='en'?'':'-'+locale)+'.pdf';assert.equal(await page.locator('.vocs_Content a[href="/white-paper/'+name+'"]').count(),1);const pdf=await context.request.get(origin+'/white-paper/'+name);assert.equal(pdf.status(),200);assert.ok((await pdf.body()).subarray(0,5).toString()==='%PDF-')}
   }else if(route==='/white-paper/archive')assert.equal(await page.locator('[data-live-service-context]').count(),0);
   else assert.ok(await page.locator('.vocs_Content a[href="https://grassecon.org"]').count());
  }
  if(['/','/white-paper','/governance/mechanics'].includes(route))await page.screenshot({path:`/tmp/clc-v1-${locale}-${route==='/'?'home':route.split('/').pop()}-${width}-${theme}.png`});
 }
 if(width<1081)await page.locator('.site-controls__mobile-actions button[aria-haspopup="dialog"]').click();else await page.locator('.vocs_DesktopSearch_search').click();
 const input=page.locator('input[type="search"],input.vocs_SearchDialog_searchInput').first();await input.waitFor({state:'visible'});await input.fill('Grassroots');
 await page.waitForFunction(()=>document.querySelectorAll('[role="dialog"] ul[role="listbox"] > li > a[href]').length>0);
 const hrefs=await page.locator('[role="dialog"] ul[role="listbox"] > li > a[href]').evaluateAll(es=>es.map(e=>e.getAttribute('href')));assert.ok(hrefs.every(h=>locale==='en'?!/^\/(?:fr|es|pt|it|sw|de|uk|sr|ar|dz|nl|hi|zh|fil)(?:\/|-)/.test(h):h.startsWith(prefix+'/')),'mixed language search');await page.keyboard.press('Escape');
 checks.push({width,theme,pages:8,localizedSearch:true,matchingPdf:true,printExclusion:true,overflow:false});await context.close();
}assert.deepEqual(errors,[]);fs.writeFileSync(`/tmp/clc-v1-${locale}-browser.json`,JSON.stringify({locale,checks,errors},null,2)+'\n');console.log(`${locale}: 32 page/theme/viewport checks; localized search and v1.00 PDF passed.`)}finally{await browser.close()}
