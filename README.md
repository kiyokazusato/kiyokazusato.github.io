# kiyokazusato.github.io

佐藤清和（Kiyokazu Sato）の研究者ウェブサイト：https://kiyokazusato.github.io/

GitHub Pages で配信する静的サイトです。

- `src/content.py`：すべての内容を一元管理（新スキーマ `PROFILE`, `RESEARCH_STREAMS`, `PUBLICATIONS`, `BOOKS`, `WORKING_PAPERS`, `CONFERENCE_PAPERS`, `PRESENTATIONS`, `GRANTS`, `MEDIA`, `REVIEWS`, `TEACHING`, `SERVICE`, `SOFTWARE`, `DATASETS` と旧スキーマ `LEGACY_*`）
- `src/migrate.py`：旧スキーマを新スキーマへ自動変換し、カテゴリ判定・研究ストリーム分類・ID 付与を行って `data/*.json` と `migration_report.md` を生成
- `src/build.py`：移行を実行したうえで `data/*.json` から全ページを生成

## 更新手順

1. `src/content.py` を編集します。新しい業績は該当する新スキーマのリストに追加します（`id`・`research_stream`・研究費の `status` は空欄でよく、自動で補完されます）。
2. 研究ノートを追加するときは、本文を `src/posts/<slug>.html` に置き、`content.py` の `POSTS` に登録します。
3. `python3 src/build.py` を実行します（移行 → `data/*.json` → HTML → `migration_report.md`）。外部 URL の確認を省く場合は `--no-network` を付けます。
   - ID は `data/id_registry.json` に記録され、再実行しても変わりません。
4. CV の PDF を更新する場合は、`python3 -m http.server 8080` でサイトを配信したうえで次を実行します。
   `google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=assets/cv.pdf http://localhost:8080/cv.html`
5. 変更をコミットして `main` にプッシュすると公開されます。

- 写真：画像を `assets/img/profile.jpg` に置き、`SITE['photo'] = '/assets/img/profile.jpg'` を設定します。
- URL が空の外部プロフィールリンクは表示されません。

## アクセス解析

GoatCounter（Cookie 不使用・個人を特定しない）で閲覧数と操作を記録します。

1. https://www.goatcounter.com/signup でサイトを登録し、コード（`xxx.goatcounter.com` の `xxx`）を決めます。
2. `assets/js/analytics.js` の `GOATCOUNTER_CODE = ''` にコードを入れてプッシュすると計測が始まります（空欄のあいだは何も送信しません）。フッターに計測中の注記が自動で表示されます。
3. 自分の閲覧を除外するには、使うブラウザごとに一度 `https://kiyokazusato.github.io/#toggle-goatcounter` を開きます。
4. 記録される操作イベント：`download/…`（PDF・BibTeX・RIS）、`outbound/…`（外部リンク）、`cite-bib/<ID>`・`cite-ris/<ID>`・`copy-apa/<ID>`（個別業績の引用取得）、`abstract/<ID>`（Abstract の展開）。
5. 日々の確認は GoatCounter のダッシュボードで行えます。期間別の集計レポートと長期記録は次で作成します（GoatCounter の Settings → API で「Read statistics」権限のトークンを発行）。

   ```
   export GOATCOUNTER_TOKEN=トークン
   python3 tools/analytics_report.py --code xxx            # 直近30日
   python3 tools/analytics_report.py --code xxx --days 90
   ```

   `analytics/report_*.md`（レポート）、`analytics/<期間>/*.csv`（日次・ページ別・イベント別・参照元・国）、`analytics/history/daily_pages.csv`（日次×ページの累積記録）が作られます。`analytics/` は公開しないよう `.gitignore` に入れてあります。

## 構成

| パス | 内容 |
| --- | --- |
| `index.html` | Home |
| `research.html` | Research |
| `publications.html` | Publications（検索・フィルタ、BibTeX/RIS） |
| `working-papers.html` | Working Papers |
| `projects.html` | Projects |
| `teaching.html` | Teaching |
| `blog/` | Research Notes（RSS: `blog/feed.xml`） |
| `cv.html`, `assets/cv.pdf` | CV |
| `contact.html` | Contact |
| `assets/css/style.css`, `assets/js/main.js` | スタイル・スクリプト |
| `assets/js/analytics.js` | アクセス解析（GoatCounter の読み込みとイベント記録） |
| `tools/analytics_report.py` | アクセス解析レポートの作成 |
| `data/*.json` | 移行後の正規化データ（自動生成） |
| `migration_report.md` | 移行検証レポート（自動生成） |
| `assets/citations/all.bib`, `all.ris` | 全業績の引用データ（自動生成） |
| `sitemap.xml`, `robots.txt` | SEO |
