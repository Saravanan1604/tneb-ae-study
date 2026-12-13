"""Simple story scenes drawn at the top of a mind map (light theme). Local box 716 x 220.
Each scene uses the same one object as its map. T(x, y, s, size, fill, weight, anchor, formula) draws text."""
import math

H = 220
O, B, P, G, K, Y = '#ea580c', '#0284c7', '#7c3aed', '#16a34a', '#374151', '#ca8a04'

def box(x, y, w, h, fill, stroke, rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'

def arrow(x1, y1, x2, y2, col, w=3):
    a = math.atan2(y2 - y1, x2 - x1); L = 11
    p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
    p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')

def seesaw(T):
    s = [f'<line x1="110" y1="100" x2="606" y2="160" stroke="{K}" stroke-width="7" stroke-linecap="round"/>',
         f'<polygon points="358,133 328,172 388,172" fill="#fde68a" stroke="{Y}" stroke-width="2"/>']
    for x, lab in ((150, 'V'), (222, 'N')):
        y = 100 + (x + 28 - 110) * 0.121 - 46
        s += [box(x, y, 56, 42, '#ffedd5', O), T(x + 28, y + 29, lab, 22, O, 800, 'middle', True)]
    y = 100 + (548 - 110) * 0.121 - 46
    s += [box(520, y, 56, 42, '#e0f2fe', B), T(548, y + 29, 'I', 22, B, 800, 'middle', True)]
    s += [T(186, 34, 'நண்பர்கள் ↑ (ஒன்றாக ஏறும்)', 15, O, 700, 'middle'),
          T(548, 92, 'எதிரி ↓', 15, B, 700, 'middle'),
          T(358, 194, 'நடு: power (VA) அசையாது', 15, K, 700, 'middle'),
          T(358, 213, 'pivot உராய்வு = iron loss (எப்போதும்) · இருக்கை எடை² = Cu loss', 13, '#6b7280', 500, 'middle')]
    return ''.join(s)

def cyclist(T):
    s = [f'<line x1="40" y1="172" x2="676" y2="172" stroke="#d1d5db" stroke-width="3"/>']
    for cx in (250, 362):
        s.append(f'<circle cx="{cx}" cy="145" r="26" fill="none" stroke="{K}" stroke-width="4"/>')
    s += [f'<polyline points="250,145 296,108 350,108 362,145 296,145 296,108" fill="none" stroke="{O}" stroke-width="4" stroke-linejoin="round"/>',
          f'<circle cx="318" cy="56" r="13" fill="#fed7aa" stroke="{O}" stroke-width="2"/>',
          f'<polyline points="318,69 300,104 330,126" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>',
          f'<line x1="314" y1="80" x2="352" y2="100" stroke="{K}" stroke-width="4" stroke-linecap="round"/>']
    for y in (60, 95, 130):
        s.append(arrow(600, y, 470, y, B, 3))
    s += [T(606, 54, 'φ = காற்று', 15, B, 700),
          box(40, 62, 120, 54, '#dcfce7', G), T(100, 86, 'V supply', 15, G, 800, 'middle'), T(100, 106, '= சாப்பாடு', 13, G, 600, 'middle'),
          arrow(162, 89, 230, 89, G, 3),
          arrow(300, 30, 200, 30, P, 3), T(306, 35, 'E_b = எதிர் தள்ளு = V − I_a R_a', 14, P, 700, formula=True),
          arrow(110, 200, 230, 200, O, 3), T(240, 205, 'N ∝ E_b/φ : காற்று குறைந்தால் வேகம் ஏறும்', 14, O, 700, formula=True)]
    return ''.join(s)

def race(T):
    s = [f'<rect x="40" y="62" width="636" height="100" rx="14" fill="#f1f5f9" stroke="#cbd5e1"/>',
         f'<line x1="40" y1="112" x2="676" y2="112" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="8 6"/>',
         f'<circle cx="560" cy="87" r="20" fill="#ffedd5" stroke="{O}" stroke-width="3"/>', T(560, 93, 'N_s', 15, O, 800, 'middle', True),
         arrow(584, 87, 650, 87, O, 3), T(560, 50, 'காந்தப் புலம் (leader)', 14, O, 700, 'middle'),
         f'<circle cx="360" cy="137" r="20" fill="#e0f2fe" stroke="{B}" stroke-width="3"/>', T(360, 143, 'N', 16, B, 800, 'middle', True),
         arrow(384, 137, 450, 137, B, 3), T(250, 142, 'rotor (பின்னால்)', 14, B, 700, 'end'),
         f'<line x1="360" y1="180" x2="560" y2="180" stroke="{P}" stroke-width="3"/>',
         f'<line x1="360" y1="172" x2="360" y2="188" stroke="{P}" stroke-width="3"/><line x1="560" y1="172" x2="560" y2="188" stroke="{P}" stroke-width="3"/>',
         T(460, 205, 'இடைவெளி = slip s = (N_s − N)/N_s', 15, P, 800, 'middle', True)]
    return ''.join(s)

def rubber(T):
    cx, cy, L = 150, 200, 150
    a1, a2 = math.radians(-70), math.radians(-40)
    x1, y1 = cx + L * math.cos(a1), cy + L * math.sin(a1)
    x2, y2 = cx + L * math.cos(a2), cy + L * math.sin(a2)
    pts, n = [], 9
    for i in range(n + 1):
        t = i / n; x = x1 + (x2 - x1) * t; y = y1 + (y2 - y1) * t
        off = 0 if i in (0, n) else (8 if i % 2 else -8)
        nx, ny = -(y2 - y1), (x2 - x1); d = math.hypot(nx, ny)
        pts.append(f'{x + off * nx / d:.1f},{y + off * ny / d:.1f}')
    ar = 60
    s = [arrow(cx, cy, x1, y1, B, 4), arrow(cx, cy, x2, y2, O, 4),
         f'<polyline points="{" ".join(pts)}" fill="none" stroke="{P}" stroke-width="3"/>',
         f'<path d="M{cx + ar*math.cos(a1):.1f},{cy + ar*math.sin(a1):.1f} A{ar},{ar} 0 0 1 {cx + ar*math.cos(a2):.1f},{cy + ar*math.sin(a2):.1f}" fill="none" stroke="{K}" stroke-width="2"/>',
         T(cx + 72, cy - 66, 'δ', 18, K, 800),
         T(x1 - 8, y1 - 8, 'stator field', 14, B, 700, 'end'), T(x2 + 8, y2 + 18, 'rotor', 14, O, 700),
         T(30, 125, 'ரப்பர் பேண்ட்', 13, P, 700),
         T(330, 50, 'இருவரும் ஒரே வேகம் N_s', 15, K, 700, formula=True),
         T(330, 85, 'δ கூட → P = (EV/X) sin δ கூடும்', 15, G, 700),
         T(330, 120, 'δ = 90° → P_max', 15, O, 800, formula=True),
         T(330, 155, 'δ > 90° → பேண்ட் அறுந்தது (pole slip)', 15, '#b91c1c', 800)]
    return ''.join(s)

def clock(T):
    cx, cy, r = 190, 112, 88
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff7ed" stroke="{O}" stroke-width="3"/>']
    for i in range(24):
        a = math.radians(i * 15 - 90)
        s.append(f'<line x1="{cx + (r-12)*math.cos(a):.1f}" y1="{cy + (r-12)*math.sin(a):.1f}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="{K}" stroke-width="2"/>')
    a = math.radians(3 * 15 - 90)
    s += [arrow(cx, cy, cx + 70 * math.cos(a), cy + 70 * math.sin(a), B, 4),
          f'<path d="M{cx + 96*math.cos(math.radians(-90)):.1f},{cy + 96*math.sin(math.radians(-90)):.1f} A96,96 0 0 1 {cx + 96*math.cos(math.radians(-75)):.1f},{cy + 96*math.sin(math.radians(-75)):.1f}" fill="none" stroke="{P}" stroke-width="4"/>',
          T(cx + 30, cy - 100, 'β = ஒரு tick', 15, P, 800)]
    x = 360
    for i in range(5):
        s.append(f'<polyline points="{x + i*60},140 {x + i*60},100 {x + i*60 + 28},100 {x + i*60 + 28},140 {x + i*60 + 60},140" fill="none" stroke="{G}" stroke-width="3"/>')
    s += [T(510, 80, 'ஒரு pulse = ஒரு tick', 15, G, 800, 'middle'),
          T(510, 172, 'steps/rev = 360/β', 15, K, 700, 'middle'),
          T(510, 198, 'rpm = β × pulses/s ÷ 6', 15, O, 800, 'middle')]
    return ''.join(s)

def tank_wheel(T):
    s = [box(50, 20, 130, 96, '#f8fafc', '#64748b', 6),
         f'<rect x="52" y="52" width="126" height="62" fill="#bae6fd"/>',
         f'<line x1="36" y1="52" x2="36" y2="200" stroke="{B}" stroke-width="2" stroke-dasharray="6 5"/>',
         T(28, 130, 'V', 20, B, 800, 'end', True), T(28, 150, 'உயரம்', 12, B, 600, 'end'),
         T(115, 88, 'Q = தண்ணீர்', 14, '#075985', 800, 'middle'),
         arrow(52, 128, 178, 128, K, 2), T(115, 146, 'C = அகலம்', 13, K, 700, 'middle'),
         f'<path d="M180 100 H250 C 290 100, 300 130, 305 170" fill="none" stroke="#38bdf8" stroke-width="10" stroke-linecap="round"/>',
         T(240, 90, 'I = ஓட்டம் (Q/t)', 14, B, 700)]
    cx, cy, r = 360, 170, 40
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff7ed" stroke="{O}" stroke-width="4"/>')
    for i in range(6):
        a = math.radians(i * 30)
        s.append(f'<line x1="{cx - r*math.cos(a):.1f}" y1="{cy - r*math.sin(a):.1f}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="{O}" stroke-width="2"/>')
    s += [T(420, 50, 'W = QV : தண்ணீரை உயரம் தூக்கு', 14, K, 800),
          T(420, 82, 'சராசரி உயரம் V/2 → ½QV', 14, B, 700),
          T(420, 114, 'P = VI : அருவி சக்தி', 14, O, 800),
          T(420, 146, 'W = P t : கொட்டிய நேரம்', 14, G, 700),
          T(420, 178, 'L = குழாயில் கனமான தண்ணீர் → ½LI²', 14, P, 700)]
    return ''.join(s)

SCENES = {
    'Transformer family: E = 4.44 f N φm': seesaw,
    'DC machine family: E = PφZN/60A': cyclist,
    'Induction motor family: Ns = 120f/P': race,
    'Synchronous machine family: P = (EV/X) sin δ': rubber,
    'Stepper motor family': clock,
    'Energy family: W = QV': tank_wheel,
}

# ---------------- Power Systems ----------------
def ruler(T):
    s = [box(60, 70, 420, 44, '#fef9c3', Y, 6)]
    for i in range(11):
        x = 60 + i * 42; h = 22 if i % 5 == 0 else 12
        s.append(f'<line x1="{x}" y1="70" x2="{x}" y2="{70 + h}" stroke="{K}" stroke-width="2"/>')
    s += [T(270, 106, 'Base = அளவுக் கோல் (Z_base = kV²/MVA)', 14, Y, 800, 'middle', True),
          box(60, 140, 160, 40, '#e0f2fe', B), T(140, 166, 'Z_actual (Ω)', 15, B, 800, 'middle', True),
          arrow(226, 160, 290, 160, K, 3), T(300, 166, '÷ கோல் நீளம் = Z_pu', 15, O, 800, formula=True),
          T(520, 70, 'கோல் மாறினால்', 14, K, 700), T(520, 94, 'எண் மாறும்,', 14, K, 700), T(520, 118, 'Ω மாறாது', 14, G, 800),
          T(520, 160, 'Fault MVA = Base/Z_pu', 14, '#b91c1c', 800, formula=True), T(60, 40, '📏 ஒரே கோல்: எல்லா element-ம் ஒரே base-க்கு', 15, K, 700)]
    return ''.join(s)

def dam(T):
    s = [f'<polygon points="40,40 200,40 200,190 40,190" fill="#bae6fd"/>',
         f'<polygon points="200,30 240,30 270,190 200,190" fill="#e5e7eb" stroke="#64748b" stroke-width="2"/>',
         f'<path d="M240 160 C 300 160, 320 175, 330 190" fill="none" stroke="#38bdf8" stroke-width="10" stroke-linecap="round"/>',
         f'<line x1="30" y1="40" x2="30" y2="160" stroke="{B}" stroke-width="2" stroke-dasharray="6 5"/>',
         T(20, 105, 'H', 20, B, 800, 'end'), T(120, 110, 'Q m³/s', 15, '#075985', 800, 'middle')]
    cx, cy, r = 370, 170, 34
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff7ed" stroke="{O}" stroke-width="4"/>')
    for i in range(4):
        a = math.radians(i * 45)
        s.append(f'<line x1="{cx - r*math.cos(a):.1f}" y1="{cy - r*math.sin(a):.1f}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="{O}" stroke-width="2"/>')
    s += [T(430, 60, 'P = 9.81 Q H η kW', 16, K, 800),
          T(430, 100, 'உயர் அருவி → Pelton', 14, P, 700), T(430, 128, 'நடுத்தர → Francis', 14, B, 700), T(430, 156, 'குறைந்த உயரம் → Kaplan', 14, G, 700)]
    return ''.join(s)

def bus(T):
    s = [box(60, 60, 300, 110, '#fef3c7', Y, 18)]
    for i in range(5):
        s.append(f'<rect x="{80 + i*55}" y="78" width="40" height="34" rx="5" fill="#e0f2fe" stroke="{B}"/>')
    for cx in (120, 300):
        s.append(f'<circle cx="{cx}" cy="172" r="18" fill="{K}"/>')
    for i, n in enumerate((2, 5, 9, 4, 1)):
        for j in range(n):
            s.append(f'<circle cx="{88 + i*55 + (j%3)*12}" cy="{105 - (j//3)*9}" r="4" fill="{O}"/>')
    s += [T(390, 60, 'சராசரி பயணிகள் ÷ உச்ச கூட்டம் = LF', 14, K, 800),
          T(390, 95, 'எல்லோரும் ஒரே நேரம் ஏற மாட்டாங்க', 14, B, 700), T(390, 117, '→ Diversity ≥ 1', 14, B, 800),
          T(390, 152, 'உச்சம் ÷ டிக்கெட் வாங்கியவர் = Demand factor', 13, G, 700),
          T(390, 186, 'சராசரி ÷ இருக்கைகள் = Capacity factor', 13, P, 700)]
    return ''.join(s)

def clothesline(T):
    s = [f'<line x1="70" y1="30" x2="70" y2="200" stroke="{K}" stroke-width="6"/>', f'<line x1="470" y1="30" x2="470" y2="200" stroke="{K}" stroke-width="6"/>',
         f'<path d="M70 45 Q270 165 470 45" fill="none" stroke="{B}" stroke-width="3"/>',
         f'<line x1="70" y1="45" x2="470" y2="45" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="6 5"/>',
         f'<line x1="270" y1="45" x2="270" y2="105" stroke="{O}" stroke-width="2"/>', T(280, 85, 'sag', 15, O, 800)]
    for x in (150, 210, 330, 390):
        yy = 45 + 120 * (1 - ((x - 270) / 200) ** 2) / 2 + 0
        s.append(f'<rect x="{x - 12}" y="{yy:.0f}" width="24" height="28" rx="3" fill="#fde68a" stroke="{Y}"/>')
    s += [f'<rect x="64" y="45" width="12" height="22" rx="3" fill="#a78bfa"/><rect x="464" y="45" width="12" height="22" rx="3" fill="#a78bfa"/>',
          T(270, 190, '← span L →', 14, K, 700, 'middle'),
          T(500, 60, 'Sag = wL²/8T', 16, K, 800, formula=True), T(500, 95, 'L × 2 → sag × 4', 14, O, 800),
          T(500, 130, 'கொக்கி = insulator', 14, P, 700), T(500, 158, 'கயிற்று அருகே கொக்கி', 13, P, 600), T(500, 178, 'அதிகம் சுமக்கும்', 13, P, 600)]
    return ''.join(s)

def spring_mass(T):
    pts = ' '.join(f'{90 + i*16},{110 + (12 if i % 2 else -12) * (0 < i < 12)}' for i in range(13))
    s = [f'<line x1="70" y1="60" x2="70" y2="160" stroke="{K}" stroke-width="6"/>',
         f'<polyline points="70,110 {pts} 300,110" fill="none" stroke="{G}" stroke-width="3"/>',
         box(300, 80, 90, 60, '#ede9fe', P, 8), T(345, 116, 'L', 22, P, 800, 'middle'), T(345, 160, 'நிறை (L)', 13, P, 700, 'middle'),
         T(180, 80, 'spring (C)', 13, G, 700, 'middle'),
         T(420, 60, 'Z_c = √(L/C) : line-ன் இயல்பு', 15, K, 800, formula=True),
         T(420, 95, 'Load = SIL → சமநிலை', 14, B, 800), T(420, 125, 'Load < SIL → V_r ஏறும் (Ferranti)', 13, G, 700, formula=True),
         T(420, 152, 'Load > SIL → V_r இறங்கும்', 13, '#b91c1c', 700, formula=True), T(420, 186, 'SIL = V_L²/Z_c', 15, O, 800, formula=True)]
    return ''.join(s)

def onion(T):
    s = []
    for r, c in ((90, '#ede9fe'), (72, '#f5f3ff'), (54, '#ede9fe'), (36, '#f5f3ff')):
        s.append(f'<circle cx="150" cy="110" r="{r}" fill="{c}" stroke="{P}" stroke-width="1.5"/>')
    s += [f'<circle cx="150" cy="110" r="20" fill="#fdba74" stroke="{O}" stroke-width="2"/>', T(150, 115, 'd', 15, O, 800, 'middle'),
          arrow(150, 110, 226, 60, K, 2), T(206, 48, 'D', 15, K, 800),
          T(170, 148, 'அதிக stress', 12, '#b91c1c', 700),
          T(290, 60, 'C = 2πε₀ε_r l / ln(D/d)', 15, K, 800, formula=True),
          T(290, 95, 'அடுக்கு கூடினால் C குறையும்', 14, P, 700),
          T(290, 128, 'core அருகே stress அதிகம்: g_max = V/(r ln(R/r))', 12, '#b91c1c', 700, formula=True),
          T(290, 160, 'சிறந்த அளவு: D/d = e = 2.718', 14, G, 800)]
    return ''.join(s)

def flywheel(T):
    cx, cy, r = 150, 110, 80
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f8fafc" stroke="{K}" stroke-width="10"/>', f'<circle cx="{cx}" cy="{cy}" r="14" fill="{K}"/>']
    for i in range(6):
        a = math.radians(i * 60)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="{K}" stroke-width="3"/>')
    s += [f'<path d="M{cx+95} {cy-40} A100 100 0 0 1 {cx+95} {cy+40}" fill="none" stroke="{O}" stroke-width="3"/>',
          T(290, 40, 'H = KE ÷ MVA', 15, K, 800), T(290, 62, 'கனமான சக்கரம் மெதுவாக மாறும்', 13, K, 700),
          T(290, 92, 'Fault: P_m > P_e → வேகம் கூடும்', 13, O, 700, formula=True),
          T(290, 120, 'Equal area: பெற்றது = இழந்தது', 13, G, 700),
          T(290, 148, 'Relay விரைவாக trip: PSM, TMS', 13, P, 700),
          T(290, 176, 'Breaker: L, C ஆட்டம் = restrike', 13, B, 700)]
    return ''.join(s)

# ---------------- Circuits ----------------
def tanks(T):
    s = [box(40, 60, 90, 110, '#f8fafc', '#64748b', 4), f'<rect x="42" y="100" width="86" height="68" fill="#bae6fd"/>',
         box(150, 60, 50, 110, '#f8fafc', '#64748b', 4), f'<rect x="152" y="100" width="46" height="68" fill="#bae6fd"/>',
         T(40, 42, 'Parallel: அகலம் கூடும்', 13, B, 800),
         box(280, 30, 70, 70, '#f8fafc', '#64748b', 4), f'<rect x="282" y="56" width="66" height="42" fill="#bae6fd"/>',
         box(290, 110, 50, 80, '#f8fafc', '#64748b', 4), f'<rect x="292" y="130" width="46" height="58" fill="#bae6fd"/>',
         T(358, 70, 'V குறைவு', 12, K, 700), T(348, 160, 'V அதிகம்', 12, '#b91c1c', 700),
         T(480, 40, 'Series: ஒரே Q', 13, P, 800), T(480, 62, 'உயரம் பிரியும்', 13, P, 700),
         f'<line x1="480" y1="90" x2="560" y2="90" stroke="{K}" stroke-width="3"/><rect x="560" y="80" width="40" height="20" fill="#fde68a" stroke="{Y}"/>',
         T(480, 130, 'τ = RC', 15, O, 800, formula=True), T(480, 155, 'குழாய் R × தொட்டி C', 13, O, 700), T(480, 182, '1τ → 63.2%, 5τ → முழுசு', 13, G, 700)]
    return ''.join(s)

def pipe(T):
    s = [f'<circle cx="80" cy="110" r="36" fill="#dcfce7" stroke="{G}" stroke-width="3"/>', T(80, 116, 'V', 20, G, 800, 'middle'), T(80, 170, 'pump அழுத்தம்', 12, G, 700, 'middle'),
         f'<path d="M116 96 H260 L300 104 V116 L260 124 H116 Z" fill="#bae6fd" stroke="{B}"/>', f'<path d="M300 104 H330 V116 H300 Z" fill="#e0f2fe" stroke="{B}"/>',
         f'<path d="M330 104 L370 96 H500 V124 H370 L330 116 Z" fill="#bae6fd" stroke="{B}"/>',
         box(290, 86, 50, 48, '#fee2e2', '#ef4444', 6), T(315, 116, 'R', 18, '#b91c1c', 800, 'middle'), T(315, 156, 'குறுகல்', 12, '#b91c1c', 700, 'middle'),
         arrow(150, 75, 240, 75, B, 3), T(195, 65, 'I = ஓட்டம்', 13, B, 800, 'middle'),
         T(530, 70, 'V = I R', 18, K, 800), T(530, 105, 'Series: குறுகல் கூடும்', 13, O, 700), T(530, 135, 'Parallel: வழி கூடும்', 13, P, 700), T(530, 165, 'P = VI = I²R = V²/R', 13, G, 800)]
    return ''.join(s)

def thevenin(T):
    s = [box(40, 30, 100, 110, '#f8fafc', '#64748b', 4), f'<rect x="42" y="60" width="96" height="78" fill="#bae6fd"/>', T(90, 105, 'V_th', 17, '#075985', 800, 'middle', True),
         f'<path d="M140 120 H200" stroke="{B}" stroke-width="12"/>', box(200, 108, 60, 24, '#fee2e2', '#ef4444', 4), T(230, 125, 'R_th', 13, '#b91c1c', 800, 'middle', True),
         f'<path d="M260 120 H320" stroke="{B}" stroke-width="12"/>', box(320, 108, 60, 24, '#dcfce7', G, 4), T(350, 125, 'R_L', 13, G, 800, 'middle', True),
         f'<path d="M380 120 H410 C 430 120, 430 150, 440 170" fill="none" stroke="#38bdf8" stroke-width="8"/>', T(450, 186, '🌱 தோட்டம் (load)', 13, G, 700),
         T(180, 170, 'உள் குழாய்', 12, '#b91c1c', 700, 'middle'), T(350, 170, 'தோட்டக் குழாய்', 12, G, 700, 'middle'),
         T(460, 50, 'R_L = R_th → P_max = V_th²/4R_th', 14, K, 800, formula=True), T(460, 85, 'அப்போது η = 50%', 14, O, 700), T(460, 120, 'Norton: I_N = V_th/R_th', 13, P, 700, formula=True)]
    return ''.join(s)

def swing(T):
    s = [f'<line x1="120" y1="20" x2="300" y2="20" stroke="{K}" stroke-width="6"/>',
         f'<line x1="210" y1="20" x2="150" y2="150" stroke="#cbd5e1" stroke-width="3"/>', f'<line x1="210" y1="20" x2="270" y2="150" stroke="#cbd5e1" stroke-width="3"/>',
         f'<line x1="210" y1="20" x2="210" y2="160" stroke="{K}" stroke-width="4"/>', f'<rect x="190" y="158" width="40" height="10" fill="{O}"/>',
         f'<path d="M140 175 Q210 205 280 175" fill="none" stroke="{O}" stroke-width="3"/>',
         f'<line x1="290" y1="150" x2="290" y2="60" stroke="{B}" stroke-width="2" stroke-dasharray="5 4"/>', T(298, 100, 'V_m உச்சி', 13, B, 800, formula=True),
         T(400, 45, 'V_rms = V_m/√2 (பயனுள்ள தள்ளு)', 14, K, 800, formula=True), T(400, 78, 'V_avg = 0.637 V_m', 13, B, 700, formula=True),
         T(400, 110, 'f = ஒரு விநாடியில் ஆட்டங்கள்', 13, G, 700), T(400, 142, 'சொந்த தாளத்தில் தள்ளு = resonance', 13, O, 800),
         T(400, 172, 'f₀ = 1/(2π√LC)', 14, P, 800)]
    return ''.join(s)

def teaglass(T):
    s = [f'<polygon points="120,30 260,30 245,190 135,190" fill="#ffffff" stroke="{K}" stroke-width="3"/>',
         f'<polygon points="123,60 257,60 254,90 126,90" fill="#fef3c7"/>', f'<polygon points="126,90 254,90 245,188 135,188" fill="#d97706" opacity=".55"/>',
         T(190, 80, 'நுரை = Q (kVAR)', 13, Y, 800, 'middle'), T(190, 145, 'டீ = P (kW)', 14, '#7c2d12', 800, 'middle'),
         f'<line x1="280" y1="30" x2="280" y2="190" stroke="{P}" stroke-width="2"/>', T(290, 115, 'கிளாஸ் = S', 13, P, 800),
         T(400, 50, 'pf = cos φ = டீ ÷ கிளாஸ்', 14, K, 800), T(400, 85, 'S² = P² + Q²', 14, P, 800),
         T(400, 120, 'Z² = R² + X² (சின்ன கிளாஸ்)', 13, B, 700), T(400, 155, 'pf 0.8 → sin φ 0.6 (3-4-5)', 13, O, 800)]
    return ''.join(s)

def workers(T):
    s = []
    for i, (x, c) in enumerate(((120, '#ef4444'), (210, Y), (300, B))):
        s += [f'<circle cx="{x}" cy="70" r="18" fill="#fff" stroke="{c}" stroke-width="3"/>', f'<line x1="{x}" y1="88" x2="{x}" y2="140" stroke="{c}" stroke-width="4"/>',
              f'<line x1="{x - 20}" y1="105" x2="{x + 20}" y2="105" stroke="{c}" stroke-width="4"/>', T(x, 175, ('R', 'Y', 'B')[i], 15, c, 800, 'middle')]
    s += [T(210, 30, '120° இடைவெளியில் மூன்று சம workers', 13, K, 700, 'middle'),
          T(390, 55, '⭐ Star: V_L = √3 V_ph', 14, O, 800, formula=True), T(390, 88, '🔺 Delta: I_L = √3 I_ph', 14, B, 800, formula=True),
          T(390, 122, 'P = √3 V_L I_L cos φ', 14, K, 800, formula=True), T(390, 156, 'W₁ + W₂ = P (two wattmeter)', 13, G, 700)]
    return ''.join(s)

# ---------------- Renewables ----------------
def wind(T):
    cx, cy = 180, 90
    s = [f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="205" stroke="{K}" stroke-width="6"/>']
    for a in (-90, 30, 150):
        r = math.radians(a)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 75*math.cos(r):.1f}" y2="{cy + 75*math.sin(r):.1f}" stroke="{B}" stroke-width="8" stroke-linecap="round"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="75" fill="none" stroke="#bae6fd" stroke-width="2" stroke-dasharray="6 5"/>')
    for y in (50, 90, 130):
        s.append(arrow(20, y, 90, y, '#38bdf8', 3))
    s += [T(20, 170, 'காற்று நதி v', 13, B, 700), T(262, 186, 'A = πr²', 13, K, 700),
          T(300, 45, 'P = ½ ρ A v³', 17, K, 800, formula=True), T(300, 80, 'v × 2 → P × 8', 14, O, 800),
          T(300, 112, 'Betz: அதிகபட்சம் 59.3% (16/27)', 13, G, 700), T(300, 144, 'λ = நுனி வேகம் ÷ காற்று வேகம்', 13, P, 700)]
    return ''.join(s)

def solar(T):
    s = [f'<circle cx="70" cy="50" r="28" fill="#fde047" stroke="{Y}" stroke-width="3"/>']
    for i in range(4):
        s.append(arrow(100 + i * 10, 70 + i * 8, 190 + i * 30, 120 + i * 4, '#facc15', 2))
    s += [f'<polygon points="180,180 380,180 340,110 220,110" fill="#1e3a8a" stroke="#1e40af"/>']
    for i in range(1, 4):
        s.append(f'<line x1="{220 + i*30}" y1="110" x2="{180 + i*50}" y2="180" stroke="#93c5fd"/>')
    s += [T(280, 205, 'panel A m²', 13, B, 700, 'middle'), T(60, 105, 'G W/m²', 13, Y, 800),
          T(420, 45, 'η = P_max ÷ (G × A)', 15, K, 800, formula=True), T(420, 80, 'FF = V_mp I_mp/(V_oc I_sc)', 13, O, 700, formula=True),
          T(420, 112, 'Series: V கூடும்; parallel: I கூடும்', 13, P, 700), T(420, 144, 'STC: 1000 W/m², 25 °C', 13, G, 700)]
    return ''.join(s)

def fueltank(T):
    s = [box(60, 40, 160, 140, '#f8fafc', '#64748b', 12), f'<rect x="62" y="80" width="156" height="98" fill="#bbf7d0"/>',
         f'<line x1="62" y1="150" x2="218" y2="150" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 4"/>', T(230, 155, 'DoD எல்லை', 12, '#b91c1c', 700),
         T(140, 120, 'Ah = அளவு', 14, G, 800, 'middle'), T(140, 30, 'V = அழுத்தம்', 13, K, 700, 'middle'),
         T(330, 50, 'Wh = V × Ah', 17, K, 800), T(330, 85, 'பயன்படுவது = V × Ah × DoD', 13, O, 700),
         T(330, 117, '1 kWh = 3.6 MJ', 13, P, 700), T(330, 149, 'Fuel cell: எரிபொருள் தொடர்ந்து வரும், 1.23 V', 13, B, 700)]
    return ''.join(s)

SCENES.update({
    'Per-unit family': ruler, 'Hydro power family': dam, 'Load curve family': bus, 'Overhead line mechanics': clothesline,
    'Line electrical family: Zc = √(L/C)': spring_mass, 'Cable family': onion, 'Protection and stability family': flywheel,
    'Capacitors together and time constant': tanks, "Ohm's law family": pipe, 'Thevenin family: source with inner pipe': thevenin,
    'AC values and resonance': swing, 'AC triangle family: Z and power': teaglass, 'Three-phase family': workers,
    'Wind power family: P = ½ρAv³': wind, 'Solar PV family': solar, 'Storage family: battery and fuel cell': fueltank,
})

# ---------------- shared small drawings ----------------
def _beam(cx, cy, half, tilt, col=K):
    return (f'<line x1="{cx-half}" y1="{cy+tilt}" x2="{cx+half}" y2="{cy-tilt}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
            f'<polygon points="{cx},{cy+4} {cx-22},{cy+40} {cx+22},{cy+40}" fill="#fde68a" stroke="{Y}" stroke-width="2"/>')

def _stairs(x, y, n, w, h, col):
    pts = [f'{x},{y}']
    for i in range(n):
        pts += [f'{x + i*w},{y - (i+1)*h}', f'{x + (i+1)*w},{y - (i+1)*h}']
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>'

def _lines(T, x, y0, rows, gap=30):
    return ''.join(T(x, y0 + i*gap, s, sz, c, w, formula=True) for i, (s, sz, c, w) in enumerate(rows))

# ---------------- Measurements ----------------
def bypass(T):
    s = [f'<path d="M30 110 H110" stroke="{B}" stroke-width="18"/>', f'<path d="M300 110 H360" stroke="{B}" stroke-width="18"/>',
         f'<path d="M110 110 C 130 60, 160 50, 200 50 C 240 50, 270 60, 300 110" fill="none" stroke="#bae6fd" stroke-width="22"/>',
         f'<path d="M110 110 C 130 160, 160 170, 200 170 C 240 170, 270 160, 300 110" fill="none" stroke="#7dd3fc" stroke-width="8"/>',
         f'<circle cx="200" cy="170" r="22" fill="#fff" stroke="{O}" stroke-width="3"/>', f'<line x1="200" y1="170" x2="212" y2="156" stroke="{O}" stroke-width="3"/>',
         T(200, 40, 'பெரிய பக்க வழி = shunt R_sh', 13, B, 800, 'middle', True), T(200, 210, 'meter: சின்ன ஓட்டம் I_m', 13, O, 800, 'middle', True),
         T(40, 90, 'I', 16, B, 800)]
    s.append(_lines(T, 400, 50, [('R_sh = R_m/(m − 1)', 15, K, 800), ('Voltmeter: முன்னால் குறுகல் R_se', 13, P, 700),
                                 ('R_se = R_m(m − 1)', 14, P, 800), ('Sensitivity = 1/I_fs Ω/V', 13, G, 700)], 34))
    return ''.join(s)

def balance(T):
    s = [_beam(170, 90, 130, 0), f'<line x1="170" y1="60" x2="170" y2="90" stroke="{K}" stroke-width="4"/>']
    for x, a, b2, c in ((60, 'P', 'S', O), (280, 'Q', 'R', B)):
        s += [f'<line x1="{x}" y1="90" x2="{x}" y2="140" stroke="#9ca3af" stroke-width="2"/>', box(x - 40, 140, 80, 40, '#fff', c, 8),
              T(x, 167, f'{a} × {b2}', 16, c, 800, 'middle')]
    s += [T(170, 40, 'சமநிலை: galvanometer = 0', 13, G, 800, 'middle'),
          T(380, 50, 'P S = Q R → S = R Q/P', 15, K, 800, formula=True), T(380, 84, 'Kelvin: மிகச் சிறிய R', 13, O, 700),
          T(380, 112, 'Maxwell: L = R_2 R_3 C_4', 13, P, 700, formula=True), T(380, 140, 'Hay: Q > 10 · Schering: tan δ', 13, B, 700),
          T(380, 168, 'Wien: f = 1/(2πRC) · Megger: MΩ', 13, G, 700)]
    return ''.join(s)

def ctpt(T):
    s = [_beam(180, 110, 140, 22)]
    s += [box(50, 60, 70, 44, '#ffedd5', O), T(85, 88, 'line', 14, O, 800, 'middle'), T(85, 52, 'பெரிய A / kV', 12, O, 700, 'middle'),
          box(250, 40, 60, 36, '#e0f2fe', B), T(280, 63, 'meter', 13, B, 800, 'middle'), T(280, 32, '5 A / 110 V', 12, B, 700, 'middle'),
          T(180, 190, 'ratio = primary/secondary', 13, K, 700, 'middle'),
          T(390, 50, 'CT: I_p = ratio × I_s', 15, O, 800, formula=True), T(390, 84, 'PT: V_p = ratio × V_s', 15, B, 800, formula=True),
          T(390, 120, 'CT secondary-ஐ திறக்காதே!', 14, '#b91c1c', 800), T(390, 142, '(எடை போனால் seesaw தூக்கும் = உயர் V)', 12, '#b91c1c', 600),
          T(390, 178, 'kWh = சுற்றுகள் ÷ K', 14, G, 800)]
    return ''.join(s)

def staircase(T):
    s = [_stairs(40, 190, 8, 30, 18, P), f'<line x1="40" y1="190" x2="300" y2="46" stroke="{B}" stroke-width="2" stroke-dasharray="6 5"/>',
         T(150, 40, 'உண்மை சாய்வு', 12, B, 700), T(290, 200, 'n bit = 2ⁿ படிகள்', 13, P, 800, 'end'),
         T(330, 50, 'Resolution = V_FS/2ⁿ (ஒரு படி உயரம்)', 14, K, 800, formula=True), T(330, 84, 'Flash ADC: 2ⁿ − 1 comparators', 13, O, 700),
         T(330, 116, '% Error = (அளந்தது − உண்மை)/உண்மை × 100', 13, '#b91c1c', 700), T(330, 148, 'சின்ன reading → % error பெரிது', 13, '#b91c1c', 600),
         T(330, 180, 'Lissajous: f_y/f_x = n_x/n_y', 13, G, 700, formula=True)]
    return ''.join(s)

# ---------------- Fields ----------------
def lamp(T):
    s = [f'<circle cx="100" cy="110" r="22" fill="#fde047" stroke="{Y}" stroke-width="3"/>', T(100, 116, 'Q', 15, '#713f12', 800, 'middle')]
    for r, op in ((45, .6), (70, .4), (95, .25)):
        s.append(f'<circle cx="100" cy="110" r="{r}" fill="none" stroke="#facc15" stroke-width="2" opacity="{op}" stroke-dasharray="4 4"/>')
    s += [f'<line x1="100" y1="110" x2="200" y2="110" stroke="{K}" stroke-width="2"/>', T(150, 130, 'r', 15, K, 800, 'middle'),
          f'<rect x="200" y="96" width="14" height="28" fill="#e0f2fe" stroke="{B}"/>', T(220, 100, 'q', 14, B, 800),
          T(300, 45, 'F = kQ₁Q₂/r² → E = kQ/r² → V = kQ/r', 14, K, 800, formula=True),
          T(300, 80, 'தூரம் × 2 → ஒளி ¼', 14, O, 800), T(300, 112, 'Gauss: மூடிய பை வழி மொத்த ஒளி = உள்ளே Q', 13, P, 700),
          T(300, 144, 'தட்டுகள்: E = V/d', 13, B, 700, formula=True), T(300, 174, 'C = ε₀ε_r A/d', 14, G, 800, formula=True)]
    return ''.join(s)

def magpipe(T):
    s = [f'<rect x="60" y="50" width="240" height="130" rx="20" fill="none" stroke="#a78bfa" stroke-width="22"/>']
    for i in range(6):
        s.append(f'<ellipse cx="{60}" cy="{80 + i*14}" rx="20" ry="6" fill="none" stroke="{O}" stroke-width="3"/>')
    s += [T(20, 200, 'N turns × I = MMF (pump)', 13, O, 800), arrow(140, 50, 220, 50, P, 3), T(180, 100, 'φ', 22, P, 800, 'middle'),
          T(180, 135, 'நீளம் l, அகலம் A', 12, K, 700, 'middle'),
          T(350, 50, 'φ = NI/S (Ohm law மாதிரி)', 15, K, 800, formula=True), T(350, 84, 'S = l/(μ₀μ_r A)', 14, P, 700, formula=True),
          T(350, 116, 'L = N²/S → turns × 2, L × 4', 13, O, 700, formula=True), T(350, 148, 'M = k√(L₁L₂)', 13, B, 700, formula=True),
          T(350, 178, 'B = φ/A', 14, G, 800, formula=True)]
    return ''.join(s)

def fleming(T):
    s = [f'<line x1="140" y1="150" x2="140" y2="40" stroke="{G}" stroke-width="10" stroke-linecap="round"/>', T(150, 40, 'கட்டை விரல் = இயக்கம்/F', 13, G, 800),
         f'<line x1="140" y1="150" x2="260" y2="150" stroke="{B}" stroke-width="10" stroke-linecap="round"/>', T(200, 176, 'ஆள்காட்டி = Field B', 13, B, 800, 'middle'),
         f'<line x1="140" y1="150" x2="80" y2="200" stroke="{O}" stroke-width="10" stroke-linecap="round"/>', T(20, 120, 'நடு விரல்', 13, O, 800), T(20, 138, '= I / e', 13, O, 800),
         f'<circle cx="140" cy="150" r="14" fill="#fed7aa" stroke="{K}" stroke-width="2"/>',
         T(360, 50, 'e = −N dφ/dt (Lenz: எதிர்க்கும்)', 14, K, 800, formula=True),
         T(360, 84, 'வலது கை: generator e = BLv', 13, O, 800, formula=True), T(360, 116, 'இடது கை: motor F = BIL', 13, P, 800, formula=True),
         T(360, 150, 'கம்பி சுற்றி: B = μ₀I/(2πr)', 13, B, 700, formula=True)]
    return ''.join(s)

# ---------------- Electronics ----------------
def valve(T):
    s = [f'<path d="M30 70 H150" stroke="{B}" stroke-width="16"/>', f'<polygon points="150,50 190,70 150,90" fill="{G}"/>', f'<line x1="192" y1="50" x2="192" y2="90" stroke="{K}" stroke-width="4"/>',
         f'<path d="M194 70 H300" stroke="{B}" stroke-width="16"/>', T(170, 38, 'ஒரு வழி valve', 13, G, 800, 'middle')]
    def wave(x0, y0, full):
        p = []
        for i in range(0, 121, 4):
            v = math.sin(i / 120 * 2 * math.pi)
            v = abs(v) if full else max(v, 0)
            p.append(f'{x0 + i},{y0 - 34*v:.1f}')
        return f'<polyline points="{" ".join(p)}" fill="none" stroke="{O}" stroke-width="3"/>'
    s += [wave(40, 180, False), T(100, 205, 'அரை: V_m/π', 13, O, 800, 'middle', True), wave(190, 180, True), T(250, 205, 'முழு: 2V_m/π', 13, O, 800, 'middle', True),
          T(350, 50, 'Ripple: 1.21 → 0.482', 14, K, 800), T(350, 84, 'η: 40.6% → 81.2%', 14, B, 800),
          T(350, 118, 'PIV: centre-tap 2V_m, bridge V_m', 13, P, 700, formula=True), T(350, 152, 'Zener = safety valve (நிலையான V)', 13, G, 700)]
    return ''.join(s)

def tap(T):
    s = [f'<path d="M40 60 H200 V100" fill="none" stroke="#64748b" stroke-width="22"/>', f'<rect x="140" y="20" width="12" height="40" fill="{O}"/>', f'<rect x="120" y="14" width="52" height="10" rx="4" fill="{O}"/>',
         f'<path d="M200 112 V190" stroke="#38bdf8" stroke-width="18"/>', 
         T(40, 96, 'I_C (பெரிய ஓட்டம்)', 13, B, 800, formula=True), T(184, 24, 'கைப்பிடி = I_B', 13, O, 800, formula=True), T(214, 170, 'I_E = I_B + I_C', 13, K, 800, formula=True),
         T(380, 50, 'β = I_C/I_B (பெருக்கம்)', 15, K, 800, formula=True), T(380, 84, 'α = β/(1 + β)', 14, P, 700, formula=True),
         T(380, 118, 'Class A 360°: η 25%', 13, B, 700), T(380, 146, 'Class B 180°: η 78.5%', 13, G, 700), T(380, 174, 'Class C < 180°: அதிக η', 13, O, 700)]
    return ''.join(s)

def opscale(T):
    s = [_beam(170, 100, 120, 0), f'<line x1="170" y1="70" x2="170" y2="100" stroke="{K}" stroke-width="4"/>',
         box(30, 110, 60, 40, '#ffedd5', O), T(60, 137, 'V₊', 18, O, 800, 'middle'), box(250, 110, 60, 40, '#e0f2fe', B), T(280, 137, 'V₋', 18, B, 800, 'middle'),
         T(170, 50, 'சம மட்டம் = virtual short', 13, G, 800, 'middle'), T(170, 195, 'feedback = தராசை நிறுத்தும் கை', 12, P, 700, 'middle'),
         T(370, 50, 'Inverting: A = −R_f/R_1', 14, B, 800, formula=True), T(370, 84, 'Non-inv: A = 1 + R_f/R_1', 14, O, 800, formula=True),
         T(370, 118, 'CMRR = 20 log(A_d/A_c)', 13, K, 700, formula=True), T(370, 152, 'A_f = A/(1 + Aβ)', 14, P, 800, formula=True)]
    return ''.join(s)

def swing_push(T):
    s = [f'<line x1="60" y1="20" x2="240" y2="20" stroke="{K}" stroke-width="6"/>', f'<line x1="150" y1="20" x2="110" y2="150" stroke="{K}" stroke-width="3"/>',
         f'<rect x="92" y="148" width="40" height="10" fill="{O}"/>', f'<path d="M70 175 Q150 205 230 175" fill="none" stroke="{O}" stroke-width="2" stroke-dasharray="5 4"/>',
         f'<circle cx="60" cy="140" r="12" fill="#fff" stroke="{G}" stroke-width="3"/>', f'<line x1="60" y1="152" x2="60" y2="190" stroke="{G}" stroke-width="3"/>', arrow(70, 160, 92, 155, G, 3),
         T(150, 215, 'சரியான நேரத்தில் தள்ளு', 12, G, 700, 'middle'),
         T(300, 45, 'Aβ = 1, phase 360° (Barkhausen)', 14, K, 800, formula=True), T(300, 78, 'RC phase shift: f = 1/(2πRC√6)', 13, O, 700, formula=True),
         T(300, 108, 'Wien: f = 1/(2πRC)', 13, P, 700, formula=True), T(300, 138, 'LC: f = 1/(2π√LC)', 13, B, 700, formula=True),
         T(300, 168, '555: f = 1.44/((R_A + 2R_B)C)', 13, G, 700, formula=True)]
    return ''.join(s)

def stairs_ff(T):
    s = [_stairs(40, 190, 8, 30, 18, P), f'<circle cx="235" cy="35" r="10" fill="{O}"/>', T(250, 40, 'MOD படிகள்', 12, O, 800)]
    s.append(f'<path d="M280 46 C 330 80, 330 170, 290 190" fill="none" stroke="{B}" stroke-width="2" stroke-dasharray="5 4"/>')
    s += [T(320, 200, 'மேலே போனால் மீண்டும் கீழே', 12, B, 700),
          T(360, 50, '2ⁿ ≥ MOD → n flip-flops', 14, K, 800), T(360, 84, 'MOD-10 → 4 FF', 13, O, 700),
          T(360, 116, 'f_out = f_in/MOD', 14, P, 800, formula=True), T(360, 148, 'Ring = n, Johnson = 2n', 13, G, 700),
          T(360, 176, 'JK: J = K = 1 → toggle', 13, B, 700)]
    return ''.join(s)

# ---------------- Control ----------------
def thermostat(T):
    s = [box(40, 60, 120, 70, '#fee2e2', '#ef4444', 10), T(100, 92, 'Heater G', 15, '#b91c1c', 800, 'middle'), T(100, 115, 'அறை', 12, K, 600, 'middle'),
         box(220, 60, 80, 70, '#e0f2fe', B, 10), T(260, 92, '🌡️ H', 16, B, 800, 'middle'),
         arrow(160, 80, 220, 80, K, 2), f'<path d="M260 130 V170 H100 V135" fill="none" stroke="{G}" stroke-width="3"/>', T(180, 190, 'பிழை பார்த்து திருத்தும்', 12, G, 700, 'middle'),
         T(340, 50, 'T = G/(1 + GH)', 16, K, 800), T(340, 84, 'Unity: T = G/(1 + G)', 13, B, 700),
         T(340, 116, 'Step e_ss = 1/(1 + K_p)', 13, O, 700, formula=True), T(340, 148, 'I = நினைவு (e_ss நீக்கும்)', 13, P, 700),
         T(340, 176, 'D = முன்னறிவு (damping)', 13, G, 700)]
    return ''.join(s)

def swing_brake(T):
    s = [f'<line x1="60" y1="20" x2="220" y2="20" stroke="{K}" stroke-width="6"/>', f'<line x1="140" y1="20" x2="140" y2="140" stroke="{K}" stroke-width="3"/>',
         f'<rect x="120" y="138" width="40" height="10" fill="{O}"/>', box(170, 120, 40, 30, '#fee2e2', '#ef4444', 4), T(190, 140, 'ζ', 16, '#b91c1c', 800, 'middle'),
         T(190, 170, 'brake', 12, '#b91c1c', 700, 'middle')]
    p = []
    for i in range(0, 241, 4):
        t = i / 240 * 12
        p.append(f'{40 + i},{205 - 20 * (1 - math.exp(-0.3*t) * math.cos(1.6*t)):.1f}')
    s += [f'<polyline points="{" ".join(p)}" fill="none" stroke="{B}" stroke-width="2"/>',
          T(320, 45, 's² + 2ζωₙs + ωₙ²', 15, K, 800), T(320, 78, 'ζ = s coefficient/(2ωₙ)', 13, '#b91c1c', 700),
          T(320, 108, 'M_p = e^{−ζπ/√(1−ζ²)}', 13, O, 700, formula=True), T(320, 138, 'brake குறைவு → overshoot அதிகம்', 12, O, 600),
          T(320, 166, 't_p = π/ω_d', 13, P, 700, formula=True), T(320, 192, 't_s ≈ 4/(ζωₙ)', 13, G, 700, formula=True)]
    return ''.join(s)

def bowl(T):
    s = [f'<path d="M30 80 Q100 200 170 80" fill="none" stroke="{G}" stroke-width="4"/>', f'<circle cx="100" cy="126" r="12" fill="{B}"/>', T(100, 210, 'பள்ளம்: stable', 13, G, 800, 'middle'),
         f'<path d="M200 190 Q260 60 320 190" fill="none" stroke="#ef4444" stroke-width="4"/>', f'<circle cx="260" cy="113" r="12" fill="{B}"/>', T(260, 210, 'மேடு: unstable', 13, '#b91c1c', 800, 'middle'),
         T(20, 30, 'எல்லா poles இடது பக்கம் = பள்ளம்', 13, K, 700),
         T(350, 60, 'Routh: 1st column sign மாற்றம் = வலது poles', 13, P, 700),
         T(350, 94, 'Centroid = (Σp − Σz)/(P − Z)', 13, O, 700), T(350, 128, 'GM = −20 log|G| at 180°', 13, B, 700),
         T(350, 162, 'PM = 180° + ∠G at |G| = 1', 13, G, 700)]
    return ''.join(s)

# ---------------- Comms ----------------
def camera(T):
    s = [box(40, 60, 100, 70, '#f1f5f9', K, 12), f'<circle cx="90" cy="95" r="22" fill="#e0f2fe" stroke="{B}" stroke-width="4"/>', f'<rect x="56" y="48" width="28" height="14" rx="3" fill="{K}"/>']
    p = [f'{160 + i},{120 - 40*math.sin(i/140*4*math.pi):.1f}' for i in range(0, 141, 3)]
    s.append(f'<polyline points="{" ".join(p)}" fill="none" stroke="{O}" stroke-width="3"/>')
    for i in range(0, 141, 18):
        y = 120 - 40 * math.sin(i / 140 * 4 * math.pi)
        s.append(f'<line x1="{160+i}" y1="170" x2="{160+i}" y2="{y:.1f}" stroke="{B}" stroke-width="1.5"/><circle cx="{160+i}" cy="{y:.1f}" r="4" fill="{B}"/>')
    s += [T(90, 160, 'click = sample', 13, B, 800, 'middle'), T(230, 195, 'ஒரு அலைக்கு ≥ 2 clicks', 12, O, 700, 'middle'),
          T(350, 50, 'f_s ≥ 2 f_max (Nyquist)', 15, K, 800, formula=True), T(350, 84, 'Bit rate = n × f_s', 14, O, 800),
          T(350, 116, 'Levels = 2ⁿ', 14, P, 700), T(350, 148, 'SQNR ≈ 6.02n + 1.76 dB', 13, G, 700), T(350, 176, 'ஒரு bit கூடினால் +6 dB', 13, G, 600)]
    return ''.join(s)

def truck(T):
    s = [box(40, 80, 170, 70, '#e0f2fe', B, 8), box(210, 100, 60, 50, '#bfdbfe', B, 8)]
    for cx in (80, 170, 240):
        s.append(f'<circle cx="{cx}" cy="155" r="16" fill="{K}"/>')
    s += [box(60, 50, 120, 34, '#ffedd5', O, 6), T(120, 73, 'message (V_m)', 13, O, 800, 'middle', True),
          T(125, 122, 'carrier (V_c)', 14, B, 800, 'middle', True), T(150, 200, 'm = V_m/V_c (சரக்கு ÷ லாரி)', 13, K, 800, 'middle', True),
          T(320, 50, 'AM: P_t = P_c(1 + m²/2)', 14, K, 800, formula=True), T(320, 84, 'AM BW = 2f_m', 14, O, 700, formula=True),
          T(320, 118, 'FM: β = Δf/f_m', 14, P, 700, formula=True), T(320, 152, 'Carson BW = 2(Δf + f_m)', 14, G, 700, formula=True)]
    return ''.join(s)

def cabinet(T):
    s = [box(50, 30, 150, 170, '#fef3c7', Y, 8)]
    for i in range(4):
        s += [f'<rect x="62" y="{42 + i*40}" width="126" height="32" rx="4" fill="#fff" stroke="{Y}"/>', f'<rect x="113" y="{54 + i*40}" width="24" height="6" rx="3" fill="{Y}"/>']
    s += [T(220, 60, 'n address கோடுகள்', 13, K, 700), T(220, 84, '= 2ⁿ அறைகள்', 14, O, 800),
          T(220, 130, '16 கோடுகள் → 64 KB', 14, P, 800),
          T(430, 50, 'DFT: N² தேடல்', 13, '#b91c1c', 700), T(430, 76, 'FFT: (N/2) log₂N', 13, G, 800, formula=True),
          T(430, 112, 'x[n] = cos(ω₀n): N = 2πk/ω₀', 13, B, 700, formula=True),
          T(430, 148, 'OSI: router 3, switch 2, hub 1', 13, P, 700)]
    return ''.join(s)

# ---------------- Power Electronics ----------------
def tap_onoff(T):
    s = [f'<path d="M40 50 H160 V80" fill="none" stroke="#64748b" stroke-width="18"/>', f'<rect x="100" y="22" width="10" height="28" fill="{O}"/>']
    x = 40
    for i in range(4):
        s += [f'<rect x="{x}" y="130" width="40" height="40" fill="#38bdf8"/>', f'<rect x="{x+40}" y="168" width="30" height="2" fill="#38bdf8"/>']
        x += 70
    s += [f'<line x1="40" y1="180" x2="110" y2="180" stroke="{K}" stroke-width="2"/>', T(75, 198, 'T', 13, K, 800, 'middle'),
          T(60, 122, 'T_on', 12, B, 800, formula=True), T(180, 108, 'திறப்பு ÷ மொத்தம் = D', 13, O, 800),
          T(350, 50, 'D = T_on/T', 16, K, 800, formula=True), T(350, 86, 'Buck: V_o = D V_s (குறைக்கும்)', 13, B, 700, formula=True),
          T(350, 118, 'Boost: V_o = V_s/(1 − D) (கூட்டும்)', 13, O, 700, formula=True),
          T(350, 150, 'Buck-boost: −D V_s/(1 − D)', 13, P, 700, formula=True)]
    return ''.join(s)

def gate(T):
    s = [f'<line x1="40" y1="190" x2="300" y2="190" stroke="#d1d5db" stroke-width="2"/>']
    p = [f'{40 + i},{150 - 70*math.sin(i/240*math.pi):.1f}' for i in range(0, 241, 4)]
    s.append(f'<polyline points="{" ".join(p)}" fill="none" stroke="#cbd5e1" stroke-width="2"/>')
    a0 = 80
    p2 = [f'{40 + a0},150'] + [f'{40 + i},{150 - 70*math.sin(i/240*math.pi):.1f}' for i in range(a0, 241, 4)] + ['280,150']
    s += [f'<polygon points="{" ".join(p2)}" fill="#fed7aa" stroke="{O}" stroke-width="2"/>',
          f'<rect x="{40 + a0 - 6}" y="60" width="10" height="95" fill="{P}"/>', T(40 + a0, 50, 'gate α', 13, P, 800, 'middle'),
          T(70, 175, 'மூடியது', 11, '#6b7280', 600, 'middle'),
          T(330, 45, '1-φ full: V_dc = (2V_m/π) cos α', 13, K, 800, formula=True), T(330, 78, '1-φ semi: (V_m/π)(1 + cos α)', 13, O, 700, formula=True),
          T(330, 110, '3-φ full: 1.35 V_L cos α', 13, B, 700, formula=True), T(330, 144, 'Latching > holding current', 13, P, 700),
          T(330, 168, '(திறக்க அதிகம், வைக்க குறைவு)', 12, P, 600)]
    return ''.join(s)

def fan(T):
    cx, cy = 130, 105
    s = [f'<circle cx="{cx}" cy="{cy}" r="80" fill="#f8fafc" stroke="{K}" stroke-width="3"/>']
    for a in (0, 120, 240):
        r = math.radians(a)
        s.append(f'<ellipse cx="{cx + 40*math.cos(r):.1f}" cy="{cy + 40*math.sin(r):.1f}" rx="36" ry="14" transform="rotate({a} {cx + 40*math.cos(r):.1f} {cy + 40*math.sin(r):.1f})" fill="#bae6fd" stroke="{B}"/>')
    s += [f'<circle cx="{cx}" cy="{cy}" r="12" fill="{K}"/>',
          T(260, 45, 'Q ∝ N, H ∝ N², P ∝ N³', 15, K, 800), T(260, 80, 'வேகம் பாதி → power ⅛', 14, O, 800),
          T(260, 114, 'V/f நிலை = flux நிலை', 13, P, 700), T(260, 146, 'Square wave: V_o,rms = V_dc', 13, B, 700, formula=True),
          T(260, 176, 'PWM: harmonics குறைவு', 13, G, 700)]
    return ''.join(s)

SCENES.update({
    'Meter range extension': bypass, 'Bridge family: balance': balance, 'Instrument transformers and energy meter': ctpt,
    'Errors and digital/CRO family': staircase, 'Electrostatics family': lamp, 'Magnetic circuit family': magpipe,
    'Electromagnetic induction family': fleming, 'Rectifier family': valve, 'Transistor and amplifier family': tap,
    'Op-amp family': opscale, 'Oscillator family': swing_push, 'Counters and flip-flops': stairs_ff,
    'Feedback family: T = G/(1 + GH)': thermostat, 'Second-order response family': swing_brake, 'Stability family': bowl,
    'Sampling and PCM family': camera, 'Modulation family': truck, 'DSP and processor memory': cabinet,
    'Chopper family: duty D': tap_onoff, 'Controlled rectifier family: firing α': gate, 'Inverter and drive family': fan,
})

# ---------------- Aptitude ----------------
def pizza(T):
    cx, cy, r = 110, 110, 85
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fde68a" stroke="{Y}" stroke-width="4"/>',
         f'<path d="M{cx} {cy} L{cx + r} {cy} A{r} {r} 0 0 0 {cx + r*math.cos(math.radians(-72)):.1f} {cy + r*math.sin(math.radians(-72)):.1f} Z" fill="#fb923c" stroke="{O}" stroke-width="2"/>']
    for i in range(0, 360, 36):
        a = math.radians(i)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*math.cos(a):.1f}" y2="{cy + r*math.sin(a):.1f}" stroke="#fff" stroke-width="1.5"/>')
    s += [T(205, 60, '20 துண்டு = 20%', 13, O, 800),
          T(310, 45, 'x% of A = A × x/100', 15, K, 800), T(310, 80, '% change = (புதிது − பழையது)/பழையது × 100', 13, B, 700),
          T(310, 112, 'Profit % = profit/CP × 100', 13, G, 700), T(310, 144, 'அடுத்தடுத்து: a + b + ab/100', 13, P, 700),
          T(310, 176, 'x% அதிகம் → x/(100 + x) × 100% குறைவு', 12, '#b91c1c', 700)]
    return ''.join(s)

