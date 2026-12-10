"""Unit 10 – Renewable Energy Sources and Storage Devices: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them. The TNPSC questions sit in topic 580 (filed with Unit 6 on the study site) and 1055."""
import re
from u06 import RENEW

ITEMS = [
 ("r1", "Renewable energy: sources and features", "Renewable Energy – Sources and Features",
  ["Renewable energy — potentials & features", "Energy yield"],
  r"renewable|non.?conventional|mnre|tidal|geothermal|biomass|biogas|potential|inexhaustible|regenerative|remote areas"),
 ("r2", "Microhydel (small hydro) and self-excited induction generators", "Microhydel",
  ["Small hydro & self-excited induction generator", "Micro-hydro"],
  r"small hydro|micro.?hydel|micro.?hydro|mini.?hydro|\bshps?\b|\bigc\b|induction generator controller|self.?excited"),
 ("s1", "Solar radiation spectrum and its measurement", "Solar Radiation Spectrum – Radiation Measurement",
  ["Solar radiation"],
  r"solar radiation|radiation|pyranometer|pyrheliometer|sunshine recorder|solar constant|spectrum|spectral|wavelength|diffuse|albedo|zenith|altitude angle|slope|hour angle|declination|langley|insolation|solar energy (received|reaching)"),
 ("s2", "Solar PV cell: principle, types and characteristics", "Solar Photovoltaic Cell – principle – types",
  ["Solar PV cell & module", "PV cell equation", "Open-circuit voltage", "Fill factor", "PV efficiency", "Series / parallel PV"],
  r"\bpv\b|photovolt|solar cell|solar panel|solar module|fill factor|open.?circuit voltage|short.?circuit current|mono.?crystal|poly.?crystal|amorphous|thin film|silicon|band.?gap"),
 ("s3", "MPPT for solar PV", "Solar PV – MPPT",
  ["MPPT methods", "MPPT"],
  r"mppt|maximum power point|perturb|incremental conductance|\bp&o\b|fscc|fractional"),
 ("w1", "Wind energy: power in the wind, components and turbine types", "Wind Energy – components – turbine types",
  ["Wind power & Betz limit", "Wind power", "Betz limit", "Tip-speed ratio", "HAWT vs VAWT"],
  r"\bwinds?\b|windmill|betz|power coefficient|tip.?speed|solidity|hawt|vawt|darrieus|savonius|blade|nacelle|gear ?box|aerodynamic|momentum"),
 ("w2", "Wind: site selection, generator types, MPPT and grid connection", "Wind – MPPT – Site Selection – Types of Wind Generators",
  ["Wind turbines & wind farms", "Wind generators", "Wind MPPT"],
  r"site|wind farm|penetration|grid.?connected wind|integration|short circuit impedance|dfig|doubly|pmsg|wind generator|local winds|surface wind|breeze"),
 ("e1", "Smart grid", "smart grid",
  ["Smart grid", "Deregulation, smart grid & DSM"],
  r"smart grid|smart meter|demand.?side|\bdsm\b|micro.?grid|\bami\b"),
 ("e2", "Electric vehicles, V2G and G2V", "Electric vehicles – V2G and G2V",
  ["Electric & hybrid vehicles", "EV & grid", "EV range"],
  r"electric vehicle|\bevs?\b|hybrid|v.?2.?g|g.?2.?v|vehicle.?to|grid.?to.?vehicle|plug.?in|charging station"),
 ("b1", "Fuel cells", "Fuel Cells",
  ["Fuel cells", "Fuel cell"],
  r"fuel cell|electrolysis|\bpem|proton exchange|sofc|pafc|phosphoric|alkaline fuel"),
 ("b2", "Batteries: types and characteristics", "Batteries – types and characteristics",
  ["Batteries & electrolysis", "Battery energy", "SOC & DOD", "Battery efficiency", "Peukert's law", "Battery types"],
  r"batter|lead.?acid|li.?ion|lithium|ni.?cd|nickel|ampere.?hour|\bah\b|state of charge|\bsoc\b|\bdod\b|depth of discharge|peukert"),
 ("b3", "Supercapacitors and the Ragone plot", "Super Capacitors",
  ["Energy storage (Ragone plot)", "Energy vs power density", "Supercapacitor"],
  r"super.?cap|ultra.?cap|ragone|electrolytic capac|double.?layer|power density|specific energy"),
]
SB_FIRST = False
KW_ORDER = ["b3", "b2", "b1", "e2", "e1", "s3", "r2", "w2", "w1", "s2", "s1", "r1"]
DEFAULT = {"607": "s2", "614": "w1", "621": "b2", "580": "r1", "1055": "e2"}
ORDER = ["r", "s", "w", "e", "b"]
PART = {"r": "Renewable sources and microhydel", "s": "Solar energy", "w": "Wind energy", "e": "Smart grid and electric vehicles",
        "b": "Fuel cells, batteries and supercapacitors"}

# topic 580 is Power Systems on the study site: take only its renewable questions (Unit 6 removes the same set)
EXTRA_TOPICS = ["580", "1055"]
TAKE = dict(re=RENEW, ids={"u580.B4", "u580.A51", "u580.A52"}, keep={"u580.A50", "u580.A53", "u580.A54"})
PIN = {"u580.A9": "r1", "u580.A12": "r1", "u580.B20": "r1", "u580.A25": "s1", "u580.B29": "s1", "u580.A28": "s1", "u580.B4": "s2",
       "u580.A19": "w2", "u580.A24": "w2", "u580.A20": "w1", "u580.A21": "w1", "u580.A22": "w1", "u580.A52": "e2", "u580.A51": "e1",
       "u1055.A2": "b2", "u1055.B1": "b2", "u580.A48": "r2", "u580.A17": "w2",
       "u580.A37": "s3", "u580.A38": "s3", "u580.B32": "s2", "u580.A16": "w2", "u580.B21": "w1", "u580.B23": "w1"}
