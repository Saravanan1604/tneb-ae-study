"""Comparison boards: one storyboard scene + a comparison table, light theme.
Only what came in TNPSC papers (★ paper Q) plus related concepts at the same level (+ சேர்த்தது)."""
from mm_base import plain

W = 760
A = '+'  # added (related concept at exam level)

# ---------------- Machines board ----------------
MK = {'DC': ('DC', '#ea580c', '#fff4ec'), 'TR': ('TR', '#0284c7', '#eef7fd'),
      'IM': ('IM', '#16a34a', '#eefaf2'), 'SM': ('SM', '#7c3aed', '#f4f0ff'),
      'ALL': ('எல்லாம்', '#475569', '#f1f5f9')}

MACH = dict(
  u=5, it='i2', key='MK',
  t='All machines comparison: conditions and relations',
  obj='🏃 ஓட்ட மைதானம்: நான்கு lane, நான்கு ஓட்டக்காரர்',
  legend='DC = DC motor/generator · TR = Transformer · IM = Induction motor · SM = Synchronous motor/alternator',
  tr='பாதி – சமம் – R = X – 90°: DC max power பாதி (E_b = V/2), max η சமம் (Cu loss = constant loss), IM start torque R₂ = X₂, Sync max power δ = 90°',
  big=['எல்லா machine-ம் ஒரே விதி: flux + current → torque (motor), flux + ஓட்டம் → EMF (generator). Transformer ஓடாது; flux மாறுவதால் மட்டும் EMF.',
       'Speed: DC flux-ஐ பொறுத்து (N ∝ E_b/φ). IM field-க்கு கொஞ்சம் பின்னால் (slip). SM சரியாக N_s, load கூடினாலும் மாறாது.',
       'Golden conditions நான்கு: பாதி, சமம், R₂ = X₂, 90°. இவைதான் "condition for maximum" கேள்விகளின் விடை.',
       'Test = எந்த loss: open / no-load → constant (core) loss, short / blocked → Cu loss.',
       '★ = TNPSC paper-ல் வந்தது (paper, Q எண்). + = அதே level-ல் தொடர்புள்ள concept, நான் சேர்த்தது.'],
  q='DC motor max power? IM max starting torque? Transformer max η?',
  a='E_b = V/2; R₂ = X₂; Cu loss = iron loss',
  sec=[
   ('🏃 Speed / frequency', [
     ('DC', 'N ∝ E_b/φ: flux குறைந்தால் speed ஏறும்; φ, I_a அதே, V +10% → N +10%', ['PG Q157', 'PG Q158']),
     ('TR', 'ஓடாது; இரண்டு பக்கமும் frequency அதே', [A]),
     ('IM', 'N_s = 120f/P, N = N_s(1 − s), rotor f₂ = s f', ['04/2026 Q179', 'Q186', '09/2025 Q164']),
     ('IM', 'Slip-ஐ நேரடியாக அளப்பது stroboscope', ['04/2026 Q183']),
     ('SM', 'N = N_s எப்போதும்; load கூடினாலும் speed குறையாது', ['09/2025 Q165']),
     ('SM', 'f, P இரண்டும் பாதி → N_s அதே', ['04/2026 Q37'])]),
   ('⚡ EMF / voltage', [
     ('DC', 'E = PφZN/(60A) → E ∝ φN', ['04/2026 Q189', '09/2025 Q178', 'PG Q160']),
     ('DC', 'Motor: E_b = V − I_a R_a, back EMF applied V-ஐ எதிர்க்கும்', ['04/2026 Q190', '09/2025 Q179', 'Q184']),
     ('TR', 'V₂/V₁ = N₂/N₁: N₂ × 2, V₁ ÷ 2 → V₂ அதே', ['09/2025 Q176', '04/2026 Q198']),
     ('TR', 'Core flux load-ஆல் மாறாது (V/f-ஆல் நிலையானது)', ['09/2025 Q177']),
     ('IM', 'IM = secondary short செய்த transformer; rotor EMF slip-ஆல் மட்டும்', ['09/2025 Q161']),
     ('SM', 'Alternator lagging pf: V < E (I_a R_a + leakage X drop)', ['09/2025 Q172']),
     ('SM', 'Doubly excited: stator AC + rotor DC இரண்டும்', ['04/2026 Q188'])]),
   ('💪 Torque / load', [
     ('DC', 'T ∝ φ I_a (flux × armature current)', ['PG Q154', '09/2025 Q192']),
     ('DC', 'Shunt: T ∝ I_a; Series: T ∝ I_a²', [A]),
     ('IM', 'T ∝ V²: பாதி V → ¼ torque; V −10% → T_max −19% (≈ 20%)', ['09/2025 Q168', 'Q173', 'PG Q149']),
     ('IM', 'Fan, pump load: T ∝ N²', ['04/2026 Q42']),
     ('SM', 'P = (EV/X_s) sin δ; load = prime mover driving torque', ['09/2025 Q163'])]),
   ('🏆 Maximum conditions (golden)', [
     ('DC', 'Max power: E_b = V/2 (பாதி)', ['04/2026 Q194']),
     ('TR', 'Max η: Cu loss = iron loss; load பங்கு x = √(P_i/P_cu,FL)', ['PG Q152', '09/2025 Q182']),
     ('ALL', 'எந்த machine-க்கும் max η: variable loss = constant loss (DC-க்கும் அதே)', [A]),
     ('IM', 'Max starting torque: R₂ = X₂; T_max s = R₂/X₂-ல், R₂-ஆல் T_max மாறாது', ['04/2026 Q176']),
     ('SM', 'Max power δ = 90°; அதைத் தாண்டினால் synchronism போகும்', [A])]),
   ('🚦 Starting, braking, speed control', [
     ('DC', 'Start-ல் E_b = 0 → I_a = V/R_a மிகப் பெரியது → starter resistance', [A]),
     ('DC', 'Plugging (reverse current): elevators, rolling mills, printing press', ['PG Q153']),
     ('DC', 'Regenerative braking: energy supply-க்கு திரும்பும்', ['PG Q25']),
     ('IM', 'Auto-transformer start: T = k² × DOL; star-delta 1/3 × DOL', ['09/2025 Q166']),
     ('IM', 'Double cage: outer high R (start), inner low R (run)', ['09/2025 Q167']),
     ('IM', 'Rotor R கூட்டினால் speed குறையும்; rotor R control, slip energy recovery: wound rotor மட்டும்', ['09/2025 Q188', '04/2026 Q40']),
     ('IM', 'V/f: base-க்கு கீழ் V/f constant, மேல் V fixed; DC armature voltage control போல', ['04/2026 Q36', 'Q49', 'PG Q22']),
     ('IM', 'குறைந்த f-ல் T_max குறையும் (stator IR drop)', ['PG Q24']),
     ('SM', 'தானே start ஆகாது; damper winding: start torque + hunting தடுக்கும்', ['04/2026 Q181', 'PG Q145'])]),
   ('🔥 Losses', [
     ('TR', 'Iron loss constant; Cu loss ∝ load²: பாதி load → ¼', ['04/2026 Q192']),
     ('ALL', 'Hysteresis P_h ∝ B_m^{1.6} f; Eddy P_e ∝ B_m² f² t². Trick: hysteresis-க்கு f ஒரு தடவை, eddy-க்கு f ரெண்டு தடவை', [A]),
     ('ALL', 'Eddy loss ∝ t²: lamination பாதி → ¼', ['04/2026 Q200']),
     ('TR', 'V/f அதே (B_m அதே), f × 2 → hysteresis × 2, eddy × 4', [A]),
     ('TR', 'f அதே, B_m × 2 → eddy × 4, hysteresis ≈ × 3 (2^{1.6}); இரண்டும் × 2 → eddy × 16, hysteresis ≈ × 6', [A]),
     ('TR', 'V அதே, f × 2 → B_m பாதி: eddy மாறாது, hysteresis குறையும்', [A]),
     ('TR', 'Hum = magnetostriction; all-day η: load அளவு + நேரம்', ['09/2025 Q185', '04/2026 Q196']),
     ('TR', 'Auto-transformer: அதிக η, அதிக kVA (copper குறைவு)', ['04/2026 Q199'])]),
   ('🧪 Tests and curves', [
     ('TR', 'OC → core loss; SC → full-load Cu loss; Sumpner → temperature rise', ['09/2025 Q174', '04/2026 Q191', 'Q195']),
     ('IM', 'No-load test → fixed loss; blocked rotor → Cu loss, I vs V straight line', ['04/2026 Q177', '09/2025 Q171']),
     ('SM', 'V-curve: I_a (y) vs field I_f (x)', ['04/2026 Q178', 'PG Q144']),
     ('ALL', 'Curve match: DC motor speed-torque, DC gen OCC, alternator V-curve, IM circle diagram', ['PG Q150'])]),
   ('🤝 Parallel, connections, winding', [
     ('DC', 'Wave: low I, high V; lap coil current = I_a/P; interpole armature-உடன் series', ['09/2025 Q180', 'PG Q155', 'Q156']),
     ('DC', 'DC gen parallel: same polarity, V, % regulation; speed regulation தேவையில்லை', ['04/2026 Q193']),
     ('DC', 'Flat compound: V_FL = V_NL; பாதி load-ல் சற்று அதிகம்', ['09/2025 Q175', '04/2026 Q197']),
     ('TR', 'Δ–Y: 3-φ 4-wire; Y–Δ: 3rd harmonic current-க்கு வழி', ['04/2026 Q182', '09/2025 Q183']),
     ('SM', 'Parallel: same V, f, phase (equal rating தேவையில்லை); நின்ற alternator-ஐ bus-ல் சேர்த்தால் short circuit', ['09/2025 Q170', '04/2026 Q187'])]),
  ])

