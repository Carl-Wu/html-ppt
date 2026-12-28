import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'node:child_process';

const URL = process.env.DECK_URL || 'http://127.0.0.1:5173/slides/huaxia-core-system.html';
const OUT_DIR = path.resolve('exports/_slides/huaxia-core-system');
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PDF_NAME = '华夏金融租赁-融资租赁核心业务系统开发与运维承接方案-2027.pdf';

fs.mkdirSync(OUT_DIR, { recursive: true });
const browser = await puppeteer.launch({
  executablePath: CHROME,
  headless: 'new',
  args: ['--no-sandbox', '--window-size=1600,900', '--hide-scrollbars']
});
const page = await browser.newPage();
await page.setViewport({ width: 1600, height: 900, deviceScaleFactor: 2 });
await page.goto(URL, { waitUntil: 'networkidle0', timeout: 40000 });
await page.evaluate(() => {
  document.getElementById('hint').style.display = 'none';
  const style = document.createElement('style');
  style.textContent = '.chrome{display:none!important} .stage{box-shadow:none!important;transform:none!important} html,body{background:#fff!important}';
  document.head.appendChild(style);
});
await page.evaluate(() => document.fonts.ready);
const total = await page.evaluate(() => document.querySelectorAll('.slide').length);
const pngs = [];
for (let i = 0; i < total; i++) {
  await page.evaluate((n) => go(n), i);
  await new Promise(r => setTimeout(r, 700));
  const file = path.join(OUT_DIR, `slide-${String(i + 1).padStart(2, '0')}.png`);
  await page.screenshot({ path: file, fullPage: false });
  pngs.push(file);
  console.log(`OK slide ${String(i + 1).padStart(2, '0')}/${total}`);
}
// Use Chrome's native PDF printer for each fixed 16:9 slide, then merge.
const pdfParts = [];
await page.evaluate(() => {
  const style = document.createElement('style');
  style.textContent = '@page{size:1600px 900px;margin:0} .viewport{display:block!important}.stage{transform:none!important}.slide{display:none!important;position:absolute!important;inset:0!important}.slide.pdf-active{display:block!important}';
  document.head.appendChild(style);
});
for (let i = 0; i < total; i++) {
  await page.evaluate((n) => {
    document.querySelectorAll('.slide').forEach((s, idx) => s.classList.toggle('pdf-active', idx === n));
  }, i);
  const file = path.join(OUT_DIR, `page-${String(i + 1).padStart(2, '0')}.pdf`);
  await page.pdf({ path: file, width: '1600px', height: '900px', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  pdfParts.push(file);
}
await browser.close();

try {
  const py = `
import img2pdf, glob, os
d = ${JSON.stringify(OUT_DIR)}
pngs = sorted(glob.glob(os.path.join(d, 'slide-*.png')))
layout = img2pdf.get_fixed_dpi_layout_fun((192,192))
out = os.path.join(d, ${JSON.stringify(PDF_NAME)})
with open(out, 'wb') as fh:
    fh.write(img2pdf.convert(pngs, layout_fun=layout))
print(out)
`;
  const out = execFileSync('python3', ['-c', py], {
    encoding: 'utf8',
    env: { ...process.env, PYTHONPATH: process.env.HOME + '/Library/Python/3.9/lib/python/site-packages' }
  }).trim();
  fs.copyFileSync(out, path.resolve('exports', PDF_NAME));
  console.log(`PDF: exports/${PDF_NAME}`);
} catch (error) { console.warn('img2pdf unavailable, using Chrome PDF merge:', error.message); }
try {
  const finalPdf = path.resolve('exports', PDF_NAME);
  execFileSync('pdfunite', [...pdfParts, finalPdf]);
  console.log(`PDF: exports/${PDF_NAME}`);
} catch (error) { console.warn('PDF merge failed:', error.message); }