def bricks(T):
    s = []
    for i, (w, n, c) in enumerate(((90, 2, O), (60, 3, B))):
        y = 40 + i * 60
        for j in range(n):
            s.append(f'<rect x="{30 + j*w}" y="{y}" width="{w}" height="30" fill="#fff" stroke="{c}" stroke-width="2"/>')
    s += [f'<line x1="210" y1="30" x2="210" y2="140" stroke="{G}" stroke-width="3" stroke-dasharray="6 4"/>',
          T(30, 30, 'A = 60', 13, O, 800), T(30, 155, 'B = 40', 13, B, 800), T(218, 90, 'LCM = 120', 13, G, 800),
          T(30, 190, 'பொது சுவர் நீளம் = LCM, பெரிய பொது செங்கல் = HCF (20)', 12, K, 700),
          T(380, 45, 'HCF × LCM = A × B', 15, K, 800), T(380, 80, 'HCF: பொது prime, குறைந்த power', 13, P, 700),
          T(380, 110, 'LCM: எல்லா prime, அதிக power', 13, G, 700), T(380, 142, 'பின்னம் HCF = HCF(மேல்)/LCM(கீழ்)', 12, O, 700),
          T(380, 166, 'பின்னம் LCM = LCM(மேல்)/HCF(கீழ்)', 12, O, 700)]
    return ''.join(s)

