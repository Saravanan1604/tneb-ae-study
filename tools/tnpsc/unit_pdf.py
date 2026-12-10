"""Unit review PDF in the TNEB AE book look (tneb.css), built from tnpsc-app/data/uNN.json.
Every syllabus item gets: warm-up, pictures, formulas (with Where/Tip cards), key points from past papers,
key words, why, compare & revise, extra notes, TNEB solved sums, TNPSC questions with all 4 options explained,
and practice (TNEB / GATE 1-mark / ESE / APGENCO).
Usage: python3 tools/tnpsc/unit_pdf.py 5 OUT_DIR   (then: node tools/tnpsc/print_unit.js OUT_DIR/U05.html OUT.pdf "Unit 5: Electrical Machines")"""
import json, os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from build import mathify, fix_split, CSS as BOOK_CSS
APP = os.path.join(ROOT, 'tnpsc-app')
esc = html.escape
FONTS = BOOK_CSS[:BOOK_CSS.index('@page')]          # the @font-face rules (STIX, Tamil)
CSS = FONTS + open(os.path.join(HERE, 'tneb.css')).read()
BULB = ('<svg class="bulb" viewBox="0 0 48 48"><g stroke="#1b2a4a" stroke-width="2.2" stroke-linecap="round">'
        '<path d="M24 3v5M8 10l3.5 3.5M40 10l-3.5 3.5M3 25h5M40 25h5"/></g><circle cx="24" cy="25" r="11" fill="#ffd84d" stroke="#1b2a4a" stroke-width="2.2"/>'
        '<rect x="18.5" y="35" width="11" height="8" rx="2" fill="#9aa7bd" stroke="#1b2a4a" stroke-width="2.2"/></svg>')
SUBS = lambda v: re.sub(r'(?<![A-Za-z])([A-Za-zφωθδ])_\{?([A-Za-z0-9]{1,4})\}?', r'\1<sub>\2</sub>', v or '')
img = lambda p: f'file://{APP}/{p}'
ISF = lambda z: re.search(r'[=∝≈<>]|class=.fr', z)

def sec(n, colour, title, body, note=''):
    # pieces are joined with \x1f; the heading is kept on the same page as the first piece (no lonely headings)
    parts = [x for x in body.split('\x1f') if x]
    return (f'<div class="sec {colour}"><div class="keep"><h3><span class="n">{n}</span>{title}{f"<em>{note}</em>" if note else ""}</h3>'
            f'<div class="in in1">{parts[0] if parts else ""}</div></div><div class="in in2">{"".join(parts[1:])}</div></div>')

def where(z):
    z = SUBS(z)
    m = re.match(r'(Where|Tip|Example|Note|Remember|Trap)\s*:\s*', re.sub('<[^>]+>', '', z))
    if not m: return f'<div>{z}</div>'
    k = m.group(1); z = re.sub(rf'^\s*{k}\s*:\s*', '', z)
    return f'<div><span class="k {k[0].lower()}">{k}:</span> {z}</div>'

def qhead(i, q, colour_tag=''):
    kind = '<span class="kind N">Numerical</span>' if q.get('num') else '<span class="kind T">Theory</span>'
    ex = q['ex']
    return (f'<div class="qh"><span class="qn">Q{i}</span><span class="src {ex}">{esc(q["src"])}</span>{kind}'
            + (f'<span class="sb">{esc(q["sb"])}</span>' if q.get('sb') else '') + '</div>')

def qbody(q):
    if q.get('img'):
        p, w, h = q['img']
        return f'<img class="qimg" src="{img(p)}" style="aspect-ratio:{w}/{h}">'
    o = ''.join(f'<span>({a}) {b}</span>' for a, b in q.get('o') or [])
    return f'<div class="qt">{q["q"]}</div><div class="ops">{o}</div>'