# ---------------- Power electronics board ----------------
PK = {'DIO': ('Diode', '#0284c7', '#eef7fd'), 'SCR': ('SCR', '#ea580c', '#fff4ec'),
      'FC': ('IGBT/GTO', '#7c3aed', '#f4f0ff'), 'REC': ('AC→DC', '#16a34a', '#eefaf2'),
      'CH': ('DC→DC', '#db2777', '#fdf0f6'), 'INV': ('DC→AC', '#b45309', '#fdf6e9'),
      'ALL': ('எல்லாம்', '#475569', '#f1f5f9')}

PEB = dict(
  u=8, it='d1', key='PK',
  t='Power electronics comparison: devices and converters',
  obj='🚪 கால்வாய் மதகுகள் (water gates)',
  legend='Diode, SCR, IGBT/GTO/MOSFET = மதகு வகைகள் · AC→DC rectifier · DC→DC chopper · DC→AC inverter',
  tr='Diode தானாக, SCR தள்ளி, IGBT சொல்லி: diode தானே திறக்கும், SCR gate-ஆல் திறக்கும் ஆனால் தானே மூடாது, IGBT/MOSFET/GTO gate சொன்னால் திறந்து மூடும்',
  big=['Power electronics = மதகுகளை (switches) சரியான நேரத்தில் திறந்து மூடி power-ஐ மாற்றுவது. Ideal switch: drop 0, leakage 0, switching time 0.',
       'Device மூன்று வகை: uncontrolled (diode), semi-controlled (SCR: gate on மட்டும், off-க்கு commutation), fully controlled (GTO, IGBT, MOSFET, IGCT: gate மூலம் on, off).',
       'Converter நான்கு: AC→DC rectifier, DC→DC chopper, DC→AC inverter, AC→AC voltage controller.',
       'Output-ஐ கட்டுப்படுத்த இரண்டே knob: rectifier-ல் firing angle α (cos α), chopper-ல் duty D.',
       '★ = TNPSC paper-ல் வந்தது (paper, Q எண்). + = அதே level-ல் தொடர்புள்ள concept, நான் சேர்த்தது.'],
  q='Semi-converter எத்தனை quadrant? Boost V₀? 5th harmonic நீக்க pulse width?',
  a='ஒன்று; V_s/(1 − D); 72°',
  sec=[
   ('🚪 Devices', [
     ('ALL', 'Ideal switch: on drop 0, off leakage 0, switching time 0, holding current 0', ['09/2025 Q196']),
     ('DIO', 'Diode: uncontrolled; forward on, reverse off, gate இல்லை', [A]),
     ('SCR', 'SCR: PNPN, 3 terminal; gate pulse on செய்யும், gate-ஆல் off ஆகாது; latching > holding', [A]),
     ('SCR', 'Gate current, V_AK அதிகம் → delay time குறைவு', ['09/2025 Q199']),
     ('SCR', 'அதிக blocking voltage-க்கு lightly doped, அகலமான layer', ['04/2026 Q48']),
     ('SCR', 'Junction capacitance: V = Q/C', ['04/2026 Q45']),
     ('FC', 'MOSFET: voltage controlled (V_GS)', ['PG Q38']),
     ('FC', 'IGBT: PNPN + MOS gate; self-commutating (gate-ஆல் off)', ['PG Q40', 'PG Q39']),
     ('FC', 'IGCT: 4 layer, 3 terminal, current controlled, hard turn-off', ['09/2025 Q193'])]),
   ('🔒 Commutation (SCR-ஐ மூடுவது)', [
     ('SCR', 'Gate commutation: gate மூலம் off (GTO, IGBT)', ['09/2025 Q195']),
     ('SCR', 'Thyristor PWM inverter → forced commutation circuit தேவை', ['09/2025 Q197']),
     ('SCR', 'Load commutation: under-damped RLC (leading current)', ['09/2025 Q200']),
     ('SCR', 'Line commutation: AC supply தானே reverse செய்து off (rectifier)', [A]),
     ('SCR', 'Safe off-க்கு margin angle γ > ω t_q', ['09/2025 Q189'])]),
   ('🌊 AC → DC rectifier (α)', [
     ('REC', '1-φ full converter: V_dc = (2V_m/π) cos α; α > 90° → negative, inverter mode', ['PG Q35']),
     ('REC', 'Semi converter: V_dc = (V_m/π)(1 + cos α); ஒரே quadrant (negative ஆகாது)', ['09/2025 Q191']),
     ('REC', 'Full vs semi: same α-ல் V ratio → DC motor speed ratio (N ∝ V)', ['04/2026 Q41']),
     ('REC', 'Half-wave controlled, R load, α = 90° → power ¼', ['PG Q31']),
     ('DIO', 'Diode bridge TUF 0.812 (half wave 0.286, centre-tap 0.672)', ['04/2026 Q126']),
     ('ALL', 'AC voltage controller: α கூட V_rms குறையும்', ['PG Q33'])]),
   ('🚰 DC → DC chopper (D)', [
     ('CH', 'D = T_on/(T_on + T_off)', ['04/2026 Q50']),
     ('CH', 'Buck: V_avg = D V_s, V_rms = √D V_s', ['09/2025 Q190']),
     ('CH', 'Boost: V₀ = V_s/(1 − D); buck-boost: −D V_s/(1 − D)', ['PG Q30']),
     ('CH', 'Ripple ΔI = V D(1 − D)T/L: back EMF-ஆல் மாறாது', ['04/2026 Q39']),
     ('CH', 'SMPS-ல் L, C: energy store + filter இரண்டும்', ['04/2026 Q47']),
     ('CH', 'Critical L (boost) = D(1 − D)² R/(2f)', ['PG Q26']),
     ('CH', 'Regenerative chopper: on → L-ல் energy சேரும், off → supply-க்கு திரும்பும்', ['09/2025 Q186']),
     ('ALL', 'Conduction loss = I_rms² R', ['PG Q36'])]),
   ('🔄 DC → AC inverter, UPS', [
     ('INV', 'Square wave voltage + pure L load → triangular current', ['04/2026 Q43']),
     ('INV', 'Output control-ல் சிறந்தது PWM (inverter உள்ளேயே)', ['PG Q29']),
     ('INV', 'Single pulse width 2d: nth harmonic 0 when 2d = 360°/n (3rd → 120°, 5th → 72°)', ['09/2025 Q194', '04/2026 Q44']),
     ('INV', 'Multiple pulse: pulses per half cycle = f_c/(2f); V_rms = V_s √(மொத்த pulse width/π)', ['PG Q28', 'PG Q27']),
     ('ALL', 'UPS: online-ல் break இல்லை; offline-ல் சிறிய break; battery Ah-ல்', ['09/2025 Q187'])]),
  ])

