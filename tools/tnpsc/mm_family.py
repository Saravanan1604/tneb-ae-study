"""Electrical Machines family tree card: one house story (wall = stator, fan = rotor).
TNPSC paper level. ★ = asked in a TNPSC paper (paper Q), + = added at the same level."""
from mm_base import plain

W = 760
A = '+'
COL = {'DC': ('#ea580c', '#fff4ec'), 'SM': ('#7c3aed', '#f4f0ff'), 'IM': ('#16a34a', '#eefaf2'),
       'TR': ('#0284c7', '#eef7fd'), 'SP': ('#475569', '#f1f5f9')}

FAM = dict(
  u=5, it='i3', mod='family',
  t='Electrical Machines: குடும்ப மரம் (family tree)',
  obj='🏠 ஒரு வீடு: சுவர் = stator (நிற்கும்), மின்விசிறி = rotor (சுற்றும்)',
  tr='DC-க்கு brush, Sync-க்கு ring, IM-க்கு slip, TR-க்கு சுற்றல் இல்லை. IM = சுற்றும் transformer.',
  big=['எல்லா machine-ம் ஒரே விதி: magnetic field + current → force (motor), field + இயக்கம் → EMF (generator).',
       'இரண்டு supply (doubly excited): DC machine, Synchronous. ஒரே supply (singly excited): Induction, Transformer, மறுபக்கம் induction மூலம் current வரும்.',
       'சுற்றும் machine எல்லாம் reversible: motor ↔ generator. Commutator → DC, slip ring → AC.',
       '★ = TNPSC paper-ல் வந்தது (paper, Q எண்). + = அதே level-ல் நான் சேர்த்தது.'],
  q='எந்த machine-க்கு slip உண்டு? எது தானே start ஆகாது?',
  a='Induction-க்கு slip உண்டு; Synchronous தானே start ஆகாது',
  machines=[
   ('DC', 'DC Machine (motor, generator)', 'இரட்டை supply', [
      ('சுவர் (stator)', 'Yoke, field poles, pole shoe, DC field winding'),
      ('விசிறி (rotor)', 'Armature core + winding, commutator; brush வழியே supply'),
      ('Principle', 'Motor F = BIL (Fleming இடது கை); generator e = Blv (வலது கை)'),
      ('Losses', 'Cu (armature, field), iron (hysteresis, eddy), mechanical'),
      ('Slip', 'இல்லை; load கூடினால் speed சற்று குறையும்')],
     [('ஏன் back EMF? சுற்றும் motor generator போலவும் EMF தரும்: E_b = V − I_a R_a, current-ஐ தானே குறைக்கும்', ['04/2026 Q190', '09/2025 Q184']),
      ('E ∝ φN; speed N ∝ E_b/φ', ['04/2026 Q189', 'PG Q157']),
      ('Commutation: armature-ல் ஓடுவது AC (f = PN/120), commutator அதை DC ஆக்கும்; interpole armature-உடன் series', ['PG Q156']),
      ('Armature reaction: armature flux main flux-ஐ சாய்த்து குறைக்கும்; interpole, compensating winding சரிசெய்யும்', [A]),
      ('Wave winding = high V, low I; lap-ல் ஒரு path current = I_a/P', ['09/2025 Q180', 'PG Q155'])]),
   ('SM', 'Synchronous Machine (alternator, motor)', 'இரட்டை supply', [
      ('சுவர் (stator)', '3-φ armature winding (AC)'),
      ('விசிறி (rotor)', 'DC field, slip ring வழியே; salient pole (hydro, மெதுவு), cylindrical (thermal, வேகம்)'),
      ('Principle', 'Rotor காந்தம் சுவரின் rotating field-உடன் lock: N = N_s = 120f/P'),
      ('Losses', 'Cu, iron, mechanical, excitation'),
      ('Slip', 'பூஜ்யம்; load angle δ மட்டும் மாறும்')],
     [('ஏன் தானே start ஆகாது? Rotor கனம், field ஒவ்வொரு half cycle-லும் திசை மாறும் → சராசரி torque 0; damper winding IM போல start செய்யும்', ['04/2026 Q181', 'PG Q145']),
      ('V-curve: I_a vs I_f; குறைந்த excitation lagging, அதிக excitation leading', ['04/2026 Q178', 'PG Q144']),
      ('Load கூடினாலும் speed மாறாது; stator AC + rotor DC = doubly excited', ['09/2025 Q165', '04/2026 Q188']),
      ('Alternator: lagging pf-ல் V < E; parallel-க்கு same V, f, phase (equal rating தேவையில்லை)', ['09/2025 Q172', 'Q170'])]),
   ('IM', 'Induction Machine (motor, generator)', 'ஒரே supply', [
      ('சுவர் (stator)', '3-φ winding → rotating field, N_s = 120f/P'),
      ('விசிறி (rotor)', 'Supply இல்லை; squirrel cage (bars + end rings) அல்லது slip ring (external R)'),
      ('Principle', 'Rotating field rotor-ல் EMF, current induce செய்யும் → torque (சுற்றும் transformer)'),
      ('Losses', 'Stator Cu, iron, rotor Cu = s × P_g, mechanical'),
      ('Slip', 'உண்டு: s = (N_s − N)/N_s')],
     [('ஏன் N_s-ஐ தொடாது? N = N_s ஆனால் relative motion 0 → rotor EMF 0 → torque 0', [A]),
      ('IM = secondary short செய்த transformer; rotor frequency f₂ = s f', ['09/2025 Q161', '04/2026 Q186']),
      ('Slip ring rotor: external R → அதிக starting torque; double cage: outer high R, inner low R', ['04/2026 Q40', '09/2025 Q167']),
      ('Slip-ஐ அளக்க stroboscope', ['04/2026 Q183']),
      ('Induction generator: N > N_s (negative slip); reactive power grid அல்லது capacitor-லிருந்து', [A])]),
   ('TR', 'Transformer (1-φ, 3-φ)', 'ஒரே supply', [
      ('சுவர் மட்டும்', 'Core + primary, secondary winding; சுற்றும் விசிறி இல்லை'),
      ('Principle', 'Mutual induction: E = 4.44 f N φ_m; step up அல்லது step down, இரு திசையிலும்'),
      ('Losses', 'Iron (constant), Cu (∝ load²); mechanical loss இல்லை → η மிக அதிகம்'),
      ('Slip', 'இல்லை (சுற்றல் இல்லை)')],
     [('ஏன் DC-ல் வேலை செய்யாது? Flux மாறாது → EMF 0; winding R மட்டும் → பெரிய current, எரியும்', [A]),
      ('Regulation = (V_NL − V_FL)/V_FL; lagging pf-ல் அதிகம்', [A]),
      ('Ideal: losses இல்லை, leakage இல்லை; core flux load-ஆல் மாறாது', ['09/2025 Q181', 'Q177']),
      ('OC test → core loss; SC test → full-load Cu loss', ['09/2025 Q174', '04/2026 Q191'])]),
   ('SP', 'Special machines (syllabus கடைசி)', 'கூடுதல் அறை', [],
     [('PMSM: stator 3-φ AC, rotor permanent magnet, N_s-ல் ஓடும்', [A]),
      ('BLDC: DC supply, electronic switching (commutator இல்லை), rotor magnet', ['09/2025 Q169']),
      ('Stepper: DC pulse ஒவ்வொன்றுக்கும் ஒரு step; holding torque', ['09/2025 Q162', 'PG Q141', 'Q142']),
      ('Hysteresis motor rotor = hard steel (அதிக retentivity)', ['PG Q147'])]),
  ],
  strip=(['', 'DC', 'Sync', 'IM', 'TR'],
         [('Supply', 'DC, இரண்டிலும்', 'AC + DC field', 'AC stator', 'AC primary'),
          ('Speed', 'சற்று குறையும்', 'N_s நிலை', 'N_s-க்கு கீழ்', '—'),
          ('Slip', 'இல்லை', '0', 'உண்டு', '—'),
          ('தானே start', 'ஆம்', 'இல்லை', 'ஆம்', '—'),
          ('Rotor இணைப்பு', 'Commutator', 'Slip ring', 'Cage / ring', 'இல்லை')]),
)

