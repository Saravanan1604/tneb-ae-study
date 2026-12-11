"""Paper I (Tamil eligibility + General Studies + Aptitude) → app data units 11–13, same shape as the EEE units.
Usage: python3 tools/tnpsc/p1/paper1.py apt|gs|tamil   (question text: q_*.json in this folder; answers: *_text.py)"""
import json, os, re, sys, html, importlib, subprocess
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
APP = os.path.join(ROOT, 'tnpsc-app')
PDFS = os.environ.get('P1_PDFS', '/tmp/claude-0/s/113493049848/scratchpad/p1/pdf')
sys.path.insert(0, HERE)

# where each paper came from (TNPSC notification number and exam)
SRC = {'2025jul': 'TNPSC CTS Paper I · Notfn 08/2025 (20.07.2025)', '2025mar': 'TNPSC CTS Paper I · Notfn 19/2025 (07.03)',
       '2024nov': 'TNPSC CTS Paper I · Notfn 12/2024 (18.11.2024)', '2024ni': 'TNPSC CTS Paper I · Notfn 09/2024 (non-interview)',
       '2024jan': 'TNPSC CES Paper I · Notfn 23/2023 (06.01.2024)', '2023may': 'TNPSC CESS Paper I · Notfn 03/2023',
       '2019aug': 'TNPSC CES Paper I · 14.08.2019', '2018may': 'TNPSC AE Paper I · 23.05.2018', '2018feb': 'TNPSC AE Paper I · 28.02.2018',
       '2017oct': 'TNPSC AE Paper I · 10.10.2017'}
UNIT = {'apt': (11, 'apt_topics', 'apt_text', '#0f766e'), 'gs': (12, 'gs_topics', 'gs_text', '#b45309'), 'tamil': (13, 'ta_topics', 'ta_text', '#be185d')}
esc = html.escape

def questions():
    Q = {}
    for f in sorted(os.listdir(HERE)):
        if f.startswith('q_') and f.endswith('.json'):
            for q in json.load(open(os.path.join(HERE, f))): Q[q['id']] = q
    return Q

def crop_img(qid):
    """crop the printed question from the paper (for maths that text extraction breaks)"""
    out = f'{APP}/img/p1/{qid.replace(".", "-")}.webp'
    if not os.path.exists(out):
        sys.path.insert(0, HERE); import crop
        src, n = qid.split('.')
        tmp = '/tmp/claude-0/s/113493049848/scratchpad/p1/_c.png'
        crop.crop(f'{PDFS}/{src}.pdf', int(n), tmp, dpi=130)
        im = Image.open(tmp).convert('L')
        os.makedirs(os.path.dirname(out), exist_ok=True); im.save(out, 'webp', quality=70)
    w, h = Image.open(out).size
    return [os.path.relpath(out, APP), w, h]

def tfix(s):
    # pdf text puts stray spaces inside Tamil words; a Tamil word never starts with these letters or a vowel sign
    s = re.sub(r'(?<=[\u0B80-\u0BFF]) (?=[ரணனழளறஙஞ\u0BBE-\u0BCD])', '', s)
    for a, b in FIX.items(): s = s.replace(a, b)
    return s

FIX = {'ஙெ்கீ': 'செங்கீ', 'ø μ': 'ரை', 'ஒழுக்கம்றூ': 'ஒழுக்கம்'}

def build(kind):
    n, tmod, xmod, col = UNIT[kind]
    T = importlib.import_module(tmod); X = importlib.import_module(xmod)
    QS = questions(); Q = {}; items = {}
    cnt = {}
    for tid, part, title, syl, warm, f in T.T:
        cnt[part] = cnt.get(part, 0) + 1   # app routes need ids like a1, b2
        items[tid] = dict(id=f'{part}{cnt[part]}', title=title, syl=syl, part=part, warm=warm, read=dict(f=f, **(getattr(T, 'NOTES', {}).get(tid, {}))),
                          concepts=[], tn=[], tneb=[], gate=[], ese=[])
    SQ = getattr(X, 'SQ', {})   # scanned papers: question text typed from the page
    for qid, (ans, tid, steps, exp) in X.A.items():
        src, num = qid.split('.')
        if qid in SQ:
            t = SQ[qid]; q = dict(en=t[0], ta='', o={k: dict(en=v, ta=v) for k, v in zip('ABCD', t[1:5])})
        else:
            q = QS.get(qid)   # None only for picture questions (IMG)
        e = dict(ex='TNPSC', src=f'{SRC[src]} · Q{num}', sb=items[tid]['title'], L=list('ABCD'), ok=0 if ans == '*' else 'ABCD'.index(ans), ans='All four are correct' if ans == '*' else f'({ans})',
                 num=kind == 'apt', sol=[f'{i}. {s}' for i, s in enumerate(steps, 1)] if len(steps) > 1 else steps, exp=exp)
        if qid in getattr(X, 'IMG', set()):
            e['img'] = crop_img(qid)
        else:
            tq = esc(q['en']) + (f'<br><span class="ta">{esc(q["ta"])}</span>' if q.get('ta') and kind != 'apt' else '')
            if kind == 'tamil':
                tq = esc(tfix(q['ta'] or q['en']))
                en = q['en'].strip()
                if en and q['ta'] and not en.startswith('(a)'): tq += f' — <b>{esc(en)}</b>'
            e['q'] = tq
            e['o'] = [[k, esc(tfix(q['o'][k]['ta'] or q['o'][k]['en']) if kind == 'tamil' else q['o'][k]['en'] or q['o'][k]['ta'])] for k in 'ABCD' if k in q['o']]
        if ans == '*': e['allok'] = 1
        if getattr(X, 'MIS', {}).get(qid): e['mis'] = '<b>⚠ Note:</b> ' + X.MIS[qid]
        Q['p' + qid] = e; items[tid]['tn'].append('p' + qid)
    for it in items.values():   # newest paper first inside each topic
        it['tn'].sort(key=lambda k: (-int(k[1:5]), k))
    out = dict(n=n, name=T.NAME, col=col, q=getattr(T, 'Q', 25), act=[getattr(T, 'Q', 25)], syl=T.SYL, how=T.HOW,
               parts=[dict(k=p, name=T.PART[p]) for p in T.ORDER], items=[items[t[0]] for t in T.T], Q=Q, gaps=[], paper1=True)
    json.dump(out, open(f'{APP}/data/u{n}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f'unit {n} {T.NAME}: {len(Q)} questions;', {t: len(i['tn']) for t, i in items.items()})

if __name__ == '__main__':
    for k in sys.argv[1:]: build(k)