def tn_question(i, q):
    rows = []
    exp = q.get('exp') or []
    opts = q.get('o') or [[l, ''] for l in q['L']]
    for k, (l, txt) in enumerate(opts):
        e = exp[k] if k < len(exp) else ''
        right = e.startswith('✓') or k == q['ok']
        e = SUBS(re.sub(r'^✓\s*', '', e))
        e = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e)
        rows.append(f'<div class="ox{" y" if right else ""}"><b>({l}){" ✓" if right else ""}</b><div>'
                    + (f'<span class="ot">{txt}</span> – ' if txt else '') + f'{e}</div></div>')
    sol = ''.join(f'<div>{SUBS(s)}</div>' for s in q.get('sol') or [] if q.get('num'))
    mis = f'<div>{SUBS(q["mis"])}</div>' if q.get('mis') else ''
    return (f'<div class="q"><div class="keep">{qhead(i, q)}{qbody(q)}<div class="ansp">✔ Answer {esc(q["ans"] or "")}</div></div>'
            f'<div class="opx"><div class="lab">All 4 options explained</div>{"".join(rows)}</div>'
            + (f'<div class="sol">{sol}{mis}</div>' if sol or mis else '') + '</div>\x1f')

def practice_q(i, q):
    sol = [SUBS(s) for s in q.get('sol') or []][:3]
    why = SUBS(q.get('why') or '')
    if q['ex'] == 'TNEB' and why and not why.startswith('<b>'): why = '<b>Why:</b> ' + why
    return (f'<div class="q">{qhead(i, q)}{qbody(q)}<div class="ansp">✔ Answer {esc(q["ans"] or "")}</div>'
            f'<div class="sol">{"".join(f"<div>{s}</div>" for s in sol)}' + (f'<div>{why}</div>' if why else '') + '</div></div>\x1f')