def _fan(x, y, r, col, blades=3, spin=0):
    import math
    s = f'<circle cx="{x}" cy="{y}" r="{r+10}" fill="#ffffff" stroke="#94a3b8" stroke-width="5"/>'
    for k in range(blades):
        a = spin + k * 2 * math.pi / blades
        bx, by = x + r * math.cos(a), y + r * math.sin(a)
        s += f'<ellipse cx="{(x+bx)/2:.1f}" cy="{(y+by)/2:.1f}" rx="{r/2:.1f}" ry="5" fill="{col}" transform="rotate({math.degrees(a):.0f} {(x+bx)/2:.1f} {(y+by)/2:.1f})"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="5" fill="#334155"/>'

def scene(T):
    s = ['<path d="M8,70 L358,6 L708,70 z" fill="#fde68a" stroke="#d97706" stroke-width="2"/>',
         '<rect x="20" y="70" width="676" height="190" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>']
    s.append(T(358, 50, 'ஒரே வீடு, நான்கு அறை', 1, '#92400e', 800, 'middle'))
    rooms = [('DC', 'Brush விசிறி', 'commutator திருப்பும்'), ('SM', 'காந்த lock விசிறி', 'சரியாக N_s'),
             ('IM', 'துரத்தும் விசிறி', 'பின்னால் (slip)'), ('TR', 'விசிறி இல்லை', 'சுவர் வழியே power')]
    for i, (k, l1, l2) in enumerate(rooms):
        x0 = 20 + i * 169; cx = x0 + 84; col = COL[k][0]
        if i: s.append(f'<line x1="{x0}" y1="70" x2="{x0}" y2="260" stroke="#d97706" stroke-width="2"/>')
        s.append(f'<rect x="{cx-26}" y="80" width="52" height="22" rx="11" fill="{col}"/>')
        s.append(T(cx, 96, {'SM': 'Sync'}.get(k, k), 1, '#ffffff', 800, 'middle'))
        if k == 'TR':
            s.append(f'<rect x="{cx-40}" y="122" width="80" height="64" rx="6" fill="none" stroke="#64748b" stroke-width="8"/>')
            for xx in (cx - 40, cx + 40):
                for j in range(4):
                    s.append(f'<ellipse cx="{xx}" cy="{132+j*14}" rx="13" ry="5" fill="none" stroke="{col}" stroke-width="3"/>')
        else:
            s.append(_fan(cx, 154, 30, col, 3, {'DC': 0.3, 'SM': 1.0, 'IM': 1.8}[k]))
            if k == 'DC':
                s.append(f'<rect x="{cx-50}" y="148" width="9" height="14" fill="#1f2937"/><rect x="{cx+41}" y="148" width="9" height="14" fill="#1f2937"/>')
            if k == 'SM':
                s.append(f'<text x="{cx+44}" y="124" font-size="16" fill="{col}" font-weight="800">N</text><text x="{cx-56}" y="196" font-size="16" fill="{col}" font-weight="800">S</text>')
            if k == 'IM':
                s.append(f'<path d="M{cx+30},112 A46,46 0 0 1 {cx+46},150" stroke="{col}" stroke-width="3" fill="none" stroke-dasharray="5 4" marker-end="url(#bar)"/>')
        s.append(T(cx, 222, l1, 0, '#1f2937', 700, 'middle', True))
        s.append(T(cx, 242, l2, 0, '#475569', 600, 'middle', True))
    s.append(T(358, 284, 'சுவர் = stator (நிற்கும்) · மின்விசிறி = rotor (சுற்றும்)', 0, '#111827', 700, 'middle'))
    return ''.join(s)

