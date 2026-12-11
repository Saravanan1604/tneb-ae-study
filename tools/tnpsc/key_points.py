# One-page "Discussion key points" sheet -> PNG (A4 at 200 dpi) and a one-page PDF.
# Usage: python3 key_points.py SHEET OUT_DIR TAMIL_FONT_DIR   (SHEET: a key of SHEETS below, e.g. network, capind)
# Tamil text is shaped with Pillow's Raqm layout; Latin text and symbols use DejaVu Sans.
import sys, os, re
from PIL import Image, ImageDraw, ImageFont

SHEET, OUT, TFD = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
W, H = 1654, 2339
M, GAP = 52, 26
COLW = (W - 2 * M - GAP) // 2
RAQM = ImageFont.Layout.RAQM
DV = '/usr/share/fonts/truetype/dejavu/'
F = {}
def font(kind, size):
    k = (kind, size)
    if k not in F:
        path = {'r': DV + 'DejaVuSans.ttf', 'b': DV + 'DejaVuSans-Bold.ttf',
                'tr': TFD + '/noto-sans-tamil-tamil-400-normal.woff2', 'tb': TFD + '/noto-sans-tamil-tamil-700-normal.woff2'}[kind]
        F[k] = ImageFont.truetype(path, size, layout_engine=RAQM)
    return F[k]

TAM = re.compile(r'[஀-௿]+')
def runs(text, bold, size):
    """Split one word into (text, font) runs: Tamil script with the Tamil font, the rest with DejaVu."""
    out, i = [], 0
    for m in TAM.finditer(text):
        if m.start() > i: out.append((text[i:m.start()], font('b' if bold else 'r', size)))
        out.append((m.group(), font('tb' if bold else 'tr', size))); i = m.end()
    if i < len(text): out.append((text[i:], font('b' if bold else 'r', size)))
    return out

def words(line, size, base_bold=False):
    """'**x**' marks bold. Returns a list of words, each a list of (text, font) runs."""
    ws, bold = [], base_bold
    for part in re.split(r'(\*\*)', line):
        if part == '**': bold = not bold; continue
        for w in re.split(r'(?<= )', part):
            if not w: continue
            if ws and not ws[-1][1] and not w.startswith(' ') and not ws[-1][0][-1][0].endswith(' '):
                ws[-1][0].extend(runs(w, bold, size))  # glue bold/normal pieces of one word
            else:
                ws.append([runs(w, bold, size), False])
    return [w[0] for w in ws]

def wlen(word): return sum(f.getlength(t) for t, f in word)

def wrap(line, size, width, bold=False):
    lines, cur, cw = [], [], 0
    for w in words(line, size, bold):
        l = wlen(w)
        if cur and cw + l > width and ''.join(t for t, _ in w).strip():
            lines.append(cur); cur, cw = [], 0
            if not ''.join(t for t, _ in w).strip(): continue
            w = [(w[0][0].lstrip(), w[0][1])] + w[1:]; l = wlen(w)
        cur.append(w); cw += l
    if cur: lines.append(cur)
    return lines

def draw_line(d, x, y, line, fill):
    for w in line:
        for t, f in w:
            d.text((x, y), t, font=f, fill=fill); x += f.getlength(t)

