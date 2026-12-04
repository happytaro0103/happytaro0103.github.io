// 全アプリ共通のアイコンとロゴを作る道具。
// 使い方:  node tools/brand/make_brand.js 出力フォルダ ロゴの文字 [--logo=ロゴのファイル名] [--icon-prefix=アイコン名の頭]
//   例) 親ページ   : node tools/brand/make_brand.js . Games --logo=site-logo.png --icon-prefix=site-
//       BJ        : node tools/brand/make_brand.js ../blackjack-trainer Blackjack
//       バカラ     : node tools/brand/make_brand.js ../baccarat-trainer Baccarat
// 作るもの（アイコンはどのアプリも同じ絵。ロゴだけ下の文字が変わる）:
//   {頭}icon-512.png・{頭}icon-192.png … ホーム画面に追加したとき（PWA）。緑の背景に記号（幅の84%）
//   apple-touch-icon.png（180）        … iPhone のホーム画面
//   favicon.ico（16・32・48）           … ブラウザのタブ・Google 検索。余白をほぼなくす（記号が幅の94〜96%）
//   ロゴ（既定 icon-menu.png、480×480）… メニューの上のロゴ。背景は透明、記号＋文字＋金の線とひし形
// 記号は symbol.png（白・背景透明）、文字の書体は Playfair Display 600（SIL Open Font License、OFL.txt）。
// 必要なもの: Playwright（クラウドの作業環境には最初から入っている）。
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

const args = process.argv.slice(2);
const opt = Object.fromEntries(args.filter(a => a.startsWith('--')).map(a => a.slice(2).split('=')));
const [outDir, word] = args.filter(a => !a.startsWith('--'));
if(!outDir || !word){ console.error('使い方: node tools/brand/make_brand.js 出力フォルダ ロゴの文字 [--logo=…] [--icon-prefix=…]'); process.exit(1); }
const LOGO = opt.logo || 'icon-menu.png', PRE = opt['icon-prefix'] || '';
const BG = '#0a3d2e';                 // 画面の背景と同じ緑
const HERE = __dirname;
const b64 = f => fs.readFileSync(path.join(HERE, f)).toString('base64');
const SYM = 'data:image/png;base64,' + b64('symbol.png');
const FONT = 'data:font/woff2;base64,' + b64('playfair-display-600.woff2');

// アイコン: 大きく描いてから半分ずつ縮める（小さい大きさでも線がにじまない）
async function icon(page, size, ratio){
  const url = await page.evaluate(async ({ size, ratio, SYM, BG }) => {
    const img = new Image(); img.src = SYM; await img.decode();
    let s = size; while(s < 1024) s *= 2;
    let c = document.createElement('canvas'); c.width = c.height = s;
    let x = c.getContext('2d'); x.fillStyle = BG; x.fillRect(0, 0, s, s);
    x.imageSmoothingQuality = 'high';
    const w = s * ratio, h = img.height * w / img.width;
    x.drawImage(img, (s - w) / 2, (s - h) / 2, w, h);
    while(s > size){
      const n = Math.max(size, s / 2), d = document.createElement('canvas'); d.width = d.height = n;
      const y = d.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(c, 0, 0, n, n); c = d; s = n;
    }
    return c.toDataURL('image/png');
  }, { size, ratio, SYM, BG });
  return Buffer.from(url.split(',')[1], 'base64');
}

// favicon.ico: PNG をそのまま中に入れる形式（今のブラウザはすべて読める）
function ico(pngs){
  const head = Buffer.alloc(6 + 16 * pngs.length);
  head.writeUInt16LE(0, 0); head.writeUInt16LE(1, 2); head.writeUInt16LE(pngs.length, 4);
  let off = head.length;
  pngs.forEach(([size, buf], i) => {
    const e = 6 + 16 * i;
    head.writeUInt8(size >= 256 ? 0 : size, e); head.writeUInt8(size >= 256 ? 0 : size, e + 1);
    head.writeUInt16LE(1, e + 4); head.writeUInt16LE(32, e + 6);
    head.writeUInt32LE(buf.length, e + 8); head.writeUInt32LE(off, e + 12); off += buf.length;
  });
  return Buffer.concat([head, ...pngs.map(p => p[1])]);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 320, height: 320 }, deviceScaleFactor: 1.5 });
  await page.setContent('<html><body></body></html>');
  const w = (f, buf) => { fs.writeFileSync(path.join(outDir, f), buf); console.log('作成:', path.join(outDir, f)); };
  w(PRE + 'icon-512.png', await icon(page, 512, 0.84));
  w(PRE + 'icon-192.png', await icon(page, 192, 0.84));
  w('apple-touch-icon.png', await icon(page, 180, 0.84));
  w('favicon.ico', ico([[16, await icon(page, 16, 0.96)], [32, await icon(page, 32, 0.94)], [48, await icon(page, 48, 0.94)]]));

  // ロゴ: 320×320 の枠に、記号（幅196）・文字・金の線とひし形を縦に並べ、1.5倍（480×480）で書き出す
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }[c]));
  await page.setContent(`<style>@font-face{font-family:L;src:url(${FONT})}
html,body{margin:0;background:transparent}
.w{width:320px;height:320px;display:flex;flex-direction:column;align-items:center;justify-content:center}
img{width:196px;height:auto;display:block}
.t{font-family:L;color:#f4f1e8;font-size:46px;line-height:1;letter-spacing:0.04em;padding-left:0.04em;margin-top:18px;white-space:nowrap}
svg{display:block;margin-top:12px}</style>
<div class="w"><img src="${SYM}"><div class="t">${esc(word)}</div>
<svg width="230" height="14" viewBox="0 0 230 14"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#e8c766" stop-opacity="0"/><stop offset=".5" stop-color="#e8c766"/><stop offset="1" stop-color="#e8c766" stop-opacity="0"/></linearGradient></defs>
<rect x="0" y="6" width="104" height="2" fill="url(#g)"/><rect x="126" y="6" width="104" height="2" fill="url(#g)"/><path d="M115 0 L121 7 L115 14 L109 7 Z" fill="#e8c766"/></svg></div>`);
  await page.evaluate(() => document.fonts.ready);
  const tw = await page.evaluate(() => document.querySelector('.t').getBoundingClientRect().width);
  if(tw > 300) console.warn('注意: 文字が長く、ロゴの幅（300）を超えています（' + Math.round(tw) + '）。短い言葉にしてください');
  w(LOGO, await page.screenshot({ omitBackground: true }));
  await browser.close();
})();