def money_tree(T):
    s = [f'<line x1="90" y1="200" x2="90" y2="60" stroke="#92400e" stroke-width="8"/>', T(90, 50, 'SI: நேர் கோடு', 12, B, 800, 'middle')]
    for y in (90, 130, 170):
        s.append(f'<circle cx="104" cy="{y}" r="9" fill="#86efac" stroke="{G}"/>')
    s.append(f'<line x1="220" y1="200" x2="220" y2="140" stroke="#92400e" stroke-width="8"/>')
    for (x1, y1, x2, y2) in ((220, 140, 180, 100), (220, 140, 260, 100), (180, 100, 160, 60), (180, 100, 200, 60), (260, 100, 240, 60), (260, 100, 280, 60)):
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#92400e" stroke-width="4"/>')
    for x in (160, 200, 240, 280):
        s.append(f'<circle cx="{x}" cy="56" r="9" fill="#86efac" stroke="{G}"/>')
    s += [T(220, 215, 'CI: கிளை மேல் கிளை', 12, P, 800, 'middle'),
          T(330, 45, 'SI = PRT/100', 15, K, 800), T(330, 80, 'CI: A = P(1 + R/100)^T', 14, P, 800, formula=True),
          T(330, 114, '2 வருடம்: CI − SI = P(R/100)²', 13, O, 700), T(330, 148, 'a:b, b:c → b-ஐ சமமாக்கு → a:b:c', 13, B, 700)]
    return ''.join(s)

