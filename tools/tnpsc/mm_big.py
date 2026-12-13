"""Big picture (அடிப்படை யோசனை) for each map, keyed by exact map title.
Each entry: (idea, always, special). always/special may be ''."""

BIG = {}

def B(title, idea, always='', special=''):
    BIG[title] = (idea, always, special)

B('Solenoid family: B = μ₀nI',
  'Current flux-ஐ உண்டாக்கும், flux energy-ஐ சேமிக்கும், L அந்த திறமையோட அளவு. ஒரு ampere எவ்வளவு flux-ஐ பிடிக்கும் என்பதே L (NΦ = LI).\n'
  'Pipe-ல கனமான தண்ணீர் திடீர்னு வேகம் மாறாது; அதே மாதிரி inductor current திடீர் மாற்றத்தை எதிர்க்கும் (e = L di/dt), ஓடும் current energy-ஐ வச்சிருக்கும் (W = ½LI²).\n'
  'MMF = NI தள்ளும், reluctance S = l/(μ₀μrA) தடுக்கும், flux ஓடும்: இது magnetic circuit-ன் Ohm\'s law, அதனால் L = N²/S.\n'
  'L பெரிதாக: அதிக turns, பெரிய A, குறைந்த l, iron core. Air, copper-க்கு μr ≈ 1; iron-ல் domains field-க்கு வரிசையாக நிற்பதால் μr பெரியது.\nகேள்வியில் μr கொடுத்தால் μ₀ உடன் பெருக்கு, இல்லைன்னா air core (μr = 1).',
  'Φ = BA, NΦ = LI, e = L di/dt, W = ½LI², MMF = NI, S = l/(μ₀μrA), L = N²/S: எந்த inductor-க்கும்.',
  'B = μ₀nI, L = μ₀μrN²A/l: நீண்ட solenoid-க்கு மட்டும்.')

# ---------- Unit 1: Circuits ----------
B('Energy family: W = QV',
  'Tank-ல் தண்ணீர் = charge Q, உயரம் = voltage V. Q அளவு தண்ணீர் V உயரத்திலிருந்து விழுந்தால் வேலை W = QV.\n'
  'Capacitor-ஐ நிரப்பும்போது உயரம் 0-லிருந்து V வரை மெதுவாக ஏறும்; சராசரி உயரம் V/2, அதனால் W = ½CV².\n'
  'ஓடும் வேகம் = current I = Q/t; ஒரு second-க்கு வேலை = power P = VI; நேரத்தால் பெருக்கினால் energy W = Pt.\n'
  'Inductor = நீண்ட கனமான தண்ணீர் pipe: ஓடும் தண்ணீரில் energy W = ½LI², τ = L/R நேரத்தில் வேகம் மாறும்.',
  'W = QV, I = Q/t, P = VI, W = Pt: எந்த circuit-க்கும்.',
  'P = I²R = V²/R: resistor-க்கு மட்டும். ½ factor: C, L நிரப்பும்போது மட்டும் (சராசரி).')

B('Capacitors together and time constant',
  'Capacitor = தண்ணீர் tank; C = அகலம் (ஒரு volt உயரத்துக்கு எவ்வளவு charge பிடிக்கும்).\n'
  'Parallel tanks பக்கம் பக்கம்: அகலம் கூடும், C கூட்டு. Series: ஒரே charge எல்லா tank-லும், C குறையும் (resistor-க்கு நேர் எதிர்).\n'
  'Series-ல் சிறிய C-க்கு அதிக voltage (V₁ = V × C₂/(C₁ + C₂)).\n'
  'R வழியாக நிரப்பினால் வேகம் τ = RC: 1τ-ல் 63.2%, 5τ-ல் முழுசு.',
  'Q = CV, τ = RC, 63.2% / 5τ: எந்த RC circuit-க்கும்.',
  'C₁C₂/(C₁ + C₂): இரண்டு capacitor series-ல் மட்டும்.')

B("Ohm's law family",
  'Voltage தள்ளும், resistance தடுக்கும், current ஓடும்: V = IR. Pipe-ல் pressure, குறுகல், தண்ணீர் ஓட்டம் மாதிரி.\n'
  'Series-ல் ஒரே current, voltage பிரியும் (பெரிய R-க்கு அதிக V). Parallel-ல் ஒரே voltage, current பிரியும் (சிறிய R-க்கு அதிக I).\n'
  'Power = VI; V = IR போட்டால் I²R, V²/R.',
  'P = VI, series R கூட்டு, KVL/KCL: எல்லா circuit-க்கும்.',
  'V = IR, I²R, V²/R: linear resistor-க்கு (temperature மாறாதபோது). R₁R₂/(R₁ + R₂): இரண்டு மட்டும்.')

B('Thevenin family: source with inner pipe',
  'எவ்வளவு பெரிய network-ஆக இருந்தாலும் load பார்ப்பது ஒரு tank (V_th) + ஒரு உள் pipe (R_th) மட்டுமே.\n'
  'V_th = load எடுத்த பிறகு open-circuit voltage; R_th = sources-ஐ அணைத்து (V short, I open) பார்க்கும் resistance.\n'
  'R_L = R_th ஆகும்போது load-க்கு அதிக power, ஆனால் பாதி power உள் pipe-லேயே போகும் (η = 50%).\n'
  'Norton = அதே circuit, current source வடிவில்: I_N = V_th/R_th.',
  'Thevenin, Norton: எந்த linear circuit-க்கும்.',
  'P_max = V_th²/(4R_th), η = 50%: R_L = R_th ஆகும்போது மட்டும்.')

B('AC values and resonance',
  'AC = ஊஞ்சல்: மேலும் கீழும் sine-ஆக ஆடும். V_m = உச்சம்; rms = அதே வெப்பம் தரும் DC அளவு (0.707 V_m); average = அரை சுற்றின் சராசரி (0.637 V_m).\n'
  'L, C இரண்டும் ஊஞ்சலை எதிர் திசையில் இழுக்கும்: X_L = ωL (f கூட கூடும்), X_C = 1/ωC (f கூட குறையும்).\n'
  'இரண்டும் சமமாகும் f₀ = 1/(2π√LC)-ல் resonance; Q அதிகம் என்றால் கூர்மையான உச்சம், BW = f₀/Q குறுகல்.',
  'ω = 2πf, X_L, X_C, f₀: எந்த AC circuit-க்கும்.',
  '0.707, 0.637, form factor 1.11, peak factor 1.414: pure sine wave-க்கு மட்டும்.')

