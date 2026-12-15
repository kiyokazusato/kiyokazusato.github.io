#!/usr/bin/env python3
"""静的サイト生成スクリプト。使い方: python3 src/build.py"""
import html
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re

import migrate
import content as _content
from content import POSTS as _ALL_POSTS, MEMBERSHIPS, TEACHING_ADMIN, TEACHING_AWARDS, TEACHING_MATERIALS, TEACHING_PRACTICE, POSTS, SERIES, RESEARCH_QUESTIONS, RESEARCH_STATEMENT, SITE, STAGES, STATUS_LABEL, STATUS_STAGE, STREAM_EVOLUTION

# 予約掲載：date が今日（日本時間）より後の記事は公開しない。--preview を付けると予約記事も含めて生成する（確認用、コミットしないこと）。
_TODAY_JST = datetime.now(timezone(timedelta(hours=9))).strftime('%Y-%m-%d')
POSTS = [p for p in _ALL_POSTS if '--preview' in sys.argv or p['date'] <= _TODAY_JST]
COMPANIONS = [c for c in getattr(_content, 'COMPANIONS', []) if '--preview' in sys.argv or c['date'] <= _TODAY_JST]

DATA = migrate.run(write=True)
PROFILE = DATA['profile']
STREAMS = DATA['research_streams']
R = {c: DATA[c.lower()] for c in migrate.ALL}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = SITE['base_url']
NAME, NAME_EN = PROFILE['name_ja'], PROFILE['name_en']
FIELDS = PROFILE.get('research_interests', [])
E = html.escape
CUR = ' aria-current="page"'

NAV = [('home', '/', 'Home'), ('research', '/research.html', 'Research'),
       ('publications', '/publications.html', 'Publications'), ('working-papers', '/working-papers.html', 'Working Papers'),
       ('projects', '/projects.html', 'Projects'), ('teaching', '/teaching.html', 'Teaching'),
       ('blog', '/blog/', 'Notes'), ('cv', '/cv.html', 'CV'), ('contact', '/contact.html', 'Contact')]
NAV_JA = {'home': 'ホーム', 'research': '研究', 'publications': '論文', 'working-papers': 'ワーキングペーパー',
          'projects': 'プロジェクト', 'teaching': '教育', 'blog': 'ブログ', 'cv': 'CV', 'contact': 'お問い合わせ'}
STREAM_BY_ID = {s['id']: s for s in STREAMS}
LINKS = [(l['name'], l['url']) for l in PROFILE.get('links', [])]

MOON = '<svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SUN = '<svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'


def ja_date(d):
    p = [int(x) for x in d.split('-')]
    return f'{p[0]}年{p[1]}月{p[2]}日' if len(p) == 3 else f'{p[0]}年{p[1]}月'


def dot_date(d):
    return d.replace('-', '.')


# ---------------------------------------------------------------- layout
def ld_script(obj):
    return '\n  <script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def head(title, desc, path, lds=(), og_type='website', robots='index, follow'):
    url = BASE + path
    full = title if title.startswith(NAME) else f'{title} | {NAME}（{NAME_EN}）'
    lds_html = ''.join(ld_script(o) for o in lds)
    return f'''<!DOCTYPE html>
<html lang="ja" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(full)}</title>
  <meta name="description" content="{E(desc)}">
  <meta name="author" content="{NAME}（{NAME_EN}）">
  <meta name="robots" content="{robots}">
  <meta name="google-site-verification" content="JE9LcCgO0HDv1C4Ue33xQShNCeOCR3ClZF7HazIJD5Q">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#FFFFFF">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="{NAME}（{NAME_EN}）">
  <meta property="og:locale" content="ja_JP">
  <meta property="og:title" content="{E(full)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/assets/img/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{E(full)}">
  <meta name="twitter:description" content="{E(desc)}">
  <meta name="twitter:image" content="{BASE}/assets/img/og-image.png">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <link rel="alternate" type="application/rss+xml" title="{NAME} Research Notes" href="{BASE}/blog/feed.xml">
  <script>(function(){{var d=document.documentElement;d.classList.add('js');try{{var t=localStorage.getItem('theme');if(t)d.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400&family=Noto+Serif+JP:wght@500;600&family=Noto+Sans+JP:wght@400;500;600&display=swap">
  <link rel="stylesheet" href="/assets/css/style.css">
  <script src="/assets/js/main.js" defer></script>
  <script src="/assets/js/analytics.js" defer></script>{lds_html}
</head>
'''


def header(active):
    items = '\n'.join(f'        <li><a href="{h}"{CUR if k == active else ""}>{l}</a></li>' for k, h, l in NAV)
    return f'''<body>
<a class="skip-link" href="#main">本文へスキップ</a>
<div class="topbar">
  <div class="container">
    <a href="{SITE['affiliation_url']}" rel="noopener">{SITE['affiliation']} ｜ {SITE['affiliation_en']}</a>
    <span class="tb-right">{SITE['tagline']}</span>
  </div>
</div>
<header class="site-header">
  <nav class="container nav" aria-label="メインナビゲーション">
    <a class="brand" href="/">
      <span class="brand-name">{NAME}</span>
      <span class="brand-sub">{NAME_EN}</span>
    </a>
    <ul class="nav-links" id="nav-links">
{items}
    </ul>
    <div class="nav-actions">
      <button class="icon-btn theme-toggle" type="button" aria-label="ダークモードに切り替え" aria-pressed="false">{MOON}{SUN}</button>
      <button class="icon-btn menu-toggle" type="button" aria-label="メニューを開く" aria-controls="nav-links" aria-expanded="false">{MENU}</button>
    </div>
  </nav>
</header>
'''


def footer():
    nav1 = ''.join(f'<li><a href="{h}">{l}</a></li>' for k, h, l in NAV[:5])
    nav2 = ''.join(f'<li><a href="{h}">{l}</a></li>' for k, h, l in NAV[5:])
    prof = ''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in LINKS)
    prof += '<li><a href="/blog/feed.xml">RSS</a></li>'
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <p class="footer-name">{NAME} <span class="muted" style="font-size:.85rem">{NAME_EN}</span></p>
        <p style="margin:0">{SITE['affiliation']}<br><a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
      </div>
      <nav aria-label="フッターナビゲーション">
        <h2>Site</h2>
        <ul>{nav1}{nav2}</ul>
      </nav>
      <div>
        <h2>Profiles</h2>
        <ul>{prof}</ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; {SITE['updated'][:4]} {NAME}（{NAME_EN}）</span>
      <span>最終更新：{ja_date(SITE['updated'])}</span>
    </div>
  </div>
</footer>
</body>
</html>
'''


def page_header(eyebrow, title, lead='', crumbs=None):
    bc = ''
    if crumbs:
        lis = ''.join(f'<li><a href="{p}">{n}</a></li>' for n, p in crumbs[:-1]) + f'<li aria-current="page">{crumbs[-1][0]}</li>'
        bc = f'\n      <nav class="breadcrumb" aria-label="パンくずリスト"><ol>{lis}</ol></nav>'
    lead_html = f'\n      <p class="lead">{lead}</p>' if lead else ''
    return f'''  <header class="page-header">
    <div class="container">{bc}
      <p class="eyebrow">{eyebrow}</p>
      <h1>{title}</h1>{lead_html}
    </div>
  </header>
'''


def section(sid, eyebrow, title, body, lede='', alt=False, reveal=True):
    lede_html = f'<p class="lede">{lede}</p>' if lede else ''
    cls = 'section' + (' alt' if alt else '') + (' reveal' if reveal else '')
    return f'''  <section class="{cls}" aria-labelledby="{sid}">
    <div class="container section-head">
      <div>
        <p class="eyebrow">{eyebrow}</p>
        <h2 id="{sid}">{title}</h2>
        {lede_html}
      </div>
      <div class="section-body">
{body}
      </div>
    </div>
  </section>