# ---------- content (checked by hand: every number below was recomputed) ----------
# Line kinds: '' plain, '!' trap (red), '~' Tamil hint (green), '>' example (blue tint)
CARDS_NETWORK = [
 ('1', 'Two sources in parallel (Millman)', '#2563eb', [
   ('', '50 V with 10 Ω and 25 V with 5 Ω, in parallel:'),
   ('>', 'V = (50/10 + 25/5) ÷ (1/10 + 1/5) = 10 ÷ 0.3 = **33.3 V**'),
   ('!', 'Trap: simple average (50 + 25)/2 = 37.5 V is wrong.'),
   ('', 'The answer leans to the source with the smaller R.'),
   ('~', 'சின்ன R பக்கம் voltage சாயும்.')]),
 ('2', 'Current divider and quick tricks', '#0d9488', [
   ('', '12 V, 2 Ω in series with (6 Ω ∥ 3 Ω):'),
   ('>', '6 ∥ 3 = 18/9 = 2 Ω → Req = 4 Ω → I = 12/4 = **3 A**'),
   ('>', 'I(6 Ω) = 3 × 3/9 = **1 A**,  I(3 Ω) = 3 × 6/9 = **2 A**'),
   ('!', 'Traps: do not drop the series 2 Ω; 12/4 = 3 A, not 4 A.'),
   ('', 'Two R in parallel = product/sum. n equal R in parallel = R/n.'),
   ('', 'Voltage divider: multiply by the SAME R. Balanced bridge (R1·R4 = R2·R3): no current in the middle R.'),
   ('~', 'Current: எதிர்பக்க R-ஆல multiply. சின்ன R-ல அதிக current.')]),
 ('3', 'Maximum power transfer (DC)', '#ea580c', [
   ('', 'Max power when **RL = Rth** (= source resistance).'),
   ('>', '10 V, Rs = 2 Ω → RL = 2 Ω, I = 10/4 = 2.5 A, VL = 5 V'),
   ('>', 'Pmax = Vth²/4Rth = 100/8 = **12.5 W**  (= VL²/RL = 25/2)'),
   ('!', 'Trap: 10 V × 2.5 A = 25 W is wrong. Use the LOAD voltage.'),
   ('', 'At max power the load gets Vth/2, so efficiency is only **50%**.'),
   ('~', 'Source V → 4R. Load V → வெறும் R.')]),
 ('4', 'Ideal sources', '#7c3aed', [
   ('', 'Ideal voltage source: internal R = 0 → **short** it when finding Rth.'),
   ('', 'Ideal current source: internal R = ∞ → **open** it when finding Rth.'),
   ('', 'Real sources always have a small internal R, so the load never gets the full voltage.'),
   ('~', 'V source → short, I source → open. உள் R: 0 / ∞.')]),
 ('5', 'Thevenin in two steps', '#16a34a', [
   ('', '**Rth:** remove the load, short V sources, open I sources. Keep every other R as it is, then combine.'),
   ('', '**Vth:** open-circuit voltage at the load terminals. R across the terminals → voltage divider. With an I source, multiply only by the R the current flows through.'),
   ('>', '4 A ∥ 6 Ω, then 3 Ω in series to the output: Rth = 6 + 3 = **9 Ω**, Vth = 4 × 6 = **24 V** (no current in the 3 Ω)'),
   ('>', 'Pmax = 24²/(4 × 9) = 576/36 = (24/6)² = **16 W**'),
   ('', 'Shortcut: cancel before you square.'),
   ('~', 'Load open-ஆ இருந்தா 3 Ω-ல current இல்ல.')]),
 ('6', 'Load voltage from Thevenin', '#dc2626', [
   ('', '**VL = Vth × RL/(Rth + RL).** Vth itself does not change with the load.'),
   ('>', 'Vth 10 V, Rth 2 Ω, RL 2 Ω → VL = 5 V. No load (open) → full 10 V.'),
   ('>', '20 V, 4 Ω in series, 4 Ω across: Rth = 4 ∥ 4 = 2 Ω, Vth = 20 × 4/8 = 10 V → RL = 2 Ω, Pmax = **12.5 W**'),
   ('!', 'Trap: the 4 Ω across the terminals is part of the circuit, not the load.'),
   ('~', 'Vth மாறாது; VL தான் divider.')]),
 ('7', 'When RL = Rth is NOT the answer', '#4f46e5', [
   ('', 'RL fixed, source R can change → **Rs = 0** gives max power.'),
   ('', 'AC: **ZL = Zth*** (complex conjugate).'),
   ('', 'AC with a pure resistive load: **RL = |Zth|**.'),
   ('!', 'TNPSC AE past papers ask DC level only. Conjugate load: GATE EE 2014 only. No dependent-source Thevenin sums in TNPSC.'),
   ('~', 'TNPSC-க்கு DC level போதும்.')]),
 ('8', 'Norton equivalent', '#db2777', [
   ('', 'Norton = current source IN in parallel with RN (RN = Rth).'),
   ('>', '20 V, 4 Ω in series, 4 Ω across: RN = 4 ∥ 4 = **2 Ω**'),
   ('>', 'IN: short the output; the 4 Ω across carries no current → IN = 20/4 = **5 A**'),
   ('>', 'Check: IN × RN = 5 × 2 = 10 V = Vth ✓'),
   ('~', 'Short பண்ணா குறுக்கே உள்ள R-ல current இல்ல.')]),
 ('9', 'TNPSC past questions on this', '#b45309', [
   ('', '**09/2025 Q57:** R at A–B for max power → **5 Ω**  (8 ∥ (4 + 4) + 1)'),
   ('', '**09/2025 Q62:** Rth of a resistor network → **26.39 Ω**'),
   ('', '**PG paper Q85:** Norton → **5 A and 2 Ω** (uses linearity)'),
   ('', '**04/2026 Q145–146, 09/2025 Q53, Q60:** Thevenin and Norton definitions'),
   ('', 'Practise in the app: Unit 1 → Thevenin & Norton.')]),
]

