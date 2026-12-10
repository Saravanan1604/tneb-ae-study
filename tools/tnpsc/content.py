"""TNPSC AE (EEE, code 400) book: hand-written content.
Sources: TNPSC Notification 14/2026 (syllabus, pattern), the Tamil topic-wise PYQ workbook in Drive
(actual question counts in the last four papers), and the Saral Talks interview research (9 Dec 2026)."""

# unit id, name, official questions, actual range in Oct 2024 / Aug 2025 / Mar 2026 / Aug 2026 papers (workbook tags),
# study-site topic ids, colour, syllabus (notification 14/2026), how to approach
UNITS = [
 dict(n=1, name="Electrical Circuits", q=25, act=[19, 26, 27, 23], topics=["339", "365", "380", "409", "417", "429"], col="#2563eb",
  syl="Circuit elements – Kirchoff's Laws – Mesh and Nodal Analysis – Network Theorems and Applications for DC and AC circuits: Thevenin's, Norton's, Superposition, Maximum Power Transfer – Sinusoidal Steady State Analysis of RL–RC–RLC Circuits – Resonant Circuits – Natural and Forced Response – Transient Response of RL–RC–RLC Circuits – Two-port networks – Three Phase Circuits – Star-delta transformation – real and reactive power – power factor.",
  how=["Start here: every other unit (machines, power, measurements) uses these tools.",
       "Order: Ohm/KCL/KVL → mesh & nodal → source transformation → theorems → AC phasors → power & power factor → resonance → transients → three-phase → two-port.",
       "Write DC and AC with one sign convention. Keep peak vs RMS and line vs phase values separate – most wrong options come from mixing them.",
       "Transients: learn the one formula x(t) = x(∞) + [x(0⁺) − x(∞)] e^(−t/τ) and use it for every RL/RC question.",
       "Most questions are short numericals: solve 10 a day from the past questions below. Practise doing the arithmetic on rough paper: the CBT gives a rough sheet, and the notification does not mention a calculator."]),
 dict(n=2, name="Electric and Magnetic Fields", q=20, act=[22, 22, 20, 22], topics=["440", "468"], col="#7c3aed",
  syl="Coulomb's Law – Electric Field Intensity – Electric Flux Density – Gauss's Law – Divergence – Electric Field and Potential due to Point, Line, Plane and Spherical Charge Distributions – Effect of Dielectric Medium – Capacitance of Simple Configurations – Magnetic Circuits – Magneto motive force – Reluctance – Faraday's laws – Lenz's law – Biot-Savart's law – Ampere's law – Fleming's Left and Right Hand Rule – Lorentz force – Inductance – Self and Mutual Inductance – Dot Convention – Coupled Circuits.",
  how=["Asked 20–22 times in every recent paper, but only one interviewed topper named it as a priority – an easy place to gain over others.",
       "Make one table: point / line / plane / sphere charge → E and V. Most questions are direct use of that table.",
       "If there is symmetry, use Gauss's law first. For coupled coils, check the dots before choosing +M or −M.",
       "Magnetic circuits work like DC circuits: MMF ↔ voltage, flux ↔ current, reluctance ↔ resistance.",
       "Units and constants (ε₀, μ₀, weber, tesla, henry) are asked directly – one topper missed 'weber' and lost a mark."]),
 dict(n=3, name="Measurements and Instrumentation", q=20, act=[22, 20, 21, 16], topics=["807", "838"], col="#0891b2",
  syl="Units and Standards – Static and Dynamic Characteristics – Types of Errors – Error Analysis – Measurement of Current, Voltage, Power, Power factor and Energy – Indicating instruments – Measurement of Resistance, Inductance, Capacitance and Frequency – Bridge Measurements – Instrument Transformers – Electronic Measuring Instruments – Multimeters – True RMS meter – Spectrum Analyzer – Power Quality Analyser – Recording Instruments – X-Y Recorder – Magnetic Recorders – Digital Data Recorder – Oscilloscopes – DSO – LED and LCD Display – Transducers (temperature, pressure, flow-rate, displacement, acceleration, noise level) – Data Acquisition Systems – A/D and D/A Converters – Data Transmission Systems – PLC – smart meters.",
  how=["Mostly theory with short numericals – quick marks if revised often.",
       "One line per bridge: what it measures and its balance equation (Wheatstone, Kelvin, Maxwell, Hay, Anderson, Schering, Wien).",
       "Accuracy, precision, resolution and sensitivity are different – learn one example for each.",
       "Know which meter reads RMS vs average, and why a CT secondary must never be opened.",
       "The new syllabus adds DSO, power-quality analyser, PLC, smart meters and data acquisition – read the 'Modern Measurement' topic."]),
 dict(n=4, name="Control Systems", q=15, act=[20, 16, 15, 16], topics=["767", "800"], col="#db2777",
  syl="Mathematical Modelling of Physical Systems – Transfer Function – Block Diagrams and Signal Flow Graphs and their Reduction using Mason's Rule – Time Domain and Frequency Domain Analysis of LTI Systems – Errors for Different Type of Inputs and Stability Criteria for Feedback Systems – Routh-Hurwitz Array – Nyquist Plot and Bode Plot – Root Locus – Gain and Phase Margin – Compensator Design – PI, PD and PID Controllers – State Variable formulation – state transition matrix – Eigen values and Eigen vectors – free and forced responses – controllability and observability.",
  how=["Your GATE preparation covers most of this unit – revise rather than learn new.",
       "Order: first-order and second-order response (ζ, ωn, peak overshoot, settling time) → steady-state error table → Routh → root locus → Bode → Nyquist.",
       "Check the feedback sign before reducing a block diagram.",
       "State-space, PID and controllability are in the Code 400 syllabus – see the 'State Space & Controllers' topic."]),
 dict(n=5, name="Electrical Machines", q=25, act=[26, 29, 30, 34], topics=["475", "497", "526", "550", "572"], col="#ea580c",
  syl="D.C. Machines – Construction, Excitation, Armature Reaction and Commutation – Characteristics and Performance – Generators and Motors – Starting, Speed Control and braking – Testing – Losses and Efficiency. Transformers – Types – Construction and Operation – Testing – Equivalent Circuits – Losses and Efficiency – All day efficiency – Regulation – Parallel Operation – Three Phase Transformers – Auto-transformer. Induction Machines – Rotating Magnetic Field – Torque-Speed Characteristics, No-load and Blocked Rotor tests, Equivalent Circuit – Starting, Speed Control and braking – Single-Phase Induction Motors – Linear Induction Motors – Hysteresis and Reluctance Motors. Synchronous Machines – Operating characteristics – Efficiency and Voltage regulation – Parallel operation – V and inverted V curves – Power factor improvement – PMSM – BLDC – stepper motor.",
  how=["The most asked unit in recent papers: 26 to 34 questions against an official 25. Give it the most time.",
       "Draw the equivalent circuit first; then ask where each loss happens and what goes in the efficiency denominator.",
       "Transformer: E = 4.44 f N φm, maximum efficiency when copper loss = iron loss, all-day efficiency.",
       "Induction motor: Ns = 120f/P, slip, rotor frequency = s·f, torque-slip curve, starting methods.",
       "Special motors (stepper, BLDC, PMSM, hysteresis, reluctance) give easy theory marks – read the 'Single-Phase & Special Machines' topic."]),
 dict(n=6, name="Power Systems", q=30, act=[15, 27, 25, 23], topics=["580", "601", "627", "657", "663", "678", "696", "714", "723", "759", "1055"], col="#16a34a",
  syl="Single Line Diagram – Per Unit Quantities – Power Generation: Hydro, Thermal and Nuclear Stations – Pumped storage – Co-generation – Economic and operating factors – Transmission lines and Cables – HVDC – Mechanical Design: Sag, Insulators – ZBus and YBus – Load flow – Shunt and Series Compensation – Symmetrical and Unsymmetrical Faults – Transient and Steady-State Stability – Equal Area Criterion – Voltage and Frequency Control – Power System Transients – Protection: Circuit Breakers, Relays (overcurrent, distance, differential, carrier), Equipment protection (transformer, generator, motor, busbar, line) – AC and DC Distribution – deregulation – energy conservation and energy auditing.",
  how=["Officially the biggest unit (30). Recent papers asked 15–27, but 8 of 11 interviewed toppers named it as a top priority – and it is the TNEB job itself.",
       "Per-unit first; then line performance (short/medium/long, ABCD); then faults with sequence networks; then stability (equal area).",
       "Protection and switchgear is mostly theory – learn which relay protects what (see the protection diagrams).",
       "Generation: plant types, load factor, diversity factor, tariff – quick numericals.",
       "Energy audit, deregulation and distribution are short theory questions – do not skip them."]),
 dict(n=7, name="Analog and Digital Electronics", q=15, act=[20, 15, 17, 16], topics=["849", "867", "888", "906", "913", "935"], col="#9333ea",
  syl="Semiconductor Devices – PN junctions – Transistors – FET – Zener, Photo diodes – Rectifier circuits – Voltage regulators – Multipliers. Biasing – Small signal amplifiers – Frequency response – Multi stage amplifiers – Large signal and Push-pull amplifiers – Feedback amplifiers – Oscillators – Op-amps and applications – Precision rectifiers – Multivibrators – VCO – Timer. Logic families (DTL, TTL, ECL, MOS, CMOS) – Logic gates – Simplification – Combinational and Sequential circuits – latch – Flip-flops – Counters – Registers – MUX and DEMUX – Schmitt triggers – Memories (ROM, PLA, FPGA).",
  how=["Analog: always find the operating region first (cut-off, active, saturation).",
       "Op-amp: virtual short + no input current solves almost every op-amp question.",
       "Digital: truth table → K-map → circuit. Know flip-flop excitation tables and counter modulus.",
       "Logic family comparison (fan-out, power, speed) is a favourite one-mark theory question."]),
 dict(n=8, name="Power Electronics and Drives", q=15, act=[15, 10, 9, 11], topics=["961", "998"], col="#c2410c",
  syl="Power semiconductor devices – Power Diode, DIAC, SCR, TRIAC, GTO, MOSFET, IGBT – Single and Three Phase AC to DC Converters – uncontrolled and controlled rectifiers – performance parameters – AC to AC converters – SMPS – buck, boost and buck-boost – switching losses – Inverters – Voltage control – PWM – harmonic elimination – UPS – Electrical drives – load torque characteristics – DC drives – Converter/Chopper fed dc motor drives – AC drives – induction motor drives – stator voltage control and V/f control – synchronous motor drives.",
  how=["Write the topology, conduction mode and load type first, then pick the formula.",
       "Learn the average output voltage of each rectifier (1-phase/3-phase, half/full, with and without firing angle).",
       "Buck: Vo = D·Vs; Boost: Vo = Vs/(1−D); Buck-boost: Vo = −D·Vs/(1−D).",
       "Recent papers asked fewer here (9–11), but it overlaps GATE – keep it as quick revision."]),
 dict(n=9, name="Digital Processors and Communication", q=10, act=[19, 11, 9, 15], topics=["941", "953", "1008", "1027", "1042", "1048"], col="#475569",
  syl="Architecture of 8085, 8086 and 8051 – Instruction Sets – Assembly Language Programming – Interfacing: 8255 PPI, 8253 Timer, 8279 Keyboard/Display, 8257 DMA – Embedded processors (ARM and PIC basics). Signals and systems – DFT properties – FFT – FIR and IIR Filters: Butterworth, Chebyshev. Digital Communication: PCM, Adaptive Delta Modulation, FDM and TDM – Network Topologies – 7-layer OSI – IoT concepts.",
  how=["Smallest unit officially (10) but papers asked up to 19 – do not leave it.",
       "Make comparison cards: 8085 vs 8086 vs 8051 (bus width, registers, ports, interrupts).",
       "Peripheral chips: one line each – 8255 (I/O ports), 8253 (timer), 8279 (keyboard/display), 8257 (DMA).",
       "Communication: draw the block diagram of PCM and delta modulation; remember the OSI layers in order."]),
 dict(n=10, name="Renewable Energy Sources and Storage Devices", q=25, act=[19, 23, 25, 23], topics=["607", "614", "621"], col="#ca8a04",
  syl="Renewable Energy – Sources and Features – Solar Radiation Spectrum – Radiation Measurement – Solar Photovoltaic Cell – principle – types – MPPT – Microhydel – Wind Energy – components – turbine types – MPPT – Site Selection – Types of Wind Generators – smart grid – Electric vehicles – V2G and G2V – Fuel Cells – Batteries – types and characteristics – Super Capacitors.",
  how=["25 questions and NOT in GATE – this is the unit that separates TNPSC rankers from GATE-only preparation.",
       "Mostly theory and short facts: solar radiation instruments (pyranometer, pyrheliometer), PV cell types and efficiency, fill factor, MPPT.",
       "Wind: P = ½ ρ A v³ (power ∝ v³), Betz limit 59.3 %, HAWT vs VAWT, generator types.",
       "kW is power, kWh is energy – a common trap. Battery: capacity in Ah, energy = V × Ah.",
       "EV, V2G/G2V, smart grid, fuel cells and supercapacitors are new topics – read them twice."]),
]

