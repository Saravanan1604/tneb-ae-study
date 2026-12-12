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
