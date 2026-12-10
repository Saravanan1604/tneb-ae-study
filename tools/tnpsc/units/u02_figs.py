"""Unit 2 pictures: new textbook diagrams (tools/tnpsc/figs_u02.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026 (magnetic-circuit and force sums, coax capacitance, refraction of D at a boundary, B–H loop, dot convention)."""
# 440-d1: half of it is an EM-wave drawing (outside the 2026 Unit 2 syllabus) → 'field-lines'
DROP = {'img/440-d1.webp'}
MOVE = {}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u02-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 'e1': [F('field-lines', 'Electric field lines of two point charges',
          [("Coulomb's law", 'F = Q₁Q₂/(4πεr²): inverse square, along the line joining the charges.', 'blue'),
           ('Field intensity', 'E = F/q = Q/(4πεr²) V/m (N/C), pointing away from +Q.', 'pink'),
           ('Flux density', 'D = εE C/m²; D does not depend on the medium, E does.', 'green')],
          'Field lines: from + to −, never cross; dense lines = strong field.',
          'Distance between two charges doubled. Force?', '¼ of before')],
 'e2': [F('gauss-surfaces', "Gauss's law: choose the surface that fits the symmetry",
          [('Law', '∮D·dS = Q enclosed. Point form: ∇·D = ρ<sub>v</sub>.', 'blue'),
           ('Pick the surface', 'Sphere for a point, cylinder for a line, pill-box for a sheet.', 'teal'),
           ('Sign', 'Negative enclosed charge → net flux points inward.', 'yellow')],
          'Divergence = net outflow per unit volume = charge density.',
          'D = 5x³ a_x over a 2 m cube centred at the origin. Charge?', '40 C')],
 'e3': [F('sphere-field', 'Field and potential of a charged sphere',
          [('Conductor', 'E = 0 inside; all charge on the surface; V the same everywhere inside.', 'blue'),
           ('Solid sphere', 'E = Qr/(4πεa³) inside, rising to a maximum at the surface.', 'pink'),
           ('Outside both', 'E = Q/(4πεr²), V = Q/(4πεr): as if all charge were at the centre.', 'green')],
          'Line charge: E = λ/(2πεr). Infinite sheet: E = σ/(2ε), the same at every distance.',
          'Potential 1 m from a 2 nC charge in air?', '18 V')],
 'h3': [F('fleming-right', "Fleming's right-hand rule and motional emf",
          [("Faraday", 'e = −N dφ/dt: emf whenever the flux linkage changes.', 'blue'),
           ('Lenz', 'The minus sign: the induced current opposes the change that causes it.', 'pink'),
           ('Right hand', 'thuMb = Motion, First finger = Field, seCond = induced Current. e = Blv.', 'green')],
          'Right hand → generators. Left hand → motors.',
          'φ = 6t² + 3t + 2 Wb. e at t = 3 s?', '39 V')],
 'h4': [F('fleming-left', "Fleming's left-hand rule and the Lorentz force",
          [('Conductor', 'F = BIL sin θ; zero when the current is parallel to B.', 'blue'),
           ('Charge', 'F = q(E + v × B). The magnetic part does no work: it only bends the path.', 'pink'),
           ('Closed loop', 'In a uniform field the forces on a closed loop add to zero (torque may remain).', 'yellow')],
          'Parallel wires: F/l = μ₀I₁I₂/(2πd); same direction currents attract.',
          'Current parallel to B. Force?', 'zero')],
 'c2': [F('series-coupled', 'Coupled coils in series: aiding and opposing',
          [('Dot rule', 'Current entering both dots → mutual voltage +M di/dt; one in, one out → −M.', 'blue'),
           ('Series', 'Aiding L₁ + L₂ + 2M; opposing L₁ + L₂ − 2M.', 'green'),
           ('Find M', 'M = (L<sub>aiding</sub> − L<sub>opposing</sub>)/4.', 'yellow')],
          'Coupling coefficient k = M/√(L₁L₂), never more than 1.',
          'L_aiding = 1.4 H, L_opposing = 0.6 H. M?', '0.2 H')],
}
