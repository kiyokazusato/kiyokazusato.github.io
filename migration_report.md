# Migration Report

- 生成日: 2026-12-04
- 入力: `src/content.py`（新スキーマのルート構造 + 旧スキーマ `LEGACY_*`）
- 出力: `data/*.json`
- 生成コマンド: `python3 src/build.py`（または `python3 src/migrate.py`）

## Quality Check

| 項目 | 結果 |
| --- | --- |
| 移行カバレッジ 100% | PASS（112/112 = 100%） |
| レコード欠落なし | PASS（欠落 0 件） |
| URL の保持 | PASS（4/4 件） |
| リンク切れなし（内部） | PASS（17 ページ・669 リンク中 0 件） |
| リンク切れなし（データ中の外部 URL） | PASS（5 件中 0 件） |
| 刊行年の欠落なし | PASS（0 件） |
| ID の重複なし | PASS（105 件中 重複 0 件） |

## Summary

- 入力レコード総数: **112**
- 移行後レコード総数: **105**（旧論文の補足資料から生成したデータセットを含む）
- 研究ストリーム: 10 件 / 旧表示構造（LEGACY_STREAMS・LEGACY_RESEARCH_AREAS）: 9 件を研究ストリームに対応付け

## Records by Category

| カテゴリ | 件数 | 出力ファイル |
| --- | ---: | --- |
| PUBLICATIONS | 23 | `data/publications.json` |
| BOOKS | 2 | `data/books.json` |
| WORKING_PAPERS | 1 | `data/working_papers.json` |
| CONFERENCE_PAPERS | 8 | `data/conference_papers.json` |
| PRESENTATIONS | 32 | `data/presentations.json` |
| GRANTS | 4 | `data/grants.json` |
| REVIEWS | 1 | `data/reviews.json` |
| MEDIA | 4 | `data/media.json` |
| NEWS | 3 | `data/news.json` |
| RESEARCH_PROGRAMS | 6 | `data/research_programs.json` |
| DATASETS | 1 | `data/datasets.json` |
| TEACHING | 4 | `data/teaching.json` |
| SERVICE | 16 | `data/service.json` |
| SOFTWARE | 0 | `data/software.json` |

## Translators

| トランスレータ | 入力 | 出力先 |
| --- | --- | --- |
| legacy_publications | `LEGACY_PAPERS[0]` | WORKING_PAPERS |
| legacy_publications (supplements) | `LEGACY_PAPERS[0].supplements[0]` | DATASETS |
| legacy_projects | `LEGACY_PROJECTS[0]` | RESEARCH_PROGRAMS |
| legacy_projects | `LEGACY_PROJECTS[1]` | RESEARCH_PROGRAMS |
| legacy_projects | `LEGACY_PROJECTS[2]` | RESEARCH_PROGRAMS |
| legacy_projects | `LEGACY_PROJECTS[3]` | RESEARCH_PROGRAMS |
| legacy_news | `LEGACY_NEWS[0]` | NEWS |
| legacy_news | `LEGACY_NEWS[1]` | NEWS |
| legacy_news | `LEGACY_NEWS[2]` | NEWS |
| legacy_cv | `LEGACY_CV[employment][0]` | PROFILE.employment |
| content.py (new schema) | `GRANTS[0]` | GRANTS |
| content.py (new schema) | `GRANTS[1]` | GRANTS |
| content.py (new schema) | `GRANTS[2]` | GRANTS |
| content.py (new schema) | `GRANTS[3]` | GRANTS |
| content.py (new schema) | `TEACHING[0]` | TEACHING |
| content.py (new schema) | `TEACHING[1]` | TEACHING |
| content.py (new schema) | `TEACHING[2]` | TEACHING |
| content.py (new schema) | `TEACHING[3]` | TEACHING |
| content.py (new schema) | `SERVICE[0]` | SERVICE |
| content.py (new schema) | `SERVICE[1]` | SERVICE |
| content.py (new schema) | `SERVICE[2]` | SERVICE |
| content.py (new schema) | `SERVICE[3]` | SERVICE |
| content.py (new schema) | `SERVICE[4]` | SERVICE |
| content.py (new schema) | `SERVICE[5]` | SERVICE |
| content.py (new schema) | `SERVICE[6]` | SERVICE |
| content.py (new schema) | `SERVICE[7]` | SERVICE |
| content.py (new schema) | `SERVICE[8]` | SERVICE |
| content.py (new schema) | `SERVICE[9]` | SERVICE |
| content.py (new schema) | `SERVICE[10]` | SERVICE |
| content.py (new schema) | `SERVICE[11]` | SERVICE |
| content.py (new schema) | `SERVICE[12]` | SERVICE |
| content.py (new schema) | `SERVICE[13]` | SERVICE |
| content.py (new schema) | `SERVICE[14]` | SERVICE |
| content.py (new schema) | `SERVICE[15]` | SERVICE |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[専門分野][0]` | PROFILE.specializations_ja |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[専門分野キーワード][0]` | PROFILE.keywords_ja |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[研究課題][0]` | RESEARCH_PROGRAMS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[研究課題][1]` | RESEARCH_PROGRAMS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[著書][0]` | BOOKS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[著書][1]` | BOOKS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][0]` | WORKING_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][1]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][2]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][3]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][4]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][5]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][6]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][7]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][8]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][9]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][10]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][11]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][12]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][13]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][14]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][15]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][16]` | CONFERENCE_PAPERS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][17]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][18]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][19]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][20]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][21]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][22]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][23]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][24]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][25]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][26]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][27]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][28]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][29]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][30]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[論文][31]` | PUBLICATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][0]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][1]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][2]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][3]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][4]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][5]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][6]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][7]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][8]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][9]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][10]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][11]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][12]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][13]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][14]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][15]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][16]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][17]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][18]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][19]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][20]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][21]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][22]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][23]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][24]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][25]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][26]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][27]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][28]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][29]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][30]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[講演・口頭発表等][31]` | PRESENTATIONS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[その他（報告書など）][0]` | REVIEWS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[その他（報告書など）][1]` | MEDIA |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[その他（報告書など）][2]` | MEDIA |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[その他（報告書など）][3]` | MEDIA |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[その他（報告書など）][4]` | MEDIA |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[科研費][0]` | GRANTS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[科研費][1]` | GRANTS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[科研費][2]` | GRANTS |
| legacy_researcher_db | `LEGACY_RESEARCHER_DB[科研費][3]` | GRANTS |