'''


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}


def page(name, html_str):
    path = os.path.join(ROOT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html_str)


PERSON = {
    "@context": "https://schema.org", "@type": "Person", "@id": BASE + "/#person",
    "name": NAME, "alternateName": [NAME_EN, "佐藤清和", "サトウ キヨカズ", "Sato Kiyokazu", "K. Sato"],
    "familyName": [{"@value": "佐藤", "@language": "ja"}, {"@value": "Sato", "@language": "en"}],
    "givenName": [{"@value": "清和", "@language": "ja"}, {"@value": "Kiyokazu", "@language": "en"}],
    "identifier": {"@type": "PropertyValue", "propertyID": "KAKEN Researcher Number", "value": "40258819"},
    "url": BASE + "/", "email": "mailto:" + SITE['email'],
    "jobTitle": PROFILE.get('position') or "Faculty", "description": SITE['mission'],
    "affiliation": {"@type": "CollegeOrUniversity", "name": SITE['affiliation'], "alternateName": SITE['affiliation_en'], "url": SITE['affiliation_url']},
    "knowsAbout": PROFILE.get('specializations', []) + PROFILE.get('keywords', []) + FIELDS + [s['title'] for s in STREAMS if s['id'] != 'RS0'],
    "sameAs": [u for _, u in LINKS],
}
AUTHOR_REF = {"@type": "Person", "@id": BASE + "/#person", "name": NAME}


# ---------------------------------------------------------------- figures
def agenda_svg():
    import math
    cx, cy, R = 400, 262, 215
    nodes = [('キャパシティ制約', 'Capacity Constraints'), ('設備投資のタイミング', 'Investment Timing'),
             ('人的資本投資', 'Human Capital Investment'), ('管理会計システム', 'Management Accounting Systems'),
             ('組織経済学', 'Organizational Economics')]
    pts = [(cx + R * math.cos(math.radians(-90 + 72 * i)), cy + R * math.sin(math.radians(-90 + 72 * i))) for i in range(5)]
    out = [f'<svg viewBox="0 0 800 510" role="img" aria-labelledby="agenda-t agenda-d" xmlns="http://www.w3.org/2000/svg">',
           '<title id="agenda-t">Research Agenda Map</title>',
           '<desc id="agenda-d">中心テーマ「制約下における経営意思決定」と、キャパシティ制約、設備投資のタイミング、人的資本投資、管理会計システム、組織経済学の5つの周辺テーマの関係を示す図。</desc>',
           f'<circle cx="{cx}" cy="{cy}" r="{R}" class="diagram-line" stroke-dasharray="2 5"/>']
    for x, y in pts:
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" class="diagram-line"/>')
    for i in range(5):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % 5]
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="diagram-line" stroke-opacity=".55"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="88" class="diagram-core"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" class="diagram-line diagram-accent"/>')
    out.append(f'<text x="{cx}" y="{cy - 6}" text-anchor="middle" font-size="17" class="diagram-core-text">制約下における</text>')
    out.append(f'<text x="{cx}" y="{cy + 18}" text-anchor="middle" font-size="17" class="diagram-core-text">経営意思決定</text>')
    w, h = 196, 62
    for i, ((ja, en), (x, y)) in enumerate(zip(nodes, pts)):
        out.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w}" height="{h}" class="diagram-node"/>')
        out.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="3" height="{h}" fill="var(--accent)"/>')
        out.append(f'<text x="{x - w / 2 + 16:.1f}" y="{y - 4:.1f}" font-size="14" class="diagram-title"><tspan class="diagram-num">{i + 1}</tspan>　{ja}</text>')
        out.append(f'<text x="{x - w / 2 + 16:.1f}" y="{y + 17:.1f}" font-size="11" class="diagram-small" font-style="italic">{en}</text>')
    out.append('</svg>')
    fallback = ''.join(f'<li>{i + 1}. {ja}<span>{en}</span></li>' for i, (ja, en) in enumerate(nodes))
    return f'''        <figure class="figure has-fallback">
          {''.join(out)}
          <div class="fig-list" aria-hidden="true"><p class="core">制約下における経営意思決定</p><ol>{fallback}</ol></div>
          <figcaption>図1　研究アジェンダ。中心テーマを軸に、5つの研究領域が相互に関連しながら資本予算理論の拡張を構成する。</figcaption>
        </figure>'''


# 研究テーマ → 研究ストリームの対応（ホームの Research Agenda Map 用。編集可）
AGENDA_THEMES = [
    ('キャパシティ制約', 'Capacity Constraints', ['RS9']),
    ('資本予算', 'Capital Budgeting', ['RS4', 'RS5']),
    ('人的資本投資', 'Human Capital Investment', ['RS7']),
    ('管理会計システム', 'Management Control Systems', ['RS1', 'RS3', 'RS6']),
    ('組織経済学', 'Organizational Economics', ['RS2', 'RS8']),
]
SHORT_JA = {'RS5': '残余利益モデル評価', 'RS8': '機関投資家エンゲージメント'}


def hero_map():
    import math
    W, H, cx, cy = 1200, 410, 600, 212
    rx, ry = 285, 118
    spread = {1: [0], 2: [-30, 30], 3: [-46, 0, 46]}
    o = [f'<svg class="agenda-map" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" role="group" aria-labelledby="hm-t hm-d" xmlns="http://www.w3.org/2000/svg">',
         '<title id="hm-t">Research Agenda Map</title>',
         '<desc id="hm-d">中心テーマ「制約下における経営意思決定」、5つの研究テーマ、9つの研究ストリームの関係を示すインタラクティブな図。各ノードは研究ページへのリンク。</desc>',
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="hm-ring"/>',
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + 175}" ry="{ry + 80}" class="hm-ring hm-ring-outer"/>']
    edges, nodes, fb = [], [], []
    for i, (ja, en, sids) in enumerate(AGENDA_THEMES):
        ang = math.radians(-90 + 72 * i)
        tx, ty = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        edges.append(f'<line x1="{cx}" y1="{cy}" x2="{tx:.1f}" y2="{ty:.1f}" class="hm-edge hm-edge-t" data-t="{i}"/>')
        base = math.atan2(ty - cy, tx - cx)
        sub = []
        for sid, off in zip(sids, spread[len(sids)]):
            a = base + math.radians(off)
            dist = 140 if off == 0 else 135
            sx = min(max(tx + dist * math.cos(a), 40), W - 40)
            sy = min(max(ty + dist * math.sin(a) * 0.5, 24), H - 24)
            st = STREAM_BY_ID.get(sid)
            if not st:
                continue
            edges.append(f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" class="hm-edge hm-edge-s" data-t="{i}"/>')
            label = SHORT_JA.get(sid, st['title_ja'])
            if sx < cx - 40:
                anc, dx = 'end', -12
            else:
                anc, dx = 'start', 12
            per = st['period'] or ''
            ttl = f"{sid} {st['title']} ({per or '期間未定'})"
            nodes.append(
                f'<a href="/research.html#{sid}" class="hm-node hm-stream" data-t="{i}"><title>{E(ttl)}</title>'
                f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="16" class="hm-hit"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="5.5" class="hm-dot"/>'
                f'<text x="{sx + dx:.1f}" y="{sy - 2:.1f}" text-anchor="{anc}" class="hm-lbl">{E(label)}</text>'
                f'<text x="{sx + dx:.1f}" y="{sy + 13:.1f}" text-anchor="{anc}" class="hm-sub"><tspan class="hm-id">{sid}</tspan>　{E(per)}</text></a>')
            sub.append(f'<li><a href="/research.html#{sid}">{E(st["title_ja"])}</a><span>{sid}　{E(per)}</span></li>')
        w, h = 188, 54
        nodes.append(
            f'<a href="/research.html#{sids[0]}" class="hm-node hm-theme" data-t="{i}"><title>{E(ja)} / {E(en)}</title>'
            f'<rect x="{tx - w / 2:.1f}" y="{ty - h / 2:.1f}" width="{w}" height="{h}" class="hm-box"/>'
            f'<rect x="{tx - w / 2:.1f}" y="{ty - h / 2:.1f}" width="3" height="{h}" class="hm-bar"/>'
            f'<text x="{tx - w / 2 + 16:.1f}" y="{ty - 3:.1f}" class="hm-theme-ja">{E(ja)}</text>'
            f'<text x="{tx - w / 2 + 16:.1f}" y="{ty + 16:.1f}" class="hm-theme-en">{E(en)}</text></a>')
        fb.append(f'<li class="fl-theme"><strong>{E(ja)}</strong><em>{E(en)}</em><ul>{"".join(sub)}</ul></li>')
    o += edges
    o.append(f'<circle cx="{cx}" cy="{cy}" r="78" class="hm-core"/><circle cx="{cx}" cy="{cy}" r="87" class="hm-core-ring"/>')
    o.append(f'<text x="{cx}" y="{cy - 20}" text-anchor="middle" class="hm-core-ja">制約下における</text>'
             f'<text x="{cx}" y="{cy + 1}" text-anchor="middle" class="hm-core-ja">経営意思決定</text>')
    o.append(f'<text x="{cx}" y="{cy + 21}" text-anchor="middle" class="hm-core-en">Managerial</text>'
             f'<text x="{cx}" y="{cy + 33}" text-anchor="middle" class="hm-core-en">Decision Making</text>'
             f'<text x="{cx}" y="{cy + 45}" text-anchor="middle" class="hm-core-en">Under Constraints</text>')
    o += nodes
    o.append('</svg>')
    return f'<div class="hero-map" id="research-agenda-map">{"".join(o)}<ol class="hm-fallback">{"".join(fb)}</ol></div>'


def model_svg():
    def box(x, y, w, h, t1, t2, strong=False):
        cls = 'diagram-core' if strong else 'diagram-node'
        tc = 'diagram-core-text' if strong else 'diagram-title'
        sc = 'diagram-core-text' if strong else 'diagram-small'
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="{cls}"/>'
                f'<text x="{x + w / 2}" y="{y + h / 2 - 3}" text-anchor="middle" font-size="15" class="{tc}">{t1}</text>'
                f'<text x="{x + w / 2}" y="{y + h / 2 + 17}" text-anchor="middle" font-size="11" class="{sc}" font-style="italic" opacity=".85">{t2}</text>')
    s = ['<svg viewBox="0 0 900 380" role="img" aria-labelledby="model-t model-d" xmlns="http://www.w3.org/2000/svg">',
         '<title id="model-t">概念モデル</title>',
         '<desc id="model-d">投資ラグ、キャパシティ制約、人的資本が資本予算・投資意思決定に影響し、それが企業価値と業績に結びつく。管理会計システムと組織設計がこの関係を調整する。</desc>',
         '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--ink-3)"/></marker></defs>']
    ys = [30, 125, 220]
    labels = [('投資ラグ', 'Time-to-Build'), ('キャパシティ制約', 'Capacity Constraints'), ('人的資本', 'Human Capital')]
    for y, (a, b) in zip(ys, labels):
        s.append(box(20, y, 210, 70, a, b))
        s.append(f'<path d="M230 {y + 35} C 280 {y + 35}, 290 160, 335 160" class="diagram-line" marker-end="url(#arr)"/>')
    s.append(box(340, 115, 230, 90, '資本予算・投資意思決定', 'Capital Budgeting Decisions', strong=True))
    s.append('<line x1="570" y1="160" x2="665" y2="160" class="diagram-line" marker-end="url(#arr)"/>')
    s.append(box(670, 115, 210, 90, '企業価値・業績', 'Firm Value & Performance'))
    s.append('<rect x="20" y="315" width="860" height="50" class="diagram-node" stroke-dasharray="3 3"/>')
    s.append('<text x="450" y="337" text-anchor="middle" font-size="14" class="diagram-title">管理会計システム・組織設計（調整要因）</text>')
    s.append('<text x="450" y="355" text-anchor="middle" font-size="11" class="diagram-small" font-style="italic">Management Accounting Systems &amp; Organizational Design</text>')
    s.append('<line x1="455" y1="313" x2="455" y2="210" class="diagram-line diagram-accent" stroke-dasharray="4 3" marker-end="url(#arr)"/>')
    s.append('</svg>')
    fb = ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in labels) + '<li>→ 資本予算・投資意思決定<span>Capital Budgeting Decisions</span></li><li>→ 企業価値・業績<span>Firm Value &amp; Performance</span></li><li>調整要因：管理会計システム・組織設計<span>Management Accounting Systems &amp; Organizational Design</span></li>'
    return f'''        <figure class="figure has-fallback">
          {''.join(s)}
          <div class="fig-list" aria-hidden="true"><ol>{fb}</ol></div>
          <figcaption>図2　概念モデル。投資ラグ・キャパシティ制約・人的資本は資本予算の意思決定を通じて企業価値に影響し、管理会計システムと組織設計がその関係を調整する。</figcaption>
        </figure>'''


# ---------------------------------------------------------------- data helpers
CITABLE = ['WORKING_PAPERS', 'PUBLICATIONS', 'BOOKS', 'CONFERENCE_PAPERS', 'PRESENTATIONS', 'REVIEWS', 'MEDIA']
CAT_META = {
    'WORKING_PAPERS': ('Working Papers', 'ワーキングペーパー'),
    'PUBLICATIONS': ('Peer-Reviewed Publications', '論文'),
    'BOOKS': ('Books', '著書'),
    'CONFERENCE_PAPERS': ('Conference Proceedings', '会議論文'),
    'PRESENTATIONS': ('Presentations', '学会報告'),
    'REVIEWS': ('Book Reviews', '書評'),
    'MEDIA': ('Invited Articles', '寄稿・解説'),
    'GRANTS': ('Grants', '研究費'),
}
AUTHOR_APA = 'Sato, K.'
EMPTY = '<p class="empty list-top">該当なし（更新予定）</p>'


def yr(r):
    return migrate.year_of(r)


def stream_label(sid):
    s = STREAM_BY_ID.get(sid)
    return f'{s["id"]} {s["title_ja"]}' if s else ''


def stream_link(sid):
    s = STREAM_BY_ID.get(sid)
    return f'<a href="/research.html#{s["id"]}">{E(stream_label(sid))}</a>' if s else ''


def rec_status(r, cat):
    if cat == 'WORKING_PAPERS':
        return r.get('status') or 'Working Paper'
    if cat == 'PRESENTATIONS':
        return 'Invited' if r.get('invited') else 'Presented'
    if cat in ('PUBLICATIONS', 'CONFERENCE_PAPERS'):
        return 'Peer Reviewed' if r.get('peer_reviewed') else 'Published'
    return 'Published'


def rec_venue(r, cat):
    return r.get('journal') or r.get('submitted_to') or r.get('publisher') or r.get('conference') or r.get('outlet') or r.get('repository') or ''


def authors_apa(lst, lang='en'):
    lst = [x for x in (lst or []) if x != 'ほか'] or (['佐藤清和'] if lang == 'ja' else [AUTHOR_APA])
    etal = 'ほか' in (lst or [])
    if any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', a) for a in lst):
        return E('・'.join(lst)) + ('ほか' if etal else '')
    if len(lst) == 1:
        return E(lst[0])
    return E(', '.join(lst[:-1])) + ', &amp; ' + E(lst[-1])


def rec_authors(r):
    names = r.get('authors') or []
    return authors_apa(names + (['ほか'] if 'ほか' in names else []), r.get('language', 'en'))


def link_tail(r):
    if r.get('doi'):
        return f' <a href="https://doi.org/{E(r["doi"])}">https://doi.org/{E(r["doi"])}</a>'
    if r.get('url'):
        return f' <a href="{E(r["url"])}">{E(r["url"])}</a>'
    return ''


def apa(r, cat):
    a = rec_authors(r)
    y = yr(r) or 'n.d.'
    t = E(r.get('title', ''))
    if cat == 'PUBLICATIONS':
        jr = '<i>' + E(r.get('journal', ''))
        if r.get('volume'):
            jr += ', ' + E(r['volume']) + '</i>'
            if r.get('issue'):
                jr += '(' + E(r['issue']) + ')'
        else:
            jr += '</i>'
        if r.get('pages'):
            jr += ', ' + E(r['pages'])
        return f'{a} ({y}). <span class="t">{t}</span>. {jr}.{link_tail(r)}'
    if cat == 'BOOKS':
        isbn = f' ISBN {E(r["isbn"])}' if r.get('isbn') else ''
        return f'{a} ({y}). <i class="t">{t}</i>. {E(r.get("publisher", ""))}.{isbn}'
    if cat == 'WORKING_PAPERS':
        label = 'Manuscript submitted for publication' if r.get('status') in ('Under Review', 'Revise & Resubmit') else 'Working paper'
        repo = f' {E(r["repository"])}.' if r.get('repository') else ''
        return f'{a} ({y}). <span class="t">{t}</span> [{label}].{repo}{link_tail(r)}'
    if cat == 'CONFERENCE_PAPERS':
        extra = (', ' + E(r['volume'])) if r.get('volume') else ''
        extra += (', ' + E(r['pages'])) if r.get('pages') else ''
        return f'{a} ({y}). <span class="t">{t}</span>. In <i>{E(r.get("conference", ""))}</i>{extra}.{link_tail(r)}'
    if cat == 'PRESENTATIONS':
        kind = 'Invited presentation' if r.get('invited') else 'Presentation'
        venue = E(r.get('conference', '')) + (', ' + E(r['venue']) if r.get('venue') else '')
        return f'{a} ({y}). <span class="t">{t}</span> [{kind}]. {venue}.'
    if cat == 'REVIEWS':
        vol = (', ' + E(r['volume']) + ('(' + E(r['issue']) + ')' if r.get('issue') else '')) if r.get('volume') else ''
        pg = (', ' + E(r['pages'])) if r.get('pages') else ''
        return f'{a} ({y}). <span class="t">{t}</span> [Review]. <i>{E(r.get("outlet", ""))}</i>{vol}{pg}.'
    out = '<i>' + E(r.get('outlet', '')) + '</i>'
    if r.get('volume'):
        out += ', ' + E(r['volume'])
        if r.get('issue'):
            out += '(' + E(r['issue']) + ')'
    elif r.get('issue'):
        out += ', ' + E(r['issue'])
    if r.get('pages'):
        out += ', ' + E(r['pages'])
    return f'{a} ({y}). <span class="t">{t}</span>. {out}.{link_tail(r)}'


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def bibtex(r, cat):
    authors = ' and '.join([a for a in (r.get('authors') or []) if a != 'ほか'] or (['佐藤清和'] if r.get('language') == 'ja' else [AUTHOR_APA]))
    f = [('author', authors), ('title', r.get('title', '')), ('year', str(yr(r) or ''))]
    if cat == 'PUBLICATIONS':
        typ = 'article'
        f += [('journal', r.get('journal', '')), ('volume', r.get('volume', '')), ('number', r.get('issue', '')), ('pages', r.get('pages', '')), ('doi', r.get('doi', ''))]
    elif cat == 'BOOKS':
        typ = 'book'
        f += [('publisher', r.get('publisher', '')), ('isbn', r.get('isbn', ''))]
    elif cat == 'WORKING_PAPERS':
        typ = 'unpublished'
        note = 'Manuscript submitted for publication' if r.get('status') in ('Under Review', 'Revise & Resubmit') else 'Working paper'
        f += [('note', note), ('doi', r.get('doi', '')), ('url', r.get('url', ''))]
    elif cat == 'CONFERENCE_PAPERS':
        typ = 'inproceedings'
        f += [('booktitle', r.get('conference', ''))]
    elif cat == 'PRESENTATIONS':
        typ = 'misc'
        f += [('howpublished', ', '.join(x for x in (r.get('conference', ''), r.get('venue', '')) if x)), ('note', 'Presentation')]
    else:
        typ = 'article'
        f += [('journal', r.get('outlet', ''))]
    body = ',\n'.join(f'  {k} = {{{v}}}' for k, v in f if v)
    return f'@{typ}{{{r["id"].lower()},\n{body}\n}}'


def ris(r, cat):
    ty = {'PUBLICATIONS': 'JOUR', 'BOOKS': 'BOOK', 'WORKING_PAPERS': 'UNPB', 'CONFERENCE_PAPERS': 'CPAPER',
          'PRESENTATIONS': 'SLIDE', 'REVIEWS': 'JOUR', 'MEDIA': 'MGZN'}[cat]
    lines = ['TY  - ' + ty] + ['AU  - ' + a for a in ([a for a in (r.get('authors') or []) if a != 'ほか'] or (['佐藤清和'] if r.get('language') == 'ja' else [AUTHOR_APA]))]
    lines += ['TI  - ' + r.get('title', ''), 'PY  - ' + str(yr(r) or '')]
    venue = rec_venue(r, cat)
    if venue and cat != 'WORKING_PAPERS':
        lines.append(('T2  - ' if cat in ('CONFERENCE_PAPERS', 'PRESENTATIONS') else 'JO  - ') + venue)
    for k, tag in (('volume', 'VL'), ('issue', 'IS'), ('doi', 'DO'), ('url', 'UR'), ('publisher', 'PB'), ('isbn', 'SN')):
        if r.get(k):
            lines.append(f'{tag}  - {r[k]}')
    lines += ['KW  - ' + k for k in r.get('keywords', [])]
    lines += ['ID  - ' + r['id'], 'ER  - ']
    return '\n'.join(lines)


def item_html(r, cat, show_stream=True):
    rid = r['id']
    acts = []
    if r.get('pdf'):
        acts.append(f'<a href="{E(r["pdf"])}">PDF</a>')
    if r.get('doi'):
        acts.append(f'<a href="https://doi.org/{E(r["doi"])}" rel="noopener">DOI</a>')
    elif r.get('url') and r.get('url') != r.get('pdf'):
        acts.append(f'<a href="{E(r["url"])}" rel="noopener">Link</a>')
    for s in r.get('supplements', []):
        label = 'Replication Package' if 'zenodo' in s['url'] else s['label']
        acts.append(f'<a href="{E(s["url"])}" rel="noopener">{E(label)}</a>')
    acts.append(f'<button type="button" data-copy="apa-{rid}">Copy APA</button>')
    acts.append(f'<button type="button" data-cite="bib" data-src="bib-{rid}" data-file="{rid}.bib">BibTeX</button>')
    acts.append(f'<button type="button" data-cite="ris" data-src="ris-{rid}" data-file="{rid}.ris">RIS</button>')
    venue_txt = r.get('submitted_to', '') if cat == 'WORKING_PAPERS' else ''
    venue = f'<span class="muted"><i>{E(venue_txt)}</i></span>' if venue_txt else ''
    stream = f'<span class="pub-theme">{stream_link(r["research_stream"])}</span>' if show_stream and r.get('research_stream') else ''
    attrs = (f'data-pub data-year="{yr(r)}" data-stream="{E(r.get("research_stream", ""))}" data-category="{cat}" '
             f'data-status="{E(rec_status(r, cat))}" data-venue="{E(rec_venue(r, cat))}"')
    return f'''        <li class="pub" id="{rid}" {attrs}>
          <p class="pub-cite" id="apa-{rid}">{apa(r, cat)}</p>
          <div class="pub-meta">
            <span class="status">{E(rec_status(r, cat))}</span>{venue}{stream}
            <span class="pub-actions">{''.join(acts)}</span>
          </div>
          <script type="text/plain" id="bib-{rid}">{E(bibtex(r, cat))}</script>
          <script type="text/plain" id="ris-{rid}">{E(ris(r, cat))}</script>
        </li>'''


def list_html(cat, recs=None, show_stream=True):
    recs = R[cat] if recs is None else recs
    if not recs:
        return EMPTY
    recs = sorted(recs, key=lambda r: (-yr(r), r.get('title', '')))
    return '        <ol class="pub-list">\n' + '\n'.join(item_html(r, cat, show_stream) for r in recs) + '\n        </ol>'


def scholarly_ld(r, cat):
    o = {"@context": "https://schema.org", "@type": "Book" if cat == 'BOOKS' else "ScholarlyArticle", "@id": f"{BASE}/publications.html#{r['id']}",
         "headline": r['title'], "name": r['title'], "author": AUTHOR_REF, "datePublished": str(yr(r)),
         "inLanguage": r.get('language') or 'ja', "identifier": r['id']}
    if r.get('keywords'):
        o['keywords'] = ', '.join(r['keywords'])
    if r.get('abstract'):
        o['abstract'] = r['abstract']
    if cat == 'WORKING_PAPERS':
        o['creativeWorkStatus'] = r.get('status', '')
    if r.get('doi'):
        o['sameAs'] = 'https://doi.org/' + r['doi']
    if r.get('journal'):
        o['isPartOf'] = {"@type": "Periodical", "name": r['journal']}
    if r.get('supplements'):
        o['isBasedOn'] = [s['url'] for s in r['supplements']]
    return o


def all_citable():
    return [(c, r) for c in CITABLE for r in R[c]]


SELECTED_IDS = ['WP2026_001', 'PUB2024_001', 'PUB2022_001']  # 主要業績（ホームに表示。content.py の 'selected': True も優先される）


def selected_items():
    cites = all_citable()
    flagged = [(c, r) for c, r in cites if r.get('selected')]
    by_id = {r['id']: (c, r) for c, r in cites}
    for sid in SELECTED_IDS:
        if len(flagged) >= 3:
            break
        if sid in by_id and by_id[sid] not in flagged:
            flagged.append(by_id[sid])
    return sorted(flagged[:3], key=lambda cr: -yr(cr[1]))


# ---------------------------------------------------------------- figures (data-driven)
def stream_grid():
    cells = []
    for s in STREAMS:
        if s['id'] == 'RS0' and not s['records']:
            continue
        counts = []
        for c in ('GRANTS', 'PUBLICATIONS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'PRESENTATIONS'):
            n = len(s['records'].get(c, []))
            if n:
                counts.append(f'{CAT_META[c][1]} {n}')
        rel = sum(len(v) for v in s['related_records'].values())
        if rel:
            counts.append(f'関連 {rel}')
        cells.append(f'''<a class="sg-cell" href="/research.html#{s['id']}">
            <span class="sg-id">{s['id']}</span>
            <span class="sg-title">{E(s['title_ja'])}</span>
            <span class="sg-en">{E(s['title'])}</span>
            <span class="sg-meta">{E(s['period'] or '')}</span>
          </a>''')
    return '        <div class="stream-grid">' + ''.join(cells) + '</div>'


def research_timeline():
    rows = []
    for i, sid in enumerate(STREAM_EVOLUTION):
        s = STREAM_BY_ID[sid]
        parent = f'<span class="tl-parent">← {E(stream_label(s["parent_stream"]))} から展開</span>' if s.get('parent_stream') else ''
        rows.append(f'''<li>
            <span class="tl-period">{E(s['period'] or '—')}</span>
            <span class="tl-node" aria-hidden="true"></span>
            <div class="tl-body"><span class="tl-id">{s['id']}</span> <a href="#{s['id']}">{E(s['title_ja'])}</a> <span class="tl-en">{E(s['title'])}</span>{parent}</div>
          </li>''')
    return f'''        <ol class="timeline" aria-label="研究の展開">{''.join(rows)}</ol>
        <p class="note">期間は関連する研究費・業績の年から自動算出（関連レコードがないストリームは「—」）。</p>'''


def stream_dashboard():
    head_cells = ''.join(f'<th scope="col" class="num">{CAT_META[c][1]}</th>' for c in ('GRANTS', 'PUBLICATIONS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'PRESENTATIONS'))
    rows = []
    for s in STREAMS:
        nums = ''.join(f'<td class="num">{len(s["records"].get(c, [])) or "—"}</td>' for c in ('GRANTS', 'PUBLICATIONS', 'WORKING_PAPERS', 'CONFERENCE_PAPERS', 'PRESENTATIONS'))
        rel = sum(len(v) for v in s['related_records'].values())
        rows.append(f'<tr><th scope="row"><a href="#{s["id"]}">{s["id"]}</a></th><td>{E(s["title_ja"])}<span class="muted small-en">{E(s["title"])}</span></td><td>{E(s["period"] or "—")}</td>{nums}<td class="num">{rel or "—"}</td></tr>')
    table = f'''        <div class="table-wrap"><table class="data-table">
          <caption class="visually-hidden">研究ストリーム別の研究費・業績数</caption>
          <thead><tr><th scope="col">ID</th><th scope="col">研究ストリーム</th><th scope="col">期間</th>{head_cells}<th scope="col" class="num">関連（副）</th></tr></thead>
          <tbody>{''.join(rows)}</tbody>
        </table></div>'''
    details = []
    for s in STREAMS:
        recs = []
        for c in ('GRANTS',) + tuple(CITABLE) + ('RESEARCH_PROGRAMS',):
            for rid in s['records'].get(c, []):
                r = next((x for x in R[c] if x['id'] == rid), None)
                if r:
                    recs.append(f'<li><span class="muted">{rid}</span>　{E(r["title"])}</li>')
        for c, ids in s['related_records'].items():
            for rid in ids:
                r = next((x for x in R[c] if x['id'] == rid), None)
                if r:
                    recs.append(f'<li><span class="muted">{rid}（関連）</span>　{E(r["title"])}</li>')
        if s['id'] == 'RS0' and not recs:
            continue
        parent = f'<p class="small muted" style="margin:.4rem 0 0">上位ストリーム：{stream_link(s["parent_stream"])}</p>' if s.get('parent_stream') else ''
        details.append(f'''          <article class="stream" id="{s['id']}">
            <p class="stream-no">{s['id']} ｜ {E(s['period'] or '—')}</p>
            <h3>{E(s['title_ja'])}</h3>
            <p class="en">{E(s['title'])}</p>
            <p>{E(s['description'])}</p>{parent}
            <dl><dt>関連する研究費・業績</dt><dd><ul>{''.join(recs) or '<li class="muted">更新予定</li>'}</ul></dd></dl>
          </article>''')
    return table + '\n        <div class="streams" style="margin-top:2.5rem">\n' + '\n'.join(details) + '\n        </div>'


def grant_gantt():
    gs = sorted(R['GRANTS'], key=lambda g: g['period_start'])
    if not gs:
        return ''
    y0 = min(g['period_start'] for g in gs)
    y1 = max(g['period_end'] or g['period_start'] for g in gs)
    cy = SITE.get('current_year', 2026)
    W, L, rowh, top = 900, 230, 38, 30
    span = max(y1 - y0 + 1, 1)
    xs = lambda y: L + (y - y0) * (W - L - 10) / span
    H = top + rowh * len(gs) + 10
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="gantt-t" xmlns="http://www.w3.org/2000/svg"><title id="gantt-t">研究費の採択期間</title>']
    for y in range(y0, y1 + 2):
        x = xs(y)
        s.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{H - 6}" class="diagram-line" stroke-opacity=".5"/>')
        if y <= y1 and (y - y0) % 2 == 0:
            s.append(f'<text x="{x + 2:.1f}" y="{top - 12}" font-size="11" class="diagram-small">{y}</text>')
    if y0 <= cy <= y1:
        x = xs(cy) + (W - L - 10) / span / 2
        s.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{H - 6}" class="diagram-accent" stroke-dasharray="3 3"/>')
    for i, g in enumerate(gs):
        y = top + i * rowh
        x1, x2 = xs(g['period_start']), xs((g['period_end'] or g['period_start']) + 1)
        cls = 'diagram-core' if g.get('status') == 'Active' else 'diagram-node'
        s.append(f'<text x="0" y="{y + 15}" font-size="12" class="diagram-text">{g["id"]}</text>')
        s.append(f'<text x="0" y="{y + 29}" font-size="10" class="diagram-small">{E(stream_label(g["research_stream"]))}</text>')
        s.append(f'<rect x="{x1:.1f}" y="{y + 6}" width="{x2 - x1:.1f}" height="20" class="{cls}"/>')
    s.append('</svg>')
    return f'<figure class="figure" style="margin-bottom:2rem">{"".join(s)}<figcaption>図　研究費の採択期間（塗りつぶしは実施中、破線は現在）。</figcaption></figure>'


def grant_table(grants):
    if not grants:
        return EMPTY
    rows = ''.join(f'''<tr><td class="nowrap">{g['period_start']}–{g['period_end'] or ''}</td><td>{E(g['title'])}<span class="muted small-en">{E(g['scheme'])}{('・' + E(g['category'])) if g.get('category') else ''}　{g['id']}</span></td><td>{'研究代表者' if g.get('role') == 'PI' else E(g.get('role', ''))}</td><td><span class="status">{E(g.get('status', ''))}</span></td><td>{stream_link(g['research_stream'])}</td></tr>'''
                   for g in sorted(grants, key=lambda g: -g['period_start']))
    return f'''        <div class="table-wrap"><table class="data-table">
          <caption class="visually-hidden">研究費一覧</caption>
          <thead><tr><th scope="col">期間</th><th scope="col">研究課題</th><th scope="col">役割</th><th scope="col">状況</th><th scope="col">研究ストリーム</th></tr></thead>
          <tbody>{rows}</tbody>
        </table></div>'''


def pub_stats():
    rows = ''.join(f'<tr><th scope="row">{CAT_META[c][1]}<span class="muted small-en">{CAT_META[c][0]}</span></th><td class="num">{len(R[c])}</td></tr>' for c in CITABLE + ['GRANTS'])
    peer = sum(1 for r in R['PUBLICATIONS'] if r.get('peer_reviewed'))
    rows += f'<tr><th scope="row">うち査読付き論文<span class="muted small-en">Peer reviewed</span></th><td class="num">{peer}</td></tr>'
    return f'''<div class="table-wrap"><table class="data-table compact">
          <caption class="visually-hidden">カテゴリ別件数</caption>
          <thead><tr><th scope="col">カテゴリ</th><th scope="col" class="num">件数</th></tr></thead><tbody>{rows}</tbody></table></div>'''


def pub_timeline():
    items = [(c, yr(r)) for c, r in all_citable() if yr(r)]
    if not items:
        return EMPTY
    y0, y1 = min(y for _, y in items), max(y for _, y in items)
    y0 = min(y0, y1 - 4)
    years = list(range(y0, y1 + 1))
    cats = [c for c in CITABLE if any(cc == c for cc, _ in items)]
    counts = {y: {c: sum(1 for cc, yy in items if cc == c and yy == y) for c in cats} for y in years}
    mx = max(max(sum(v.values()) for v in counts.values()), 1)
    W, H, L, B = 900, 220, 30, 30
    bw = (W - L) / len(years)
    shades = ['var(--ink)', 'var(--accent)', 'var(--ink-3)', 'var(--rule-strong)', 'var(--ink-2)', 'var(--accent-ink)', 'var(--ink-3)']
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="pt-t pt-d" xmlns="http://www.w3.org/2000/svg"><title id="pt-t">Publication Timeline</title><desc id="pt-d">年別・カテゴリ別の業績数</desc>']
    s.append(f'<line x1="{L}" y1="{H - B}" x2="{W}" y2="{H - B}" class="diagram-line"/>')
    for i, y in enumerate(years):
        x = L + i * bw
        base = H - B
        for j, c in enumerate(cats):
            n = counts[y][c]
            if n:
                h = n / mx * (H - B - 30)
                base -= h
                s.append(f'<rect x="{x + bw * .2:.1f}" y="{base:.1f}" width="{bw * .6:.1f}" height="{h:.1f}" fill="{shades[j % len(shades)]}"><title>{y} {CAT_META[c][1]}: {n}</title></rect>')
        tot = sum(counts[y].values())
        if tot:
            s.append(f'<text x="{x + bw / 2:.1f}" y="{base - 6:.1f}" text-anchor="middle" font-size="11" class="diagram-text">{tot}</text>')
        s.append(f'<text x="{x + bw / 2:.1f}" y="{H - 10}" text-anchor="middle" font-size="11" class="diagram-small">{y}</text>')
    s.append('</svg>')
    legend = ''.join(f'<li><span class="sw" style="background:{shades[j % len(shades)]}"></span>{CAT_META[c][1]}</li>' for j, c in enumerate(cats))
    return f'<figure class="figure">{"".join(s)}<ul class="legend">{legend}</ul><figcaption>図　年別の業績数（カテゴリ別）。</figcaption></figure>'


def pipeline_html():
    cols = []
    for i, st in enumerate(STAGES):
        items = [p for p in R['RESEARCH_PROGRAMS'] if STATUS_STAGE.get(p.get('status_code'), -1) == i]
        inner = ''.join(f'<div class="stage-item">{E(p["title"])}<span class="st">{E(p["status"])}</span></div>' for p in items) or '<p class="stage-empty">—</p>'
        cols.append(f'<div class="stage" role="listitem"><div class="stage-head"><span class="n">{i + 1}</span>{st}</div>{inner}</div>')
    legend = ''.join(f'<li>{STATUS_LABEL[k][0]}（{STATUS_LABEL[k][1]}）</li>' for k in ('wp', 'review', 'rr', 'accepted', 'published'))
    return f'''        <div class="pipeline" role="list" aria-label="研究パイプライン">{''.join(cols)}</div>
        <ul class="status-legend" aria-label="ステータス一覧">{legend}</ul>'''


def impact_values():
    ov = PROFILE.get('impact_overrides', {})
    years = [g['period_start'] for g in R['GRANTS']] + [yr(r) for _, r in all_citable() if yr(r)]
    since = min(years) if years else None
    cy = SITE.get('current_year', 2026)
    talks = ov.get('conference_talks') if ov.get('conference_talks') is not None else len(R['PRESENTATIONS'])
    grants_txt = ov.get('grants') or f'{len(R["GRANTS"])}件'
    career = f'{ov["career_years"]}年' if ov.get('career_years') else (f'{cy - since}年' if since else '—')
    peer = sum(1 for r in R['PUBLICATIONS'] + R['CONFERENCE_PAPERS'] if r.get('peer_reviewed'))
    return [(len(R['PUBLICATIONS']) + len(R['CONFERENCE_PAPERS']), f'論文数（うち査読付き {peer}）'), (len(R['BOOKS']), '著書数'),
            (talks, '学会報告数'), (grants_txt, '科研費（研究代表者）'), (len(R['WORKING_PAPERS']), 'Working Paper 数'),
            (career, f'研究歴（{since}年〜）' if since and not ov.get('career_years') else '研究歴')]


def simple_rows(recs, fmt):
    if not recs:
        return EMPTY
    return '<ul class="cv-rows list-top" style="padding-top:.8rem">' + ''.join(fmt(r) for r in recs) + '</ul>'


# ================================================================ pages
def ro_tree_svg():
    """研究者を象徴するビジュアル：投資ラグ付きリアルオプションの二項ツリー。"""
    xs = [22, 72, 122, 172]
    dy = 30
    cy = 110
    nodes = {(t, j): (xs[t], cy + (t - 2 * j) * dy) for t in range(4) for j in range(t + 1)}
    o = ['<svg class="ro-tree" viewBox="0 0 200 230" role="img" aria-labelledby="rt-t" xmlns="http://www.w3.org/2000/svg">',
         '<title id="rt-t">投資ラグをともなうリアルオプションの二項ツリー</title>']
    for t in range(3):
        for j in range(t + 1):
            x1, y1 = nodes[(t, j)]
            for k in (j, j + 1):
                x2, y2 = nodes[(t + 1, k)]
                o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="rt-edge"/>')
    ex = {(3, 0), (3, 1), (2, 0)}
    for (t, j), (x, y) in nodes.items():
        cls = 'rt-node rt-ex' if (t, j) in ex else 'rt-node'
        o.append(f'<circle cx="{x}" cy="{y}" r="{5 if t else 6.5}" class="{cls}"/>')
    o.append('<line x1="22" y1="205" x2="172" y2="205" class="rt-axis"/>')
    o.append('<rect x="72" y="199" width="50" height="12" class="rt-lag"/>')
    o.append('<text x="97" y="224" text-anchor="middle" class="rt-lbl">time-to-build</text>')
    o.append('<text x="22" y="224" text-anchor="middle" class="rt-lbl">t₀</text><text x="172" y="224" text-anchor="middle" class="rt-lbl">T</text>')
    o.append('</svg>')
    return ''.join(o)


def scale_metrics():
    pubs = len(R['PUBLICATIONS']) + len(R['CONFERENCE_PAPERS'])
    years = [yr(r) for _, r in all_citable() if yr(r)] + [yr(r) for r in R['PRESENTATIONS'] if yr(r)]
    since = min(years) if years else None
    streams = len([s for s in STREAMS if s['id'] != 'RS0'])
    items = [(streams, 'Research Streams'), (pubs, 'Publications'), (len(R['GRANTS']), 'KAKENHI Grants (PI)'),
             (SITE.get('current_year', 2026) - since if since else '—', 'Research Years')]
    return '<dl class="scale">' + ''.join(f'<div><dt>{l}</dt><dd>{v}</dd></div>' for v, l in items) + '</dl>'


def featured_html(c, r):
    abs_ja = r.get('abstract_ja') or ''
    abs_en = r.get('abstract') or ''
    kw = ' · '.join(E(k) for k in r.get('keywords', [])[:5])
    zen = next((u for _, u in [(s.get('label'), s.get('url')) for s in r.get('supplements', [])] if u), '')
    btns = [f'<button type="button" class="btn" aria-expanded="false" aria-controls="ft-abs-{r["id"]}" data-toggle-abs>Abstract</button>']
    if zen:
        btns.append(f'<a class="btn" href="{E(zen)}" rel="noopener">Data</a>')
        btns.append(f'<a class="btn" href="{E(zen)}" rel="noopener">Code</a>')
    if r.get('doi'):
        btns.append(f'<a class="btn primary" href="https://doi.org/{E(r["doi"])}" rel="noopener">SSRN</a>')
    venue = f'{E(rec_status(r, c))}{(" · " + E(r["submitted_to"])) if r.get("submitted_to") else ""}'
    return f'''        <article class="featured">
          <p class="ft-status">{venue}</p>
          <h3 class="ft-title">{E(r['title'])}</h3>
          <p class="ft-auth">{E(rec_authors(r))} ({yr(r)})</p>
          <p class="ft-abs">{E(abs_ja)}</p>
          {f'<p class="ft-kw">{kw}</p>' if kw else ''}
          <div class="btn-row ft-btns">{''.join(btns)}</div>
          <div class="ft-abs-en" id="ft-abs-{r['id']}" hidden><p class="ft-abs-h">Abstract</p><p>{E(abs_en)}</p></div>
        </article>'''


FEATURED_ID = 'WP2026_001'
PUBLISHED_IDS = ['PUB2024_001', 'PUB2023_001', 'PUB2022_001']
RESEARCH_AREAS = ['Capacity Constraints', 'Capital Budgeting', 'Human Capital Investment', 'Real Options']
TAGLINE_EN = 'Researching how capacity constraints shape investment timing and human capital decisions under uncertainty.'


def build_home():
    btns = ['<a class="btn primary" href="/publications.html">Publications</a>',
            f'<a class="btn" href="/assets/cv.pdf" download>{DL}CV</a>']
    order = ['Google Scholar', 'SSRN', 'ORCID', 'researchmap', 'KAKEN', 'ResearchGate', 'GitHub']
    lk = dict(LINKS)
    prof = ''.join(f'<a href="{E(lk[n])}" rel="noopener">{n}</a>' for n in order if lk.get(n))
    rq = ''.join(f'<li><p class="rq-n">Research Question {i + 1}</p><h3>{E(q)}</h3><p>{E(d)}</p>'
                 f'<p class="rq-s">{" · ".join(stream_link(x) for x in ss if x in STREAM_BY_ID)}</p></li>'
                 for i, (q, d, ss) in enumerate(RESEARCH_QUESTIONS))
    by_id = {r['id']: (c, r) for c, r in all_citable()}
    feat = by_id.get(FEATURED_ID)
    pubs = [by_id[i] for i in PUBLISHED_IDS if i in by_id]
    sel = ([feat] if feat else []) + pubs
    news = ''.join(f'<li><time datetime="{n["date"]}">{dot_date(n["date"])}</time><span class="cat">{E(n["category"])}</span><p>{n["text"]}</p></li>'
                   for n in sorted(R['NEWS'], key=lambda n: n['date'], reverse=True))
    areas = ''.join(f'<li>{E(a)}</li>' for a in RESEARCH_AREAS)
    body = head(f'{NAME}（{NAME_EN}）| {SITE["affiliation"]} 管理会計・リアルオプション研究',
                f'佐藤清和（さとう きよかず／Kiyokazu Sato）は{SITE["affiliation"]} 経済学経営学系 {PROFILE.get("position_ja", "教授")}。専門は管理会計・財務会計・リアルオプション。投資タイミング、キャパシティ制約、人的資本投資を研究している。研究業績、ワーキングペーパー、研究ノートを掲載。', '/',
                [PERSON, {"@context": "https://schema.org", "@type": "WebSite", "name": f"{NAME}（{NAME_EN}）", "url": BASE + "/", "inLanguage": "ja", "author": AUTHOR_REF}]
                + [scholarly_ld(r, c) for c, r in sel]) + header('home') + f'''<main id="main">
  <section class="profile-hero" aria-labelledby="hero-name">
    <div class="container">
      <div class="ph-grid">
        <figure class="ph-visual">{ro_tree_svg()}<figcaption>Real options under time-to-build</figcaption></figure>
        <div class="ph-id">
          <h1 id="hero-name">{NAME_EN}<span lang="ja">{NAME}</span></h1>
          <p class="ph-pos">{PROFILE.get('position', '')}, {SITE['affiliation_en']}<span>{SITE['affiliation']} {PROFILE.get('position_ja', '')}</span></p>
          <p class="ph-tag-en">How do firms make investment decisions when productive capacity and human resources cannot be adjusted instantly?</p>
          <p class="ph-lead">生産能力や人的資源を即座に調整できないとき、企業は投資をどう決定すべきか。</p>
          <div class="btn-row">{''.join(btns)}</div>
          {f'<p class="ph-prof"><span>Research profiles</span>{prof}</p>' if prof else ''}
        </div>
        <div class="ph-note">
          <p class="ph-areas-h">Research Areas</p>
          <ul class="ph-areas">{areas}</ul>
        </div>
      </div>
    </div>
  </section>

