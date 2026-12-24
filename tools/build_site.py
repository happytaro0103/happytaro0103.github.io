"""親ページのトップページと、共通の規約・プライバシー（利用規約とプライバシーポリシーを切りかえる1つのページ）・お問い合わせ（どれも6言語）、親ページのサイトマップを作る。
使い方: python3 tools/build_site.py（リポジトリのどこからでも実行可）
文言は tools/legal_content.py を直す（HTML を手で直さない）。簡体字中国語は繁体字から tools/t2s.py で作る。
ブラックジャック版・バカラ版のフッターの「規約・プライバシー」「お問い合わせ」は、ここで作るページを指す。
規約・プライバシーは terms.html（利用規約が先に出る）と privacy-policy.html（プライバシーポリシーが先に出る）の2つのアドレスで同じページを作る。
フッター（リンクと言語の選択）は、ブラックジャック版・バカラ版の記事ページと同じ形にする。
"""
import os, sys, html
sys.dont_write_bytecode = True
NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
from legal_content import C, HOME, TERMS, ABOUT, GUIDES
from t2s import to_hans

BASE = "https://happytaro0103.github.io/"
PAGES = ["about.html", "terms.html", "contact.html"]            # フッターのリンク先
POLICY = ["terms.html", "privacy-policy.html"]     # 規約・プライバシーのページの面の並び（上の切りかえの順）
ICON_V = "6"   # ロゴ・アイコンの画像を差し替えたら上げる（同じ名前の画像を Safari が覚えたまま使うため）。検索用の favicon.ico・site-icon-192.png には付けない（Google のためアドレスを固定）
ORDER = ["ja", "en", "zh-Hans", "zh-Hant", "ko", "es"]   # 言語の並び（ブラックジャック版・バカラ版と同じ）
LANG = {
    "ja": dict(dir="", name="日本語", site="Games", foot=("このサイトについて", "規約・プライバシー", "お問い合わせ")),
    "en": dict(dir="en/", name="English", site="Games", foot=("About", "Terms & Privacy", "Contact")),
    "es": dict(dir="es/", name="Español", site="Games", foot=("Acerca de", "Términos y privacidad", "Contacto")),
    "zh-Hant": dict(dir="zh-hant/", name="繁體中文", site="Games", foot=("關於本站", "條款與隱私", "聯絡我們")),
    "ko": dict(dir="ko/", name="한국어", site="Games", foot=("사이트 소개", "약관·개인정보", "문의")),
}
for _l in TERMS:
    C[_l]["terms.html"] = TERMS[_l]
for _l in C:
    C[_l]["about.html"] = ABOUT[_l]
LANG["zh-Hans"] = dict(LANG["zh-Hant"], dir="zh-hans/", name="简体中文", foot=tuple(to_hans(x) for x in LANG["zh-Hant"]["foot"]))
C["zh-Hans"] = {fn: [to_hans(x) for x in v] for fn, v in C["zh-Hant"].items()}
HOME["zh-Hans"] = {k: (to_hans(v) if isinstance(v, str) else [[to_hans(a), to_hans(b)] for a, b in v]) for k, v in HOME["zh-Hant"].items()}
GUIDES["zh-Hans"] = dict(head=to_hans(GUIDES["zh-Hant"]["head"]), all=to_hans(GUIDES["zh-Hant"]["all"]),
                         arts=[[a, g, [[f, to_hans(t)] for f, t in it]] for a, g, it in GUIDES["zh-Hant"]["arts"]])
APPS = ["https://happytaro0103.github.io/blackjack/", "https://happytaro0103.github.io/baccarat/", "https://happytaro0103.github.io/poker/"]

GLOBE = ('<svg class="globe" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M2 12h20M12 2c2.8 2.9 4.2 6.2 4.2 10S14.8 19.1 12 22M12 2C9.2 4.9 7.8 8.2 7.8 12s1.4 7.1 4.2 10" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')