PAPER1 = dict(
 tamil=[("Grammar", 25), ("Vocabulary", 15), ("Writing skills", 15), ("Technical terms", 10), ("Reading comprehension", 15), ("Simple translation", 5), ("Literature, scholars and Tamil service", 15)],
 gs=[("General Science", 5), ("Geography of India", 5), ("History, Culture of India and Indian National Movement", 10), ("Indian Polity", 15), ("Indian Economy and Development Administration in Tamil Nadu", 20), ("History, Culture, Heritage and Socio-Political Movements in Tamil Nadu", 20)],
 apt=[("Aptitude", 15), ("Reasoning", 10)],
)

# 11 candidates with complete transcripts (Saral Talks, reviewed 9 Dec 2026). Ranks, marks and names are interview claims.
TOPPERS = [
 ("01", "Dharmapuri candidate", "Not verified", "2018 graduate, repeat attempt, self-study 2–3 h a day", "First attempt failed from too little practice; second time: PYQs + MCQs, theory and numericals together, aptitude video series"),
 ("02", "Praveen", "103", "Working (Pollution Control Board); ~3 months, last month on leave", "Six electrical units first; college books + ESE objective questions + YCT; 10 days of GS revision; aim 20+ in aptitude"),
 ("03", "Rahul Prasad", "219", "2023 graduate, first technical attempt", "Coaching + self-study; ~8 years of PYQs; formula notes; skip long sums at first; daily maths/reasoning"),
 ("04", "Karthik", "Not verified", "Worked 2 years; ESE background", "Theory first then numericals; short formula notes; school books for GS; technical in the day, GS in the evening"),
 ("05", "D. Supriya", "19", "2015 graduate, 8–9 year gap, ~1 year of technical study", "5 major subjects thoroughly; explained every option; changed-value numericals; 2 h technical + 1 h GS + 25 min aptitude; 10-day revision"),
 ("06", "Naveen (Trichy)", "Not verified", "Studied 2–3 years alongside his job", "Theory + numericals + repeated PYQs; phone away; final 5 days alternate technical and GS"),
 ("07", "Ramesh", "78 (type unclear)", "~8 years; missed in 2019 by 8 marks", "Lesson: too much depth, too little practice. Broad medium depth + PYQs; kept his job during gaps"),
 ("08", "Sivaranjani", "115", "Second AE attempt; bank exams before", "Second time: repeated mocks + PYQs; quick 4–5 min revision after every 1–2 topics; school books for GS"),
 ("09", "Naveen Kumar", "122", "Second AE attempt, mostly self-study", "YouTube channels + school books + R.S. Aggarwal; last 20 days revision only; CBT practice for time pressure"),
 ("10", "Uroosha Parveen", "Not disclosed", "8-year gap, young child, self-study", "Standard books (Wadhwa, Bimbhra, Rashid); 5 aptitude problems a day; bedtime + weekend review; no big new topics in the last week"),
 ("11", "Madurai candidate", "52 (type unclear)", "First TNPSC AE, 1 year full-time", "All 10 units; notes + repeated revision + timed MCQs; earlier failure: incomplete syllabus"),
]
THEMES = [("Practised past questions and MCQs", 11), ("Revised again and again", 10), ("Followed the syllabus and its weightage", 9),
          ("Practised aptitude regularly", 8), ("Kept short notes / formula sheets", 7), ("Practised exam timing (CBT/OMR)", 7),
          ("Used school books for GS and aptitude", 6), ("Took a coaching course", 5)]