{section('featured', 'Current Research', '最新研究', featured_html(*feat) if feat else EMPTY)}
{section('selected', 'Selected Publications', '主要論文', '        <ol class="pub-list">' + chr(10) + chr(10).join(item_html(r, c).replace('<span class="status">', '<span class="badge-key">代表論文</span><span class="status">', 1) for c, r in pubs) + chr(10) + '        </ol>' if pubs else EMPTY, lede='<a class="text-link" href="/publications.html">すべての業績</a>', alt=True)}
  <section class="section agenda-wide reveal" aria-labelledby="agenda">
    <div class="container">
      <div class="aw-head"><div><p class="eyebrow">Research Agenda</p><h2 id="agenda">研究アジェンダ</h2></div><a class="text-link" href="/research.html#streams">研究ストリームの詳細</a></div>
      {hero_map()}
    </div>
  </section>
{section('statement', 'Research Statement', '研究課題', '        <ol class="rq-list">' + rq + '</ol>', lede=RESEARCH_STATEMENT[0], alt=True)}
{section('streams', 'Research Streams', '研究ストリーム', stream_grid(), lede='利益調整研究からキャパシティ制約研究までの展開。<br><a class="text-link" href="/research.html#streams">研究ストリームの詳細</a>')}
{section('pipeline', 'Current Research Pipeline', '研究パイプライン', pipeline_html(), lede='構想から論文掲載までの各段階にある研究を示す。<br><a class="text-link" href="/projects.html">プロジェクト一覧</a>', alt=True)}
{section('news', 'News &amp; Updates', 'お知らせ', '        <ul class="news">' + news + '</ul>')}
</main>
''' + footer()
    page('index.html', body)


def build_research():
    active = [g for g in R['GRANTS'] if g.get('status') == 'Active']
    peer = [r for r in R['PUBLICATIONS'] if r.get('peer_reviewed')]
    other = [r for r in R['PUBLICATIONS'] if not r.get('peer_reviewed')]
    pubs = list_html('PUBLICATIONS', peer)
    if other:
        pubs += '<h3 class="eyebrow" style="margin-top:2rem">Other Publications　その他の論文（紀要等）</h3>' + list_html('PUBLICATIONS', other)
    teach = simple_rows(R['TEACHING'], lambda t: f'<li><span class="y">{E(t.get("period", ""))}</span><span>{E(t["title"])}{("（" + E(t["level"]) + "）") if t.get("level") else ""}</span></li>')
    serv = simple_rows(R['SERVICE'], lambda t: f'<li><span class="y">{E(t.get("period", ""))}</span><span>{E(t["title"])}{("（" + E(t["type"]) + "）") if t.get("type") else ""}</span></li>')
    agenda = agenda_svg() + '\n        <h3 class="eyebrow" style="margin-top:3rem">Research Timeline　研究の展開</h3>\n' + research_timeline() + '\n        <h3 class="eyebrow" style="margin-top:3rem">Conceptual Model　概念モデル</h3>\n' + model_svg()
    grants = (grant_table(active) + '\n        <h3 class="eyebrow" style="margin-top:2.5rem">Grant History　研究費の履歴</h3>\n        ' + grant_gantt() + grant_table(R['GRANTS']))
    body = head('Research Profile', f'{NAME}の研究プロフィール：研究アジェンダ、研究ストリーム（{"、".join(s["title_ja"] for s in STREAMS if s["id"] != "RS0")}）、研究費、業績。', '/research.html',
                [PERSON, crumbs_ld([('Home', '/'), ('Research', '/research.html')])] + [scholarly_ld(r, c) for c, r in all_citable()]) + header('research') + page_header(
        'Research Profile', '研究', SITE['mission'], [('Home', '/'), ('Research', '/research.html')]) + f'''<main id="main">
{section('agenda', '1 · Research Agenda', '研究アジェンダ', agenda, reveal=False)}
{section('streams', '2 · Research Streams', '研究ストリーム', stream_dashboard(), lede='研究ストリーム別の研究費・業績数（タイトルのキーワードから自動分類）。', alt=True, reveal=False)}
{section('grants', '3 · Active Grants', '実施中の研究費', grants, reveal=False)}
{section('wp', '4 · Working Papers', 'ワーキングペーパー', list_html('WORKING_PAPERS'), lede='<a class="text-link" href="/working-papers.html">要旨・補足資料</a>', alt=True, reveal=False)}
{section('peer', '5 · Peer Reviewed Publications', '査読付き論文', pubs, reveal=False)}
{section('books', '6 · Books', '著書', list_html('BOOKS'), alt=True, reveal=False)}
{section('conf', '7 · Conference Proceedings', '会議論文', list_html('CONFERENCE_PAPERS'), reveal=False)}
{section('pres', '8 · Presentations', '学会報告', list_html('PRESENTATIONS'), alt=True, reveal=False)}
{section('media', '9 · Invited Articles', '寄稿・解説', list_html('MEDIA') + ('<h3 class="eyebrow" style="margin-top:2rem">Book Reviews　書評</h3>' + list_html('REVIEWS') if R['REVIEWS'] else ''), reveal=False)}
{section('teaching', '10 · Teaching', '教育', teach + '<p style="margin-top:1rem"><a class="text-link" href="/teaching.html">教育・研究指導</a></p>', alt=True, reveal=False)}
{section('service', '11 · Academic Service', '学会・社会活動', serv, reveal=False)}
</main>
''' + footer()
    page('research.html', body)


def build_publications():
    cites = all_citable()
    years = sorted({yr(r) for _, r in cites if yr(r)}, reverse=True)
    streams = [s for s in STREAMS if any(r.get('research_stream') == s['id'] for _, r in cites)]
    cats = [c for c in CITABLE if R[c]]
    statuses = sorted({rec_status(r, c) for c, r in cites})
    venues = sorted({rec_venue(r, c) for c, r in cites if rec_venue(r, c)})

    def opts(pairs):
        return '<option value="">すべて</option>' + ''.join(f'<option value="{E(str(v))}">{E(str(l))}</option>' for v, l in pairs)

    groups = []
    for c in CITABLE:
        en, ja = CAT_META[c]
        if R[c]:
            groups.append(f'<div data-pub-group><h2 class="eyebrow" style="margin-top:2.5rem">{en}　{ja}</h2>{list_html(c)}</div>')
        else:
            groups.append(f'<div class="empty-group"><h2 class="eyebrow" style="margin-top:2.5rem">{en}　{ja}</h2>{EMPTY}</div>')
    write_citation_files(cites)
    body = head('Publications', f'{NAME}（{NAME_EN}）の業績一覧（ワーキングペーパー、論文、著書、会議論文、学会報告、書評、寄稿）。APA 形式、BibTeX・RIS 出力。', '/publications.html',
                [crumbs_ld([('Home', '/'), ('Publications', '/publications.html')])] + [scholarly_ld(r, c) for c, r in cites]) + header('publications') + page_header(
        'Publications', '業績', '業績の一覧（APA 形式）。キーワード、年、研究ストリーム、カテゴリ、掲載状況、掲載誌で絞り込めます。各業績および全件の BibTeX・RIS を出力できます。',
        [('Home', '/'), ('Publications', '/publications.html')]) + f'''<main id="main">
{section('stats', 'Publication Statistics', '業績統計', '        <div class="stats-grid">' + pub_stats() + pub_timeline() + '</div>', reveal=False)}
  <div class="container" style="padding-bottom:4rem">
    <div class="btn-row no-print" style="margin:1.5rem 0 0">
      <a class="btn" href="/assets/citations/all.bib" download>{DL}全件 BibTeX</a>
      <a class="btn" href="/assets/citations/all.ris" download>{DL}全件 RIS</a>
    </div>
    <form class="filters no-print" id="pub-filters" role="search" aria-label="業績の絞り込み">
      <div class="f-search"><label for="q">キーワード検索</label><input id="q" name="q" type="search" placeholder="タイトル・著者・掲載誌" autocomplete="off"></div>
      <div><label for="year">年</label><select id="year" name="year">{opts([(y, y) for y in years])}</select></div>
      <div><label for="stream">研究ストリーム</label><select id="stream" name="stream">{opts([(s['id'], s['id'] + ' ' + s['title_ja']) for s in streams])}</select></div>
      <div><label for="category">カテゴリ</label><select id="category" name="category">{opts([(c, CAT_META[c][1]) for c in cats])}</select></div>
      <div><label for="status">掲載状況</label><select id="status" name="status">{opts([(s, s) for s in statuses])}</select></div>
      <div><label for="venue">掲載誌・会議</label><select id="venue" name="venue">{opts([(v, v) for v in venues])}</select></div>
    </form>
    <p class="result-count" id="result-count" aria-live="polite">{len(cites)} 件</p>
    <p class="empty list-top" id="no-results" hidden>条件に一致する業績はありません。</p>
    {''.join(groups)}
  </div>