B('AC triangle family: Z and power',
  'Tea glass: மொத்த glass = S (VA), கீழே உள்ள tea = P (W, உண்மையான வேலை), மேலே நுரை = Q (VAR, முன்னும் பின்னும் போய் வரும்).\n'
  'அதே right triangle-ஐ impedance-க்கும் போடலாம்: R, X, Z. I² ஆல் பெருக்கினால் power triangle.\n'
  'cos φ = R/Z = P/S: power factor 1-க்கு அருகில் என்றால் நுரை குறைவு.',
  'Z = √(R² + X²), S = √(P² + Q²), P = S cos φ: எந்த single AC circuit-க்கும்.',
  'X = X_L − X_C: series RLC-க்கு. Sine wave இல்லாத (harmonics) நிலையில் triangle முழுசாக பொருந்தாது.')

B('Three-phase family',
  'மூன்று வேலையாட்கள் 120° இடைவெளியில் மாறி மாறி தள்ளுவார்கள்; மொத்த தள்ளல் சீராக இருக்கும்.\n'
  'Star-ல் line voltage √3 மடங்கு, current அதே. Delta-ல் line current √3 மடங்கு, voltage அதே.\n'
  'Power எப்படி இணைத்தாலும் P = √3 V_L I_L cos φ. Two wattmeter: W₁ + W₂ = மொத்த P, வித்தியாசம் φ-ஐ காட்டும்.',
  'Two wattmeter P = W₁ + W₂: எந்த 3-wire load-க்கும்.',
  '√3 உறவுகள், R_Y = R_Δ/3, tan φ formula: balanced load-க்கு மட்டும்.')

# ---------- Unit 5: Machines ----------
B('DC machine family: E = PφZN/60A',
  'Cyclist காற்றை எதிர்த்து ஓட்டுகிறார்: armature சுற்றும்போது எதிர் voltage E உண்டாகும், அது speed × flux-க்கு நேர் விகிதம்.\n'
  'Motor-ல் supply V, E_b-ஐ தள்ளி I_a R_a drop-ஐ கொடுக்கும் (E_b = V − I_a R_a). Generator-ல் E தான் V-ஐ விட பெரியது (E = V + I_a R_a).\n'
  'Speed ∝ E_b/φ: flux குறைந்தால் speed ஏறும். Torque ∝ φI_a.',
  'E = PφZN/60A, E_b = V − I_a R_a, N ∝ E_b/φ, T ∝ φI_a: எல்லா DC machine-க்கும்.',
  'T ∝ I_a: shunt (φ நிலையானது). T ∝ I_a²: series, saturation-க்கு முன் மட்டும். A = 2 wave, A = P lap.')

B('Transformer family: E = 4.44 f N φm',
  'Seesaw: V, N ஒரு பக்கம், I எதிர் பக்கம்; நடுவில் power மாறாது (V₁I₁ = V₂I₂).\n'
  'Voltage per turn = 4.44 f φ_m: f, φ நிலையானால் turns-க்கு நேராக voltage.\n'
  'Iron loss load-ஐ பொறுத்து மாறாது; Cu loss load² உடன் மாறும். இரண்டும் சமமாகும்போது maximum efficiency.',
  'E = 4.44 f N φ_m: எந்த sine-wave transformer-க்கும்.',
  'V₁/V₂ = N₁/N₂ = I₂/I₁: ideal transformer-க்கு (losses, magnetising current புறக்கணித்து). Regulation formula: approx மட்டும்.')

B('Induction motor family: Ns = 120f/P',
  'ஓட்டப்பந்தயம்: magnetic field N_s வேகத்தில் ஓடும், rotor பின்னால் சற்று மெதுவாக N-ல் ஓடும். இடைவெளி = slip s.\n'
  'Slip இல்லாமல் rotor-ல் voltage வராது, torque வராது; அதனால் N ஒருபோதும் N_s-ஐ தொடாது.\n'
  'Air gap power 1 : s : (1 − s) ஆக பிரியும்: s பங்கு rotor copper loss, மீதி mechanical.\n'
  'Starting-ல் current அதிகம்; star-delta 1/3, auto-transformer x² மடங்கு குறைக்கும்.',
  'N_s = 120f/P, s, f₂ = sf, 1 : s : (1 − s): எல்லா induction motor-க்கும்.',
  's_m = R₂/X₂, T_max formula: stator impedance புறக்கணிக்கும் approx மட்டும்.')

B('Synchronous machine family: P = (EV/X) sin δ',
  'Rubber band: rotor-ம் stator field-ம் ஒரே வேகத்தில் (N_s) ஓடும்; இடையே load angle δ அளவு இழுப்பு.\n'
  'Load கூட δ கூடும்; δ = 90°-ல் அதிக power. அதைத் தாண்டினால் band அறுந்து synchronism போகும்.\n'
  'Speed load-ஐ பொறுத்து மாறாது: சரியாக 120f/P.',
  'Speed = N_s, E = 4.44 K_p K_d f φ T_ph: எல்லா synchronous machine-க்கும்.',
  'P = (EV/X_s) sin δ: cylindrical rotor, R புறக்கணித்து மட்டும்.')

B('Stepper motor family',
  'கடிகார முள் ஒவ்வொரு pulse-க்கும் ஒரு step (β) தாவும்; தொடர்ந்து சுற்றாது.\n'
  'அதிக phases, அதிக rotor teeth என்றால் சிறிய step, அதிக துல்லியம்.\n'
  'Speed = step அளவு × pulse rate: pulse வேகமானால் motor வேகம்.',
  'Steps/rev = 360/β, speed = βf/6 rpm: எல்லா stepper-க்கும்.',
  'β = (N_s − N_r)360°/(N_s N_r): variable reluctance வகைக்கு.')

# ---------- Unit 6: Power Systems ----------
B('Per-unit family',
  'Measuring rod: எல்லா அளவையும் ஒரே base-ஆல் வகுத்து 1-க்கு அருகில் கொண்டுவருகிறோம்; பல voltage level இருந்தாலும் ஒரே கணக்கு.\n'
  'Base மாறினால் புதிய base-க்கு மாற்ற வேண்டும்: MVA-க்கு நேராக, kV²-க்கு தலைகீழாக.\n'
  'Fault-ல் source 1 pu, அதனால் I_f = 1/Z_pu; fault MVA = base MVA/Z_pu.',
  'Z_base = kV²/MVA, base மாற்றம்: எல்லா system-க்கும்.',
  'I_f = 1/Z_pu: 3-φ fault, prefault voltage 1 pu என்றால். 3E/(Z₁ + Z₂ + Z₀ + 3Z_f): LG fault மட்டும்.')

