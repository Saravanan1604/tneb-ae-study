"""Unit 9 pictures: new textbook diagrams (tools/tnpsc/figs_u09.py) as infographic cards, plus the study-site
pictures, all checked on 10 Dec 2026."""
# 941-d1: 8085 block model drawn with one-way arrows from the data bus (the bus is two-way) → 'arch8085'
# 1027-d1: AM/FM waveforms – AM label cut off, and FM is outside the Unit 9 syllabus
# 1008-d3: test signals – the e^−at label prints as raw text
DROP = {'img/941-d1.webp', 'img/1027-d1.webp', 'img/1008-d3.webp'}
MOVE = {'img/953-d1.webp': 'p2', 'img/1008-d1.webp': 's1', 'img/1008-d2.webp': 's1'}

def F(name, title, boxes, bottom, qq='', qa=''):
    return dict(svg=f'img/fig/u09-{name}.svg', title=title, boxes=boxes, bottom=bottom, qq=qq, qa=qa)

ADD = {
 'p1': [F('arch8085', '8085 microprocessor: block diagram',
          [('Bus widths', '8-bit data bus, 16-bit address bus → 2¹⁶ = 64 KB memory.', 'blue'),
           ('Flags (5)', 'S, Z, AC, P, CY – set by the ALU after arithmetic and logic.', 'green'),
           ('Interrupts', 'TRAP (non-maskable, highest), RST 7.5, 6.5, 5.5 (vectored), INTR (not vectored).', 'pink')],
          'Instruction cycle = fetch → decode → execute. Clock about 3 MHz (6 MHz crystal ÷ 2).',
          'Address lines for 64 KB?', '16')],
 'p4': [F('cw8255', '8255 PPI control word (I/O mode)',
          [('Ports', 'A, B, C – 8 bits each; C splits into upper and lower 4 bits.', 'blue'),
           ('Modes', 'Mode 0 simple I/O, mode 1 handshake I/O, mode 2 two-way (port A only).', 'green'),
           ('BSR', 'D7 = 0: bit set/reset of single port-C pins.', 'yellow')],
          'A1 A0: 00 port A, 01 port B, 10 port C, 11 control register.',
          'All ports output, mode 0. Control word?', '80H')],
 's2': [F('butterfly', 'Radix-2 FFT butterfly',
          [('One butterfly', '1 complex multiplication (by W<sub>N</sub><sup>k</sup>) and 2 complex additions.', 'blue'),
           ('FFT count', 'log₂N stages × N/2 butterflies → (N/2) log₂N multiplications, N log₂N additions.', 'green'),
           ('Direct DFT', 'N² multiplications and N(N − 1) additions.', 'pink')],
          'W<sub>N</sub> = e<sup>−j2π/N</sup>. DIT: bit-reversed input, natural output. DIF: natural input, bit-reversed output.',
          '16-point DFT, direct. Multiplications?', '16² = 256')],
 's3': [F('bw-cheby', 'Butterworth vs Chebyshev type I low-pass response',
          [('Butterworth', 'Maximally flat, monotonic in both bands; |H| = 1/√2 at Ω<sub>c</sub>.', 'blue'),
           ('Chebyshev I', 'Equiripple in the pass band, monotonic in the stop band; sharper cut-off for the same order.', 'pink'),
           ('Bilinear map', 's = (2/T)(1 − z⁻¹)/(1 + z⁻¹): no aliasing, but frequency warping.', 'yellow')],
          'FIR: no feedback, always stable, linear phase possible. IIR: feedback, fewer coefficients, may be unstable.',
          'Chebyshev I ripple is in which band?', 'Pass band')],
 'c1': [F('pcm-dm', 'PCM chain and delta modulation',
          [('PCM', 'Sample → quantize → encode. Bit rate R<sub>b</sub> = n f<sub>s</sub>; speech 8 bits × 8 kHz = 64 kb/s.', 'blue'),
           ('SQNR', 'About 6 dB per bit: one more bit → ×4 in power.', 'green'),
           ('DM / ADM', 'DM sends 1 bit per sample (up or down). ADM varies the step to cut both slope overload and granular noise.', 'yellow')],
          'SQNR ≈ 1.76 + 6.02n dB for a full-scale sine.',
          '5 bits → 7 bits. SQNR rises by a factor of?', '16')],
 'c2': [F('fdm-tdm', 'FDM and TDM',
          [('FDM', 'Each signal modulates its own carrier (AM or FM); guard bands stop overlap. Analog.', 'blue'),
           ('TDM', 'Each signal gets a time slot in every frame, the whole band. Used with PCM.', 'green'),
           ('AM power', 'P<sub>t</sub> = P<sub>c</sub>(1 + m²/2); at m = 1 the sidebands carry 1/3 of the power.', 'yellow')],
          'FDM shares frequency; TDM shares time.',
          'Users share time slots in?', 'TDM')],
 'n1': [F('osi-topo', 'The 7-layer OSI model and network topologies',
          [('OSI', 'Physical, Data link, Network, Transport, Session, Presentation, Application (1 → 7).', 'blue'),
           ('Devices', 'Hub – layer 1, switch – layer 2, router – layer 3.', 'green'),
           ('Mesh', 'n devices: n(n − 1)/2 links and n − 1 ports per device.', 'yellow')],
          'Star: easy to add nodes, but the hub is a single point of failure. Ring: each node joins two neighbours.',
          '6 devices in full mesh. Links?', '15')],
 'n2': [F('iot', 'IoT: the three-layer model',
          [('Perception', 'Sensors and actuators collect data from the physical world.', 'green'),
           ('Network', 'Gateways and wireless links (Wi-Fi, ZigBee, LoRa, cellular) carry it.', 'blue'),
           ('Application', 'Services that use it: smart home, smart grid, smart metering.', 'purple')],
          'Five-layer model: perception, transport, processing, application, business.',
          'Which layer is NOT in the 3-layer model: application, perception, business, network?', 'Business')],
}