# どのページにも共通の部分（色・フッター）。フッターはブラックジャック版の記事ページ（guide.css）と同じ見た目
CSS_COMMON = """
  :root{ --bg:#0a3d2e; --bg2:#072b20; --text:#f4f1e8; --link:#8fd6b4; --surface:rgba(255,255,255,0.06); --border:rgba(255,255,255,0.12); --muted:rgba(244,241,232,0.66); }
  *{ box-sizing:border-box; }
  html{ -webkit-text-size-adjust:100%; text-size-adjust:100%; }
  /* 画面の作りは各アプリのトレーナーと同じ: body を画面の四辺に固定し、中の欄だけをスクロールする。
     html には高さ・スクロールの指定をしない（付けると Safari の下のバーの裏で背景のグラデーションが塗り直され、明るい緑の帯が出る） */
  html, body{ margin:0; overscroll-behavior:none; }
  body{ position:fixed; top:0; right:0; bottom:0; left:0; overflow:hidden; color:var(--text); display:flex; flex-direction:column; align-items:center;
        background:linear-gradient(180deg,var(--bg) 0%,var(--bg2) 100%) var(--bg); -webkit-font-smoothing:antialiased;
        font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Segoe UI","Yu Gothic UI",Meiryo,sans-serif;
        padding:calc(env(safe-area-inset-top) + 8px) 0 0; }
  a{ color:var(--link); }
  html, body, *{ touch-action:manipulation; }   /* ダブルタップでの拡大をしない（ピンチは PINCH_JS で止める。各アプリと同じ） */
  /* フッター: プライバシーポリシー・お問い合わせと言語の選択（各アプリの記事ページと同じ） */
  /* 横幅・間隔もトレーナーと同じ: 画面の左右に 10px の余白（上の線が端まで届かない）、項目の間は 10px・区切り線の左右は 8px
     （幅375px でも1行に収まるように詰めた値） */
  footer{ flex-shrink:0; align-self:stretch; margin:16px calc(env(safe-area-inset-right) + 10px) 0 calc(env(safe-area-inset-left) + 10px);
          border-top:1px solid var(--border); text-align:center; line-height:normal;
          padding:8px 12px max(16px, env(safe-area-inset-bottom));
          display:flex; flex-wrap:wrap; justify-content:center; align-items:center; column-gap:10px; row-gap:4px; }
  footer .footer-links{ display:flex; justify-content:center; align-items:center; flex-wrap:wrap; row-gap:4px; margin:0; font-size:0.75rem; }
  footer .footer-links a{ color:var(--muted); text-decoration:none; white-space:nowrap; }
  footer .footer-links a:not(:first-child){ border-left:1px solid var(--border); padding-left:8px; margin-left:8px; }
  .lang-picker{ display:inline-flex; align-items:center; gap:5px; color:var(--muted); font-size:0.75rem; cursor:pointer; }
  .lang-picker select{ background:var(--surface); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:3px 6px; font-size:0.75rem; font-family:inherit; }
  .lang-picker select option{ color:#000; }
  select{ -webkit-tap-highlight-color:transparent; }
  select:focus{ outline:none; }
"""

