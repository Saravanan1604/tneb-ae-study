"""Data for the separate TNPSC AE app (tnpsc-app/) and the unit review PDFs.
For one unit it gathers, per syllabus item:
  warm-up card, reading material (chapter diagrams, formulas, tables, terms, why, mistakes, TNEB solved sums),
  key concepts merged from TNPSC + TNEB + GATE 1-mark questions, and four question pools:
  tn = TNPSC past questions (with A–D explanations), tneb = TNEB/TANGEDCO past + TNEB book MCQs,
  gate = GATE 1-mark MCQs (theory, or a one/two-step sum), ese = ESE/APGENCO theory MCQs.
Usage: python3 tools/tnpsc/app_data.py 5"""
import json, os, re, sys, html, importlib, collections
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(HERE, 'units')]
from content import UNITS, MOVE, MOVE_SB
from build import isnum, qtext   # same theory/numerical rule as the PDF book
APP = os.path.join(ROOT, 'tnpsc-app')
J = lambda p: json.load(open(os.path.join(ROOT, p)))
plain = lambda s: html.unescape(re.sub('<[^>]+>', '', s or '')).strip()

_img = {}

def _clean(o):
    """Drop the source book's '☰ Contents' link text and un-escape <sub>/<sup> left escaped in sum titles."""
    if isinstance(o, dict): return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [_clean(v) for v in o]
    if not isinstance(o, str): return o
    o = re.sub(r'\s*☰ Contents', '', o)
    return re.sub(r'&lt;(/?su[bp])&gt;', r'<\1>', o)


def crop(src, y, w, h, name):
    out = f'{APP}/img/{name}.webp'
    if not os.path.exists(out):
        if src not in _img:
            if len(_img) > 3: _img.clear()
            _img[src] = Image.open(os.path.join(ROOT, src)).convert('RGB')
        _img[src].crop((0, y, w, y + h)).save(out, 'WEBP', quality=72, method=6)
    return [f'img/{name}.webp', w, h]

