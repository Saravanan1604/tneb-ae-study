"""Unit 8 – Power Electronics and Drives: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re

ITEMS = [
 ("d1", "Thyristor family: power diode, SCR, DIAC, TRIAC, GTO – triggering and commutation", "Power semiconductor devices – Power Diode, DIAC, SCR, TRIAC, GTO",
  ["SCR basics", "Commutation of thyristors", "Triggering circuits (UJT)", "Minimum gate pulse width (inductive load)", "IGCT", "Thyristor commutation classes",
   "SCR turn-on time", "Device ratings & blocking layer", "TRIAC, DIAC & GTO", "Series & parallel operation of devices",
   "Diode conduction loss & turn-off clamp", "Diode reverse recovery ↗ from Analog Electronics — Diodes & Rectifiers"],
  r"\bscr|thyristor|triac|diac|\bgto|igct|latching|holding current|commutation|dv/dt|di/dt|snubber|\bujt|trigger|gate pulse|diode|turn.?off time|turn.?on time|reverse recovery|delay time|break.?over"),
 ("d2", "MOSFET and IGBT", "Power semiconductor devices – MOSFET, IGBT",
  ["Composite switches", "Device comparison & soft switching"],
  r"mosfet|igbt|\bbjt\b|transistor|gate.?source|insulated gate"),
 ("c1", "AC to DC converters: uncontrolled and controlled rectifiers, performance parameters", "Single and Three Phase AC to DC Converters – uncontrolled and controlled rectifiers – performance parameters",
  ["1-φ full converter", "1-φ half-wave controlled", "1-φ semi-converter", "3-φ half-wave", "3-φ full converter", "Converter input current (ripple-free Id)",
   "Converter input-current harmonics", "Effect of source inductance (overlap)", "Harmonic measures", "Rectifier rms & RL-load controllers", "PWM rectifier",
   "Half-wave rectifier ↗ from Analog Electronics — Diodes & Rectifiers", "RMS & average (sine) ↗ from AC Circuits",
   "AC power with peak values & harmonics ↗ from AC Circuits"],
  r"rectifier|converter|firing angle|semi.?converter|dual converter|overlap|source inductance|freewheel|form factor|ripple factor|displacement factor|input power factor|pulse converter|\bthd\b"),
 ("c2", "AC to AC converters: AC voltage controllers and cycloconverters", "AC to AC converters",
  ["AC voltage controller"],
  r"ac voltage controller|ac.?to.?ac|ac.?ac|cyclo|integral cycle|on.?off control"),
 ("c3", "SMPS: buck, boost and buck-boost converters, switching losses", "SMPS – buck, boost and buck-boost – switching losses",
  ["Choppers (DC–DC)", "Buck ripple", "Buck converter ripple & peak switch current", "Boost & buck-boost currents", "Switching losses",
   "Buck converter CCM/DCM boundary", "Boost converter CCM boundary", "Ćuk converter", "Interleaved converters & PWM type"],
  r"chopper|buck|boost|smps|switch.?mode|switched.?mode|duty|dc.?dc|step.?(up|down)|[cć]uk|ideal switch s\b|switching loss|on.?state loss|conduction loss"),
 ("i1", "Inverters: voltage control, PWM and harmonic elimination", "Inverters – Voltage control – PWM – harmonic elimination",
  ["Single-phase inverter", "3-φ inverter (180° mode)", "Square-wave inverter with pure L load", "Inverter output formulas", "Series resonant inverter",
   "3-φ inverter: 180° vs 120°", "PWM indices", "SPWM output", "PWM types", "Harmonic elimination", "Other converters"],
  r"inverter|\bpwm|pulse.?width modulat|single.?pulse|multiple.?pulse|harmonic elimination|modulation index|\bvsi\b|\bcsi\b|180°|120°|square.?wave"),
 ("i2", "UPS", "UPS",
  ["UPS types", "UPS backup time", "UPS rating"],
  r"\bups\b|uninterrupt|battery|batteries|backup"),
 ("m1", "Electrical drives: load torque characteristics, four-quadrant operation and braking", "Electrical drives – load torque characteristics",
  ["Drives", "Motor braking", "Motor–load dynamics", "Load torque types", "Four-quadrant operation"],
  r"load torque|quadrant|braking|regenerat|plugging|torque.?speed|\bfan\b|\bpump|inertia|motor.?load|drive"),
 ("m2", "DC drives: converter and chopper fed", "DC drives – Converter/Chopper fed dc motor drives",
  ["Converter-fed DC drive", "Chopper-fed DC drive"],
  r"dc motor|armature|separately excited|series motor|back emf|chopper.?fed|converter.?fed|ward.?leonard"),
 ("m3", "AC drives: induction motor (stator voltage, V/f) and synchronous motor drives", "AC drives – induction motor drives – stator voltage control and V/f control – synchronous motor drives",
  ["Induction motor drives", "Synchronous motor drive"],
  r"induction motor|ac motor|v/f|stator voltage|slip power|synchronous motor|rotor resistance|kramer|scherbius"),
]
SB_FIRST = False
KW_ORDER = ["m3", "m2", "m1", "i2", "c2", "i1", "c3", "c1", "d2", "d1"]
DEFAULT = {"961": "c1", "998": "i1"}
ORDER = ["d", "c", "i", "m"]
PART = {"d": "Power semiconductor devices", "c": "Converters", "i": "Inverters and UPS", "m": "Electrical drives"}

PIN = {"u961.A3": "d1", "u961.A4": "d1", "u961.A14": "i1", "u961.A15": "d1", "u961.A16": "d1", "u961.A17": "d1", "u961.A18": "d2", "u961.A19": "d2",
       "u961.A20": "d2", "u961.A25": "c1", "u961.A28": "c1", "u961.A34": "m2", "u961.A35": "c3", "u961.A38": "i1", "u961.A39": "i1", "u961.A45": "i2",
       "u961.A51": "m2", "u961.A52": "d1", "u961.A54": "i1", "u961.A55": "i1", "u961.B2": "c3", "u961.B29": "d2", "u961.B37": "m2", "u961.B59": "m2",
       "u961.B62": "c3", "u961.B63": "c3", "u961.B64": "c3", "u961.B91": "c2", "u961.B100": "c1", "u961.B108": "i1", "u961.B110": "i1", "u961.B107": "c1"}