# トップページ: 上から GAMES ロゴ（見出し）・アプリの一覧・注意書き・フッター（各アプリのメニューと解説ガイドの目次にそろえる）
CSS_HOME = """
  body{ line-height:1.6; }
  /* ページの見出し（h1）は GAMES のロゴの画像（画像の説明文「Games」が見出しの文字になる）。左上に文字のサイト名は出さない（すぐ下のロゴと同じ言葉が並ぶため） */
  h1.logo{ margin:0; line-height:0; font-size:1rem; }
  /* 前に左上のサイト名があったぶんの空き。ロゴと一覧の位置を、ほかのページの上段の高さとそろえたまま変えない（文字の大きさ・行の高さは前のサイト名と同じ） */
  /* 左上のサイト名「Games」（ほかのページの上段と同じ位置・大きさ）。ふだんは見えず、ロゴがスクロールで隠れたときだけ出す（HEAD_JS）。
     場所はいつも取っておくので、出しても消してもロゴと一覧の位置は変わらない。今いるページなのでリンクにせず、本文の色 */
  header.home-head{ flex-shrink:0; width:100%; max-width:560px; margin:0 0 6px; padding:0 calc(env(safe-area-inset-right) + 10px) 0 calc(env(safe-area-inset-left) + 10px);
                    font-size:clamp(0.85rem,2.2vw,1.15rem); line-height:normal; letter-spacing:0.02em; text-align:left; white-space:nowrap;
                    opacity:0; visibility:hidden; transition:opacity .2s, visibility .2s; }
  header.home-head.show{ opacity:0.92; visibility:visible; }
  /* ロゴ・アプリの一覧・注意書きの欄。画面に収まらないときは、この欄だけがスクロールする */
  /* 上下の端では中身がだんだん消える（にじみ。規約・プライバシーなどの本文の欄・各アプリと同じ 14px）。
     にじみのぶん上下に 14px の余白を足す。下は同じだけ外へずらしてフッターの位置を変えない。上は左上の「Games」と重ならないように外へはずらさず、
     ロゴの上の余白を 14px 減らして（負の値）ロゴの位置を変えない */
  .wrap{ width:100%; max-width:560px; flex:1; min-height:0; overflow-y:auto; -webkit-overflow-scrolling:touch; overscroll-behavior:contain; display:flex; flex-direction:column; align-items:center;
         margin:0 0 -14px; padding:14px calc(env(safe-area-inset-right) + 10px) 14px calc(env(safe-area-inset-left) + 10px);
         -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%);
         mask-image:linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%); }
  /* ロゴは文字だけの横長の画像。高さで大きさを決め、横幅は画像に合わせる */
  .site-logo{ width:auto; height:clamp(44px,12vw,56px); margin:-4px 0 16px; }
  /* アプリの一覧: 解説ガイドの目次と同じ見た目（枠の中に、緑の題名・灰色の説明・右に›・区切り線） */
  main{ width:100%; background:var(--surface); border:1px solid var(--border); border-radius:20px; padding:6px 18px; }
  ul.apps{ list-style:none; margin:0; padding:0; }
  ul.apps li + li{ border-top:1px solid var(--border); }
  ul.apps a{ display:flex; align-items:center; gap:12px; padding:14px 2px; text-decoration:none; color:var(--text); }
  ul.apps a::after{ content:"›"; margin-left:auto; padding-left:8px; color:var(--link); font-size:1.4em; line-height:1; flex-shrink:0; }
  ul.apps .t{ display:block; color:var(--link); line-height:1.5; }
  ul.apps .d{ display:block; color:var(--muted); font-size:0.85rem; line-height:1.6; text-wrap:pretty; }
  /* 日本語・中国語は言葉の切れ目（<wbr>）でだけ改行する */
  :lang(ja) ul.apps .d, :lang(zh) ul.apps .d, :lang(ja) .disclaimer, :lang(zh) .disclaimer, :lang(ja) .about, :lang(zh) .about{ word-break:keep-all; overflow-wrap:anywhere; }
  /* サイトの紹介文（ロゴの下・アプリの一覧の上）。一覧の説明と同じ灰色・大きさ */
  .about{ width:100%; font-size:0.85rem; color:var(--muted); line-height:1.7; margin:0 0 14px; padding:0 4px; text-wrap:pretty; }
  /* 解説記事の欄（紹介文の下）: アプリごとに、記事の目次の 1〜5 番の記事へのリンク。見た目はアプリの一覧と同じ枠・区切り線・›（文字は少し小さく） */
  .guides{ width:100%; margin:22px 0 0; }
  .guides h2{ font-size:1rem; font-weight:700; margin:0 0 8px; padding:0 4px; }
  /* 文字は見た目のルールに従う: 見出し（解説記事・アプリ名）＝1rem の太字・--text、リンク（記事・すべての記事を見る）＝0.85rem の普通の太さの緑と「›」。
     3つのアプリを1つの枠にまとめ、アプリの間だけ区切り線。記事の行は区切り線なし・詰めた間隔（すっきり見せるため） */
  .guides section{ background:var(--surface); border:1px solid var(--border); border-radius:20px; padding:4px 18px; }
  .guides .grp + .grp{ border-top:1px solid var(--border); }
  .guides .gh{ display:flex; align-items:baseline; gap:8px; margin:12px 2px 4px; }
  .guides h3{ font-size:1rem; font-weight:700; margin:0; }
  .guides .gh a{ margin-left:auto; font-size:0.85rem; text-decoration:none; white-space:nowrap; }
  .guides ol{ list-style:none; margin:0 0 8px; padding:0; }
  .guides li a{ display:flex; align-items:center; padding:5px 2px; text-decoration:none; color:var(--link); font-size:0.85rem; line-height:1.5; }
  .guides li a::after{ content:"›"; margin-left:auto; padding-left:8px; font-size:1.3em; line-height:1; flex-shrink:0; }
  .disclaimer{ font-size:0.75rem; text-align:center; opacity:0.5; margin:14px 0 0; text-wrap:balance; }
  /* 高さの低い画面ではロゴを小さくし、余白を詰めて、1画面に収める（フッターが2行になる日本語・スペイン語も 375×667 に収まる値） */
  @media (max-height:700px){ .site-logo{ width:auto; height:40px; margin:-12px 0 8px; } .disclaimer{ margin-top:10px; } .about{ margin-bottom:10px; } }
  @media (max-height:450px){ .site-logo{ width:auto; height:28px; margin:-14px 0 8px; } }
"""

