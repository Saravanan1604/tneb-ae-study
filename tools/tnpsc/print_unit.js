// One unit review HTML -> PDF with the TNEB-book footer. Usage: node tools/tnpsc/print_unit.js IN.html OUT.pdf "Unit 5: Electrical Machines"
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const [inp, out, label] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="font:7pt 'DejaVu Sans',sans-serif;color:#5b6b85;width:100%;padding:0 11mm;display:flex;justify-content:space-between"><span>${label.startsWith('Paper I') ? 'TNPSC AE' : 'TNPSC AE (EEE)'} — Study Book · ${label}</span><b style="color:#2b3a55;font-size:8pt" class="pageNumber"></b></div>` });
  console.log(out, (fs.statSync(out).size / 1e6).toFixed(1) + ' MB');
  await b.close();
})();
