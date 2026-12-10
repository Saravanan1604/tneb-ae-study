"""Build the TNPSC AE (EEE, code 400) book: one 'Start here' volume + 10 unit volumes, as HTML, then PDF.
Usage: python3 tools/tnpsc/build.py [OUT_HTML_DIR]   (then: node tools/tnpsc/print.js OUT_HTML_DIR tnpsc)"""
import json, os, re, sys, html, base64, collections
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'tools/tnpsc/out'))
os.makedirs(OUT + '/i', exist_ok=True)
J = lambda p: json.load(open(os.path.join(ROOT, p)))
U = J('data/u.json'); IX = J('data/index.json')
TNAME = {t['id']: t['t'] for t in IX['T']}
T2U = {t: u['n'] for u in UNITS for t in u['topics']}
esc = html.escape

# ---------- images ----------
_cache = {}
QN = re.compile(r'^Q\d+\.\s*')
def crop(src, box, name, q=82, trim=False):
    out = f'{OUT}/i/{name}.jpg'
    if not os.path.exists(out):
        if src not in _cache:
            if len(_cache) > 3: _cache.clear()
            _cache[src] = Image.open(os.path.join(ROOT, src)).convert('RGB')
        im = _cache[src].crop(box)
        if trim:   # drop blank rows at the bottom
            from PIL import ImageChops
            bb = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).point(lambda v: 255 if v > 18 else 0).getbbox()
            if bb: im = im.crop((0, 0, im.width, min(im.height, bb[3] + 12)))
        im.save(out, quality=q, optimize=True)
    return f'i/{name}.jpg'

def sheet_crop(ch_sheets, sp, name, trim=False):
    s, y, w, h = sp
    src = crop(ch_sheets[s][0], (0, y, w, y + h), name, trim=trim)
    if trim: w, h = Image.open(f'{OUT}/{src}').size
    return src, w, h

# ---------- textbook maths styling: italic single-letter variables in formulas ----------
def mathify(h):
    parts = re.split(r'(<[^>]+>)', h or '')
    def var(m):
        pre = m.string[:m.start()]
        if re.search(r'\d\s*$', pre): return m.group(0)          # 220 V -> unit, keep upright
        if m.group(1) in 'aA' and re.match(r'\s+[a-z]{2,}', m.string[m.end():]): return m.group(0)   # the article 'a'
        return f'<i>{m.group(1)}</i>'
    for k, p in enumerate(parts):
        if p.startswith('<'): continue
        parts[k] = re.sub(r'(?<![A-Za-z0-9&#;])([A-Za-zα-ωϕ])(?![A-Za-z0-9;])', var, p)
    return ''.join(parts)

def fix_split(lines):
    # source glitch: a fraction extracted as [numerator, 'text with a gap', denominator]
    if len(lines) == 3 and re.fullmatch(r'[\d.]+', lines[0].strip()) and re.fullmatch(r'[\d.]+', lines[2].strip()):
        fr = f'<span class="fr"><span>{lines[0].strip()}</span><span>{lines[2].strip()}</span></span>'
        m = lines[1]
        for gap in ('= =', '× =', '→ ='):
            if gap in m: return [m.replace(gap, f'{gap[0]} {fr} =', 1)]
        if m.startswith('= ×'): return ['= ' + fr + m[1:]]
        if m.startswith('='): return [fr + ' ' + m]
    return lines

# ---------- past questions ----------
NU = r'\d+(\.\d+)?\s*(V|A|Ω|ohm|W|kW|MW|kV|Hz|kVA|MVA|rpm|%|H|mH|µF|μF|F|pu|PU|p\.u|°|ms|km|C|N|Wb|T|J|kWh|VAR|dB|m³/s|m)\b'
def qtext(x): return re.sub('<[^>]+>', '', x.get('qh') or x.get('x', ''))
def isnum(x):
    t = qtext(x); st = ' '.join(h for k, h in x.get('sh', []) if k == 'st')
    nums = len(re.findall(r'(?<![A-Za-z])\d+(\.\d+)?', t.split('(A)')[0]))
    opts = re.findall(r'\(([A-D])\)\s*([-−]?\d[\d.]*)', t)
    verb = re.search(r'\b(calculate|find|determine|compute|what is the value|the value of|will be|is equal to)\b', t, re.I)
    return len(opts) >= 3 or len(re.findall(NU, t)) >= 2 or bool(verb and nums >= 2) or len(re.findall(r'=\s*[-−]?\d', st)) >= 2

