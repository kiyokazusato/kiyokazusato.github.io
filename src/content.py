"""サイトの内容データ（一元管理）。

- 新スキーマ（PROFILE, RESEARCH_STREAMS, PUBLICATIONS, ... DATASETS）に直接追記できます。
  id・research_stream・period・status は空欄のままで、src/migrate.py が自動補完します。
- LEGACY_* は旧スキーマのデータです。src/migrate.py が新スキーマへ自動変換します（手作業での移行は不要）。
- 編集後は `python3 src/build.py` を実行してください（移行 → data/*.json 生成 → HTML 生成 → migration_report.md 更新）。
"""

# ==========================================================================
# サイト設定
# ==========================================================================
SITE = {
    'base_url': 'https://kiyokazusato.github.io',
    'tagline': 'Management Accounting Research',
    'affiliation': '金沢大学',
    'affiliation_en': 'Kanazawa University',
    'affiliation_url': 'https://www.kanazawa-u.ac.jp/',
    'email': 'kiyosato@staff.kanazawa-u.ac.jp',
    'photo': '',  # 例: '/assets/img/profile.jpg'（空欄の場合はイニシャル表示）
    'identity': '投資タイミング・キャパシティ制約・人的資本投資の研究',
    'mission': 'キャパシティ制約および人的資本投資を考慮した資本予算理論の構築と検証を通じて、管理会計・組織経済学・戦略的意思決定研究の発展に貢献することを目指している。',
    'updated': '2026-12-02',
    'current_year': 2026,
}

# URL を設定したリンクのみ表示されます。
PROFILES = [
    ('Google Scholar', ''),
    ('SSRN', ''),
    ('ORCID', ''),
    ('researchmap', ''),
    ('KAKEN', 'https://nrid.nii.ac.jp/ja/nrid/1000040258819'),
    ('ResearchGate', ''),
    ('GitHub', 'https://github.com/kiyokazusato'),
]

# ==========================================================================
# 新スキーマ
# ==========================================================================
PROFILE = {
    'name_ja': '佐藤 清和',
    'name_en': 'Kiyokazu Sato',
    'name_kana': 'さとう きよかず',
    'position': 'Professor',
    'position_ja': '教授',
    'specializations': ['Financial Accounting', 'Accounting Theory', 'Real Options', 'Business Valuation'],
    'keywords': ['Accounting', 'Real Options', 'Human Capital Investment', 'Residual Income Model', 'Accounting Dynamics'],
}

# period と parent_stream が空欄の場合、period は関連する業績・研究費の年から自動算出されます。
RESEARCH_STREAMS = [
    {'id': 'RS1', 'title': 'Earnings Management', 'title_ja': '利益調整', 'period': '', 'parent_stream': '',
     'description': '経営者による裁量的な会計選択と利益調整行動を対象に、裁量的会計発生高の測定とその決定要因を分析する。'},
    {'id': 'RS2', 'title': 'Nonprofit Accounting', 'title_ja': '非営利組織会計', 'period': '', 'parent_stream': '',
     'description': '自治体病院をはじめとする非営利組織の会計情報と業績評価のあり方を検討する。'},
    {'id': 'RS3', 'title': 'CVP Analysis', 'title_ja': 'CVP分析', 'period': '', 'parent_stream': '',
     'description': '原価・営業量・利益の関係にもとづく利益計画の理論を、原価態様の非対称性やオプション理論の観点から拡張する。'},
    {'id': 'RS4', 'title': 'Real Options', 'title_ja': 'リアルオプション', 'period': '', 'parent_stream': '',
     'description': 'オプション理論を企業の投資・経営意思決定と会計に応用する。利益計画、企業価値評価、人的資本投資、機関投資家行動の分析に共通する方法論的基盤。'},
    {'id': 'RS5', 'title': 'Residual Income Valuation', 'title_ja': '残余利益モデルによる企業価値評価', 'period': '', 'parent_stream': 'RS4',
     'description': '残余利益モデル（RIM）による株式価値評価を、リアルオプション法と統合して拡張する。'},
    {'id': 'RS6', 'title': 'Accounting Dynamics', 'title_ja': '会計ダイナミクス', 'period': '', 'parent_stream': '',
     'description': '企業運動方程式、会計場、資本コストポテンシャルなどの概念を用いて、会計数値の時間的変化を動学的に記述する理論を構築する。'},
    {'id': 'RS7', 'title': 'Human Capital Investment', 'title_ja': '人的資本投資', 'period': '', 'parent_stream': 'RS4',
     'description': '人的資本投資の業績評価と企業価値評価に、リアルオプション法を応用する。'},
    {'id': 'RS8', 'title': 'Institutional Investor Engagement', 'title_ja': '機関投資家エンゲージメント', 'period': '', 'parent_stream': 'RS4',
     'description': '機関投資家によるエンゲージメント活動の動機付けを、リアルオプション分析により検討する。'},
    {'id': 'RS9', 'title': 'Capacity Constraints', 'title_ja': 'キャパシティ制約', 'period': '', 'parent_stream': '',
     'description': '生産能力の制約と投資ラグのもとでの投資意思決定と価値評価を、資本予算理論の拡張として分析する。'},
    {'id': 'RS0', 'title': 'General Accounting Research', 'title_ja': 'その他の研究', 'period': '', 'parent_stream': '',
     'description': '上記の研究ストリームに分類されない研究。'},
]
# 研究の展開順（Research Timeline に使用）
STREAM_EVOLUTION = ['RS1', 'RS2', 'RS3', 'RS4', 'RS5', 'RS6', 'RS7', 'RS8', 'RS9']

RESEARCH_INTERESTS = ['設備投資意思決定', 'キャパシティ制約', '人的資本投資', '組織経済学', '戦略的意思決定']

PUBLICATIONS = []
BOOKS = []
WORKING_PAPERS = []
CONFERENCE_PAPERS = []
PRESENTATIONS = []

GRANTS = [
    {'scheme': '科研費（KAKENHI）', 'category': '', 'title': '人的資本投資に関する業績評価及び企業価値評価のためのリアルオプション法の応用研究',
     'period_start': 2025, 'period_end': 2027, 'role': 'PI'},
    {'scheme': '科研費（KAKENHI）', 'category': '', 'title': '機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析',
     'period_start': 2022, 'period_end': 2024, 'role': 'PI'},
    {'scheme': '科研費（KAKENHI）', 'category': '', 'title': 'リアルオプション法の利益計画(CVP)及び株式価値評価(RIM)への応用研究',
     'period_start': 2015, 'period_end': 2018, 'role': 'PI'},
    {'scheme': '科研費（KAKENHI）', 'category': '', 'title': 'オプション理論を応用した原価態様の非対称性に基づくCVP分析の研究',
     'period_start': 2012, 'period_end': 2015, 'role': 'PI'},
]

