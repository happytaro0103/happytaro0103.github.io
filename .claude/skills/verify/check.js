// 親ページの検査。使い方: node .claude/skills/verify/check.js [画像を置くフォルダ]
// 何を見ているかは同じフォルダの SKILL.md。問題があれば一覧を出し、終了コード 1 で終わる。
const fs = require('fs'), path = require('path'), http = require('http');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '../../..');
const SHOTS = process.argv[2] && path.resolve(process.argv[2]);
const SITE = 'https://happytaro0103.github.io/';
const OTHER_APPS = /^\/(games|blackjack|baccarat|poker|zeirishi)\//;   // 別のリポジトリのページ
const DIRS = ['', 'en/', 'es/', 'ko/', 'zh-hans/', 'zh-hant/'];
const FILES = ['index.html', 'about.html', 'terms.html', 'privacy-policy.html', 'contact.html'];
const PAGES = DIRS.flatMap(d => FILES.map(f => d + f));
const SIZES = [[375, 667], [390, 844], [844, 390]];
const TYPES = { '.html': 'text/html; charset=utf-8', '.png': 'image/png', '.ico': 'image/x-icon', '.webmanifest': 'application/manifest+json' };

const problems = new Set();
const bad = (where, what) => problems.add(`${where}：${what}`);
const read = p => fs.existsSync(path.join(REPO, p)) ? fs.readFileSync(path.join(REPO, p), 'utf8') : null;

// 住所（/ から始まる）をリポジトリの中のファイルにする。なければ null
function toFile(urlPath) {
  let p = path.join(REPO, decodeURIComponent(urlPath));
  if (p !== REPO && !p.startsWith(REPO + path.sep)) return null;
  if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
  return fs.existsSync(p) ? p : null;
}

function checkBuild() {
  const moved = fs.existsSync(path.join(REPO, 'blackjack-trainer'))
    ? fs.readdirSync(path.join(REPO, 'blackjack-trainer'), { recursive: true }).filter(f => f.endsWith('.html')).map(f => 'blackjack-trainer/' + f) : [];
  const files = [...PAGES, 'sitemap-site.xml', ...moved];
  const before = files.map(read);
  execFileSync('python3', [path.join(REPO, 'tools/build_site.py')], { stdio: ['ignore', 'ignore', 'inherit'] });
  files.forEach((f, i) => { if (read(f) !== before[i]) bad(f, '作り直したら中身が変わった（git diff で確かめる）'); });
  return moved;
}

