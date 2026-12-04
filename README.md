# happytaro0103.github.io

happytaro0103 の GitHub Pages（ドメイン直下）です。

## 公開中のアプリ
- [ブラックジャック基本戦略トレーナー](https://happytaro0103.github.io/blackjack-trainer/)（リポジトリ: [blackjack-trainer](https://github.com/happytaro0103/blackjack-trainer)）
- [バカラ トレーナー](https://happytaro0103.github.io/baccarat-trainer/)（リポジトリ: [baccarat-trainer](https://github.com/happytaro0103/baccarat-trainer)）

## このリポジトリの役割
- `ads.txt`、`robots.txt` … ドメイン直下に置く必要があるファイル
- `sitemap.xml` … サイトマップの目次（親ページの sitemap-site.xml と、各アプリの sitemap.xml を並べる）。アプリを足したらここにも足す
- `terms.html`・`privacy-policy.html`・`contact.html`（6言語。日本語以外は `en/` `es/` `ko/` `zh-hant/` `zh-hans/`）… 全アプリ共通の「規約・プライバシー」（利用規約とプライバシーポリシーを上の切りかえ・横のスワイプでめくる1つのページ。terms.html は利用規約、privacy-policy.html はプライバシーポリシーの面で開く）とお問い合わせ。本文は `tools/legal_content.py`（利用規約は `TERMS`）を直し、`python3 tools/build_site.py` で作り直す（トップページ6言語と `sitemap-site.xml` も作られる。HTML を手で直さない）
- `index.html`（6言語。日本語以外は `en/index.html` など）… トップページ（サイト名「ゲーム学習トレーナー」。文言は `tools/legal_content.py` の `HOME`、作り直しは `python3 tools/build_site.py`。各言語のアプリへのリンクは `?lang=` でその言語のアプリを開く。上から サイト名・GAMES ロゴ・アプリの一覧。見た目は各アプリのメニューと解説ガイドの目次に合わせる（一覧は 緑の題名・灰色の説明・右に›）。アプリを足したら、一覧に題名と何ができるかの説明を足す。カードゲームに限らず、今後ほかのゲームも足す。各トレーナーへの入口。AdSense・Search Console の所有者確認用のタグと、検索結果のサイト名（構造化データ）は日本語のページだけに置く）
- フッター（全ページ共通）… 「規約・プライバシー｜お問い合わせ」と言語の選択。ブラックジャック版・バカラ版の記事ページのフッターと同じ形
- `manifest.webmanifest` … ホーム画面に追加したときの名前（短い名前「Games」、正式名「Game Learning Trainer」）。開き方はブラウザのまま
- `favicon.ico`（16・32・48px）・`site-icon-192.png`・`site-icon-512.png`・`apple-touch-icon.png` … 検索結果・ホーム画面・共有用のアイコン（背景 #0a3d2e。iPhone は透明な部分を黒で塗るため透明にしない）。透明な512pxのロゴ1枚から、#0a3d2e の背景に重ねて作る。差し替えたら、読み込むアドレスの `?v=` の番号（manifest.webmanifest と tools/build_site.py の `ICON_V`）を上げる（同じ名前の画像を Safari が覚えたまま使うため）
- `site-logo.png` … トップページの上に出す背景が透明な GAMES ロゴ（透明な512pxのロゴを360pxに縮めたもの。ロゴを差し替えたら作り直し、tools/build_site.py の `ICON_V` も上げる）
- そのほかの各 `.html`（`en/` の記事も）… 以前トレーナーを置いていたアドレスから、新しいアドレスへ移動するための転送ページ
- `sw.js` … 以前登録された Service Worker を解除するためのファイル
