# kiyokazusato.github.io

佐藤清和（Kiyokazu Sato）の研究者ウェブサイト：https://kiyokazusato.github.io/

GitHub Pages で配信する静的サイトです。

- `src/content.py`：すべての内容を一元管理（新スキーマ `PROFILE`, `RESEARCH_STREAMS`, `PUBLICATIONS`, `BOOKS`, `WORKING_PAPERS`, `CONFERENCE_PAPERS`, `PRESENTATIONS`, `GRANTS`, `MEDIA`, `REVIEWS`, `TEACHING`, `SERVICE`, `SOFTWARE`, `DATASETS` と旧スキーマ `LEGACY_*`）
- `src/migrate.py`：旧スキーマを新スキーマへ自動変換し、カテゴリ判定・研究ストリーム分類・ID 付与を行って `data/*.json` と `migration_report.md` を生成
- `src/build.py`：移行を実行したうえで `data/*.json` から全ページを生成

## 更新手順

1. `src/content.py` を編集します。新しい業績は該当する新スキーマのリストに追加します（`id`・`research_stream`・研究費の `status` は空欄でよく、自動で補完されます）。
2. 学術コラムを追加するときは、本文を `src/posts/<slug>.html` に置き、`content.py` の `POSTS` に登録します。
3. `python3 src/build.py` を実行します（移行 → `data/*.json` → HTML → `migration_report.md`）。外部 URL の確認を省く場合は `--no-network` を付けます。
   - ID は `data/id_registry.json` に記録され、再実行しても変わりません。
4. CV の PDF を更新する場合は、`python3 -m http.server 8080` でサイトを配信したうえで次を実行します。
   `google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=assets/cv.pdf http://localhost:8080/cv.html`
5. 変更をコミットして `main` にプッシュすると公開されます。

- 写真：画像を `assets/img/profile.jpg` に置き、`SITE['photo'] = '/assets/img/profile.jpg'` を設定します。
- URL が空の外部プロフィールリンクは表示されません。

## 構成

| パス | 内容 |
| --- | --- |
| `index.html` | Home |
| `research.html` | Research |
| `publications.html` | Publications（検索・フィルタ、BibTeX/RIS） |
| `working-papers.html` | Working Papers |
| `projects.html` | Projects |
| `teaching.html` | Teaching |
| `blog/` | Research Column（RSS: `blog/feed.xml`） |
| `cv.html`, `assets/cv.pdf` | CV |
| `contact.html` | Contact |
| `assets/css/style.css`, `assets/js/main.js` | スタイル・スクリプト |
| `data/*.json` | 移行後の正規化データ（自動生成） |
| `migration_report.md` | 移行検証レポート（自動生成） |
| `assets/citations/all.bib`, `all.ris` | 全業績の引用データ（自動生成） |
| `sitemap.xml`, `robots.txt` | SEO |