MEDIA = []
REVIEWS = []
# 教育（教員個人調書・教育研究業績書〔2026年11月1日現在〕にもとづく）
TEACHING = [
    {'title': '財務会計論、財務分析論、財務会計論演習、卒業研究', 'level': '学類', 'period': '2006–現在', 'institution': '金沢大学'},
    {'title': '財務会計特論、財務分析論、財務会計論演習、財務分析論演習、異分野研究探査Ⅰ・Ⅱ', 'level': '大学院', 'period': '2006–現在', 'institution': '金沢大学'},
    {'title': '財務分析論、財務会計特論', 'level': '青森公立大学', 'period': '1997–2006', 'institution': '青森公立大学', 'past': True},
    {'title': '簿記論、工業簿記', 'level': '酒田短期大学', 'period': '1992–1997', 'institution': '酒田短期大学', 'past': True},
]

TEACHING_PRACTICE = [
    {'title': '簿記・財務会計・財務分析の段階的教育', 'period': '1992–現在',
     'desc': '短期大学・公立大学・国立大学において、基礎から応用へと段階的に授業を構成し、講義と課題演習を組み合わせた教育を実践している。'},
    {'title': 'ゼミナール・大学院教育での少人数指導', 'period': '2006–現在',
     'desc': '学部ゼミナールと大学院の専門教育において、企業との共同活動を基盤としながら、財務会計と財務分析を結びつける指導を行っている。'},
]

TEACHING_MATERIALS = [
    {'title': '財務会計論の講義資料・オンデマンド教材', 'period': '2022–現在',
     'desc': '仕訳・記帳・決算整理の演習、財務諸表の作成と分析、演習問題を含む講義資料とオンデマンド教材を作成。'},
    {'title': '財務分析論の講義資料・オンデマンド教材', 'period': '2022–現在',
     'desc': '貨幣の時間価値、DCF、企業価値評価、ESG、国際財務などを扱う講義資料とオンデマンド教材を作成。'},
]

TEACHING_ADMIN = [
    {'title': '金沢大学人間社会学域 経済学類長', 'period': '2018.4–2020.3', 'desc': '学類の運営とカリキュラム編成を担当。'},
    {'title': '金沢大学人間社会研究域 経済学経営学系長', 'period': '2020.4–2024.3', 'desc': '系の運営とカリキュラム編成を担当。'},
]

TEACHING_AWARDS = []
# 学会活動・社会貢献（type: 学会活動 / 地域社会 / 産学連携・人材育成）
SERVICE = [
    {'title': '日本リアルオプション学会 理事', 'type': '学会活動', 'period': '2022.4–2024.3'},
    {'title': '日本リアルオプション学会 評議員', 'type': '学会活動', 'period': '2019.4–2021.3'},
    {'title': '金沢市PFI事業検討委員会 委員長', 'type': '地域社会', 'period': '2026.4–現在'},
    {'title': '金沢市地球温暖化対策推進協議会 会長', 'type': '地域社会', 'period': '2019.4–2025.3'},
    {'title': '金沢市地球温暖化対策推進協議会 事業計画部会長', 'type': '地域社会', 'period': '2016.4–2019.3'},
    {'title': '金沢エコフェスタ開催業務委託業者選定委員会 委員長', 'type': '地域社会', 'period': '2017.4–2026.3'},
    {'title': 'いいね金沢環境活動賞選考委員会 委員長', 'type': '地域社会', 'period': '2019.4–2026.3'},
    {'title': '金沢市道路灯及び公園灯LED化ESCO事業委託業者選定委員会 委員長', 'type': '地域社会', 'period': '2022.4–2022.8'},
    {'title': '「ゼロカーボンシティーかなざわ」発信業務委託業者選定委員会 委員長', 'type': '地域社会', 'period': '2021.4–2022.3'},
    {'title': '石川県環境衛生営業指導センター 石川県分野調整事業協議会 委員', 'type': '地域社会', 'period': '2020.9–2023.8'},
    {'title': '金沢エナジー株式会社 第三者モニター', 'type': '地域社会', 'period': '2020.4–現在'},
    {'title': '石川県経営天書塾（石川県商工労働部）運営委員', 'type': '地域社会', 'period': '2019.4–2021.3'},
    {'title': '小松市熱回収施設委員会 委員', 'type': '地域社会', 'period': '2013.7–2014.3'},
    {'title': '北陸未来共創フォーラム UIターン人材の活用・定着ワーキンググループ 座長', 'type': '産学連携・人材育成', 'period': '2024.4–現在'},
    {'title': '中小企業庁採択事業「共創型企業・人材展開プログラム」 実施責任者', 'type': '産学連携・人材育成', 'period': '2024.4–現在'},
    {'title': '金沢大学産学連携協力会 産学連携コーディネーター', 'type': '産学連携・人材育成', 'period': '2022.4–現在'},
]

MEMBERSHIPS = [
    ('日本会計研究学会', '1998–'), ('日本管理会計学会', '2002–'), ('日本社会関連会計学会', '1997–'),
    ('日本リアルオプション学会', '2012–'), ('日本感性工学会', '2019–'),
]
SOFTWARE = []
DATASETS = []

# ==========================================================================
# 表示用テキスト
# ==========================================================================
RESEARCH_STATEMENT = [
    '設備投資や人材育成は、意思決定から成果の実現までに時間を要し、既存の生産能力には上限がある。標準的な資本予算論が捨象してきたこの投資ラグとキャパシティ制約を、リアルオプション理論を用いて明示的に組み込み、投資のタイミング、人的資本投資の評価、それを支える管理会計システムの設計を理論的に分析している。',
]

# ホームの Research Statement に表示する研究課題（英語の問い, 日本語の説明, 関連ストリーム）
RESEARCH_QUESTIONS = [
    ('When should firms invest under uncertainty?',
     '投資ラグ（time-to-build）と不可逆性をリアルオプション理論に組み込み、最適な投資時点と投資規模、企業価値への影響を分析する。',
     ['RS4', 'RS5']),
    ('How do capacity constraints shape decisions?',
     '生産能力に上限があるとき、需要の不確実性が機会損失と遊休コストを生み、投資評価と原価構造の理解をどう変えるかを分析する。',
     ['RS9', 'RS3']),
    ('How should firms value human capital investment?',
     '費用処理され貸借対照表に現れない教育訓練・人材育成を、将来の生産能力を形成する投資として資本予算の枠組みで評価する。',
     ['RS7']),
]

STAGES = ['Research Idea', 'Theory Development', 'Working Paper', 'Journal Submission', 'Publication']

STATUS_LABEL = {
    'idea': ('Research Idea', '構想'),
    'theory': ('Theory Development', '理論構築中'),
    'wp': ('Working Paper', 'ワーキングペーパー'),
    'review': ('Under Review', '査読中'),
    'rr': ('Revise & Resubmit', '修正再投稿'),
    'accepted': ('Accepted', '採択'),
    'published': ('Published', '掲載'),
}

STATUS_STAGE = {'idea': 0, 'theory': 1, 'wp': 2, 'review': 3, 'rr': 3, 'accepted': 4, 'published': 4}


