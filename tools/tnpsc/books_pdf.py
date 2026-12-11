"""Paper I past questions (U11 Aptitude, U12 GS, U13 Tamil) mapped to Tamil Nadu school books (Samacheer, Tamil medium).
Reads tnpsc-app/data/uNN.json (questions, 4-option explanations) and tnpsc-app/data/uNN_books.json
(for each question: book, class, term, lesson, printed page, matching lines from the book).
Front: analysis pages with bar charts (which book / class / topic gives most questions, which are not in any book).
Then topic-wise: question, answer, all 4 options explained, and the school-book source with bullet points.
Usage: python3 tools/tnpsc/books_pdf.py 12 OUT_DIR   (11, 12 or 13)
then:  node tools/tnpsc/print_unit.js OUT_DIR/U12_BOOKS.html OUT.pdf "Paper I · GS from school books" """
import json, os, sys, collections, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from unit_pdf import CSS, sec, tn_question, esc, APP

BLUE, GREY = '#257de0', '#9aa7bd'
EXTRA = '''
.bk{border:1px solid #cfe0f7;border-left:4px solid #257de0;background:#f4f8fe;border-radius:6px;padding:2mm 3mm;margin:1.5mm 0 3mm;font-size:8.6pt}
.bk .h{font-weight:700;color:#1b3f73;margin-bottom:1mm}.bk ul{margin:.5mm 0 0 4mm;padding:0}.bk li{margin:.3mm 0}
.bk .c{display:inline-block;font-size:7.4pt;padding:0 1.6mm;border-radius:3px;margin-left:1.5mm;color:#fff}
.bk.no{border-left-color:#9aa7bd;background:#f6f7f9}.c.H{background:#1f7a4d}.c.M{background:#b26b00}
.kpi{display:flex;gap:3mm;margin:2mm 0 4mm}.kpi div{flex:1;border:1px solid #dde3ec;border-radius:6px;padding:2mm 3mm}
.kpi b{display:block;font-size:17pt;color:#1b2a4a}.kpi span{font-size:8pt;color:#5b6b85}
table.t{border-collapse:collapse;width:100%;font-size:8.2pt;margin:1mm 0 3mm}table.t td,table.t th{border-bottom:1px solid #e3e8ef;padding:.8mm 1.5mm;text-align:left}
table.t th{color:#5b6b85;font-weight:600}.r{text-align:right!important}
'''

def bars(rows, title, w=170, note=''):
    """Horizontal bar chart (one series, direct value labels). rows = [(label, value, highlight?)]"""
    if not rows: return ''
    mx = max(v for _, v, _ in rows) or 1; lw, bh, gap = 62, 4.2, 1.6; cw = w - lw - 12
    h = len(rows) * (bh + gap) + 2
    g = ''
    for i, (lab, v, hi) in enumerate(rows):
        y = i * (bh + gap) + 1; bw = max(.6, cw * v / mx)
        cut = 22 if re.search(r'[\u0B80-\u0BFF]', lab) else 34
        lab = lab if len(lab) <= cut else lab[:cut - 1] + '…'
        g += (f'<text x="{lw-1.5}" y="{y+bh*.78}" text-anchor="end" font-size="2.9">{esc(lab)}</text>'
              f'<rect x="{lw}" y="{y}" width="{bw:.1f}" height="{bh}" rx="0.8" fill="{GREY if hi else BLUE}"/>'
              f'<text x="{lw+bw+1.2:.1f}" y="{y+bh*.78}" font-size="2.9" fill="#1b2a4a">{v}</text>')
    return (f'<div class="keep"><p style="margin:2mm 0 1mm;font-weight:700">{title}</p>'
            f'<svg viewBox="0 0 {w} {h}" style="width:100%;font-family:DejaVu Sans,Tamil,sans-serif" fill="#2b3a55">'
            f'<line x1="{lw}" y1="0" x2="{lw}" y2="{h}" stroke="#c9d2de" stroke-width=".3"/>{g}</svg>'
            + (f'<p class="mu" style="font-size:7.8pt;margin:0">{note}</p>' if note else '') + '</div>')

def short_book(m): return f'Class {m["cls"]} {m["subj"]}' + (f' · {m["term"]}' if m.get('term') else '')

def where_box(m):
    if not m:
        return '<div class="bk no"><div class="h">📘 School book: not found in the Class 6–12 Samacheer books we checked</div></div>'
    pg = f'page {m["page"]}' if m.get('page') else f'PDF page {m["pdf"]}'
    lines = ''.join(f'<li>{esc(x)}</li>' for x in m['lines'])
    also = ''.join(f'<div class="mu" style="font-size:7.8pt">Also: {esc(short_book(a))}, ' + (f'page {a["page"]}' if a.get('page') else f'PDF page {a["pdf"]}') + '</div>' for a in m.get('also', []))
    return (f'<div class="bk"><div class="h">📘 {esc(short_book(m))} · {pg}'
            f'<span class="c {m["conf"]}">{"Sure" if m["conf"]=="H" else "Likely"}</span></div>'
            + (f'<div>Lesson: <b>{esc(m["unit"])}</b></div>' if m.get('unit') else '')
            + f'<div class="mu" style="font-size:7.8pt">Book lines with the key words (OCR):</div><ul>{lines}</ul>{also}</div>')