def item_page(n, k, it, D, part_name):
    Q = D['Q']; r = it['read']; w = it['warm']; tag = f'{n}.{k}'
    cnt = dict(tn=len(it['tn']), tneb=len(it['tneb']), gate=len(it['gate']), ese=len(it['ese']))
    pr = 'HIGH PRIORITY' if cnt['tn'] >= 7 else 'MEDIUM PRIORITY' if cnt['tn'] >= 3 else 'LOW – LEARN THE BASICS' if cnt['tn'] else 'NOT ASKED YET – BASICS'
    nf = len(r.get('f', [])); nd = len(r.get('fig', [])); ns = len(r.get('sums', []))
    P1 = D.get('paper1')
    chip = (f'{esc(part_name)} · {nf} rule cards · {cnt["tn"]} past questions' if P1
            else f'{esc(part_name)} · {nf} formulas · {nd} diagrams · {ns} solved sums')
    stats = (f'<div class="stats"><div><b style="color:#13265a">{cnt["tn"]}</b>TNPSC Paper I<br>questions explained</div>'
             f'<div><span class="pr">{pr}</span><br>for TNPSC</div></div>' if P1 else
             f'<div class="stats"><div><b style="color:#13265a">{cnt["tn"]}</b>TNPSC<br>questions</div>'
             f'<div><b style="color:#2e7d32">{cnt["tneb"]}</b>TNEB / TANGEDCO<br>+ book MCQs</div>'
             f'<div><b style="color:#1d5fc4">{cnt["gate"]}</b>GATE<br>1-mark</div>'
             f'<div><b style="color:#6d3fc0">{cnt["ese"]}</b>ESE / APGENCO<br>theory</div>'
             f'<div><span class="pr">{pr}</span><br>for TNPSC</div></div>')
    o = [f'<div class="top">{BULB}<div class="ttl">{esc(it["title"])}</div><div class="num">{tag}</div><div class="chip">{chip}</div></div>'
         + stats + f'<p class="syl"><b>Syllabus words:</b> {esc(it["syl"])}</p>']
    s = 0
    def S(colour, title, body, note=''):
        nonlocal s; s += 1; o.append(sec(s, colour, title, body, note))
    # 1 warm-up
    asks = ''.join(f'<li>{mathify(SUBS(a))}</li>' for a in w.get('asks') or [])
    S('yellow', 'Warm up — what this topic is', f'<div class="warm"><div class="card"><div class="what">{BULB.replace("bulb", "bulb", 1)}<div>{SUBS(w["what"])}</div></div></div>'
      f'<div class="grid2"><div class="card"><div class="lab" style="color:#a86a00">Remember it like this</div>{SUBS(w["hook"])}</div>'
      f'<div class="card"><div class="lab" style="color:#c62839">How TNPSC asks it</div><ul>{asks}</ul></div></div>'
      + (f'<div class="card" style="margin-top:2.5mm"><div class="lab" style="color:#2e7d32">Idea to learn it</div>{SUBS(w["idea"])}</div>' if w.get('idea') else '') + '</div>',
      'உள்ளே நுழையும் முன்')
    # 2 pictures
    if r.get('fig'):
        b = ''
        for g in r['fig']:
            p, ww, hh = g['img']
            qc = f'<div class="qc"><b>Quick check:</b> {g["qq"]} <span class="a">→ {g["qa"]}</span></div>' if g.get('qq') else ''
            if g.get('boxes'):     # redrawn textbook picture as an infographic card
                bx = ''.join(f'<div class="ib {c}"><b>{h}</b>{t}</div>' for h, t, c in g['boxes'])
                b += (f'<figure class="info"><div class="iban">{g["title"]}</div><img src="{img(p)}" style="aspect-ratio:{ww}/{hh};width:{min(100, ww / 4.6):.0f}%;max-height:95mm;object-fit:contain;margin:auto">'
                      f'<div class="iboxes">{bx}</div><div class="ibot">{g["bottom"]}</div>{qc}</figure>\x1f')
            else:
                b += (f'<figure><div class="ct" style="--t:#6d3fc0">{esc(g["title"])}</div><img src="{img(p)}" style="aspect-ratio:{ww}/{hh}">'
                      f'<figcaption>{g.get("cap","")}{qc}</figcaption></figure>\x1f')
        S('blue', 'See it — look at the picture first', b, 'படம் பார்')
    # 3 formulas
    if r.get('f'):
        b = ''
        for j, f in enumerate(r['f']):
            lines = ''.join(f'<div class="fm{"" if ISF(z) else " p"}">{mathify(z)}</div>' for z in f.get('f', []))
            notes = ''.join(where(z) for z in f.get('notes', []))
            b += (f'<div class="fr2 c{j % 5}"><div class="fl"><div class="fn"><span>{j+1}.</span>{f["name"]}</div>{lines}</div>'
                  + (f'<div class="fw">{notes}</div>' if notes else '<div></div>') + '</div>\x1f')
        S('green', 'Learn the formulas', b, 'சூத்திரங்கள்')
    # 4 key points from past papers
    if it.get('concepts'):
        b = '<div class="kp">' + ''.join(
            f'<div>{mathify(SUBS(esc(c["t"])))}' + ''.join(f'<span class="tg {t.split()[0]}">{t}</span>' for t in c['s']) + '</div>'
            for c in it['concepts']) + '</div>'
        S('teal', 'Key points — what past papers tested', b, 'TNPSC + TNEB + GATE 1-mark + ESE')
    # 5 extra notes
    if r.get('notes'):
        S('blue', 'Read this — notes for the syllabus words', ''.join(f'<div class="note">{SUBS(z)}</div>\x1f' for z in r['notes']))
    # 6 key words
    if r.get('terms'):
        S('purple', 'Key words — what the exam terms mean', '<div class="kw">' + ''.join(f'<div><b>{a}</b>{m}</div>' for a, m in r['terms']) + '</div>')
    # 7 why + mistakes
    if r.get('why') or r.get('mis'):
        b = ''
        if r.get('why'):
            b += '<div class="why">' + ''.join(f'<div class="c">{mathify(c)}</div><div class="e">{e}</div>' for c, e in r['why']) + '</div>'
        if r.get('mis'):
            b += '<div class="mis">' + ''.join(f'<div class="x"><b>✗ Common mistake</b><br>{m}</div><div class="y"><b>✓ Correct idea</b><br>{c}</div>' for m, c in r['mis']) + '</div>'
        S('teal', 'Why? — cause → effect, and the usual mistakes', b)
    # 8 compare
    if r.get('tab'):
        b = ''.join(f'<div class="keep"><div class="tt">{tb.get("title","")}</div><table class="ct2"><tr>' + ''.join(f'<th>{c}</th>' for c in tb.get('head', [])) + '</tr>'
                    + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in tb.get('rows', [])) + '</table></div>\x1f' for tb in r['tab'])
        S('yellow', 'Compare & revise', b)
    # 9 solved sums
    if r.get('sums'):
        b = ''
        for x in r['sums']:
            t = re.match(r'(Sum \d+\.|R\d+\.)\s*(.*)', x['title'])
            head = f'<span>{t.group(1)}</span> {t.group(2)}' if t else x['title']
            st = ''.join(f'<div class="stp{" ans" if a.lower().startswith("answer") else ""}"><span>{a}</span><div>{"<br>".join(mathify(z) for z in fix_split(bb))}</div></div>' for a, bb in x['steps'])
            b += f'<div class="sum"><div class="st">{head}</div>{st}' + (f'<div class="trap">⚠ Trap: {x["trap"]}</div>' if x.get('trap') else '') + '</div>\x1f'
        S('pink', 'Solved sums — cover the steps and try first', b, 'from the TNEB book')
    # 10 TNPSC questions
    if it['tn']:
        S('pink', f'TNPSC asked this — all 4 options explained ({len(it["tn"])})',
          '<p class="mu" style="margin:0 0 2mm;font-size:8.4pt">Read the question, choose, then read why each option is right or wrong. This is how TNPSC frames this topic.</p>'
          + ''.join(tn_question(i, Q[q]) for i, q in enumerate(it['tn'], 1)), 'TNPSC முந்தைய வினாக்கள்')
    else:
        S('pink', 'TNPSC asked this — none yet',
          '<div class="note">TNPSC has not asked this syllabus item in the papers we have. It is still in the syllabus: learn the warm-up, key words and notes above, and do the practice below.</div>')
    # 11 practice
    pool = [(q, Q[q]) for q in it['tneb'] + it['gate'] + it['ese']]
    if pool:
        S('purple', f'Practice — TNEB, GATE 1-mark, ESE & APGENCO ({len(pool)})', ''.join(practice_q(i, q) for i, (_, q) in enumerate(pool, 1)), 'பயிற்சி')
    return '\n'.join(o)

