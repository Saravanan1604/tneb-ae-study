"""Unit 3 – Measurements and Instrumentation: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re
from u07 import ADC

ITEMS = [
 ("m1", "Units, standards, characteristics and errors", "Units and Standards – Static and Dynamic Characteristics – Types of Errors – Error Analysis",
  ["Errors", "Error combination", "Statistics of readings"],
  r"error|accuracy|precision|resolution|sensitivity|standard|calibrat|static characteristic|dynamic characteristic|linearity|drift|dead zone|threshold|fidelity|reproducib|repeatab|si unit|dimension|probable|standard deviation|signal.?to.?noise"),
 ("m2", "Indicating instruments: measuring current and voltage", "Measurement of Current, Voltage – Indicating instruments",
  ["PMMC instrument", "Moving iron instrument", "Ammeter shunt", "Voltmeter multiplier", "Instrument names & shunts", "Electrostatic voltmeter & phantom loading",
   "Potentiometer range"],
  r"pmmc|moving.?coil|moving.?iron|d'arsonval|ammeter|voltmeter|shunt|multiplier|swamping|damping|controlling torque|deflecting torque|electrostatic|hot.?wire|rectifier instrument|ayrton|potentiometer|indicating instrument|sphere gap"),
 ("m3", "Measurement of power, power factor and energy", "Measurement of Power, Power factor and Energy",
  ["Electrodynamometer", "Wattmeter measuring reactive power", "Energy meter", "Wattmeter connection & special meters", "Electronic (static) energy meter",
   "Maximum demand indicator (MDI)", "Power factor meter & frequency meter", "Scenario: suspected meter tampering", "CRO & wattmeter refinements",
   "RMS of any waveform ↗ from AC Circuits", "Three-voltmeter / three-ammeter method ↗ from AC Circuits"],
  r"wattmeter|energy meter|watt.?hour|kwh|power factor meter|frequency meter|maximum demand|reactive power|\bvar\b|blondel|creep|induction type|tri.?vector|meter constant|measurement of power|three.?voltmeter|three.?ammeter"),
 ("m4", "Measurement of R, L, C and frequency: bridges", "Measurement of Resistance, Inductance, Capacitance and Frequency – Bridge Measurements",
  ["Wheatstone bridge", "Maxwell's inductance–capacitance bridge", "Schering bridge", "Wien bridge", "De Sauty bridge", "Hay, Owen, Anderson & Kelvin double bridges",
   "Resistance ranges", "Bridge sensitivity & ohmmeters"],
  r"bridge|wheatstone|kelvin|maxwell|\bhay|anderson|schering|wien|de sauty|owen|heaviside|campbell|megger|ohmmeter|insulation resistance|earth resistance|loss of charge|galvanometer|q.?meter"),
 ("m5", "Instrument transformers", "Instrument Transformers",
  ["Instrument transformers", "CT core materials & synchrophasors", "Scenario: CT secondary open on load", "CT-operated metering & multiplying factor"],
  r"current transformer|potential transformer|\bct\b|\bpt\b|instrument transformer|ratio error|phase.?angle error|burden|voltage transformer"),
 ("e1", "Electronic instruments: multimeters, true-RMS meters, spectrum and power-quality analysers",
  "Electronic Measuring Instruments – Multimeters – True RMS meter – Spectrum Analyzer – Power Quality Analyser",
  ["Digital instruments", "Digital voltmeters", "True-RMS meter", "Crest factor & form factor", "Spectrum analyzer", "Wave / distortion analyzer", "Power-quality analyzer"],
  r"multimeter|digital voltmeter|\bdvm\b|\bdmm\b|true.?rms|crest factor|spectrum analy|wave analy|distortion analy|harmonic analy|power.?quality|power analy|frequency counter|signal generator|function generator|electronic (measuring )?instrument"),
 ("e2", "Recorders, oscilloscopes, DSO and LED/LCD displays",
  "Recording Instruments – X-Y Recorder – Magnetic Recorders – Digital Data Recorder – Oscilloscopes – DSO – LED and LCD Display",
  ["CRO / Lissajous", "CRO deflection sensitivity", "Recorders", "Digital data recorder / data logger", "Digital storage oscilloscope (DSO)", "Displays"],
  r"\bcro\b|oscillo|\bdso\b|lissajous|time.?base|sweep|deflection sensitivity|recorder|magnetic tape|\bled\b|\blcd\b|display|seven.?segment|data logger|nematic|pulse generator"),
 ("t1", "Transducers: temperature, pressure, flow, displacement, acceleration, noise",
  "Transducers (temperature, pressure, flow-rate, displacement, acceleration, noise level)",
  ["Transducers", "Temperature transducers", "Pressure transducers", "Flow transducers", "Displacement & acceleration", "Strain gauge bridge", "Noise measurement",
   "Materials & transducer facts"],
  r"transducer|thermocouple|thermistor|\brtd\b|resistance thermometer|strain gauge|gauge factor|lvdt|piezo|pressure|flow|displacement|acceleromet|bourdon|bellows|diaphragm|hall effect|tachogenerator|pyrometer|noise level|sound level|encoder"),
 ("t2", "Data acquisition, A/D and D/A converters, data transmission", "Data Acquisition Systems – A/D and D/A Converters – Data Transmission Systems",
  ["Data acquisition system (DAS)", "Sample-and-hold", "ADC types & conversion time", "DAC", "Data transmission / telemetry", "DAC / ADC",
   "Codes, shifts & ADC speed ↗ from Digital Electronics", "Ripple counter speed & DAC resolution"],
  r"\badc\b|\bdac\b|\ba/d\b|\bd/a\b|analog.?to.?digital|digital.?to.?analog|successive.?approx|dual.?slope|flash|r.?2r|weighted resistor|sample.?and.?hold|data acquisition|\bdas\b|telemetry|data transmission|quanti[sz]"),
 ("t3", "PLC, smart meters and grid measurement", "PLC – smart meters",
  ["PLC", "Smart meter"],
  r"\bplc\b|programmable logic controller|ladder (logic|diagram)|smart meter|\bami\b|advanced metering|\bpmu\b|phasor measurement|synchrophasor|scada"),
]
SB_FIRST = True
KW_ORDER = ["t3", "t2", "m5", "m4", "m3", "e2", "e1", "m2", "t1", "m1"]
DEFAULT = {"807": "m1", "838": "e1", "913": "t2"}
ORDER = ["m", "e", "t"]
PART = {"m": "Measuring instruments", "e": "Electronic instruments, recorders and displays", "t": "Transducers and data systems"}

# A/D–D/A converters, PLC and LCD questions are filed under Digital Electronics (topic 913) on the study site
EXTRA_TOPICS = ["913"]
TAKE = dict(re=ADC, ids={"u913.A55", "u913.A56", "u913.A57"}, keep=set())
# questions whose sub-topic label puts them in the wrong item
PIN = {"u807.A72": "m2", "u807.A56": "m2", "u807.A52": "m2", "u807.A71": "t1", "u807.A54": "e2", "u807.A51": "e2", "u807.B43": "e2",
       "u807.B45": "e2", "u807.A39": "e2", "u807.A18": "e1", "u807.A47": "e1", "u807.A48": "e1", "u807.A50": "e1", "u807.A46": "t3",
       "u807.B44": "t2", "u807.A16": "m4", "u807.A19": "m4", "u913.A55": "t3", "u913.A56": "e2", "u913.A57": "e2"}
PLACE = []
