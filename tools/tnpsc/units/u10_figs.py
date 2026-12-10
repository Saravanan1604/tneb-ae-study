"""Unit 10 pictures: new textbook diagrams (tools/tnpsc/figs_u10.py) as infographic cards, plus the study-site
pictures, checked on 10 Dec 2026 (P&O flowchart logic, Cp–λ curve under the Betz limit)."""
# 607-d1: PV I–V / P–V – the MPP label sits on the curve and V_oc runs into the axis label → 'pv-iv'
DROP = {'img/607-d1.webp'}
MOVE = {'img/607-d2.webp': 's3', 'img/614-d1.webp': 'w1'}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u10-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 's1': [F('spectrum', 'The solar spectrum (sun ≈ 5800 K black body)',
          [('Regions', 'Ultraviolet (< 0.4 µm), visible (0.4–0.7 µm), infrared (> 0.7 µm).', 'purple'),
           ('Numbers', 'Solar constant ≈ 1367 W/m²; about 99 % of the energy is below 4 µm; Earth reflects about 30 %.', 'yellow'),
           ('Instruments', 'Pyranometer: global or diffuse radiation on a horizontal surface. Pyrheliometer: direct beam (thermopile). Sunshine recorder: hours of sun.', 'blue')],
          'Beam radiation comes straight from the sun; diffuse radiation is scattered and has no single direction.',
          'Instrument for global radiation?', 'Pyranometer')],
 's2': [F('pv-iv', 'PV module: I–V and P–V curves',
          [('Fill factor', 'FF = V<sub>mp</sub>I<sub>mp</sub>/(V<sub>oc</sub>I<sub>sc</sub>): the green box over the outer box, about 0.7–0.8.', 'green'),
           ('Light', 'I<sub>sc</sub> rises in proportion to irradiance; V<sub>oc</sub> changes only a little.', 'blue'),
           ('Heat', 'Hotter cell: V<sub>oc</sub> falls (about −2 mV/°C per cell), I<sub>sc</sub> rises slightly → less power.', 'pink')],
          'Silicon cell ≈ 0.5–0.6 V; 36 cells in series charge a 12 V battery. Efficiency: mono > poly > thin film.',
          'Cell cooled: V_oc?', 'Rises')],
 'w1': [F('wind-curve', 'Power in the wind and the turbine power curve',
          [('Power', 'P = ½ρAv³: double the speed → 8 times the power.', 'blue'),
           ('Betz limit', 'No turbine can extract more than 16/27 = 59.3 % (C<sub>p,max</sub> = 0.593); real machines about 35–45 %.', 'pink'),
           ('Operating range', 'Starts at cut-in, holds rated power by pitch control, stops at cut-out for safety.', 'green')],
          'Solidity = total blade width ÷ rotor circumference. Lift-type rotors give more power than drag-type.',
          'v = 10 m/s, ρ = 1.226. Power density?', '613 W/m²')],
 'r2': [F('microhydel', 'Microhydel scheme with a self-excited induction generator',
          [('Small hydro', 'Low head, small capacity, run-of-river; in India up to 25 MW (micro ≤ 100 kW).', 'blue'),
           ('SEIG', 'A capacitor bank supplies the magnetising (reactive) power; no grid needed.', 'yellow'),
           ('IGC', 'Diverts surplus power to a dump load so total load stays constant: voltage AND frequency held.', 'pink')],
          'Cheap and robust: an induction motor run above synchronous speed works as the generator.',
          'IGC controls?', 'Voltage and frequency')],
 'e1': [F('smartgrid', 'Smart grid: two-way power and two-way data',
          [('Sense', 'Smart meters and sensors report every point in real time.', 'blue'),
           ('Control', 'Automation, self-healing, demand-side management.', 'green'),
           ('Integrate', 'Accepts power from rooftop solar, wind, storage and EVs.', 'yellow')],
          'Needed because the old one-way grid cannot handle many distributed renewable sources.',
          'Main reason for a smart grid?', 'Distributed renewables')],
 'e2': [F('hybrid', 'Hybrid vehicle layouts, G2V and V2G',
          [('Series hybrid', 'Engine only turns a generator; the motor alone drives the wheels.', 'blue'),
           ('Parallel hybrid', 'Engine and motor can both drive the wheels.', 'green'),
           ('V2G / G2V', 'G2V charges at off-peak; V2G lets parked EVs feed the grid at peak (demand-side management).', 'pink')],
          'EV batteries are secondary (rechargeable): Li-ion today.',
          'Two sources propel the vehicle?', 'Parallel hybrid')],
 'b1': [F('fuelcell', 'Fuel cell (PEM type)',
          [('Principle', 'Electro-chemical: H₂ + ½O₂ → H₂O + electricity + heat. The reverse of electrolysis.', 'blue'),
           ('Types', 'PEM (proton exchange), alkaline, phosphoric acid, molten carbonate, solid oxide (SOFC).', 'yellow'),
           ('Efficiency', 'Not a heat engine, so no Carnot limit: about 40–60 % electrical.', 'green')],
          'Fuel cells keep working as long as fuel is supplied; a battery stores a fixed charge.',
          'Electrolyte of a PAFC?', 'Phosphoric acid')],
 'b3': [F('ragone', 'Ragone plot: energy vs power for storage devices',
          [('Capacitors', 'Very high power, very little energy.', 'purple'),
           ('Supercapacitor', 'High power density, fast charge, about 10⁵–10⁶ cycles: bridges batteries and capacitors.', 'blue'),
           ('Batteries / fuel cells', 'High energy density, lower power.', 'green')],
          'Specific energy, low → high: electrolytic capacitor < supercapacitor < lead-acid < Li-ion < fuel cell.',
          'Supercapacitors suit?', 'High power density')],
}