MISTAKES = ["Too much depth on a few topics and too little practice (Ramesh missed by 8 marks)",
            "Leaving part of the syllabus untouched (Madurai candidate's first attempt)",
            "Not enough timed tests and numericals (Sivaranjani's first attempt)",
            "Sacrificing sleep or quitting a job – two toppers did it, both said not to copy them"]
HELP = [("Official", "tnpsc.gov.in – notification, syllabus, question papers, answer keys"),
        ("Books (named by toppers)", "C.L. Wadhwa (Power Systems), P.S. Bimbhra (Machines), M.H. Rashid (Power Electronics), YCT AE objective question bank, R.S. Aggarwal (aptitude), M. Laxmikanth (polity, selectively), TN school books 6–12 (GS)"),
        ("YouTube (named by toppers)", "Neso Academy, GATE Matrix, Karpom Tamizha, Tamil Engineering, RK Electrical, Saral Talks (topper interviews)"),
        ("Courses (named, not checked)", "Sparks Academy (AE Electrical course), Pyramid IAS Academy. Watch a sample class and check syllabus cover, recordings, doubt support and refund before paying"),
        ("Your own tools", "TNEB AE Study Site (this book's app), the Tamil topic-wise workbook in Drive, your paid test series, and Claude as a tutor")]

# 12-week syllabus plan from the interview research (20 h a week), started after the December plan on the dashboard
WEEKS = [("1", "Electrical Circuits (all)", "Circuits 12 h"), ("2", "DC machines + transformers", "Machines 12 h"),
         ("3", "Induction + synchronous machines; Fields start", "Machines 6 h + Fields 6 h"), ("4", "Fields finish; Measurements start", "Fields 6 h + Measurements 6 h"),
         ("5", "Measurements finish; Control start", "Measurements 6 h + Control 6 h"), ("6", "Control finish; Power Systems start", "Control 4 h + Power 8 h"),
         ("7", "Power Systems: lines, faults, stability", "Power 12 h"), ("8", "Power protection + Renewable start", "Power 4 h + Renewable 8 h"),
         ("9", "Renewable finish; Analog/Digital start", "Renewable 8 h + Electronics 4 h"), ("10", "Electronics finish; Power Electronics", "Electronics 6 h + PE 6 h"),
         ("11", "Power Electronics finish; Processors + Communication", "PE 4 h + Processors 8 h"), ("12", "Consolidation: weak units, full past papers", "Mixed 12 h")]