</main>
''' + footer()
    page('publications.html', body)


def write_citation_files(cites):
    os.makedirs(os.path.join(ROOT, 'assets', 'citations'), exist_ok=True)
    with open(os.path.join(ROOT, 'assets', 'citations', 'all.bib'), 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(bibtex(r, c) for c, r in cites) + '\n')
    with open(os.path.join(ROOT, 'assets', 'citations', 'all.ris'), 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(ris(r, c) for c, r in cites) + '\n')


def wp_buttons(p):
    """各論文のアクション：SSRN / PDF / Code / Data（URL がないものは「準備中」として淡色表示）。"""
    zen = next((s['url'] for s in p.get('supplements', []) if s.get('url')), '')
    ssrn = f"https://doi.org/{p['doi']}" if p.get('doi') else (p.get('url') or '')
    items = [('SSRN', ssrn), ('PDF', p.get('pdf', '')), ('Code', p.get('code_url') or zen), ('Data', p.get('data_url') or zen)]
    out = []
    for label, u in items:
        if u:
            out.append(f'<a class="btn{" primary" if label == "SSRN" else ""}" href="{E(u)}" rel="noopener">{label}</a>')
        else:
            out.append(f'<span class="btn is-off" aria-disabled="true">{label}<small>準備中</small></span>')
    return '<div class="btn-row wp-btns">' + ''.join(out) + '</div>'


def build_working_papers():
    items = []
    for p in sorted(R['WORKING_PAPERS'], key=lambda r: -yr(r)):
        kws = ' · '.join(E(k) for k in p.get('keywords', []))
        legacy = f'<span id="{E(p["legacy_id"])}"></span>' if p.get('legacy_id') else ''
        status = E(rec_status(p, 'WORKING_PAPERS'))
        journal = f'<span class="wp-venue">{E(p["submitted_to"])}</span>' if p.get('submitted_to') else ''
        abstract = f'<p class="abstract" lang="en">{E(p["abstract"])}</p>' if p.get('abstract') else ''
        abstract_ja = f'<details class="wp-ja"><summary>要旨（日本語）</summary><p class="abstract">{E(p["abstract_ja"])}</p></details>' if p.get('abstract_ja') else ''
        items.append(f'''    <article class="wp2" id="{p['id']}">{legacy}
      <p class="wp-status"><span class="status">{status}</span>{journal}<span class="wp-stream">{stream_link(p.get('research_stream', ''))}</span></p>
      <h2 lang="{p.get('language', 'ja')}">{E(p['title'])}</h2>
      <p class="authors">{rec_authors(p)} ({yr(p)})</p>
      <h3>Abstract</h3>
      {abstract}{abstract_ja}
      {f'<p class="wp-kw"><span>Keywords</span>{kws}</p>' if kws else ''}
      {wp_buttons(p)}
      <div class="pub-actions wp-cite">
        <button type="button" data-copy="apa-{p['id']}">Copy APA</button>
        <button type="button" data-cite="bib" data-src="bib-{p['id']}" data-file="{p['id']}.bib">BibTeX</button>
        <button type="button" data-cite="ris" data-src="ris-{p['id']}" data-file="{p['id']}.ris">RIS</button>
      </div>
      <p class="visually-hidden" id="apa-{p['id']}">{apa(p, 'WORKING_PAPERS')}</p>
      <script type="text/plain" id="bib-{p['id']}">{E(bibtex(p, 'WORKING_PAPERS'))}</script>
      <script type="text/plain" id="ris-{p['id']}">{E(ris(p, 'WORKING_PAPERS'))}</script>
    </article>''')
    body = head('Working Papers', f'{NAME}（{NAME_EN}）のワーキングペーパー。要旨、キーワード、補足資料、データ公開状況、投稿ステータス。', '/working-papers.html',
                [crumbs_ld([('Home', '/'), ('Working Papers', '/working-papers.html')])] + [scholarly_ld(r, 'WORKING_PAPERS') for r in R['WORKING_PAPERS']]) + header('working-papers') + page_header(
        'Working Papers', 'ワーキングペーパー', '投稿中・執筆中の論文。要旨、補足資料、データ公開状況を掲載しています。', [('Home', '/'), ('Working Papers', '/working-papers.html')]) + f'''<main id="main">
  <div class="container" style="padding-bottom:4rem">
{chr(10).join(items) or EMPTY}
  </div>