B('Hydro power family',
  'Dam: தண்ணீர் அளவு Q (m³/s) × உயரம் H × g = ஒவ்வொரு second-க்கும் கிடைக்கும் energy.\n'
  'ρ = 1000, g = 9.81 போட்டால் P = 9.81 QHη kW.\n'
  'உயரம் அதிகம், தண்ணீர் குறைவு: Pelton. நடுத்தரம்: Francis. உயரம் குறைவு, தண்ணீர் அதிகம்: Kaplan.',
  'P = ρgQHη: எல்லா hydro plant-க்கும்.',
  '9.81 QHη kW: தண்ணீர் (ρ = 1000), Q m³/s, H m-ல் இருந்தால் மட்டும்.')

B('Load curve family',
  'Town bus: எல்லா நேரமும் full ஆக ஓடாது. Load factor = சராசரி / உச்சம்: bus எவ்வளவு நேரம் நன்றாக பயன்பட்டது.\n'
  'Diversity: எல்லாரும் ஒரே நேரத்தில் உச்சத்தில் இருக்க மாட்டார்கள், அதனால் ≥ 1. Demand factor: இணைத்ததெல்லாம் ஒரே நேரம் ஓடாது, ≤ 1.\n'
  'Capacity factor: plant rating-ஐ ஒப்பிட்டு சராசரி.',
  'எல்லா factor-களும் ஒரே period-க்குள் கணக்கிட வேண்டும்.',
  'Load factor = capacity factor: plant capacity = max demand ஆகும்போது மட்டும்.')

B('Overhead line mechanics',
  'துணி கயிறு: எடை அதிகம், span நீளம் என்றால் தொங்கல் (sag) அதிகம்; இழுவை T அதிகம் என்றால் sag குறையும்.\n'
  'Span இரண்டு மடங்கு என்றால் sag நான்கு மடங்கு (L²).\n'
  'Ice எடை கீழே, wind பக்கவாட்டில்: இரண்டையும் vector-ஆக சேர்க்கணும்.\n'
  'Insulator string-ல் line-க்கு அருகில் உள்ள disc அதிக voltage தாங்கும், அதனால் efficiency 100% ஆகாது.',
  'w_eff vector கூட்டல், string η வரையறை: எப்போதும்.',
  'Sag = wL²/(8T): இரண்டு support-ம் ஒரே உயரம், sag சிறியது (parabola approx) மட்டும்.')

B('Line electrical family: Zc = √(L/C)',
  'Spring-mass: line-ல் L (mass) மற்றும் C (spring) சேர்ந்து அலை போல் energy நகரும்; Z_c = √(L/C) அந்த line-ன் இயல்பு impedance.\n'
  'Load = SIL ஆகும்போது L, C சமநிலை: voltage flat. குறைந்த load-ல் C ஜெயிக்கும், receiving end voltage ஏறும் (Ferranti).\n'
  'அலை வேகம் 1/√(LC), overhead line-ல் ஒளி வேகத்துக்கு அருகில்.',
  'Z_c = √(L/C), SIL = V_L²/Z_c: lossless line-க்கு.',
  'P = (V_s V_r/X) sin δ: short line, R புறக்கணித்து. 3 × 10⁸ m/s: overhead line approx; cable-ல் குறைவு.')

B('Cable family',
  'வெங்காய அடுக்குகள்: conductor நடுவில், insulation வட்டமாக சுற்றி, sheath வெளியே.\n'
  'Stress (g) conductor-ன் மேற்பரப்பில் அதிகம், வெளியே போக குறையும். அதனால் உள் அடுக்கு கடுமையாக வேலை செய்யும் (grading இதற்காகத்தான்).\n'
  'Capacitance, insulation resistance இரண்டும் ln(D/d)-ஐ நம்பும்: ஒன்று வகுக்கும், ஒன்று பெருக்கும்.',
  'C, R_ins, g formula: single-core cable-க்கு.',
  'D/d = e (2.718): conductor அளவு குறைந்தபட்ச stress-க்கு தேர்ந்தெடுக்கும்போது மட்டும்.')

B('Protection and stability family',
  'Flywheel: generator rotor energy-ஐ சேமித்து வைக்கும்; H = அந்த energy / rating. அதிக H என்றால் தடுமாற்றம் மெதுவாக.\n'
  'Fault வந்தால் P_m > P_e, rotor வேகமெடுக்கும் (swing equation). Equal area: வேகமெடுத்த பரப்பு = நிறுத்தும் பரப்பு என்றால் stable.\n'
  'அதனால் relay வேகமாக trip செய்ய வேண்டும்: PSM, TMS மூலம் நேரம்.',
  'H, M = HS/(πf), swing equation: எல்லா synchronous machine-க்கும்.',
  'Equal area criterion: single machine infinite bus-க்கு மட்டும்.')

# ---------- Unit 10: Renewables ----------
B('Wind power family: P = ½ρAv³',
  'காற்று ஆறு: ஒவ்வொரு second-ம் blade பரப்பு A வழியாக ஓடும் காற்றின் kinetic energy = ½ρAv³.\n'
  'v மூன்று முறை வருகிறது (mass flow ρAv × ½v²), அதனால் v இரண்டு மடங்கு என்றால் P எட்டு மடங்கு.\n'
  'Turbine எல்லா energy-யையும் எடுக்க முடியாது: காற்று நின்றுவிட்டால் ஓட்டம் நிற்கும். அதிகபட்சம் 16/27 (Betz).',
  'P = ½ρAv³ (காற்றில் உள்ளது), A = πr²: எப்போதும்.',
  'C_p ≤ 0.593: ideal turbine வரம்பு; உண்மையில் 0.35 முதல் 0.45.')

B('Solar PV family',
  'கூரை panel: STC-ல் சூரிய ஒளி G = 1000 W/m². அதில் எவ்வளவு electrical power ஆகிறது என்பதே η.\n'
  'Panel-ன் அதிகபட்ச power = V_oc × I_sc × fill factor (FF < 1).\n'
  'Series-ல் voltage கூடும், parallel-ல் current கூடும் (battery போலவே).',
  'η = P_max/(G × A), P_max = FF V_oc I_sc: எல்லா PV-க்கும்.',
  'G = 1000 W/m², 25°C: STC rating மட்டும்; உண்மையில் வெப்பம் கூட η குறையும்.')