PYQ = collections.defaultdict(list)       # unit -> [(topic or 'moved', q)]
OUTSIDE = []
for x in U:
    if x.get('ex') not in ('TNPSC', 'TANGEDCO'): continue
    t = x['t']; un = T2U.get(t); tp = t
    if un is None:
        if x['ex'] != 'TNPSC': continue        # TANGEDCO maths/mechanics/thermo/chemistry: outside the Code 400 syllabus
        un = MOVE.get(t)
        for k, v in MOVE_SB.items():
            if (x.get('sb') or '').startswith(k): un = v
        tp = 'moved'
        if un is None: OUTSIDE.append(x); continue
    if un == 6 and re.search(RENEW_KW, qtext(x) + ' ' + (x.get('sb') or ''), re.I):
        un, tp = 10, 'moved'
    PYQ[un].append((tp, x))

def pyq_html(x, name):
    f, W, H, y, w, h = x['qs']
    src = crop(f, (0, y, w, y + h), name)
    ex = 'tn' if x['ex'] == 'TNPSC' else 'tg'
    rows = []
    for k, v in x.get('sh', []):
        if k == 'ans': continue
        cls = {'st': 'st', 'why': 'why', 'mis': 'mis', 'tw': 'tw'}.get(k, 'st')
        v = re.sub(r'(?<![A-Za-z])([A-Za-zφωθ])_\{?([A-Za-z0-9]{1,4})\}?', r'\1<sub>\2</sub>', v)
        rows.append(f'<div class="s-{cls}">{v}</div>')
    kind = 'Numerical' if isnum(x) else 'Theory'
    return (f'<div class="pq"><div class="pqh"><span class="kind k{kind[0]}">{kind}</span>'
            f'<span class="sb">{esc(x.get("sb") or "")}</span></div><img class="qimg" src="{src}" style="aspect-ratio:{w}/{h}">'
            f'<div class="ans">✔ {x.get("ans") or "—"}</div><div class="sol">{"".join(rows)}</div></div>')

# ---------- shared CSS ----------
FONT = os.path.join(os.path.dirname(__file__), 'fonts')
def ff(fam, file, wt, st, rng=''):
    return f"@font-face{{font-family:'{fam}';src:url('file://{FONT}/{file}.woff2');font-weight:{wt};font-style:{st};{rng}}}"
CSS = ''.join([
  ff('STIX', 'stix-two-text-latin-400-normal', 400, 'normal'), ff('STIX', 'stix-two-text-latin-400-italic', 400, 'italic'),
  ff('STIX', 'stix-two-text-latin-700-normal', 700, 'normal'), ff('STIX', 'stix-two-text-latin-700-italic', 700, 'italic'),
  ff('STIX', 'stix-two-text-greek-400-normal', 400, 'normal'), ff('STIX', 'stix-two-text-greek-400-italic', 400, 'italic'),
  ff('STIX', 'stix-two-text-greek-700-normal', 700, 'normal'), ff('STIXM', 'noto-serif-math-400-normal', 400, 'normal'),
  ff('Tamil', 'noto-sans-tamil-tamil-400-normal', 400, 'normal'), ff('Tamil', 'noto-sans-tamil-tamil-700-normal', 700, 'normal'),
]) + open(os.path.join(os.path.dirname(__file__), 'book.css')).read()

def page(title, body, col):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title>'
            f'<style>{CSS}:root{{--u:{col}}}</style></head><body>{body}</body></html>')