</main>
''' + footer()
    page('working-papers.html', body)


def build_projects():
    rows = []
    for p in R['RESEARCH_PROGRAMS']:
        rows.append(f'''    <article class="project" id="{p['id']}">
      <div>
        <h2>{E(p['title'])}</h2>
        <p class="en" lang="en">{E(p.get('title_en', ''))}</p>
        <p>{E(p.get('description', ''))}</p>
      </div>
      <dl>
        <dt>ステータス</dt><dd><span class="status">{E(p.get('status', ''))}</span></dd>
        <dt>段階</dt><dd>{STAGES[STATUS_STAGE[p['status_code']]] if p.get('status_code') in STATUS_STAGE else '—'}</dd>
        <dt>研究ストリーム</dt><dd>{stream_link(p.get('research_stream', '')) or '—'}</dd>
      </dl>
    </article>''')
    body = head('Projects', f'{NAME}の研究プロジェクト、研究パイプライン、科研費等の研究費。', '/projects.html',
                [crumbs_ld([('Home', '/'), ('Projects', '/projects.html')])]) + header('projects') + page_header(
        'Projects', '研究プロジェクト', '進行中の研究プロジェクトと研究費（科研費）を掲載しています。', [('Home', '/'), ('Projects', '/projects.html')]) + f'''<main id="main">
{section('pipeline', 'Current Research Pipeline', '研究パイプライン', pipeline_html(), reveal=False)}
{section('grants', 'Grants', '研究費', grant_gantt() + grant_table(R['GRANTS']), alt=True, reveal=False)}
  <section class="section" aria-labelledby="plist">
    <div class="container">
      <p class="eyebrow">Projects</p>
      <h2 id="plist" style="font-size:1.75rem;margin-bottom:1.5rem">プロジェクト一覧</h2>
      <div class="list-top">
{chr(10).join(rows) or EMPTY}
      </div>
    </div>
  </section>
