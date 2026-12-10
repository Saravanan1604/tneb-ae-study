"""Unit 6 – Power Systems: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them, and which questions move to Unit 10 (renewables)."""
import re

ITEMS = [
 ("p1", "Single line diagram and per-unit quantities", "Single Line Diagram – Per Unit Quantities",
  ["Base quantities", "Change of base"], r"per.?unit|\bp\.?\s?u\b|single.?line|base (mva|kva|kv|impedance|voltage)"),
 ("p2", "Hydro, thermal and nuclear stations, pumped storage, co-generation", "Power Generation: Hydro, Thermal and Nuclear Stations – Pumped storage – Co-generation",
  ["Hydro power", "Thermal plant", "Thermal plant — coal & ash path", "Neutron lifetimes", "Mass–energy ↗ from Physics", "Pumped-storage plant",
   "Cogeneration (CHP)", "Nuclear fission energy", "Thermal plant — heat-recovery parts", "Black start & islanding"],
  r"pumped.?storage|economi[sz]er|boiler|super.?heater|air pre.?heater|condenser|cooling tower|nuclear|reactor core|moderator|control rod|uranium|fission|hydro.?(electric|power)|penstock|surge tank|pelton|francis|kaplan|co.?generation|calorific|coal"),
 ("p3", "Economic and operating factors, tariff, economic dispatch", "Economic and operating factors",
  ["Load factor", "Plant capacity factor", "Economic dispatch", "Transmission loss (B-coefficients)", "Coordination equation (with losses)", "Demand factor",
   "Diversity factor", "Tariff", "Operating factors", "Demand & diversity", "Cost of generation", "Depreciation", "Load duration curve"],
  r"load factor|diversity factor|demand factor|tariff|capacity factor|utili[sz]ation factor|economic (load )?dispatch|incremental (fuel )?cost|load (duration )?curve|maximum demand"),
 ("t1", "Transmission line parameters and performance", "Transmission lines",
  ["Inductance per phase", "Capacitance per phase", "Short line", "Long line", "ABCD (transmission) ↗ from Two-Port Networks", "Ferranti effect",
   "Ferranti, bundle GMR & sag safety", "Surge impedance & SIL", "Corona", "Power circle diagram (receiving end)", "Effect of reactance on Pmax",
   "Effect of transmission voltage (same P, pf, line)", "Reactive flow & power with resistance", "Power transfer ↗ from Transmission Line Parameters & Performance",
   "Short line ↗ from Transmission Line Parameters & Performance", "Surge impedance & SIL ↗ from Transmission Line Parameters & Performance"],
  r"ferranti|corona|surge impedance|bundl|transpos|skin effect|proximity effect|\bgmd\b|\bgmr\b|nominal.?(t|π|pi)\b|abcd|inductance of (a |the )?(transmission )?line"),
 ("t2", "Mechanical design: sag, insulators, vibration", "Mechanical Design: Sag, Insulators",
  ["Sag", "Stringing chart", "Overhead insulators", "String efficiency", "Conductor vibration dampers"],
  r"\bsag\b|insulator|string efficiency|guard ring|grading ring|damper|stringing|\btower"),
 ("t3", "Underground cables and AC/DC distribution", "Cables – AC and DC Distribution",
  ["Cable capacitance", "Dielectric loss & cable power factor", "Distribution systems", "Distributors, drop & voltage classes", "EHV cables & conductor data",
   "Insulation resistance", "Three-core cable capacitance", "DC distributor voltage drop", "AC distribution"],
  r"cable|sheath|dielectric stress|distributor|ring main|radial (system|feeder)|3.?wire|2.?wire"),
 ("t4", "HVDC transmission", "HVDC",
  ["HVDC converter & break-even distance", "HVDC converter & break-even distance ↗ from Transmission Line Parameters & Performance"],
  r"hvdc|graetz|monopolar|bipolar|homopolar|break.?even distance"),
 ("a1", "Y-bus, Z-bus and load flow", "ZBus and YBus – Load flow",
  ["Bus types", "Ybus formation", "Load flow methods", "Jacobian size, Kron reduction & tap changers", "DC load flow", "Phase-shifting transformer in Ybus",
   "Reactive flow & Ybus counting", "Zbus basics", "Zbus building — type 1", "Zbus building — type 2", "Zbus building — type 3", "Zbus building — type 4"],
  r"y.?bus|z.?bus|bus admittance|bus impedance|load flow|power flow (study|analysis|problem)|gauss|newton.?raphson|jacobian|slack bus|swing bus|\bpv bus|\bpq bus|load bus|acceleration factor"),
 ("a2", "Shunt and series compensation, voltage and frequency control", "Shunt and Series Compensation – Voltage and Frequency Control",
  ["Voltage control methods", "Load frequency control", "Load frequency control ↗ from Load Flow & Stability", "Excitation system & AVR",
   "Power factor correction ↗ from AC Circuits", "Shunt compensation", "Series compensation", "Voltage–reactive power relation", "FACTS devices",
   "FACTS family & bundling ↗ from Transmission Line Parameters & Performance", "Area control error (two-area LFC)", "Voltage control methods ↗ from Transmission Line Parameters & Performance"],
  r"compensat|statcom|\bsvc\b|facts|tcsc|upfc|sssc|tap.?chang|load frequency|speed regulation|droop|governor|\bavr\b|series capacitor|shunt (reactor|capacitor)"),
 ("a3", "Symmetrical and unsymmetrical faults", "Symmetrical and Unsymmetrical Faults",
  ["3-phase fault", "Symmetrical fault", "Symmetrical components", "LG fault", "LL fault", "LLG fault", "Fault calculation using Z-bus", "Doubling effect / DC offset",
   "Neutral grounding", "Sequence impedances of a transposed line", "Zero-sequence path of transformers", "Fault-current equalities & sub-transient emf", "Fault using Zbus"],
  r"symmetrical component|sequence (current|component|impedance|network)|zero.?sequence|positive.?sequence|negative.?sequence|unsymmetrical|line.?to.?(line|ground)|\b(lg|ll|llg)\b|three.?phase fault|neutral ground|fault (mva|level)"),
 ("a4", "Transient and steady-state stability, equal area criterion", "Transient and Steady-State Stability – Equal Area Criterion",
  ["Swing equation", "Swing equation in degrees", "Equal area criterion", "Critical clearing angle (Pe = 0 during fault)", "Stability improvement",
   "Equivalent inertia of two machine groups", "Rotor oscillation frequency (small disturbance)"],
  r"stabilit|swing equation|equal area|clearing (time|angle)|inertia constant|synchronism|kinetic energy stored"),
 ("a5", "Power system transients: travelling waves and lightning", "Power System Transients",
  ["Wave velocity", "Travelling waves at line ends ↗ from Protection & Switchgear", "Travelling waves at line ends", "Travelling-wave velocity", "Travelling waves",
   "Lightning protection", "Switching surges & insulator safety factor", "Distortionless line", "Wave meeting L or C"],
  r"travel+ing wave|incident (wave|voltage)|reflect|lightning|arrester|ground wire|earth wire|switching (surge|over.?voltage)"),
 ("r1", "Circuit breakers and fuses", "Protection: Circuit Breakers",
  ["Breaker ratings", "Circuit breaker media", "Current chopping", "Restriking voltage", "Arc interruption theories", "Capacitive switching & chopping definition",
   "Isolator vs circuit breaker", "MCB tripping curves", "RCCB / ELCB (earth-leakage protection)", "Fusing current (Preece) & relay speed", "Fault statistics"],
  r"circuit breaker|\barc\b|arc (interrupt|extinct|quench)|restriking|recovery voltage|rrrv|chopping|sf6|vacuum|air.?blast|minimum oil|bulk oil|\bfuse|fusing|isolator|\bmcb\b|elcb|rccb|breaking capacity|making capacity"),
 ("r2", "Relays: overcurrent, distance, differential, carrier", "Relays (overcurrent, distance, differential, carrier)",
  ["Plug setting multiplier", "Relay operating time", "Relay pickup (plug setting)", "IDMT curve types (IEC)", "Relay grading (time discrimination)", "Fault clearing time",
   "Relay torque by construction", "Directional relay", "Directional relay ↗ from Protection & Switchgear", "Impedance seen by a distance relay",
   "Distance relay trip conditions", "Percentage (biased) differential", "CTs for Δ/Y transformer differential", "CT burden & safety", "Universal relay torque equation",
   "Distance relays", "Differential protection", "Relay types (more)", "Relay characteristics in the admittance plane", "Zero-sequence trap in differential CTs",
   "Carrier (pilot) protection"],
  r"relay|auto.?reclos|simultaneous tripping|plug setting|\bpsm\b|\btms\b|idmt|carrier|pilot wire|translay|merz|differential protection"),
 ("r3", "Equipment protection: transformer, generator, motor, busbar, line", "Equipment protection (transformer, generator, motor, busbar, line)",
  ["Transformer protection", "Generator protection", "Motor protection", "Busbar protection", "Earthing"],
  r"buchholz|anticipate|reverse.?power|over.?flux|negative.?sequence relay|(transformer|generator|alternator|motor|bus.?bar|feeder|line|cable|capacitor bank) protection|fault bus|frame leakage|restricted earth|magneti[sz]ing inrush|what senses what|earthing"),
 ("e1", "Deregulation, energy conservation and energy audit", "Deregulation – Energy conservation and energy auditing",
  ["Deregulation, smart grid & DSM", "Deregulation", "Energy conservation & audit", "Electricity Act 2003", "Load despatch centres (NLDC, RLDC, SLDC)", "AT&C losses"],
  r"deregulat|unbundl|energy audit|energy conservation|open access|meter service|energy quality|electricity act|load despatch|\bat&c"),
]
# keyword check order (more specific first); items are still shown in ITEMS order
SB_FIRST = True
KW_ORDER = ["r3", "r1", "r2", "t4", "p2", "e1", "a3", "a4", "a1", "a2", "t2", "t3", "t1", "a5", "p1", "p3"]
DEFAULT = {"580": "p2", "601": "p3", "627": "t1", "657": "t4", "663": "t3", "678": "a3", "696": "a4", "714": "a2", "723": "r2", "759": "r3"}
TOPICS = ["580", "601", "627", "657", "663", "678", "696", "714", "723", "759"]   # 1055 (utilisation) is not in the TNPSC syllabus
ORDER = ["p", "t", "a", "r", "e"]
PART = {"p": "Generation and economics", "t": "Transmission and distribution", "a": "System analysis and control", "r": "Protection and switchgear", "e": "Power markets and energy audit"}