def li(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def bars(rows, mx, col='var(--u)', suf=''):
    return '<div class="bars">' + ''.join(
        f'<div class="bar"><span class="bl">{l}</span><span class="bt"><span style="width:{100*v/mx:.0f}%;background:{c or col}"></span></span><b>{v}{suf}</b></div>'
        for l, v, c in rows) + '</div>'

SHORT = {1: 'Circuits', 2: 'Fields', 3: 'Measurements', 4: 'Control', 5: 'Machines', 6: 'Power Systems', 7: 'Analog & Digital', 8: 'Power Electronics', 9: 'Processors & Comm', 10: 'Renewable'}
# ---------- per-unit stats ----------
STAT = {}
for un in UNITS:
    qs = [x for _, x in PYQ[un['n']] if x['ex'] == 'TNPSC']
    STAT[un['n']] = dict(tn=len(qs), tg=len(PYQ[un['n']]) - len(qs),
                         num=round(100 * sum(map(isnum, qs)) / max(1, len(qs))))

# ---------- a topic chapter ----------
def chapter(un, ci, t):
    d = J(f'data/t/{t}.json'); ch = d.get('ch') or {}; sh = d['sheets']; n = un['n']
    tag = f'{n}.{ci}'; nm = TNAME.get(t, t)
    pq = [x for tp, x in PYQ[n] if tp == t]
    tn = sum(x['ex'] == 'TNPSC' for x in pq)
    o = [f'<section class="chap"><div class="chead"><div class="cno">Chapter {tag}</div><h2>{esc(nm)}</h2>'
         f'<div class="csub">{esc(ch.get("sub") or "")}</div><div class="chips">'
         f'<span>📝 {tn} TNPSC questions in this chapter</span>'
         + (f'<span>{esc(" · ".join(ch["priority"]))}</span>' if ch.get('priority') else '') + '</div></div>']
    if ch.get('takeaway'):
        o.append(f'<div class="box key"><b>In one line</b><p class="m">{mathify(ch["takeaway"])}</p></div>')
    sec = 0
    def H(title, ta=''):
        nonlocal sec; sec += 1
        return f'<h3><span>{tag}.{sec}</span> {title}{f" <em class=ta>{ta}</em>" if ta else ""}</h3>'
    if ch.get('diagrams'):
        o.append(H('See it – diagrams', 'படம் பார்'))
        for k, g in enumerate(ch['diagrams'], 1):
            if not g.get('sp'): continue
            src, w, h = sheet_crop(sh, g['sp'], f'{t}-d{k}')
            qa = f'<div class="qq">Quick check: {g["qq"]} <b>→ {g["qa"]}</b></div>' if g.get('qq') else ''
            o.append(f'<figure><img src="{src}" style="aspect-ratio:{w}/{h}"><figcaption><b>Fig {tag}.{k}</b> {esc(g.get("title",""))}. '
                     f'<span>{g.get("cap","")}</span>{qa}</figcaption></figure>')
    if ch.get('keys'):
        o.append(H('Key formulas explained'))
        for k, kf in enumerate(ch['keys'], 1):
            im = kf.get('img') or {}
            img = ''
            if im.get('sp'):
                src, w, h = sheet_crop(sh, im['sp'], f'{t}-k{k}')
                img = f'<img class="kimg" src="{src}" style="aspect-ratio:{w}/{h};width:{min(100, w/7.2):.0f}%">'
            title = re.sub(r'^Key formula explained( — )?', '', kf.get('title', '')) or 'Formula'
            fl = ''.join(f'<tr style="background:{f[2] if len(f) > 2 else "#fff"}"><th>{esc(f[0].rstrip(",:"))}</th><td>{f[1]}</td></tr>' for f in kf.get('fields', []))
            o.append(f'<div class="kf"><div class="kft">{title}</div>{img}<table class="kv">{fl}</table></div>')
    if ch.get('formulas'):
        o.append(H('Formula sheet', 'சூத்திரங்கள்'))
        o.append('<div class="fgrid">' + ''.join(
            f'<div class="fc"><div class="fn">{f["name"]}</div>' + ''.join(f'<div class="{"ff" if re.search(r"[=∝≈<>]|class=.fr", z) else "ffp"}">{mathify(z)}</div>' for z in f.get('f', []))
            + ''.join(f'<div class="fno">{z}</div>' for z in f.get('notes', [])) + '</div>' for f in ch['formulas']) + '</div>')
    if ch.get('tables'):
        o.append(H('Compare at a glance'))
        for tb in ch['tables']:
            o.append(f'<table class="ct"><caption>{tb.get("title","")}</caption><tr>' + ''.join(f'<th>{c}</th>' for c in tb.get('head', [])) + '</tr>'
                     + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in tb.get('rows', [])) + '</table>')
    if ch.get('terms'):
        o.append(H('Words to know'))
        o.append('<dl class="terms">' + ''.join(f'<dt>{x["term"]}</dt><dd>{x["mean"]}</dd>' for x in ch['terms']) + '</dl>')
    if ch.get('why'):
        o.append(H('Why it happens'))
        o.append('<div class="why">' + ''.join(f'<div><span class="c">{mathify(x["cause"])}</span><span class="e">{x["effect"]}</span></div>' for x in ch['why']) + '</div>')
    if ch.get('mistakes') or ch.get('notes9'):
        o.append(H('Common mistakes and traps'))
        o.append('<div class="mist">' + ''.join(f'<div><span class="x">✗ {x["m"]}</span><span class="ok">✓ {x["c"]}</span></div>' for x in ch.get('mistakes') or []) + '</div>')
        if ch.get('notes9'): o.append(f'<div class="box note"><b>Remember</b><p>{ch["notes9"]}</p></div>')
    sums = (ch.get('sums') or []) + (ch.get('ratio') or [])
    if sums:
        o.append(H('Solved examples', 'தீர்க்கப்பட்ட கணக்குகள்'))
        for s in sums:
            st = ''.join(f'<div class="step"><span>{a}</span><div>{"<br>".join(mathify(z) for z in fix_split(b))}</div></div>' for a, b in s.get('steps', []))
            tr = f'<div class="trap">⚠ {s["trap"]}</div>' if s.get('trap') else ''
            o.append(f'<div class="sum"><div class="sumt">{s["title"]}</div>{st}{tr}</div>')
    if ch.get('mcqs'):
        o.append(H('Try these', 'பயிற்சி'))
        o.append('<ol class="mcq">' + ''.join(
            f'<li><b>{QN.sub("", m["q"])}</b><div class="op">' + ''.join(f'<span>{p}</span>' for p in m.get('opts', []))
            + f'</div><div class="ma">{m.get("ans","")}</div></li>' for m in ch['mcqs']) + '</ol>')
    if ch.get('tamil'):
        o.append(H('தமிழில் புரிந்து கொள்ளுங்கள்', 'Tamil story pages'))
        for k, tp in enumerate(ch['tamil'], 1):
            if not tp.get('sp'): continue
            src, w, h = sheet_crop(sh, tp['sp'], f'{t}-t{k}', trim=True)
            o.append(f'<figure class="tamil"><img src="{src}" style="aspect-ratio:{w}/{h}"></figure>')
    if pq:
        o.append(H(f'Past questions – TNPSC and TANGEDCO ({len(pq)})', 'முந்தைய வினாக்கள்'))
        ps = [pyq_html(x, f'q{x["id"]}') for x in pq]
        o[-1] = ('<div class="keep">' + o[-1] + '<p class="hint">Cover the answer, try it in under a minute, then read the solution. Theory/Numerical tag is our estimate.</p>' + ps[0] + '</div>')
        o += ps[1:]
    o.append('</section>')
    return '\n'.join(o)