def front(D):
    n = D['n']; items = D['items']; parts = {p['k']: p['name'] for p in D['parts']}
    tot = lambda key: sum(len(i[key]) for i in items)
    rows = ''; cur = None
    for k, it in enumerate(items, 1):
        if it['part'] != cur:
            cur = it['part']; rows += f'<tr class="pt"><td colspan="6">{esc(parts[cur])}</td></tr>'
        rows += (f'<tr><td class="c">{n}.{k}</td><td><b>{esc(it["title"])}</b><br><span class="mu">{esc(it["syl"])}</span></td>'
                 + ''.join(f'<td class="c">{len(it[x]) or "–"}</td>' for x in ('tn', 'tneb', 'gate', 'ese')) + '</tr>')
    leg = [('yellow', 'Warm up'), ('blue', 'See it (pictures)'), ('green', 'Learn the formulas'), ('teal', 'Key points from papers'),
           ('blue', 'Read this (notes)'), ('purple', 'Key words'), ('teal', 'Why? + mistakes'), ('yellow', 'Compare & revise'),
           ('pink', 'Solved sums'), ('pink', 'TNPSC Qs – 4 options explained'), ('purple', 'Practice')]
    how = ''.join(f'<li>{h}</li>' for h in D['how'])
    return (f'<div class="cover"><div class="vol">TNPSC AE · Electrical & Electronics (Code 400) · Review copy</div>'
            f'<h1>Unit {n} · {esc(D["name"])}</h1><p>Syllabus-wise study material: TNPSC past questions + TNEB (TANGEDCO) concepts + GATE 1-mark theory + ESE / APGENCO theory — only what is inside the TNPSC Code 400 syllabus.</p>'
            f'<p><b>{D["q"]}</b> questions in the official pattern · <b>{min(D["act"])}–{max(D["act"])}</b> asked in the last 4 papers · '
            f'<b>{tot("tn")}</b> TNPSC questions explained · <b>{tot("tneb") + tot("gate") + tot("ese")}</b> practice questions</p></div>'
            + sec('i', 'blue', 'How every topic is laid out', '<div class="legend">' + ''.join(
                f'<div class="{c}"><span class="n">{j}</span>{t}</div>' for j, (c, t) in enumerate(leg, 1)) + '</div>'
                '<p class="mu" style="margin:2mm 0 0;font-size:8.4pt">A section is left out when that topic has nothing for it. Tags: '
                '<span class="tg TNPSC">TNPSC</span><span class="tg TNEB">TNEB</span><span class="tg GATE">GATE 1-mark</span><span class="tg ESE">ESE</span><span class="tg APGENCO">APGENCO</span></p>')
            + sec('ii', 'yellow', 'How to approach this unit', f'<ul>{how}</ul>')
            + sec('iii', 'green', 'Syllabus checklist — every item is a topic in this book',
                  f'<p class="mu" style="margin:0 0 2mm;font-size:8.4pt">Official words (Notification 14/2026): {esc(D["syl"])}</p>'
                  f'<table class="chk"><tr><th>#</th><th>Topic and syllabus words</th><th>TNPSC</th><th>TNEB</th><th>GATE</th><th>ESE/AP</th></tr>{rows}</table>'))

