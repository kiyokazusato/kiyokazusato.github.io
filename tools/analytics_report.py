#!/usr/bin/env python3
"""GoatCounter の計測データを取得し、CSV と Markdown のレポートを作る。

使い方（標準ライブラリのみ。追加インストール不要）:

    export GOATCOUNTER_TOKEN=xxxxxxxx      # GoatCounter の API トークン（Read statistics 権限）
    python3 tools/analytics_report.py --code kiyokazusato            # 直近30日
    python3 tools/analytics_report.py --code kiyokazusato --days 90
    python3 tools/analytics_report.py --code kiyokazusato --start 2026-12-01 --end 2026-12-31

出力（analytics/ は .gitignore 済みで公開されない）:
    analytics/report_<開始>_<終了>.md   集計レポート
    analytics/<開始>_<終了>/*.csv       期間の集計表（日次・ページ別・イベント別・参照元・国）
    analytics/history/daily_pages.csv   日次×ページの累積記録（実行のたびに追記・更新）
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'analytics'

# ページの分類（先頭一致。上から順に判定）
SECTIONS = [
    ('/blog/column', '学術コラム'),
    ('/blog/case', 'ナラティブケース'),
    ('/blog/', 'Research Notes（その他）'),
    ('/working-papers', 'Working Papers'),
    ('/publications', 'Publications'),
    ('/research', 'Research'),
    ('/projects', 'Projects'),
    ('/teaching', 'Teaching'),
    ('/cv', 'CV'),
    ('/contact', 'Contact'),
    ('/profile', 'CV'),
    ('/404', '404'),
]

EVENT_TYPES = {
    'download': 'ダウンロード',
    'outbound': '外部リンク',
    'cite-bib': 'BibTeX 取得',
    'cite-ris': 'RIS 取得',
    'copy-apa': 'APA コピー',
    'abstract': 'Abstract 展開',
}


def section_of(path):
    p = path.split('?')[0].split('#')[0]
    if p in ('', '/', '/index.html'):
        return 'Home'
    for prefix, name in SECTIONS:
        if p.startswith(prefix):
            return name
    return 'その他'


def event_type(path):
    head = path.lstrip('/').split('/', 1)[0]
    return EVENT_TYPES.get(head, 'その他イベント')


def day_count(st):
    """HitListStat から日次の件数を得る（daily が無ければ hourly の合計）。"""
    if st.get('daily'):
        return int(st['daily'])
    return int(sum(st.get('hourly') or []))


class Client:
    def __init__(self, base, token):
        self.base = base.rstrip('/')
        self.token = token

    def get(self, endpoint, **params):
        q = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None}, doseq=True)
        url = f'{self.base}/api/v0/{endpoint}' + (f'?{q}' if q else '')
        req = urllib.request.Request(url, headers={
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json',
        })
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8', 'replace')[:300]
            sys.exit(f'API エラー {e.code}（{endpoint}）：{body}')
        except urllib.error.URLError as e:
            sys.exit(f'GoatCounter に接続できません（{url}）：{e.reason}')


def fetch_hits(c, start, end):
    hits, seen = [], []
    while True:
        data = c.get('stats/hits', start=start, end=end, limit=100, daily='true',
                     exclude_paths=','.join(map(str, seen)) if seen else None)
        batch = data.get('hits') or []
        hits.extend(batch)
        seen.extend(h.get('path_id') for h in batch if h.get('path_id') is not None)
        if not data.get('more') or not batch:
            return hits


def fetch_list(c, page, start, end, maxn=100):
    data = c.get(f'stats/{page}', start=start, end=end, limit=maxn)
    return data.get('stats') or data.get('refs') or []


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def update_history(rows):
    """日次×ページの記録を累積ファイルへマージする（同じ日・同じパスは最新値で上書き）。"""
    hist = OUT / 'history' / 'daily_pages.csv'
    store = {}
    if hist.exists():
        with open(hist, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                store[(r['day'], r['path'])] = r
    for day, path, title, kind, n in rows:
        store[(day, path)] = {'day': day, 'path': path, 'title': title, 'kind': kind, 'count': n}
    keys = sorted(store)
    write_csv(hist, ['day', 'path', 'title', 'kind', 'count'],
              [[store[k][f] for f in ('day', 'path', 'title', 'kind', 'count')] for k in keys])
    return hist, len(keys)


def md_table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '|' + '|'.join([' --- '] * len(header)) + '|']
    out += ['| ' + ' | '.join(str(x).replace('|', '\\|') for x in r) + ' |' for r in rows]
    return '\n'.join(out)


def pct(a, b):
    return f'{100 * a / b:.1f}%' if b else '-'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--code', default=os.environ.get('GOATCOUNTER_CODE'), help='GoatCounter のコード（xxx.goatcounter.com の xxx）')
    ap.add_argument('--days', type=int, default=30, help='直近何日分を集計するか（既定 30）')
    ap.add_argument('--start', help='開始日 YYYY-MM-DD')
    ap.add_argument('--end', help='終了日 YYYY-MM-DD（この日を含む）')
    ap.add_argument('--base-url', help=argparse.SUPPRESS)  # テスト用
    a = ap.parse_args()

    token = os.environ.get('GOATCOUNTER_TOKEN')
    if not token:
        sys.exit('環境変数 GOATCOUNTER_TOKEN に API トークンを設定してください。')
    if not a.code and not a.base_url:
        sys.exit('--code（または環境変数 GOATCOUNTER_CODE）を指定してください。')

    today = dt.date.today()
    end = dt.date.fromisoformat(a.end) if a.end else today
    start = dt.date.fromisoformat(a.start) if a.start else end - dt.timedelta(days=a.days - 1)
    s_iso, e_iso = f'{start}T00:00:00Z', f'{end}T23:59:59Z'

    c = Client(a.base_url or f'https://{a.code}.goatcounter.com', token)
    total = c.get('stats/total', start=s_iso, end=e_iso)
    hits = fetch_hits(c, s_iso, e_iso)
    refs = fetch_list(c, 'toprefs', s_iso, e_iso)
    locs = fetch_list(c, 'locations', s_iso, e_iso)

    # ---- 集計 ----
    daily = [(st['day'], day_count(st)) for st in total.get('stats') or []]
    pages = [h for h in hits if not h.get('event')]
    events = [h for h in hits if h.get('event')]
    pv = sum(int(h.get('count') or 0) for h in pages)
    ev = sum(int(h.get('count') or 0) for h in events)
    by_sec, by_ev = defaultdict(int), defaultdict(int)
    for h in pages:
        by_sec[section_of(h['path'])] += int(h.get('count') or 0)
    for h in events:
        by_ev[event_type(h['path'])] += int(h.get('count') or 0)

    weekly = defaultdict(int)
    for d, n in daily:
        y, w, _ = dt.date.fromisoformat(d).isocalendar()
        weekly[f'{y}-W{w:02d}'] += n
    busiest = max(daily, key=lambda x: x[1]) if daily else ('-', 0)

    hist_rows = []
    for h in hits:
        kind = 'event' if h.get('event') else 'page'
        for st in h.get('stats') or []:
            n = day_count(st)
            if n:
                hist_rows.append((st['day'], h['path'], h.get('title') or '', kind, n))

    # ---- 出力 ----
    tag = f'{start:%Y%m%d}_{end:%Y%m%d}'
    d = OUT / tag
    write_csv(d / 'daily_total.csv', ['day', 'pageviews'], daily)
    write_csv(d / 'pages.csv', ['path', 'title', 'section', 'count'],
              sorted(([h['path'], h.get('title') or '', section_of(h['path']), h.get('count') or 0] for h in pages),
                     key=lambda r: -int(r[3])))
    write_csv(d / 'events.csv', ['path', 'title', 'type', 'count'],
              sorted(([h['path'], h.get('title') or '', event_type(h['path']), h.get('count') or 0] for h in events),
                     key=lambda r: -int(r[3])))
    write_csv(d / 'referrers.csv', ['referrer', 'count'], [[r.get('name') or '(direct)', r.get('count')] for r in refs])
    write_csv(d / 'locations.csv', ['location', 'count'], [[r.get('name') or '(unknown)', r.get('count')] for r in locs])
    hist, nhist = update_history(hist_rows)

    top = sorted(pages, key=lambda h: -int(h.get('count') or 0))[:20]
    topev = sorted(events, key=lambda h: -int(h.get('count') or 0))[:20]
    ndays = (end - start).days + 1
    md = [
        f'# アクセス解析レポート（{start} 〜 {end}、{ndays}日間）',
        '',
        f'- 閲覧数（ページビュー）：**{pv:,}**（1日平均 {pv / ndays:.1f}）',
        f'- 総数（API の total）：{int(total.get("total") or 0):,}　うちイベント {int(total.get("total_events") or 0):,}',
        f'- 操作イベント（ダウンロード・外部リンク・引用取得など）：**{ev:,}**',
        f'- 最多の日：{busiest[0]}（{busiest[1]:,}）',
        f'- 作成日時：{dt.datetime.now():%Y-%m-%d %H:%M}',
        '',
        '## 週別の推移',
        md_table(['週', '閲覧数'], sorted(weekly.items())),
        '',
        '## セクション別',
        md_table(['セクション', '閲覧数', '構成比'],
                 [[k, f'{v:,}', pct(v, pv)] for k, v in sorted(by_sec.items(), key=lambda x: -x[1])]),
        '',
        '## よく読まれたページ（上位20）',
        md_table(['#', 'ページ', 'タイトル', '閲覧数'],
                 [[i + 1, h['path'], (h.get('title') or '')[:50], f'{int(h.get("count") or 0):,}'] for i, h in enumerate(top)]),
        '',
        '## 操作イベント',
        md_table(['種類', '件数'], [[k, f'{v:,}'] for k, v in sorted(by_ev.items(), key=lambda x: -x[1])]) if by_ev else '（なし）',
        '',
        md_table(['#', 'イベント', '件数'],
                 [[i + 1, h['path'], f'{int(h.get("count") or 0):,}'] for i, h in enumerate(topev)]) if topev else '',
        '',
        '## 参照元（上位）',
        md_table(['参照元', '件数'], [[r.get('name') or '(direct)', r.get('count')] for r in refs[:20]]) if refs else '（なし）',
        '',
        '## 国・地域（上位）',
        md_table(['国・地域', '件数'], [[r.get('name') or '(unknown)', r.get('count')] for r in locs[:15]]) if locs else '（なし）',
        '',
        f'CSV：`analytics/{tag}/`　累積記録：`analytics/history/daily_pages.csv`（{nhist:,} 行）',
        '',
    ]
    rep = OUT / f'report_{tag}.md'
    rep.write_text('\n'.join(md), encoding='utf-8')
    print(f'レポート：{rep.relative_to(ROOT)}')
    print(f'閲覧数 {pv:,}／イベント {ev:,}／ページ数 {len(pages)}／累積記録 {nhist:,} 行')


if __name__ == '__main__':
    main()
