"""Unit 4 pictures: new textbook diagrams (tools/tnpsc/figs_u04.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026 (root-locus jω crossing and breakaway, Nyquist crossover, Mason Δ, Routh and error examples)."""
# 767-d5: second-order step responses right, but labels run over the curves → 'step-2nd'
# 767-d6: Bode of 1/(1 + sT) right, but the −3 dB label runs over the curve → 'bode-first'
# 767-d1 (state observer) is beyond the syllabus and is removed by MOVE_OUT in u04.py
DROP = {'img/767-d5.webp', 'img/767-d6.webp'}
MOVE = {'img/767-d2.webp': 'f1', 'img/767-d4.webp': 'c1', 'img/767-d7.webp': 'm2'}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u04-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 't1': [F('step-2nd', 'Step response of a second-order system',
          [('ζ < 1', 'Under-damped: complex poles, overshoot M<sub>p</sub> = e<sup>−πζ/√(1−ζ²)</sup>.', 'pink'),
           ('ζ = 1', 'Critically damped: fastest response with no overshoot.', 'green'),
           ('ζ > 1', 'Over-damped: two real poles, slow, no overshoot.', 'blue')],
          'ω_d = ω_n√(1 − ζ²); t_p = π/ω_d; t_s ≈ 4/(ζω_n) (2 %).',
          'ζ = 0.6, ω_n = 12 rad/s. ω_d?', '9.6 rad/s')],
 'f1': [F('bode-first', 'Bode plot of a first-order lag 1/(1 + sT)',
          [('Magnitude', 'Flat 0 dB, then −20 dB/decade after the corner 1/T. Exact curve 3 dB below at the corner.', 'blue'),
           ('Phase', '0° → −90°, passing −45° at the corner.', 'teal'),
           ('Read back', 'Each pole adds −20 dB/dec, each zero +20 dB/dec; start slope −20N means N poles at the origin.', 'yellow')],
          'dB adds for blocks in series: 20 log|G₁G₂| = 20 log|G₁| + 20 log|G₂|.',
          '|G| = 1 at some ω. In dB?', '0 dB')],
 's1': [F('s-plane', 'Where the closed-loop poles are decides stability',
          [('Left half', 'All poles with negative real part → response dies out: stable.', 'green'),
           ('jω axis', 'Simple poles on the axis → sustained oscillation: marginally stable.', 'yellow'),
           ('Right half', 'Any pole with positive real part → grows: unstable.', 'pink')],
          'Routh: number of sign changes in the first column = number of right-half poles.',
          's³ + 2s² + 4s + K = 0. Stable for?', '0 < K < 8')],
 'f2': [F('margins', 'Gain margin and phase margin on a Bode plot',
          [('Gain margin', 'At the phase crossover (−180°): GM = −20 log|GH| dB.', 'pink'),
           ('Phase margin', 'At the gain crossover (0 dB): PM = 180° + ∠GH.', 'green'),
           ('Verdict', 'Both positive → stable; zero → marginal; negative → unstable.', 'blue')],
          'Gain crossover = 0 dB frequency; phase crossover = −180° frequency.',
          'GH = 5/(s+1)³. Phase crossover ω?', '√3 rad/s')],
 'c1': [F('pid', 'PID controller in a unity-feedback loop',
          [('P', 'Faster response, smaller error, but less stable at high gain.', 'blue'),
           ('I', 'Adds a pole at the origin: type +1, removes the step error.', 'green'),
           ('D', 'Adds a zero: more damping, less overshoot; no effect on a constant error.', 'yellow')],
          'Lead ≈ PD (more phase margin). Lag ≈ PI (less steady-state error).',
          'Transfer function of a PI controller?', 'K_p + K_i/s')],
 'v1': [F('state-block', 'State-space model as a block diagram',
          [('State equation', 'ẋ = Ax + Bu: n first-order equations for an n-th order system.', 'blue'),
           ('Output', 'y = Cx + Du.', 'teal'),
           ('Link to G(s)', 'G(s) = C(sI − A)⁻¹B + D; poles = eigenvalues of A.', 'pink')],
          'Phase-variable form: x₁ = y, x₂ = ẏ … last row of A = −(coefficients).',
          'ÿ + 2ẏ + 3y = 0. Last row of A?', '[−3  −2]')],
}