SCENE_H = 296

def draw(bd, text, wrap):
    from mind_maps import tw
    pad = 22; col = '#ea580c'; P = []
    tl = wrap(bd['t'], 24, W - 2 * pad - 10); hh = 30 + 30 * len(tl) + 6
    P.append(f'<rect x="0" y="0" width="{W}" height="{hh+4}" fill="{col}" opacity="0.10"/><rect x="0" y="0" width="8" height="{hh+4}" fill="{col}"/>')
    P.append(text(pad, 24, 'Unit 5 · Machines family tree · TNPSC level', 13, col, 700))
    yy = 54
    for ln in tl:
        P.append(text(pad, yy, ln, 24, '#111827', 800)); yy += 30
    y = hh + 16
    cl = wrap('ஒரே பொருள்: ' + bd['obj'], 15, W - 2 * pad - 28)
    ch = 14 + 21 * len(cl)
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{ch}" rx="15" fill="#e0f2fe" stroke="#7dd3fc"/>')
    yy = y + 22
    for ln in cl:
        P.append(text(pad + 14, yy, ln, 15, '#075985', 700)); yy += 21
    y += ch + 12
    tl = wrap('🧠 ' + bd['tr'], 16, W - 2 * pad - 28); th = 16 + 22 * len(tl)
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{th}" rx="12" fill="#fef9c3" stroke="#fde047"/>')
    yy = y + 26
    for ln in tl:
        P.append(text(pad + 14, yy, ln, 16, '#713f12', 700, formula=True)); yy += 22
    y += th + 12
    il = []
    for b in bd['big']:
        il += wrap('• ' + b, 14.5, W - 2 * pad - 28)
    bh = 44 + 21 * len(il) + 8
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{bh}" rx="12" fill="#f5f3ff" stroke="#c4b5fd"/>')
    P.append(text(pad + 14, y + 26, '🌱 அடிப்படை யோசனை (Big picture)', 15.5, '#5b21b6', 800))
    yy = y + 50
    for ln in il:
        P.append(text(pad + 14, yy, ln, 14.5, '#1f2937', 400, formula=True)); yy += 21
    y += bh + 14
    def T(x, yv, s, big, fill, weight, anchor, formula=False):
        return text(x, yv, s, 15 if big else 13, fill, weight, anchor, formula)
    P.append(f'<g transform="translate({pad},{y})">' + scene(T) + '</g>')
    y += SCENE_H + 16
    # tree: root -> two groups -> machines
    rw = 300
    P.append(f'<rect x="{(W-rw)/2}" y="{y}" width="{rw}" height="40" rx="10" fill="#111827"/>')
    P.append(text(W / 2, y + 26, 'Electrical Machines', 17, '#ffffff', 800, 'middle'))
    gy = y + 76
    groups = [(196, 'இரட்டை supply', '(Doubly excited)', ['DC', 'SM']), (564, 'ஒரே supply', '(Singly excited)', ['IM', 'TR'])]
    for gx, g1, g2, ms in groups:
        P.append(f'<path d="M{W/2},{y+40} V{y+58} H{gx} V{gy}" stroke="#64748b" stroke-width="2.5" fill="none"/>')
        P.append(f'<rect x="{gx-150}" y="{gy}" width="300" height="50" rx="10" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>')
        P.append(text(gx, gy + 22, g1, 15.5, '#111827', 800, 'middle'))
        P.append(text(gx, gy + 41, g2, 13, '#475569', 600, 'middle'))
        for j, m in enumerate(ms):
            mx = gx - 75 + j * 150; c1, c2 = COL[m]
            P.append(f'<path d="M{gx},{gy+50} V{gy+62} H{mx} V{gy+74}" stroke="#94a3b8" stroke-width="2" fill="none"/>')
            P.append(f'<rect x="{mx-66}" y="{gy+74}" width="132" height="32" rx="16" fill="{c1}"/>')
            P.append(text(mx, gy + 95, {'DC': 'DC machine', 'SM': 'Synchronous', 'IM': 'Induction', 'TR': 'Transformer'}[m], 14, '#ffffff', 800, 'middle'))
    P.append(text(W / 2, gy + 130, 'IM = சுற்றும் transformer · Special: PMSM, BLDC, Stepper', 13.5, '#475569', 700, 'middle'))
    y = gy + 148
    # machine cards
    tx0, mx = pad + 14, W - pad - 10
    tw_ = mx - 160 - tx0
    for key, name, grp, common, qs in bd['machines']:
        c1, c2 = COL[key]
        P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="38" rx="10" fill="{c1}"/>')
        P.append(text(pad + 14, y + 25, name, 17, '#ffffff', 800))
        P.append(text(W - pad - 14, y + 25, grp, 13, '#ffffff', 700, 'end'))
        y += 44
        if common:
            rows = []
            for lab, val in common:
                rows.append((lab, wrap(val, 14, W - 2 * pad - 170)))
            h = sum(len(v) * 20 + 8 for _, v in rows) + 12
            P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{h}" rx="10" fill="{c2}" stroke="{c1}" stroke-opacity="0.35"/>')
            yy = y + 24
            for lab, v in rows:
                P.append(text(pad + 14, yy, lab, 13.5, c1, 800))
                for l in v:
                    P.append(text(pad + 150, yy, l, 14, '#111827', 500, formula=True)); yy += 20
                yy += 8
            y += h + 6
        P.append(text(pad + 6, y + 18, '❓ இந்த machine-க்கு மட்டும்', 14, c1, 800)); y += 26
        for i, (txt, marks) in enumerate(qs):
            ln = wrap(txt, 14, tw_)
            if marks == [A]:
                ml, mc = ['+ சேர்த்தது'], '#64748b'
            else:
                ml, mc = wrap('★ ' + ', '.join(marks), 12, 140), '#15803d'
            h = max(len(ln) * 20, len(ml) * 17) + 12
            P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{h}" fill="{c2 if i % 2 == 0 else "#ffffff"}"/>')
            P.append(f'<rect x="{pad}" y="{y}" width="4" height="{h}" fill="{c1}"/>')
            yy = y + 21
            for l in ln:
                P.append(text(tx0, yy, l, 14, '#111827', 500, formula=True)); yy += 20
            yy = y + 20
            for l in ml:
                P.append(text(mx, yy, l, 12, mc, 700, 'end')); yy += 17
            y += h
        y += 18
    # comparison strip
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="34" rx="8" fill="#111827"/>')
    P.append(text(pad + 12, y + 23, '📋 Revision strip: ஒரே பார்வையில்', 16, '#ffffff', 800)); y += 40
    head, rows = bd['strip']
    xs = [pad, pad + 128, pad + 128 + 146, pad + 128 + 292, pad + 128 + 438]
    cw = 146
    for j, hd in enumerate(head):
        if j:
            k = ['', 'DC', 'SM', 'IM', 'TR'][j]
            P.append(f'<rect x="{xs[j]+3}" y="{y}" width="{cw-6}" height="28" rx="14" fill="{COL[k][0]}"/>')
            P.append(text(xs[j] + cw / 2, y + 19, hd, 14, '#ffffff', 800, 'middle'))
    y += 34
    for i, r in enumerate(rows):
        cells = [wrap(c, 13.5, cw - 12) for c in r[1:]]
        h = max(len(c) for c in cells) * 19 + 14
        P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{h}" fill="{"#f8fafc" if i % 2 == 0 else "#ffffff"}"/>')
        P.append(text(pad + 8, y + 22, r[0], 13.5, '#111827', 800))
        for j, c in enumerate(cells):
            yy = y + 22
            for l in c:
                P.append(text(xs[j + 1] + cw / 2, yy, l, 13.5, '#1f2937', 500, 'middle', formula=True)); yy += 19
        y += h
    y += 16
    ql = wrap('கேள்வி: ' + bd['q'], 14.5, W - 2 * pad - 28)
    al = wrap('விடை: ' + bd['a'], 14.5, W - 2 * pad - 28)
    xh = 40 + 21 * (len(ql) + len(al)) + 8
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{xh}" rx="12" fill="#f0fdf4" stroke="#86efac"/>')
    P.append(text(pad + 14, y + 26, '🔁 5 second கேள்வி', 15.5, '#166534', 800))
    yy = y + 48
    for l in ql:
        P.append(text(pad + 18, yy, l, 14.5, '#1f2937', 600, formula=True)); yy += 21
    for l in al:
        P.append(text(pad + 18, yy, l, 14.5, '#15803d', 800, formula=True)); yy += 21
    y += xh + 16
    return P, int(y)

def speech(bd):
    out = [bd['t'], 'ஒரே பொருள்: ' + bd['obj'], bd['tr'], 'அடிப்படை யோசனை: ' + ' '.join(bd['big'][:-1])]
    for key, name, grp, common, qs in bd['machines']:
        out.append(name + ', ' + grp)
        out += [f'{a}: {b}' for a, b in common]
        out += [q for q, _ in qs]
    return '. '.join(plain(s).strip(' .') for s in out)

def count(bd):
    return sum(len(m[3]) + len(m[4]) for m in bd['machines'])
