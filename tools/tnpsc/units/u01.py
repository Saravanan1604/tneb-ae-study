"""Unit 1 – Electrical Circuits: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re

ITEMS = [
 ("e1", "Circuit elements: resistance, sources, series and parallel", "Circuit elements",
  ["Ohm's law", "Power", "Energy & charge", "Resistance of a wire", "Temperature coefficient", "Ideal source connections & linear elements",
   "Cells in series and parallel", "Series / parallel resistance", "Voltage divider", "Current divider", "Nullator, norator & nullor"],
  r"ohm'?s law|resistivity|temperature coefficient|conductance|voltage divider|current divider|in series and parallel|\bcells?\b"),
 ("e2", "Inductor and capacitor", "Circuit elements",
  ["Capacitor", "Parallel-plate capacitor", "Capacitors series / parallel", "Inductor", "Inductors series / parallel", "Charging energy & charge sharing"],
  r"capacit|inductor|inductance|farad|henry"),
 ("k1", "Kirchhoff's laws, mesh and nodal analysis", "Kirchoff's Laws – Mesh and Nodal Analysis",
  ["KCL and KVL", "Network topology", "Supernode, supermesh & network types", "Network graph matrices"],
  r"kirchhoff|\bkcl\b|\bkvl\b|\bmesh|nodal|node|super.?node|super.?mesh|\btree\b|twig|\blinks?\b|incidence|cut.?set|tie.?set|\bloops?\b"),
 ("k2", "Network theorems: Thevenin, Norton, superposition, maximum power", "Network Theorems and Applications for DC and AC circuits: Thevenin's, Norton's, Superposition, Maximum Power Transfer",
  ["Thevenin & Norton", "Maximum power transfer", "Maximum power to a resistive load", "Superposition & reciprocity", "Source conversion",
   "Millman's theorem & neutral shift", "Tellegen's theorem", "Compensation theorem", "Substitution theorem"],
  r"th[eé]venin|norton|superposition|maximum power|reciprocity theorem|millman|tellegen|compensation theorem|substitution theorem|source (transformation|conversion)|bilateral|unilateral"),
 ("k3", "Star–delta transformation", "Star-delta transformation",
  ["Star ↔ Delta"], r"star.?(to.?)?delta|delta.?(to.?)?star|(star|delta) equivalent|equivalent (star|delta)|resistors? .{0,30}in (star|delta)|\bwye\b|\bt.?to.?π|π.?to.?t"),
 ("a1", "AC basics: RMS, average, form and peak factor", "Sinusoidal Steady State Analysis",
  ["Frequency", "RMS & average (sine)", "Form & peak factor", "RMS of any waveform", "Phase difference from sin and cos forms"],
  r"\brms\b|r\.m\.s|average value|average of|form factor|peak factor|crest factor|effective value"),
 ("a2", "Sinusoidal steady state of RL, RC and RLC circuits", "Sinusoidal Steady State Analysis of RL–RC–RLC Circuits",
  ["Reactance", "Impedance", "Admittance", "Pure elements", "Series RL, RC, RLC — phasor triangles", "Parallel RL, RC, RLC — current triangles",
   "Locus diagrams", "RC filters, integrator & differentiator", "Three-voltmeter / three-ammeter method", "Constant-resistance network & lossy Q"],
  r"pure (inductor|capacitor|resistor|inductive|capacitive)|impedance|reactance|admittance|susceptance|phasor|\blags?\b|\bleads?\b|locus"),
 ("a3", "Real and reactive power, power factor", "real and reactive power – power factor",
  ["AC power", "Power factor correction", "AC power with peak values & harmonics"],
  r"power factor|reactive power|apparent power|active power|real power|average power|\bk?var\b|\bk?va\b|power triangle|\bpf\b"),
 ("a4", "Resonant circuits: series and parallel, Q and bandwidth", "Resonant Circuits",
  ["Series resonance", "Q factor & bandwidth", "Parallel resonance (tank)"],
  r"resonan|q.?factor|quality factor|bandwidth|half.?power|selectivity|tank circuit"),
 ("t1", "Natural, forced and complete response; RL and RC transients", "Natural and Forced Response – Transient Response of RL–RC Circuits",
  ["RC circuit", "RL circuit", "Elements at t = 0⁺ and t → ∞", "Transient-free switching of an AC source", "Natural (source-free) response",
   "Forced (steady-state) response", "Complete response (1st order)", "Zero-input vs zero-state", "Initial conditions", "Sinusoidal steady state via Laplace"],
  r"time constant|transient|switch (is )?(closed|opened|moved)|initial (current|voltage|condition)|natural response|forced response|step response|t\s*=\s*0|\dτ|\d τ|charging from|discharg"),
 ("t2", "RLC transients: overdamped, critical and underdamped", "Transient Response of RLC Circuits",
  ["Series RLC transient", "Series RLC — characteristic roots", "Parallel RLC — characteristic roots", "Underdamped response", "Critically damped response"],
  r"damp|characteristic (equation|roots)|rlc.{0,60}response|l\s*=\s*[\d.]+\s*h,\s*c\s*="),
 ("n1", "Two-port networks: Z, Y, h and ABCD parameters", "Two-port networks",
  ["ABCD (transmission)", "Driving-point & transfer functions", "Reciprocity & symmetry", "Thevenin & Norton ↗ from DC Circuits & Network Theorems",
   "Y parameters (short circuit)", "Z parameters (open circuit)", "h parameters (hybrid)", "h-parameter names", "Two-port conversion shortcuts",
   "Two-port of a series impedance Z", "T-network Z-parameters", "Inverse transmission (A′B′C′D′) & inverse hybrid (g)", "Thevenin from ABCD"],
  r"two.?port|[zyhg].?parameter|abcd|transmission parameter|hybrid parameter|driving.?point|z11|y11|h11|z12|y12|h12|z21|y21"),
 ("p1", "Three-phase circuits: star and delta, balanced and unbalanced", "Three Phase Circuits",
  ["Star (Y)", "Delta (Δ)", "Phase sequence operator", "Triplen harmonics in 3-phase", "Millman's theorem & neutral shift ↗ from DC Circuits & Network Theorems"],
  r"three.?phase|3.?phase|3.?φ|line voltage|phase voltage|line current|phase current|neutral|phase sequence|balanced"),
 ("p2", "Three-phase power and the two-wattmeter method", "Three Phase Circuits – real and reactive power – power factor",
  ["Three-phase power", "Two-wattmeter method", "Two-wattmeter method ↗ from AC Circuits"],
  r"two.?wattmeter|wattmeter|(delta|star) power|(three|3).?phase (real |active |total )?power"),
]
SB_FIRST = True
KW_ORDER = ["n1", "t2", "t1", "p2", "p1", "k3", "a4", "k2", "a3", "k1", "a1", "a2", "e2", "e1"]
DEFAULT = {"339": "e1", "365": "e2", "380": "a2", "409": "t1", "417": "p1", "429": "n1"}
ORDER = ["e", "k", "a", "t", "n", "p"]
PART = {"e": "Circuit elements", "k": "DC analysis and network theorems", "a": "AC circuits, power and resonance",
        "t": "Natural, forced and transient response", "n": "Two-port networks", "p": "Three-phase circuits"}

# coupled coils and the dot convention are Unit 2's syllabus (Coupled Circuits)
MOVE_OUT = dict(re=re.compile(r"coupled coil|coupling|mutual(ly)?.?induct|dot (convention|rule)|reflected impedance", re.I), ids=set(), keep=set())
# reading notes outside the TNPSC syllabus
SKIP_READ = re.compile(r"nullator|LC network synthesis|foster|cauer", re.I)
# reading notes (pictures, sums, why/mistake lines) that the keywords put in the wrong item
PLACE = [(r"^FLOWCHART · Which network theorem", "k2"), (r"^FLOWCHART · Solving any circuit", "k1"), (r"^Ideal sources and linear elements", "e1"),
         (r"^RMS and average of common waveforms", "a1"), (r"^(Series and parallel R, L, C: phasor|Lagging and leading phasors|Series RLC phasor diagram|Impedance triangle)", "a2"),
         (r"^Cells in series and parallel|^Sum 6\. Cells", "e1"), (r"^Series vs parallel resonance", "a4"), (r"^Sum 10\. Parallel R = 4", "a2"),
         (r"^A parallel capacitor reduces", "a3"), (r"^balanced load → neutral", "p1"), (r"^R ↓ \(series RLC\) → Q", "a4"),
         (r"^same impedances: delta → star", "p2"), (r"^Sum 13\. V = 230∠0° V, I = 10∠−30°", "a3"), (r"^Sum 2\. R = 10 kΩ, C = 100 µF|^Sum 3\. L = 2 H, R = 4 Ω", "t1"),
         (r"^Sum 5\. Q factor of series", "a4"), (r"^Lagging / leading", "a2"), (r"^Sum 6\. A 1 A \(rms\) current source", "a2"), (r"^Sum 3\. 415 V, 20 A, pf 0\.8 three-phase", "p2")]
