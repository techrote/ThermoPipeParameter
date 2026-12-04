// Run after installing Playwright and its Chromium and Firefox browsers.
import { chromium, firefox } from 'playwright';
import {fileURLToPath,pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
const url=pathToFileURL(fileURLToPath(new URL('../thermopipe_thermal_workbench.html',import.meta.url))).href;
const engines={chromium,firefox};
const selected=process.env.BROWSER_ENGINE;
if(selected&&!engines[selected])throw Error('Unknown BROWSER_ENGINE');
for(const engine of selected?[engines[selected]]:[chromium,firefox]){
 const browser=await engine.launch({headless:true});
 try{
  const ctx=await browser.newContext({offline:true,acceptDownloads:true});
  const page=await ctx.newPage(),errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(url);
  assert.match(await page.locator('#status').innerText(),/Computed/);
  const results=await page.evaluate(()=>window.ThermoWorkbench.tests());
  assert.ok(results.every(x=>x.pass));
  assert.equal(await page.locator('#properties tbody tr').count(),11);
  await page.locator('#field-temperature').fill('101');
  await page.getByRole('button',{name:'Run analysis'}).click();
  assert.match(await page.locator('#status').innerText(),/Unavailable/);
  assert.ok(await page.locator('#report').isDisabled());
  await page.getByRole('button',{name:'Reset'}).click();
  const dl=page.waitForEvent('download');await page.locator('#save').click();
  const download=await dl;const path=await download.path();assert.ok(path);
  await page.locator('#load').setInputFiles(path);
  await page.waitForFunction(()=>document.querySelector('#status').textContent.startsWith('Computed'));
  const csv=page.waitForEvent('download');await page.locator('#csv').click();assert.equal((await csv).suggestedFilename(),'thermal-transient.csv');
  assert.deepEqual(errors,[]);
  console.log(engine.name(),'PASS offline startup, numerical assertions, domain refusal, config round-trip and CSV export');
 }finally{await browser.close();}
}