def runner(T):
    s = [f'<ellipse cx="140" cy="110" rx="110" ry="70" fill="none" stroke="#d1d5db" stroke-width="14"/>',
         f'<path d="M140 40 A110 70 0 0 1 250 110" fill="none" stroke="{O}" stroke-width="6"/>',
         f'<circle cx="250" cy="110" r="10" fill="{O}"/>', T(140, 115, 'முழு track = 1 வேலை', 13, K, 800, 'middle'),
         T(220, 40, 'ஒரு நாளில் 1/A', 12, O, 800),
         T(330, 45, 'Together: 1/T = 1/A + 1/B', 14, K, 800, formula=True), T(330, 78, 'T = AB/(A + B)', 14, P, 800, formula=True),
         T(330, 112, 'Speed = distance/time', 13, B, 700), T(330, 142, 'km/h → m/s: × 5/18', 13, G, 700),
         T(330, 172, 'Train: (L_1 + L_2)/relative speed', 13, O, 700, formula=True)]
    return ''.join(s)

def tincan(T):
    s = [f'<rect x="60" y="50" width="120" height="130" fill="#e5e7eb" stroke="#64748b" stroke-width="2"/>',
         f'<rect x="60" y="90" width="120" height="50" fill="#fde68a" stroke="{Y}"/>', T(120, 120, 'label = 2πrh', 12, Y, 800, 'middle'),
         f'<ellipse cx="120" cy="50" rx="60" ry="16" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>', f'<ellipse cx="120" cy="180" rx="60" ry="16" fill="#e5e7eb" stroke="#64748b" stroke-width="2"/>',
         f'<line x1="120" y1="50" x2="180" y2="50" stroke="{O}" stroke-width="2"/>', T(150, 44, 'r', 13, O, 800, 'middle'),
         f'<line x1="200" y1="50" x2="200" y2="180" stroke="{B}" stroke-width="2"/>', T(208, 120, 'h', 15, B, 800),
         f'<polygon points="250,180 330,180 290,60" fill="#ede9fe" stroke="{P}" stroke-width="2"/>', T(290, 205, 'cone = ⅓ tin', 12, P, 800, 'middle'),
         T(370, 45, 'மூடி: πr²', 14, K, 800), T(370, 80, 'Tin V = πr²h', 14, B, 800),
         T(370, 112, 'Cone V = ⅓πr²h', 13, P, 700), T(370, 144, 'Sphere V = 4/3 πr³', 13, G, 700), T(370, 176, 'Label (curved) = 2πrh', 13, Y, 700)]
    return ''.join(s)