# 研究ノート（Research Notes）。本文は src/posts/<slug>.html に置きます。
# 週次連載（Research Notes 内のシリーズ）。POSTS の各項目に 'series' と 'no'（回数）を付けると連載として表示される。
SERIES = {
    'column': {'name': '学術コラム', 'en': 'Academic Column',
               'lead': '財務会計・管理会計・ファイナンスの理論を、具体的な数値例とともに研究者・実務家に向けて解説する週次コラム。'},
    'case': {'name': 'ナラティブケース', 'en': 'Narrative Case',
             'lead': '架空の企業や人物の意思決定の物語をとおして、研究の問いと理論の使いどころを考える週次ケース。各回末に討議用の設問を付す。'},
}

POSTS = [
    {'slug': 'column-08-valuation-vs-proceeds', 'date': '2027-01-29', 'series': 'column', 'no': 8,
     'title': 'その暗号資産、評価額どおりに売れますか：時価と手取りのあいだ',
     'desc': '1枚10,000円の暗号資産を1,000枚持っていても、一度に売ると手取りは1,000万円になりません。自分の売りが価格を下げる「価格インパクト」を小さな数字で計算し、会計がその差を引かない理由と、資金繰りで見積もる方法を考えます。',
     'tags': ['暗号資産', '価格インパクト', '公正価値'],
     'takeaway_en': 'Fair value is the price of one unit times the quantity held; the cash from selling the whole position is lower when the sale itself moves the price.',
     'takeaway': '時価は「1枚の値段 × 数量」であり、全部を売ったときの手取りではありません。差は会計の誤りではなく、資金繰りで見積もっておく数字です。',
     'streams': ['RS0']},
    {'slug': 'column-07-clean-surplus', 'date': '2027-01-22', 'series': 'column', 'no': 7,
     'title': 'クリーンサープラスを読む：残余利益の合計がNPVに一致するわけ',
     'desc': 'ナラティブケース第3回で、新ラインの残余利益の現在価値の合計はNPVに一致しました。帳簿の出入りをすべて利益に通すというクリーンサープラス関係から、その理由を同じ数字で一歩ずつ確かめ、一致が崩れる場合もお見せします。',
     'tags': ['残余利益', 'クリーンサープラス', '業績評価'],
     'takeaway_en': 'Under clean surplus accounting, the present value of residual income equals NPV whatever the depreciation method; depreciation decides when the rewards show, not how much.',
     'takeaway': '帳簿の出入りをすべて利益に通すかぎり、残余利益の現在価値の合計はNPVに一致します。償却の方法は、もうけが成績に現れる時期を決めますが、合計は決めません。',
     'streams': ['RS5', 'RS4']},
    {'slug': 'case-06-flexible-line', 'date': '2027-01-02', 'series': 'case', 'no': 6,
     'title': '翠ヶ浜金属工業の加工ライン：転用できる設備に、8,000万円多く払うか',
     'desc': '電池ケース専用の加工ラインは9億円、別の部品にも転用できる汎用ラインは9億8,000万円。ふつうのNPVでは専用ラインが有利だが、需要が伸び悩んだ年に転用できる権利の値打ちを二項モデルで測ると、答えが変わる。その境目を考える架空のケース。',
     'tags': ['リアルオプション', '設備投資', '二項モデル'],
     'takeaway_en': 'A flexible line that can be switched to another product when demand falls is worth more than a standard NPV suggests; the premium pays off only if the value in the other use is large enough.',
     'takeaway': '需要が伸び悩んだ年に別の製品へ転用できる設備は、ふつうのNPVに表れない権利の値打ちをもつ。上乗せを払ってよいかは、転用したときの価値の見積りで決まる。',
     'streams': ['RS4', 'RS9']},
    {'slug': 'case-05-shareholder-engagement', 'date': '2026-12-25', 'series': 'case', 'no': 5,
     'title': '千波アセットの対話計画：3%の株主は、なぜ一人で声を上げにくいか',
     'desc': '手元資金の厚い投資先が、NPVがマイナスの新工場を計画した。3%を持つ運用会社は、単独で対話するか、売るか、他の株主と組むか。ただ乗りの問題と運用会社の報酬の仕組みを、見込みの取り分と費用で比べる架空のケース。',
     'tags': ['エンゲージメント', 'ただ乗り', '機関投資家'],
     'takeaway_en': 'Engagement that creates twenty times its cost for all shareholders can still be a loss for a 3% holder who pays alone; pooling stakes makes it pay, while fee-based asset managers still bear the cost and keep little of the gain.',
     'takeaway': '株主全体には費用の20倍の値打ちを生む対話も、費用を一人で負担する3%の株主には割に合わない。持分を寄せ集める共同の対話はこれを割に合うものにするが、預かり資産に比例する報酬のもとでは、費用を負担する運用会社の手元に残る成果はわずかである。',
     'streams': ['RS8']},
    {'slug': 'case-04-earnings-target', 'date': '2026-12-18', 'series': 'case', 'no': 4,
     'title': '雪嶺化学工業の決算前夜：業績予想に8,000万円届かないとき',
     'desc': '公表した営業利益の予想に0.8億円届かない。引当金の見積りを下げるか、反応釜の修繕を来期に延ばすか、そのまま締めて説明するか。会計上の利益調整と実体的な利益調整の違いを、2年間の利益と現在価値で比べる架空のケース。',
     'tags': ['利益調整', '業績予想', '現在価値'],
     'takeaway_en': 'Shifting an accounting estimate only borrows profit from next year, and needs evidence to be legitimate; deferring real spending keeps the books clean but costs the firm real value.',
     'takeaway': '会計上の見積りを動かす利益調整は、来期から利益を借りるだけで、しかも根拠がなければ許されない。修繕の先送りのような実体的な利益調整は、帳簿を正しく保ったまま、会社の価値を確かに減らす。',
     'streams': ['RS1']},
    {'slug': 'case-03-residual-income', 'date': '2026-12-11', 'series': 'case', 'no': 3,
     'title': '白峰電装の事業部評価：ROIを下げる投資を、事業部長はなぜ断ったか',
     'desc': '会社全体では得になる10億円の新ラインを、ROIで成績を測られる事業部長は承認しない。資本コスト、現在価値、残余利益を、稟議と業績評価の言葉で一つずつ説明しながら、事業部の評価と全社の投資判断をそろえる方法を考える架空のケース。',
     'tags': ['残余利益', '業績評価', '資本予算'],
     'takeaway_en': 'A ratio measure makes managers reject projects that beat the cost of capital but not their own average; residual income fixes the hurdle, though under straight-line depreciation its rewards arrive late.',
     'takeaway': 'ROIで評価される事業部長は、会社の資金の使用料（資本コスト）を上回って稼ぐ投資でも、自分の事業部の平均を下げるなら断りたくなる。残余利益は合格ラインを資本コストに戻すが、定額法のもとでは、もうけが成績に現れる時期が後半に偏る。',
     'streams': ['RS5', 'RS4']},
    {'slug': 'case-02-bottleneck-order', 'date': '2026-12-07', 'series': 'case', 'no': 2,
     'title': '朝凪化工の塗装ライン：満杯の工場に届いた特別注文',
     'desc': '塗装ラインが満杯の樹脂成形品メーカーに、変動費を上回る価格の特別注文が届く。営業は受けろと言い、経理は全部原価割れだと言う。ボトルネックの機会原価から、受注価格の下限を考える架空のケース。',
     'tags': ['キャパシティ制約', '機会原価', '業績評価'],
     'takeaway_en': 'When capacity is full, the price floor is variable cost plus the contribution of whatever the new order pushes out — neither the variable cost alone nor an allocated full cost.',
     'takeaway': '能力が満杯のとき、受注価格の下限は、変動費だけでも配賦後の全部原価でもなく、変動費に「押し出される製品の限界利益」を加えたものである。',
     'streams': ['RS9', 'RS3']},
    # 予約掲載：date が今日（日本時間）以前になった時点のビルドで公開される
    {'slug': 'column-06-risk-neutral-in-practice', 'date': '2027-01-15', 'series': 'column', 'no': 6,
     'title': 'リスク中立確率を読む（5）：実務でp*を使うとき――今日の価値、振れ幅、結論の境目',
     'desc': '湊精工の研修投資に戻り、あなたが経営会議で必ず受ける三つの問い（今日の価値はどこから来たか、振れ幅は確かか、結論はどこで入れかわるか）を二項モデルで一つずつ確かめます。連載の最終回です。',
     'tags': ['リスク中立確率', 'リアルオプション', '感度分析'],
     'takeaway_en': 'A real-option value rests on an assumed present value and an estimated spread; state both, and explain the decision by the point where it flips.',
     'takeaway': 'リアルオプションの値は、今日の価値の仮定と振れ幅の見積もりに乗っています。仮定を示し、結論が入れかわる境目で説明しましょう。',
     'streams': ['RS4', 'RS7']},
    {'slug': 'column-05-risk-neutral-waiting-cost', 'date': '2027-01-08', 'series': 'column', 'no': 5,
     'title': 'リスク中立確率を読む（4）：待つコストδは、待つ価値を食いつぶす',
     'desc': 'あなたが待っているあいだに失う稼ぎδを入れると、リスク中立確率の基準線は1+rから1+r−δへ下がり、待つ価値は直線的に減っていきます。',
     'tags': ['リスク中立確率', 'リアルオプション', '投資タイミング'],
     'takeaway_en': 'A cost of waiting lowers the benchmark from 1 + r to 1 + r − δ, shrinking the risk-neutral weight and eroding the value of waiting.',
     'takeaway': '待つコストδは、基準線を1+rから1+r−δへ引き下げ、リスク中立確率を縮めて、あなたの待つ価値を食いつぶします。',
     'streams': ['RS4']},
    {'slug': 'column-04-risk-neutral-option-leverage', 'date': '2026-12-25', 'series': 'column', 'no': 4,
     'title': 'リスク中立確率を読む（3）：権利は「借入れで事業の一部を持つ」のと同じである',
     'desc': '見込みの確率で権利を評価すると、事業とは別の割引率が要り、その率は値段がわかるまで決まりません。湊精工の研修投資を例に、権利と同じ受取を事業の持ち分と借入れで作り、p*で評価してよい理由を一歩ずつ確かめます。',
     'tags': ['リスク中立確率', '複製', 'リアルオプション'],
     'takeaway_en': 'An option pays off like a levered stake in the project; its discount rate is higher and cannot be known in advance, so the adjustment goes into the weight and discounting uses the riskless rate.',
     'takeaway': '権利は、借入れで事業の一部を持つのと同じ受取になります。ぶれが大きい分だけ割引率は高く、その率は先にわからないので、ぶれの調整を重みに入れ、預金金利で割り引きます。',
     'streams': ['RS4', 'RS7']},
    {'slug': 'column-03-risk-neutral-geometry', 'date': '2026-12-18', 'series': 'column', 'no': 3,
     'title': 'リスク中立確率を読む（2）：p*は「距離の比」である',
     'desc': '下落率・預金の伸び・上昇率の三本の線を描くと、リスク中立確率は預金の線の位置を表す距離の比として、あなたの目にも見えてきます。裁定が生じる条件と、権利の値段への応用を、動かせる計算機とともにお見せします。',
     'tags': ['リスク中立確率', '二項モデル', '無裁定'],
     'takeaway_en': 'The risk-neutral weight is a ratio of distances: where the riskless growth line 1 + r sits between the down line d and the up line u.',
     'takeaway': 'リスク中立確率は、預金の伸び1+rが、下落率dと上昇率uの間のどこを通るかを表す「距離の比」です。',
     'streams': ['RS4']},
    {'slug': 'column-02-risk-neutral-arbitrage', 'date': '2026-12-11', 'series': 'column', 'no': 2,
     'title': 'リスク中立確率を読む（1）：値段は予測ではなく裁定で決まる',
     'desc': '期待値132の案件に、市場はなぜ132を払わないのでしょうか。銀行預金を物差しに、1年後の二つの値を平均すると今日の価格に戻る重みとして、リスク中立確率を一緒に一歩ずつ導きます。',
     'tags': ['リスク中立確率', '無裁定', '二項モデル'],
     'takeaway_en': 'Real probabilities forecast what is likely to happen; the risk-neutral weight is what brings future values back to today\'s no-arbitrage price.',
     'takeaway': '実確率は「何が起こりそうか」を予測し、リスク中立確率は将来の値を今日の無裁定価格に戻す「評価の重み」です。',
     'streams': ['RS4']},
    {'slug': 'column-01-value-of-waiting', 'date': '2026-12-04', 'series': 'column', 'no': 1,
     'title': 'NPVが負でも投資機会に価値はあるか：二項モデルで測る「待つことの価値」',
     'desc': '投資を先送りできるとき、投資機会は一種のオプションとなります。NPVが負の設備投資案件を例に、二項モデルで待機オプションの価値を一緒に一歩ずつ計算しましょう。',
     'tags': ['リアルオプション', '資本予算', '二項モデル'],
     'takeaway_en': 'A negative NPV does not mean an investment should never be made; it means it should not be made now. The right to wait has value.',
     'takeaway': 'NPVが負であることは「投資すべきでない」ではなく「今は投資すべきでない」ことを意味します。あなたが持つ待つ権利には、価値があります。',
     'streams': ['RS4']},
    {'slug': 'case-01-pilot-training', 'date': '2026-12-04', 'series': 'case', 'no': 1,
     'title': '湊精工の技能研修：パイロットから始めるか、工場全体で一斉に行うか',
     'desc': '顧客の自動化要求に備え、工場長は3億円の技能研修を検討するが、NPVは負である。パイロット研修から始めて1年後に進むかを決める権利の価値と、それを測る「好転する確率ではない重み」をめぐる架空のケース。',
     'tags': ['人的資本投資', 'リアルオプション'],
     'takeaway_en': 'A pilot program is valuable not for its own returns but for the right it buys: the right to scale up, or to stop, once uncertainty is resolved.',
     'takeaway': 'パイロット研修の価値は、それ自体の収益ではなく、不確実性が解消した後に「拡大するか、止めるか」を選べる権利にある。',
     'streams': ['RS7', 'RS4']},
    {'slug': 'time-to-build-capacity', 'date': '2026-12-02',
     'title': '投資ラグとキャパシティ制約は資本予算をどう変えるか',
     'desc': '建設期間と生産能力の上限という二つの現実的な制約が、正味現在価値法にもとづく標準的な投資評価にどのような修正を迫るのかを解説する。',
     'tags': ['投資タイミング', 'キャパシティ制約'],
     'takeaway_en': 'Productive capacity cannot be adjusted instantly. Ignoring time-to-build and capacity constraints can lead to systematic misvaluation of investment projects.',
     'takeaway': '生産能力は即座には調整できない。投資ラグとキャパシティ制約を無視すると、投資案件の価値は系統的に誤って評価されうる。',
     'streams': ['RS4', 'RS9']},
    {'slug': 'human-capital-accounting', 'date': '2026-12-02',
     'title': '人的資本投資はなぜ財務諸表に映らないのか',
     'desc': '教育訓練などの人的資本投資が会計上費用として処理される理由と、それが投資意思決定と管理会計に与える含意を整理する。',
     'tags': ['人的資本投資', '管理会計'],
     'takeaway_en': 'Human capital investment builds future productive capacity, yet it is expensed when incurred. This treatment can lead managers to underinvest in people.',
     'takeaway': '人的資本投資は将来の生産能力を形成するが、会計上は発生時に費用処理される。この扱いは、管理者による人的資本への過少投資を招きうる。',
     'streams': ['RS7']},
]

