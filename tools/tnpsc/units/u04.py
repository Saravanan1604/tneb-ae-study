"""Unit 4 – Control Systems: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re

ITEMS = [
 ("m1", "Mathematical models and transfer functions", "Mathematical Modelling of Physical Systems – Transfer Function",
  ["Filter types from transfer function", "Zeros at infinity & units of gain", "Standard test inputs", "Tacho feedback & analogies", "Analogous systems & modal form"],
  r"transfer function|analog(ous|y)|mechanical system|pneumatic|hydraulic|thermal system|force.?voltage|force.?current|impulse response|laplace|test (input|signal)"),
 ("m2", "Block diagrams and signal-flow graphs (Mason's rule)", "Block Diagrams and Signal Flow Graphs and their Reduction using Mason's Rule",
  ["Closed-loop transfer function", "Mason's gain formula", "Signal-flow graph — self-loop", "Unity feedback & G(s)", "Sensitivity"],
  r"block diagram|signal.?flow|mason|forward path|non.?touching|loop gain|closed.?loop transfer|feedback (path|loop)|sensitivity|summing point|take.?off"),
 ("t1", "Time response of first- and second-order systems", "Time Domain Analysis of LTI Systems",
  ["First-order system", "Standard 2nd-order system", "Time-domain specs", "Damping ratio from peak overshoot", "First-order time specs & similarity transform",
   "Disturbances, dominant poles & NMP", "TNEB 2018 Q79 worked"],
  r"damping|overshoot|settling|rise time|peak time|natural frequency|time constant|first.?order|second.?order|underdamped|overdamped|critically damped|transient|dominant pole"),
 ("t2", "Steady-state errors for different inputs", "Errors for Different Type of Inputs",
  ["Error constants", "Steady-state error", "Final-value form of ess", "Type and order"],
  r"steady.?state error|error constant|\bk[pva]\b|type.?[0-2]|\btype of\b|final value"),
 ("s1", "Stability and the Routh–Hurwitz criterion", "Stability Criteria for Feedback Systems – Routh-Hurwitz Array",
  ["Routh–Hurwitz", "Routh shortcuts"],
  r"routh|hurwitz|stab(le|ility)|characteristic equation|marginal|right half|sustained oscillation"),
 ("s2", "Root locus", "Root Locus",
  ["Root locus rules", "Root locus — departure & complementary"],
  r"root locus|asymptote|centroid|breakaway|break.?in|angle of departure|branches"),
 ("f1", "Frequency response: Bode and Nyquist plots", "Frequency Domain Analysis – Nyquist Plot and Bode Plot",
  ["Frequency response", "Bode plot slopes", "Bode slope in dB/octave", "Polar plot shape", "Polar plot of a type-1 system", "Nyquist criterion",
   "Nyquist contour & governors", "All-pass system", "Closed-loop bandwidth (2nd order)"],
  r"bode|nyquist|polar plot|frequency response|db/dec|db/oct|corner frequency|resonan|bandwidth|all.?pass|m.?circle"),
 ("f2", "Gain margin and phase margin", "Gain and Phase Margin",
  ["Gain & phase margin"],
  r"gain margin|phase margin|crossover"),
 ("c1", "Compensators and P, PI, PD, PID controllers", "Compensator Design – PI, PD and PID Controllers",
  ["Compensators", "PID controller", "Lead/lag maximum phase frequency", "Proportional (P) control", "Integral (PI) control", "Derivative (PD) control", "PID control"],
  r"compensat|lead|lag network|phase.?lag|phase.?lead|\bpid\b|\bpi\b|\bpd\b|controller|derivative (control|action)|integral (control|action)|proportional"),
 ("v1", "State-variable formulation, eigenvalues and eigenvectors", "State Variable formulation – Eigen values and Eigen vectors",
  ["State space", "State equations", "Phase-variable (companion) form", "Transfer function from state space"],
  r"state (space|variable|equation|model)|phase.?variable|companion|canonical|jordan|eigen|state matrix|modal"),
 ("v2", "State-transition matrix: free and forced responses", "state transition matrix – free and forced responses",
  ["State transition matrix", "State-transition matrix", "eAt by Cayley–Hamilton", "Free (zero-input) response", "Forced response & total solution"],
  r"transition matrix|e\^?\s*at|φ\(t\)|cayley|zero.?input|free response|forced response|solution of the state"),
 ("v3", "Controllability and observability", "controllability and observability",
  ["Controllability & observability", "Controllability (Kalman)", "Observability (Kalman)", "Pole-zero cancellation"],
  r"controllab|observab|kalman|pole.?zero cancel"),
]
SB_FIRST = True
KW_ORDER = ["v3", "v2", "v1", "c1", "f2", "f1", "s2", "s1", "t2", "t1", "m2", "m1"]
DEFAULT = {"767": "m2", "800": "v1"}
ORDER = ["m", "t", "s", "f", "c", "v"]
PART = {"m": "Models and block diagrams", "t": "Time-domain analysis", "s": "Stability and root locus", "f": "Frequency-domain analysis",
        "c": "Controllers and compensators", "v": "State-variable analysis"}

# sampled-data systems, pole placement and observers are beyond the 2026 Unit 4 syllabus
MOVE_OUT = dict(re=re.compile(r"pulse transfer|sampled data|discrete stability|pole placement|observer", re.I), ids=set(), keep=set())
# questions whose sub-topic label puts them in the wrong item
PIN = {"u767.A7": "t1", "u767.B9": "m1", "u767.A23": "f1", "u767.A71": "v3", "u767.B11": "s1"}
PLACE = []