BOARDS = [MACH, PEB]

# ---------------- scenes ----------------
def _runner(x, y, col, lean=0):
    return (f'<circle cx="{x}" cy="{y-30}" r="7" fill="{col}"/>'
            f'<path d="M{x},{y-23} L{x+lean},{y-8} M{x+lean},{y-8} L{x-8},{y+4} M{x+lean},{y-8} L{x+9},{y+4} '
            f'M{x},{y-19} L{x-10},{y-12} M{x},{y-19} L{x+10},{y-24}" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>')

def scene_mach(T):
    s = []
    lanes = [('DC', 'காற்றை எதிர்த்து ஓடுபவர்: காற்று = back EMF E_b', '#ea580c'),
             ('TR', 'ஓடாமல் baton கைமாற்றும் இருவர்: V₁I₁ = V₂I₂', '#0284c7'),
             ('IM', 'Pacer flag (field N_s)-ஐ துரத்துபவர்: எப்போதும் பின்னால் (slip)', '#16a34a'),
             ('SM', 'Pacer-உடன் rubber band: சரியாக N_s, இழுப்பு = δ', '#7c3aed')]
    for i, (k, lab, col) in enumerate(lanes):
        y0 = 12 + i * 62
        s.append(f'<rect x="8" y="{y0}" width="700" height="56" rx="10" fill="{col}" opacity="0.07"/>')
        s.append(f'<line x1="8" y1="{y0+56}" x2="708" y2="{y0+56}" stroke="#cbd5e1" stroke-dasharray="6 5"/>')
        s.append(f'<rect x="16" y="{y0+16}" width="44" height="24" rx="12" fill="{col}"/>')
        s.append(T(38, y0 + 33, k, 1, '#ffffff', 800, 'middle'))
        s.append(T(250, y0 + 52, lab, 0, '#374151', 600, 'start', True))
        yb = y0 + 40
        if k == 'DC':
            s.append(_runner(110, yb, col, 6))
            for j in range(3):
                yy = y0 + 10 + j * 10
                s.append(f'<path d="M210,{yy} H150" stroke="#94a3b8" stroke-width="2.5" marker-end="url(#bar)"/>')
            s.append(T(170, y0 + 14, 'E_b', 0, '#475569', 700, 'middle', True))
        elif k == 'TR':
            s.append(_runner(100, yb, col)); s.append(_runner(170, yb, col))
            s.append(f'<rect x="118" y="{yb-26}" width="34" height="6" rx="3" fill="#f59e0b"/>')
        elif k == 'IM':
            s.append(f'<path d="M200,{yb+4} V{yb-36}" stroke="#16a34a" stroke-width="3"/><path d="M200,{yb-36} L226,{yb-29} L200,{yb-22} z" fill="#16a34a"/>')
            s.append(T(214, y0 + 52, 'N_s', 0, '#166534', 700, 'middle', True))
            s.append(_runner(110, yb, col, 6))
            s.append(f'<path d="M126,{yb-40} H192" stroke="#16a34a" stroke-dasharray="4 3" marker-end="url(#bar)"/>')
            s.append(T(160, y0 + 9, 'slip s', 0, '#166534', 700, 'middle'))
        else:
            s.append(_runner(110, yb, col, 6))
            s.append(f'<path d="M200,{yb+4} V{yb-36}" stroke="#7c3aed" stroke-width="3"/><path d="M200,{yb-36} L226,{yb-29} L200,{yb-22} z" fill="#7c3aed"/>')
            s.append(f'<path d="M120,{yb-19} Q155,{yb-2} 196,{yb-30}" stroke="#7c3aed" stroke-width="2.5" fill="none"/>')
            s.append(T(158, y0 + 52, 'δ', 0, '#5b21b6', 800, 'middle'))
    s.append(T(358, 268, 'நான்கு பேரும் ஒரே மைதானம்: flux + current = torque, flux + ஓட்டம் = EMF', 0, '#111827', 700, 'middle'))
    return ''.join(s)