def front_p1(D):
    parts = {p['k']: p['name'] for p in D['parts']}; rows = ''; cur = None
    for k, it in enumerate(D['items'], 1):
        if it['part'] != cur:
            cur = it['part']; rows += f'<tr class="pt"><td colspan="3">{esc(parts[cur])}</td></tr>'
        rows += f'<tr><td class="c">{D["n"]}.{k}</td><td><b>{esc(it["title"])}</b><br><span class="mu">{esc(it["syl"])}</span></td><td class="c">{len(it["tn"]) or "–"}</td></tr>'
    how = ''.join(f'<li>{h}</li>' for h in D['how'])
    papers = sorted({q['src'].split(' · Q')[0] for q in D['Q'].values()})
    return (f'<div class="cover"><div class="vol">TNPSC AE · Paper I (common to all branches) · Review copy</div>'
            f'<h1>{esc(D["name"])}</h1><p>Topic-wise study material built only from TNPSC Paper I past questions: a warm-up and the rules for each topic, then every past question with all 4 options explained.</p>'
            f'<p><b>{len(D["Q"])}</b> TNPSC questions explained, from {len(papers)} papers: {esc("; ".join(papers))}.</p></div>'
            + sec('i', 'yellow', 'How to approach this part', f'<ul>{how}</ul>')
            + sec('ii', 'green', 'Syllabus checklist — every topic is a chapter in this book',
                  f'<p class="mu" style="margin:0 0 2mm;font-size:8.4pt">Official words: {esc(D["syl"])}</p>'
                  f'<table class="chk"><tr><th>#</th><th>Topic and syllabus words</th><th>TNPSC Qs</th></tr>{rows}</table>'))

def build(n, out):
    D = json.load(open(f'{APP}/data/u{n:02d}.json'))
    parts = {p['k']: p['name'] for p in D['parts']}
    body = [front_p1(D) if D.get('paper1') else front(D)]; cur = None
    for k, it in enumerate(D['items'], 1):
        if it['part'] != cur:
            cur = it['part']; its = [x for x in D['items'] if x['part'] == cur]
            body.append(f'<div class="part"><small>Unit {n} · Part {cur.upper()}</small><h2>{esc(parts[cur])}</h2>'
                        f'<p>{len(its)} syllabus topics · {sum(len(x["tn"]) for x in its)} TNPSC questions explained</p></div>')
            body.append(item_page(n, k, it, D, parts[cur]).replace('<div class="top">', '<div class="top" style="break-before:auto">', 1))
        else:
            body.append(item_page(n, k, it, D, parts[cur]))
    os.makedirs(out, exist_ok=True)
    f = os.path.join(out, f'U{n:02d}.html')
    ttl = f'TNPSC AE · Paper I · {esc(D["name"])}' if D.get('paper1') else f'TNPSC AE EEE · Unit {n} · {esc(D["name"])}'
    open(f, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{ttl}</title>'
                       f'<style>{CSS}</style></head><body>{"".join(body)}</body></html>')
    print(f)

if __name__ == '__main__':
    build(int(sys.argv[1]), sys.argv[2])