def ladder(T):
    s = [f'<line x1="60" y1="20" x2="60" y2="210" stroke="#92400e" stroke-width="5"/>', f'<line x1="130" y1="20" x2="130" y2="210" stroke="#92400e" stroke-width="5"/>']
    for i, n in enumerate((2, 5, 8, 11, 14)):
        y = 190 - i * 38
        s += [f'<line x1="60" y1="{y}" x2="130" y2="{y}" stroke="#92400e" stroke-width="4"/>', T(95, y - 6, str(n), 13, O, 800, 'middle')]
    s += [T(140, 120, '+3 ஒவ்வொரு படி', 12, O, 800),
          T(270, 45, 'AP: a, a + d, a + 2d ...', 14, K, 800), T(270, 76, '1 to n கூட்டல் = n(n + 1)/2', 13, B, 700),
          T(270, 106, 'Cubes கூட்டல் = [n(n + 1)/2]²', 13, P, 700), T(270, 136, 'GP: a(r^n − 1)/(r − 1)', 13, G, 700, formula=True),
          T(270, 166, 'P = சாதகம் ÷ மொத்தம் (dice 1/6)', 13, O, 700), T(270, 194, 'A = 1 ... Z = 26 (W = 23)', 13, B, 700)]
    return ''.join(s)