## Generated IDs

| ID | カテゴリ | タイトル | 研究ストリーム | 移行元 |
| --- | --- | --- | --- | --- |
| PUB2024_001 | PUBLICATIONS | 不確実性下における人的資本投資評価モデル―付加価値生産性に関するリアルオプション分析― | RS7（副: RS4） | `LEGACY_RESEARCHER_DB[論文][1]` |
| PUB2023_001 | PUBLICATIONS | 会計情報空間における利速会計モデルの展開 ―企業運動方程式の定式化に関する試論― | RS6 | `LEGACY_RESEARCHER_DB[論文][2]` |
| PUB2022_001 | PUBLICATIONS | 残余利益オプションモデルによる株式価値評価 -残余利益評価に対する非線形確率手法の実装- | RS5 | `LEGACY_RESEARCHER_DB[論文][3]` |
| PUB2021_001 | PUBLICATIONS | キャピタル・ダイナミックスによる株式価値評価 | RS6（副: RS5） | `LEGACY_RESEARCHER_DB[論文][4]` |
| PUB2019_001 | PUBLICATIONS | 「資本コストポテンシャル」によるROEの再評価ーROEは大きければ良いのか？ー | RS6 | `LEGACY_RESEARCHER_DB[論文][7]` |
| PUB2016_001 | PUBLICATIONS | 残余利益オプションモデルによるインターネット企業の株式評価 | RS5 | `LEGACY_RESEARCHER_DB[論文][9]` |
| PUB2014_001 | PUBLICATIONS | 経営者のリスク選好が反映された確率的CVP分析の検討 | RS3 | `LEGACY_RESEARCHER_DB[論文][11]` |
| PUB2013_002 | PUBLICATIONS | 財産・損益・収支のオプション価値 | RS4 | `LEGACY_RESEARCHER_DB[論文][15]` |
| PUB2013_001 | PUBLICATIONS | 確率的CVP分析とオプション理論に基づく株式価値評価モデル (村上和光教授退職記念号) | RS3（副: RS5） | `LEGACY_RESEARCHER_DB[論文][17]` |
| PUB2012_001 | PUBLICATIONS | マルチンゲール測度に基づくCVP分析の拡張可能性 : 佐藤[2010]・佐藤[2011]における問題点の検証と修正 (伍 | RS3 | `LEGACY_RESEARCHER_DB[論文][18]` |
| PUB2011_001 | PUBLICATIONS | 確率的CVP分析--離散時間モデル | RS3 | `LEGACY_RESEARCHER_DB[論文][19]` |
| PUB2010_001 | PUBLICATIONS | 不確実性下におけるCVP分析の連続時間モデルへの拡張 | RS3 | `LEGACY_RESEARCHER_DB[論文][20]` |
| PUB2009_001 | PUBLICATIONS | Theory of Force Accounting Applied to Detecting Earnings Man | RS1 | `LEGACY_RESEARCHER_DB[論文][21]` |
| PUB2008_001 | PUBLICATIONS | Analysis on Earnings Management Using Real Option Approach | RS1（副: RS4） | `LEGACY_RESEARCHER_DB[論文][22]` |
| PUB2007_001 | PUBLICATIONS | 自治体病院における管理者の選任と採算性 | RS2 | `LEGACY_RESEARCHER_DB[論文][23]` |
| PUB2007_002 | PUBLICATIONS | 自治体病院の採算性評価式--LIMによる社会的コストの推定 | RS2 | `LEGACY_RESEARCHER_DB[論文][24]` |
| PUB2005_001 | PUBLICATIONS | 自治体病院における経営状況の分析--地方公営企業法の全部適用と経営状況との関連性 | RS2 | `LEGACY_RESEARCHER_DB[論文][25]` |
| PUB2004_002 | PUBLICATIONS | 非営利情報に基づく裁量的利益調整行動の分析 | RS2（副: RS1） | `LEGACY_RESEARCHER_DB[論文][26]` |
| PUB2004_001 | PUBLICATIONS | キャッシュ・フロー分岐点による利益調整行動の分析 | RS1 | `LEGACY_RESEARCHER_DB[論文][27]` |
| PUB2003_001 | PUBLICATIONS | Accrual-Based Risk Reduction - An Indicator to Identify Mana | RS0 | `LEGACY_RESEARCHER_DB[論文][28]` |
| PUB2002_001 | PUBLICATIONS | 裁量的会計発生高の「意味」と測定方法--キャッシュ・フロー分岐点に基づく裁量性の識別基準 | RS1 | `LEGACY_RESEARCHER_DB[論文][29]` |
| PUB1999_002 | PUBLICATIONS | 非営利組織体の運営成果の測定法 | RS2 | `LEGACY_RESEARCHER_DB[論文][30]` |
| PUB1999_001 | PUBLICATIONS | オプション価格式のCVP分析への応用--損益分岐点を権利行使価格とする業績予測モデル | RS3 | `LEGACY_RESEARCHER_DB[論文][31]` |
| BOOK2000_001 | BOOKS | キャッシュ・フロー情報－ブームの異現象を超えて－ |  | `LEGACY_RESEARCHER_DB[著書][0]` |
| BOOK1996_001 | BOOKS | 現代 国際会計 |  | `LEGACY_RESEARCHER_DB[著書][1]` |
| WP2026_001 | WORKING_PAPERS | An angle-based measure of price impact in cryptocurrency mar | RS0 | `LEGACY_PAPERS[0]` |
| CONF2020_001 | CONFERENCE_PAPERS | Mathematical Model Describing Design Processes of Fashion Ap | RS0 | `LEGACY_RESEARCHER_DB[論文][5]` |
| CONF2019_001 | CONFERENCE_PAPERS | 残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－ | RS5 | `LEGACY_RESEARCHER_DB[論文][6]` |
| CONF2016_001 | CONFERENCE_PAPERS | Accountability and Real Option: Equity Valuation based on No | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[論文][8]` |
| CONF2015_001 | CONFERENCE_PAPERS | リアルオプション･アプローチによるＣＶＰ分析の理論的拡張 | RS3（副: RS4） | `LEGACY_RESEARCHER_DB[論文][10]` |
| CONF2015_002 | CONFERENCE_PAPERS | 残余利益のリアルオプション的性質に基づく株式価値評価法 | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[論文][12]` |
| CONF2014_001 | CONFERENCE_PAPERS | リアルオプション・アプローチによるRIMの拡張 | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[論文][13]` |
| CONF2014_002 | CONFERENCE_PAPERS | 「入れ子」構造を有する残余利益に基づく企業価値評価モデル | RS5 | `LEGACY_RESEARCHER_DB[論文][14]` |
| CONF2013_001 | CONFERENCE_PAPERS | 確率的ＣＶＰ分析による株式価値評価モデル | RS3（副: RS5） | `LEGACY_RESEARCHER_DB[論文][16]` |
| PRES2024_002 | PRESENTATIONS | リアルオプションアプローチによる人的資本投資の最適評価 | RS7（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][0]` |
| PRES2024_001 | PRESENTATIONS | 不確実性下における人的資本投資評価モデル ―付加価値生産性に関するリアルオプション分析― | RS7（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][1]` |
| PRES2022_001 | PRESENTATIONS | 会計情報空間と企業運動方程式 ―力学的アプローチ | RS6 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][2]` |
| PRES2021_002 | PRESENTATIONS | 「資本コスト場」における財政状態予測モデル―企業運動方程式によるリアルオプション分析－ | RS6（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][3]` |
| PRES2020_001 | PRESENTATIONS | ファッション衣料設計における顧客部分集合把握の重要性-シミュレーション・モデルの構築- | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][4]` |
| PRES2021_001 | PRESENTATIONS | 「会計場」における企業運動方程式 | RS6 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][5]` |
| PRES2020_002 | PRESENTATIONS | ファッション衣料設計における顧客部分集合把握の重要性-日本のファッション企業による中国市場進出失敗の分析- | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][6]` |
| PRES2019_005 | PRESENTATIONS | リアルオプション価値と資本コストポテンシャルによって調整された残余利益モデル | RS6（副: RS4, RS5） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][7]` |
| PRES2019_006 | PRESENTATIONS | 残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－ | RS5 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][8]` |
| PRES2019_003 | PRESENTATIONS | ファッション衣料製品販売動向に基づく顧客集団の嗜好調査 -顧客行動空間把握のための実践活動- | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][9]` |
| PRES2019_001 | PRESENTATIONS | システム・ダイナミックスによる「のれん」評価-LVMHによるBVLGARI買収を事例として- | RS6 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][10]` |
| PRES2019_004 | PRESENTATIONS | ファッション衣料設計における行動空間認知の重要性-百貨店取引とSPA業態の比較を通しての考察- | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][11]` |
| PRES2019_002 | PRESENTATIONS | ファッション企業のテナント出店成否の条件 | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][12]` |
| PRES2018_002 | PRESENTATIONS | コストポテンシャルを有する空間ベクトル場における ROE の再評価 | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][13]` |
| PRES2018_001 | PRESENTATIONS | ROEは大きいほど良いのか？ -空間ベクトル場における利益変動モデルによる検討- | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][14]` |
| PRES2017_002 | PRESENTATIONS | 動学的会計モデルによる株式価値の推定―システム・ダイナミックスによる株式価値評価－ | RS6（副: RS5） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][15]` |
| PRES2017_001 | PRESENTATIONS | リアルオプションとアカウンティング・ダイナミックス | RS6（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][16]` |
| PRES2016_001 | PRESENTATIONS | アカウンタビリティーとリアルオプション | RS4 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][17]` |
| PRES2015_001 | PRESENTATIONS | リアルオプション･アプローチによるＣＶＰ分析の理論的拡張 | RS3（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][18]` |
| PRES2015_003 | PRESENTATIONS | 残余利益モデルで推定する株式のリアルオプション価値 | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][19]` |
| PRES2014_002 | PRESENTATIONS | リアルオプション・アプローチによる企業価値評価法 ―売上高の不確実性・原価態様の非対称性・端末価値の推定― | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][20]` |
| PRES2015_002 | PRESENTATIONS | 残余利益のリアルオプション的性質に基づく株式価値評価法 | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][21]` |
| PRES2014_001 | PRESENTATIONS | リアルオプション・アプローチによるRIMの拡張 | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][22]` |
| PRES2013_001 | PRESENTATIONS | Stock Valuation Model based on Stochastic CVP analysis | RS3 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][23]` |
| PRES2013_002 | PRESENTATIONS | 経営者のリスク選好を反映した短期利益計画に関する考察 | RS0 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][24]` |
| PRES2014_003 | PRESENTATIONS | 「入れ子」構造を有する残余利益に基づく企業価値評価モデル | RS5 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][25]` |
| PRES2012_001 | PRESENTATIONS | マルチンゲール測度に基づく確率的CVP分析の拡張 | RS3 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][26]` |
| PRES2012_002 | PRESENTATIONS | 「確率的CVP分析」と「オプション理論」に基づく株式価値評価モデル | RS3（副: RS5） | `LEGACY_RESEARCHER_DB[講演・口頭発表等][27]` |
| PRES2011_001 | PRESENTATIONS | 「売上高の不確実性」と「原価態様の非対称性」 に基づくＣＶＰ分析 | RS3 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][28]` |
| PRES2010_001 | PRESENTATIONS | 不確実性下のＣＶＰ分析 －確率過程の導入－ | RS3 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][29]` |
| PRES2007_001 | PRESENTATIONS | 自治体病院の価値評価式 ―LIMによる社会的コストの推定― | RS2 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][30]` |
| PRES2006_001 | PRESENTATIONS | 自治体病院における管理者の選任と採算性 | RS2 | `LEGACY_RESEARCHER_DB[講演・口頭発表等][31]` |
| GRANT2025_001 | GRANTS | 人的資本投資に関する業績評価及び企業価値評価のためのリアルオプション法の応用研究 | RS7（副: RS5, RS4） | `GRANTS[0]` |
| GRANT2022_001 | GRANTS | 機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析 | RS8（副: RS4） | `GRANTS[1]` |
| GRANT2015_001 | GRANTS | リアルオプション法の利益計画(CVP)及び株式価値評価(RIM)への応用研究 | RS3（副: RS4, RS5） | `GRANTS[2]` |
| GRANT2012_001 | GRANTS | オプション理論を応用した原価態様の非対称性に基づくCVP分析の研究 | RS3 | `GRANTS[3]` |
| REV2026_001 | REVIEWS | 田村威文著『ニュートン力学で考える企業会計』 |  | `LEGACY_RESEARCHER_DB[その他（報告書など）][0]` |
| MEDIA2025_001 | MEDIA | 力学と会計学（1）構造と動態 |  | `LEGACY_RESEARCHER_DB[その他（報告書など）][1]` |
| MEDIA2025_002 | MEDIA | 力学と会計学（2）量子力学の知見 |  | `LEGACY_RESEARCHER_DB[その他（報告書など）][2]` |
| MEDIA2018_001 | MEDIA | 編集後記 |  | `LEGACY_RESEARCHER_DB[その他（報告書など）][3]` |
| MEDIA2017_001 | MEDIA | リアルオプションと三式簿記 |  | `LEGACY_RESEARCHER_DB[その他（報告書など）][4]` |
| NEWS2026_003 | NEWS | 研究者ウェブサイトを公開しました。 |  | `LEGACY_NEWS[0]` |
| NEWS2026_001 | NEWS | “An Angle-Based Measure of Price Impact in Cryptocurrency Ma |  | `LEGACY_NEWS[1]` |
| NEWS2026_002 | NEWS | “An Angle-Based Measure of Price Impact in Cryptocurrency Ma |  | `LEGACY_NEWS[2]` |
| PROJ2026_002 | RESEARCH_PROGRAMS | 資本予算に関する理論研究 | RS0 | `LEGACY_PROJECTS[0]` |
| PROJ2026_001 | RESEARCH_PROGRAMS | 人的資本投資に関する理論研究 | RS7 | `LEGACY_PROJECTS[1]` |
| PROJ2026_004 | RESEARCH_PROGRAMS | 資本予算における権限配分と管理会計システム | RS0 | `LEGACY_PROJECTS[2]` |
| PROJ2026_003 | RESEARCH_PROGRAMS | 角度に基づく価格インパクト指標と危機時の暗号資産市場 | RS0 | `LEGACY_PROJECTS[3]` |
| PROJ2026_006 | RESEARCH_PROGRAMS | 機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析 | RS8（副: RS4） | `LEGACY_RESEARCHER_DB[研究課題][0]` |
| PROJ2026_005 | RESEARCH_PROGRAMS | リアルオプションアプローチによる企業価値評価 | RS5（副: RS4） | `LEGACY_RESEARCHER_DB[研究課題][1]` |
| DATA2026_001 | DATASETS | 再現用パッケージ（Zenodo） — An angle-based measure of price impact in |  | `LEGACY_PAPERS[0].supplements[0]` |
| TEACH2026_003 | TEACHING | 財務会計論、財務分析論、財務会計論演習、卒業研究 |  | `TEACHING[0]` |
| TEACH2026_002 | TEACHING | 財務会計特論、財務分析論、財務会計論演習、財務分析論演習、異分野研究探査Ⅰ・Ⅱ |  | `TEACHING[1]` |
| TEACH2026_004 | TEACHING | 財務分析論、財務会計特論 |  | `TEACHING[2]` |
| TEACH2026_001 | TEACHING | 簿記論、工業簿記 |  | `TEACHING[3]` |
| SERV2026_006 | SERVICE | 日本リアルオプション学会 理事 |  | `SERVICE[0]` |
| SERV2026_007 | SERVICE | 日本リアルオプション学会 評議員 |  | `SERVICE[1]` |
| SERV2026_013 | SERVICE | 金沢市PFI事業検討委員会 委員長 |  | `SERVICE[2]` |
| SERV2026_015 | SERVICE | 金沢市地球温暖化対策推進協議会 会長 |  | `SERVICE[3]` |
| SERV2026_014 | SERVICE | 金沢市地球温暖化対策推進協議会 事業計画部会長 |  | `SERVICE[4]` |
| SERV2026_010 | SERVICE | 金沢エコフェスタ開催業務委託業者選定委員会 委員長 |  | `SERVICE[5]` |
| SERV2026_001 | SERVICE | いいね金沢環境活動賞選考委員会 委員長 |  | `SERVICE[6]` |
| SERV2026_016 | SERVICE | 金沢市道路灯及び公園灯LED化ESCO事業委託業者選定委員会 委員長 |  | `SERVICE[7]` |
| SERV2026_002 | SERVICE | 「ゼロカーボンシティーかなざわ」発信業務委託業者選定委員会 委員長 |  | `SERVICE[8]` |
| SERV2026_008 | SERVICE | 石川県環境衛生営業指導センター 石川県分野調整事業協議会 委員 |  | `SERVICE[9]` |
| SERV2026_011 | SERVICE | 金沢エナジー株式会社 第三者モニター |  | `SERVICE[10]` |
| SERV2026_009 | SERVICE | 石川県経営天書塾（石川県商工労働部）運営委員 |  | `SERVICE[11]` |
| SERV2026_005 | SERVICE | 小松市熱回収施設委員会 委員 |  | `SERVICE[12]` |
| SERV2026_004 | SERVICE | 北陸未来共創フォーラム UIターン人材の活用・定着ワーキンググループ 座長 |  | `SERVICE[13]` |
| SERV2026_003 | SERVICE | 中小企業庁採択事業「共創型企業・人材展開プログラム」 実施責任者 |  | `SERVICE[14]` |
| SERV2026_012 | SERVICE | 金沢大学産学連携協力会 産学連携コーディネーター |  | `SERVICE[15]` |

## Research Streams

| ID | ストリーム | 期間 | 期間の根拠 | 関連レコード（主） | 関連レコード（副） |
| --- | --- | --- | --- | --- | --- |
| RS1 | Earnings Management（利益調整） | 2002–2009 | computed from linked records | PUB2009_001, PUB2008_001, PUB2004_001, PUB2002_001 | PUB2004_002 |
| RS2 | Nonprofit Accounting（非営利組織会計） | 1999–2007 | computed from linked records | PRES2007_001, PRES2006_001, PUB2007_001, PUB2007_002, PUB2005_001, PUB2004_002, PUB1999_002 | — |
| RS3 | CVP Analysis（CVP分析） | 1999–2018 | computed from linked records | PRES2015_001, PRES2013_001, PRES2012_001, PRES2012_002, PRES2011_001, PRES2010_001, CONF2015_001, CONF2013_001, GRANT2015_001, GRANT2012_001, PUB2014_001, PUB2013_001, PUB2012_001, PUB2011_001, PUB2010_001, PUB1999_001 | — |
| RS4 | Real Options（リアルオプション） | 2008–2027 | computed from linked records | PRES2016_001, PUB2013_002 | PRES2024_002, PRES2024_001, PRES2021_002, PRES2019_005, PRES2017_001, PRES2015_001, PRES2015_003, PRES2014_002, PRES2015_002, PRES2014_001, CONF2016_001, CONF2015_001, CONF2015_002, CONF2014_001, PROJ2026_006, PROJ2026_005, GRANT2025_001, GRANT2022_001, GRANT2015_001, PUB2024_001, PUB2008_001 |
| RS5 | Residual Income Valuation（残余利益モデルによる企業価値評価） | 2012–2027 | computed from linked records | PRES2019_006, PRES2015_003, PRES2014_002, PRES2015_002, PRES2014_001, PRES2014_003, CONF2019_001, CONF2016_001, CONF2015_002, CONF2014_001, CONF2014_002, PROJ2026_005, PUB2022_001, PUB2016_001 | PRES2019_005, PRES2017_002, PRES2012_002, CONF2013_001, GRANT2025_001, GRANT2015_001, PUB2021_001, PUB2013_001 |
| RS6 | Accounting Dynamics（会計ダイナミクス） | 2017–2023 | computed from linked records | PRES2022_001, PRES2021_002, PRES2021_001, PRES2019_005, PRES2019_001, PRES2017_002, PRES2017_001, PUB2023_001, PUB2021_001, PUB2019_001 | — |
| RS7 | Human Capital Investment（人的資本投資） | 2024–2027 | computed from linked records | PRES2024_002, PRES2024_001, PROJ2026_001, GRANT2025_001, PUB2024_001 | — |
| RS8 | Institutional Investor Engagement（機関投資家エンゲージメント） | 2022–2024 | computed from linked records | PROJ2026_006, GRANT2022_001 | — |
| RS9 | Capacity Constraints（キャパシティ制約） | — | 関連レコードなし | — | — |
| RS0 | General Accounting Research（その他の研究） | 2003–2026 | computed from linked records | PRES2020_001, PRES2020_002, PRES2019_003, PRES2019_004, PRES2019_002, PRES2018_002, PRES2018_001, PRES2013_002, CONF2020_001, WP2026_001, PROJ2026_002, PROJ2026_004, PROJ2026_003, PUB2003_001 | — |

旧表示構造の対応付け:

- `LEGACY_STREAMS[0]` 「投資タイミング」 → RS9
- `LEGACY_STREAMS[1]` 「キャパシティ制約」 → RS9
- `LEGACY_STREAMS[2]` 「人的資本投資」 → RS7
- `LEGACY_STREAMS[3]` 「管理会計システム」 → RS7
- `LEGACY_RESEARCH_AREAS[0]` 「設備投資意思決定」 → RS9
- `LEGACY_RESEARCH_AREAS[1]` 「キャパシティ制約」 → RS9
- `LEGACY_RESEARCH_AREAS[2]` 「人的資本投資」 → RS7
- `LEGACY_RESEARCH_AREAS[3]` 「管理会計システム」 → RS0
- `LEGACY_RESEARCH_AREAS[4]` 「組織経済学」 → RS0

## Missing Metadata

| ID | カテゴリ | タイトル | 欠落項目 |
| --- | --- | --- | --- |
| PUB2009_001 | PUBLICATIONS | Theory of Force Accounting Applied to Detecting Ea | authors, journal, volume, pages |
| PUB2008_001 | PUBLICATIONS | Analysis on Earnings Management Using Real Option  | authors, journal, volume, pages |
| PUB2007_001 | PUBLICATIONS | 自治体病院における管理者の選任と採算性 | authors |
| PUB2007_002 | PUBLICATIONS | 自治体病院の採算性評価式--LIMによる社会的コストの推定 | volume |
| PUB2004_002 | PUBLICATIONS | 非営利情報に基づく裁量的利益調整行動の分析 | authors |

## Duplicate Titles

同一カテゴリ内の重複（統合済み）:

- WORKING_PAPERS「An angle-based measure of price impact in cryptocurrency markets during crises」: `LEGACY_PAPERS[0]` に `LEGACY_RESEARCHER_DB[論文][0]` を統合（補完: repository, doi, url, language, source, category_basis, published_date）
- GRANTS「人的資本投資に関する業績評価及び企業価値評価のためのリアルオプション法の応用研究」: `GRANTS[0]` に `LEGACY_RESEARCHER_DB[科研費][0]` を統合（補完: category, source, category_basis）
- GRANTS「機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析」: `GRANTS[1]` に `LEGACY_RESEARCHER_DB[科研費][1]` を統合（補完: category, source, category_basis）
- GRANTS「リアルオプション法の利益計画(CVP)及び株式価値評価(RIM)への応用研究」: `GRANTS[2]` に `LEGACY_RESEARCHER_DB[科研費][2]` を統合（補完: category, source, category_basis）
- GRANTS「オプション理論を応用した原価態様の非対称性に基づくCVP分析の研究」: `GRANTS[3]` に `LEGACY_RESEARCHER_DB[科研費][3]` を統合（補完: category, source, category_basis）

カテゴリをまたぐ同一タイトル（論文と学会報告など。別レコードとして保持）:

- PUB2024_001「不確実性下における人的資本投資評価モデル―付加価値生産性に関するリアルオプション分析―」, PRES2024_001「不確実性下における人的資本投資評価モデル ―付加価値生産性に関するリアルオプション分析―」
- PUB2007_001「自治体病院における管理者の選任と採算性」, PRES2006_001「自治体病院における管理者の選任と採算性」
- CONF2019_001「残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－」, PRES2019_006「残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－」
- CONF2015_001「リアルオプション･アプローチによるＣＶＰ分析の理論的拡張」, PRES2015_001「リアルオプション･アプローチによるＣＶＰ分析の理論的拡張」
- CONF2015_002「残余利益のリアルオプション的性質に基づく株式価値評価法」, PRES2015_002「残余利益のリアルオプション的性質に基づく株式価値評価法」
- CONF2014_001「リアルオプション・アプローチによるRIMの拡張」, PRES2014_001「リアルオプション・アプローチによるRIMの拡張」
- CONF2014_002「「入れ子」構造を有する残余利益に基づく企業価値評価モデル」, PRES2014_003「「入れ子」構造を有する残余利益に基づく企業価値評価モデル」
- GRANT2022_001「機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析」, PROJ2026_006「機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析」

## Missing Authors

著者情報がない業績（サイトでは本人の単著として表示）:

- PUB2009_001（PUBLICATIONS）Theory of Force Accounting Applied to Detecting Earnings Management
- PUB2008_001（PUBLICATIONS）Analysis on Earnings Management Using Real Option Approach
- PUB2007_001（PUBLICATIONS）自治体病院における管理者の選任と採算性
- PUB2004_002（PUBLICATIONS）非営利情報に基づく裁量的利益調整行動の分析
- CONF2015_001（CONFERENCE_PAPERS）リアルオプション･アプローチによるＣＶＰ分析の理論的拡張

## Missing URLs

URL・DOI・PDF のいずれもない論文系レコード:

- PUB2024_001（PUBLICATIONS）不確実性下における人的資本投資評価モデル―付加価値生産性に関するリアルオプション分析―
- PUB2023_001（PUBLICATIONS）会計情報空間における利速会計モデルの展開 ―企業運動方程式の定式化に関する試論―
- PUB2022_001（PUBLICATIONS）残余利益オプションモデルによる株式価値評価 -残余利益評価に対する非線形確率手法の実装-
- PUB2021_001（PUBLICATIONS）キャピタル・ダイナミックスによる株式価値評価
- PUB2019_001（PUBLICATIONS）「資本コストポテンシャル」によるROEの再評価ーROEは大きければ良いのか？ー
- PUB2016_001（PUBLICATIONS）残余利益オプションモデルによるインターネット企業の株式評価
- PUB2014_001（PUBLICATIONS）経営者のリスク選好が反映された確率的CVP分析の検討
- PUB2013_002（PUBLICATIONS）財産・損益・収支のオプション価値
- PUB2013_001（PUBLICATIONS）確率的CVP分析とオプション理論に基づく株式価値評価モデル (村上和光教授退職記念号)
- PUB2012_001（PUBLICATIONS）マルチンゲール測度に基づくCVP分析の拡張可能性 : 佐藤[2010]・佐藤[2011]における問題点の検証と修正 (伍賀一道教授退職記念号)
- PUB2011_001（PUBLICATIONS）確率的CVP分析--離散時間モデル
- PUB2010_001（PUBLICATIONS）不確実性下におけるCVP分析の連続時間モデルへの拡張
- PUB2009_001（PUBLICATIONS）Theory of Force Accounting Applied to Detecting Earnings Management
- PUB2008_001（PUBLICATIONS）Analysis on Earnings Management Using Real Option Approach
- PUB2007_001（PUBLICATIONS）自治体病院における管理者の選任と採算性
- PUB2007_002（PUBLICATIONS）自治体病院の採算性評価式--LIMによる社会的コストの推定
- PUB2005_001（PUBLICATIONS）自治体病院における経営状況の分析--地方公営企業法の全部適用と経営状況との関連性
- PUB2004_002（PUBLICATIONS）非営利情報に基づく裁量的利益調整行動の分析
- PUB2004_001（PUBLICATIONS）キャッシュ・フロー分岐点による利益調整行動の分析
- PUB2003_001（PUBLICATIONS）Accrual-Based Risk Reduction - An Indicator to Identify Managers' Discretion Using a Break-Even Point of Cash Flows
- PUB2002_001（PUBLICATIONS）裁量的会計発生高の「意味」と測定方法--キャッシュ・フロー分岐点に基づく裁量性の識別基準
- PUB1999_002（PUBLICATIONS）非営利組織体の運営成果の測定法
- PUB1999_001（PUBLICATIONS）オプション価格式のCVP分析への応用--損益分岐点を権利行使価格とする業績予測モデル
- BOOK2000_001（BOOKS）キャッシュ・フロー情報－ブームの異現象を超えて－
- BOOK1996_001（BOOKS）現代 国際会計
- CONF2020_001（CONFERENCE_PAPERS）Mathematical Model Describing Design Processes of Fashion Apparels and Management of Fashion Apparel Stores
- CONF2019_001（CONFERENCE_PAPERS）残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－
- CONF2016_001（CONFERENCE_PAPERS）Accountability and Real Option: Equity Valuation based on Nonlinear Residual Income Model
- CONF2015_001（CONFERENCE_PAPERS）リアルオプション･アプローチによるＣＶＰ分析の理論的拡張
- CONF2015_002（CONFERENCE_PAPERS）残余利益のリアルオプション的性質に基づく株式価値評価法
- CONF2014_001（CONFERENCE_PAPERS）リアルオプション・アプローチによるRIMの拡張
- CONF2014_002（CONFERENCE_PAPERS）「入れ子」構造を有する残余利益に基づく企業価値評価モデル
- CONF2013_001（CONFERENCE_PAPERS）確率的ＣＶＰ分析による株式価値評価モデル
- MEDIA2025_001（MEDIA）力学と会計学（1）構造と動態
- MEDIA2025_002（MEDIA）力学と会計学（2）量子力学の知見
- MEDIA2018_001（MEDIA）編集後記
- MEDIA2017_001（MEDIA）リアルオプションと三式簿記
- REV2026_001（REVIEWS）田村威文著『ニュートン力学で考える企業会計』

## Missing Dates

- PROJ2026_002（RESEARCH_PROGRAMS）資本予算に関する理論研究
- PROJ2026_001（RESEARCH_PROGRAMS）人的資本投資に関する理論研究
- PROJ2026_004（RESEARCH_PROGRAMS）資本予算における権限配分と管理会計システム
- PROJ2026_003（RESEARCH_PROGRAMS）角度に基づく価格インパクト指標と危機時の暗号資産市場
- PROJ2026_006（RESEARCH_PROGRAMS）機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析
- PROJ2026_005（RESEARCH_PROGRAMS）リアルオプションアプローチによる企業価値評価

※ いずれも論文系カテゴリ以外（研究プログラム等）のため、刊行年チェックの対象外です。

## Classification Warnings

- `LEGACY_PAPERS[0]`: カテゴリ規則に該当キーワードなし（既定 → PUBLICATIONS）。旧データの kind="wp"・status="wp"（未刊行）にもとづき WORKING_PAPERS に分類。
- `LEGACY_PROJECTS[0]`: 研究費（科研費等）の記載がないため GRANTS には変換せず、RESEARCH_PROGRAMS として保持。
- `LEGACY_PROJECTS[1]`: 研究費（科研費等）の記載がないため GRANTS には変換せず、RESEARCH_PROGRAMS として保持。
- `LEGACY_PROJECTS[2]`: 研究費（科研費等）の記載がないため GRANTS には変換せず、RESEARCH_PROGRAMS として保持。
- `LEGACY_PROJECTS[3]`: 研究費（科研費等）の記載がないため GRANTS には変換せず、RESEARCH_PROGRAMS として保持。
- `LEGACY_RESEARCHER_DB[その他（報告書など）][3]`: カテゴリ規則に該当キーワードなし。節見出し「その他（報告書など）」にもとづき MEDIA に分類。
- `LEGACY_RESEARCHER_DB[その他（報告書など）][4]`: カテゴリ規則に該当キーワードなし。節見出し「その他（報告書など）」にもとづき MEDIA に分類。
- `LEGACY_RESEARCHER_DB[論文][0]`: LEGACY_PAPERS[0] と同一タイトルのため統合（補完した項目: repository, doi, url, language, source, category_basis, published_date）。
- `LEGACY_RESEARCHER_DB[科研費][0]`: GRANTS[0] と同一タイトルのため統合（補完した項目: category, source, category_basis）。
- `LEGACY_RESEARCHER_DB[科研費][1]`: GRANTS[1] と同一タイトルのため統合（補完した項目: category, source, category_basis）。
- `LEGACY_RESEARCHER_DB[科研費][2]`: GRANTS[2] と同一タイトルのため統合（補完した項目: category, source, category_basis）。
- `LEGACY_RESEARCHER_DB[科研費][3]`: GRANTS[3] と同一タイトルのため統合（補完した項目: category, source, category_basis）。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][0]`: 複数ストリームに該当（RS7, RS4）。主分類 RS7、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][1]`: 複数ストリームに該当（RS7, RS4）。主分類 RS7、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][3]`: 複数ストリームに該当（RS6, RS4）。主分類 RS6、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][4]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][6]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][7]`: 複数ストリームに該当（RS6, RS4, RS5）。主分類 RS6、副分類 RS4, RS5。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][9]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][11]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][12]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][13]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][14]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][15]`: 複数ストリームに該当（RS6, RS5）。主分類 RS6、副分類 RS5。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][16]`: 複数ストリームに該当（RS6, RS4）。主分類 RS6、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][18]`: 複数ストリームに該当（RS3, RS4）。主分類 RS3、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][19]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][20]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][21]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][22]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][24]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[講演・口頭発表等][27]`: 複数ストリームに該当（RS3, RS5）。主分類 RS3、副分類 RS5。
- `LEGACY_RESEARCHER_DB[論文][5]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[論文][8]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[論文][10]`: 複数ストリームに該当（RS3, RS4）。主分類 RS3、副分類 RS4。
- `LEGACY_RESEARCHER_DB[論文][12]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[論文][13]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `LEGACY_RESEARCHER_DB[論文][16]`: 複数ストリームに該当（RS3, RS5）。主分類 RS3、副分類 RS5。
- `LEGACY_PAPERS[0]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_PROJECTS[0]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_PROJECTS[2]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_PROJECTS[3]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。
- `LEGACY_RESEARCHER_DB[研究課題][0]`: 複数ストリームに該当（RS8, RS4）。主分類 RS8、副分類 RS4。
- `LEGACY_RESEARCHER_DB[研究課題][1]`: 複数ストリームに該当（RS5, RS4）。主分類 RS5、副分類 RS4。
- `GRANTS[0]`: 複数ストリームに該当（RS7, RS5, RS4）。主分類 RS7、副分類 RS5, RS4。
- `GRANTS[1]`: 複数ストリームに該当（RS8, RS4）。主分類 RS8、副分類 RS4。
- `GRANTS[2]`: 複数ストリームに該当（RS3, RS4, RS5）。主分類 RS3、副分類 RS4, RS5。
- `LEGACY_RESEARCHER_DB[論文][1]`: 複数ストリームに該当（RS7, RS4）。主分類 RS7、副分類 RS4。
- `LEGACY_RESEARCHER_DB[論文][4]`: 複数ストリームに該当（RS6, RS5）。主分類 RS6、副分類 RS5。
- `LEGACY_RESEARCHER_DB[論文][17]`: 複数ストリームに該当（RS3, RS5）。主分類 RS3、副分類 RS5。
- `LEGACY_RESEARCHER_DB[論文][22]`: 複数ストリームに該当（RS1, RS4）。主分類 RS1、副分類 RS4。
- `LEGACY_RESEARCHER_DB[論文][26]`: 複数ストリームに該当（RS2, RS1）。主分類 RS2、副分類 RS1。
- `LEGACY_RESEARCHER_DB[論文][28]`: タイトルに研究ストリームのキーワードがないため RS0（General Accounting Research）に分類。

## Link Check

- 内部リンク: 669 件を検査、リンク切れ 0 件
- データ中の外部 URL: 5 件
  - https://doi.org/10.2139/ssrn.6642685 — not checked
  - https://doi.org/10.5281/zenodo.20302119 — not checked
  - https://github.com/kiyokazusato — not checked
  - https://nrid.nii.ac.jp/ja/nrid/1000040258819 — not checked
  - https://www.kanazawa-u.ac.jp/ — not checked

## Rules

- カテゴリ判定: タイトル以外の項目（雑誌名・会議名・出版社・ISBN・種別など）に含まれるキーワードで判定。いずれにも該当しない場合は PUBLICATIONS。旧データで未刊行（status が review など）の場合は WORKING_PAPERS。
- 研究ストリーム判定: タイトルのキーワードで判定。複数該当時は、方法論ストリーム RS4（Real Options）より主題ストリームを優先し、タイトル中で最も先に現れるキーワードを主分類、その他を副分類とする。該当なしは RS0。
- 追加ルール — カテゴリ判定: CONFERENCE_PAPERS に「プロシーディング」（研究者 DB の種別「研究論文（プロシーディング）」）を追加。
- 追加ルール — 研究ストリーム判定: 英語タイトル用に Earnings Management（RS1）、Nonprofit（RS2）、Real Option（RS4）、Residual Income（RS5）、Human Capital（RS7）を追加。
- 研究者 DB のカテゴリ判定順: ①節見出しと種別タグ（例:「講演・口頭発表等」「研究論文（プロシーディング）」「⑫書評・文献紹介等」）→ ②掲載誌・出版社・ISBN などの項目 → ③節見出しの既定カテゴリ。
- ID: `{接頭辞}{年}_{連番}`。`data/id_registry.json` に記録し、再実行しても同じレコードには同じ ID を割り当てる。