# プライバシーポリシー・お問い合わせ
CSS_LEGAL = """
  /* ブラックジャック版の記事ページ（guide.css）と同じ大きさ・余白・にじみにそろえる（値は記事ページと同じ）。
     ヘッダーとフッターは上下に残して、本文の欄だけをスクロールする */
  body{ line-height:1.85;
        padding:calc(env(safe-area-inset-top) + 8px) calc(env(safe-area-inset-right) + 10px) 0 calc(env(safe-area-inset-left) + 10px); }
  /* 一番上のサイト名: 各アプリと同じ「Games / ページ名」。親ページへのリンクは普通の太さの緑・下線なし */
  /* 左ぞろえで1行。狭いときは「Games」を「…」で省く（各アプリの上段と同じ） */
  header{ flex-shrink:0; width:100%; max-width:720px; margin:0 auto 6px; display:flex; white-space:nowrap; min-width:0; text-align:left;
          font-size:clamp(0.85rem,2.2vw,1.15rem); line-height:normal; letter-spacing:0.02em; opacity:0.92; }
  header > *{ flex-shrink:0; }
  header > .site-parent{ flex-shrink:1; min-width:3em; overflow:hidden; text-overflow:ellipsis; font-weight:400; text-decoration:none; }
  header .sep{ white-space:pre; }
  /* 本文の欄: 上下の端では本文がだんだん消える（にじみ。記事ページと同じ 14px） */
  .page-content{ flex:1; min-height:0; width:100%; overflow-y:auto; -webkit-overflow-scrolling:touch; overscroll-behavior:contain;
                 padding:14px 6px;
                 -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%);
                 mask-image:linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%); }
  /* 本文の枠: 記事ページと同じ薄い枠・角の丸み・内側の余白 */
  main{ max-width:760px; margin:0 auto; background:var(--surface); border:1px solid var(--border); border-radius:20px;
        padding:clamp(18px,5vw,36px); overflow-wrap:anywhere; }
  h1{ font-size:clamp(1.2rem,4vw,1.6rem); line-height:1.4; margin:0 0 6px; }
  h2{ font-size:clamp(1rem,3vw,1.2rem); margin:30px 0 10px; padding-bottom:4px; border-bottom:1px solid var(--border); }
  p{ font-size:0.95rem; }
  main a{ text-underline-offset:2px; }
  .contact-box{ border-top:1px solid var(--border); padding-top:4px; margin-top:16px; }
  .note, .enacted-date{ color:var(--muted); font-size:0.85rem; }
  main ul{ padding-left:1.2em; }
  main li{ font-size:0.95rem; margin:0 0 8px; }
  footer{ flex-shrink:0; margin:6px 0 0; }
"""

