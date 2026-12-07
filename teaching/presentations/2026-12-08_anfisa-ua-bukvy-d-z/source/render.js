// Render each SVG in svg/ to a transparent 240x240 PNG in png/, plus a contact sheet.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = __dirname, names = fs.readdirSync(path.join(dir, 'svg')).filter(f => f.endsWith('.svg')).sort();
  fs.mkdirSync(path.join(dir, 'png'), { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  const html = '<body style="margin:0;background:transparent">' + names.map(n => `<img id="i${names.indexOf(n)}" src="file://${dir}/svg/${n}" width="240" height="240" style="display:inline-block">`).join('') + '</body>';
  fs.writeFileSync(path.join(dir, 'sheet.html'), html);
  await p.goto('file://' + path.join(dir, 'sheet.html')); await p.waitForTimeout(500);
  for (let i = 0; i < names.length; i++) {
    const el = await p.$('#i' + i); await el.screenshot({ path: path.join(dir, 'png', names[i].replace('.svg', '.png')), omitBackground: true });
  }
  await p.screenshot({ path: path.join(dir, 'sheet.png'), fullPage: true });
  await b.close(); console.log(names.length);
})();
