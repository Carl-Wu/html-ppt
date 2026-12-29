import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const URL = process.env.DECK_URL || 'http://127.0.0.1:5173/slides/huaxia-core-system.html';
const OUT_DIR = process.env.OUT_DIR || 'temp/0d782d9933f14a5f9585c3b4b1f90302/v6/shots720';
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

fs.mkdirSync(OUT_DIR, { recursive: true });
const browser = await puppeteer.launch({
  executablePath: CHROME,
  headless: 'new',
  args: ['--no-sandbox', '--window-size=1280,720', '--hide-scrollbars']
});
const page = await browser.newPage();
await page.setViewport({ width: 1280, height: 720, deviceScaleFactor: 1 });
const errors = [];
page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
page.on('pageerror', e => errors.push('pageerror: ' + e.message));
await page.goto(URL, { waitUntil: 'networkidle0', timeout: 40000 });
await page.evaluate(() => document.fonts.ready);

const total = await page.evaluate(() => document.querySelectorAll('.slide').length);
console.log('slides:', total);
const report = [];
for (let i = 0; i < total; i++) {
  await page.evaluate((n) => goSlide(n), i);
  await new Promise(r => setTimeout(r, 750));
  const info = await page.evaluate(() => {
    const s = document.querySelector('.slide.active');
    const out = { title: document.getElementById('topbarTitle').textContent, issues: [] };
    // 1) 元素超出视口底部（页脚 30px 之上）
    const vh = window.innerHeight;
    const ftrTop = document.querySelector('.ftr').getBoundingClientRect().top;
    s.querySelectorAll('*').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.height > 0 && r.bottom > ftrTop + 1 && r.top < ftrTop - 10) {
        const cs = getComputedStyle(el);
        if (cs.position === 'fixed') return;
        // 满屏容器（.slide-wrapper/.slide-inner）与满高画布（.cover-3d）本就到底，属几何误报
        if (el.matches('.slide-wrapper,.slide-inner,.cover-3d')) return;
        out.issues.push('below-viewport: ' + el.className.toString().slice(0, 40) + ' bottom=' + Math.round(r.bottom));
      }
    });
    // 2) 内容包装器出现滚动（内容高于可用高度）
    const cw = s.querySelector('.content-wrapper');
    if (cw && cw.scrollHeight > cw.clientHeight + 6) out.issues.push('content-scroll: ' + (cw.scrollHeight - cw.clientHeight) + 'px hidden');
    s.querySelectorAll('.sheet.active').forEach(sh => {
      if (sh.scrollHeight > sh.clientHeight + 6) out.issues.push('sheet-scroll(' + sh.dataset.sheet + '): ' + (sh.scrollHeight - sh.clientHeight) + 'px hidden');
    });
    // 3) 图表是否初始化
    const charts = [];
    s.querySelectorAll('.chart[data-chart]').forEach(el => charts.push({ name: el.dataset.chart, ok: !!el.__chart, h: Math.round(el.getBoundingClientRect().height) }));
    out.charts = charts;
    return out;
  });
  const file = path.join(OUT_DIR, `slide-${String(i + 1).padStart(2, '0')}.png`);
  await page.screenshot({ path: file, fullPage: false });
  report.push({ page: i + 1, ...info });
  console.log(`#${i + 1} ${info.title} issues=${info.issues.length} charts=${info.charts.map(c => c.name + (c.ok ? '✓' : '✗') + c.h).join(',')}`);
}
fs.writeFileSync(path.join(OUT_DIR, 'qc-report.json'), JSON.stringify({ report, errors }, null, 2));
console.log('--- errors ---');
console.log(errors.length ? errors.join('\n') : 'none');
await browser.close();