# 規約・プライバシー: 上の切りかえ（タップ・横のスワイプ）で、利用規約とプライバシーポリシーをめくる。
# 面ごとに縦にスクロールし、上下のにじみ・本文の枠は CSS_LEGAL と同じ
CSS_TABS = """
  .tabs{ flex-shrink:0; display:flex; width:100%; max-width:760px; margin:0 auto 2px; padding:3px; gap:3px;
         background:var(--surface); border:1px solid var(--border); border-radius:999px; }
  /* 幅は文字の長さに合わせて分ける（短い「利用規約」は狭く、長い「プライバシーポリシー」は広く）。足りないときだけ折り返す */
  .tabs button{ flex:1 1 auto; min-width:0; border:0; border-radius:999px; padding:7px 8px; background:transparent; color:var(--muted);
                font:inherit; font-size:0.85rem; line-height:1.3; cursor:pointer; -webkit-tap-highlight-color:transparent; }
  .tabs button[aria-selected="true"]{ background:rgba(255,255,255,0.14); color:var(--text); font-weight:600; }
  .tabs button:focus{ outline:none; }
  .page-content.pager{ display:flex; overflow-x:auto; overflow-y:hidden; scroll-snap-type:x mandatory; scrollbar-width:none;
                       padding:0; -webkit-mask-image:none; mask-image:none; }
  .page-content.pager::-webkit-scrollbar{ display:none; }
  .pager > section{ flex:0 0 100%; min-width:0; overflow-y:auto; -webkit-overflow-scrolling:touch; overscroll-behavior:contain;
                    scroll-snap-align:start; scroll-snap-stop:always; padding:14px 6px;
                    -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%);
                    mask-image:linear-gradient(180deg,transparent 0,#000 14px,#000 calc(100% - 14px),transparent 100%); }
"""

# 2本指・ダブルタップでの拡大を止める（ブラックジャック版の記事ページと同じスクリプト）
PINCH_JS = """<script>
/* 2本指・ダブルタップでの拡大の無効化（各アプリと同じ） */
(function(){
['gesturestart','gesturechange','gestureend'].forEach(function(t){document.addEventListener(t,function(e){e.preventDefault();},{passive:false});});
document.addEventListener('touchmove',function(e){if(e.touches.length>1)e.preventDefault();},{passive:false});
/* ダブルタップでの拡大の念のための対策: 素早い2回目のタップは普通のタップとして扱う */
var lt=0,st=null;document.addEventListener('touchstart',function(e){st=e.touches.length===1?{x:e.touches[0].clientX,y:e.touches[0].clientY}:null;},{passive:true});
document.addEventListener('touchend',function(e){var c=e.changedTouches[0];if(!st||!c||Math.abs(c.clientX-st.x)>=10||Math.abs(c.clientY-st.y)>=10)return;var n=Date.now();if(n-lt<350&&!e.target.closest('select,input,textarea')){e.preventDefault();var t=e.target.closest('button,a,summary,label');if(t)t.click();}lt=n;},{passive:false});})();
</script>
"""

# トップページ: ロゴがスクロールで見えなくなったら、左上のサイト名「Games」を出す
HEAD_JS = """<script>
(function(){var h=document.querySelector('.home-head'),l=document.querySelector('.site-logo'),w=document.querySelector('.wrap');
if(!h||!l||!w||!window.IntersectionObserver)return;
new IntersectionObserver(function(e){h.classList.toggle('show',!e[0].isIntersecting);},{root:w}).observe(l);})();
</script>
"""


