"""Unit 7 pictures: new textbook diagrams (tools/tnpsc/figs_u07.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026. Three old pictures had errors and are replaced (see DROP)."""
# 849-d5: Zener drawn forward biased (cathode to the − rail) → 'zener-reg' + 'cap-filter'
# 888-d5: ground symbols printed as empty boxes → 'opamp-basic'
# 913-d5: R-2R ladder drawn without its series R resistors; the MUX half → 'mux-decoder' (the DAC/ADC part is Unit 3)
DROP = {'img/849-d5.webp', 'img/888-d5.webp', 'img/913-d5.webp'}
MOVE = {}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u07-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 'd2': [F('cap-filter', 'Capacitor filter: ripple after a full-wave rectifier',
          [('Charging', 'Near each peak the diode conducts and C charges to V<sub>m</sub>.', 'blue'),
           ('Discharging', 'Between peaks the diodes are off and C feeds the load R.', 'teal'),
           ('Ripple', 'V<sub>r(p-p)</sub> ≈ I<sub>dc</sub>/(2fC) full-wave, I<sub>dc</sub>/(fC) half-wave. Bigger C → less ripple, bigger diode current pulses.', 'yellow')],
          'V_dc ≈ V_m − V_r(p-p)/2. Full-wave ripple factor ≈ 1/(4√3 fRC).',
          'Half-wave → full-wave, same C and load. Ripple?', 'halves'),
        F('zener-reg', 'Zener shunt regulator',
          [('Reverse biased', 'The Zener works in breakdown: cathode to the + rail.', 'pink'),
           ('Currents', 'I<sub>S</sub> = (V<sub>in</sub> − V<sub>Z</sub>)/R<sub>S</sub>; I<sub>Z</sub> = I<sub>S</sub> − I<sub>L</sub>.', 'blue'),
           ('Worst cases', 'I<sub>Z</sub> is largest at V<sub>in</sub> max with no load, smallest at V<sub>in</sub> min with full load.', 'yellow')],
          'Choose R_S so that I_Z never falls below I_Z(min) nor rises above I_Z(max).',
          'V_in = 20 V, V_Z = 12 V, R_S = 400 Ω, no load. I_Z?', '20 mA')],
 'b3': [F('amp-classes', 'Power amplifier classes by conduction angle',
          [('Class A', 'Conducts 360°: least distortion, η ≤ 25 % (50 % transformer-coupled).', 'pink'),
           ('Class B', 'Conducts 180°: push-pull pair, η ≤ 78.5 %, crossover distortion.', 'blue'),
           ('Class AB / C', 'AB: slight bias removes crossover distortion. C: < 180°, tuned RF, η > 90 %.', 'green')],
          'Smaller conduction angle → higher efficiency but more distortion.',
          'Which class has crossover distortion?', 'Class B')],
 'o1': [F('opamp-basic', 'Op-amp inverting and non-inverting amplifiers',
          [('Ideal rules', 'No input current; V<sub>+</sub> = V<sub>−</sub> (virtual short).', 'blue'),
           ('Inverting', 'Gain −R<sub>f</sub>/R<sub>1</sub>; input resistance R<sub>1</sub>.', 'pink'),
           ('Non-inverting', 'Gain 1 + R<sub>f</sub>/R<sub>1</sub>; very high input resistance; R<sub>f</sub> = 0 → follower.', 'green')],
          'Both use negative feedback through R_f to the (−) input.',
          'R_f = 100 kΩ, R_1 = 10 kΩ, non-inverting. Gain?', '11')],
 'g3': [F('mux-decoder', '4:1 multiplexer and 2:4 decoder',
          [('MUX', 'Select lines choose which input reaches Y: n selects → 2ⁿ inputs.', 'blue'),
           ('Decoder', 'Each output is one minterm of the inputs.', 'purple'),
           ('Any function', 'MUX with inputs 0/1/C/C′, or a decoder + OR gate, builds any logic function.', 'green')],
          'DEMUX = one data input routed to the selected output (a decoder with an enable).',
          '16-input MUX. Select lines?', '4')],
 'g5': [F('pld-arrays', 'PROM, PAL and PLA: which array is programmable',
          [('PROM', 'Fixed AND (decoder), programmable OR.', 'yellow'),
           ('PAL', 'Programmable AND, fixed OR.', 'blue'),
           ('PLA', 'Both arrays programmable.', 'green')],
          'Memory size = 2^(address lines) × word length. FPGA = logic blocks + programmable interconnect.',
          '10 address lines, 8-bit word. Capacity?', '1024 × 8 = 8 kbit')],
}