def scene_pe(T):
    s = []
    # canal
    s.append('<rect x="8" y="104" width="700" height="56" rx="8" fill="#dbeafe" stroke="#93c5fd"/>')
    for x in range(30, 700, 60):
        s.append(f'<path d="M{x},132 h30" stroke="#60a5fa" stroke-width="2.5" marker-end="url(#bar)"/>')
    gates = [(120, 'Diode', '#0284c7', ('ஒருவழி கதவு', 'தானாக திறக்கும்')),
             (360, 'SCR', '#ea580c', ('α-ல் தள்ளினால் திறக்கும்', 'தானே மூடாது')),
             (600, 'IGBT/GTO', '#7c3aed', ('Gate சொன்னால்', 'திறக்கும், மூடும்'))]
    for x, n, col, (l1, l2) in gates:
        s.append(f'<rect x="{x-14}" y="92" width="28" height="80" rx="4" fill="{col}" opacity="0.85"/>')
        s.append(f'<rect x="{x-46}" y="20" width="92" height="26" rx="13" fill="{col}"/>')
        s.append(T(x, 38, n, 1, '#ffffff', 800, 'middle'))
        s.append(T(x, 62, l1, 0, '#374151', 600, 'middle'))
        s.append(T(x, 78, l2, 0, '#374151', 600, 'middle'))
    s.append('<circle cx="392" cy="90" r="6" fill="#ea580c"/><path d="M398,90 h10" stroke="#ea580c" stroke-width="3"/>')
    s.append('<path d="M632,86 l12,-10 M632,80 l10,-8" stroke="#7c3aed" stroke-width="2.5"/>')
    outs = [(120, 'AC→DC: α (cos α)', '#16a34a'), (360, 'DC→DC: duty D', '#db2777'), (600, 'DC→AC: PWM', '#b45309')]
    for x, lab, col in outs:
        s.append(f'<rect x="{x-92}" y="184" width="184" height="30" rx="8" fill="#ffffff" stroke="{col}" stroke-width="2"/>')
        s.append(T(x, 204, lab, 0, col, 800, 'middle', True))
    s.append(T(358, 248, 'தண்ணீர் = current · மதகு = switch · எப்போது திறக்கிறோம் = α அல்லது D', 0, '#111827', 700, 'middle'))
    return ''.join(s)

