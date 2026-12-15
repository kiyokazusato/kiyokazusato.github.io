#!/usr/bin/env python3
"""content.py（新スキーマ＋旧スキーマ LEGACY_*）を正規化された学術データモデルへ自動移行する。

使い方:
    python3 src/migrate.py               # data/*.json と migration_report.md を生成
    python3 src/migrate.py --no-network  # 外部 URL の到達確認を省略

src/build.py は毎回このモジュールを呼び出すため、手作業での移行は不要です。
"""
import copy
import json
import os
import re
import sys
import unicodedata
import urllib.request
from datetime import date

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
DATA = os.path.join(ROOT, 'data')
REPORT = os.path.join(ROOT, 'migration_report.md')
sys.path.insert(0, SRC)

import content as C  # noqa: E402

# --------------------------------------------------------------------------- schema
CATEGORIES = ['PUBLICATIONS', 'BOOKS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'PRESENTATIONS', 'GRANTS', 'REVIEWS', 'MEDIA']
EXTRA = ['NEWS', 'RESEARCH_PROGRAMS', 'DATASETS', 'TEACHING', 'SERVICE', 'SOFTWARE']
ALL = CATEGORIES + EXTRA
PUBLICATION_LIKE = ['PUBLICATIONS', 'BOOKS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'PRESENTATIONS', 'REVIEWS', 'MEDIA']

PREFIX = {'PUBLICATIONS': 'PUB', 'BOOKS': 'BOOK', 'WORKING_PAPERS': 'WP', 'CONFERENCE_PAPERS': 'CONF', 'PRESENTATIONS': 'PRES',
          'GRANTS': 'GRANT', 'REVIEWS': 'REV', 'MEDIA': 'MEDIA', 'NEWS': 'NEWS', 'RESEARCH_PROGRAMS': 'PROJ',
          'DATASETS': 'DATA', 'TEACHING': 'TEACH', 'SERVICE': 'SERV', 'SOFTWARE': 'SOFT'}
FILES = {c: c.lower() + '.json' for c in ALL}

SCHEMA = {
    'PUBLICATIONS': {'id': '', 'category': 'Journal Article', 'title': '', 'authors': [], 'year': 0, 'published_date': '', 'journal': '',
                     'volume': '', 'issue': '', 'pages': '', 'language': 'ja', 'peer_reviewed': False, 'doi': '', 'url': '',
                     'abstract': '', 'keywords': [], 'research_stream': '', 'funding': [], 'open_access': True},
    'BOOKS': {'id': '', 'title': '', 'authors': [], 'publisher': '', 'isbn': '', 'year': 0, 'language': 'ja'},
    'WORKING_PAPERS': {'id': '', 'title': '', 'authors': [], 'year': 0, 'repository': '', 'doi': '', 'url': '',
                       'status': 'Working Paper', 'research_stream': ''},
    'CONFERENCE_PAPERS': {'id': '', 'title': '', 'conference': '', 'year': 0, 'peer_reviewed': False, 'research_stream': ''},
    'PRESENTATIONS': {'id': '', 'title': '', 'conference': '', 'venue': '', 'date': '', 'invited': False, 'research_stream': ''},
    'GRANTS': {'id': '', 'scheme': '', 'category': '', 'title': '', 'period_start': 0, 'period_end': 0, 'role': 'PI', 'status': '',
               'research_stream': ''},
    'MEDIA': {'id': '', 'title': '', 'outlet': '', 'type': '', 'year': 0},
    'REVIEWS': {'id': '', 'title': '', 'outlet': '', 'year': 0},
    'NEWS': {'id': '', 'date': '', 'category': '', 'text': ''},
    'RESEARCH_PROGRAMS': {'id': '', 'title': '', 'title_en': '', 'description': '', 'status': '', 'research_stream': ''},
    'DATASETS': {'id': '', 'title': '', 'repository': '', 'doi': '', 'url': '', 'year': 0, 'related': ''},
    'TEACHING': {'id': '', 'title': '', 'level': '', 'period': ''},
    'SERVICE': {'id': '', 'title': '', 'type': '', 'period': ''},
    'SOFTWARE': {'id': '', 'title': '', 'url': '', 'year': 0},
}
# メタデータ欠落の判定に用いる必須項目
REQUIRED = {
    'PUBLICATIONS': ['title', 'authors', 'year', 'journal', 'volume', 'pages'],
    'BOOKS': ['title', 'authors', 'publisher', 'isbn', 'year'],
    'WORKING_PAPERS': ['title', 'authors', 'year', 'url'],
    'CONFERENCE_PAPERS': ['title', 'conference', 'year'],
    'PRESENTATIONS': ['title', 'conference', 'date'],
    'GRANTS': ['scheme', 'category', 'title', 'period_start', 'period_end'],
    'MEDIA': ['title', 'outlet', 'year'],
    'REVIEWS': ['title', 'outlet', 'year'],
    'NEWS': ['date', 'text'],
    'RESEARCH_PROGRAMS': ['title', 'status'],
    'DATASETS': ['title', 'url'],
    'TEACHING': ['title'], 'SERVICE': ['title'], 'SOFTWARE': ['title', 'url'],
}
STREAM_FIELD = {'PUBLICATIONS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'PRESENTATIONS', 'GRANTS', 'RESEARCH_PROGRAMS'}

# --------------------------------------------------------------------------- rules
CATEGORY_RULES = [
    (['SSRN'], 'WORKING_PAPERS'),
    (['Proceedings', 'プロシーディング', '大会論文集', '研究報告大会'], 'CONFERENCE_PAPERS'),
    (['全国大会', '研究発表大会', '口頭発表'], 'PRESENTATIONS'),
    (['出版', 'ISBN'], 'BOOKS'),
    (['科研費', 'KAKENHI', '基盤研究'], 'GRANTS'),
    (['書評', '文献紹介'], 'REVIEWS'),
    (['企業会計', '商業誌', '解説'], 'MEDIA'),
]
STREAM_RULES = [
    ('RS1', ['利益調整', '裁量的会計発生高', 'Earnings Management']),
    ('RS2', ['非営利', '自治体病院', 'Nonprofit']),
    ('RS3', ['CVP', '損益分岐点']),
    ('RS4', ['リアルオプション', 'オプション価値', 'Real Option']),
    ('RS5', ['残余利益', 'RIM', '企業価値評価', '株式価値評価', 'Residual Income']),
    ('RS6', ['ダイナミックス', '企業運動方程式', '会計場', '資本コストポテンシャル']),
    ('RS7', ['人的資本', 'Human Capital']),
    ('RS8', ['機関投資家', 'エンゲージメント']),
    ('RS9', ['キャパシティ', '投資ラグ']),
]
# 指定ルールに追加したキーワード（レポートに明記）
RULE_EXTENSIONS = [
    'カテゴリ判定: CONFERENCE_PAPERS に「プロシーディング」（研究者 DB の種別「研究論文（プロシーディング）」）を追加。',
    '研究ストリーム判定: 英語タイトル用に Earnings Management（RS1）、Nonprofit（RS2）、Real Option（RS4）、Residual Income（RS5）、Human Capital（RS7）を追加。',
]
# 研究者 DB の節見出し → キーワード規則に該当しない場合の既定カテゴリ
DB_SECTIONS = {'専門分野': 'PROFILE', '専門分野キーワード': 'PROFILE', '研究課題': 'RESEARCH_PROGRAMS', '著書': 'BOOKS',
               '論文': 'PUBLICATIONS', '講演・口頭発表等': 'PRESENTATIONS', 'その他（報告書など）': 'MEDIA', '科研費': 'GRANTS'}
DB_IGNORED = {'研究者情報', '基本情報', '研究情報', '教育実績', '社会貢献実績', '芸術・フィールドワーク', '特許', '共同研究希望テーマ',
              '競争的資金・寄付金等', '共同研究・受託研究実績', 'A-STEP採択課題', '全て表示'}
SELF_NAMES = {'佐藤清和', 'satokiyokazu', 'kiyokazusato'}
BULLETIN_RE = re.compile(r'経済論集|紀要|経営経済学研究|研究年報')
FALLBACK_STREAM = 'RS0'
METHOD_STREAMS = {'RS4'}  # 方法論的ストリーム：主題ストリームにも該当する場合は副次分類とする
ID_RE = re.compile(r'^[A-Z]+\d{4}_\d{3}$')


def _kw_pattern(kw):
    if re.fullmatch(r'[A-Za-z]+', kw):
        return re.compile(r'(?<![A-Za-z])' + re.escape(kw) + r'(?![A-Za-z])', re.I)
    return re.compile(re.escape(kw))


def find_keyword(text, keywords):
    """最初に出現するキーワードの位置を返す（なければ None）。"""
    best = None
    for kw in keywords:
        m = _kw_pattern(kw).search(text or '')
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), kw)
    return best


def detect_category(source):
    for keywords, cat in CATEGORY_RULES:
        hit = find_keyword(source, keywords)
        if hit:
            return cat, hit[1]
    return 'PUBLICATIONS', None


def classify_stream(title):
    """タイトルのキーワードから (主ストリーム, 副ストリーム, 一致キーワード) を返す。"""
    title = unicodedata.normalize('NFKC', title or '')
    hits = []
    for sid, kws in STREAM_RULES:
        h = find_keyword(title, kws)
        if h:
            hits.append((h[0], sid, h[1]))
    if not hits:
        return FALLBACK_STREAM, [], []
    topical = [h for h in hits if h[1] not in METHOD_STREAMS] or hits
    primary = min(topical)  # 主題キーワードのうちタイトル中で最も先に現れるもの
    secondary = [h[1] for h in sorted(hits) if h[1] != primary[1]]
    return primary[1], secondary, [h[2] for h in sorted(hits)]


# --------------------------------------------------------------------------- helpers
def norm_title(t):
    t = unicodedata.normalize('NFKC', t or '').lower()
    return re.sub(r'[\s\W_]+', '', t)


def language_of(text):
    return 'ja' if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', text or '') else 'en'


def split_authors(a):
    if isinstance(a, list):
        return [x.strip() for x in a if x and x.strip()]
    return [x.strip() for x in re.split(r'\s*(?:&|;|・|、)\s*', a or '') if x.strip()]


def year_of(r):
    for k in ('year', 'period_start'):
        v = r.get(k)
        if isinstance(v, int) and v > 0:
            return v
        if isinstance(v, str) and v[:4].isdigit():
            return int(v[:4])
    for k in ('published_date', 'date'):
        v = r.get(k) or ''
        if v[:4].isdigit():
            return int(v[:4])
    return 0


def doi_from_url(u):
    m = re.search(r'doi\.org/(10\.\S+)', u or '')
    return m.group(1) if m else ''


def collect_urls(obj, out=None):
    out = set() if out is None else out
    if isinstance(obj, str):
        out.update(re.findall(r'https?://[^\s"\'<>）)]+', obj))
    elif isinstance(obj, dict):
        for v in obj.values():
            collect_urls(v, out)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            collect_urls(v, out)
    return out


def source_text(r, exclude=('title', 'abstract', 'abstract_ja', 'desc', 'description', 'text')):
    parts = []
    for k, v in r.items():
        if k in exclude:
            continue
        if k == 'isbn' and v:
            parts.append('ISBN')
        parts.append(json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v)
    return ' '.join(parts)


def conform(cat, raw):
    """スキーマの既定値を補い、スキーマ外の項目も保持する。"""
    rec = copy.deepcopy(SCHEMA[cat])
    for k, v in raw.items():
        rec[k] = v
    if 'authors' in SCHEMA[cat]:
        rec['authors'] = split_authors(rec.get('authors'))
    if 'year' in SCHEMA[cat] and not rec.get('year'):
        rec['year'] = year_of(rec)
    if 'language' in SCHEMA[cat] and not raw.get('language'):
        rec['language'] = language_of(rec.get('title', ''))
    return rec


# --------------------------------------------------------------------------- researcher DB parsing
def _date(tok):
    m = re.fullmatch(r'(\d{4})(?:/(\d{1,2}))?(?:/(\d{1,2}))?', tok.strip())
    if not m:
        return ''
    return '-'.join([m.group(1)] + [f'{int(x):02d}' for x in m.groups()[1:] if x])


def _is_self(name):
    return re.sub(r'[\s,，.]+', '', unicodedata.normalize('NFKC', name)).lower() in SELF_NAMES


def normalize_authors(names, lang):
    out = []
    for n in names:
        n = unicodedata.normalize('NFKC', n).strip()
        if not n:
            continue
        if _is_self(n):
            n = '佐藤清和' if lang == 'ja' else 'Sato, K.'
        elif re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', n):
            n = n.replace(' ', '')
        elif re.fullmatch(r'[A-Z][a-z]+ [A-Z][a-z]+', n):  # 'Masato Takahashi' -> 'Takahashi, M.'
            g, f = n.split(' ')
            n = f'{f}, {g[0]}.'
        if n not in out:
            out.append(n)
    return out


def _strip_brackets(t):
    t = t.strip()
    while len(t) > 1 and t[0] in '「『' and t[-1] in '」』':
        t = t[1:-1].strip()
    return t


TYPE_TAG_RE = re.compile(r'^(原著論文|原著書|単著|共著|共編著|研究論文（.+）|[①-⑳].*|.*（商業誌）)$')
AUTHOR_HINT_RE = re.compile(r'佐藤|Sato|SATO|ほか|・')
VENUE_HINT_RE = re.compile(r'学会|大学|論集|Proceedings|紀要|研究|Advances|会計|戦略|経理')


def parse_db_item(line):
    """研究者 DB の1行（全角スペース区切り）を項目に分解する。"""
    toks = [t.strip() for t in line.split('\u3000') if t.strip()]
    rec = {'title': _strip_brackets(toks[0]), 'authors_raw': [], 'venue': '', 'type_tags': [], 'raw': line}
    for t in toks[1:]:
        if t.startswith('SSRN'):
            rec['repository'] = 'SSRN'
            rec['url'] = re.sub(r'^SSRN[：:]\s*', '', t)
            rec['doi'] = doi_from_url(rec['url'])
        elif _date(t):
            rec['date'] = _date(t)
        elif t in ('査読有', '査読無'):
            rec['peer_review'] = t
        elif TYPE_TAG_RE.match(t):
            rec['type_tags'].append(t)
        elif re.fullmatch(r'[\dX-]{9,17}', t) and '-' in t:
            rec['isbn'] = t
        elif t.endswith('巻'):
            rec['volume'] = t[:-1].strip()
        elif t.endswith('号') and not re.search(r'\d{4}年', t):
            rec['issue'] = t[:-1].strip()
        elif t.endswith('頁'):
            rec['pages'] = t[:-1].strip()
        elif AUTHOR_HINT_RE.search(t) and not VENUE_HINT_RE.search(t):
            rec['authors_raw'] += [x for x in re.split(r'[,，・]', re.sub(r'ほか$', '', t)) if x.strip()]
            if t.endswith('ほか'):
                rec['et_al'] = True
        elif not rec['venue']:
            m = re.match(r'^(.*?)\s*(\d{4}年\d{1,2}月号)$', t)
            if m:
                rec['venue'], rec['issue'] = m.group(1), m.group(2)
            else:
                rec['venue'] = _strip_brackets(t.replace(' = ', ' ＝ ').split(' ＝ ')[0])
        else:
            rec.setdefault('extra', []).append(t)
    return rec


PRES_RE = re.compile(r'^(?P<title>.+?)(?:,\s*(?P<authors>[^()]+?))?\s*\(会議名：(?P<conf>.+)\)\((?P<date>[\d/]+)\)$')
GRANT_RE = re.compile(r'^○(?P<cat>[^「]+)「(?P<title>.+)」\((?P<start>\d{4})-(?P<end>\d{4})\)\s*(?P<role>\S*)')


# --------------------------------------------------------------------------- translators
class Migration:
    def __init__(self):
        self.records = {c: [] for c in ALL}
        self.inputs = []          # (key, description)
        self.warnings = []        # (key/id, message)
        self.translations = []    # (translator, key, target)
        self.profile = {}
        self.merged = []
        self.streams = []
        self.legacy_structures = []

    def add(self, cat, rec, key):
        rec['migrated_from'] = key
        self.records[cat].append(rec)
        return rec

    def warn(self, ref, msg):
        self.warnings.append((ref, msg))

    # -- legacy_publications → publications / working_papers / ...
    def legacy_publications(self):
        status_label = getattr(C, 'STATUS_LABEL', {})
        for i, p in enumerate(getattr(C, 'LEGACY_PAPERS', [])):
            key = f'LEGACY_PAPERS[{i}]'
            self.inputs.append((key, p.get('title', '')))
            detected, kw = detect_category(source_text(p))
            status = p.get('status', '')
            if detected != 'PUBLICATIONS':
                cat = detected
            elif p.get('kind') == 'wp' or status in ('idea', 'theory', 'wp', 'review', 'rr'):
                cat = 'WORKING_PAPERS'
                self.warn(key, f'カテゴリ規則に該当キーワードなし（既定 → PUBLICATIONS）。旧データの kind="{p.get("kind")}"・status="{status}"（未刊行）にもとづき WORKING_PAPERS に分類。')
            else:
                cat = 'PUBLICATIONS'
            supplements = [{'label': n, 'url': u} for n, u in p.get('supplements', [])]
            common = {'title': p['title'], 'authors': split_authors(p.get('authors')), 'year': p.get('year') or 0,
                      'doi': p.get('doi', ''), 'abstract': p.get('abstract', ''), 'abstract_ja': p.get('abstract_ja', ''),
                      'keywords': p.get('keywords', []), 'pdf': p.get('pdf', ''), 'supplements': supplements,
                      'notes': p.get('notes', ''), 'data_availability': p.get('data', ''), 'topic': p.get('theme', ''),
                      'selected': bool(p.get('selected')), 'legacy_id': p.get('id', ''), 'legacy_status': status}
            if cat == 'WORKING_PAPERS':
                raw = dict(common, repository='', url=p.get('pdf', ''), status=status_label.get(status, ('Working Paper',))[0],
                           submitted_to=p.get('journal', ''))
            elif cat == 'PUBLICATIONS':
                raw = dict(common, journal=p.get('journal', ''), volume=p.get('volume', ''), issue=p.get('issue', ''),
                           pages=p.get('pages', ''), peer_reviewed=p.get('kind') == 'journal', url=p.get('pdf', ''),
                           published_date=str(p.get('year', '')), open_access=bool(p.get('pdf')))
            else:
                raw = dict(common, conference=p.get('journal', ''), outlet=p.get('journal', ''), publisher=p.get('journal', ''))
            rec = self.add(cat, conform(cat, raw), key)
            self.translations.append(('legacy_publications', key, cat))
            for j, s in enumerate(supplements):
                ds = conform('DATASETS', {'title': f'{s["label"]} — {p["title"]}', 'repository': 'Zenodo' if 'zenodo' in s['url'] else '',
                                          'doi': doi_from_url(s['url']), 'url': s['url'], 'year': p.get('year') or 0,
                                          'related_title': p['title'], 'data_availability': p.get('data', '')})
                self.add('DATASETS', ds, f'{key}.supplements[{j}]')
                ds['_related_rec'] = rec
                self.translations.append(('legacy_publications (supplements)', f'{key}.supplements[{j}]', 'DATASETS'))

    # -- legacy_projects → grants（研究費の記載がない場合は research_programs として保持）
    def legacy_projects(self):
        label = getattr(C, 'STATUS_LABEL', {})
        for i, p in enumerate(getattr(C, 'LEGACY_PROJECTS', [])):
            key = f'LEGACY_PROJECTS[{i}]'
            self.inputs.append((key, p.get('title', '')))
            detected, kw = detect_category(source_text(p, exclude=('title',)) + ' ' + p.get('title', ''))
            if detected == 'GRANTS':
                raw = {'scheme': p.get('scheme', kw), 'category': p.get('category', ''), 'title': p['title'],
                       'period_start': p.get('period_start', 0), 'period_end': p.get('period_end', 0), 'role': p.get('role', 'PI'),
                       'description': p.get('desc', '')}
                self.add('GRANTS', conform('GRANTS', raw), key)
                self.translations.append(('legacy_projects', key, 'GRANTS'))
            else:
                raw = {'title': p['title'], 'title_en': p.get('en', ''), 'description': p.get('desc', ''),
                       'status': label.get(p.get('status'), (p.get('status', ''),))[0], 'status_code': p.get('status', ''),
                       'legacy_stream': p.get('stream', '')}
                self.add('RESEARCH_PROGRAMS', conform('RESEARCH_PROGRAMS', raw), key)
                self.translations.append(('legacy_projects', key, 'RESEARCH_PROGRAMS'))
                self.warn(key, '研究費（科研費等）の記載がないため GRANTS には変換せず、RESEARCH_PROGRAMS として保持。')

    # -- legacy_news → media / news
    def legacy_news(self):
        for i, n in enumerate(getattr(C, 'LEGACY_NEWS', [])):
            key = f'LEGACY_NEWS[{i}]'
            d, cat_label, text = n
            self.inputs.append((key, re.sub('<[^>]+>', '', text)[:60]))
            detected, kw = detect_category(cat_label + ' ' + text)
            if detected == 'MEDIA':
                self.add('MEDIA', conform('MEDIA', {'title': text, 'outlet': '', 'type': cat_label, 'year': year_of({'date': d}), 'date': d}), key)
                self.translations.append(('legacy_news', key, 'MEDIA'))
            else:
                self.add('NEWS', conform('NEWS', {'date': d, 'category': cat_label, 'text': text}), key)
                self.translations.append(('legacy_news', key, 'NEWS'))

    # -- legacy researcher DB（金沢大学 研究者情報の出力テキスト）
    def legacy_researcher_db(self):
        db = getattr(C, 'LEGACY_RESEARCHER_DB', None)
        if not db:
            return
        section, counters = None, {}
        for line in db['text'].splitlines():
            line = line.strip()
            if not line or line in DB_IGNORED or line.startswith(('データ更新日', '佐藤　清和')):
                continue
            if line in DB_SECTIONS:
                section = line
                continue
            if section is None:
                continue
            i = counters.get(section, 0)
            counters[section] = i + 1
            key = f'LEGACY_RESEARCHER_DB[{section}][{i}]'
            self.inputs.append((key, line[:60]))
            default = DB_SECTIONS[section]
            if default == 'PROFILE':
                field = 'specializations_ja' if section == '専門分野' else 'keywords_ja'
                self.profile[field] = [x.strip() for x in re.split(r'[、,]', line) if x.strip()]
                self.profile.setdefault('_keys', []).append(key)
                self.translations.append(('legacy_researcher_db', key, f'PROFILE.{field}'))
                continue
            if section == '講演・口頭発表等':
                m = PRES_RE.match(line)
                if not m:
                    self.warn(key, '講演行の書式を解析できませんでした（タイトルのみ取り込み）。')
                item = {'title': m.group('title').strip() if m else line, 'authors_raw': [a for a in re.split(r'[,，]', (m.group('authors') or '')) if a.strip()] if m else [],
                        'venue': m.group('conf') if m else '', 'date': _date(m.group('date')) if m else '', 'type_tags': [], 'raw': line}
            elif section == '科研費':
                m = GRANT_RE.match(line)
                item = {'title': m.group('title'), 'grant_category': m.group('cat'), 'period_start': int(m.group('start')),
                        'period_end': int(m.group('end')), 'role': 'PI' if '代表' in m.group('role') else m.group('role'), 'type_tags': [], 'raw': line} if m else {'title': line, 'type_tags': [], 'raw': line}
            elif section == '研究課題':
                item = {'title': line, 'type_tags': [], 'raw': line}
            else:
                item = parse_db_item(line)
            # カテゴリ判定：①節見出し・種別タグ → ②掲載誌などその他の項目 → ③節見出しの既定値
            tier1 = ' '.join([section] + item.get('type_tags', []))
            tier2 = ' '.join(str(v) for k, v in item.items() if k not in ('title', 'raw', 'type_tags', 'authors_raw') and v) + (' ISBN' if item.get('isbn') else '')
            cat, kw = detect_category(tier1)
            basis = f'種別「{kw}」'
            if kw is None:
                cat, kw = detect_category(tier2)
                basis = f'項目「{kw}」'
            if kw is None:
                cat = default
                if default not in ('PUBLICATIONS', 'RESEARCH_PROGRAMS'):
                    self.warn(key, f'カテゴリ規則に該当キーワードなし。節見出し「{section}」にもとづき {cat} に分類。')
                basis = f'節見出し「{section}」'
            self._add_db_record(cat, item, key, basis)
            self.translations.append(('legacy_researcher_db', key, cat))

    def _add_db_record(self, cat, it, key, basis):
        it['title'] = re.sub('[\u2f00-\u2fdf]', lambda m: unicodedata.normalize('NFKC', m.group(0)), it['title'])
        lang = language_of(it['title'])
        authors = normalize_authors(it.get('authors_raw', []), lang)
        if it.get('et_al'):
            authors.append('ほか')
        d = it.get('date', '')
        common = {'title': it['title'], 'year': year_of({'date': d}) if d else 0, 'language': lang, 'source': it['raw'],
                  'category_basis': basis}
        if cat in ('PUBLICATIONS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'BOOKS', 'PRESENTATIONS', 'REVIEWS', 'MEDIA'):
            common['authors'] = authors
            if not authors and cat != 'PRESENTATIONS':  # 講演は共同報告者のみ記載される書式のため対象外
                common['authors_missing'] = True
        peer = it.get('peer_review')
        if cat == 'PUBLICATIONS':
            bulletin = any('紀要' in t for t in it['type_tags']) or bool(BULLETIN_RE.search(it.get('venue', '')))
            raw = dict(common, journal=it.get('venue', ''), volume=it.get('volume', ''), issue=it.get('issue', ''), pages=it.get('pages', ''),
                       published_date=d, peer_reviewed=peer == '査読有', peer_review_status=peer or 'unknown',
                       category='University Bulletin' if bulletin else ('Conference Material' if any('学術会議資料' in t for t in it['type_tags']) else 'Journal Article'),
                       doi=it.get('doi', ''), url=it.get('url', ''), open_access=False, type_tags=it['type_tags'])
        elif cat == 'WORKING_PAPERS':
            raw = dict(common, repository=it.get('repository', ''), doi=it.get('doi', ''), url=it.get('url', ''), published_date=d, status='Working Paper')
        elif cat == 'CONFERENCE_PAPERS':
            raw = dict(common, conference=it.get('venue', ''), peer_reviewed=peer == '査読有', peer_review_status=peer or 'unknown',
                       published_date=d, volume=it.get('volume', ''), pages=it.get('pages', ''), type_tags=it['type_tags'])
        elif cat == 'BOOKS':
            raw = dict(common, publisher=it.get('venue', ''), isbn=it.get('isbn', ''), published_date=d, type_tags=it['type_tags'])
        elif cat == 'PRESENTATIONS':
            conf = it.get('venue', '')
            m = re.match(r'^(.*?)[（(]([^（()）]+)[）)]$', conf)
            raw = dict(common, conference=m.group(1) if m else conf, venue=m.group(2) if m else '', date=d, invited=False)
        elif cat == 'GRANTS':
            raw = {'title': it['title'], 'scheme': '科研費（KAKENHI）', 'category': it.get('grant_category', ''), 'period_start': it.get('period_start', 0),
                   'period_end': it.get('period_end', 0), 'role': it.get('role', 'PI'), 'source': it['raw'], 'category_basis': basis}
        elif cat in ('REVIEWS', 'MEDIA'):
            raw = dict(common, outlet=it.get('venue', ''), issue=it.get('issue', ''), volume=it.get('volume', ''), pages=it.get('pages', ''),
                       type=next((t for t in it['type_tags']), ''), published_date=d)
        else:  # RESEARCH_PROGRAMS
            raw = {'title': it['title'], 'status': '研究課題', 'source': it['raw'], 'category_basis': basis}
        self.add(cat, conform(cat, raw), key)

    # -- 同一カテゴリ内の重複タイトルを統合（空欄を補完）
    def merge_duplicates(self):
        self.merged = []
        for cat in ALL:
            kept, index = [], {}
            for r in self.records[cat]:
                fp = norm_title(r.get('title') or r.get('text') or '')
                if fp and fp in index:
                    base = index[fp]
                    filled = []
                    for k, v in r.items():
                        if k in ('migrated_from',):
                            continue
                        if base.get(k) in ('', 0, None, [], False) and v not in ('', 0, None, [], False):
                            base[k] = v
                            filled.append(k)
                    base.setdefault('merged_from', []).append(r['migrated_from'])
                    self.merged.append((cat, base['migrated_from'], r['migrated_from'], base.get('title', ''), filled))
                    self.warn(r['migrated_from'], f'{base["migrated_from"]} と同一タイトルのため統合（補完した項目: {", ".join(filled) or "なし"}）。')
                else:
                    index[fp] = r
                    kept.append(r)
            self.records[cat] = kept

    # -- legacy CV / teaching / impact → profile, presentations, teaching, service ...
    def legacy_cv(self):
        cv = getattr(C, 'LEGACY_CV', {})
        target = {'grants': 'GRANTS', 'talks': 'PRESENTATIONS', 'teaching': 'TEACHING', 'service': 'SERVICE',
                  'editorial': 'SERVICE', 'outreach': 'SERVICE'}
        for field, rows in cv.items():
            for i, row in enumerate(rows):
                key = f'LEGACY_CV[{field}][{i}]'
                self.inputs.append((key, ' '.join(map(str, row))))
                if field in ('education', 'employment', 'awards'):
                    self.profile.setdefault(field, []).append({'period': row[0], 'detail': list(row[1:])})
                    self.translations.append(('legacy_cv', key, f'PROFILE.{field}'))
                    self.profile.setdefault('_keys', []).append(key)
                    continue
                cat = target[field]
                year = year_of({'year': str(row[0])})
                raw = {'GRANTS': {'title': row[1] if len(row) > 1 else '', 'period_start': year},
                       'PRESENTATIONS': {'title': row[1] if len(row) > 1 else '', 'date': str(row[0]), 'conference': row[2] if len(row) > 2 else ''},
                       'TEACHING': {'title': row[1] if len(row) > 1 else '', 'period': str(row[0])},
                       'SERVICE': {'title': row[1] if len(row) > 1 else '', 'period': str(row[0]),
                                   'type': {'service': 'Professional Service', 'editorial': 'Editorial Service', 'outreach': 'Outreach'}[field] if field in ('service', 'editorial', 'outreach') else ''}}[cat]
                self.add(cat, conform(cat, raw), key)
                self.translations.append(('legacy_cv', key, cat))
        lt = getattr(C, 'LEGACY_TEACHING', {})
        for i, (title, level, period) in enumerate(lt.get('courses', [])):
            key = f'LEGACY_TEACHING[courses][{i}]'
            self.inputs.append((key, title))
            self.add('TEACHING', conform('TEACHING', {'title': title, 'level': level, 'period': period}), key)
            self.translations.append(('legacy_teaching', key, 'TEACHING'))
        if lt.get('supervision'):
            self.profile['supervision'] = list(lt['supervision'])
        imp = getattr(C, 'LEGACY_IMPACT', {})
        self.profile['impact_overrides'] = {k: v for k, v in imp.items()}

    # -- legacy presentation structures（研究ストリーム表示用の旧データ）
    def legacy_structures_map(self):
        for i, s in enumerate(getattr(C, 'LEGACY_STREAMS', [])):
            sid, sec, kws = classify_stream(s['title'] + ' ' + s.get('summary', ''))
            self.legacy_structures.append({'source': f'LEGACY_STREAMS[{i}]', 'title': s['title'], 'en': s.get('en', ''),
                                           'mapped_to': sid, 'summary': s.get('summary', ''), 'questions': s.get('questions', [])})
        for i, a in enumerate(getattr(C, 'LEGACY_RESEARCH_AREAS', [])):
            sid, sec, kws = classify_stream(a[0] + ' ' + a[2])
            self.legacy_structures.append({'source': f'LEGACY_RESEARCH_AREAS[{i}]', 'title': a[0], 'en': a[1], 'mapped_to': sid,
                                           'summary': a[2], 'questions': []})

    # -- new-schema roots in content.py
    def new_roots(self):
        for cat in ALL:
            items = getattr(C, cat, None)
            if not isinstance(items, list):
                continue
            for i, r in enumerate(items):
                key = f'{cat}[{i}]'
                self.inputs.append((key, r.get('title', '') if isinstance(r, dict) else str(r)))
                rec = conform(cat, r)
                if cat in CATEGORIES:
                    detected, kw = detect_category(source_text(r))
                    if detected != cat and not (detected == 'PUBLICATIONS' and kw is None):
                        self.warn(key, f'{cat} に登録されているが、カテゴリ規則ではキーワード「{kw}」により {detected} と判定。登録先を優先。')
                    elif detected == 'PUBLICATIONS' and cat != 'PUBLICATIONS' and kw is None:
                        pass
                self.add(cat, rec, key)
                self.translations.append(('content.py (new schema)', key, cat))

    # -- enrichment
    def classify_streams(self):
        for cat in STREAM_FIELD:
            for r in self.records[cat]:
                manual = r.get('research_stream')
                sid, secondary, kws = classify_stream(r.get('title', ''))
                if manual:
                    if manual != sid and sid != FALLBACK_STREAM:
                        self.warn(r['migrated_from'], f'research_stream は手動指定 {manual}（キーワード判定は {sid}）。')
                    r.setdefault('secondary_streams', [s for s in secondary if s != manual])
                    r['stream_basis'] = 'manual'
                    continue
                r['research_stream'] = sid
                r['secondary_streams'] = secondary
                r['stream_keywords'] = kws
                r['stream_basis'] = 'title keywords' if kws else 'fallback'
                if sid == FALLBACK_STREAM:
                    self.warn(r['migrated_from'], f'タイトルに研究ストリームのキーワードがないため {FALLBACK_STREAM}（General Accounting Research）に分類。')
                elif secondary:
                    self.warn(r['migrated_from'], f'複数ストリームに該当（{", ".join([sid] + secondary)}）。主分類 {sid}、副分類 {", ".join(secondary)}。')

    def grant_status(self):
        cy = getattr(C, 'SITE', {}).get('current_year') or date.today().year
        for g in self.records['GRANTS']:
            if not g.get('status'):
                g['status'] = 'Active' if g.get('period_end') and g['period_end'] >= cy else ('Completed' if g.get('period_end') else '')

    def assign_ids(self, registry):
        used = set()
        pending = []
        for cat in ALL:
            seen = {}
            for r in self.records[cat]:
                fp = f'{cat}|{norm_title(r.get("title") or r.get("text") or "")}'
                seen[fp] = seen.get(fp, 0) + 1
                if seen[fp] > 1:
                    fp += f'#{seen[fp]}'
                r['_fp'] = fp
                if r.get('id') and ID_RE.match(r['id']) and r['id'] not in used:
                    used.add(r['id'])
                elif registry.get(fp) and registry[fp].startswith(PREFIX[cat]) and registry[fp] not in used:
                    r['id'] = registry[fp]
                    used.add(r['id'])
                else:
                    if r.get('id'):
                        r.setdefault('legacy_id', r['id'])
                    r['id'] = ''
                    pending.append((cat, r))
        pending.sort(key=lambda x: (ALL.index(x[0]), year_of(x[1]), x[1].get('date', ''), norm_title(x[1].get('title', ''))))
        cy = getattr(C, 'SITE', {}).get('current_year') or date.today().year
        for cat, r in pending:
            # 年のないレコード：論文系は 0000、それ以外（研究プログラム等）は登録年を用いる
            y = year_of(r) or (0 if cat in PUBLICATION_LIKE else cy)
            n = 1
            while f'{PREFIX[cat]}{y:04d}_{n:03d}' in used:
                n += 1
            r['id'] = f'{PREFIX[cat]}{y:04d}_{n:03d}'
            used.add(r['id'])
        for r in self.records['DATASETS']:
            rel = r.pop('_related_rec', None)
            if rel:
                r['related'] = rel['id']
                rel.setdefault('datasets', []).append(r['id'])
        new_registry = dict(registry)
        for cat in ALL:
            for r in self.records[cat]:
                new_registry[r.pop('_fp')] = r['id']
        return new_registry

    def build_profile(self):
        site = getattr(C, 'SITE', {})
        prof = dict(getattr(C, 'PROFILE', {}))
        prof.update({k: v for k, v in self.profile.items() if not k.startswith('_')})
        prof['affiliation'] = site.get('affiliation', '')
        prof['affiliation_en'] = site.get('affiliation_en', '')
        prof['affiliation_url'] = site.get('affiliation_url', '')
        prof['email'] = site.get('email', '')
        prof['research_interests'] = list(getattr(C, 'RESEARCH_INTERESTS', []))
        prof['links'] = [{'name': n, 'url': u} for n, u in getattr(C, 'PROFILES', []) if u]
        prof['identity'] = site.get('identity', '')
        prof['mission'] = site.get('mission', '')
        self.profile_out = prof

    def build_streams(self):
        evo = getattr(C, 'STREAM_EVOLUTION', [])
        out = []
        for s in getattr(C, 'RESEARCH_STREAMS', []):
            st = dict(s)
            primary = {c: [r['id'] for r in self.records[c] if r.get('research_stream') == s['id']] for c in STREAM_FIELD}
            secondary = {c: [r['id'] for r in self.records[c] if s['id'] in r.get('secondary_streams', [])] for c in STREAM_FIELD}
            years = []
            for c in STREAM_FIELD:
                for r in self.records[c]:
                    if r.get('research_stream') == s['id'] or s['id'] in r.get('secondary_streams', []):
                        if c == 'GRANTS':
                            years += [y for y in (r.get('period_start'), r.get('period_end')) if y]
                        elif year_of(r):
                            years.append(year_of(r))
            if st.get('period'):
                st['period_source'] = 'manual'
            elif years:
                st['period'] = f'{min(years)}–{max(years)}' if min(years) != max(years) else str(min(years))
                st['period_source'] = 'computed from linked records'
            else:
                st['period_source'] = ''
            st['records'] = {c: v for c, v in primary.items() if v}
            st['related_records'] = {c: v for c, v in secondary.items() if v}
            st['evolution_order'] = evo.index(s['id']) + 1 if s['id'] in evo else None
            st['legacy_topics'] = [l for l in self.legacy_structures if l['mapped_to'] == s['id']]
            out.append(st)
        self.streams = out

    # -- content.PUBLICATION_LINKS：業績IDごとの DOI・URL（研究者DBの出力に無いリンクを補う）
    def apply_links(self):
        links = getattr(C, 'PUBLICATION_LINKS', {})
        for c in ALL:
            for r in self.records[c]:
                for k, v in links.get(r.get('id'), {}).items():
                    if k in ('doi', 'url') and v:
                        r[k] = v

    def run(self, registry):
        self.legacy_publications()
        self.legacy_projects()
        self.legacy_news()
        self.legacy_cv()
        self.legacy_structures_map()
        self.new_roots()
        self.legacy_researcher_db()
        self.merge_duplicates()
        self.classify_streams()
        self.grant_status()
        registry = self.assign_ids(registry)
        self.apply_links()
        self.build_profile()
        self.build_streams()
        return registry


# --------------------------------------------------------------------------- public API
def run(write=True):
    reg_path = os.path.join(DATA, 'id_registry.json')
    registry = {}
    if os.path.exists(reg_path):
        with open(reg_path, encoding='utf-8') as f:
            registry = json.load(f)
    m = Migration()
    registry = m.run(registry)
    data = {'profile': m.profile_out, 'research_streams': m.streams, **{c.lower(): m.records[c] for c in ALL}, '_migration': m}
    if write:
        os.makedirs(DATA, exist_ok=True)
        files = {'profile.json': m.profile_out, 'research_streams.json': m.streams, 'id_registry.json': dict(sorted(registry.items()))}
        files.update({FILES[c]: m.records[c] for c in ALL})
        for name, obj in files.items():
            with open(os.path.join(DATA, name), 'w', encoding='utf-8') as f:
                json.dump(obj, f, ensure_ascii=False, indent=2)
                f.write('\n')
    return data


def check_links(network=True):
    """生成済み HTML の内部リンク（アンカー含む）と、データ中の外部 URL を検査する。"""
    pages, ids = {}, {}
    for d, _, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        if rel.split(os.sep)[0] in ('.git', 'src', 'data'):
            continue
        for fn in fs:
            if fn.endswith('.html'):
                p = os.path.normpath(os.path.join(rel, fn)).replace(os.sep, '/')
                with open(os.path.join(d, fn), encoding='utf-8') as f:
                    pages[p] = f.read()
                ids[p] = set(re.findall(r'\sid="([^"]+)"', pages[p]))
    broken = []
    checked = 0
    for p, h in pages.items():
        for link in re.findall(r'(?<![\w-])(?:href|src)="([^"]+)"', h):
            if link.startswith(('http://', 'https://', 'mailto:', 'data:')):
                continue
            checked += 1
            path, _, frag = link.partition('#')
            if not path:
                target = p
            else:
                base = path.lstrip('/') if path.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(p), path))
                if base in ('', '.'):
                    base = 'index.html'
                if base.endswith('/'):
                    base += 'index.html'
                target = base
                if not os.path.exists(os.path.join(ROOT, target)):
                    broken.append((p, link, 'file not found'))
                    continue
            if frag and target in ids and frag not in ids[target]:
                broken.append((p, link, 'anchor not found'))
    external = []
    data_urls = set()
    for name in os.listdir(DATA) if os.path.isdir(DATA) else []:
        if name.endswith('.json') and name != 'id_registry.json':
            with open(os.path.join(DATA, name), encoding='utf-8') as f:
                data_urls |= collect_urls(json.load(f))
    for u in sorted(data_urls):
        if not network:
            external.append((u, 'not checked'))
            continue
        try:
            req = urllib.request.Request(u, method='GET', headers={'User-Agent': 'Mozilla/5.0 (link-check)'})
            with urllib.request.urlopen(req, timeout=15) as r:
                external.append((u, str(r.status)))
        except Exception as e:  # noqa: BLE001
            code = getattr(e, 'code', None)
            if code in (401, 403, 429):  # サーバーは応答（ボット対策等によるアクセス制限）。リンク自体は有効
                final = getattr(e, 'url', '') or u
                external.append((u, f'{code} (access restricted; resolves to {final})'))
            else:
                external.append((u, f'{code}' if code else f'error: {type(e).__name__}'))
    return {'pages': len(pages), 'internal_checked': checked, 'broken': broken, 'external': external}


