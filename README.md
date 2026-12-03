# happytaro0103.github.io

happytaro0103 の GitHub Pages（ドメイン直下）です。

## 公開中のアプリ
- [ブラックジャック基本戦略トレーナー](https://happytaro0103.github.io/blackjack-trainer/)（リポジトリ: [blackjack-trainer](https://github.com/happytaro0103/blackjack-trainer)）
- [バカラ トレーナー](https://happytaro0103.github.io/baccarat-trainer/)（リポジトリ: [baccarat-trainer](https://github.com/happytaro0103/baccarat-trainer)）

## このリポジトリの役割
- `ads.txt`、`robots.txt` … ドメイン直下に置く必要があるファイル
- `sitemap.xml` … サイトマップの目次（各アプリの sitemap.xml を並べる）。アプリを足したらここにも足す
- `index.html` … トップページ（サイト名「GAMES LAB」（ゲームズ・ラボ）。カードゲームに限らず、今後ほかのゲームも足す。各トレーナーへの入口。AdSense・Search Console の所有者確認用のタグもここに置く）
- `site-logo.png` … トップページ上部のロゴ（背景は透明、320px、ロゴは正方形の約88%）
- `favicon.ico`（16・32・48px）・`site-icon-192.png`・`site-icon-512.png`・`apple-touch-icon.png` … 検索結果・ホーム画面・共有用のアイコン（背景 #0a3d2e。iPhone は透明な部分を黒で塗るため透明にしない）
- そのほかの各 `.html` … 以前トレーナーを置いていたアドレスから、新しいアドレスへ移動するための転送ページ
- `sw.js` … 以前登録された Service Worker を解除するためのファイル
