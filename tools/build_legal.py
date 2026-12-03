"""共通のプライバシーポリシー・お問い合わせ（6言語）と、親ページのサイトマップを作る。
使い方: python3 tools/build_legal.py（リポジトリのどこからでも実行可）
本文は tools/legal_content.py を直す（HTML を手で直さない）。簡体字中国語は繁体字から tools/t2s.py で作る。
ブラックジャック版・バカラ版のフッターの「プライバシーポリシー」「お問い合わせ」は、ここで作るページを指す。
"""
import os, sys, html
sys.dont_write_bytecode = True
NS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(NS)
sys.path.insert(0, NS)
from legal_content import C
from t2s import to_hans

BASE = "https://happytaro0103.github.io/"
PAGES = ["privacy-policy.html", "contact.html"]
CUR = ' aria-current="page"'
ORDER = ["ja", "en", "zh-Hans", "zh-Hant", "ko", "es"]   # 言語の並び（ブラックジャック版と同じ）
LANG = {
    "ja": dict(dir="", name="日本語", site="ゲーム学習トレーナー", foot=("プライバシーポリシー", "お問い合わせ"), lang_label="言語"),
    "en": dict(dir="en/", name="English", site="Game Learning Trainer", foot=("Privacy policy", "Contact"), lang_label="Language"),
    "es": dict(dir="es/", name="Español", site="Game Learning Trainer", foot=("Política de privacidad", "Contacto"), lang_label="Idioma"),
    "zh-Hant": dict(dir="zh-hant/", name="繁體中文", site="Game Learning Trainer", foot=("隱私權政策", "聯絡我們"), lang_label="語言"),
    "ko": dict(dir="ko/", name="한국어", site="Game Learning Trainer", foot=("개인정보 처리방침", "문의"), lang_label="언어"),
}
LANG["zh-Hans"] = dict(LANG["zh-Hant"], dir="zh-hans/", name="简体中文", foot=tuple(to_hans(x) for x in LANG["zh-Hant"]["foot"]), lang_label=to_hans(LANG["zh-Hant"]["lang_label"]))
C["zh-Hans"] = {fn: [to_hans(x) for x in v] for fn, v in C["zh-Hant"].items()}

CSS = """
  :root{ --bg:#0a3d2e; --sub:rgba(255,255,255,0.66); --link:#8fd6b4; --line:rgba(255,255,255,0.12); }
  *{ box-sizing:border-box; }
  html{ -webkit-text-size-adjust:100%; text-size-adjust:100%; }
  body{ margin:0; min-height:100vh; background:var(--bg); color:#fff; line-height:1.8;
        font-family:"Hiragino Kaku Gothic ProN","Yu Gothic",Meiryo,sans-serif;
        padding:calc(env(safe-area-inset-top) + 24px) 16px calc(env(safe-area-inset-bottom) + 16px); }
  main, header, footer{ max-width:640px; margin-left:auto; margin-right:auto; }
  /* 一番上のサイト名: 各アプリと同じ「ゲーム学習トレーナー / ページ名」。親ページへのリンクは普通の太さの緑・下線なし */
  header{ text-align:center; font-size:min(0.85rem, 3.9vw); letter-spacing:0.02em; margin-bottom:12px; text-wrap:balance; }
  header .site-parent{ font-weight:400; text-decoration:none; }
  a{ color:var(--link); }
  h1{ font-size:1.25rem; margin:0 0 16px; }
  h2{ font-size:1rem; margin:24px 0 8px; }
  p{ margin:0 0 12px; font-size:0.95rem; }
  .contact-box{ border-top:1px solid var(--line); padding-top:4px; margin-top:16px; }
  .note, .enacted-date{ color:var(--sub); font-size:0.85rem; }
  footer{ margin-top:32px; padding-top:12px; border-top:1px solid var(--line); font-size:0.75rem; color:var(--sub); }
  footer p{ margin:0 0 8px; font-size:0.75rem; }
  footer a{ color:var(--sub); margin-right:14px; }
  footer a[aria-current]{ color:#fff; text-decoration:none; }
"""


def page(lang, fn):
    L = LANG[lang]
    title, desc, body = C[lang][fn]
    url = BASE + L["dir"] + fn
    up = "./" if L["dir"] == "" else "../"
    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE + LANG[l]["dir"] + fn}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE + fn}">'
    other = PAGES[1 - PAGES.index(fn)]
    langs = "".join(
        f'<a href="{up + LANG[l]["dir"] + fn}" lang="{l}"{CUR if l == lang else ""}>{LANG[l]["name"]}</a>'
        for l in ORDER)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="google-adsense-account" content="ca-pub-8958269603705149">
<title>{title} | {L["site"]}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{L["site"]}">
<meta property="og:title" content="{title} | {L["site"]}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}site-icon-512.png?v=3">
<link rel="icon" href="/favicon.ico?v=3" sizes="48x48">
<link rel="icon" type="image/png" href="/site-icon-192.png?v=3" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">
<style>{CSS}</style>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8958269603705149" crossorigin="anonymous"></script>
</head>
<body>
<header><a class="site-parent" href="{BASE}">{L["site"]}</a> / {title}</header>
<main>
<article>
<h1>{title}</h1>
{body.strip()}
</article>
</main>
<footer>
  <p><a href="./{other}">{L["foot"][PAGES.index(other)]}</a></p>
  <p>{L["lang_label"]}: {langs}</p>
</footer>
</body>
</html>
'''


for lang in ORDER:
    d = os.path.join(REPO, LANG[lang]["dir"])
    os.makedirs(d, exist_ok=True)
    for fn in PAGES:
        open(os.path.join(d, fn), "w", encoding="utf-8").write(page(lang, fn))

# 親ページのサイトマップ（トップページと共通のページ）。sitemap.xml（目次）から読まれる
urls = [BASE] + [BASE + LANG[l]["dir"] + fn for fn in PAGES for l in ORDER]
with open(os.path.join(REPO, "sitemap-site.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{u}</loc></url>\n")
    f.write("</urlset>\n")
print(f"{len(ORDER) * len(PAGES)} ページと sitemap-site.xml を作りました")