# 連載の回に付随するページ（設問の解答例など）。記事一覧・連載一覧・RSS・サイトマップには載せない。
# parent の記事が公開されているときだけ生成する。
COMPANIONS = [
    {'slug': 'case-01-pilot-training-answers', 'parent': 'case-01-pilot-training', 'date': '2026-12-14',
     'title': '湊精工の技能研修：討議のための設問の解答例',
     'desc': 'ナラティブケース第1回「湊精工の技能研修」の討議のための設問2問に対する解答例。悪化時にやめられる権利の値打ちと、見込みの確率と評価用の重みの違いを数値例で示す。'},
    {'slug': 'case-02-bottleneck-order-answers', 'parent': 'case-02-bottleneck-order', 'date': '2026-12-14',
     'title': '朝凪化工の塗装ライン：討議のための設問の解答例',
     'desc': 'ナラティブケース第2回「朝凪化工の塗装ライン」の討議のための設問2問に対する解答例。塗装ラインに余裕がある月と満杯の月の最低価格の違い、提示価格1,600円の注文の扱い方を数値例で示す。'},
    {'slug': 'case-03-residual-income-answers', 'parent': 'case-03-residual-income', 'date': '2026-12-14',
     'title': '白峰電装の事業部評価：討議のための設問の解答例',
     'desc': 'ナラティブケース第3回「白峰電装の事業部評価」の討議のための設問2問に対する解答例。ROIで測られる事業部長が得な投資を断る理由と、残余利益で評価し直したときの違いを数値例で示す。'},
    {'slug': 'case-06-flexible-line-answers', 'parent': 'case-06-flexible-line', 'date': '2027-01-02',
     'title': '翠ヶ浜金属工業の加工ライン：討議のための設問の解答例',
     'desc': 'ナラティブケース第6回「翠ヶ浜金属工業の加工ライン」の討議のための設問2問に対する解答例。需要が伸び悩んだ年の二つのラインの違いと、転用後の価値が8億円のときの選択を数値例で示す。'},
]