B('Storage family: battery and fuel cell',
  'எரிபொருள் tank: battery energy = voltage × Ah. எல்லாவற்றையும் எடுக்கக்கூடாது, DoD அளவு மட்டும் பயன்படும்.\n'
  'Series-ல் voltage கூடும், parallel-ல் Ah கூடும்; மொத்த Wh இரண்டிலும் கூடும்.\n'
  'Fuel cell = எரிக்காமல் H₂, O₂ சேர்த்து நேரடியாக மின்சாரம்; ஒரு cell ≈ 1.23 V (ideal).',
  'E = V × Ah, 1 kWh = 3.6 MJ: எப்போதும்.',
  'E₀ = 1.23 V: ideal H₂-O₂ cell; உண்மையில் 0.6 முதல் 0.8 V.')

# ---------- Unit 3: Measurements ----------
B('Meter range extension',
  'Meter-ன் உள் pipe சிறியது, கொஞ்சம் current மட்டுமே தாங்கும் (I_m).\n'
  'Ammeter: பக்கத்தில் bypass pipe (shunt, சிறிய R) போட்டு மீதி current-ஐ திருப்பி விடுகிறோம்; parallel என்பதால் இரண்டிலும் ஒரே voltage.\n'
  'Voltmeter: series-ல் பெரிய R (multiplier) போட்டு அதிக voltage-ஐ தாங்க வைக்கிறோம்.\n'
  'Sensitivity = 1/I_fs: அதிக sensitivity என்றால் circuit-ஐ குறைவாக பாதிக்கும்.',
  'R_sh = R_m/(m − 1), R_se = R_m(m − 1): எந்த PMMC meter-க்கும்.',
  '')

B('Bridge family: balance',
  'தராசு: இரண்டு பக்கமும் சமமாகும்போது detector-ல் current பூஜ்யம். அப்போது எதிர் கைகளின் பெருக்கல் சமம் (PS = QR).\n'
  'Unknown ஒரு கையில், மற்ற மூன்றும் தெரிந்தவை.\n'
  'AC bridge-களில் magnitude, phase இரண்டும் சமமாக வேண்டும்: L-க்கு Maxwell/Hay, C-க்கு Schering, frequency-க்கு Wien.',
  'Balance-ல் detector current பூஜ்யம், PS = QR (impedance-ஆக): எல்லா bridge-க்கும்.',
  'Wheatstone: நடுத்தர R. Kelvin: மிகச் சிறிய R (1 Ω-க்கு கீழ்). Megger: மிகப் பெரிய insulation R.')

B('Instrument transformers and energy meter',
  'சிறிய seesaw: பெரிய current, voltage-ஐ meter தாங்கும் அளவுக்கு குறைத்து காட்டும் transformer.\n'
  'CT secondary-ஐ ஒருபோதும் open செய்யக்கூடாது: primary current எதிர்க்க ஆள் இல்லாமல் core saturate ஆகி ஆபத்தான உயர் voltage வரும்.\n'
  'Energy meter: disc சுற்றும் எண்ணிக்கையை meter constant K-ஆல் வகுத்தால் kWh.',
  'Actual = ratio × meter reading: CT, PT இரண்டுக்கும்.',
  'CT short-circuit-ல் பாதுகாப்பு, PT open-circuit-ல் பாதுகாப்பு.')

B('Errors and digital/CRO family',
  'படிக்கட்டு: digital meter தொடர்ச்சியாக அல்ல, படிகளாக அளக்கும். ஒரு படி உயரம் = resolution = V_FS/2ⁿ.\n'
  'Bits அதிகம் என்றால் சிறிய படி, நுணுக்கமான அளவு. Flash ADC ஒவ்வொரு படிக்கும் ஒரு comparator (2ⁿ − 1).\n'
  'Limiting error full scale-ன் % ஆக கொடுக்கப்படும்: சிறிய reading-ல் அதன் % error பெரிதாகும்.\n'
  'Lissajous: தொடும் புள்ளிகளின் எண்ணிக்கை விகிதம் = frequency விகிதம் (தலைகீழாக).',
  '% error, resolution: எப்போதும்.',
  '')

# ---------- Unit 2: Fields ----------
B('Electrostatics family',
  'விளக்கு வெளிச்சம்: charge-லிருந்து field எல்லா திசையிலும் பரவும்; தூரம் கூட கூட r² ஆக குறையும் (பரப்பு 4πr² வளர்வதால்).\n'
  'Force = இரண்டு charge-ன் பெருக்கல் / r². ஒரு unit charge-க்கு force = field E. Potential V = kQ/r (r மட்டும், r² அல்ல).\n'
  'Plates இடையே field சீரானது: E = V/d, அதிலிருந்து C = ε₀εrA/d.',
  'Gauss law, E = F/q: எப்போதும்.',
  'kQ/r², kQ/r: point charge (அல்லது கோளத்துக்கு வெளியே). E = V/d, C = εA/d: பெரிய parallel plates, fringing புறக்கணித்து.')

B('Magnetic circuit family',
  'Magnetic pipe: MMF (NI) தள்ளும், reluctance S தடுக்கும், flux φ ஓடும். இது magnetic Ohm\'s law.\n'
  'S = l/(μ₀μrA): நீளமான, ஒல்லியான, air pipe-ல் தடை அதிகம்; iron-ல் μr பெரியதால் தடை குறைவு.\n'
  'L = N²/S: turns இரண்டு வேலை செய்வதால் N². இரண்டு coil-கள் flux-ஐ பகிர்ந்தால் mutual M.',
  'φ = NI/S, S = l/(μA), L = N²/S, B = φ/A: எல்லா magnetic circuit-க்கும்.',
  'S நிலையானது: iron saturate ஆகாத வரை. L = L₁ + L₂ + 2M: series aiding மட்டும் (opposing-ல் − 2M).')

B('Electromagnetic induction family',
  'Flux மாறினால் voltage வரும் (Faraday). மாற்றம் வேகமானால் அதிக voltage.\n'
  'Minus sign = Lenz: வந்த current மாற்றத்தை எதிர்க்கும் திசையில் ஓடும்.\n'
  'கடத்தி field-ல் நகர்ந்தால் e = BLv (generator, வலது கை). Field-ல் current ஓடும் கடத்தி மீது force F = BIL (motor, இடது கை).',
  'e = −N dφ/dt: எல்லா இடத்திலும்.',
  'e = BLv, F = BIL: B, L, v மூன்றும் ஒன்றுக்கொன்று செங்குத்தாக. B = μ₀I/(2πr): நீண்ட நேர் கம்பி.')