# ---------- a unit volume ----------
def unit_vol(un):
    n = un['n']; s = STAT[n]
    names = [TNAME.get(t, t) for t in un['topics']]
    cover = (f'<section class="cover" style="--u:{un["col"]}"><div class="vol">TNPSC AE · Electrical & Electronics (Code 400) · Volume {n}</div>'
             f'<div class="un">Unit {n}</div><h1>{un["name"]}</h1>'
             f'<div class="tiles"><div><b>{un["q"]}</b>questions in the official pattern</div>'
             f'<div><b>{min(un["act"])}–{max(un["act"])}</b>actually asked in the last 4 papers</div>'
             f'<div><b>{s["tn"]}</b>TNPSC past questions solved here</div><div><b>{100-s["num"]}%</b>theory · {s["num"]}% numerical</div></div>'
             f'<div class="toc"><b>Inside</b><ol><li>Syllabus checklist and how to approach</li><li>Formula page (whole unit)</li>'
             + ''.join(f'<li>Chapter {n}.{i}: {esc(x)}</li>' for i, x in enumerate(names, 1))
             + (f'<li>More past questions for this unit</li>' if any(tp == 'moved' for tp, _ in PYQ[n]) else '')
             + '</ol></div><div class="foot">Built 10 Dec 2026 from the TNEB AE Study Site, TNPSC Notification 14/2026 and the topic-wise workbook. Answers follow the official keys where available.</div></section>')
    act = bars([(p, v, None) for p, v in zip(['Oct 2024', 'Aug 2025', 'Mar 2026', 'Aug 2026'], un['act'])] + [('Official', un['q'], '#94a3b8')], max(un['act'] + [un['q']]))
    gaps = GAPS.get(n, [])
    front = (f'<section class="front"><h2 class="uh">Unit {n} – Syllabus checklist</h2>'
             f'<div class="box syl"><b>Official syllabus (Notification 14/2026)</b><p>{un["syl"]}</p></div>'
             f'<p class="hint">Every item above is covered in Chapters {n}.1–{n}.{len(names)}'
             + (f', and the light ones are in “Extra notes” below.' if gaps else '.') + '</p>'
             f'<div class="two"><div><h3 class="plain">Questions per paper</h3>{act}<p class="hint">Counts from the Tamil topic-wise workbook in your Drive.</p></div>'
             f'<div><h3 class="plain">How to approach this unit</h3>{li(un["how"])}</div></div>')
    if gaps:
        front += '<h3 class="plain">Extra notes for syllabus items</h3>' + ''.join(
            f'<div class="box gap"><b>{a}</b>{li([mathify(z) if "=" in z else z for z in b])}</div>' for a, b in gaps)
    front += '</section>'
    # formula page: every formula of the unit, compact
    fp = [f'<section class="fpage"><h2 class="uh">Unit {n} – Formula page <span class="ta">சூத்திரப் பக்கம்</span></h2><div class="fcols">']
    for i, t in enumerate(un['topics'], 1):
        ch = J(f'data/t/{t}.json').get('ch') or {}
        if not ch.get('formulas'): continue
        fp.append(f'<div class="fgrp"><h4>{n}.{i} {esc(TNAME.get(t, t))}</h4>' + ''.join(
            f'<div class="fl"><span class="fln">{f["name"]}</span> {" · ".join(mathify(z) for z in f.get("f", []))}</div>' for f in ch['formulas']) + '</div>')
    fp.append('</div></section>')
    chaps = [chapter(un, i, t) for i, t in enumerate(un['topics'], 1)]
    moved = [x for tp, x in PYQ[n] if tp == 'moved']
    if moved:
        chaps.append(f'<section class="chap"><h3><span>{n}.+</span> More past questions for this unit ({len(moved)})</h3>'
                     '<p class="hint">These were filed under other topics on the study site but belong to this unit\'s syllabus.</p>'
                     + ''.join(pyq_html(x, f'q{x["id"]}') for x in moved) + '</section>')
    return page(f'TNPSC AE EEE · Unit {n} · {un["name"]}', cover + front + ''.join(fp) + '\n'.join(chaps), un['col'])