# ==========================================================================
# 旧スキーマ（LEGACY）— src/migrate.py が新スキーマへ自動変換します
# ==========================================================================

LEGACY_STREAMS = [
    {
        'id': 'timing', 'no': 1, 'title': '投資タイミング', 'en': 'Investment Timing',
        'summary': '投資の意思決定から設備が稼働するまでの投資ラグ（time-to-build）を明示的に考慮し、不確実性下での最適な投資時点と投資規模を分析する。リアルオプション理論を基礎に、建設期間と不可逆性が投資の価値評価に与える影響を理論的に明らかにする。',
        'questions': ['投資ラグは最適な投資閾値をどのように変化させるか', '段階的投資と一括投資の選択はどのように決まるか'],
    },
    {
        'id': 'capacity', 'no': 2, 'title': 'キャパシティ制約', 'en': 'Capacity Constraints',
        'summary': '生産能力に上限がある状況での投資・生産・価格の意思決定を扱う。需要の不確実性が生む機会損失と遊休コストのトレードオフを分析し、能力拡張投資の経済性評価と原価構造への含意を検討する。',
        'questions': ['能力制約は投資の経済性評価をどのように歪めるか', '能力制約下の原価情報は意思決定にどう活用されるべきか'],
    },
    {
        'id': 'human', 'no': 3, 'title': '人的資本投資', 'en': 'Human Capital Investment',
        'summary': '教育訓練や人材育成への支出を将来の生産能力を形成する投資として捉える。会計上費用処理される人的資本投資の測定・評価方法と、資本予算への統合を検討する。',
        'questions': ['人的資本投資の価値をどのように測定・開示すべきか'],
    },
    {
        'id': 'mas', 'no': 4, 'title': '管理会計システム', 'en': 'Management Accounting Systems',
        'summary': '設備投資や人的資本投資を支える予算編成、業績評価、権限委譲の仕組みを、組織経済学の視点から分析する。情報の非対称性とインセンティブの問題を考慮した管理会計システムの設計原理を明らかにする。',
        'questions': ['資本予算の権限配分は投資の質にどう影響するか', '長期投資を促す業績評価指標はどのように設計できるか'],
    },
]

LEGACY_RESEARCH_AREAS = [
    ('設備投資意思決定', 'Capital Investment Decisions', '投資ラグと不可逆性を考慮した資本予算理論。リアルオプション・アプローチによる投資タイミングと投資規模の分析。'),
    ('キャパシティ制約', 'Capacity Constraints', '生産能力の上限が投資・生産・価格決定に与える影響。能力拡張投資の評価と原価構造への含意。'),
    ('人的資本投資', 'Human Capital Investment', '人材への投資を資本予算の枠組みに統合する理論。人的資本の測定・評価と開示。'),
    ('管理会計システム', 'Management Accounting Systems', '予算編成・業績評価・権限委譲の設計。投資意思決定を支える情報システムとしての管理会計。'),
    ('組織経済学', 'Organizational Economics', '情報の非対称性とインセンティブを考慮した組織設計。契約理論・エージェンシー理論の管理会計への応用。'),
]