# ---------- Unit 7: Electronics ----------
B('Rectifier family',
  'ஒருவழி valve: diode ஒரு திசையில் மட்டும் ஓட விடும், AC-ஐ ஒரு திசை (pulsating DC) ஆக்கும்.\n'
  'Half wave பாதி அலையை வீணாக்கும்; full wave இரண்டு பாதியையும் பயன்படுத்தும், அதனால் V_dc இரண்டு மடங்கு, ripple குறைவு, η இரண்டு மடங்கு.\n'
  'Zener reverse-ல் breakdown ஆகி நிலையான voltage-ஐ பிடிக்கும் (regulator).',
  'V_dc = V_m/π (half), 2V_m/π (full): ideal diode, resistive load.',
  'Ripple, η values: filter இல்லாத resistive load-க்கு மட்டும். PIV: centre-tap 2V_m, bridge V_m.')

B('Transistor and amplifier family',
  'தண்ணீர் tap: சிறிய base current (கைப்பிடி) பெரிய collector current-ஐ கட்டுப்படுத்தும்; β = அந்த பெருக்கம்.\n'
  'Emitter-ல் வெளியே வருவது இரண்டின் கூட்டு: I_E = I_B + I_C. அதனால் α = I_C/I_E எப்போதும் 1-ஐ விட சற்று குறைவு.\n'
  'Amplifier class: transistor எவ்வளவு நேரம் conduct செய்கிறது. குறைவாக conduct என்றால் அதிக η, ஆனால் distortion அதிகம்.',
  'I_E = I_B + I_C, α = β/(1 + β): எல்லா BJT-க்கும்.',
  'β = I_C/I_B நிலையானது: active region-ல் மட்டும். η 25%, 78.5%: ideal class A, class B maximum.')

B('Op-amp family',
  'சமநிலை தராசு: op-amp gain மிகப் பெரியது, அதனால் negative feedback இருக்கும்போது + மற்றும் − input ஒரே voltage-ல் நிற்கும் (virtual short), input-க்கு current போகாது.\n'
  'இந்த இரண்டு விதியை வைத்து எல்லா circuit gain-ஐயும் கண்டுபிடிக்கலாம்: inverting −R_f/R₁, non-inverting 1 + R_f/R₁.\n'
  'Feedback gain-ஐ குறைத்து நிலைப்படுத்தும்: A_f = A/(1 + Aβ).',
  'A_f = A/(1 + Aβ): எல்லா negative feedback-க்கும்.',
  'Virtual short, gain formulas: ideal op-amp, negative feedback இருக்கும்போது மட்டும் (comparator-ல் இல்லை).')

B('Oscillator family',
  'ஊஞ்சல் தள்ளல்: சரியான நேரத்தில் (phase 360°) சரியான அளவு (Aβ = 1) தள்ளினால் ஊஞ்சல் நிற்காமல் ஆடும். இதுவே Barkhausen.\n'
  'எந்த frequency-ல் ஆடும் என்பதை RC அல்லது LC network தீர்மானிக்கும்.\n'
  'RC: குறைந்த frequency (audio). LC: அதிக frequency (radio). 555: R, C மூலம் நேர அளவு.',
  'Aβ = 1, phase 360°: எல்லா sine oscillator-க்கும்.',
  'f = 1/(2πRC√6): 3-stage RC phase shift. f = 1/(2πRC): Wien bridge, R, C சமமாக இருக்கும்போது.')

B('Counters and flip-flops',
  'படிக்கட்டு: ஒவ்வொரு clock pulse-க்கும் counter ஒரு படி ஏறும்; MOD = மொத்த படிகள், பிறகு மீண்டும் தொடக்கம்.\n'
  'n flip-flop-கள் 2ⁿ நிலைகள் வரை தரும்; அதனால் 2ⁿ ≥ MOD ஆகும் சிறிய n தேவை.\n'
  'Counter ஒரு frequency divider-உம் கூட: f_out = f_in/MOD.',
  '2ⁿ ≥ MOD, f_out = f_in/MOD: எல்லா counter-க்கும்.',
  'Ring = n, Johnson = 2n நிலைகள்: அந்த இரண்டு வகைக்கு மட்டும்.')

# ---------- Unit 4: Control ----------
B('Feedback family: T = G/(1 + GH)',
  'Thermostat: output-ஐ அளந்து (H) input-உடன் ஒப்பிட்டு பிழையை சரிசெய்கிறது. அதனால் gain G/(1 + GH) ஆக குறையும், ஆனால் நிலைத்தன்மை கூடும்.\n'
  'Loop gain பெரியது என்றால் steady-state error சிறியது: step input-க்கு e_ss = 1/(1 + K_p).\n'
  'PID: P உடனே, I பழைய பிழையை முழுதாக நீக்கும், D எதிர்கால மாற்றத்தை முன்கூட்டி தணிக்கும்.',
  'T = G/(1 + GH): negative feedback-க்கு. Mason: எந்த signal flow graph-க்கும்.',
  'e_ss = 1/(1 + K_p): type 0 system, unit step input மட்டும்.')

B('Second-order response family',
  'Brake உள்ள ஊஞ்சல்: ω_n = இயல்பான ஆடும் வேகம், ζ = brake அளவு.\n'
  'ζ < 1: overshoot உடன் ஆடி நிற்கும். ζ = 1: overshoot இல்லாமல் வேகமாக. ζ > 1: மெதுவாக.\n'
  'ζ மட்டுமே overshoot M_p-ஐ தீர்மானிக்கும்; ζω_n settling time-ஐ தீர்மானிக்கும்.',
  'Standard form-உடன் ஒப்பிட்டு ω_n, ζ கண்டுபிடிப்பது: எல்லா second-order system-க்கும்.',
  'M_p, t_p formula: 0 < ζ < 1 (underdamped) மட்டும். t_s ≈ 4/(ζω_n): 2% band approx.')

B('Stability family',
  'கிண்ணத்தில் பந்து: தள்ளினாலும் மீண்டும் நடுவுக்கு வந்தால் stable. s-plane-ல் எல்லா poles-ம் இடது பக்கம் இருந்தால் அதுதான்.\n'
  'Routh table: முதல் column-ல் sign மாற்றம் எத்தனை என்றால் வலது பக்க poles அத்தனை.\n'
  'GM, PM = கிண்ணத்தின் விளிம்பு வரை எவ்வளவு இடம் மீதி; இரண்டும் positive என்றால் stable.',
  'Left half-plane poles விதி, Routh: எல்லா linear system-க்கும்.',
  'GM, PM மூலம் முடிவு: minimum-phase system-க்கு மட்டும் நம்பகமானது.')

