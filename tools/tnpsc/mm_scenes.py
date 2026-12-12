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