function checkHans() {
  // 簡体字の文字の表（GB2312）にない漢字を、残った繁体字とみなす。言語の選択の「繁體中文」「Language / 言語」は除く
  const code = `
import sys, re
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read().replace("繁體中文", "").replace("Language / 言語", "")
    s = re.sub(r"<style.*?</style>|<script(?! type=.application/ld).*?</script>|<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r'<option[^>]*lang="(?!zh-Hans)[^>]*>.*?</option>', "", s, flags=re.S)
    bad = set()
    for c in re.findall(r"[\\u3400-\\u9fff]", s):
        try: c.encode("gb2312")
        except UnicodeEncodeError: bad.add(c)
    if bad: print(p + "\\t" + "".join(sorted(bad)))
`;
  const files = FILES.map(f => path.join(REPO, 'zh-hans', f));
  const out = execFileSync('python3', ['-c', code, ...files], { encoding: 'utf8', env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
  out.split('\n').filter(Boolean).forEach(l => { const [p, c] = l.split('\t'); bad(path.relative(REPO, p), `繁体字が残っている「${c}」`); });
}

function checkLinks(files) {
  let skipped = 0;
  for (const f of files) {
    const text = read(f);
    if (text === null) { bad(f, 'ページがない'); continue; }
    const s = text.replace(/<!--[\s\S]*?-->/g, '');
    for (const m of s.matchAll(/\s(?:href|src|data-href)="([^"]*)"/g)) {
      const raw = m[1].replace(/&amp;/g, '&');
      const u = new URL(raw, SITE + f);
      if (u.origin + '/' !== SITE || OTHER_APPS.test(u.pathname)) { if (/^https?:/.test(u.protocol)) skipped++; continue; }
      if (!toFile(u.pathname)) bad(f, `リンク先がない ${raw}`);
    }
  }
  return skipped;
}

// ページの中で動かす検査
function inspect() {
  const out = [], W = document.documentElement.clientWidth;
  const name = e => e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).join('.') : '');
  const wide = [];
  // 横にめくる欄（規約・プライバシー）では、画面ではなく、めくる1面ごとの幅からはみ出していないかを見る
  const isPager = e => /^x /.test(getComputedStyle(e).scrollSnapType);
  const panels = [...document.body.querySelectorAll('*')].filter(e => isPager(e.parentElement));
  for (const e of document.body.querySelectorAll('*')) {
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden' || e.closest('svg') && e.tagName !== 'svg') continue;
    const r = e.getBoundingClientRect(), panel = panels.find(p => p.contains(e));
    const box = panel && panel !== e ? panel.getBoundingClientRect() : panel ? { left: r.left, right: r.left + W } : { left: 0, right: W };
    if (r.width && r.height && (r.left < box.left - 1 || r.right > box.right + 1) && !wide.some(w => w.contains(e))) wide.push(e);
    if (/auto|scroll/.test(cs.overflowY) && e.scrollHeight > e.clientHeight + 1) {
      const mask = cs.maskImage !== 'none' ? cs.maskImage : cs.webkitMaskImage;
      if (!/gradient/.test(mask || '')) out.push(`スクロールする欄に、にじみがない <${name(e)}>`);
    }
    if (/auto|scroll|hidden/.test(cs.overflowX) && !/SELECT|OPTION/.test(e.tagName) && !isPager(e) && e.scrollWidth > e.clientWidth + 1)
      out.push(`欄の中身が横にはみ出している <${name(e)}>`);
  }
  wide.forEach(e => out.push(`画面の左右からはみ出している <${name(e)}>「${e.textContent.trim().slice(0, 20)}」`));
  for (const i of document.images) if (!i.complete || !i.naturalWidth) out.push(`画像が読めない ${i.getAttribute('src')}`);
  return out;
}

async function checkScreens() {
  const server = http.createServer((q, r) => {
    const p = toFile(new URL(q.url, 'http://x').pathname);
    if (!p) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' });
    r.end(fs.readFileSync(p));
  });
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch();
  try {
    for (const [width, height] of SIZES) {
      const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
      // 広告など外への通信はしない
      await ctx.route(u => !u.href.startsWith(base), r => r.fulfill({ status: 200, body: '' }));
      for (const p of PAGES) {
        const where = `${p}（${width}×${height}）`;
        const page = await ctx.newPage();
        page.on('pageerror', e => bad(where, `プログラムのエラー ${e.message}`));
        const res = await page.goto(base + p, { waitUntil: 'load' });
        if (!res.ok()) bad(where, `開けない（${res.status()}）`);
        else {
          if (new URL(page.url()).pathname !== '/' + p) bad(where, `別のページへ移った ${page.url()}`);
          (await page.evaluate(inspect)).forEach(x => bad(where, x));
          if (SHOTS) await page.screenshot({ path: path.join(SHOTS, `${p.replace(/\//g, '_').replace('.html', '')}_${width}x${height}.png`) });
        }
        await page.close();
      }
      await ctx.close();
    }
  } finally { await browser.close(); server.close(); }
}

(async () => {
  if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
  const moved = checkBuild();
  checkHans();
  const skipped = checkLinks([...PAGES, ...moved]);
  await checkScreens();
  console.log(`確かめたもの：${PAGES.length} ページ × 画面 ${SIZES.length} 種類、移動のページ ${moved.length} ページのリンク`);
  console.log(`確かめていないもの：ほかのアプリ・外のサイトへのリンク ${skipped} 件`);
  if (SHOTS) console.log(`画像：${SHOTS}`);
  if (problems.size) { console.log(`\n問題 ${problems.size} 件`); for (const p of problems) console.log('- ' + p); process.exitCode = 1; }
  else console.log('\n問題なし');
})().catch(e => { console.error('検査が最後まで動きませんでした：', e); process.exitCode = 2; });