# ---------- Unit 9: Comms ----------
B('Sampling and PCM family',
  'Camera clicks: signal-ஐ நேர இடைவெளியில் படம் பிடிக்கிறோம். அதிவேக மாற்றத்தை பிடிக்க குறைந்தது இரண்டு மடங்கு வேகமாக click செய்ய வேண்டும் (f_s ≥ 2f_max).\n'
  'ஒவ்வொரு sample-ம் n bits-ஆக: 2ⁿ நிலைகள். Bit rate = n × f_s.\n'
  'ஒவ்வொரு கூடுதல் bit-க்கும் SQNR சுமார் 6 dB கூடும்.',
  'f_s ≥ 2f_max, bit rate = n f_s, 2ⁿ levels: எப்போதும்.',
  'SQNR ≈ 6.02n + 1.76 dB: full-scale sine input, uniform quantizer மட்டும்.')

B('Modulation family',
  'Carrier lorry: message (m) பெரிய carrier மீது ஏற்றி அனுப்புகிறோம். m = message அளவு / carrier அளவு.\n'
  'AM-ல் carrier power மாறாது; sidebands m²/2 பங்கு கூடுதல் மட்டுமே. BW = 2f_m.\n'
  'FM-ல் அளவு அல்ல, frequency மாறும்: β = Δf/f_m. BW Carson விதிப்படி 2(Δf + f_m), AM-ஐ விட அதிகம்.',
  'AM BW = 2f_m, β = Δf/f_m: எப்போதும்.',
  'P_t = P_c(1 + m²/2): single-tone AM. Carson BW: approx (98% power).')

B('DSP and processor memory',
  'File cabinet: ஒவ்வொரு address line-ம் drawer எண்ணிக்கையை இரண்டு மடங்காக்கும்; n lines என்றால் 2ⁿ இடங்கள்.\n'
  'DFT நேரடியாக N² கணக்குகள்; FFT பாதியாக பிரித்து (N/2) log₂N ஆக குறைக்கும்.\n'
  'Discrete cosine periodic ஆக 2π/ω₀ விகிதமுறு எண்ணாக இருக்க வேண்டும்.',
  'Locations = 2ⁿ: எப்போதும்.',
  '(N/2) log₂N: radix-2 FFT, N = 2-ன் power மட்டும்.')

# ---------- Unit 8: Power Electronics ----------
B('Chopper family: duty D',
  'Tap on-off: switch T_on நேரம் திறந்து, மீதி நேரம் மூடும். சராசரி output = D பங்கு.\n'
  'Buck: D × V_s, எப்போதும் குறைவு. Boost: inductor energy சேர்த்து V_s/(1 − D), எப்போதும் அதிகம்.\n'
  'Buck-boost: இரண்டும், ஆனால் polarity தலைகீழ் (−).',
  'D = T_on/T: எல்லா chopper-க்கும்.',
  'V_o formulas: ideal switch, continuous conduction, steady state மட்டும்.')

B('Controlled rectifier family: firing α',
  'கதவு திறப்பு: SCR α கோணத்தில்தான் திறக்கும்; அதுவரை அலை வீண். α கூட V_dc குறையும்.\n'
  'Full converter: cos α (α > 90°-ல் negative, inverter mode). Semi converter: (1 + cos α), negative ஆகாது.\n'
  'ON ஆக latching current தேவை, ON ஆக தொடர holding current போதும் (latching > holding).',
  'V_dc ∝ cos α (full), (1 + cos α) (semi): continuous current-க்கு.',
  '2V_m/π, 3√2V_L/π: முறையே 1-φ, 3-φ full converter மட்டும்.')

B('Inverter and drive family',
  'Fan: DC-ஐ AC ஆக மாற்றி motor வேகத்தை கட்டுப்படுத்துகிறோம்.\n'
  'Fan/pump-ல் flow ∝ N, pressure ∝ N², power ∝ N³: வேகம் சற்று குறைத்தாலே power நிறைய மிச்சம்.\n'
  'V/f நிலையாக வைத்தால் flux நிலையாகும், motor saturate ஆகாது. PWM harmonics-ஐ குறைக்கும்.',
  'V/f constant: induction motor drive-ல் base speed-க்கு கீழ்.',
  'Q ∝ N, H ∝ N², P ∝ N³: centrifugal fan/pump மட்டும் (affinity laws).')

# ---------- Aptitude ----------
B('Percentage family',
  '100 துண்டு pizza: % என்றால் 100-ல் எத்தனை துண்டு. x% of A = A × x/100.\n'
  'மாற்றம் எப்போதும் பழைய அளவோடு ஒப்பிட்டு: (new − old)/old. Profit % CP-ஐ வைத்து.\n'
  'A, B-ஐ விட x% அதிகம் என்றால் B, A-ஐ விட x% குறைவு அல்ல: அடிப்படை மாறுவதால் x/(100 + x).\n'
  'அடுத்தடுத்த மாற்றங்கள் கூட்டல் அல்ல: a + b + ab/100.',
  'எந்த % கேள்வியிலும் "எதன் %?" (அடிப்படை) முதலில் பார்.',
  'a + b + ab/100: அடுத்தடுத்த இரண்டு மாற்றம் (குறைவு என்றால் − குறியுடன்).')

B('HCF and LCM family',
  'செங்கல்: HCF = இரண்டு நீளத்தையும் மீதமில்லாமல் அளக்கும் பெரிய அளவு கோல். LCM = இரண்டு வரிசையும் முதலில் சேரும் உயரம்.\n'
  'Prime factors: HCF-க்கு பொதுவானவை, குறைந்த power. LCM-க்கு எல்லாம், அதிக power.\n'
  'Fraction: HCF = HCF(மேல்)/LCM(கீழ்), LCM = LCM(மேல்)/HCF(கீழ்).',
  'Prime factor முறை: எத்தனை எண்களுக்கும்.',
  'HCF × LCM = A × B: இரண்டு எண்களுக்கு மட்டும்.')

B('Ratio, interest family',
  'பணமரம்: SI-ல் ஒவ்வொரு ஆண்டும் அசலுக்கு மட்டும் வட்டி (நேர்கோடு). CI-ல் வட்டிக்கும் வட்டி (வளரும் மரம்).\n'
  'முதல் ஆண்டு SI = CI; வித்தியாசம் இரண்டாம் ஆண்டிலிருந்து: P(R/100)².\n'
  'Ratio இணைக்க: பொதுவான நடு உறுப்பை (b) சமமாக்கி a : b : c.',
  'SI = PRT/100, CI: A = P(1 + R/100)ᵀ: ஆண்டு கூட்டு வட்டி.',
  'CI − SI = P(R/100)²: 2 ஆண்டுகள் மட்டும். அரையாண்டு என்றால் R/2, 2T.')

