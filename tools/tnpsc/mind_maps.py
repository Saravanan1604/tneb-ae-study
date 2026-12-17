"""Build formula-family mind maps: one light-theme SVG image per family.
Run: python3 tools/tnpsc/mind_maps.py [--share]
Writes tnpsc-app/img/maps/<id>.svg and tnpsc-app/data/maps.json; with --share also copies to
/mnt/project-files/tnpsc-memory-cards/maps/ with an index.md."""
import json, math, os, re, shutil, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mm_base import plain
import mm_eee_a, mm_eee_b, mm_p1, mm_p1b, mm_scenes, mm_big, mm_board, mm_family

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
APP = os.path.join(ROOT, 'tnpsc-app')
OUT = os.path.join(APP, 'img', 'maps')
SHARE = '/mnt/project-files/tnpsc-memory-cards'
ORDER = [5, 6, 1, 10, 3, 2, 7, 4, 9, 8, 11, 12]
UNITS = {1: ('Circuits', '#2563eb'), 2: ('Fields', '#7c3aed'), 3: ('Measurements', '#0891b2'),
         4: ('Control', '#db2777'), 5: ('Machines', '#ea580c'), 6: ('Power Systems', '#16a34a'),
         7: ('Electronics', '#9333ea'), 8: ('Power Electronics', '#c2410c'), 9: ('Comm & Processors', '#475569'),
         10: ('Renewables', '#ca8a04'), 11: ('Aptitude', '#0f766e'), 12: ('GS', '#b45309')}
# light branch palette: (stroke, fill)
PAL = [('#ea580c', '#fff4ec'), ('#0284c7', '#eef7fd'), ('#7c3aed', '#f4f0ff'),
       ('#16a34a', '#eefaf2'), ('#db2777', '#fdf0f6'), ('#b45309', '#fdf6e9'), ('#0f766e', '#ecfaf8')]
W = 760
FONT = "'Noto Serif','Noto Serif Tamil','Noto Sans Math','Noto Sans Symbols 2','Latha','Nirmala UI',serif"

# ---------- text measuring and wrapping ----------
_ADV = None
_HB = None
_HERE = os.path.dirname(os.path.abspath(__file__))
def _adv():
    """Advances (em units) for non-Tamil characters: Noto Serif, then math/symbol fallbacks."""
    global _ADV
    if _ADV is None:
        _ADV = {}
        try:
            from fontTools.ttLib import TTFont
            for path in [os.path.join(_HERE, 'fonts', 'TNPDFSans-Regular.ttf'),
                         os.path.join(_HERE, 'fonts', 'serif', 'NotoSerif-Regular.ttf')]:
                f = TTFont(path)
                cm, hm, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
                _ADV.update({o: hm[g][0] / upm for o, g in cm.items()})
        except Exception:
            _ADV = {}
    return _ADV

def _hb():
    """HarfBuzz font for Noto Serif Tamil, so Tamil runs are measured after shaping."""
    global _HB
    if _HB is None:
        try:
            import uharfbuzz as hb
            blob = hb.Blob.from_file_path(os.path.join(_HERE, 'fonts', 'serif', 'NotoSerifTamil-Bold.ttf'))
            face = hb.Face(blob)
            _HB = (hb, hb.Font(face), face.upem)
        except Exception:
            _HB = False
    return _HB

def _tamil(ch):
    return 0x0B80 <= ord(ch) <= 0x0BFF

