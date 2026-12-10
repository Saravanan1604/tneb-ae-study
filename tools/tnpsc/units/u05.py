"""Unit 5 – Electrical Machines: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them, and the warm-up / ideas cards."""
import re

# id, title, part of the official syllabus it covers, sub-topics (sb) that belong here, keyword override (regex on question text)
ITEMS = [
 ("d1", "DC machine construction, winding and EMF", "D.C. Machines – Construction, Excitation",
  ["Armature winding pitches", "Generated EMF", "Electromechanical energy conversion", "Generator voltage"], r"lap wind|wave wind|commutator segment|types? of excitation|separately excited generator"),
 ("d2", "Armature reaction and commutation", "Armature Reaction and Commutation",
  ["Commutator & coil facts"], r"interpole|commutating pole|armature reaction in (a )?d\.?c|compensating winding|brush shift|reactance voltage|commutation"),
 ("d3", "DC generator and motor characteristics", "Characteristics and Performance – Generators and Motors",
  ["Compound machines", "Motor back EMF", "Torque", "Speed"], r"critical (field )?resistance|build[- ]?up|compound|series motor|shunt motor|back e\.?m\.?f"),
 ("d4", "DC motor starting, speed control and braking", "Starting, Speed Control and braking",
  ["Speed control", "Plugging (reverse-current braking)"], r"starter|plugging|regenerative braking|dynamic braking|ward.?leonard|field weakening|speed control of (a )?d\.?c"),
 ("d5", "DC machine testing, losses and efficiency", "Testing – Losses and Efficiency",
  ["Separation of core losses ↗ from Transformers"], r"swinburne|hopkinson|field.?s test|retardation|brake test|stray loss"),
 ("t1", "Transformer types, construction and working", "Transformers – Types – Construction and Operation",
  ["EMF equation", "Turns ratio", "No-load current", "Transformer hum (magnetostriction)", "Coupled coils & reflected impedance ↗ from AC Circuits"], r"core type|shell type|ideal transformer|magnetostriction|hum|conservator|breather|buchholz|transformer oil"),
 ("t2", "Transformer testing", "Testing",
  ["OC and SC tests"], r"open.?circuit test|short.?circuit test|sumpner|back.?to.?back|polarity test"),
 ("t3", "Equivalent circuit and voltage regulation", "Equivalent Circuits – Regulation",
  ["Referred impedance", "Voltage regulation"], r"equivalent circuit|referred to|regulation"),
 ("t4", "Losses, efficiency and all-day efficiency", "Losses and Efficiency – All day efficiency",
  ["Efficiency", "Maximum efficiency", "All-day efficiency"], r"all.?day|maximum efficiency|iron loss|copper loss|eddy current loss|hysteresis loss"),
 ("t5", "Parallel operation of transformers", "Parallel Operation", [], r"parallel operation of transformer|transformers? (in|are operated in) parallel"),
 ("t6", "Three-phase transformers", "Three Phase Transformers",
  ["3-phase connections", "3-φ transformer vector groups", "Triplen harmonics in 3-phase ↗ from Three-Phase Systems"], r"star.?delta|delta.?star|vector group|open delta|scott|three.?phase transformer|3.?phase transformer"),
 ("t7", "Auto-transformer", "Auto-transformer",
  ["Auto-transformer", "Autotransformer from a two-winding transformer"], r"auto.?transformer"),
 ("i1", "Rotating magnetic field, slip and rotor quantities", "Induction Machines – Rotating Magnetic Field",
  ["Synchronous speed", "Slip", "Rotor quantities", "Synchronous speed ↗ from Induction Motors"], r"rotating magnetic field|slip|rotor frequency"),
 ("i2", "Torque–speed characteristics", "Torque-Speed Characteristics",
  ["Torque", "Maximum torque", "Stability, slip speed & single-phase slips", "Starting torque vs supply frequency (constant V)"], r"torque.?slip|torque.?speed|maximum torque|pull.?out|breakdown torque"),
 ("i3", "No-load and blocked-rotor tests, equivalent circuit", "No-load and Blocked Rotor tests, Equivalent Circuit",
  ["Power flow"], r"blocked rotor|locked rotor|no.?load test|circle diagram|equivalent circuit of (an )?induction|air.?gap power"),
 ("i4", "Induction motor starting, speed control and braking", "Starting, Speed Control and braking",
  ["Starting methods", "Speed control", "Rotor design & maximum starting torque"], r"star.?delta starter|auto.?transformer start|d\.?o\.?l|direct.?on.?line|rotor resistance start|double (squirrel )?cage|v ?/ ?f|slip.?energy|kramer|scherbius|pole.?chang|cascade|crawling|cogging"),
 ("i5", "Single-phase induction motors", "Single-Phase Induction Motors",
  ["Single-phase motors"], r"single.?phase (induction )?motor|capacitor.?start|split.?phase|shaded.?pole|double revolving|universal motor"),
 ("i6", "Linear induction, hysteresis and reluctance motors", "Linear Induction Motors – Hysteresis and Reluctance Motors",
  [], r"linear induction|linear motor|hysteresis (synchronous )?motor|reluctance motor"),
 ("s1", "Synchronous machine construction, EMF and armature reaction", "Synchronous Machines – Operating characteristics",
  ["Armature reaction", "Synchronous impedance", "Pitch & distribution factor", "Slip test (salient pole)", "Hydrogen cooling & load sharing"], r"salient|cylindrical rotor|pitch factor|distribution factor|armature reaction|synchronous reactance|slip test"),
 ("s2", "Alternator efficiency and voltage regulation", "Efficiency and Voltage regulation",
  ["Voltage regulation"], r"emf method|mmf method|zpf|potier|regulation of (an )?alternator"),
 ("s3", "Parallel operation of alternators", "Parallel operation",
  ["Parallel operation (synchronising)", "Excitation change on an infinite bus & frequency changer"], r"synchroni[sz]|infinite bus|parallel|load sharing|bus.?bar"),
 ("s4", "Synchronous motor: working, starting and hunting", "Operating characteristics",
  ["Synchronous motor", "Power–angle equation", "Drives ↗ from Power Electronics", "Synchronous motor ↗ from Synchronous Machines"], r"damper|hunting|doubly excited|load angle|power angle|pull.?out"),
 ("s5", "V and inverted-V curves, power-factor improvement", "V and inverted V curves – Power factor improvement",
  [], r"\bv[’'\"]?[\s-]?curves?|inverted v|synchronous condenser|over.?excit|under.?excit|power factor (correction|improvement)"),
 ("s6", "PMSM, BLDC and stepper motors", "PMSM – BLDC – stepper motor",
  ["Stepper motor", "Stepper motor ↗ from Synchronous Machines"], r"stepper|step angle|bldc|brushless|pmsm|permanent magnet synchronous"),
]
# when the sub-topic and keywords say nothing, use the chapter's own item
DEFAULT = {"475": "d3", "497": "t1", "526": "i2", "550": "s4", "572": "i5"}
ORDER = ["d", "t", "i", "s"]
PART = {"d": "DC Machines", "t": "Transformers", "i": "Induction Machines", "s": "Synchronous Machines & Special Motors"}

# protection belongs to Unit 6 (Power Systems)
OTHER = re.compile(r"\brelay|protection|circuit breaker|buchholz", re.I)