# ---------- start-here volume ----------
DEC = [("Fri 12 Dec", "Power Systems 1"), ("Sun 14 Dec", "Power Systems 2"), ("Mon 15 Dec", "Paper I: GS + Aptitude"), ("Tue 16 – Wed 17 Dec", "Electrical Circuits"),
       ("Fri 19 Dec", "Transformers"), ("Sat 20 Dec", "Induction motors"), ("Sun 21 – Mon 22 Dec", "Renewable Energy (Unit 10)"), ("Tue 23 Dec", "Synchronous + DC machines"),
       ("Wed 24 Dec", "General Studies"), ("Thu 25 Dec", "Timed past Paper II – 100 questions"), ("Tue 30 Dec", "Electric & Magnetic Fields"), ("Wed 31 Dec", "Measurements"),
       ("Thu 1 Jan", "Control Systems"), ("Sat 3 Jan", "Review: weak topics + wrong answers"), ("by Fri 2 Jan", "Finish the application (last date 6 Jan 2027)")]
def start_vol():
    col = '#0f766e'
    o = [f'<section class="cover" style="--u:{col}"><div class="vol">TNPSC Combined Technical Services · Assistant Engineer (Electrical)</div>'
         f'<div class="un">Volume 0</div><h1>Start here</h1><p class="lead">Your exam, the toppers\' method, the plan, Paper I, and where to get help.</p>'
         f'<div class="tiles"><div><b>200</b>MCQs in Paper II (EEE)</div><div><b>300</b>marks · 1.5 each</div><div><b>~70%</b>theory · ~30% numerical</div><div><b>450</b>marks decide your rank</div></div>'
         '<div class="toc"><b>The set (11 PDFs)</b><ol start="0"><li>Start here (this book)</li>'
         + ''.join(f'<li>Unit {u["n"]}: {u["name"]}</li>' for u in UNITS) + '</ol></div>'
         '<div class="foot">Made for Saravanan · 10 Dec 2026. Facts on the exam are from TNPSC Notification 14/2026. Where something is an estimate, it says so.</div></section>']
    o.append('<section><h2 class="uh">1. The exam in one page <span class="ta">தேர்வு ஒரு பக்கத்தில்</span></h2><table class="ct">'
             + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in EXAM) + '</table>'
             f'<h3 class="plain">Is it mostly theory?</h3><div class="box key"><p>{THEORY_NOTE}</p></div>'
             + bars([(f'U{u["n"]} {SHORT[u["n"]]}', STAT[u['n']]['num'], u['col']) for u in UNITS], 100, suf='%')
             + '<p class="hint">Bar = share of numerical questions in that unit\'s TNPSC past questions (our count).</p></section>')
    o.append('<section><h2 class="uh">2. Where the 200 questions come from</h2>'
             '<table class="ct"><tr><th>Unit</th><th>Official</th><th>Oct 24</th><th>Aug 25</th><th>Mar 26</th><th>Aug 26</th><th>Numerical</th></tr>'
             + ''.join(f'<tr><td><span class="dot" style="background:{u["col"]}"></span>{u["n"]}. {u["name"]}</td><td><b>{u["q"]}</b></td>'
                       + ''.join(f'<td>{a}</td>' for a in u['act']) + f'<td>{STAT[u["n"]]["num"]}%</td></tr>' for u in UNITS)
             + '</table><p class="hint">Actual counts are from the topic-wise workbook in Drive; a paper can total slightly over or under 200 because some questions fit two units.</p>'
             '<div class="box note"><b>What this means</b>' + li([
                 'Machines (26–34) and Renewable (19–25) are asked as much as or more than the official count – give them extra time.',
                 'Power Systems is officially the biggest (30) and the TNEB job itself – the toppers put it first.',
                 'Renewable Energy (25) is not in GATE – this is where TNPSC rankers pull ahead of GATE-only students.',
                 'Do not leave any unit: Processors & Communication is officially 10 but was asked up to 19 times.']) + '</div></section>')
    o.append('<section><h2 class="uh">3. How the toppers prepared <span class="ta">வென்றவர்கள் எப்படி படித்தார்கள்</span></h2>'
             '<p>From 11 complete interviews of selected TNPSC AE (Electrical) candidates (Saral Talks, reviewed 9 Dec 2026). Ranks are what they said, not checked.</p>'
             '<h3 class="plain">What almost all of them did</h3>' + bars([(a, b, None) for a, b in THEMES], 11)
             + '<p class="hint">Number of the 11 toppers who said it.</p><table class="ct sm"><tr><th>#</th><th>Topper</th><th>Rank</th><th>Situation</th><th>Method</th></tr>'
             + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in TOPPERS) + '</table>'
             '<div class="two"><div class="box mistb"><b>Mistakes they warned about</b>' + li(MISTAKES) + '</div>'
             '<div class="box key"><b>The method, in 6 steps</b><ol><li>Read the syllabus unit; learn the theory once at medium depth.</li>'
             '<li>Make a one-page formula and fact sheet (this book has one per unit).</li><li>Solve every past question of that unit – explain why each wrong option is wrong.</li>'
             '<li>Do a 5-minute revision after every 1–2 topics, and a weekly revision.</li><li>Paper I every day: GS from TN school books + 5 aptitude problems.</li>'
             '<li>Last month: timed papers (54 s per question) and only revision – no big new topics in the last week.</li></ol></div></div></section>')
    o.append('<section><h2 class="uh">4. Your plan <span class="ta">உங்கள் திட்டம்</span></h2>'
             '<p>Fits S1/S3 shifts (study 6 pm), S2 (9.30 am) and off days (10 am). The December sessions are on your dashboard (tag <b>tnpsc</b>).</p>'
             '<div class="two"><div><h3 class="plain">December – the first pass</h3><table class="ct sm">' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in DEC) + '</table></div>'
             '<div><h3 class="plain">Then 12 weeks, ~20 hours a week</h3><table class="ct sm"><tr><th>Wk</th><th>Focus</th><th>Hours</th></tr>'
             + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in WEEKS) + '</table></div></div>'
             '<div class="box note"><b>Every week</b>' + li(['3 Paper I sessions (GS 1 h + aptitude 25 min) alongside the technical units.',
               'One timed block of 50 past questions; write every wrong answer in an error notebook.', 'Sunday: revise the week\'s formula pages.',
               'When the exam date is announced, stretch or squeeze this plan – keep the last 3 weeks for revision and full papers.']) + '</div></section>')
    tam = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in PAPER1['tamil'])
    gs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in PAPER1['gs'] + PAPER1['apt'])
    o.append('<section><h2 class="uh">5. Paper I – Tamil, GS and Aptitude</h2><div class="two">'
             f'<div><h3 class="plain">Part A Tamil (qualify: 60/150)</h3><table class="ct sm"><tr><th>Area</th><th>Qs</th></tr>{tam}</table></div>'
             f'<div><h3 class="plain">Parts B + C (count in your total)</h3><table class="ct sm"><tr><th>Area</th><th>Qs</th></tr>{gs}</table></div></div>'
             '<div class="box key"><b>How to approach Paper I</b>' + li([
               'Tamil is only qualifying, but you must pass it – do 2 past Tamil papers before the exam; grammar (25) and literature (15) carry the most.',
               'GS: TN school books (6th–12th) for science, history and polity; TN economy and administration (20) and TN history and culture (20) are 40 of the 75.',
               'Aptitude (25): 5 problems a day – percentages, ratio, time and work, simple interest, number series, LCM/HCF. Toppers aimed for 20+ here.',
               'Paper I is on an OMR sheet: never leave a bubble blank (−0.5); shade E when you do not know.']) + '</div></section>')
    o.append('<section><h2 class="uh">6. Where to get help <span class="ta">உதவி எங்கே</span></h2><table class="ct">'
             + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in HELP) + '</table>'
             '<div class="box note"><b>Ask Claude as a tutor</b><p>“Explain [topic] from the TNPSC AE Code 400 syllabus in simple English with one Tamil line, then give 5 MCQs like the TNPSC papers, one at a time.”</p></div>'
             '<h3 class="plain">How to use this book</h3>' + li([
               'Each unit volume opens with the official syllabus, the question counts, how to approach it and a one-page formula sheet.',
               'Each chapter: diagrams → key formulas → formula sheet → tables → words → why → mistakes → solved examples → practice → Tamil story pages → past questions.',
               'Past questions are tagged Theory or Numerical and show the answer and a short solution.',
               'The same material is in the study app under TNPSC, with day/night mode and read-aloud.'])
             + (f'<p class="hint">{len(OUTSIDE)} past TNPSC question(s) were outside the written syllabus and are left out: '
                + '; '.join(esc(qtext(x)[:70]) for x in OUTSIDE) + '.</p>' if OUTSIDE else '') + '</section>')
    return page('TNPSC AE EEE · Start here', ''.join(o), col)

if __name__ == '__main__':
    open(f'{OUT}/U00.html', 'w').write(start_vol())
    for un in UNITS:
        open(f'{OUT}/U{un["n"]:02d}.html', 'w').write(unit_vol(un)); print('unit', un['n'], STAT[un['n']], len(PYQ[un['n']]))
    json.dump({'units': [dict(n=u['n'], name=u['name'], short=SHORT[u['n']], q=u['q'], act=u['act'], col=u['col'], topics=u['topics'], how=u['how'], syl=u['syl'], **STAT[u['n']]) for u in UNITS],
               'exam': EXAM, 'theory': THEORY_NOTE, 'themes': THEMES, 'mistakes': MISTAKES, 'help': HELP, 'weeks': WEEKS, 'dec': DEC,
               'gaps': {str(k): v for k, v in GAPS.items()},
               'moved': {str(k): [x['id'] for tp, x in PYQ[k] if tp == 'moved'] for k in PYQ}},
              open(f'{OUT}/tnpsc.json', 'w'), ensure_ascii=False)
    print('outside syllabus:', [x['id'] for x in OUTSIDE])