CARDS_CAPIND = [
 ('1', 'Why the ½ in stored energy', '#0d9488', [
   ('', 'Charging: the voltage rises from 0 to V gradually, so the average is **V/2**.'),
   ('>', 'W = Q × V/2 = **½QV = ½CV² = Q²/2C**'),
   ('', 'Inductor: flux linkage ψ = LI, so W = ½ψI = **½LI²**.'),
   ('', 'The square comes from multiplying (Q = CV, then × V), not from adding.'),
   ('', 'Memory hook: same shape as ½mv².'),
   ('~', 'மெதுவா ஏறுது, அதனால சராசரி V/2.')]),
 ('2', 'Capacitors in series and parallel', '#2563eb', [
   ('', '**Series:** product/sum, Cs = C1C2/(C1 + C2). Same Q, so **V ∝ 1/C**.'),
   ('>', '100 µF + 25 µF in series on 100 V: Cs = 20 µF, V(100 µF) = 100 × 25/125 = **20 V**, V(25 µF) = **80 V**'),
   ('!', 'Trap: the SMALLER C takes the BIGGER voltage. Do not swap them.'),
   ('', '**Parallel:** add, Cp = C1 + C2. Same V, and Q = CV for each.'),
   ('>', '1 µF and 2 µF in parallel on 100 V → Q = **100 µC** and **200 µC**'),
   ('~', 'Series-ல சின்ன C-க்கு அதிக V.')]),
 ('3', 'Inductors in series and parallel', '#7c3aed', [
   ('', 'Uncoupled L follows the resistor rules: series **L1 + L2**, parallel **L1L2/(L1 + L2)**.'),
   ('', 'Capacitors are the opposite way round.'),
   ('~', 'L-ஐ R மாதிரியே சேர். C மட்டும் தலைகீழ்.')]),
 ('4', 'Time constant and damping', '#ea580c', [
   ('', '**τ = Rth·C** or **τ = L/Rth**. Rth is the R the C or L sees with sources killed.'),
   ('>', 'C = 0.002 F sees 30 Ω ∥ 60 Ω = 20 Ω → τ = 20 × 0.002 = **40 ms**'),
   ('', 'From energy and power: W = ½LI², P = I²R → **τ = L/R = 2W/P**.'),
   ('>', 'W = 2000 J, P = 2000 W → τ = 2 × 2000/2000 = **2 s**'),
   ('', 'After 1τ: rise to 63.2%, or decay to 36.8%.'),
   ('', 'Series RLC, critical damping: **R = 2√(L/C)**.'),
   ('~', 'C பார்க்கும் R தான் Rth.')]),
 ('5', 'Size formulas', '#16a34a', [
   ('>', 'Parallel plates: **C = ε₀εᵣA/d**'),
   ('>', 'Coil: **L = μ₀μᵣN²A/l**    Reluctance: **S = l/(μ₀μᵣA)**'),
   ('>', 'Mutual: **M = μ₀μᵣN1N2A/l**'),
   ('', 'ε₀ = 8.854 × 10⁻¹² F/m, μ₀ = 4π × 10⁻⁷ H/m.'),
   ('>', '100 turns, 5 cm², 10 cm, air core → L = 4π × 10⁻⁷ × 100² × 5 × 10⁻⁴/0.1 = **62.8 µH**'),
   ('', 'An air-core L does not depend on the current (μᵣ stays 1). An iron core saturates.'),
   ('~', 'A, N கூடினா C, L கூடும்; d, l கூடினா குறையும்.')]),
 ('6', 'Unit traps', '#db2777', [
   ('!', 'cm² = 10⁻⁴ m², mm² = 10⁻⁶ m², mm = 10⁻³ m. Change to metres first.'),
   ('!', 'µF = 10⁻⁶ F, nF = 10⁻⁹ F, mH = 10⁻³ H.'),
   ('~', 'முதல்ல எல்லாத்தையும் metre-க்கு மாத்து.')]),
 ('7', 'Supernode and supermesh', '#4f46e5', [
   ('', '**Supernode:** a voltage source between two nodes. Treat both nodes as one for KCL, and add the source equation.'),
   ('', '**Supermesh:** a current source shared by two meshes. Write KVL around the outer loop, and add the current equation.'),
   ('~', 'Supernode → V source. Supermesh → I source.')]),
 ('8', 'Common slips to watch', '#dc2626', [
   ('!', 'Series C voltages swapped: the small C gets the big V.'),
   ('!', 'The ½ forgotten: ½ × 2 mH × 5² = 25 mJ, not 50 mJ.'),
   ('!', 'Arithmetic slips: write the powers of 10 on paper.'),
   ('~', '½ மறக்காதே!')]),
 ('9', 'TNPSC past questions on this', '#b45309', [
   ('', '**09/2025 Q78:** energy in C → **½CV²**'),
   ('', '**04/2026 Q147:** 100 µF + 25 µF series, 100 V → **20 V, 80 V**'),
   ('', '**09/2025 Q85:** 1 µF ∥ 2 µF, 100 V → **100 µC, 200 µC**'),
   ('', '**PG paper Q99:** 2 mH, 5 A → **25 mJ**, v = 50e^(−5000t) V'),
   ('', '**04/2026 Q149:** τ = 20 Ω × 0.002 F = **40 ms**'),
   ('', '**04/2026 Q142:** τ = 2W/P = **2 s**'),
   ('', '**09/2025 Q77:** ε₀εᵣA/d → **1.349 nF**; **04/2026 Q101:** μ₀N²A/l → **62.8 µH**'),
   ('', '**04/2026 Q102:** S = l/(μ₀A) → **1.25 × 10⁹ AT/Wb**'),
   ('!', 'Depth: only one-formula questions. Never a DC steady-state or t = 0⁺ sum, an air-gap circuit or a two-layer dielectric.'),
   ('~', 'TNPSC-க்கு ஒரு formula போதும்.')]),
]

