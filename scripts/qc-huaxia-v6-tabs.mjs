import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const URL = process.env.DECK_URL || 'http://127.0.0.1:5173/slides/huaxia-finance-lease-2027-v6.html';
const OUT_DIR = 'temp/0d782d9933f14a5f9585c3b4b1f90302/v6/shots-tabs';
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
fs.mkdirSync(OUT_DIR, { recursive: true });

const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox', '--window-size=1920,1080', '--hide-scrollbars'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
const fails = [];
page.on('requestfailed', r => fails.push(r.url()));
page.on('response', r => { if (r.status() >= 400 && !r.url().includes('favicon')) fails.push(r.status() + ' ' + r.url()); });
await page.goto(URL, { waitUntil: 'networkidle0', timeout: 40000 });

const total = await page.evaluate(() => document.querySelectorAll('.slide').length);
const rows = [];
for (let i = 0; i < total; i++) {
  await page.evaluate(n => goSlide(n), i);
  await new Promise(r => setTimeout(r, 500));
  const tabCount = await page.evaluate(() => {
    const s = document.querySelector('.slide.active');
    return s ? s.querySelectorAll('.sheet-tab').length : 0;
  });
  for (let t = 0; t < tabCount; t++) {
    await page.evaluate(idx => {
      const s = document.querySelector('.slide.active');
      s.querySelectorAll('.sheet-tab')[idx].click();
    }, t);
    await new Promise(r => setTimeout(r, 350));
    const info = await page.evaluate(() => {
      const s = document.querySelector('.slide.active');
      const out = { tab: s.querySelector('.sheet-tab.active')?.textContent.trim(), issues: [] };
      s.querySelectorAll('.sheet.active').forEach(sh => {
        if (sh.scrollHeight > sh.clientHeight + 8) out.issues.push('sheet-overflow ' + (sh.scrollHeight - sh.clientHeight) + 'px');
      });
      const cw = s.querySelector('.content-wrapper');
      if (cw && cw.scrollHeight > cw.clientHeight + 8) out.issues.push('page-scroll ' + (cw.scrollHeight - cw.clientHeight) + 'px');
      s.querySelectorAll('.chart[data-chart]').forEach(el => { if (!el.__chart && el.closest('.sheet')?.classList.contains('active')) out.issues.push('chart-not-init ' + el.dataset.chart); });
      return out;
    });
    rows.push({ page: i + 1, ...info });
    if (info.issues.length) console.log(`page ${i + 1} tab[${info.tab}] ISSUES: ${info.issues.join(' | ')}`);
    await page.screenshot({ path: path.join(OUT_DIR, `p${String(i + 1).padStart(2, '0')}-t${t + 1}.png`) });
  }
  if (tabCount === 0) console.log(`page ${i + 1}: no tabs ok`);
}
console.log('--- request fails ---', fails.length ? fails.join('\n') : 'none');
console.log('tab states checked:', rows.length, ' with issues:', rows.filter(r => r.issues.length).length);
await browser.close();