# ---------------- GS ----------------
def banyan(T):
    s = [f'<rect x="100" y="120" width="26" height="90" fill="#92400e"/>', f'<ellipse cx="113" cy="80" rx="100" ry="60" fill="#bbf7d0" stroke="{G}" stroke-width="2"/>']
    for y, lab, c in ((58, 'அறம் 38', B), (84, 'பொருள் 70', O), (110, 'இன்பம் 25', P)):
        s.append(T(113, y, lab, 13, c, 800, 'middle'))
    s += [f'<line x1="104" y1="200" x2="84" y2="212" stroke="#92400e" stroke-width="3"/>', f'<line x1="122" y1="200" x2="142" y2="212" stroke="#92400e" stroke-width="3"/>',
          T(270, 45, '133 கிளை (அதிகாரம்) × 10 இலை = 1330', 14, K, 800),
          T(270, 80, 'மூன்று பால்: 38 + 70 + 25 = 133', 13, G, 700), T(270, 114, 'பதினெண்கீழ்க்கணக்கு நூல்களில் ஒன்று', 13, P, 700),
          T(270, 148, 'Latin: வீரமாமுனிவர்', 13, B, 700), T(270, 176, 'English: G.U. Pope 1886', 13, O, 700)]
    return ''.join(s)

def _train(T, stops, title):
    n = len(stops); x0, x1 = 50, 670
    s = [f'<line x1="{x0}" y1="120" x2="{x1}" y2="120" stroke="{K}" stroke-width="4"/>',
         f'<line x1="{x0}" y1="128" x2="{x1}" y2="128" stroke="{K}" stroke-width="2"/>',
         box(x0 - 10, 136, 60, 28, '#fee2e2', '#ef4444', 6), T(x0 + 20, 156, '🚂', 15, K, 800, 'middle'), T(358, 40, title, 14, K, 800, 'middle')]
    for i, (yr, lab, c) in enumerate(stops):
        x = x0 + 70 + i * (x1 - x0 - 90) / max(n - 1, 1)
        up = i % 2 == 0
        s += [f'<circle cx="{x:.0f}" cy="124" r="8" fill="#fff" stroke="{c}" stroke-width="3"/>',
              T(x, 80 if up else 160, yr, 14, c, 800, 'middle'), T(x, 98 if up else 180, lab, 11, K, 700, 'middle')]
    return ''.join(s)

