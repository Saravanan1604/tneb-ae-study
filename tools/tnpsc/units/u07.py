"""Unit 7 – Analog and Digital Electronics: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re

ITEMS = [
 ("d1", "PN junction, Zener and photo diodes", "Semiconductor Devices – PN junctions – Zener, Photo diodes",
  ["Diode equation", "Dynamic resistance", "Semiconductor device facts", "Special diodes", "Diode reverse recovery", "Diode circuit analysis", "Clipper series resistor"],
  r"p.?n junction|depletion|diode|zener|photo|\bled\b|varactor|tunnel|schottky|semiconductor|doping|dopant|donor|acceptor|intrinsic|extrinsic|fermi|clipper|clamper|avalanche|barrier potential"),
 ("d2", "Rectifiers, filters, voltage regulators and multipliers", "Rectifier circuits – Voltage regulators – Multipliers",
  ["Half-wave rectifier", "Full-wave centre-tap", "Bridge rectifier", "Ripple factor", "Capacitor filter", "Capacitor-filter output & battery charging",
   "Zener regulator", "Zener regulator design limits", "Voltage multipliers", "Precision rectifier ↗ from Analog Electronics — Diodes & Rectifiers"],
  r"rectifi|ripple|capacitor filter|filter capacitor|regulat|multiplier|doubler|tripler|\bpiv\b|peak inverse|transformer utili"),
 ("b1", "BJT and FET: characteristics and biasing", "Transistors – FET – Biasing",
  ["BJT biasing (voltage divider)", "BJT currents", "α and β", "Stability factor", "JFET", "MOSFET (saturation)", "MOSFET current (µCox form)",
   "BJT impedance reflection & regions", "Transistor vs vacuum tube", "MOS capacitor"],
  r"transistor|\bbjt|β|\bbeta|α|\balpha|\bfet\b|mosfet|jfet|pinch|bias|stability factor|q.?point|operating point|thermal runaway|cut.?off|saturation region|active region|enhancement|depletion mode"),
 ("b2", "Small-signal and multistage amplifiers, frequency response", "Small signal amplifiers – Frequency response – Multi stage amplifiers",
  ["BJT small signal", "Configurations", "Configuration roles", "MOSFET amplifier configurations", "Cascode amplifier", "Current mirror & Widlar source",
   "Multistage amplifier", "Coupling methods", "Frequency-response shortcuts", "Gain in dB", "Tuned amplifier", "Miller theorem"],
  r"small.?signal|h.?parameter|\bh[iofr]e\b|common.?(emitter|base|collector|source|drain|gate)|emitter follower|source follower|cascode|cascade|multi.?stage|coupl|bandwidth|cut.?off frequenc|\bdb\b|decibel|miller|current mirror|darlington|tuned amplifier|voltage gain|configuration|phase shift (of|between)"),
 ("b3", "Large-signal and push-pull power amplifiers", "Large signal and Push-pull amplifiers",
  ["Power amplifier efficiency", "Class-B push-pull power"],
  r"class.?(a|b|ab|c|d)\b|push.?pull|power amplifier|cross.?over distortion|complementary symmetry|conversion efficiency"),
 ("b4", "Feedback amplifiers and oscillators", "Feedback amplifiers – Oscillators",
  ["Negative feedback", "Feedback topologies", "Feedback amplifier types (two-port names)", "Feedback bandwidth", "Barkhausen criterion", "RC phase shift oscillator",
   "Wien bridge oscillator", "Colpitts", "Hartley", "Closed-loop output impedance & LC feedback"],
  r"feedback|oscillat|barkhausen|wien|colpitts|hartley|phase.?shift oscillator|rc phase|crystal|clapp|loop gain"),
 ("o1", "Op-amps and applications, precision rectifiers", "Op-amps and applications – Precision rectifiers",
  ["Ideal op-amp", "Op-amp amplifiers", "Summing & difference", "Integrator & differentiator", "CMRR & slew rate", "Instrumentation amplifier",
   "Inverting amplifier with finite gain", "Op-amp DC errors", "Common-mode output & special op-amp circuits", "Sallen–Key 2nd-order active filter",
   "Precision rectifier", "Precision rectifier (super diode)"],
  r"op.?amp|operational amplifier|cmrr|common.?mode rejection|slew|virtual (short|ground)|inverting|integrator|differentiator|summing|instrumentation amp|precision rectifier|super diode|active filter|offset|ic 741|741"),
 ("o2", "Multivibrators, Schmitt trigger, VCO and 555 timer", "Multivibrators – VCO – Timer – Schmitt triggers",
  ["Schmitt trigger & relaxation oscillator", "Schmitt trigger thresholds", "Astable multivibrator (BJT)", "Monostable & bistable", "555 timer", "555 applications",
   "VCO (e.g. 566)", "PLL (565)"],
  r"multivibrator|astable|monostable|bistable|schmitt|\b555\b|timer|\bvco\b|voltage.?controlled oscillator|\bpll\b|phase.?locked|566|565|hysteresis|one.?shot"),
 ("g1", "Logic families: DTL, TTL, ECL, MOS, CMOS", "Logic families (DTL, TTL, ECL, MOS, CMOS)",
  ["Logic family parameters", "Logic families & programmable logic", "CMOS dynamic power", "NMOS (resistive pull-up) logic", "Gate-level hardware"],
  r"\bttl\b|\becl\b|cmos|\bdtl\b|\brtl\b|logic famil|fan.?out|fan.?in|noise margin|propagation delay|totem|open.?collector|tri.?state|nmos|pmos|figure of merit|speed.?power"),
 ("g2", "Logic gates, Boolean algebra and simplification", "Logic gates – Simplification",
  ["Boolean laws", "De Morgan's theorems", "Universal gates", "Number conversion", "Complements", "Minterms, maxterms & prime implicants", "Consensus theorem",
   "Codes, shifts & ADC speed"],
  r"boolean|de.?morgan|\bnand\b|\bnor\b|\bxor\b|ex.?or|xnor|k.?map|karnaugh|minterm|maxterm|\bsop\b|\bpos\b|binary|octal|hexa|\bbcd\b|gray|excess.?3|complement|logic gate|universal gate|simplif"),
 ("g3", "Combinational circuits: adders, MUX, DEMUX, decoders", "Combinational circuits – MUX and DEMUX",
  ["Half adder", "Full adder", "MUX / DEMUX / decoder", "Combinational design steps"],
  r"adder|subtractor|multiplexer|\bmux\b|demux|de.?multiplexer|decoder|encoder|magnitude comparator|parity|combinational"),
 ("g4", "Sequential circuits: latches, flip-flops, counters, registers", "Sequential circuits – latch – Flip-flops – Counters – Registers",
  ["Flip-flop equations", "Flip-flop conversion & switch logic", "Counters", "Ripple counter speed", "Ripple counter speed & DAC resolution", "Sequence detector (FSM)",
   "Sequential design steps", "Shift registers"],
  r"flip.?flop|latch|counter|register|race.?around|master.?slave|\bj.?k\b|toggle|mod.?\d|ripple counter|synchronous|asynchronous|state diagram|sequence detector|sequential|clock"),
 ("g5", "Memories: ROM, PLA, FPGA", "Memories (ROM, PLA, FPGA)",
  ["Memories", "PLDs"],
  r"memory|memories|\brom\b|\bram\b|eprom|eeprom|\bprom\b|\bpla\b|\bpal\b|fpga|cpld|flash memory|sram|dram|programmable logic"),
]
SB_FIRST = True
KW_ORDER = ["g5", "g1", "g4", "g3", "g2", "o2", "o1", "b4", "b3", "b2", "b1", "d2", "d1"]
DEFAULT = {"849": "d1", "867": "b1", "888": "o1", "906": "o2", "913": "g2", "935": "g5"}
ORDER = ["d", "b", "o", "g"]
PART = {"d": "Diodes and power supplies", "b": "Transistors and amplifiers", "o": "Op-amps and waveform circuits", "g": "Digital electronics"}

# A/D and D/A converters are Unit 3's syllabus (Measurements: A/D and D/A Converters)
ADC = re.compile(r"\bdac\b|\badc\b|\bd/a\b|\ba/d\b|analog.?to.?digital|digital.?to.?analog|successive.?approx|dual.?slope|flash (type )?adc|r.?2r|weighted resistor", re.I)
# PLC and LED/LCD displays are Unit 3's syllabus too
MOVE_OUT = dict(re=ADC, ids={"u913.A55", "u913.A56", "u913.A57"}, keep=set())
# questions whose sub-topic label puts them in the wrong item
PIN = {"u913.A33": "g5", "u913.A34": "g5", "u913.A39": "o2", "u867.A21": "b2", "u888.B25": "o2"}
# reading notes the keywords misplace
PLACE = [(r"^Diode and Zener V.I characteristic", "d1"), (r"^Diode with an R.L load|^Zener \+ emitter-follower", "d2"), (r"^Sallen.Key filter", "o1"),
         (r"^Logic gates: symbols", "g2"), (r"^Sum 2\. Two identical stages", "b2")]