LEGACY_PROJECTS = [
    {'title': '資本予算に関する理論研究', 'en': 'Theoretical Work on Capital Budgeting',
     'stream': 'timing', 'status': 'theory',
     'desc': 'リアルオプション理論を用いて、不確実性のもとでの投資意思決定を分析する。'},
    {'title': '人的資本投資に関する理論研究', 'en': 'Theoretical Work on Human Capital Investment',
     'stream': 'human', 'status': 'theory',
     'desc': '人的資本投資の評価方法を、資本予算の枠組みに沿って検討する。'},
    {'title': '資本予算における権限配分と管理会計システム', 'en': 'Delegation in Capital Budgeting',
     'stream': 'mas', 'status': 'idea',
     'desc': '投資情報が分散する組織において、資本予算の権限配分と業績評価の設計が投資の質に与える影響を分析する。'},
    {'title': '角度に基づく価格インパクト指標と危機時の暗号資産市場', 'en': 'An Angle-Based Measure of Price Impact in Cryptocurrency Markets during Crises',
     'stream': 'other', 'status': 'wp',
     'desc': '価格変化と取引量の関係を角度として表す指標θを提案し、平常時と危機局面における流動性の変化を検証する。'},
]

LEGACY_PAPERS = [
    {
        'id': 'sato-price-impact',
        'kind': 'wp',
        'authors': 'Sato, K.',
        'year': 2026,
        'title': 'An angle-based measure of price impact in cryptocurrency markets during crises',
        'journal': '',
        'volume': '', 'issue': '', 'pages': '',
        'doi': '',
        'pdf': '',
        'status': 'wp',
        'theme': '市場マイクロストラクチャ',
        'keywords': ['Price impact', "Kyle's lambda", 'Liquidity', 'Cryptocurrency markets', 'Market microstructure', 'Financial crises'],
        'abstract': 'This paper develops an angle-based measure of price impact, denoted by θ, and relates it to Kyle’s λ through a geometric representation of the price–volume relationship. Using cryptocurrency market data, it examines how price impact and liquidity conditions change across stable and crisis regimes.',
        'abstract_ja': '価格変化と取引量の関係を幾何学的に表現し、角度として定義した価格インパクト指標θを提案して、Kyle の λ との関係を示す。暗号資産市場のデータを用いて、平常時と危機局面とで価格インパクトと流動性がどのように変化するかを検証する。',
        'supplements': [('再現用パッケージ（Zenodo）', 'https://doi.org/10.5281/zenodo.20302119')],
        'notes': '',
        'data': '公開済み（Zenodo, DOI: 10.5281/zenodo.20302119）',
        'selected': True,
    },
]

LEGACY_IMPACT = {
    'conference_talks': None,
    'grants': None,      # 例: '科研費 若手研究 1件'
    'career_years': None,  # 例: 10
}

LEGACY_NEWS = [
    ('2026-12', 'お知らせ', '研究者ウェブサイトを公開しました。'),
    ('2026-05', '研究データ', '“An Angle-Based Measure of Price Impact in Cryptocurrency Markets during Crises” の再現用パッケージを Zenodo で公開しました。'),
    ('2026-05', 'Working Paper', '“An Angle-Based Measure of Price Impact in Cryptocurrency Markets during Crises” を SSRN でワーキングペーパーとして公開しました。'),
]

LEGACY_TEACHING = {
    'courses': [],  # 例: [('管理会計論', '学部', '2026年度〜')]
    'supervision': ['設備投資意思決定と資本予算', 'キャパシティ制約と原価管理', '人的資本投資の評価と開示', '管理会計システムと組織設計'],
}

LEGACY_CV = {
    'education': [],       # 例: [('2015', '博士（経営学）', '○○大学')]
    'employment': [('現在', '金沢大学')],
    'grants': [],
    'talks': [],
    'teaching': [],
    'awards': [],
    'service': [],
    'editorial': [],
    'outreach': [],
}


# 金沢大学 研究者情報データベースの出力（原文のまま）。src/migrate.py が自動で解析・分類します。
# 業績のリンク（DOI があれば doi、無ければ機関リポジトリ等の URL）。ID は data/id_registry.json の業績ID。
# 2026-12-15 各ページを開いて書誌と一致を確認したもの。未付与：PUB2009_001, PUB2008_001, PUB2004_001, PUB2002_001（正規ページ未確認）。
PUBLICATION_LINKS = {
    'PUB2024_001': {'doi': '10.24517/0002000550'},                              # 金沢大学経済論集 44(1)
    'PUB2023_001': {'doi': '10.24517/00069143'},                                # 金沢大学経済論集 43(2)
    'PUB2022_001': {'doi': '10.34551/0002000820'},                              # 佐賀大学経済論集 54(4)
    'PUB2021_001': {'doi': '10.24517/00061723'},                                # 金沢大学経済論集 41(2)
    'PUB2019_001': {'doi': '10.24517/00054848'},                                # 金沢大学経済論集 39(2)
    'PUB2016_001': {'doi': '10.12949/cjaros.8.3_21'},                           # リアルオプションと戦略 8(3)、J-STAGE
    'PUB2014_001': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/6271'},   # 金沢大学経済論集 34(2)、KURA
    'PUB2013_002': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/6281'},   # 金沢大学経済論集 34(1)、KURA
    'PUB2013_001': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/6292'},   # 金沢大学経済論集 33(2)、KURA
    'PUB2012_001': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/6305'},   # 金沢大学経済論集 33(1)、KURA
    'PUB2011_001': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/6332'},   # 金沢大学経済論集 31(2)、KURA
    'PUB2010_001': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/6348'},   # 金沢大学経済論集 30(2)、KURA
    'PUB2007_001': {'doi': '10.82721/jcsara.19.0_23'},                          # 社会関連会計研究 19、J-STAGE
    'PUB2007_002': {'url': 'https://kanazawa-u.repo.nii.ac.jp/records/3226'},   # 金沢大学経済論集 42号、KURA
    'PUB2005_001': {'url': 'https://nebuta.repo.nii.ac.jp/records/136'},        # 青森公立大学経営経済学研究 10(2)
    'PUB2004_002': {'doi': '10.82721/jcsara.16.0_69'},                          # 社会関連会計研究 16、J-STAGE
    'PUB2003_001': {'url': 'https://nebuta.repo.nii.ac.jp/records/288'},        # 青森公立大学経営経済学研究 9(1)
    'PUB1999_002': {'url': 'https://iwate-pu.repo.nii.ac.jp/records/617'},      # 岩手県立大学社会福祉学部紀要 2(1)
    'PUB1999_001': {'url': 'https://nebuta.repo.nii.ac.jp/records/261'},        # 青森公立大学経営経済学研究 4(2)
}