def build(n):
    U = next(u for u in UNITS if u['n'] == n)
    M = importlib.import_module(f'u{n:02d}'); TX = importlib.import_module(f'u{n:02d}_text')
    RX = {i[0]: re.compile(i[4], re.I) for i in M.ITEMS if i[4]}
    KW = [(k, RX[k]) for k in getattr(M, 'KW_ORDER', [i[0] for i in M.ITEMS]) if k in RX]
    OTHER = getattr(M, 'OTHER', None)                      # questions that belong to another unit
    SKIP_READ = getattr(M, 'SKIP_READ', None)              # reading notes outside the syllabus
    MOVE_OUT, TAKE = getattr(M, 'MOVE_OUT', None), getattr(M, 'TAKE', None)   # whole sub-topics that live in another unit
    TOPICS = list(getattr(M, 'TOPICS', U['topics'])) + [t for t in getattr(M, 'EXTRA_TOPICS', []) if t not in getattr(M, 'TOPICS', U['topics'])]
    def wanted(t, label, qid=''):
        hit = lambda R: bool(R) and qid not in R.get('keep', ()) and (qid in R['ids'] or bool(R['re'].search(label or '')))
        if TAKE and t in getattr(M, 'EXTRA_TOPICS', []): return hit(TAKE)
        return not hit(MOVE_OUT)
    SB = {s: i[0] for i in M.ITEMS for s in i[3]}
    PIN = getattr(M, 'PIN', {})
    KEY = getattr(TX, 'KEY', {})                            # corrected answer letter where the printed key is plainly a misprint
    PLACE = getattr(M, 'PLACE', [])                         # (regex, item) for reading notes the keywords misplace
    def item_of(t, sb, text, qid=''):
        if qid in PIN: return PIN[qid]
        if getattr(M, 'SB_FIRST', False) and sb in SB: return SB[sb]   # the study site's own sub-topic label wins
        for k, r in KW:
            if r.search(text or ''): return k
        return SB.get(sb) or M.DEFAULT.get(t) or M.ITEMS[0][0]
    os.makedirs(f'{APP}/img', exist_ok=True); os.makedirs(f'{APP}/data', exist_ok=True)
    items = {i[0]: dict(id=i[0], title=i[1], syl=i[2], part=i[0][0], warm=dict(zip(('what', 'hook', 'asks', 'idea'), TX.WARM[i[0]])),
                        read=collections.defaultdict(list), concepts=[], tn=[], tneb=[], gate=[], ese=[]) for i in M.ITEMS}
    Q = {}; seen_c = collections.defaultdict(dict)
    def concept(k, text, tag):
        t = plain(text); t = re.sub(r'^\d+\.\s*', '', t)
        if not t or len(t) < 12: return
        key = re.sub(r'\W+', '', t.lower())[:60]
        if key in seen_c[k]: seen_c[k][key]['s'].add(tag); return
        c = dict(t=t, s={tag}); seen_c[k][key] = c; items[k]['concepts'].append(c)

    # ---- redrawn textbook pictures (units/uNN_figs.py), shown first in each item ----
    try: FG = vars(importlib.import_module(f'u{n:02d}_figs'))
    except ModuleNotFoundError: FG = {}
    for k, figs in FG.get('ADD', {}).items():
        for g in figs:
            m = re.search(r'width="([\d.]+)pt" height="([\d.]+)pt"', open(os.path.join(APP, g['svg'])).read(2000))
            items[k]['read']['fig'].append(dict(img=[g['svg'], round(float(m.group(1))), round(float(m.group(2)))], title=g['title'], cap='',
                                                boxes=g['boxes'], bottom=g['bottom'], qq=g['qq'], qa=g['qa']))
    # ---- reading material from the study-site chapters ----
    for t in TOPICS:
        d = J(f'data/t/{t}.json'); ch = d.get('ch') or {}; sh = d['sheets']
        def place(text): return next((k for r, k in PLACE if re.search(r, text, re.I)), None) or item_of(t, None, text)
        for g in ch.get('diagrams') or []:
            if not g.get('sp'): continue
            s, y, w, h = g['sp']
            path = f'img/{t}-{g["i"]}.webp'
            if path in FG.get('DROP', ()) or not wanted(t, g.get('title', '')): continue
            items[FG.get('MOVE', {}).get(path) or place(g.get('title', '') + ' ' + g.get('cap', ''))]['read']['fig'].append(dict(img=crop(sh[s][0], y, w, h, f'{t}-{g["i"]}'), title=g.get('title', ''), cap=g.get('cap', ''), qq=g.get('qq', ''), qa=g.get('qa', '')))
        for f in ch.get('formulas') or []:
            if not wanted(t, f['name']) or (SKIP_READ and SKIP_READ.search(f['name'])): continue
            k = SB.get(f['name']) or place(f['name'] + ' ' + ' '.join(f.get('f', [])))
            items[k]['read']['f'].append(dict(name=f['name'], f=f.get('f', []), notes=[z for z in f.get('notes', []) if not re.match(r'(GATE|TNPSC|ESE|APGENCO)[^:]*PYQ', plain(z))]))
        for tb in ch.get('tables') or []:
            if not wanted(t, tb.get('title', '')): continue
            items[place(tb.get('title', ''))]['read']['tab'].append(tb)
        for x in ch.get('terms') or []:
            if wanted(t, x['term'] + ' ' + x['mean']): items[place(x['term'] + ' ' + x['mean'])]['read']['terms'].append([x['term'], x['mean']])
        for x in ch.get('why') or []:
            if wanted(t, x['cause'] + ' ' + x['effect']): items[place(x['cause'] + ' ' + x['effect'])]['read']['why'].append([x['cause'], x['effect']])
        for x in ch.get('mistakes') or []:
            if wanted(t, x['m'] + ' ' + x['c']): items[place(x['m'] + ' ' + x['c'])]['read']['mis'].append([x['m'], x['c']])
        for s in (ch.get('sums') or []) + (ch.get('ratio') or []):   # TNEB book solved sums
            if not wanted(t, s['title']): continue
            items[place(s['title'])]['read']['sums'].append(dict(title=s['title'], steps=s.get('steps', []), trap=s.get('trap', '')))

    # ---- past questions ----
    def opts_of(x):
        oh = x.get('oh') or []
        return [[a, re.sub(r'\s*\(E\)\s*Answer not known.*$', '', b)] for a, b in oh if a != 'E' and plain(b).strip() != 'Answer not known'] if len(oh) >= 4 else None   # D often carries '(E) Answer not known'
    # every TNPSC past question must be in the app: maths/physics-topic ones go to the unit the PDF book puts them in
    # (content.MOVE / MOVE_SB); ones outside the written syllabus are kept with a note instead of being dropped
    def moved_to(x):
        un = MOVE.get(x['t']); out = False
        for k, v in MOVE_SB.items():
            if (x.get('sb') or '').startswith(k): un, out = (v, False) if v else (3, True)
        return un, out
    for x in J('data/u.json'):
        t = x['t']
        if x['ex'] not in ('TNPSC', 'GATE', 'ESE', 'APGENCO'): continue
        outside = False
        if t not in TOPICS:
            if x['ex'] != 'TNPSC': continue
            un, outside = moved_to(x)
            if un != n: continue
        text = qtext(x)
        if t in TOPICS:
            if OTHER and OTHER.search(text): continue
            if not wanted(t, x.get('sb') or text, x['id']):
                if x['ex'] == 'TNPSC' and getattr(M, 'KEEP_OUT_TNPSC', False) and MOVE_OUT and x['id'] in MOVE_OUT['ids']: outside = True
                else: continue
        if x['ex'] == 'GATE':
            if not (re.search(r'\b1 mark', x['src']) and x['ty'] == 'mcq'): continue          # 1-mark MCQs only
            if isnum(x) and sum(k == 'st' for k, _ in x.get('sh', [])) > 2: continue       # no long sums
        if x['ex'] in ('ESE', 'APGENCO') and (x['ty'] != 'mcq' or isnum(x)): continue     # theory MCQs only
        k = item_of(t, x.get('sb'), text, x['id'])
        f, W, H, y, w, h = x['qs']
        sol = [v for kk, v in x.get('sh', []) if kk in ('con', 'st')]
        why = next((v for kk, v in x.get('sh', []) if kk == 'why'), '')
        mis = next((v for kk, v in x.get('sh', []) if kk == 'mis'), '')
        if outside: mis = '<b>Note:</b> asked by TNPSC, but outside the written 2026 syllabus – know it, but give it low priority.' + (' ' + mis if mis else '')
        L = [l for l in x.get('L', []) if l != 'E']
        Q[x['id']] = dict(ex=x['ex'], src=x['src'], sb=x.get('sb') or '', img=crop(f, y, w, h, 'q' + x['id'].replace('.', '-')),
                          o=opts_of(x), L=L, ok=L.index(KEY.get(x['id']) or x['ok'][0]) if (KEY.get(x['id']) or (x['ok'] and x['ok'][0])) in L else -1,
                          ans=(f"({KEY[x['id']]}) – the printed key says {plain(x.get('ans'))}, a misprint" if x['id'] in KEY else plain(x.get('ans'))),
                          num=isnum(x), sol=sol, why=why, mis=mis, exp=TX.E.get(x['id']) if x['ex'] == 'TNPSC' else None)
        items[k][{'TNPSC': 'tn', 'GATE': 'gate'}.get(x['ex'], 'ese')].append(x['id'])
        tag = {'TNPSC': 'TNPSC', 'GATE': 'GATE 1-mark', 'ESE': 'ESE', 'APGENCO': 'APGENCO'}[x['ex']]
        first = next((v for kk, v in x.get('sh', []) if kk == ('con' if x['ex'] == 'GATE' else 'st')), '')
        if first: concept(k, first, tag)
    for x in J('data/q.json'):     # TNEB: TANGEDCO 2018 paper + TNEB book chapter MCQs + question bank
        if x['t'] not in TOPICS or (OTHER and OTHER.search(x['q'])) or not wanted(x['t'], x['q'], x['id']): continue
        k = item_of(x['t'], None, x['q'])
        lab = [re.match(r'\((\w)\)', o).group(1).upper() if re.match(r'\((\w)\)', o) else str(i + 1) for i, o in enumerate(x['o'])]
        wrong = {re.match(r'\((\w)\)', w).group(1).upper(): re.sub(r'^\(\w\)\s*', '', w) for w in x.get('wrong', []) if re.match(r'\((\w)\)', w)}
        exp = None
        if wrong or x.get('why'):
            exp = [('✓ ' + (x.get('why') or plain(x.get('ans')))) if i == x['r'] else wrong.get(l, '') for i, l in enumerate(lab)]
        Q[x['id']] = dict(ex='TNEB', src=x['src'], sb='', img=None, q=x['q'], o=[[l, re.sub(r'^\(\w\)\s*', '', o)] for l, o in zip(lab, x['o'])],
                          L=lab, ok=x['r'], ans=plain(x.get('ans')), num=False, sol=[], why=x.get('why', ''), mis='', exp=exp)
        items[k]['tneb'].append(x['id'])
        if x.get('why'): concept(k, x['why'], 'TNEB')
    for k, v in getattr(TX, 'NOTES', {}).items(): items[k]['read']['notes'] = v
    for it in items.values():
        it['concepts'] = [dict(t=c['t'], s=sorted(c['s'])) for c in it['concepts']]
        it['read'] = dict(it['read'])
    out = dict(n=n, name=U['name'], col=U['col'], q=U['q'], act=U['act'], syl=U['syl'], how=U['how'],
               parts=[dict(k=p, name=M.PART[p]) for p in M.ORDER], items=[items[i[0]] for i in M.ITEMS], Q=Q,
               gaps=__import__('content').GAPS.get(n, []))
    out = _clean(out)
    json.dump(out, open(f'{APP}/data/u{n:02d}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    cnt = collections.Counter(q['ex'] for q in Q.values())
    print(f'unit {n}: {len(Q)} questions {dict(cnt)}; items without TNPSC questions:', [i['id'] for i in out['items'] if not i['tn']])
    return out

def index():
    # summary of all 10 units for the app's home page; a unit is 'ready' once its data file exists
    from build import STAT
    out = []
    for u in UNITS:
        f = f'{APP}/data/u{u["n"]:02d}.json'
        d = json.load(open(f)) if os.path.exists(f) else None
        out.append(dict(n=u['n'], name=u['name'], col=u['col'], q=u['q'], act=u['act'], num=STAT[u['n']]['num'], ready=bool(d),
                        tn=sum(len(i['tn']) for i in d['items']) if d else STAT[u['n']]['tn'], nq=len(d['Q']) if d else 0))
    for n in (11, 12, 13):   # Paper I parts (tools/tnpsc/p1/paper1.py)
        f = f'{APP}/data/u{n}.json'
        if os.path.exists(f):
            d = json.load(open(f))
            out.append(dict(n=n, name='Paper I · ' + d['name'], col=d['col'], q=d['q'], act=d['act'], num=0, ready=True,
                            tn=sum(len(i['tn']) for i in d['items']), nq=len(d['Q'])))
    json.dump(dict(units=out), open(f'{APP}/data/units.json', 'w'), ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    for a in sys.argv[1:]: build(int(a))
    index()