def head_common(lang, url, title, desc, alts):
    L = LANG[lang]
    return f'''<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#0a3d2e">
<meta name="google-adsense-account" content="ca-pub-8958269603705149">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{L["site"]}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}site-icon-512.png?v={ICON_V}">
<!-- 検索結果のアイコン（Google）は、このアドレスから取られる。Google は「アドレスを変えないこと」としているので、版の番号（?v=）を付けず、今後も変えない -->
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" href="/site-icon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v={ICON_V}">'''


def alternates(fn):
    a = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + LANG[l]["dir"] + fn}">' for l in ORDER)
    return a + f'\n<link rel="alternate" hreflang="x-default" href="{BASE + fn}">'


def footer(lang, fn):
    """フッター: このサイトについて｜規約・プライバシー｜お問い合わせ と 言語の選択。fn は今のページ（トップページは ""）"""
    L = LANG[lang]
    up = "./" if L["dir"] == "" else "../"
    cur = "terms.html" if fn in POLICY else fn
    links = "".join(f'<a href="./{p}"{" aria-current=\"page\"" if p == cur else ""}>{L["foot"][i]}</a>' for i, p in enumerate(PAGES))
    opts = "".join(f'<option value="{l}" lang="{l}" data-href="{up + LANG[l]["dir"] + fn}"{" selected" if l == lang else ""}>{LANG[l]["name"]}</option>' for l in ORDER)
    return f'''<footer>
  <p class="footer-links">{links}</p>
  <label class="lang-picker" title="Language">{GLOBE}<select aria-label="Language / 言語" onchange="try{{localStorage.setItem('bjLang',this.value)}}catch(e){{}}location.href=this.options[this.selectedIndex].dataset.href">{opts}</select></label>
</footer>'''


def wbr(s):
    """文言の「|」を、日本語・中国語では改行してよい位置（<wbr>）に、ほかの言語では何もなしにする"""
    return html.escape(s, quote=False).replace("|", "<wbr>")


def home(lang):
    L, H = LANG[lang], HOME[lang]
    url = BASE + L["dir"]
    title = H["site"] + " | " + H["tag"]   # 名前（Games）だけでは何のサイトか分からないので、説明を付ける
    q = "?lang=" + lang   # アプリはこの言語で開く（日本語も付ける。付けないと、前にアプリで選んだ言語のまま開くため）
    items = "\n".join(
        f'      <li><a href="{APPS[i] + q}"><span><span class="t">{html.escape(name)}</span><span class="d">{wbr(d)}</span></span></a></li>'
        for i, (name, d) in enumerate(H["apps"]))
    G = GUIDES[lang]
    secs = "\n".join(
        f'      <div class="grp"><div class="gh"><h3>{html.escape(H["apps"][i][0])}</h3><a href="{APPS[i] + L["dir"] + g}">{html.escape(G["all"])} ›</a></div><ol>'
        + "".join(f'<li><a href="{APPS[i] + L["dir"] + f}">{html.escape(t, quote=False)}</a></li>' for f, t in it)
        + '</ol></div>'
        for i, (a, g, it) in enumerate(G["arts"]))
    # 日本語（ドメインの一番上）だけに置くもの: 所有者確認のタグ、検索結果のサイト名
    top = ''
    if lang == "ja":
        top = '''<!-- サイトの所有者確認用（Search Console・AdSense）。AdSense はドメインのトップページで確認するため、ここに置く -->
<meta name="google-site-verification" content="qkZHKfx9IrwYdXMTGgzPEJfvsBAdCzm8cgZHOSYMVjU" />
<!-- 検索結果に出るサイト名（Google はサイトの一番上のページのこの情報を使う） -->
<script type="application/ld+json">{"@context": "https://schema.org", "@type": "WebSite", "name": "Games", "alternateName": ["Games | テーブルゲームのルールと確率の練習", "ゲームズ"], "url": "https://happytaro0103.github.io/"}</script>
'''
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
{top}{head_common(lang, url, title, H["desc"], alternates(""))}
<!-- ホーム画面に追加したときの名前（英語の短い名前。アイコンの GAMES ロゴと同じ言葉）。開き方はブラウザのまま（各アプリのホーム画面の設定とぶつからないように） -->
<meta name="apple-mobile-web-app-title" content="Games">
<link rel="manifest" href="/manifest.webmanifest">
<style>{CSS_COMMON}{CSS_HOME}</style>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8958269603705149" crossorigin="anonymous"></script>
</head>
<body>
<header class="home-head" aria-hidden="true">{html.escape(H["site"])}</header>
<div class="wrap">
  <h1 class="logo"><img class="site-logo" src="/site-logo.png?v={ICON_V}" alt="{html.escape(H["site"], quote=True)}"></h1>
  <p class="about">{wbr(H.get("about", ""))}</p>
  <main>
    <ul class="apps">
{items}
    </ul>
  </main>
  <div class="guides">
    <h2>{html.escape(G["head"])}</h2>
    <section>
{secs}
    </section>
  </div>
  <p class="disclaimer">{wbr(H["note"])}</p>