# Exam facts – checked in Notification 14/2026 (pages 8-9, 62-69)
EXAM = [
 ("Every question", "Objective (MCQ) with 5 options: A, B, C, D and E = \u201cAnswer not known\u201d"),
 ("Paper II – EEE (Code 400)", "200 questions · 3 hours · 300 marks (1.5 each) · Computer Based Test (CBT), one question on screen at a time, you can skip, mark for review and come back"),
 ("Paper I – Part A Tamil", "100 questions · 150 marks · SSLC standard · only qualifying: 60 marks needed, not added to the total"),
 ("Paper I – Parts B + C", "75 General Studies + 25 Aptitude = 100 questions · 150 marks · OMR sheet · 3 hours for Parts A, B and C together"),
 ("Total that decides rank", "Paper I Parts B + C (150) + Paper II (300) = 450. Minimum to qualify: 135 for SC/ST/MBC/BC, 180 for others"),
 ("Blank answers (OMR, Paper I)", "0.5 mark is deducted for every question left blank – shade E if you do not know. The notification gives no deduction for a wrong answer"),
 ("Rough work (CBT)", "A rough sheet is given and collected back. The notification does not mention calculators – practise arithmetic by hand"),
 ("Time per question", "Paper II: 180 min / 200 = 54 seconds. Aim for 45 s so 30 minutes are left to review"),
]