# renewables, smart grid, V2G, batteries and EVs are Unit 10's syllabus
RENEW = re.compile(r"renewable|\bwinds?\b|windmill|wind-|solar|photovolt|\bpv\b|mppt|fuel cell|energy storage|ragone|super.?capacitor|small hydro|induction generator controller|"
                   r"electric (&|and) hybrid|hybrid vehicle|electric vehicle|batter|smart grid|v2g|vehicle.?to.?grid|\bg2v|tidal|geothermal|biomass|biogas", re.I)
MOVE_OUT = dict(re=RENEW, ids={"u580.B4", "u580.A51", "u580.A52"}, keep={"u580.A50", "u580.A53", "u580.A54"})   # keep: deregulation questions filed under "smart grid & DSM"
# questions whose wording does not say where they belong
PIN = {"u723.A12": "r3", "u723.A20": "r3", "u723.A21": "r3", "u696.B28": "a4", "u723.A22": "r3", "u723.A23": "r3", "u580.B2": "p3"}
# reading notes outside the TNPSC syllabus (safety practice, wiring rules, codes)
SKIP_READ = re.compile(r"first aid|fire extinguisher|permit to work|IP protection|wiring systems|CEA safety|^scenario|ACSR conductor code|domestic earthing|reliability indices", re.I)
