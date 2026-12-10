"""Unit 8 pictures: new textbook diagrams (tools/tnpsc/figs_u08.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026 (rectifier averages, overlap angle, 180°/120° inverter steps, buck and buck-boost ripple,
gate pulse width, AC-controller rms values re-worked)."""
# 961-d2: diode model and RD clamp – a GATE-only example whose R₁/R₂/R₃ labels sit on the curves
# 961-d14: 1-φ full converter output – the V_dc formula is printed across the waveform (961-d5 shows the same, cleanly)
DROP = {'img/961-d2.webp', 'img/961-d14.webp'}
MOVE = {'img/961-d6.webp': 'c1', 'img/961-d13.webp': 'c3', 'img/961-d10.webp': 'd2', 'img/961-d15.webp': 'c1'}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u08-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 'd1': [F('devices', 'Power semiconductor devices: symbols and control',
          [('Thyristors', 'SCR and TRIAC: gate turns them ON only; they turn OFF when current falls below the holding current (commutation).', 'pink'),
           ('GTO / IGCT', 'Four-layer thyristors that a negative gate current can also turn OFF (current-controlled).', 'yellow'),
           ('MOSFET / IGBT', 'Voltage-controlled gates turn them ON and OFF: self-commutating.', 'blue')],
          'Speed: MOSFET > IGBT > GTO > SCR. Power handling: the reverse order.',
          'Which is voltage-controlled: SCR, GTO or MOSFET?', 'MOSFET')],
 'c3': [F('dcdc-gain', 'DC-DC converters: output voltage against duty ratio',
          [('Buck', 'V₀ = D V<sub>s</sub> (step-down).', 'blue'),
           ('Boost', 'V₀ = V<sub>s</sub>/(1 − D) (step-up).', 'pink'),
           ('Buck-boost', 'V₀ = −D V<sub>s</sub>/(1 − D): up or down, inverted.', 'green')],
          'D = T<sub>on</sub>/(T<sub>on</sub> + T<sub>off</sub>). Chopper output: V<sub>avg</sub> = D V<sub>s</sub>, V<sub>rms</sub> = √D V<sub>s</sub>.',
          'Boost, D = 0.5, V_s = 12 V. V₀?', '24 V')],
 'm2': [F('dc-regions', 'Speed control of a separately excited DC motor',
          [('Below base speed', 'Raise the armature voltage (converter or chopper): constant torque.', 'blue'),
           ('Above base speed', 'Weaken the field: constant power, torque falls.', 'yellow'),
           ('Speed rule', 'N ∝ (V − I<sub>a</sub>R<sub>a</sub>)/φ ≈ V/φ.', 'green')],
          'Full converter: V = (2V<sub>m</sub>/π) cos α. Semi-converter: V = (V<sub>m</sub>/π)(1 + cos α). Chopper: V = D V<sub>s</sub>.',
          'α = 60°: full converter gives 1000 rpm. Semi-converter?', '1500 rpm')],
 'm3': [F('vf', 'Induction motor speed control: V/f and stator voltage',
          [('V/f control', 'Change f with V ∝ f: flux and maximum torque stay constant; speed range wide.', 'blue'),
           ('Stator voltage', 'Lower V at fixed f: torque ∝ V², slip rises; suits fan and pump loads only.', 'yellow'),
           ('Synchronous motor', 'Speed = 120f/P exactly: speed control by frequency (inverter fed).', 'green')],
          'Above base speed, V stays at rated and f rises: field weakening.',
          'Voltage halved, f fixed. Torque at a given slip?', '¼')],
}
