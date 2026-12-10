// HTML volumes -> PDF. Usage: node tools/tnpsc/print.js HTML_DIR OUT_DIR [U03 ...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [dir, out, ...only] = process.argv.slice(2);
const NAMES = ['Start-here', 'Circuits', 'Fields', 'Measurements', 'Control', 'Machines', 'Power-Systems', 'Analog-Digital', 'Power-Electronics', 'Processors-Communication', 'Renewable-Energy'];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage();
  for (let n = 0; n <= 10; n++) {
    const id = 'U' + String(n).padStart(2, '0');
    if (only.length && !only.includes(id)) continue;
    await p.goto('file://' + path.resolve(dir, id + '.html'), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const file = path.join(out, `TNPSC-AE-EEE-${n === 0 ? '0' : 'U' + String(n).padStart(2, '0')}-${NAMES[n]}.pdf`);
    await p.pdf({ path: file, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: `<div style="font:7.5pt Inter,sans-serif;color:#94a3b8;width:100%;padding:0 13mm;display:flex;justify-content:space-between"><span>TNPSC AE · EEE Code 400 · ${n ? 'Unit ' + n : 'Start here'}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>` });
    console.log(file, (fs.statSync(file).size / 1e6).toFixed(1) + ' MB');
  }
  await b.close();
})();