def tw(s, size):
    a = _adv()
    h = _hb()
    if a:
        tot, run = 0.0, ''
        def flush(r):
            if not r:
                return 0.0
            if h:
                hb, font, upm = h
                buf = hb.Buffer(); buf.add_str(r); buf.guess_segment_properties()
                hb.shape(font, buf, {})
                return sum(p.x_advance for p in buf.glyph_positions) / upm
            return len(r) * 0.62
        for ch in s:
            if _tamil(ch):
                run += ch
            else:
                tot += flush(run); run = ''
                tot += a.get(ord(ch), 0.6)
        tot += flush(run)
        # bold Tamil measured; +4% so bold Latin fits too
        return tot * size * 1.04
    w = 0
    for ch in s:
        o = ord(ch)
        if 0x0B80 <= o <= 0x0BFF:
            w += 0 if o == 0x0BCD else (0.42 if 0x0BBE <= o <= 0x0BD7 else 0.74)
        elif ch in 'ilI.,:;|!\'()[]' or ch == ' ':
            w += 0.3
        elif ch.isupper() or ch in 'mwMW%@':
            w += 0.68
        elif o > 0x2000:
            w += 0.75
        else:
            w += 0.55
    return w * size

def wrap(s, size, maxw):
    words, lines, cur = s.split(' '), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if cur and tw(plain(t), size) > maxw:
            lines.append(cur); cur = wd
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines or ['']

SEG = re.compile(r'\^\{([^}]*)\}|\^([0-9A-Za-zα-ω+−]+)|_\{([^}]*)\}|_([0-9A-Za-zα-ω]+)')
def tspans(s, size):
    """Formula shorthand -> SVG tspans with raised/lowered small text."""
    out, pos = [], 0
    for m in SEG.finditer(s):
        if m.start() > pos:
            out.append(escape(s[pos:m.start()]))
        sup = m.group(1) or m.group(2)
        sub = m.group(3) or m.group(4)
        small = round(size * 0.68)
        if sup is not None:
            out.append(f'<tspan dy="-{size*0.38:.1f}" font-size="{small}">{escape(sup)}</tspan><tspan dy="{size*0.38:.1f}">​</tspan>')
        else:
            out.append(f'<tspan dy="{size*0.25:.1f}" font-size="{small}">{escape(sub)}</tspan><tspan dy="-{size*0.25:.1f}">​</tspan>')
        pos = m.end()
    out.append(escape(s[pos:]))
    return ''.join(out)

def text(x, y, s, size, fill='#1f2937', weight=400, anchor='start', formula=False, italic=False):
    if formula and SEG.search(s) and anchor != 'start':
        w = tw(plain(s), size) * (1.08 if weight >= 700 else 1.0)
        x = x - (w / 2 if anchor == 'middle' else w); anchor = 'start'
    body = tspans(s, size) if formula else escape(s)
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{st}>{body}</text>')