B('Work, time, speed family',
  'ஓடுபவர்: ஒரு நாள் வேலை = 1/நாட்கள். சேர்ந்து வேலை செய்தால் ஒரு நாள் வேலைகளை கூட்டு.\n'
  'Speed = தூரம்/நேரம். km/h → m/s: × 5/18.\n'
  'Train கடக்கும்போது தூரம் = இரண்டின் நீளம், speed = relative speed.',
  '1/T = 1/A + 1/B (வேலை), D = S × T: எப்போதும்.',
  'T = AB/(A + B): இரண்டு பேர் மட்டும்.')

B('Mensuration family',
  'Tin can: வட்ட அடிப்பகுதி πr² × உயரம் h = cylinder volume.\n'
  'Cone அதே அடிப்பகுதி, அதே உயரம், ஆனால் 1/3 பங்கு. Sphere = 4/3 πr³.\n'
  'வளைந்த பரப்பு = சுற்றளவு 2πr × உயரம் (can label-ஐ விரித்தால் rectangle).',
  'Volume = அடிப்பரப்பு × உயரம்: எந்த prism/cylinder-க்கும்.',
  '1/3 factor: cone, pyramid மட்டும்.')

B('Series and probability family',
  'எண் ஏணி: AP-ல் ஒவ்வொரு படியும் d கூட்டல், GP-ல் r பெருக்கல்.\n'
  '1 முதல் n வரை கூட்டு = n(n + 1)/2; cubes கூட்டு அதன் வர்க்கம்.\n'
  'Probability = சாதகமானவை / மொத்தம்; எப்போதும் 0 முதல் 1 வரை.',
  'P = favourable/total: எல்லா முடிவுகளும் சம வாய்ப்பு உள்ளபோது.',
  'GP sum a(rⁿ − 1)/(r − 1): r ≠ 1 மட்டும்.')

B('Average family',
  'வாளிகளில் தண்ணீர்: எல்லாவற்றையும் ஊற்றி சமமாக பிரித்தால் ஒவ்வொன்றின் அளவு = சராசரி. அதனால் Sum = Average × n.\n'
  'புதியவர் சேர்ந்து சராசரி d கூடினால், அவர் கொண்டுவந்தது = பழைய சராசரி + (n + 1)d.\n'
  'ஒரே தூரம் இரண்டு வேகத்தில்: சராசரி வேகம் (x + y)/2 அல்ல, 2xy/(x + y).',
  'Sum = Average × n: எப்போதும்.',
  '(first + last)/2: AP / தொடர் எண்கள் மட்டும். 2xy/(x + y): சம தூரங்கள் மட்டும்.')

B('Profit, loss and discount family',
  'Price tag: MP (tag விலை) → discount → SP (விற்ற விலை). CP (வாங்கிய விலை) உடன் SP ஒப்பிட்டால் profit/loss.\n'
  'Profit %, loss % எப்போதும் CP மீது. Discount % எப்போதும் MP மீது.\n'
  'இரண்டு discount கூட்டல் அல்ல: a + b − ab/100.',
  'Profit % CP மீது, discount % MP மீது: எப்போதும்.',
  'x²/100 % loss: ஒரே SP-ல் x% லாபம், x% நஷ்டம் மட்டும்.')

B('Ratio, proportion and partnership family',
  'இனிப்பு பெட்டி: a : b விகிதத்தில் பிரித்தால் A-க்கு மொத்தம் × a/(a + b).\n'
  'Partnership-ல் லாபம் = முதலீடு × காலம் விகிதத்தில்.\n'
  'வயது கேள்வி: t ஆண்டுகள் கழித்து இருவருக்கும் t கூடும், விகிதம் மாறும்.',
  'Share = Total × a/(a + b): எப்போதும்.',
  'Mean proportional √(ab), third proportional b²/a: அந்த வரையறைகள் மட்டும்.')

B('Boats, streams and trains family',
  'படகு: ஓட்டத்துடன் போனால் வேகம் கூடும் (u + v), எதிர்த்து போனால் குறையும் (u − v).\n'
  'இரண்டையும் கூட்டி பாதி = படகு வேகம்; கழித்து பாதி = நீரோட்ட வேகம்.\n'
  'Train: pole கடக்க train நீளம் மட்டும், platform கடக்க இரண்டு நீளமும்.',
  'Speed = Distance/Time, relative speed: எப்போதும்.',
  '')

B('Pipes and cisterns family',
  'Taps உள்ள tank: ஒரு மணி நேரத்தில் tank-ன் எத்தனை பங்கு நிரம்பும் என்பதை கூட்டுகிறோம் (work-time போலவே).\n'
  'நிரப்பும் tap +, காலி செய்யும் leak −.\n'
  'மொத்த பங்கு 1 ஆகும் நேரம் = விடை.',
  '1/T = Σ(±1/a): எத்தனை tap-க்கும்.',
  'T = ab/(a + b), ab/(b − a): இரண்டு tap மட்டும்.')

B('Mixture and alligation family',
  'Tea கலத்தல்: மலிவு, விலை உயர்ந்தது இரண்டையும் கலந்து நடு விலை m.\n'
  'Alligation: குறுக்காக கழி, மலிவு : உயர்ந்தது = (d − m) : (m − c).\n'
  'அடிக்கடி x அளவு எடுத்து தண்ணீர் ஊற்றினால் ஒவ்வொரு முறையும் (1 − x/V) பங்கு மட்டும் மிஞ்சும்.',
  'Weighted average: எப்போதும்.',
  '(1 − x/V)ⁿ: ஒவ்வொரு முறையும் அதே அளவு எடுத்து நிரப்பும்போது மட்டும்.')

B('Area family',
  'Floor tiles: பரப்பு = எத்தனை சதுர tile பிடிக்கும். Rectangle = l × b, triangle அதில் பாதி.\n'
  'மூன்று பக்கம் மட்டும் தெரிந்தால் Heron.\n'
  'பக்கம் k மடங்கு என்றால் பரப்பு k² மடங்கு (இரண்டு திசையிலும் வளர்வதால்).',
  'Side × k → area × k²: எந்த வடிவத்துக்கும்.',
  'a√2: square-ன் diagonal மட்டும்.')

B('Volume family',
  'Sugar cubes பெட்டி: volume = எத்தனை cube பிடிக்கும் = l × b × h.\n'
  'Surface = வெளியே உள்ள முகங்களின் பரப்பு (பெட்டியை சுற்ற தேவையான paper).\n'
  'பக்கம் k மடங்கு என்றால் volume k³ மடங்கு. உருக்கி மீண்டும் வார்த்தால் volume மாறாது.',
  'Side × k → volume × k³, melt-recast volume same: எப்போதும்.',
  'a√3: cube-ன் diagonal மட்டும்.')

