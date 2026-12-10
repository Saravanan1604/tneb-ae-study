"""Unit 3 pictures: new textbook diagrams (tools/tnpsc/figs_u03.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026 (bridge balance equations, shunt/multiplier sums, three-voltmeter example, Lissajous ratio)."""
# 913-d5: R-2R ladder drawn without its series R resistors → 'r2r-dac'
DROP = {'img/913-d5.webp'}
MOVE = {'img/807-d4.webp': 'e2', 'img/807-d5.webp': 'm2'}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u03-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 'm1': [F('accuracy-precision', 'Accuracy versus precision',
          [('Accuracy', 'How close the reading is to the TRUE value.', 'green'),
           ('Precision', 'How close repeated readings are to EACH OTHER. Precise readings can all be wrong.', 'yellow'),
           ('Error types', 'Gross (human), systematic (instrumental, environmental, observational), random (statistics).', 'blue')],
          'Static error = measured − true. Relative error = static error ÷ true value.',
          'A 100 V meter (±1 % of full scale) reads 25 V. Possible error?', '±4 %')],
 'm5': [F('ct-pt', 'Instrument transformers: CT in series, PT in parallel',
          [('CT', 'Primary in series with the line; secondary feeds an ammeter or relay (1 A or 5 A).', 'pink'),
           ('PT', 'Primary across the line; secondary feeds a voltmeter (110 V).', 'blue'),
           ('Errors', 'Ratio error and phase-angle error; both grow with burden.', 'yellow')],
          'CT secondary is a near short circuit; never open it while the primary carries current.',
          'Nominal ratio of a 1000/5 A CT?', '200')],
 'e2': [F('cro-sweep', 'How a CRO shows a waveform',
          [('X plates', 'Sawtooth sweep moves the spot left → right at constant speed; fly-back is blanked.', 'yellow'),
           ('Y plates', 'The signal moves the spot up and down.', 'teal'),
           ('Trigger', 'Starts each sweep at the same point of the signal, so the trace stands still.', 'blue')],
          'Sweep frequency = signal frequency ÷ n → n cycles on the screen.',
          'Signal 1 kHz, sweep 250 Hz. Cycles shown?', '4')],
 't1': [F('lvdt', 'LVDT: linear variable differential transformer',
          [('Build', 'One primary, two identical secondaries in series opposition, movable iron core.', 'blue'),
           ('Output', 'Null at centre; |V<sub>o</sub>| ∝ displacement; phase flips 180° across the null.', 'teal'),
           ('Type', 'Passive, inductive transducer; frictionless, high resolution.', 'yellow')],
          'Direction from phase, size from magnitude.',
          'How many secondary windings in an LVDT?', '2')],
 't2': [F('r2r-dac', '4-bit R-2R ladder DAC',
          [('Only two values', 'Just R and 2R → easy to make accurately (weighted-resistor DAC needs R … 2ⁿR).', 'blue'),
           ('Binary weights', 'Each node sees R to its left, so current halves at every step.', 'teal'),
           ('Resolution', 'Step = V<sub>ref</sub>/2ⁿ; resolution often quoted as 1/(2ⁿ − 1) of full scale.', 'yellow')],
          'V_out = V_ref × D / 2ⁿ (D = the binary input).',
          'V_ref = 16 V, input 1010. V_out?', '10 V')],
}