</div>
{footer(lang, "")}
{HEAD_JS}{PINCH_JS}</body>
</html>
'''


def policies(lang, fn):
    """規約・プライバシーのページ（広告は置かない。中身の少ないページに広告があると審査で不利になりやすいため）。fn（terms.html / privacy-policy.html）の面を開いた状態で表示する。
    めくると、アドレス・タブの名前・言語の選択の行き先も、その面のものに書きかえる"""
    L = LANG[lang]
    idx = POLICY.index(fn)
    title, desc, _ = C[lang][fn]
    url = BASE + L["dir"] + fn
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == idx else "false"}" data-file="{p}" data-title="{html.escape(C[lang][p][0] + " | " + L["site"], quote=True)}">{C[lang][p][0]}</button>' for i, p in enumerate(POLICY))
    secs = "".join(f'<section role="tabpanel" aria-label="{C[lang][p][0]}"><main><article>\n<h1>{C[lang][p][0]}</h1>\n{C[lang][p][2].strip()}\n</article></main></section>\n' for p in POLICY)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
{head_common(lang, url, f"{title} | {L['site']}", desc, alternates(fn))}
<style>{CSS_COMMON}{CSS_LEGAL}{CSS_TABS}</style>
</head>
<body>
<header><a class="site-parent" href="{BASE + L["dir"]}">{L["site"]}</a><span class="sep"> / </span><span>{L["foot"][1]}</span></header>
<div class="tabs" role="tablist">{tabs}</div>
<div class="page-content pager">
{secs}</div>
{footer(lang, fn)}
<script>
(function(){{
  var pager = document.querySelector('.pager'), tabs = [].slice.call(document.querySelectorAll('.tabs button')), cur = {idx};
  function show(i){{
    cur = i;
    tabs.forEach(function(t, j){{ t.setAttribute('aria-selected', j === i ? 'true' : 'false'); }});
    var f = tabs[i].dataset.file;
    try {{ history.replaceState(null, '', './' + f); }} catch(e) {{}}
    document.title = tabs[i].dataset.title;
    document.querySelectorAll('.lang-picker option').forEach(function(o){{ o.dataset.href = o.dataset.href.replace(/[^/]*$/, f); }});
  }}
  pager.scrollLeft = pager.clientWidth * cur;
  tabs.forEach(function(t, i){{ t.addEventListener('click', function(){{ pager.scrollTo({{ left: pager.clientWidth * i, behavior: 'smooth' }}); show(i); }}); }});
  document.querySelectorAll('a[data-tab]').forEach(function(a){{ a.addEventListener('click', function(e){{ e.preventDefault(); tabs[+a.dataset.tab].click(); }}); }});
  pager.addEventListener('scroll', function(){{ var i = Math.round(pager.scrollLeft / pager.clientWidth); if(i !== cur) show(i); }}, {{ passive: true }});
  addEventListener('resize', function(){{ pager.scrollLeft = pager.clientWidth * cur; }});
}})();
</script>
{PINCH_JS}</body>
</html>
'''