LEGACY_RESEARCHER_DB = {
    'source': '金沢大学 研究者情報（データ更新日：2026年12月01日）',
    'text': r'''研究者情報
データ更新日：2026年12月01日
佐藤　清和　（さとう きよかず）　教授　SATO Kiyokazu
基本情報
研究情報
教育実績
社会貢献実績
専門分野
財務会計、会計学

専門分野キーワード
会計学,リアルオプション理論,非営利組織体,財務諸表分析,財務会計論

研究課題
機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析

リアルオプションアプローチによる企業価値評価

著書
『キャッシュ・フロー情報－ブームの異現象を超えて－』　同文舘出版　2000/05　原著書　共著　佐藤 靖・佐藤 清和　4-495-16511-9
『現代 国際会計』　税務経理協会　1996/06　原著書　共著　石川 昭ほか　4-419-02512-3
論文
An Angle-Based Measure of Price Impact in Cryptocurrency Markets during Crises　Kiyokazu Sato　SSRN：https://doi.org/10.2139/ssrn.6642685　2026/04/24　原著論文
不確実性下における人的資本投資評価モデル―付加価値生産性に関するリアルオプション分析―　Sato Kiyokazu,佐藤 清和　金沢大学経済論集　44巻　1号　33頁　2024/03/27　
会計情報空間における利速会計モデルの展開 ―企業運動方程式の定式化に関する試論―　佐藤清和　金沢大学経済論集　43巻　2号　23頁　2023/03　査読無　原著論文　
残余利益オプションモデルによる株式価値評価 -残余利益評価に対する非線形確率手法の実装-　佐藤清和　佐賀大学経済論集　54巻　4号　163頁　2022/03　査読有　
キャピタル・ダイナミックスによる株式価値評価　佐藤 清和,Sato Kiyokazu　金沢大学経済論集 = Kanazawa University economic review　41巻　2号　31頁　2021/03/31　原著論文　
全て表示

Mathematical Model Describing Design Processes of Fashion Apparels and Management of Fashion Apparel Stores　Masato Takahashi,Kiyokazu Sato,Tsuyoshi Otani　Advances in Intelligent Systems and Computing　1256巻　129頁　2020　査読有　研究論文（プロシーディング）
残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－　佐藤清和　日本管理会計学会2019年次全国大会Proceedings　2019/08/29　査読無　研究論文（プロシーディング）
「資本コストポテンシャル」によるROEの再評価ーROEは大きければ良いのか？ー　佐藤 清和,Sato Kiyokazu　金沢大学経済論集 = Kanazawa University economic review　39巻　2号　39頁　2019/03/29　査読無　原著論文　
Accountability and Real Option: Equity Valuation based on Nonlinear Residual Income Model 　佐藤清和　日本会計研究学会2016年度全国大会Proceedings　2016/09/10　査読無　研究論文（プロシーディング）
残余利益オプションモデルによるインターネット企業の株式評価　佐藤 清和　リアルオプションと戦略　8巻　3号　21頁　2016　査読有　原著論文　
リアルオプション･アプローチによるＣＶＰ分析の理論的拡張　日本管理会計学会2015年度全国大会Proceedings　2015/08/30　査読無　研究論文（プロシーディング）
経営者のリスク選好が反映された確率的CVP分析の検討　佐藤 清和　金沢大学経済論集　34巻　2号　189頁　2014/03　査読無　原著論文　研究論文（大学・研究所等紀要）　
残余利益のリアルオプション的性質に基づく株式価値評価法　佐藤 清和　日本会計研究学会2015全国大会Proceedings　1頁　2015　査読無　研究論文（学術雑誌）　
リアルオプション・アプローチによるRIMの拡張　佐藤清和　日本会計研究学会2014年全国大会Proceedings　2014/09　査読無　原著論文　研究論文（プロシーディング）
「入れ子」構造を有する残余利益に基づく企業価値評価モデル　佐藤清和　日本リアルオプション学会2014年研究報告大会；査読セッション　2014/11　査読有　原著論文
財産・損益・収支のオプション価値　佐藤 清和　金沢大学経済論集　34巻　1号　87頁　2013/12　査読無　原著論文　研究論文（大学・研究所等紀要）　
「確率的ＣＶＰ分析による株式価値評価モデル」　佐藤清和　日本リアルオプション学会2013年研究報告大会Proceedings　2013/11　査読無　原著論文　研究論文（プロシーディング）
確率的CVP分析とオプション理論に基づく株式価値評価モデル (村上和光教授退職記念号)　佐藤 清和　金沢大学経済論集　33巻　2号　151頁　2013/03　査読無　原著論文　研究論文（大学・研究所等紀要）　
マルチンゲール測度に基づくCVP分析の拡張可能性 : 佐藤[2010]・佐藤[2011]における問題点の検証と修正 (伍賀一道教授退職記念号)　佐藤 清和　金沢大学経済論集　33巻　1号　157頁　2012/12　査読無　研究論文（大学・研究所等紀要）　
確率的CVP分析--離散時間モデル　佐藤 清和　金沢大学経済論集　31巻　2号　153頁　2011/03　査読無　研究論文（大学・研究所等紀要）　
不確実性下におけるCVP分析の連続時間モデルへの拡張　佐藤 清和　金沢大学経済論集　30巻　2号　231頁　2010/02　査読無　研究論文（大学・研究所等紀要）　
Theory of Force Accounting Applied to Detecting Earnings Management　2009/03　研究論文（その他学術会議資料等）
Analysis on Earnings Management Using Real Option Approach　2008/05　原著論文　研究論文（その他学術会議資料等）
「自治体病院における管理者の選任と採算性」　『社会関連会計研究』　19巻　23-37頁　2007/11　査読有　原著論文　研究論文（学術雑誌）
自治体病院の採算性評価式--LIMによる社会的コストの推定　佐藤 清和　金沢大学経済論集　63頁　2007/07　査読無　原著論文　研究論文（大学・研究所等紀要）　
自治体病院における経営状況の分析--地方公営企業法の全部適用と経営状況との関連性　佐藤 清和　青森公立大学経営経済学研究　10巻　2号　75頁　2005/03　査読無　原著論文　研究論文（大学・研究所等紀要）　
「非営利情報に基づく裁量的利益調整行動の分析」　『社会関連会計研究』　16巻　69-79頁　2004/11　原著論文　研究論文（学術雑誌）
キャッシュ・フロー分岐点による利益調整行動の分析　佐藤 清和　會計　166巻　4号　507頁　2004/10　査読無　原著論文　
Accrual-Based Risk Reduction - An Indicator to Identify Managers' Discretion Using a Break-Even Point of Cash Flows　佐藤 清和　青森公立大学経営経済学研究 = Aomori Public College Journal of Management & Economics　9巻　1号　51頁　2003/09/30　査読無　研究論文（大学・研究所等紀要）　
裁量的会計発生高の「意味」と測定方法--キャッシュ・フロー分岐点に基づく裁量性の識別基準　佐藤 清和　研究年報経済学　63巻　4号　569頁　2002/02　査読無　原著論文　
非営利組織体の運営成果の測定法　宮城 好郎,佐藤 清和　岩手県立大学社会福祉学部紀要　2巻　1号　11頁　1999/09　査読無　原著論文　研究論文（大学・研究所等紀要）　
オプション価格式のCVP分析への応用--損益分岐点を権利行使価格とする業績予測モデル　佐藤 清和　青森公立大学経営経済学研究　4巻　2号　42頁　1999/03　査読無　研究論文（大学・研究所等紀要）　
講演・口頭発表等
リアルオプションアプローチによる⼈的資本投資の最適評価(会議名：日本リアルオプション学会研究報告大会（同志社大学）)(2024/12/01)
不確実性下における人的資本投資評価モデル ―付加価値生産性に関するリアルオプション分析― (会議名：日本会計研究学会2024年次大会（早稲田大学）)(2024/08/27)
会計情報空間と企業運動方程式 ―力学的アプローチ(会議名：日本会計研究学会2022年次全国大会（東京大学）)(2022/08/28)
「資本コスト場」における財政状態予測モデル―企業運動方程式によるリアルオプション分析－, 佐藤清和, 高橋正人, 大谷毅 (会議名：日本リアルオプション学会研究発表大会)(2021/11/28)
ファッション衣料設計における顧客部分集合把握の重要性-シミュレーション・モデルの構築-, 高橋正人, 佐藤清和, 大谷毅 (会議名：日本感性工学会春季大会(Web))(2020)
全て表示

「会計場」における企業運動方程式(会議名：日本会計研究学会2021年全国大会)(2021)
ファッション衣料設計における顧客部分集合把握の重要性-日本のファッション企業による中国市場進出失敗の分析-, 高橋正人, 佐藤清和, 大谷毅 (会議名：日本感性工学会春季大会(Web))(2020)
リアルオプション価値と資本コストポテンシャルによって調整された残余利益モデル(会議名：日本リアルオプション学会研究発表大会(Web))(2019)
残余利益モデルの理論的拡張 －デュポン分解による内生的資本コストの測定可能性－(会議名：日本管理会計学会全国大会)(2019)
ファッション衣料製品販売動向に基づく顧客集団の嗜好調査 -顧客行動空間把握のための実践活動-, 高橋正人, 佐藤清和, 大谷毅 (会議名：日本感性工学会春季大会(Web))(2019)
システム・ダイナミックスによる「のれん」評価-LVMHによるBVLGARI買収を事例として-, 高橋正人, 佐藤清和, 大谷毅 (会議名：日本感性工学会春季大会(Web))(2019)
ファッション衣料設計における行動空間認知の重要性-百貨店取引とSPA業態の比較を通しての考察-, 高橋正人, 佐藤清和, 大谷毅 (会議名：日本感性工学会大会(Web))(2019)
ファッション企業のテナント出店成否の条件, 高橋正人, 佐藤清和, 大谷毅 (会議名：日本感性工学会大会(Web))(2019)
コストポテンシャルを有する空間ベクトル場における ROE の再評価(会議名：日本リアルオプション学会研究発表大会)(2018)
ROEは大きいほど良いのか？ -空間ベクトル場における利益変動モデルによる検討-(会議名：日本管理会計学会全国大会)(2018)
動学的会計モデルによる株式価値の推定―システム・ダイナミックスによる株式価値評価－(会議名：日本会計研究学会全国大会)(2017)
リアルオプションとアカウンティング・ダイナミックス(会議名：日本リアルオプション学会研究発表大会)(2017)
アカウンタビリティーとリアルオプション(会議名：日本会計研究学会2016年度全国大会)(2016)
リアルオプション･アプローチによるＣＶＰ分析の理論的拡張(会議名：日本管理会計学会2015年度全国大会)(2015)
残余利益モデルで推定する株式のリアルオプション価値(会議名：日本リアルオプション学会研究発表大会)(2015)
リアルオプション・アプローチによる企業価値評価法 ―売上高の不確実性・原価態様の非対称性・端末価値の推定―(会議名：日本管理会計学会全国大会)(2014)
残余利益のリアルオプション的性質に基づく株式価値評価法(会議名：日本会計研究学会全国大会)(2015)
リアルオプション・アプローチによるRIMの拡張(会議名：日本会計研究学会2014年全国大会)(2014)
Stock Valuation Model based on Stochastic CVP analysis(会議名：日本リアルオプション学会研究発表大会)(2013)
経営者のリスク選好を反映した短期利益計画に関する考察(会議名：日本管理会計学会 全国大会)(2013)
「入れ子」構造を有する残余利益に基づく企業価値評価モデル(会議名：日本リアルオプション学会研究報告大会)(2014)
マルチンゲール測度に基づく確率的CVP分析の拡張(会議名：日本管理会計学会関西・中部部会)(2012)
「確率的CVP分析」と「オプション理論」に基づく株式価値評価モデル(会議名：日本会計研究学会全国大会)(2012)
「売上高の不確実性」と「原価態様の非対称性」 に基づくＣＶＰ分析(会議名：日本管理会計学会全国大会)(2011)
不確実性下のＣＶＰ分析 －確率過程の導入－(会議名：日本管理会計学会全国大会)(2010)
自治体病院の価値評価式 ―LIMによる社会的コストの推定―(会議名：日本管理会計学会全国大会)(2007)
自治体病院における管理者の選任と採算性(会議名：日本社会関連会計学会全国大会)(2006)
その他（報告書など）
田村威文著『ニュートン力学で考える企業会計』　佐藤清和　『産業経理』　85巻　4号　80-81頁　2026　⑫書評・文献紹介等
力学と会計学（1）構造と動態　佐藤清和　企業会計 2025年11月号　2025/10/03　⑨総説・解説（商業誌）
力学と会計学（2）量子力学の知見　佐藤清和　企業会計 2025年12月号　2025/11/04　⑨総説・解説（商業誌）
編集後記　佐藤 清和　リアルオプションと戦略　10巻　2号　55頁　2018　査読無
リアルオプションと三式簿記　佐藤 清和　リアルオプションと戦略　9巻　3号　1頁　2017　査読無
芸術・フィールドワーク
特許
共同研究希望テーマ
科研費
○基盤研究(C)（一般）「人的資本投資に関する業績評価及び企業価値評価のためのリアルオプション法の応用研究」(2025-2027)　代表者
○基盤研究(C)（一般）「機関投資家によるエンゲージメント活動の動機付けに関するリアルオプション分析」(2022-2024)　代表者
○基盤研究(C)「リアルオプション法の利益計画(CVP)及び株式価値評価(RIM)への応用研究」(2015-2018)　代表者
○基盤研究(C)「オプション理論を応用した原価態様の非対称性に基づくＣＶＰ分析の研究」(2012-2015)　代表者

競争的資金・寄付金等
共同研究・受託研究実績
A-STEP採択課題''',
}