B('Clock and calendar family',
  'சுவர் கடிகாரம்: minute முள் நிமிடத்துக்கு 6°, hour முள் 0.5°. வித்தியாசம் 5.5°/நிமிடம்.\n'
  'H மணி M நிமிடத்தில் கோணம் = |30H − 5.5M|.\n'
  'Calendar: 365 = 52 வாரம் + 1 odd day; leap year 2 odd days.',
  '6°, 0.5°, 5.5°: சரியான கடிகாரத்துக்கு.',
  'Century ஆண்டு 400-ஆல் வகுபட்டால் மட்டும் leap (1900 இல்லை, 2000 ஆம்).')

B('Direction and coding family',
  'திசைகாட்டி நடை: north-south ஒரு கோடு (y), east-west இன்னொன்று (x). மொத்த நகர்வை கூட்டி கடைசியில் Pythagoras.\n'
  'வலது திருப்பம்: N → E → S → W (கடிகார திசை).\n'
  'எழுத்து எண்: A = 1 ... Z = 26; எதிர் எழுத்து = 27 − n.',
  'Distance = √(x² + y²): நேர்கோட்டு நகர்வுகளுக்கு.',
  'Dice opposite = 7: standard dice மட்டும்.')

# ---------- GS ----------
B('Thirukkural numbers',
  'ஆலமரம்: ஒரே தண்டு (1330 குறள்), மூன்று பெரிய கிளைகள் (அறம், பொருள், இன்பம்), 133 சிறு கிளைகள் (அதிகாரம்), ஒவ்வொன்றிலும் 10 இலைகள்.\n'
  '38 + 70 + 25 = 133: இந்த கூட்டலை சரிபார்த்தால் எண்கள் மறக்காது.\n'
  'பதினெண்கீழ்க்கணக்கு நூல்களில் ஒன்று; மொழிபெயர்ப்பாளர்களை கிளையின் நுனியில் தொங்கவிடு.',
  '', '')

B('TN freedom and social movements',
  'Train நிலையங்கள்: ஒவ்வொரு ஆண்டும் ஒரு நிலையம், வரிசையாக வருகின்றன.\n'
  'முதலில் எதிர்ப்பு (Vellore 1806), பிறகு அமைப்புகள் (Mahajana Sabha 1884), பிறகு பொருளாதார சுதேசி (VOC 1906), பிறகு சமூக நீதி (Justice Party 1916, சுயமரியாதை 1925), கடைசியில் மக்கள் போராட்டம் (வேதாரண்யம் 1930).\n'
  'இந்த வரிசையை கதையாக நினைத்தால் ஆண்டு தானாக வரும்.',
  '', '')

B('Constitution key numbers',
  'வீட்டு அறைகள்: ஒவ்வொரு article-ம் ஒரு அறை. உரிமைகள் அறை (14 முதல் 32), அவசரநிலை அறை (352, 356, 360), கடமைகள் அறை (51A).\n'
  'Emergency மூன்றும் 352, 356, 360: national, state, financial என்ற வரிசையில் எண் கூடும்.\n'
  'Amendments: 61 (வாக்கு வயது 18), 73/74 (உள்ளாட்சி), 86 (கல்வி உரிமை), 101 (GST).',
  '', '')

B('Economy and schemes timeline',
  'Train நிலையங்கள்: பணம் (RBI 1935, 1949), பிறகு குழந்தைகள் (ICDS 1975, சத்துணவு 1982), பிறகு திட்டமிடல் (NITI 2015), வரி (GST 2017), அறிவியல் (Chandrayaan-3 2023).\n'
  'TN சத்துணவு (1982) national திட்டத்துக்கு (1995) முன்னோடி: TN முதலில்.',
  '', '')

B('Tamil Nadu dynasties timeline',
  'காலச் சாலை: சங்க காலம் (சேர, சோழ, பாண்டியர்) → பல்லவர் → பேரரசு சோழர் → பிற்கால பாண்டியர் → விஜயநகர் → நாயக்கர் → மராத்தியர் → ஆங்கிலேயர்.\n'
  'ஒவ்வொரு அரசுக்கும் ஒரு கட்டடம் இணைத்து நினை: பல்லவர் மாமல்லபுரம், ராஜராஜன் தஞ்சை பெரிய கோயில், ராஜேந்திரன் கங்கைகொண்ட சோழபுரம்.\n'
  'Fort St George (1644) மராத்தியருக்கு (சுமார் 1674) முன்பே வந்தது.',
  '', '')

B('Freedom struggle timeline',
  'காலச் சாலை: TN முதலில் எழுந்தது (கட்டபொம்மன் 1799, மருது 1801, வேலூர் 1806), பிறகு 1857 பெரும் புரட்சி.\n'
  'பிறகு அமைப்பு (INC 1885) → பிரிவினை எதிர்ப்பு (1905) → அடக்குமுறை (ஜாலியன்வாலா 1919) → காந்தி இயக்கங்கள் (1920, 1930, 1942) → சுதந்திரம் 1947.\n'
  'காந்தி இயக்கங்கள் சுமார் 10, 12 ஆண்டு இடைவெளியில்.',
  '', '')

B('Constitution institutions palace',
  'நாடாளுமன்ற கட்டடம் மாடிகள்: கீழே Union (52 President, 63 VP, 74 அமைச்சரவை, 76 AG), நடுவில் Parliament, courts (79, 124, 148).\n'
  'மேலே மாநிலம் (153 Governor, 214 HC), பிறகு உள்ளாட்சி (243), மேல் மாடி சுதந்திர அமைப்புகள் (280, 315, 324).\n'
  'மாடி ஏற ஏற article எண் கூடும்: வரிசை நினைவில் இருந்தால் எண் அருகில் வரும்.',
  '', '')

B('Tamil Nadu at a glance',
  'TN வீடு: 38 அறைகள் (மாவட்டங்கள், 2020 முதல்), 234 நாற்காலிகள் (சட்டமன்றம்), டெல்லிக்கு 39 + 18 பிரதிநிதிகள்.\n'
  '1969 ஜனவரி 14 (பொங்கல் நேரம்) Madras State "தமிழ்நாடு" ஆனது.\n'
  'வீட்டு அடையாளங்கள்: நீலகிரி வரையாடு, மரகதப் புறா, செங்காந்தள் மலர், பனை மரம்.',
  '', '')