SCENES = {'MK': scene_mach, 'PK': scene_pe}
SCENE_H = 280

def draw(bd, text, wrap):
    pad = 22
    keys = MK if bd['key'] == 'MK' else PK
    P = []
    col = '#ea580c' if bd['u'] == 5 else '#c2410c'
    tl = wrap(bd['t'], 24, W - 2 * pad - 10)
    hh = 30 + 30 * len(tl) + 6
    P.append(f'<rect x="0" y="0" width="{W}" height="{hh+4}" fill="{col}" opacity="0.10"/><rect x="0" y="0" width="8" height="{hh+4}" fill="{col}"/>')
    P.append(text(pad, 24, f'Unit {bd["u"]} · comparison board · TNPSC level', 13, col, 700))
    yy = 54
    for ln in tl:
        P.append(text(pad, yy, ln, 24, '#111827', 800)); yy += 30
    y = hh + 16
    chip = 'ஒரே பொருள்: ' + bd['obj']
    from mind_maps import tw
    cw = min(tw(chip, 15) + 28, W - 2 * pad)
    P.append(f'<rect x="{pad}" y="{y}" width="{cw:.0f}" height="30" rx="15" fill="#e0f2fe" stroke="#7dd3fc"/>')
    P.append(text(pad + 14, y + 20, chip, 15, '#075985', 700)); y += 42
    # trick
    tl = wrap('🧠 ' + bd['tr'], 16, W - 2 * pad - 28)
    th = 16 + 22 * len(tl)
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{th}" rx="12" fill="#fef9c3" stroke="#fde047"/>')
    yy = y + 26
    for ln in tl:
        P.append(text(pad + 14, yy, ln, 16, '#713f12', 700, formula=True)); yy += 22
    y += th + 12
    # big picture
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
    # storyboard scene
    def T(x, yv, s, big, fill, weight, anchor, formula=False):
        return text(x, yv, s, 15 if big else 13, fill, weight, anchor, formula)
    P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{SCENE_H+12}" rx="14" fill="#fbfdff" stroke="#e5e7eb"/>')
    P.append(f'<g transform="translate({pad},{y+4})">' + SCENES[bd['key']](T) + '</g>')
    y += SCENE_H + 26
    # legend
    for ln in wrap(bd['legend'], 13, W - 2 * pad - 10):
        P.append(text(pad + 4, y + 4, ln, 13, '#475569', 600)); y += 19
    y += 10
    # table
    cx0, tx0, mx = pad + 6, pad + 96, W - pad - 8
    tw_ = mx - 172 - tx0
    for title, rows in bd['sec']:
        P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="32" rx="8" fill="{col}" opacity="0.12"/>')
        P.append(text(pad + 12, y + 22, title, 16, '#111827', 800)); y += 38
        for i, (k, txt, marks) in enumerate(rows):
            lab, c1, c2 = keys[k]
            ln = wrap(txt, 14, tw_)
            if marks == [A]:
                ml = ['+ சேர்த்தது']; mc = '#64748b'
            else:
                ml = wrap('★ ' + ', '.join(marks), 12, 138); mc = '#15803d'
            h = max(len(ln) * 20, len(ml) * 17) + 14
            P.append(f'<rect x="{pad}" y="{y}" width="{W-2*pad}" height="{h}" fill="{c2 if i % 2 == 0 else "#ffffff"}"/>')
            P.append(f'<line x1="{pad}" y1="{y+h}" x2="{W-pad}" y2="{y+h}" stroke="#e5e7eb"/>')
            P.append(f'<rect x="{cx0}" y="{y+8}" width="82" height="22" rx="11" fill="{c1}"/>')
            P.append(text(cx0 + 41, y + 24, lab, 12 if len(lab) > 5 else 13, '#ffffff', 800, 'middle'))
            yy = y + 23
            for l in ln:
                P.append(text(tx0, yy, l, 14, '#111827', 500, formula=True)); yy += 20
            yy = y + 22
            for l in ml:
                P.append(text(mx, yy, l, 12, mc, 700, 'end')); yy += 17
            y += h
        y += 14
    # quick question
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
    for title, rows in bd['sec']:
        out.append(title.split(' ', 1)[1])
        out += [r[1] for r in rows]
    return '. '.join(plain(s).strip(' .') for s in out)

def count(bd):
    return sum(len(r) for _, r in bd['sec'])