# Theory vs numerical: measured by Claude on the 600 TNPSC Code 400 questions in this book (09/2025, 04/2026 and the PG-level paper).
# Rule-based count, checked by hand on 40 random questions (about 3 numericals missed) – treat as an estimate, about ±5 %.
THEORY_NOTE = ("About 7 in 10 questions are theory or facts (definitions, which device, which law, units, comparisons) and about 3 in 10 need a short calculation. "
  "Our count: 09/2025 paper 28 % numerical, 04/2026 paper 29 %, PG-level paper 38 %. The toppers' own guess was 80/20. "
  "It changes a lot by unit: Circuits is about half numerical; Measurements, Power Systems, Processors and Renewable are mostly theory. "
  "So: read theory widely and revise it often, and keep numericals short – one formula, one or two steps.")

# Short notes for syllabus items the study-site chapters cover only lightly (found by a syllabus-coverage check, 10 Dec 2026)
GAPS = {
 2: [("Divergence and curl", ["Divergence ∇·A = ∂Ax/∂x + ∂Ay/∂y + ∂Az/∂z: how much a field spreads out of a point. ∇·D = ρv (Gauss's law in point form).", "Curl measures rotation. ∇·(∇×A) = 0 and ∇×(∇f) = 0 for any field – both were asked in TNPSC papers.", "Divergence theorem: ∮ A·dS = ∫ (∇·A) dv. Stokes' theorem: ∮ A·dl = ∫ (∇×A)·dS."])],
 3: [("Flow-rate, noise and other transducers", ["Flow: orifice plate and venturi (differential pressure, flow ∝ √Δp), pitot tube (velocity v = √(2Δp/ρ)), rotameter (variable area), turbine meter (pulses ∝ flow), electromagnetic meter (e = B l v, conductive liquids only), ultrasonic meter.", "Temperature: RTD (resistance rises with temperature, PT100 = 100 Ω at 0 °C), thermistor (NTC – resistance falls), thermocouple (Seebeck emf).", "Displacement: LVDT, potentiometer, capacitive. Acceleration: piezoelectric accelerometer. Pressure: strain gauge, Bourdon tube, bellows. Noise level: microphone + sound level meter, in dB."])],
 4: [("Modelling physical systems", ["Mechanical translation: force F ↔ voltage V (force–voltage analogy): mass M ↔ L, friction B ↔ R, spring K ↔ 1/C.", "Force–current analogy: F ↔ I, M ↔ C, B ↔ 1/R, K ↔ 1/L.", "Rotation: torque T, inertia J, friction B, stiffness K take the place of F, M, B, K."])],
 6: [("Co-generation", ["Co-generation (combined heat and power) uses the same fuel to give electricity and useful heat, e.g. bagasse plants in sugar mills.", "Overall efficiency rises to about 70–80 % compared with about 35 % for a plain thermal station.", "Topping cycle: power first, waste heat used for process. Bottoming cycle: process heat first, waste heat makes power."])],
 7: [("Latch vs flip-flop", ["A latch is level-triggered: the output follows the input while enable is high. A flip-flop is edge-triggered: it changes only at the clock edge.", "SR latch from two NOR gates: S = R = 1 is not allowed. Gated D latch removes this problem."])],
 8: [("Rectifier performance parameters", ["Ripple factor RF = √(FF² − 1); form factor FF = Vrms/Vdc.", "Efficiency (rectification ratio) η = Pdc/Pac. Transformer utilisation factor TUF = Pdc / VA rating of transformer.", "Single-phase half wave (R load): Vdc = Vm/π, RF = 1.21, η = 40.6 %. Full wave: Vdc = 2Vm/π, RF = 0.48, η = 81.2 %.", "Input power factor = (I1/Is) cos φ1 – the distortion factor × displacement factor."])],
 9: [("Assembly language basics (8085)", ["Data transfer: MOV, MVI, LDA, STA, LXI. Arithmetic: ADD, ADI, SUB, INR, DCR. Logical: ANA, ORA, XRA, CMA. Branch: JMP, JZ, JNZ, JC, CALL, RET. Machine control: HLT, NOP.", "Addressing modes: immediate (MVI A, 32H), register (MOV A, B), direct (LDA 2050H), indirect (MOV A, M), implied (CMA).", "Flags in 8085: S, Z, AC, P, CY (5 flags)."]),
     ("OSI seven layers", ["From the bottom: 1 Physical, 2 Data link, 3 Network, 4 Transport, 5 Session, 6 Presentation, 7 Application.", "Memory aid: Please Do Not Throw Sausage Pizza Away.", "Router works at layer 3, switch at layer 2, hub and repeater at layer 1. IP is layer 3, TCP/UDP layer 4."])],
 10: [("Renewable sources and their features", ["Renewable: solar, wind, small hydro, biomass, geothermal, tidal, wave, ocean thermal (OTEC). Non-renewable: coal, oil, gas, nuclear.", "Features: free and clean fuel, low running cost, but intermittent (sun and wind vary), low energy density and high first cost – so storage and grid support are needed.", "In India, MNRE (Ministry of New and Renewable Energy) runs the programmes; small hydro means up to 25 MW."]),
      ("Solar radiation and its measurement", ["Solar constant ≈ 1367 W/m² outside the atmosphere; about 1000 W/m² reaches the ground on a clear day (standard test condition).", "Pyranometer measures global (total) radiation on a flat surface; pyrheliometer measures direct beam radiation; sunshine recorder measures hours of bright sunshine.", "Spectrum: about 7 % ultraviolet, 47 % visible, 46 % infrared."]),
      ("Solar PV cell", ["Works on the photovoltaic effect in a PN junction. Silicon cell open-circuit voltage ≈ 0.5–0.6 V.", "Types: monocrystalline (highest efficiency, ~18–22 %), polycrystalline (~15–17 %), thin film – amorphous Si, CdTe, CIGS (cheaper, lower efficiency).", "Fill factor FF = (Vmp × Imp)/(Voc × Isc). Efficiency = Pmax / (irradiance × area).", "Cells in series raise voltage; in parallel raise current. Bypass diodes protect shaded cells; blocking diode stops reverse current at night.", "Temperature up → Voc falls, Isc rises slightly, power falls.", "MPPT methods: perturb and observe, incremental conductance – the converter keeps the panel at its maximum power point."]),
      ("Microhydel", ["Micro hydel: up to 100 kW; mini: 100 kW–2 MW; small hydro: up to 25 MW (India).", "Power P = ρ g Q H η = 9.81 Q H η kW (Q in m³/s, H in m).", "Turbines: Pelton for high head, Francis for medium head, Kaplan and propeller for low head; cross-flow turbines are common in micro hydel."]),
      ("Wind energy: components and site selection", ["Power in wind P = ½ ρ A v³ – double the speed gives 8 times the power. Betz limit: at most 59.3 % can be extracted.", "Components: rotor blades, hub, nacelle, gearbox, generator, yaw mechanism (turns into the wind), pitch control, brake, tower, anemometer and wind vane.", "Turbine types: horizontal axis (HAWT – most common) and vertical axis (VAWT – Darrieus, Savonius; need no yaw control).", "Generators: squirrel-cage induction (fixed speed), doubly-fed induction generator DFIG (variable speed, most common), permanent-magnet synchronous generator (direct drive, no gearbox).", "Site selection: high average wind speed, open land without obstacles, hill tops and coasts, low turbulence, access roads, near the grid, and firm soil for the foundation."]),
      ("Electric vehicles, V2G and G2V, smart grid", ["EV types: BEV (battery only), HEV (engine + motor, no plug), PHEV (plug-in hybrid), FCEV (fuel cell).", "G2V: grid charges the vehicle. V2G: a parked vehicle sends power back to the grid to support peaks and frequency.", "Smart grid: two-way flow of power and information, smart meters, demand response, self-healing, easy connection of renewables."]),
      ("Fuel cells, batteries and supercapacitors", ["Fuel cell turns chemical energy straight into DC electricity: H₂ + ½O₂ → H₂O. No combustion, so no Carnot limit. Types: PEMFC, alkaline (AFC), phosphoric acid (PAFC), molten carbonate (MCFC), solid oxide (SOFC).", "Batteries: lead-acid (2 V/cell, cheap), Ni-Cd (1.2 V), Ni-MH (1.2 V), Li-ion (3.6–3.7 V, highest energy density). Capacity in Ah; energy Wh = V × Ah.", "C-rate: a 100 Ah battery at 1C gives 100 A for 1 hour; at 0.5C, 50 A for 2 hours. Depth of discharge (DoD) and state of charge (SoC) are opposite views of the same charge.", "Supercapacitor: very high power density and very long cycle life but low energy density – used for short bursts and regenerative braking. Energy E = ½ C V²."])],
}

# TNPSC questions filed under maths/physics topics on the study site, moved to their syllabus unit. None means: asked, but outside the written syllabus.
MOVE = {"154": 2, "222": 6, "275": 3, "296": 10}
MOVE_SB = {"Radiant heat": None, "Power factor & energy": 3}
RENEW_KW = r"solar|photovolt|PV|wind|MPPT|fuel cell|batter|super ?cap|ultracap|electric vehicle|EV|V2G|G2V|smart grid|micro ?hydel|small hydro|renewable|pyranomet|pyrheliomet|MNRE|global warming|tidal|geothermal|biomass|biogas"