</main>
''' + footer()
    page('projects.html', body)


def build_teaching():
    def rows(recs, fmt=None):
        fmt = fmt or (lambda r: f'<li><span class="y">{E(r.get("period", ""))}</span><span>{E(r["title"])}</span></li>')
        return '<ul class="cv-rows">' + ''.join(fmt(r) for r in recs) + '</ul>'

    def items(recs):
        return '<dl class="tch-items">' + ''.join(
            f'<div><dt><span class="y">{E(r["period"])}</span>{E(r["title"])}</dt><dd>{E(r.get("desc", ""))}</dd></div>' for r in recs) + '</dl>'

    cur = [t for t in R['TEACHING'] if not t.get('past')]
    past = [t for t in R['TEACHING'] if t.get('past')]
    lv = lambda L: '、'.join(E(t['title']) for t in cur if t.get('level') == L)
    courses = (f'<dl class="tch-courses"><div><dt>学類</dt><dd>{lv("学類")}</dd></div><div><dt>大学院</dt><dd>{lv("大学院")}</dd></div></dl>'
               f'<p class="muted small-en" style="margin:.6rem 0 1.6rem">金沢大学（2006年4月–現在）</p>'
               '<h3 class="tch-h">これまでの担当科目</h3>'
               + rows(past, lambda t: f'<li><span class="y">{E(t["period"])}</span><span>{E(t["title"])}（{E(t["institution"])}）</span></li>'))
    sup = ''.join(f'<li>{E(t)}</li>' for t in PROFILE.get('supervision', []))
    sv = lambda T: [r for r in R['SERVICE'] if r.get('type') == T]
    mem = '、'.join(f'{E(n)}' for n, _ in MEMBERSHIPS)
    society = (f'<p style="margin:0 0 1rem;color:var(--ink)">所属学会：{mem}</p>' + rows(sv('学会活動')))
    body = head('Teaching & Service', f'{NAME}の教育活動と社会貢献。担当科目、教育方法の実践、教材、研究指導、教育運営、学会活動、地域社会・産学連携での活動。', '/teaching.html',
                [crumbs_ld([('Home', '/'), ('Teaching', '/teaching.html')])]) + header('teaching') + page_header(
        'Teaching &amp; Service', '教育・社会貢献', '担当科目、教育方法の実践と教材、研究指導、教育運営、そして学会・地域社会・産学連携での活動を掲載しています。', [('Home', '/'), ('Teaching', '/teaching.html')]) + f'''<main id="main">
{section('courses', '1 · Courses', '担当科目', courses, reveal=False)}
{section('practice', '2 · Teaching Practice', '教育方法の実践', items(TEACHING_PRACTICE), alt=True, reveal=False)}
{section('materials', '3 · Teaching Materials', '作成した教材', items(TEACHING_MATERIALS), reveal=False)}
{section('supervision', '4 · Supervision', '研究指導', f'        <div class="prose"><p>大学院生・博士課程進学希望者の研究指導では、以下のテーマを中心に扱います。理論モデルの構築と実証分析の双方に取り組む意欲のある方を歓迎します。</p><ul>{sup}</ul><p>研究指導に関するご相談は、<a href="/contact.html">お問い合わせ</a>よりご連絡ください。</p></div>', alt=True, reveal=False)}
{section('admin', '5 · Academic Administration', '教育運営', items(TEACHING_ADMIN) + ('<h3 class="tch-h">教育に関する表彰</h3>' + rows(TEACHING_AWARDS) if TEACHING_AWARDS else ''), reveal=False)}
{section('society', '6 · Academic Societies', '学会活動', society, alt=True, reveal=False)}
{section('community', '7 · Community Service', '地域社会への貢献', rows(sv('地域社会')), lede='金沢市・石川県などの審議会・委員会での活動。', reveal=False)}
{section('industry', '8 · Industry–Academia Collaboration', '産学連携・人材育成', rows(sv('産学連携・人材育成')), alt=True, reveal=False)}
</main>
''' + footer()
    page('teaching.html', body)


def build_cv():
    def rows(lst):
        if not lst:
            return '<p class="cv-tbd">更新予定</p>'
        return '<ul class="cv-rows">' + ''.join(f'<li><span class="y">{E(str(r["period"]))}</span><span>{"、".join(E(x) for x in r["detail"])}</span></li>' for r in lst) + '</ul>'

    def cites(cat, recs=None):
        recs = R[cat] if recs is None else recs
        if not recs:
            return '<p class="cv-tbd">更新予定</p>'
        out = ''
        for r in sorted(recs, key=lambda r: -yr(r)):
            extra = f' <span class="muted">({E(r["status"])}, <i>{E(r["submitted_to"])}</i>)</span>' if r.get('submitted_to') else ''
            out += f'<p class="pub-cite">{apa(r, cat)}{extra}</p>'
        return out

    grants = '<ul class="cv-rows">' + ''.join(f'<li><span class="y">{g["period_start"]}–{g["period_end"] or ""}</span><span>{E(g["title"])}（{E(g["scheme"])}{("・" + E(g["category"])) if g.get("category") else ""}、{"研究代表者" if g.get("role") == "PI" else E(g.get("role", ""))}）</span></li>' for g in sorted(R['GRANTS'], key=lambda g: -g['period_start'])) + '</ul>' if R['GRANTS'] else '<p class="cv-tbd">更新予定</p>'
    simple = lambda recs: ('<ul class="cv-rows">' + ''.join(f'<li><span class="y">{E(str(r.get("period", "")))}</span><span>{E(r["title"])}</span></li>' for r in recs) + '</ul>') if recs else '<p class="cv-tbd">更新予定</p>'
    serv = lambda t: [r for r in R['SERVICE'] if r.get('type') == t]
    fields = ('<p style="margin:0;color:var(--ink)">' + '、'.join(PROFILE.get('specializations_ja', [])) + '（' + ', '.join(PROFILE.get('specializations', [])) + '）<br>'
              + 'キーワード：' + '、'.join(PROFILE.get('keywords_ja', []) or FIELDS) + '</p>')
    def is_ja(r):
        import re as _re
        return bool(_re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', r.get('title', '') + r.get('journal', '') + r.get('conference', '') + r.get('outlet', '')))

    def cv_cite(r, cat):
        if not is_ja(r):
            if cat == 'PUBLICATIONS' and not r.get('journal'):
                return f'{rec_authors(r)} ({yr(r) or "n.d."}). <span class="t">{E(r["title"])}</span>.（学内競争的研究資金による共同研究の成果、単著）'
            return apa(r, cat)
        au = '・'.join(E(x) for x in (r.get('authors') or ['佐藤清和']))
        y = yr(r) or ''
        t = E(r.get('title', ''))
        if cat == 'BOOKS':
            return f'{au}（{y}）『{t}』{E(r.get("publisher", ""))}。'
        if cat == 'PRESENTATIONS':
            return f'{au}（{y}）「{t}」{E(r.get("conference", ""))}。'
        venue = r.get('journal') or r.get('conference') or r.get('outlet') or ''
        vi = ''
        if r.get('volume'):
            vi = f'{E(r["volume"])}巻' + (f'{E(r["issue"])}号' if r.get('issue') else '')
        elif r.get('issue'):
            vi = E(r['issue'])
        pg = r.get('pages', '')
        pg = (f'{E(pg)}頁' if pg and not str(pg).endswith('頁') else E(pg)) if pg else ''
        tail = '、'.join(x for x in [vi, pg] if x)
        v = f'『{E(venue)}』' if venue else '（学術会議資料）'
        if r.get('_rev'):
            t = f'書評：{t}'
        return f'{au}（{y}）「{t}」{v}{("、" + tail) if tail else ""}。'

    def olist(cat, recs=None):
        recs = R[cat] if recs is None else recs
        if not recs:
            return '<p class="cv-tbd">該当なし</p>'
        items = ''
        for r in sorted(recs, key=lambda r: (-yr(r), r['id'])):
            pr = ' <span class="cv-pr">査読有</span>' if r.get('peer_reviewed') else ''
            items += f'<li>{cv_cite(r, cat)}{pr}</li>'
        return f'<ol class="cv-list" reversed>{items}</ol>'

    secs = [
        ('職歴', 'Employment', rows(PROFILE.get('employment', []))),
        ('研究分野', 'Research Fields', fields),
        ('科研費・研究助成', 'Grants', grants),
        ('著書', 'Books', olist('BOOKS')),
        ('学術論文', 'Journal Articles', olist('PUBLICATIONS')),
        ('会議論文', 'Conference Proceedings', olist('CONFERENCE_PAPERS')),
        ('ワーキングペーパー', 'Working Papers', olist('WORKING_PAPERS')),
        ('学会報告', 'Presentations', olist('PRESENTATIONS')),
        ('解説・書評', 'Articles & Reviews', olist('MEDIA', R['MEDIA'] + [dict(r, _rev=1) for r in R['REVIEWS']]) if (R['MEDIA'] or R['REVIEWS']) else '<p class="cv-tbd">該当なし</p>'),
        ('担当科目', 'Teaching', '<ul class="cv-rows">' + ''.join(f'<li><span class="y">2006–現在</span><span>金沢大学 {L}：{"、".join(E(t["title"]) for t in R["TEACHING"] if t.get("level") == L and not t.get("past"))}</span></li>' for L in ('学類', '大学院')) + ''.join(f'<li><span class="y">{E(t["period"])}</span><span>{E(t["institution"])}：{E(t["title"])}</span></li>' for t in R['TEACHING'] if t.get('past')) + '</ul>'),
        ('学会活動', 'Academic Service', '<p style="margin:0 0 .5rem;color:var(--ink)">所属学会：' + '、'.join(E(n) for n, _ in MEMBERSHIPS) + '</p>' + simple(serv('学会活動'))),
        ('社会貢献', 'Public Service', simple(serv('地域社会') + serv('産学連携・人材育成'))),
    ]
    html_secs = '\n'.join(f'      <section class="cv-section"><h2>{ja}<span class="en">{en}</span></h2><div>{b}</div></section>' for ja, en, b in secs)
    pos = (' ' + PROFILE['position_ja']) if PROFILE.get('position_ja') else ''
    lead = f'{SITE["affiliation"]}{pos}<br><a href="mailto:{SITE["email"]}">{SITE["email"]}</a> ｜ <a href="{BASE}/">{BASE.replace("https://", "")}</a>'
    body = head('Curriculum Vitae', f'{NAME}（{NAME_EN}）の略歴と研究業績。職歴、研究分野、研究助成、著書、論文、学会報告。', '/cv.html',
                [PERSON, crumbs_ld([('Home', '/'), ('CV', '/cv.html')])]) + header('cv') + page_header(
        'Curriculum Vitae', f'{NAME}<span class="muted" style="font-size:.5em;margin-left:.6em;letter-spacing:.04em">{NAME_EN}</span>', lead, [('Home', '/'), ('CV', '/cv.html')]) + f'''<main id="main">
  <div class="container" style="padding:2.5rem 1.5rem 4rem">
    <div class="btn-row no-print" style="margin-bottom:2rem">
      <a class="btn primary" href="/assets/cv.pdf" download>{DL}PDF をダウンロード</a>
      <button class="btn" type="button" data-print>印刷</button>
    </div>
{html_secs}
    <p class="note">最終更新：{ja_date(SITE['updated'])}</p>
  </div>
