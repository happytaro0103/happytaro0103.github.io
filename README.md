# ブラックジャック基本戦略トレーナー

ブラックジャックの基本戦略（ベーシックストラテジー）を問題形式で練習できるWebアプリと、基本戦略の解説ページです。

公開URL: https://happytaro0103.github.io/

## 主な機能
- ハード・ソフト・ペアの問題をランダムに出題し、正解と理由を表示
- ハウスルール（S17/H17、DAS、サレンダー、ダブルダウン制限）に合わせて正解・戦略表が切り替わる（4〜8デッキ用）
- 忘却曲線に基づく復習（数問後に出し直し → 1・3・7・14・30日後に確認）
- 成績・復習リストは端末内に保存（エクスポート／インポート可）
- PWA対応（ホーム画面に追加・オフライン利用）

## ファイル構成
- `index.html` … トレーナー本体（HTML・CSS・JavaScript を1ファイルに格納）
- `guide.html` ほか解説ページ6つ、共通スタイル `guide.css`
- `privacy-policy.html`、`contact.html`
- `sw.js`、`manifest.webmanifest` … PWA用
- `ads.txt`、`sitemap.xml`、`robots.txt`
