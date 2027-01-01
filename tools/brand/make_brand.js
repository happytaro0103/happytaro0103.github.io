// 全アプリ共通の作り方で、アイコンとロゴを作る道具。
// 使い方:  node tools/brand/make_brand.js 出力フォルダ ロゴの文字 [--logo=ロゴのファイル名] [--icon-prefix=アイコン名の頭] [--letter=アイコンの文字] [--bg=背景の色]
//          node tools/brand/make_brand.js ../(アプリ)-src/site --study     学習アプリと科目の一覧（icon-192.png と apple-touch-icon.png だけを作る。Safari が、ドメインの下の階層の favicon.ico を使わず、親ページの H を出したため、タブのアイコンも PNG にする）
//   例) 親ページ   : node tools/brand/make_brand.js (一時フォルダ) happytaro0103 --letter=H --icon-prefix=site-   （できたアイコンだけを写す。ロゴの画像は使わない）
//       Games     : node tools/brand/make_brand.js ../games Games --logo=site-logo.png --icon-prefix=site-
//       BJ        : node tools/brand/make_brand.js ../blackjack Blackjack
//       バカラ     : node tools/brand/make_brand.js ../baccarat Baccarat
// 作るもの:
//   {頭}icon-512.png・{頭}icon-192.png … ホーム画面に追加したとき（PWA）と、アプリのブラウザのタブ。緑の背景に頭文字（文字の高さが幅の約55%）
//   apple-touch-icon.png（180）        … iPhone のホーム画面
//   favicon.ico（16・32・48）           … ブラウザのタブ・Google 検索。小さくても読めるよう頭文字を大きめにする
//   ロゴ（既定 icon-menu.png）          … メニューの上のロゴ。背景は透明、文字だけ（高さ 189px＝表示の3倍。横幅は文字に合わせる）
// アイコンの文字は、公開の住所の名前（/zaimu/ なら zaimu）の頭文字1文字の大文字。出力フォルダの名前から自動で決める。決まりは CLAUDE.md「アイコンの決まり」。
// 一時フォルダなど、名前がアプリと違うフォルダへ出すときだけ --letter で書く。背景は画面の背景と同じ緑（--bg で変えられる）。
// 文字の書体は Playfair Display 600（SIL Open Font License、OFL.txt）。
// 必要なもの: Playwright（クラウドの作業環境には最初から入っている）。
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

const args = process.argv.slice(2);
const opt = Object.fromEntries(args.filter(a => a.startsWith('--')).map(a => a.slice(2).split('=')));
const [outDir, word] = args.filter(a => !a.startsWith('--'));
const STUDY = args.includes('--study');
if(!outDir || !word && !STUDY){ console.error('使い方: node tools/brand/make_brand.js 出力フォルダ ロゴの文字 [--logo=…] [--icon-prefix=…] [--letter=…] [--bg=…]'); process.exit(1); }
const LOGO = opt.logo || 'icon-menu.png', PRE = opt['icon-prefix'] || '';
const LETTER = opt.letter || path.resolve(outDir).replace(/\/site$/, '').split(path.sep).pop()[0].toUpperCase();
const BG = opt.bg || '#0a3d2e';       // 画面の背景と同じ緑
const FG = '#f4f1e8';                 // 文字の色（クリーム色）
const FONT = 'data:font/woff2;base64,' + fs.readFileSync(path.join(__dirname, 'playfair-display-600.woff2')).toString('base64');

// アイコン: 大きく描いてから半分ずつ縮める（小さい大きさでも線がにじまない）。scale は文字の大きさ（幅に対する割合）
async function icon(page, size, scale){
  const url = await page.evaluate(({ size, scale, LETTER, BG, FG }) => {
    let s = size; while(s < 1024) s *= 2;
    let c = document.createElement('canvas'); c.width = c.height = s;
    const x = c.getContext('2d'); x.fillStyle = BG; x.fillRect(0, 0, s, s);
    x.fillStyle = FG; x.font = `600 ${s * scale}px L`; x.textBaseline = 'alphabetic';
    // 文字の形の上下左右の端を測って、ちょうど真ん中に置く
    const m = x.measureText(LETTER);
    const w = m.actualBoundingBoxLeft + m.actualBoundingBoxRight, h = m.actualBoundingBoxAscent + m.actualBoundingBoxDescent;
    x.fillText(LETTER, (s - w) / 2 + m.actualBoundingBoxLeft, (s - h) / 2 + m.actualBoundingBoxAscent);
    while(s > size){
      const n = Math.max(size, s / 2), d = document.createElement('canvas'); d.width = d.height = n;
      const y = d.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(c, 0, 0, n, n); c = d; s = n;
    }
    return c.toDataURL('image/png');
  }, { size, scale, LETTER, BG, FG });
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
  const page = await browser.newPage({ viewport: { width: 800, height: 200 }, deviceScaleFactor: 3 });
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }[c]));
  await page.setContent(`<style>@font-face{font-family:L;src:url(${FONT})}
html,body{margin:0;background:transparent}
.t{display:inline-block;font-family:L;font-weight:600;color:${FG};font-size:50px;line-height:1.26;letter-spacing:0.04em;padding:0 0.04em 0 0.08em;white-space:nowrap}
</style><div class="t">${esc(word || LETTER)}</div>`);
  await page.evaluate(() => document.fonts.ready);
  const w = (f, buf) => { fs.writeFileSync(path.join(outDir, f), buf); console.log('作成:', path.join(outDir, f)); };
  if(!STUDY) w(PRE + 'icon-512.png', await icon(page, 512, 0.78));
  w(PRE + 'icon-192.png', await icon(page, 192, 0.78));
  w('apple-touch-icon.png', await icon(page, 180, 0.78));
  if(!STUDY) w('favicon.ico', ico([[16, await icon(page, 16, 0.92)], [32, await icon(page, 32, 0.92)], [48, await icon(page, 48, 0.9)]]));
  // ロゴ: 文字だけ（背景は透明）。横長の画像になるので、表示は高さで大きさを決める
  if(!STUDY) w(LOGO, await page.locator('.t').screenshot({ omitBackground: true }));
  await browser.close();
})();