SHEETS = {
 'network': dict(name='TNPSC-AE-Key-Points-2026-12-11-Network-Theorems', cards=CARDS_NETWORK,
   title='Network theorems: key points', sub='TNPSC AE · EEE · Unit 1 Electrical Circuits', date='From our discussion, 11 Dec 2026',
   box=('Order of work', 'Rth → Vth → formula', 'Redraw after each step'),
   foot='TNPSC AE study app · Discussion key points · practise these in Unit 1 → Thevenin & Norton'),
 'capind': dict(name='TNPSC-AE-Key-Points-2026-12-11-Capacitors-Inductors', cards=CARDS_CAPIND,
   title='Capacitors and inductors: key points', sub='TNPSC AE · EEE · Unit 1 Circuits and Unit 2 Fields', date='From our discussion, 11 Dec 2026',
   box=('Energy', '½CV²  ·  ½LI²', 'Same shape as ½mv²'),
   foot='TNPSC AE study app · Discussion key points · practise in Unit 1 → Inductor and capacitor, Transients; Unit 2 → Capacitance'),
}
S = SHEETS[SHEET]; NAME, CARDS = S['name'], S['cards']

BODY, HEAD, PAD, LG = 25, 28, 20, 9
def tint(hexc, a):
    r, g, b = int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16)
    return tuple(round(255 - (255 - c) * a) for c in (r, g, b))