</main>
''' + footer()
    page('cv.html', body)


def build_contact():
    prof = ''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in LINKS)
    body = head('Contact', f'{NAME}（{NAME_EN}）への連絡先。研究に関するお問い合わせ、共同研究、講演・セミナーのご依頼。', '/contact.html',
                [{"@context": "https://schema.org", "@type": "ContactPage", "mainEntity": {"@id": BASE + "/#person"}},
                 crumbs_ld([('Home', '/'), ('Contact', '/contact.html')])]) + header('contact') + page_header(
        'Contact', 'お問い合わせ', '研究に関するご質問、共同研究のご相談、講演・セミナーのご依頼、研究指導に関するご相談は、電子メールにてご連絡ください。',
        [('Home', '/'), ('Contact', '/contact.html')]) + f'''<main id="main">
  <div class="container" style="padding:3rem 1.5rem 4rem">
    <div class="contact-grid">
      <div><h2>Email</h2><p><a href="mailto:{SITE['email']}">{SITE['email']}</a></p></div>
      <div><h2>Affiliation</h2><p>{SITE['affiliation']}<br><span class="muted">{SITE['affiliation_en']}</span></p></div>
      <div><h2>Profiles</h2><ul class="link-list">{prof}</ul></div>
    </div>
  </div>
</main>
''' + footer()
    page('contact.html', body)


def takeaway_html(p):
    if not p.get('takeaway'):
        return ''
    en = f'<p class="kt-en" lang="en">{E(p["takeaway_en"])}</p>' if p.get('takeaway_en') else ''
    return f'<aside class="key-takeaway" aria-label="Key Takeaway"><p class="kt-h">Key Takeaway</p>{en}<p class="kt-ja">{E(p["takeaway"])}</p></aside>'


def related_html(p):
    ss = [STREAM_BY_ID[x] for x in p.get('streams', []) if x in STREAM_BY_ID]
    if not ss:
        return ''
    li = ''.join(f'<li><a href="/research.html#{x["id"]}"><span class="rs-id">{x["id"]}</span>{E(x["title"])}<span class="rs-ja">{E(x["title_ja"])}</span></a></li>' for x in ss)
    return f'<section class="related-streams" aria-label="Related Research Streams"><p class="kt-h">Related Research Streams</p><ul>{li}</ul></section>'


def series_label(p):
    sr = SERIES.get(p.get('series'))
    if not sr:
        return ''
    return f'<p class="series-label"><a href="/blog/{p["series"]}/">{E(sr["name"])}</a> 第{p["no"]}回</p>'


def series_eyebrow(p):
    sr = SERIES.get(p.get('series'))
    if not sr:
        return 'Research Notes · '
    return f'{sr["en"]} No.{p["no"]} · 連載「{E(sr["name"])}」第{p["no"]}回 · '


def series_overview():
    cards = []
    for key, sr in SERIES.items():
        ps = sorted([p for p in POSTS if p.get('series') == key], key=lambda p: p['no'])
        latest = f'<p class="series-latest">最新：<a href="/blog/{ps[-1]["slug"]}.html">第{ps[-1]["no"]}回　{E(ps[-1]["title"])}</a></p>' if ps else ''
        cards.append(f'''      <div class="series-card">
        <p class="kt-h">Weekly Series · {sr["en"]}</p>
        <h2><a href="/blog/{key}/">{E(sr["name"])}</a></h2>
        <p>{E(sr["lead"])}</p>
        {latest}
        <p class="series-count">これまで{len(ps)}回　<a class="text-link" href="/blog/{key}/">連載一覧</a></p>
      </div>''')
    return '    <section class="series-grid" aria-label="連載">\n' + '\n'.join(cards) + '\n    </section>'


def series_nav(p, posts):
    key = p.get('series')
    if key not in SERIES:
        return ''
    ps = sorted([x for x in posts if x.get('series') == key], key=lambda x: x['no'])
    i = ps.index(p)
    prev = f'<a class="sn-prev" href="/blog/{ps[i-1]["slug"]}.html"><span>前の回（第{ps[i-1]["no"]}回）</span>{E(ps[i-1]["title"])}</a>' if i > 0 else '<span></span>'
    if i + 1 < len(ps):
        nxt = f'<a class="sn-next" href="/blog/{ps[i+1]["slug"]}.html"><span>次の回（第{ps[i+1]["no"]}回）</span>{E(ps[i+1]["title"])}</a>'
    else:
        # 予約済みの次回があれば掲載日を示し、なければ「準備中」とする（「来週」と書くと休載週や未予約と食い違う）
        later = sorted([x for x in _ALL_POSTS if x.get('series') == key and x.get('no', 0) > p['no']], key=lambda x: x['no'])
        nxt = f'<span class="sn-next sn-soon"><span>次の回</span>{ja_date(later[0]["date"])}掲載予定</span>' if later else '<span class="sn-next sn-soon"><span>次の回</span>準備中</span>'
    return f'<nav class="series-nav" aria-label="連載ナビゲーション"><p class="kt-h">連載「{E(SERIES[key]["name"])}」</p><div>{prev}{nxt}</div><p class="sn-all"><a class="text-link" href="/blog/{key}/">連載一覧</a></p></nav>'


def build_series_pages(posts):
    for key, sr in SERIES.items():
        ps = sorted([p for p in posts if p.get('series') == key], key=lambda p: p['no'], reverse=True)
        items = ''.join(f'''      <li class="post-item">
        <time datetime="{p['date']}">{ja_date(p['date'])}</time>
        <div>
          <p class="series-label">第{p["no"]}回</p><h2><a href="/blog/{p['slug']}.html">{E(p['title'])}</a></h2>
          <p>{E(p['desc'])}</p>
          <ul class="post-tags">{''.join(f'<li>{E(t)}</li>' for t in p['tags'])}</ul>
        </div>
      </li>