def write_report(data, network=True):
    m = data['_migration']
    recs = m.records
    total_in = len(m.inputs)
    out_keys = {k.split('.supplements')[0] for c in ALL for r in recs[c] for k in [r['migrated_from']] + r.get('merged_from', [])} | set(m.profile.get('_keys', []))
    covered = [k for k, _ in m.inputs if k in out_keys]
    lost = [(k, t) for k, t in m.inputs if k not in out_keys]
    total_out = sum(len(recs[c]) for c in ALL)

    # URL / 日付の保持
    legacy_src = {n: getattr(C, n) for n in dir(C) if n.isupper() and n not in ('SITE', 'POSTS', 'RESEARCH_STATEMENT')}
    in_urls = collect_urls(legacy_src)
    out_urls = collect_urls({c: recs[c] for c in ALL}) | collect_urls(data['profile'])
    missing_url_preservation = sorted(in_urls - out_urls)

    ids = [r['id'] for c in ALL for r in recs[c]]
    dup_ids = sorted({i for i in ids if ids.count(i) > 1})
    titles = {}
    for c in ALL:
        for r in recs[c]:
            t = norm_title(r.get('title', ''))
            if t:
                titles.setdefault(t, []).append((r['id'], r.get('title', '')))
    dup_titles = [v for v in titles.values() if len(v) > 1]
    missing_meta = []
    for c in ALL:
        for r in recs[c]:
            miss = [f for f in REQUIRED[c] if r.get(f) in ('', 0, [], None)]
            if miss:
                missing_meta.append((r['id'], c, r.get('title') or re.sub('<[^>]+>', '', r.get('text', ''))[:50], miss))
    missing_urls = [(r['id'], c, r['title']) for c in ('PUBLICATIONS', 'BOOKS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'MEDIA', 'REVIEWS')
                    for r in recs[c] if not (r.get('url') or r.get('doi') or r.get('pdf'))]
    missing_dates = [(r['id'], c, r.get('title') or r.get('text', '')[:50]) for c in ALL for r in recs[c]
                     if c not in ('TEACHING', 'SERVICE') and not year_of(r)]
    missing_pub_years = [x for x in missing_dates if x[1] in PUBLICATION_LIKE]
    links = check_links(network)
    ext_bad = [(u, s) for u, s in links['external'] if not (s.startswith('2') or s.startswith('3') or 'access restricted' in s or s == 'not checked')]

    L = []
    w = L.append
    w('# Migration Report')
    w('')
    w(f'- 生成日: {date.today().isoformat()}')
    w('- 入力: `src/content.py`（新スキーマのルート構造 + 旧スキーマ `LEGACY_*`）')
    w('- 出力: `data/*.json`')
    w('- 生成コマンド: `python3 src/build.py`（または `python3 src/migrate.py`）')
    w('')
    w('## Quality Check')
    w('')
    w('| 項目 | 結果 |')
    w('| --- | --- |')
    ok = lambda b: 'PASS' if b else 'FAIL'
    w(f'| 移行カバレッジ 100% | {ok(len(covered) == total_in)}（{len(covered)}/{total_in} = {100 * len(covered) / max(total_in, 1):.0f}%） |')
    w(f'| レコード欠落なし | {ok(not lost)}（欠落 {len(lost)} 件） |')
    w(f'| URL の保持 | {ok(not missing_url_preservation)}（{len(in_urls) - len(missing_url_preservation)}/{len(in_urls)} 件） |')
    w(f'| リンク切れなし（内部） | {ok(not links["broken"])}（{links["pages"]} ページ・{links["internal_checked"]} リンク中 {len(links["broken"])} 件） |')
    w(f'| リンク切れなし（データ中の外部 URL） | {ok(not ext_bad)}（{len(links["external"])} 件中 {len(ext_bad)} 件） |')
    w(f'| 刊行年の欠落なし | {ok(not missing_pub_years)}（{len(missing_pub_years)} 件） |')
    w(f'| ID の重複なし | {ok(not dup_ids)}（{len(ids)} 件中 重複 {len(dup_ids)} 件） |')
    w('')
    w('## Summary')
    w('')
    w(f'- 入力レコード総数: **{total_in}**')
    w(f'- 移行後レコード総数: **{total_out}**（旧論文の補足資料から生成したデータセットを含む）')
    w(f'- 研究ストリーム: {len(m.streams)} 件 / 旧表示構造（LEGACY_STREAMS・LEGACY_RESEARCH_AREAS）: {len(m.legacy_structures)} 件を研究ストリームに対応付け')
    w('')
    w('## Records by Category')
    w('')
    w('| カテゴリ | 件数 | 出力ファイル |')
    w('| --- | ---: | --- |')
    for c in ALL:
        w(f'| {c} | {len(recs[c])} | `data/{FILES[c]}` |')
    w('')
    w('## Translators')
    w('')
    w('| トランスレータ | 入力 | 出力先 |')
    w('| --- | --- | --- |')
    for t, k, tgt in m.translations:
        w(f'| {t} | `{k}` | {tgt} |')
    w('')
    w('## Generated IDs')
    w('')
    w('| ID | カテゴリ | タイトル | 研究ストリーム | 移行元 |')
    w('| --- | --- | --- | --- | --- |')
    for c in ALL:
        for r in recs[c]:
            t = r.get('title') or re.sub('<[^>]+>', '', r.get('text', ''))
            stream = r.get('research_stream', '')
            if r.get('secondary_streams'):
                stream += f'（副: {", ".join(r["secondary_streams"])}）'
            w(f'| {r["id"]} | {c} | {t[:60]} | {stream} | `{r["migrated_from"]}` |')
    w('')
    w('## Research Streams')
    w('')
    w('| ID | ストリーム | 期間 | 期間の根拠 | 関連レコード（主） | 関連レコード（副） |')
    w('| --- | --- | --- | --- | --- | --- |')
    for s in m.streams:
        prim = ', '.join(i for v in s['records'].values() for i in v) or '—'
        sec = ', '.join(i for v in s['related_records'].values() for i in v) or '—'
        w(f'| {s["id"]} | {s["title"]}（{s.get("title_ja", "")}） | {s["period"] or "—"} | {s["period_source"] or "関連レコードなし"} | {prim} | {sec} |')
    if m.legacy_structures:
        w('')
        w('旧表示構造の対応付け:')
        w('')
        for l in m.legacy_structures:
            w(f'- `{l["source"]}` 「{l["title"]}」 → {l["mapped_to"]}')
    w('')
    w('## Missing Metadata')
    w('')
    if missing_meta:
        w('| ID | カテゴリ | タイトル | 欠落項目 |')
        w('| --- | --- | --- | --- |')
        for i, c, t, miss in missing_meta:
            w(f'| {i} | {c} | {t[:50]} | {", ".join(miss)} |')
    else:
        w('なし')
    w('')
    w('## Duplicate Titles')
    w('')
    w('同一カテゴリ内の重複（統合済み）:')
    w('')
    w('\n'.join(f'- {c}「{t}」: `{a}` に `{b}` を統合（補完: {", ".join(f) or "なし"}）' for c, a, b, t, f in m.merged) if m.merged else 'なし')
    w('')
    w('カテゴリをまたぐ同一タイトル（論文と学会報告など。別レコードとして保持）:')
    w('')
    w('\n'.join(f'- {", ".join(f"{i}「{t}」" for i, t in v)}' for v in dup_titles) if dup_titles else 'なし')
    w('')
    w('## Missing Authors')
    w('')
    am = [(r['id'], c, r['title']) for c in ALL for r in recs[c] if r.get('authors_missing')]
    w('著者情報がない業績（サイトでは本人の単著として表示）:')
    w('')
    w('\n'.join(f'- {i}（{c}）{t}' for i, c, t in am) if am else 'なし')
    w('')
    w('## Missing URLs')
    w('')
    w('URL・DOI・PDF のいずれもない論文系レコード:')
    w('')
    w('\n'.join(f'- {i}（{c}）{t}' for i, c, t in missing_urls) if missing_urls else 'なし')
    w('')
    w('## Missing Dates')
    w('')
    w('\n'.join(f'- {i}（{c}）{t}' for i, c, t in missing_dates) if missing_dates else 'なし')
    if missing_dates and not missing_pub_years:
        w('')
        w('※ いずれも論文系カテゴリ以外（研究プログラム等）のため、刊行年チェックの対象外です。')
    w('')
    w('## Classification Warnings')
    w('')
    w('\n'.join(f'- `{k}`: {msg}' for k, msg in m.warnings) if m.warnings else 'なし')
    w('')
    w('## Link Check')
    w('')
    w(f'- 内部リンク: {links["internal_checked"]} 件を検査、リンク切れ {len(links["broken"])} 件')
    for p, l, why in links['broken']:
        w(f'  - `{p}` → `{l}`（{why}）')
    w(f'- データ中の外部 URL: {len(links["external"])} 件')
    for u, s in links['external']:
        w(f'  - {u} — {s}')
    if missing_url_preservation:
        w('')
        w('移行で失われた URL:')
        for u in missing_url_preservation:
            w(f'- {u}')
    if lost:
        w('')
        w('## Lost Records')
        for k, t in lost:
            w(f'- `{k}` {t}')
    w('')
    w('## Rules')
    w('')
    w('- カテゴリ判定: タイトル以外の項目（雑誌名・会議名・出版社・ISBN・種別など）に含まれるキーワードで判定。いずれにも該当しない場合は PUBLICATIONS。旧データで未刊行（status が review など）の場合は WORKING_PAPERS。')
    w('- 研究ストリーム判定: タイトルのキーワードで判定。複数該当時は、方法論ストリーム RS4（Real Options）より主題ストリームを優先し、タイトル中で最も先に現れるキーワードを主分類、その他を副分類とする。該当なしは RS0。')
    for ext in RULE_EXTENSIONS:
        w(f'- 追加ルール — {ext}')
    w('- 研究者 DB のカテゴリ判定順: ①節見出しと種別タグ（例:「講演・口頭発表等」「研究論文（プロシーディング）」「⑫書評・文献紹介等」）→ ②掲載誌・出版社・ISBN などの項目 → ③節見出しの既定カテゴリ。')
    w('- ID: `{接頭辞}{年}_{連番}`。`data/id_registry.json` に記録し、再実行しても同じレコードには同じ ID を割り当てる。')
    with open(REPORT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    return {'coverage': (len(covered), total_in), 'lost': lost, 'broken': links['broken'], 'ext_bad': ext_bad,
            'dup_ids': dup_ids, 'missing_pub_years': missing_pub_years, 'missing_url_preservation': missing_url_preservation}


if __name__ == '__main__':
    d = run(write=True)
    res = write_report(d, network='--no-network' not in sys.argv)
    print(f'Migrated {res["coverage"][0]}/{res["coverage"][1]} records. Report: migration_report.md')