def layout(card):
    n, title, col, lines = card
    tl = wrap(title, HEAD, COLW - 2 * PAD - 58, bold=True)
    h = PAD + len(tl) * (HEAD + 12) + 14
    blocks = []
    for kind, text in lines:
        prefix = {'!': '⚠ ', '': '• ', '>': '', '~': ''}[kind]
        wl = wrap(prefix + text, BODY, COLW - 2 * PAD - (24 if kind in ('>', '~') else 0))
        bh = len(wl) * (BODY + LG) + (14 if kind in ('>', '~') else 6)
        blocks.append((kind, wl, bh)); h += bh
    return tl, blocks, h + PAD - 6

def render():
    img = Image.new('RGB', (W, H), '#f6f7fb'); d = ImageDraw.Draw(img)
    # header band
    d.rounded_rectangle((M, 36, W - M, 196), 26, fill='#0f766e')
    d.rounded_rectangle((W - M - 330, 36, W - M, 196), 26, fill='#0e7490')
    d.rectangle((W - M - 330, 36, W - M - 300, 196), fill='#0e7490')
    tsize = 46
    while font('b', tsize).getlength(S['title']) > W - 2 * M - 400: tsize -= 2
    d.text((M + 34, 58 + (46 - tsize) // 2), S['title'], font=font('b', tsize), fill='white')
    d.text((M + 34, 120), S['sub'], font=font('r', 26), fill='#ccfbf1')
    d.text((M + 34, 156), S['date'], font=font('r', 24), fill='#ccfbf1')
    d.text((W - M - 300, 70), S['box'][0], font=font('b', 26), fill='white')
    d.text((W - M - 300, 110), S['box'][1], font=font('r', 25), fill='#e0f2fe')
    d.text((W - M - 300, 146), S['box'][2], font=font('r', 23), fill='#e0f2fe')
    # cards: masonry into the shorter column
    ys = [228, 228]
    L = [(c, layout(c)) for c in CARDS]
    for card, (tl, blocks, h) in L:
        c = 0 if ys[0] <= ys[1] else 1
        x, y = M + c * (COLW + GAP), ys[c]
        n, title, col, _ = card
        d.rounded_rectangle((x + 3, y + 5, x + COLW + 3, y + h + 5), 22, fill='#e3e6ee')
        d.rounded_rectangle((x, y, x + COLW, y + h), 22, fill='white', outline=tint(col, .35), width=2)
        d.rounded_rectangle((x, y, x + 12, y + h), 6, fill=col)
        cx, cy = x + PAD + 18, y + PAD + 18
        d.ellipse((cx - 19, cy - 19, cx + 19, cy + 19), fill=col)
        d.text((cx, cy), n, font=font('b', 24), fill='white', anchor='mm')
        yy = y + PAD
        for ln in tl:
            draw_line(d, x + PAD + 52, yy + 2, ln, col); yy += HEAD + 12
        yy += 14
        for kind, wl, bh in blocks:
            if kind in ('>', '~'):
                bg = tint(col, .10) if kind == '>' else '#ecfdf5'
                d.rounded_rectangle((x + PAD, yy - 4, x + COLW - PAD, yy + bh - 12), 12, fill=bg)
            fill = {'!': '#b91c1c', '~': '#047857', '>': '#1f2937', '': '#1f2937'}[kind]
            ox = 12 if kind in ('>', '~') else 0
            for ln in wl:
                draw_line(d, x + PAD + ox, yy + 3, ln, fill); yy += BODY + LG
            yy += bh - len(wl) * (BODY + LG)
        ys[c] = y + h + GAP
    bottom = max(ys)
    d.text((W // 2, H - 40), S['foot'], font=font('r', 20), fill='#6b7280', anchor='mm')
    return img, bottom

for BODY in (25, 24, 23, 22, 21):
    HEAD, LG = BODY + 3, max(6, BODY - 16)
    img, bottom = render()
    if bottom <= H - 70: break
print('body', BODY)
print('content bottom', bottom, 'of', H - 70)
png = os.path.join(OUT, NAME + '.png'); img.save(png, optimize=True)
img.save(os.path.join(OUT, NAME + '.pdf'), 'PDF', resolution=200.0)
print(png)