''' for p in ps)
        path = f'/blog/{key}/'
        ld = {"@context": "https://schema.org", "@type": "CreativeWorkSeries", "name": sr['name'], "alternateName": sr['en'], "url": BASE + path,
              "inLanguage": "ja", "author": AUTHOR_REF, "description": sr['lead']}
        body = head(f"{sr['name']}（連載）", sr['lead'], path, [ld, crumbs_ld([('Home', '/'), ('Research Notes', '/blog/'), (sr['name'], path)])]) + header('blog') + page_header(
            f"Weekly Series · {sr['en']}", E(sr['name']), E(sr['lead']) + '　毎週更新。', [('Home', '/'), ('Research Notes', '/blog/'), (E(sr['name']), path)]) + f'''<main id="main">
  <div class="container" style="padding:3rem 1.5rem 4rem">
    <ul class="post-list">
{items}    </ul>
    <p style="margin-top:2rem"><a class="text-link" href="/blog/">研究ノート一覧へ</a></p>
  </div>
</main>
''' + footer()
        page(f'blog/{key}/index.html', body)


def build_blog():
    posts = sorted(POSTS, key=lambda p: p['date'], reverse=True)
    items = []
    for p in posts:
        tags = ''.join(f'<li>{E(t)}</li>' for t in p['tags'])
        items.append(f'''      <li class="post-item" data-series="{p.get('series', 'note')}">
        <time datetime="{p['date']}">{ja_date(p['date'])}</time>
        <div>
          {series_label(p)}<h2><a href="/blog/{p['slug']}.html">{E(p['title'])}</a></h2>
          <p>{E(p['desc'])}</p>
          <ul class="post-tags">{tags}</ul>
        </div>
      </li>''')
    blog_ld = {"@context": "https://schema.org", "@type": "Blog", "name": f"{NAME} Research Notes", "url": BASE + "/blog/", "inLanguage": "ja", "author": AUTHOR_REF,
               "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "datePublished": p['date'], "url": f"{BASE}/blog/{p['slug']}.html"} for p in posts]}
    body = head('Research Notes', f'{NAME}による研究ノート。設備投資意思決定、キャパシティ制約、人的資本投資、管理会計に関する研究成果と理論の解説。', '/blog/',
                [blog_ld, crumbs_ld([('Home', '/'), ('Research Notes', '/blog/')])]) + header('blog') + page_header(
        'Research Notes', '研究ノート', '研究プログラムの理論的背景と知見を、研究者・実務家に向けて解説します。', [('Home', '/'), ('Research Notes', '/blog/')]) + f'''<main id="main">
  <div class="container" style="padding:3rem 1.5rem 4rem">
{series_overview()}
    <h2 class="series-h">すべての記事</h2>
    <ul class="post-list">
{chr(10).join(items)}
    </ul>
  </div>
</main>
''' + footer()
    page('blog/index.html', body)
    build_series_pages(posts)
    build_companions(posts)

    for p in posts:
        path = f"/blog/{p['slug']}.html"
        with open(os.path.join(ROOT, 'src', 'posts', p['slug'] + '.html'), encoding='utf-8') as f:
            content = f.read()
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "description": p['desc'],
              "datePublished": p['date'], "dateModified": p['date'], "inLanguage": "ja", "author": AUTHOR_REF,
              "publisher": AUTHOR_REF, "mainEntityOfPage": BASE + path, "image": BASE + "/assets/img/og-image.png", "keywords": ', '.join(p['tags'])}
        tags = ' · '.join(E(t) for t in p['tags'])
        body = head(p['title'], p['desc'], path, [ld, crumbs_ld([('Home', '/'), ('Research Notes', '/blog/'), (p['title'], path)])], og_type='article') + header('blog') + f'''<main id="main">
  <article>
    <header class="article-head">
      <div class="container">
        <nav class="breadcrumb" aria-label="パンくずリスト"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Research Notes</a></li><li aria-current="page">{E(p['title'])}</li></ol></nav>
        <p class="eyebrow">{series_eyebrow(p)}{tags}</p>
        <h1>{E(p['title'])}</h1>
        <p class="standfirst">{E(p['desc'])}</p>
        <p class="byline">{NAME}（{SITE['affiliation']}）｜ <time datetime="{p['date']}">{ja_date(p['date'])}</time></p>
      </div>
    </header>
    <div class="article-body">
      <div class="container">
        <div class="prose">
{takeaway_html(p)}
{content}
{related_html(p)}
{series_nav(p, posts)}
        </div>
        <div class="author-box">
          <p style="margin:0"><strong style="color:var(--ink)">{NAME}</strong>　{SITE['affiliation']}。{SITE['identity']}に取り組んでいる。</p>
          <p style="margin:.8rem 0 0"><a class="text-link" href="/blog/">研究ノート一覧</a></p>
        </div>
      </div>
    </div>
  </article>
</main>
''' + footer()
        page(f"blog/{p['slug']}.html", body)

    def rfc(d):
        return format_datetime(datetime.strptime(d, '%Y-%m-%d').replace(tzinfo=timezone(timedelta(hours=9))))
    feed_items = ''.join(f'''    <item>
      <title>{E(p['title'])}</title>
      <link>{BASE}/blog/{p['slug']}.html</link>
      <guid>{BASE}/blog/{p['slug']}.html</guid>
      <pubDate>{rfc(p['date'])}</pubDate>
      <description>{E(p['desc'])}</description>
    </item>
''' for p in posts)
    page('blog/feed.xml', f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{NAME} Research Notes</title>
    <link>{BASE}/blog/</link>
    <description>{NAME}（{NAME_EN}）による研究ノート</description>
    <language>ja</language>
    <atom:link href="{BASE}/blog/feed.xml" rel="self" type="application/rss+xml"/>
{feed_items}  </channel>
</rss>
''')


def build_companions(posts):
    """設問の解答例など、記事に付随するページ。一覧・連載ナビ・RSS・サイトマップには載せない。"""
    by_slug = {p['slug']: p for p in posts}
    for c in COMPANIONS:
        parent = by_slug.get(c['parent'])
        if not parent:
            continue
        path = f"/blog/{c['slug']}.html"
        ppath = f"/blog/{parent['slug']}.html"
        with open(os.path.join(ROOT, 'src', 'posts', c['slug'] + '.html'), encoding='utf-8') as f:
            content = f.read()
        ld = {"@context": "https://schema.org", "@type": "WebPage", "name": c['title'], "description": c['desc'],
              "inLanguage": "ja", "author": AUTHOR_REF, "isPartOf": {"@type": "BlogPosting", "headline": parent['title'], "url": BASE + ppath}}
        body = head(c['title'], c['desc'], path, [ld, crumbs_ld([('Home', '/'), ('Research Notes', '/blog/'), (parent['title'], ppath), ('解答例', path)])], og_type='article') + header('blog') + f'''<main id="main">
  <article>
    <header class="article-head">
      <div class="container">
        <nav class="breadcrumb" aria-label="パンくずリスト"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Research Notes</a></li><li><a href="{ppath}">{E(parent['title'])}</a></li><li aria-current="page">解答例</li></ol></nav>
        <p class="eyebrow">{series_eyebrow(parent)}解答例</p>
        <h1>{E(c['title'])}</h1>
        <p class="standfirst">{E(c['desc'])}</p>
        <p class="byline">{NAME}（{SITE['affiliation']}）｜ <time datetime="{c['date']}">{ja_date(c['date'])}</time></p>
      </div>
    </header>
    <div class="article-body">
      <div class="container">
        <div class="prose">
{content}
        </div>
      </div>
    </div>
  </article>
</main>
''' + footer()
        page(f"blog/{c['slug']}.html", body)


def build_misc():
    body = head('ページが見つかりません', 'お探しのページは見つかりませんでした。', '/404.html', robots='noindex') + header('') + page_header(
        '404 Not Found', 'ページが見つかりません', 'お探しのページは移動または削除された可能性があります。') + '''<main id="main">
  <div class="container" style="padding:3rem 1.5rem 5rem"><a class="btn primary" href="/">ホームへ戻る</a></div>
</main>
''' + footer()
    page('404.html', body)
    page('profile.html', f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="UTF-8"><title>{NAME} | CV</title><meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}/cv.html"><meta http-equiv="refresh" content="0; url=/cv.html"></head>
<body><p><a href="/cv.html">CV ページへ移動しました</a></p></body></html>
''')
    urls = [('/', '1.0'), ('/research.html', '0.9'), ('/publications.html', '0.9'), ('/working-papers.html', '0.9'),
            ('/projects.html', '0.7'), ('/teaching.html', '0.6'), ('/cv.html', '0.8'), ('/blog/', '0.7'), ('/contact.html', '0.5')]
    urls += [(f"/blog/{p['slug']}.html", '0.6') for p in POSTS]
    urls += [(f"/blog/{k}/", '0.6') for k in SERIES]
    sm = ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{SITE["updated"]}</lastmod><priority>{pr}</priority></url>\n' for u, pr in urls)
    page('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    page('robots.txt', f'User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {BASE}/sitemap.xml\n')
    page('favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0F172A"/><rect x="0" y="56" width="64" height="8" fill="#7C3AED"/><text x="32" y="40" font-family="Georgia, serif" font-size="26" font-weight="700" fill="#fff" text-anchor="middle">KS</text></svg>\n')


if __name__ == '__main__':
    build_home(); build_research(); build_publications(); build_working_papers(); build_projects()
    build_teaching(); build_cv(); build_contact(); build_blog(); build_misc()
    res = migrate.write_report(DATA, network='--no-network' not in sys.argv)
    print(f'Build complete. Migrated {res["coverage"][0]}/{res["coverage"][1]} records; '
          f'broken internal links: {len(res["broken"])}; duplicate IDs: {len(res["dup_ids"])}. See migration_report.md')
