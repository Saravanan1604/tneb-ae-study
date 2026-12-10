"""Unit 1 pictures: new textbook diagrams (tools/tnpsc/figs_u01.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026. One old picture was misleading and is replaced (see DROP)."""
# 409-d1 drew the natural part shifted up to a non-zero level; the redrawn 'complete-response' shows it dying out to 0
# 339-d6 and 365-d3 were correct but had labels running over the curves; redrawn as 'r-vs-temp' and 'rc-charge'
DROP = {'img/409-d1.webp', 'img/339-d6.webp', 'img/365-d3.webp'}
MOVE = {}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u01-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 'e1': [F('r-vs-temp', 'Resistance changes with temperature',
          [('Metals', 'α > 0: R<sub>T</sub> = R<sub>0</sub>[1 + α(T − T<sub>0</sub>)]. Copper α ≈ 0.0039 /°C.', 'blue'),
           ('Alloys', 'Manganin, constantan: α ≈ 0 → used for standard resistors and shunts.', 'green'),
           ('Semiconductors', 'Carbon, silicon, NTC thermistor: α < 0 → R falls as T rises.', 'pink')],
          'A lamp filament is cold at switch-on, so its starting current is many times the running current.',
          'Sign of α for carbon?', 'negative')],
 'e2': [F('elements-vi', 'R, L and C: the three circuit elements side by side',
          [('Resistor', 'Turns energy into heat. Same V–I law for DC and AC.', 'pink'),
           ('Inductor', 'Stores ½Li². Current cannot jump. DC steady state: a short.', 'blue'),
           ('Capacitor', 'Stores ½Cv². Voltage cannot jump. DC steady state: an open.', 'green')],
          'Series rule: R and L add directly; C adds in PARALLEL (1/C adds in series).',
          '2 µF and 3 µF in series. Total C?', '1.2 µF')],
 'k2': [F('max-power', 'Maximum power transfer: R_L = R_th',
          [('Condition', 'Load power is greatest when R<sub>L</sub> = R<sub>th</sub>.', 'pink'),
           ('Value', 'P<sub>max</sub> = V<sub>th</sub>²/4R<sub>th</sub>.', 'yellow'),
           ('Efficiency', 'Only 50 % at maximum power — power systems never run there.', 'blue')],
          'Electronics (signals) aims for maximum power; power systems aim for maximum efficiency.',
          'V_th = 20 V, R_th = 4 Ω. P_max?', '25 W')],
 'a3': [F('pf-correction', 'Power-factor correction with a shunt capacitor',
          [('Same P', 'The capacitor does not change the real power.', 'blue'),
           ('Less Q', 'It supplies Q<sub>C</sub> locally, so the line carries less reactive power.', 'green'),
           ('Less current', 'S falls from 12.5 to 10.53 kVA → smaller line current and losses.', 'yellow')],
          'Q_C = P (tan φ₁ − tan φ₂); C = Q_C / (ωV²) for a single-phase capacitor.',
          'P = 10 kW at pf 0.8. Reactive power?', '7.5 kVAR')],
 't1': [F('rc-charge', 'RC charging and discharging',
          [('Charging', 'v = V(1 − e<sup>−t/τ</sup>): 63.2 % of V after one τ.', 'blue'),
           ('Discharging', 'v = V e<sup>−t/τ</sup>: 36.8 % of V left after one τ.', 'pink'),
           ('Time constant', 'τ = RC (τ = L/R for RL). After 5τ the change is 99.3 % done.', 'yellow')],
          'The same curves apply to the current in an RL circuit with τ = L/R.',
          'R = 10 kΩ, C = 100 µF. τ?', '1 s'),
        F('complete-response', 'Complete response = forced part + natural part',
          [('Forced', 'What the source finally sets: x(∞).', 'green'),
           ('Natural', '[x(0⁺) − x(∞)] e<sup>−t/τ</sup>: starts at the gap and dies out to zero.', 'pink'),
           ('Total', 'x(t) = x(∞) + [x(0⁺) − x(∞)] e<sup>−t/τ</sup> — one formula for every RL / RC step.', 'blue')],
          'Write x(0⁺), x(∞) and τ first; the answer follows in one line.',
          'x(0⁺) = 0, x(∞) = 12 V, τ = 2 s. x at t = 2 s?', '≈ 7.6 V (63.2 %)')],
 't2': [F('rlc-damping', 'Series RLC step response: three kinds of damping',
          [('Under-damped', 'R < 2√(L/C): complex roots, overshoot and ringing.', 'pink'),
           ('Critically damped', 'R = 2√(L/C): equal roots, fastest rise with no overshoot.', 'blue'),
           ('Over-damped', 'R > 2√(L/C): two real roots, slow rise.', 'green')],
          'Overshoot = e^(−πζ/√(1 − ζ²)): ζ = 0.5 gives 16.3 %.',
          'R = 10 Ω, L = 1 H, C = 0.01 F. Type of response?', 'under-damped (critical R = 2√(L/C) = 20 Ω, and 10 Ω is less)')],
}