# ---------- drawing ----------
def draw(mp):
    U = UNITS[mp['u']]
    parts, y = [], 0
    pad = 22
    # header band
    title_lines = wrap(mp['t'], 24, W - 2 * pad - 10)
    hh = 30 + 30 * len(title_lines) + 6
    parts.append(f'<rect x="0" y="0" width="{W}" height="{hh + 4}" fill="{U[1]}" opacity="0.10"/>')
    parts.append(f'<rect x="0" y="0" width="8" height="{hh + 4}" fill="{U[1]}"/>')
    parts.append(text(pad, 24, f'Unit {mp["u"]} · {U[0]}', 13, U[1], 700))
    yy = 54
    for ln in title_lines:
        parts.append(text(pad, yy, ln, 24, '#111827', 800)); yy += 30
    y = hh + 16
    # object chip
    chip = f'ஒரே பொருள்: {mp["obj"]}'
    cw = tw(chip, 15) + 28
    parts.append(f'<rect x="{pad}" y="{y}" width="{cw:.0f}" height="30" rx="15" fill="#e0f2fe" stroke="#7dd3fc"/>')
    parts.append(text(pad + 14, y + 20, chip, 15, '#075985', 700))
    y += 42
    # trick pill
    tl = wrap('🧠 ' + mp['tr'], 16, W - 2 * pad - 28)
    th = 16 + 22 * len(tl)
    parts.append(f'<rect x="{pad}" y="{y}" width="{W - 2*pad}" height="{th}" rx="12" fill="#fef9c3" stroke="#fde047"/>')
    yy = y + 26
    for ln in tl:
        parts.append(text(pad + 14, yy, ln, 16, '#713f12', 700)); yy += 22
    y += th + 10
    # story
    sl = wrap('📖 ' + mp['st'], 14, W - 2 * pad - 10)
    for ln in sl:
        parts.append(text(pad + 4, y + 16, ln, 14, '#374151')); y += 21
    y += 8
    sc = mm_scenes.SCENES.get(mp['t'])
    if sc:
        parts.append(f'<rect x="{pad}" y="{y}" width="{W - 2*pad}" height="{mm_scenes.H + 12}" rx="14" fill="#fbfdff" stroke="#e5e7eb"/>')
        parts.append(f'<g transform="translate({pad},{y + 4})">' + sc(text) + '</g>')
        y += mm_scenes.H + 24
        mp['scene'] = 1
    y += 6
    # big picture box
    bg = mm_big.BIG.get(mp['t'])
    if bg:
        idea, alw, spc = bg
        il = []
        for para in idea.split('\n'):
            il += wrap('• ' + para.strip(), 14.5, W - 2 * pad - 28)
        al_ = wrap('✅ எப்போதும் பொருந்தும்: ' + alw, 14, W - 2 * pad - 28) if alw else []
        sl_ = wrap('📌 சிறப்பு நிலையில் மட்டும்: ' + spc, 14, W - 2 * pad - 28) if spc else []
        bh2 = 44 + 21 * len(il) + (8 if (al_ or sl_) else 0) + 20 * (len(al_) + len(sl_)) + 10
        parts.append(f'<rect x="{pad}" y="{y}" width="{W - 2*pad}" height="{bh2}" rx="12" fill="#f5f3ff" stroke="#c4b5fd"/>')
        parts.append(text(pad + 14, y + 26, '🌱 அடிப்படை யோசனை (Big picture)', 15.5, '#5b21b6', 800))
        yy = y + 50
        for ln in il:
            parts.append(text(pad + 14, yy, ln, 14.5, '#1f2937', 400, formula=True)); yy += 21
        yy += 8 if (al_ or sl_) else 0
        for ln in al_:
            parts.append(text(pad + 14, yy, ln, 14, '#166534', 600, formula=True)); yy += 20
        for ln in sl_:
            parts.append(text(pad + 14, yy, ln, 14, '#9a3412', 600, formula=True)); yy += 20
        y += bh2 + 14
    # root box
    rf = wrap(mp['root']['f'], 22, W - 2 * pad - 40)
    rm = wrap(mp['root']['m'], 14, W - 2 * pad - 40) if mp['root']['m'] else []
    rh = 20 + 30 * len(rf) + 21 * len(rm) + 8
    rx0 = pad
    parts.append(f'<rect x="{rx0}" y="{y}" width="{W - 2*pad}" height="{rh}" rx="14" fill="#ffffff" stroke="{U[1]}" stroke-width="2.5"/>')
    parts.append(f'<rect x="{rx0}" y="{y}" width="{W - 2*pad}" height="{rh}" rx="14" fill="{U[1]}" opacity="0.07"/>')
    yy = y + 34
    for ln in rf:
        parts.append(text(W / 2, yy, ln, 22, '#111827', 800, 'middle', True)); yy += 30
    for ln in rm:
        parts.append(text(W / 2, yy - 4, ln, 14, '#4b5563', 400, 'middle')); yy += 21
    root_bottom = y + rh
    y = root_bottom + 6
    spine_x = pad + 16

    def node(n, depth, col, parent_x, parent_y):
        nonlocal y
        stroke, fill = col
        x = pad + 28 + depth * 26
        bw = W - pad - x
        # step label (the arrow text)
        y += 8
        if n['h']:
            hl = wrap('↳ ' + n['h'], 13, bw - 8)
            for ln in hl:
                y += 17
                parts.append(text(x + 4, y, ln, 13, stroke, 600, italic=True))
            y += 6
        else:
            y += 4
        fl = wrap(n['f'], 17, bw - 24)
        ml = wrap(n['m'], 13.5, bw - 24) if n['m'] else []
        bh = 14 + 23 * len(fl) + 19 * len(ml) + 6
        top = y
        parts.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        yy = top + 26
        for ln in fl:
            parts.append(text(x + 12, yy, ln, 17, '#111827', 700, formula=True)); yy += 23
        for ln in ml:
            parts.append(text(x + 12, yy - 3, ln, 13.5, '#4b5563')); yy += 19
        # elbow connector from parent
        my = top + min(22, bh / 2)
        parts.append(f'<path d="M{parent_x:.1f},{parent_y:.1f} V{my:.1f} H{x - 2:.1f}" fill="none" stroke="{stroke}" stroke-width="2" marker-end="url(#ar{PAL.index(col)})"/>')
        y = top + bh
        for k in n['k']:
            node(k, depth + 1, col, x + 12, top + bh)

    for i, b in enumerate(mp['br']):
        col = PAL[i % len(PAL)]
        node(b, 0, col, spine_x, root_bottom if i == 0 else root_bottom)
    y += 22
    # trap box
    tr = wrap('⚠️ தவறு வேண்டாம்: ' + mp['trap'], 14, W - 2 * pad - 28)
    trh = 16 + 21 * len(tr)
    parts.append(f'<rect x="{pad}" y="{y}" width="{W - 2*pad}" height="{trh}" rx="12" fill="#fef2f2" stroke="#fca5a5"/>')
    yy = y + 25
    for ln in tr:
        parts.append(text(pad + 14, yy, ln, 14, '#991b1b', 600)); yy += 21
    y += trh + 12
    # cross-question box
    xl = []
    for c in mp['x']:
        xl += wrap('• ' + c, 14.5, W - 2 * pad - 28)
    ql = wrap('கேள்வி: ' + mp['q'], 14.5, W - 2 * pad - 28)
    al = wrap('விடை: ' + mp['a'], 14.5, W - 2 * pad - 28)
    xh = 44 + 21 * len(xl) + 10 + 21 * (len(ql) + len(al)) + 8
    parts.append(f'<rect x="{pad}" y="{y}" width="{W - 2*pad}" height="{xh}" rx="12" fill="#f0fdf4" stroke="#86efac"/>')
    parts.append(text(pad + 14, y + 26, '🔁 Cross question: இரண்டு தெரிந்தால் மூன்றாவது', 15.5, '#166534', 800))
    yy = y + 50
    for ln in xl:
        parts.append(text(pad + 18, yy, ln, 14.5, '#14532d', 500, formula=True)); yy += 21
    yy += 8
    for ln in ql:
        parts.append(text(pad + 18, yy, ln, 14.5, '#1f2937', 600)); yy += 21
    for ln in al:
        parts.append(text(pad + 18, yy, ln, 14.5, '#15803d', 800)); yy += 21
    y += xh + 16
    H = int(y)
    markers = ''.join(f'<marker id="ar{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                      f'<path d="M0,0 L10,5 L0,10 z" fill="{c[0]}"/></marker>' for i, c in enumerate(PAL))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="{escape(FONT)}"><defs>{markers}</defs>'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + ''.join(parts) + '</svg>')