CFG = {
    11: dict(name='Aptitude', h1='Aptitude from School Maths Books', books='Class 6–10 Maths (all terms)', sub='Questions per Maths lesson'),
    12: dict(name='GS', h1='General Studies from School Books', books='Class 6–10 Science and Social Science (all terms), Class 11–12 History, Geography, Economics, Political Science', sub='Science vs Social Science books'),
    13: dict(name='Tamil', h1='Tamil from School Tamil Books (தமிழ்)', books='Class 6–12 Tamil (all terms)', sub='Questions per lesson type (கற்கண்டு = grammar, கவிதைப்பேழை = poem, உரைநடை = prose)'),
}

def build(u, out):
    C = CFG[u]
    D = json.load(open(f'{APP}/data/u{u}.json')); B = json.load(open(f'{APP}/data/u{u}_books.json'))
    M = B['map']; skip = set(B['skip'])
    titles = {it['id']: it['title'] for it in D['items']}
    allq = [(it['id'], qid) for it in D['items'] for qid in it['tn']]
    chk = [(t, q) for t, q in allq if t not in skip]
    found = [(t, q) for t, q in chk if M.get(q)]
    nf = [(t, q) for t, q in chk if not M.get(q)]
    byb = collections.Counter(short_book(M[q]) for _, q in found)
    bycls = collections.Counter(f'Class {M[q]["cls"]}' for _, q in found)
    SEC = ('கற்கண்டு', 'கவிதைப்பேழை', 'உரைநடை உலகம்', 'விரிவானம்', 'திருக்குறள்')
    if u == 13: bysub = collections.Counter(next((x for x in SEC if (M[q].get('unit') or '').startswith(x)), 'Other / lesson name not read') for _, q in found)
    elif u == 11: bysub = collections.Counter(f"Class {M[q]['cls']} " + ((M[q].get('unit') or '').split(' – ')[-1][:24] or M[q]['term']) for _, q in found)
    else: bysub = collections.Counter(M[q]['subj'] for _, q in found)
    top = byb.most_common(1)[0] if byb else ('–', 0)
    kpi = (f'<div class="kpi"><div><b>{len(allq)}</b><span>{C["name"]} past questions</span></div>'
           f'<div><b>{len(found)}</b><span>found in a school book ({100*len(found)//max(1,len(chk))}% of {len(chk)} checked)</span></div>'
           f'<div><b>{len(nf)}</b><span>not found in any book</span></div>'
           f'<div><b>{len(allq)-len(chk)}</b><span>not checked: {esc(", ".join(titles[s] for s in skip))}</span></div></div>')
    trows = ''
    for it in D['items']:
        n = len(it['tn'])
        if it['id'] in skip: trows += f'<tr><td>{esc(it["title"])}</td><td class="r">{n}</td><td class="r" colspan="2">not checked</td><td></td></tr>'; continue
        f = sum(1 for q in it['tn'] if M.get(q)); b = collections.Counter(short_book(M[q]) for q in it['tn'] if M.get(q)).most_common(1)
        trows += f'<tr><td>{esc(it["title"])}</td><td class="r">{n}</td><td class="r">{f}</td><td class="r">{n-f}</td><td>{esc(b[0][0]) + f" ({b[0][1]})" if b else "–"}</td></tr>'
    # syllabus coverage: topic -> past Qs -> % in books -> lesson to read -> priority
    qn = sorted((len(it['tn']) for it in D['items']), reverse=True); cut3, cut2 = qn[len(qn)//3], qn[2*len(qn)//3]
    crow = ''
    for k, it in enumerate(D['items'], 1):
        n = len(it['tn']); star = '⭐⭐⭐' if n >= cut3 else '⭐⭐' if n >= cut2 else '⭐'
        if it['id'] in skip:
            crow += f'<tr><td>{u}.{k}</td><td><b>{esc(it["title"])}</b><br><span class="mu">{esc(it["syl"])}</span></td><td class="r">{n}</td><td class="r">–</td><td>Not in school books — use our notes and past questions</td><td>{star}</td></tr>'; continue
        hit = [M[q] for q in it['tn'] if M.get(q)]
        les = collections.Counter((short_book(m), m.get('unit') or '') for m in hit).most_common(2)
        read = '<br>'.join(f'{esc(b)}' + (f' · <i>{esc(l)}</i>' if l else '') + f' ({c} Qs)' for (b, l), c in les) or '–'
        crow += f'<tr><td>{u}.{k}</td><td><b>{esc(it["title"])}</b><br><span class="mu">{esc(it["syl"])}</span></td><td class="r">{n}</td><td class="r">{100*len(hit)//max(1,n)}%</td><td>{read}</td><td>{star}</td></tr>'
    cov = ('<p class="mu">One row per syllabus topic: how many past TNPSC questions it has, how many of them are in the school books, and the lesson to read first. '
           '⭐⭐⭐ = most asked third of topics — study these first.</p>'
           f'<table class="t"><tr><th>#</th><th>Syllabus topic</th><th class="r">Past Qs</th><th class="r">In books</th><th>Read first (book · lesson)</th><th>Priority</th></tr>{crow}</table>')
    a1 = (kpi + f'<p>Book that gives the most questions: <b>{esc(top[0])}</b> — {top[1]} questions.</p>'
          + bars([(k, v, False) for k, v in byb.most_common(25)], 'Questions per school book (top 25)')
          + '\x1f' + bars([(k, bycls[k], False) for k in sorted(bycls, key=lambda x: int(x.split()[-1]))], 'Questions per class')
          + bars([(k, v, False) for k, v in bysub.most_common(15)] + [('Not in any book', len(nf), True)], C['sub'])
          + '\x1f' + bars([(titles[t], sum(1 for x, q in found if x == t), False) for t in titles if t not in skip], f'Found questions per {C["name"]} topic')
          + f'<table class="t"><tr><th>{C["name"]} topic</th><th class="r">Qs</th><th class="r">In book</th><th class="r">Not in book</th><th>Top book</th></tr>{trows}</table>')
    nrows = ''.join(f'<tr><td>{esc(titles[t])}</td><td>{esc(D["Q"][q]["src"].split(" · ")[1] if " · " in D["Q"][q]["src"] else D["Q"][q]["src"])} Q{esc(D["Q"][q]["src"].rsplit("Q",1)[-1])}</td>'
                    f'<td>{esc(D["Q"][q]["q"].split("<br>")[0][:110])}</td></tr>' for t, q in nf)
    a2 = (f'<p class="mu">These {len(nf)} questions had no clear match in the books. Most are outside the school syllabus, or the book uses different words (OCR can also miss words).</p>'
          f'<table class="t"><tr><th>Topic</th><th>Paper</th><th>Question</th></tr>{nrows}</table>')
    how = (f'<ul><li>Books: Tamil Nadu Samacheer Kalvi, Tamil medium — {C["books"]}. Newest edition only.</li>'
           '<li>Every book page was read by OCR (Tamil). Each question\'s key words were searched in every page. Rare words score high.</li>'
           '<li><b>Sure</b> = two or more key words on the page, or one rare word. <b>Likely</b> = one less common word. Weaker matches are counted as "not found".</li>'
           '<li>Page = the number printed on the book page. Bullet lines are copied from the book page (OCR, so a letter may be wrong).</li>'
           f'<li>{esc(", ".join(titles[s] for s in skip))}: not school-book topics, so not checked.</li></ul>')
    body = [f'<div class="cover"><div class="vol">TNPSC AE · Paper I · Unit {u} · School-book map</div><h1>{C["h1"]}</h1>'
            f'<p>Every {C["name"]} past question, topic-wise: the question, the answer, all 4 options explained, and the school book it comes from — class, term, lesson and page — with the book\'s own lines.</p></div>',
            sec('i', 'yellow', 'How this was checked', how), sec('ii', 'blue', 'Syllabus coverage — what to study first', cov), sec('iii', 'green', 'Analysis — where the questions come from', a1),
            sec('iv', 'red', f'Questions not found in any school book ({len(nf)})', a2)]
    n = 0
    for k, it in enumerate(D['items'], 1):
        qs = ''
        for qid in it['tn']:
            n += 1; q = D['Q'][qid]
            box = where_box(M.get(qid)) if it['id'] not in skip else ''
            qs += tn_question(n, q)[:-len('</div>\x1f')] + box + '</div>\x1f'
        f = sum(1 for q in it['tn'] if M.get(q))
        note = 'not a school-book topic' if it['id'] in skip else f'{f} of {len(it["tn"])} found in school books'
        body.append('<div style="break-before:page"></div>' + sec(f'{u}.{k}', 'blue', esc(it['title']), qs, note))
    os.makedirs(out, exist_ok=True); f = os.path.join(out, f'U{u}_BOOKS.html')
    open(f, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>TNPSC AE · Paper I · {C["name"]} from school books</title>'
                       f'<style>{CSS}{EXTRA}</style></head><body>{"".join(body)}</body></html>')
    print(f, n, 'questions;', len(found), 'found;', len(nf), 'not found')

if __name__ == '__main__':
    build(int(sys.argv[1]), sys.argv[2])