def train_tn(T):
    return _train(T, [('1806', 'Vellore', '#ef4444'), ('1882', 'Theosophical', P), ('1884', 'Mahajana Sabha', B),
                      ('1906', 'VOC கப்பல்', O), ('1916', 'Justice Party', G), ('1925', 'Self-Respect', Y), ('1930', 'Vedaranyam', B)],
                  'ஒவ்வொரு station-ம் ஒரு வருடம்: வரிசையாக நினை')

def train_econ(T):
    return _train(T, [('1935', 'RBI', B), ('1949', 'RBI தேசியம்', P), ('1975', 'ICDS', O), ('1982', 'TN சத்துணவு', G),
                      ('1995', 'தேசிய மதிய உணவு', Y), ('2015', 'NITI Aayog', B), ('2017', 'GST', P), ('2023', 'Chandrayaan-3', O)],
                  'நிறுவனம் → வருடம்: ரயில் நிலையங்கள்')

def house(T):
    s = [f'<polygon points="30,70 190,20 350,70" fill="#fecaca" stroke="#ef4444" stroke-width="2"/>', box(40, 70, 300, 140, '#fff7ed', O, 4)]
    rooms = [('14', 'சமம்'), ('17', 'தீண்டாமை'), ('21', 'உயிர்'), ('21A', 'கல்வி'), ('32', 'தீர்வு'), ('51A', 'கடமைகள்')]
    for i, (n, lab) in enumerate(rooms):
        x = 50 + (i % 3) * 96; y = 80 + (i // 3) * 64
        s += [box(x, y, 88, 56, '#fff', B, 6), T(x + 44, y + 24, n, 15, B, 800, 'middle'), T(x + 44, y + 44, lab, 11, K, 700, 'middle')]
    s += [T(190, 56, 'Article = அறை', 13, '#b91c1c', 800, 'middle'),
          T(370, 45, 'Emergency: 352 நாடு, 356 மாநிலம், 360 நிதி', 13, '#b91c1c', 700),
          T(370, 80, '51A கடமைகள் (42வது திருத்தம்)', 13, P, 700),
          T(370, 114, '61: வாக்கு 18 · 73/74: உள்ளாட்சி', 13, G, 700), T(370, 142, '86: RTE · 101: GST', 13, G, 700),
          T(370, 176, 'Art 280: நிதி ஆணையம்', 13, O, 700)]
    return ''.join(s)

SCENES.update({
    'Percentage family': pizza, 'HCF and LCM family': bricks, 'Ratio, interest family': money_tree,
    'Work, time, speed family': runner, 'Mensuration family': tincan, 'Series and probability family': ladder,
    'Thirukkural numbers': banyan, 'TN freedom and social movements': train_tn, 'Constitution key numbers': house,
    'Economy and schemes timeline': train_econ,
})

# ---------------- Aptitude, second set ----------------
def buckets(T):
    s = []
    for i, h in enumerate((40, 90, 60, 110, 50)):
        x = 30 + i * 56
        s += [f'<rect x="{x}" y="60" width="44" height="120" rx="6" fill="#fff" stroke="#64748b" stroke-width="2"/>',
              f'<rect x="{x+2}" y="{178-h}" width="40" height="{h}" fill="#bae6fd"/>']
    s += [f'<line x1="24" y1="108" x2="310" y2="108" stroke="{O}" stroke-width="3" stroke-dasharray="7 5"/>',
          T(170, 46, 'சம மட்டம் = average (70)', 13, O, 800, 'middle'), T(170, 205, '40 + 90 + 60 + 110 + 50 = 350, ÷ 5', 12, K, 700, 'middle'),
          T(340, 50, 'Average = Sum/n', 15, K, 800), T(340, 84, 'Sum = Average × n', 13, B, 700),
          T(340, 114, 'புது ஆள் = பழைய avg + (n + 1)d', 13, O, 700), T(340, 144, 'தொடர் எண்கள்: (முதல் + கடைசி)/2', 13, P, 700),
          T(340, 174, 'சம தூரம்: 2xy/(x + y)', 13, G, 700)]
    return ''.join(s)

def pricetag(T):
    s = [f'<polygon points="40,70 90,30 260,30 260,190 90,190" fill="#fef3c7" stroke="{Y}" stroke-width="3"/>', f'<circle cx="80" cy="110" r="10" fill="#fff" stroke="{Y}" stroke-width="2"/>',
         T(110, 65, 'MP 1000', 16, K, 800), f'<line x1="106" y1="60" x2="200" y2="60" stroke="#b91c1c" stroke-width="2"/>',
         T(110, 105, '−10% → 900', 14, O, 800), T(110, 135, '−20% → 720', 14, O, 800), T(110, 172, 'SP 720', 17, G, 800),
         T(300, 50, 'Profit % = Profit/CP × 100', 14, K, 800), T(300, 84, 'SP = MP(1 − d/100)', 14, O, 700),
         T(300, 116, 'இரண்டு discount: a + b − ab/100', 13, P, 700), T(300, 148, 'x% gain, x% loss → x²/100 % நஷ்டம்', 13, '#b91c1c', 700),
         T(300, 178, 'பொய் எடை: error/(true − error) × 100', 13, B, 700)]
    return ''.join(s)

def sweets(T):
    s = [box(30, 60, 300, 90, '#fff7ed', O, 10)]
    for i in range(8):
        c = '#f9a8d4' if i < 3 else '#93c5fd'
        s.append(f'<circle cx="{58 + i*37}" cy="105" r="15" fill="{c}" stroke="#fff" stroke-width="2"/>')
    s += [f'<line x1="150" y1="66" x2="150" y2="144" stroke="{K}" stroke-width="3" stroke-dasharray="5 4"/>',
          T(95, 50, 'A: 3 பங்கு', 13, '#db2777', 800, 'middle'), T(250, 50, 'B: 5 பங்கு', 13, B, 800, 'middle'),
          T(180, 180, '1200 × 3/8 = 450, 1200 × 5/8 = 750', 13, K, 800, 'middle'),
          T(360, 50, 'Share = Total × a/(a + b)', 14, K, 800), T(360, 84, 'Mean proportional = √(ab)', 13, P, 700),
          T(360, 114, 'Third proportional = b²/a', 13, G, 700), T(360, 144, 'Partnership: capital × time', 13, O, 700),
          T(360, 174, 'வயது: (a + t) : (b + t)', 13, B, 700)]
    return ''.join(s)

def boat(T):
    s = [f'<rect x="20" y="110" width="320" height="70" fill="#bae6fd"/>']
    for x in (40, 140, 240):
        s.append(arrow(x, 160, x + 60, 160, '#0284c7', 2))
    s += [f'<polygon points="120,110 210,110 195,128 135,128" fill="#fde68a" stroke="{Y}" stroke-width="2"/>', f'<line x1="165" y1="110" x2="165" y2="50" stroke="{K}" stroke-width="3"/>',
          f'<polygon points="167,52 167,104 205,104" fill="#fff" stroke="{K}"/>', T(30, 200, 'நதி v →', 13, B, 800),
          arrow(220, 80, 320, 80, G, 3), T(230, 70, 'கீழே: u + v', 13, G, 800), arrow(110, 40, 20, 40, '#b91c1c', 3), T(20, 30, 'மேலே: u − v', 13, '#b91c1c', 800),
          T(370, 50, 'u = (down + up)/2', 14, K, 800), T(370, 80, 'v = (down − up)/2', 14, B, 800),
          T(370, 112, 'எதிர் திசை: கூட்டு; ஒரே திசை: கழி', 13, P, 700),
          T(370, 144, 'Train-pole: L/speed', 13, O, 700), T(370, 172, 'Platform: (L + P)/speed', 13, O, 700)]
    return ''.join(s)

def tank_taps(T):
    s = [box(110, 60, 140, 130, '#fff', '#64748b', 6), f'<rect x="112" y="120" width="136" height="68" fill="#bae6fd"/>',
         f'<path d="M40 40 H130 V58" fill="none" stroke="#64748b" stroke-width="10"/>', f'<path d="M130 60 V118" stroke="#38bdf8" stroke-width="6"/>',
         T(40, 30, 'நிரப்பு 1/a', 13, G, 800), f'<path d="M250 170 H300" stroke="#64748b" stroke-width="8"/>',
         f'<path d="M300 172 Q310 190 306 210" fill="none" stroke="#38bdf8" stroke-width="4"/>', T(260, 160, 'ஓட்டை 1/b', 13, '#b91c1c', 800),
         T(340, 50, 'இரண்டு tap: 1/a + 1/b', 14, G, 800), T(340, 80, 'T = ab/(a + b)', 14, K, 800),
         T(340, 116, 'tap + ஓட்டை: 1/a − 1/b', 14, '#b91c1c', 800), T(340, 146, 'T = ab/(b − a)', 14, K, 800),
         T(340, 178, '10 h fill, 15 h leak → 30 h', 13, O, 700)]
    return ''.join(s)

def tea_mix(T):
    s = [box(40, 30, 80, 50, '#fef3c7', Y, 8), T(80, 62, 'c = 20', 14, Y, 800, 'middle'),
         box(240, 30, 80, 50, '#fed7aa', O, 8), T(280, 62, 'd = 30', 14, O, 800, 'middle'),
         box(140, 95, 80, 45, '#fff', K, 8), T(180, 124, 'm = 26', 14, K, 800, 'middle'),
         f'<line x1="120" y1="70" x2="240" y2="170" stroke="{P}" stroke-width="2"/>', f'<line x1="240" y1="70" x2="120" y2="170" stroke="{P}" stroke-width="2"/>',
         T(80, 190, 'd − m = 4', 13, Y, 800, 'middle'), T(280, 190, 'm − c = 6', 13, O, 800, 'middle'), T(180, 212, 'மலிவு : விலை = 4 : 6 = 2 : 3', 12, P, 800, 'middle'),
         T(360, 50, 'Cheap : Dear = (d − m) : (m − c)', 13, K, 800), T(360, 84, 'm = (cx + dy)/(x + y)', 13, B, 700),
         T(360, 118, 'பால் மாற்று: initial(1 − x/V)ⁿ', 13, G, 700), T(360, 150, '40 L, 4 L × 2 → 32.4 L', 13, O, 700)]
    return ''.join(s)

def tiles(T):
    s = []
    for r in range(4):
        for c in range(6):
            s.append(f'<rect x="{40 + c*36}" y="{40 + r*36}" width="36" height="36" fill="{"#fef3c7" if (r + c) % 2 else "#fff"}" stroke="{Y}"/>')
    s += [f'<line x1="40" y1="40" x2="256" y2="184" stroke="{B}" stroke-width="2" stroke-dasharray="5 4"/>',
          T(148, 205, 'l = 6, b = 4 → 24 tiles', 13, K, 800, 'middle'),
          T(310, 45, 'Rectangle = l × b', 14, K, 800), T(310, 74, 'Square = a², diagonal = a√2', 13, B, 700),
          T(310, 102, 'Triangle = ½bh; Heron √(s(s−a)(s−b)(s−c))', 12, P, 700), T(310, 132, 'Circle = πr², perimeter 2πr', 13, G, 700),
          T(310, 164, 'பக்கம் × 2 → tile × 4', 14, O, 800)]
    return ''.join(s)

def sugar(T):
    s = []; a, dx, dy, x0, y0 = 40, 18, 14, 50, 70
    for r in range(3):
        for c in range(3):
            s.append(f'<rect x="{x0 + c*a}" y="{y0 + r*a}" width="{a}" height="{a}" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>')
    for k in range(3):
        for c in range(3):
            x, y = x0 + c*a + k*dx, y0 - k*dy
            s.append(f'<polygon points="{x},{y} {x+a},{y} {x+a+dx},{y-dy} {x+dx},{y-dy}" fill="#f1f5f9" stroke="#94a3b8"/>')
        for r in range(3):
            x, y = x0 + 3*a + k*dx, y0 + r*a - k*dy
            s.append(f'<polygon points="{x},{y} {x+dx},{y-dy} {x+dx},{y+a-dy} {x},{y+a}" fill="#e2e8f0" stroke="#94a3b8"/>')
    s += [T(130, 208, '3 × 3 × 3 = 27 cubes', 13, K, 800, 'middle'),
          T(310, 45, 'Cuboid V = l b h', 14, K, 800), T(310, 76, 'Cube V = a³, surface 6a²', 13, B, 700),
          T(310, 106, 'Cube diagonal = a√3', 13, P, 700), T(310, 136, 'Surface = 2(lb + bh + hl)', 13, G, 700),
          T(310, 166, 'பக்கம் × 2 → volume × 8', 13, O, 800), T(310, 194, 'உருக்கி வார்த்தாலும் volume அதே', 13, '#b91c1c', 700)]
    return ''.join(s)

def wallclock(T):
    cx, cy, r = 120, 112, 88
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{K}" stroke-width="5"/>']
    for h in range(12):
        a = math.radians(h * 30 - 90)
        s.append(f'<line x1="{cx + (r-10)*math.cos(a):.1f}" y1="{cy + (r-10)*math.sin(a):.1f}" x2="{cx + (r-2)*math.cos(a):.1f}" y2="{cy + (r-2)*math.sin(a):.1f}" stroke="{K}" stroke-width="3"/>')
    ah, am = math.radians(105 - 90), math.radians(180 - 90)
    s += [f'<line x1="{cx}" y1="{cy}" x2="{cx + 50*math.cos(ah):.1f}" y2="{cy + 50*math.sin(ah):.1f}" stroke="{O}" stroke-width="6" stroke-linecap="round"/>',
          f'<line x1="{cx}" y1="{cy}" x2="{cx + 74*math.cos(am):.1f}" y2="{cy + 74*math.sin(am):.1f}" stroke="{B}" stroke-width="4" stroke-linecap="round"/>',
          f'<circle cx="{cx}" cy="{cy}" r="6" fill="{K}"/>', T(cx + 38, cy + 40, '75°', 13, P, 800),
          T(260, 45, '3:30 → |90 − 165| = 75°', 14, K, 800), T(260, 76, 'Angle = |30H − 5.5M|', 14, P, 800),
          T(260, 108, 'நிமிட முள் 6°, மணி முள் 0.5° / நிமிடம்', 13, B, 700), T(260, 138, 'சந்திப்பு: 65 5/11 நிமிடத்துக்கு ஒருமுறை', 13, O, 700),
          T(260, 168, 'ஒற்றை நாள்: சாதா 1, leap 2', 13, G, 700), T(260, 194, '1900 leap இல்லை, 2000 leap', 13, '#b91c1c', 700)]
    return ''.join(s)

def compass(T):
    s = [f'<circle cx="60" cy="190" r="7" fill="{K}"/>', T(48, 210, 'தொடக்கம்', 12, K, 700),
         arrow(60, 190, 60, 90, B, 4), T(30, 140, '3 N', 14, B, 800), arrow(60, 90, 200, 90, O, 4), T(120, 80, '4 E', 14, O, 800),
         f'<line x1="60" y1="190" x2="200" y2="90" stroke="{G}" stroke-width="3" stroke-dasharray="6 4"/>', T(150, 160, '5 km', 15, G, 800),
         f'<circle cx="270" cy="60" r="32" fill="#fff" stroke="{K}" stroke-width="2"/>', T(270, 40, 'N', 12, '#b91c1c', 800, 'middle'),
         T(270, 92, 'S', 12, K, 800, 'middle'), T(296, 65, 'E', 12, K, 800, 'middle'), T(244, 65, 'W', 12, K, 800, 'middle'),
         T(340, 50, 'Distance = √(x² + y²)', 14, K, 800), T(340, 82, 'வலது திருப்பம்: N → E → S → W', 13, B, 700),
         T(340, 114, 'EJOTY = 5, 10, 15, 20, 25', 13, P, 700), T(340, 146, 'எதிர் எழுத்து = 27 − n (D ↔ W)', 13, O, 700),
         T(340, 178, 'Dice: எதிர் முகங்கள் கூட்டல் 7', 13, G, 700)]
    return ''.join(s)

# ---------------- GS timelines and palaces ----------------
def _road(T, stops, title):
    n = len(stops); x0, x1 = 30, 690
    s = [f'<path d="M{x0} 130 H{x1}" stroke="#d1d5db" stroke-width="26"/>', f'<path d="M{x0} 130 H{x1}" stroke="#fff" stroke-width="2" stroke-dasharray="14 10"/>',
         T(358, 30, title, 14, K, 800, 'middle')]
    for i, (yr, lab, c) in enumerate(stops):
        x = x0 + 40 + i * (x1 - x0 - 80) / max(n - 1, 1)
        up = i % 2 == 0
        s += [f'<path d="M{x-12:.0f} {118 if up else 142} v{-28 if up else 28} a12 12 0 0 1 24 0 v{28 if up else -28} z" fill="#fff" stroke="{c}" stroke-width="2"/>' if up else
              f'<rect x="{x-12:.0f}" y="142" width="24" height="28" rx="6" fill="#fff" stroke="{c}" stroke-width="2"/>',
              T(x, 72 if up else 192, yr, 13, c, 800, 'middle'), T(x, 56 if up else 210, lab, 11, K, 700, 'middle')]
    return ''.join(s)

def road_dyn(T):
    return _road(T, [('300 BCE', 'Sangam', G), ('c. 600', 'Pallava', P), ('850', 'Chola', O), ('1010', 'Big Temple', '#b91c1c'),
                     ('1311', 'Pandya end', B), ('1336', 'Vijayanagar', P), ('1529', 'Nayak', Y), ('1644', 'Fort St George', B), ('1674', 'Maratha', G)],
                 'மைல் கல் வரிசை: சங்கம் → பல்லவர் → சோழர் → பாண்டியர் → விஜயநகர் → நாயக்கர்')

def road_free(T):
    return _road(T, [('1799', 'Kattabomman', '#b91c1c'), ('1806', 'Vellore', O), ('1857', 'Revolt', K), ('1885', 'INC', B), ('1905', 'Bengal', P),
                     ('1919', 'Jallianwala', '#b91c1c'), ('1930', 'Salt March', G), ('1942', 'Quit India', O), ('1947', 'Freedom', G)],
                 'தமிழக மைல் கற்கள் முதலில் (1799, 1806), பிறகு இந்தியா')

def palace(T):
    s = [f'<polygon points="30,40 200,10 370,40" fill="#fecaca" stroke="#ef4444" stroke-width="2"/>']
    floors = [('280 · 315 · 324 · 343 · 352 · 368', 'ஆணையங்கள்', '#ede9fe', P), ('153 · 214 · 243', 'மாநிலம், உள்ளாட்சி', '#dcfce7', G),
              ('79 · 124 · 148', 'Parliament, SC, CAG', '#e0f2fe', B), ('52 · 63 · 74 · 76', 'President, VP, CoM, AG', '#ffedd5', O)]
    for i, (nums, lab, f, c) in enumerate(floors):
        y = 42 + i * 44
        s += [box(40, y, 320, 40, f, c, 4), T(52, y + 26, nums, 14, c, 800), T(352, y + 26, lab, 11, K, 700, 'end')]
    s += [T(390, 50, 'தளம் ஏற Article எண் ஏறும்', 13, K, 800), T(390, 84, '52 President → 368 Amendment', 13, O, 700),
          T(390, 116, '76 AG (Union), 165 AG (State)', 13, '#b91c1c', 700), T(390, 148, '324 Election Commission', 13, P, 700),
          T(390, 178, '148 CAG, 280 Finance Commission', 13, B, 700)]
    return ''.join(s)

def tn_house(T):
    s = [f'<polygon points="30,70 180,15 330,70" fill="#fecaca" stroke="#ef4444" stroke-width="2"/>', box(40, 70, 280, 140, '#fff7ed', O, 4),
         T(180, 58, 'தமிழ்நாடு (1969 பெயர்)', 13, '#b91c1c', 800, 'middle')]
    for i, (n, lab, c) in enumerate((('38', 'அறைகள் (மாவட்டம்)', B), ('234', 'சட்டமன்ற நாற்காலி', O), ('39', 'Lok Sabha', P), ('18', 'Rajya Sabha', G))):
        x = 52 + (i % 2) * 134; y = 80 + (i // 2) * 64
        s += [box(x, y, 124, 56, '#fff', c, 6), T(x + 62, y + 26, n, 18, c, 800, 'middle'), T(x + 62, y + 46, lab, 11, K, 700, 'middle')]
    s += [T(360, 50, 'அடையாளங்கள்', 14, K, 800), T(360, 82, 'விலங்கு: Nilgiri tahr', 13, B, 700),
          T(360, 110, 'பறவை: emerald dove', 13, G, 700), T(360, 138, 'மலர்: gloriosa lily (செங்காந்தள்)', 13, '#b91c1c', 700),
          T(360, 166, 'மரம்: palmyra (பனை)', 13, O, 700), T(360, 194, 'MPs: 39 + 18 = 57', 13, P, 800)]
    return ''.join(s)

SCENES.update({
    'Average family': buckets, 'Profit, loss and discount family': pricetag, 'Ratio, proportion and partnership family': sweets,
    'Boats, streams and trains family': boat, 'Pipes and cisterns family': tank_taps, 'Mixture and alligation family': tea_mix,
    'Area family': tiles, 'Volume family': sugar, 'Clock and calendar family': wallclock, 'Direction and coding family': compass,
    'Tamil Nadu dynasties timeline': road_dyn, 'Freedom struggle timeline': road_free,
    'Constitution institutions palace': palace, 'Tamil Nadu at a glance': tn_house,
})

def solenoid(T):
    s = [f'<rect x="40" y="80" width="300" height="56" rx="8" fill="#bae6fd" stroke="{B}" stroke-width="2"/>']
    for i in range(14):
        x = 56 + i * 20
        s.append(f'<ellipse cx="{x}" cy="108" rx="7" ry="36" fill="none" stroke="{O}" stroke-width="3"/>')
    for y in (96, 120):
        s.append(arrow(60, y, 320, y, '#0369a1', 2))
    s += [f'<line x1="40" y1="160" x2="340" y2="160" stroke="{K}" stroke-width="2"/>', T(190, 178, '← l (நீளம்) →', 13, K, 800, 'middle'),
          f'<line x1="26" y1="80" x2="26" y2="136" stroke="{P}" stroke-width="2"/>', T(20, 112, 'A', 15, P, 800, 'end'),
          T(190, 64, 'N வளையங்கள், current I', 13, O, 800, 'middle'), T(190, 205, 'உள்ளே B (கனமான தண்ணீர் ஓட்டம்)', 12, B, 700, 'middle'),
          T(370, 45, 'B = μ₀ n I, n = N/l', 15, K, 800), T(370, 76, 'நெருக்கம் × ஓட்டம் = வலிமை', 13, O, 800),
          T(370, 108, 'L = μ₀ N² A / l', 15, P, 800), T(370, 138, 'N ரெண்டு வேலை: உண்டாக்கும், பிடிக்கும்', 12, P, 700),
          T(370, 166, 'N × 2 → L × 4', 14, '#b91c1c', 800), T(370, 194, 'A மேலே (அகலம்), l கீழே (நீளம்)', 12, G, 700)]
    return ''.join(s)

SCENES['Solenoid family: B = μ₀nI'] = solenoid
