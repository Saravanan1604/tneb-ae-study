"""Unit 2 – Electric and Magnetic Fields: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re

COUPLED = r"coupled coil|coupling|mutual(ly)?.?induct|dot (convention|rule)|reflected impedance"
ITEMS = [
 ("e1", "Coulomb's law, electric field intensity and flux density", "Coulomb's Law – Electric Field Intensity – Electric Flux Density",
  ["Coulomb's law", "Electric field"],
  r"coulomb|point charges?|electric field intensity|field strength|flux density d\b|electric flux density|n/c\b"),
 ("e2", "Gauss's law and divergence", "Gauss's Law – Divergence",
  ["Gauss's law", "Maxwell's equations"],
  r"gauss|divergence|∇\s*·|∇⋅|gaussian surface|enclosed charge|charge enclosed|volume charge density"),
 ("e3", "Field and potential of point, line, plane and spherical charges", "Electric Field and Potential due to Point, Line, Plane and Spherical Charge Distributions",
  ["Potential", "Field of charge distributions", "Charged sphere (radius a)", "Potential of configurations", "Equipotentials & conductors",
   "Current sheet, images & charged sphere"],
  r"potential|equipotential|line charge|sheet of charge|plane charge|surface charge|spherical (charge|shell)|charged sphere|work done|conservative"),
 ("e4", "Dielectrics and capacitance of simple configurations", "Effect of Dielectric Medium – Capacitance of Simple Configurations",
  ["Capacitance of geometries", "Composite & spherical capacitors", "Energy density", "Boundary conditions", "Capacitance configurations", "Energy stored",
   "Magnetisation & polarisation", "Capacitor with a dielectric slab"],
  r"capacit|dielectric|permittivity|polari[sz]ation|energy (density|stored)|boundary|relative permittivity|ε_?r"),
 ("h1", "Magnetic circuits: mmf and reluctance", "Magnetic Circuits – Magneto motive force – Reluctance",
  ["Magnetic circuit", "Magnetic quantities & SI units", "Hysteresis & eddy loss", "Magnetic circuit with air gap", "Parallel magnetic paths", "Leakage & fringing"],
  r"magnetic circuit|reluctance|permeance|mmf|magneto.?motive|air.?gap|toroid|fringing|leakage|hysteresis|b.?h curve|permeability|magneti[sz]ation|tesla|wb/m"),
 ("h2", "Biot–Savart and Ampère's laws", "Biot-Savart's law – Ampere's law",
  ["Biot–Savart law", "Magnetic field of conductors", "Ampère's circuital law", "Helmholtz coil & wire–loop mutual inductance"],
  r"biot|savart|amp[eè]re|circuital|magnetic field intensity|solenoid|current sheet|circular (coil|loop)|infinite(ly long)? (wire|conductor)|curl"),
 ("h3", "Faraday's and Lenz's laws, Fleming's right-hand rule", "Faraday's laws – Lenz's law – Fleming's Right Hand Rule",
  ["Faraday & Lenz"],
  r"faraday|lenz|induced emf|electromagnetic induction|right.?hand rule|flux link|motional emf|blv"),
 ("h4", "Lorentz force, force on conductors, Fleming's left-hand rule", "Fleming's Left Hand Rule – Lorentz force",
  ["Force on conductor & charge", "Force between parallel conductors", "Charges in crossed E and B", "Coupled-coil energy & magnet force"],
  r"lorentz|force on (a )?(conductor|charge|wire)|left.?hand rule|parallel conductors|bil\b|f\s*=\s*q"),
 ("c1", "Self and mutual inductance", "Inductance – Self and Mutual Inductance",
  ["Inductance", "Coupling coefficient & energy", "Loose vs tight coupling"],
  r"inductance|henry|self.?induct|coefficient of coupling|coupling coefficient|\bk\s*=\s*m"),
 ("c2", "Dot convention and coupled circuits", "Dot Convention – Coupled Circuits",
  ["Coupled coils — dot convention", "Series coupled coils", "Parallel coupled coils", "Coupled coils & reflected impedance"],
  r"dot (convention|rule)|coupled (coil|circuit)|series.?(aiding|opposing)|reflected impedance|dotted"),
]
SB_FIRST = True
KW_ORDER = ["c2", "c1", "h4", "h3", "h2", "h1", "e4", "e3", "e2", "e1"]
DEFAULT = {"440": "e1", "468": "e3", "380": "c2"}
ORDER = ["e", "h", "c"]
PART = {"e": "Electrostatics", "h": "Magnetic fields and circuits", "c": "Inductance and coupled circuits"}

# coupled coils are filed under AC circuits (topic 380) on the study site
EXTRA_TOPICS = ["380"]
TAKE = dict(re=re.compile(COUPLED, re.I), ids=set(), keep=set())
# EM waves, skin depth, VSWR, conduction/relaxation and vector potential are not in the 2026 Unit 2 syllabus
WAVES = re.compile(r"EM waves|skin depth|reflection, vswr|wave power|intrinsic impedance|standing wave|conduction, continuity|vector potential", re.I)
MOVE_OUT = dict(re=WAVES, ids={"u440.B59", "u440.B60", "u440.B66", "u440.B67"}, keep=set())
KEEP_OUT_TNPSC = True   # these 4 are TNPSC past questions: keep them in the app, marked 'outside the 2026 syllabus'
# questions whose sub-topic label puts them in the wrong item
PIN = {"u440.B1": "e2", "u440.A11": "e4", "u440.A15": "e1", "u440.B42": "e1", "u440.A39": "h2", "u440.A40": "h2", "u440.B54": "e3"}
PLACE = []