def legal(lang, fn):
    L = LANG[lang]
    title, desc, body = C[lang][fn]
    url = BASE + L["dir"] + fn
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
{head_common(lang, url, f"{title} | {L['site']}", desc, alternates(fn))}
<style>{CSS_COMMON}{CSS_LEGAL}</style>
</head>
<body>
<header><a class="site-parent" href="{BASE + L["dir"]}">{L["site"]}</a><span class="sep"> / </span><span>{title}</span></header>
<div class="page-content">
<main>
<article>
<h1>{title}</h1>
{body.strip()}
</article>
</main>
</div>
{footer(lang, fn)}
{PINCH_JS}</body>
</html>
'''


for lang in ORDER:
    d = os.path.join(REPO, LANG[lang]["dir"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(home(lang))
    for fn in POLICY:
        open(os.path.join(d, fn), "w", encoding="utf-8").write(policies(lang, fn))
    for fn in ("about.html", "contact.html"):
        open(os.path.join(d, fn), "w", encoding="utf-8").write(legal(lang, fn))

# 親ページのサイトマップ（トップページと共通のページ）。sitemap.xml（目次）から読まれる
SITEMAP = ["", "about.html", "terms.html", "privacy-policy.html", "contact.html"]
urls = [BASE + LANG[l]["dir"] + fn for fn in SITEMAP for l in ORDER]
with open(os.path.join(REPO, "sitemap-site.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{u}</loc></url>\n")
    f.write("</urlset>\n")
print(f"{len(ORDER) * len(SITEMAP)} ページと sitemap-site.xml を作りました")

# 期限つき：ブラックジャックの古い住所 /blackjack-trainer/ から新しい住所 /blackjack/ へ移すページ（2026年12月。依頼者と合意）。
# 古い住所で得ていた検索の評価を新しい住所へ引き継がせるため（canonical と即時の移動）。サイトマップには入れない。
# 期限：2027年3月末。Search Console で検索結果が新しい住所に入れ替わったのを確かめたら、この部分と blackjack-trainer/ を消す。
OLD_BJ_PAGES = ["index.html", "blackjack-rules.html", "card-counting.html", "glossary.html", "guide.html", "hard-hands.html",
                "house-rules.html", "how-to-use.html", "myths.html", "pairs.html", "soft-hands.html", "strategy-chart.html", "strategy-guide.html"]
OLD_BJ_LANGS = ["", "en/", "es/", "ko/", "zh-hans/", "zh-hant/"]
def moved(to):
    t = html.escape(to, quote=True)
    return ('<!DOCTYPE html>\n<html lang="ja">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="color-scheme" content="dark">\n<meta name="theme-color" content="#0a3d2e">\n'
            '<style>html,body{background:#0a3d2e}body{margin:0;padding:24px 16px;color:#f4f1e8;font:16px/1.6 system-ui,sans-serif;animation:show 0s 1s both}'
            '@keyframes show{from{visibility:hidden}to{visibility:visible}}a{color:#8fd6b4}</style>\n'
            '<title>移動しました</title>\n'
            f'<link rel="canonical" href="{t}">\n'
            f'<meta http-equiv="refresh" content="0; url={t}">\n'
            f"<script>location.replace('{t}'+location.search+location.hash);</script>\n"
            '</head>\n<body>\n<p>このページは移動しました。<br>This page has moved.</p>\n'
            f'<p><a href="{t}">{t}</a></p>\n</body>\n</html>\n')
n = 0
for d in OLD_BJ_LANGS:
    for fn in OLD_BJ_PAGES:
        if d and fn == "index.html":
            continue
        to = BASE + "blackjack/" + d + ("" if fn == "index.html" else fn)
        p = os.path.join(REPO, "blackjack-trainer", d, fn)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(moved(to))
        n += 1
print(f"古い住所 /blackjack-trainer/ の移動のページを {n} ページ作りました（期限つき）")