# ---------- checking ----------
def check(mp):
    bad = []
    for expr, want in mp['chk']:
        got = eval(expr, {'math': math})
        if abs(got - want) > max(abs(want) * 0.005, 0.006):
            bad.append((expr, want, got))
    return bad

def speech(mp):
    """Plain text for Tamil read-aloud."""
    out = [mp['t'], 'ஒரே பொருள்: ' + mp['obj'], mp['tr'], mp['st']]
    bg = mm_big.BIG.get(mp['t'])
    if bg:
        out += ['அடிப்படை யோசனை: ' + plain(bg[0])] + [plain(x) for x in bg[1:] if x]
    out.append(plain(mp['root']['f']) + '. ' + mp['root']['m'])
    def walk(n):
        out.append(' '.join(s for s in (n['h'], plain(n['f']), n['m']) if s))
        for k in n['k']:
            walk(k)
    for b in mp['br']:
        walk(b)
    out.append('தவறு வேண்டாம்: ' + mp['trap'])
    return '. '.join(s.strip(' .') for s in out if s)

def main():
    maps = mm_eee_a.MAPS + mm_eee_b.MAPS + mm_p1.MAPS + mm_p1b.MAPS
    maps.sort(key=lambda m: ORDER.index(m['u']))
    seen, bad, nchk = {}, [], 0
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.svg'):
            os.remove(os.path.join(OUT, f))
    items = {}
    for u in set(m['u'] for m in maps):
        fp = os.path.join(APP, 'data', f'u{u:02d}.json')
        items[u] = {i['id'] for i in json.load(open(fp))['items']} if os.path.exists(fp) else set()
    out = []
    for mp in maps:
        seen[mp['u']] = seen.get(mp['u'], 0) + 1
        mp['id'] = f"m{mp['u']}-{seen[mp['u']]}"
        b = check(mp); nchk += len(mp['chk'])
        bad += [(mp['id'],) + x for x in b]
        if items.get(mp['u']) and mp['it'] not in items[mp['u']]:
            print('warn: item', mp['it'], 'not in unit', mp['u'])
        open(os.path.join(OUT, mp['id'] + '.svg'), 'w').write(draw(mp))
        out.append({'id': mp['id'], 'u': mp['u'], 'it': mp['it'], 't': mp['t'], 'obj': mp['obj'],
                    'tr': mp['tr'], 'sc': mp.get('scene', 0), 'big': 1 if mp['t'] in mm_big.BIG else 0, 'q': mp['q'], 'a': mp['a'], 'say': speech(mp),
                    'n': 1 + sum(1 for _ in _walk(mp['br']))})
    if bad:
        print('CHECK FAILED', bad); sys.exit(1)
    # comparison boards go first in their unit
    for bd in mm_board.BOARDS + [mm_family.FAM]:
        bm = mm_family if bd.get('mod') == 'family' else mm_board
        seen[bd['u']] = seen.get(bd['u'], 0) + 1
        bid = f"m{bd['u']}-{seen[bd['u']]}"
        parts, H = bm.draw(bd, text, wrap)
        markers = '<marker id="bar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker>'
        open(os.path.join(OUT, bid + '.svg'), 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{escape(FONT)}"><defs>{markers}</defs><rect width="{W}" height="{H}" fill="#ffffff"/>' + ''.join(parts) + '</svg>')
        ent = {'id': bid, 'u': bd['u'], 'it': bd['it'], 't': bd['t'], 'obj': bd['obj'], 'tr': bd['tr'], 'sc': 1, 'big': 1,
               'q': bd['q'], 'a': bd['a'], 'say': bm.speech(bd), 'n': bm.count(bd), 'board': 1}
        i = next(j for j, m in enumerate(out) if m['u'] == bd['u'])
        out.insert(i, ent)
    units = [{'n': u, 'name': UNITS[u][0], 'col': UNITS[u][1], 'k': seen[u]} for u in ORDER if u in seen]
    json.dump({'v': 11, 'units': units, 'maps': out}, open(os.path.join(APP, 'data', 'maps.json'), 'w'), ensure_ascii=False)
    print('maps', len(out), seen, 'checks', nchk, 'formulas', sum(m['n'] for m in out))
    if '--share' in sys.argv:
        d = os.path.join(SHARE, 'maps'); os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
        lines = ['# Formula family mind maps (light theme)', '',
                 'One image per formula family: parent formula on top, derived formulas branching down, step on each arrow, cross-question box at the bottom. One metaphor object per map.', '']
        for m in out:
            shutil.copy(os.path.join(OUT, m['id'] + '.svg'), d)
            lines.append(f"- {m['id']}.svg: Unit {m['u']} · {m['t']} ({m['obj']}, {m['n']} formulas)")
        open(os.path.join(SHARE, 'maps-index.md'), 'w').write('\n'.join(lines) + '\n')

def _walk(ns):
    for n in ns:
        yield n
        yield from _walk(n['k'])

if __name__ == '__main__':
    main()
