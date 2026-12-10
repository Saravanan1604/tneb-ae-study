"""Unit 9 – Digital Processors and Communication: syllabus items (Notification 14/2026 wording, split into study items),
how each study-site sub-topic maps to them."""
import re

ITEMS = [
 ("p1", "8085 architecture, instruction set and assembly programs", "Architecture of 8085 – Instruction Sets – Assembly Language Programming",
  ["8085 machine cycles & timing diagram", "8085 basics", "8085 flags", "T-states", "8085 interrupts", "Useful instructions",
   "8085 flag bits, groups & clock", "16-bit & rotate instructions"],
  r"8085|accumulator|opcode|instruction|t.?state|machine cycle|fetch|\bflags?\b|interrupt|\btrap\b|\brst\b|\bintr\b|address bus|data bus|\bale\b|stack|assembly|\bxra\b|\bdcr\b|\bmvi\b|\blda\b|\bsta\b|microprocessor"),
 ("p2", "8086 architecture and instruction set", "Architecture of 8086 – Instruction Sets",
  ["8086 basics", "BIU and EU", "Registers", "Flags (9)", "Addressing modes", "Instruction groups", "8086 interrupts", "Minimum / maximum mode"],
  r"8086|segment|\bbiu\b|\beu\b|queue|20.?bit address|minimum mode|maximum mode|addressing mode"),
 ("p3", "8051 microcontroller", "Architecture of 8051 – Instruction Sets",
  ["8051 features", "8051 PSW", "8051 & 8086 quick facts"],
  r"8051|micro.?controller|\bpsw\b|djnz|\bsfr\b|special function|\bmovx\b|\bmovc\b|\brrc\b|clr ?c"),
 ("p4", "Interfacing: 8255 PPI, 8253 timer, 8279 keyboard/display, 8257 DMA", "Interfacing: 8255 PPI, 8253 Timer, 8279 Keyboard/Display, 8257 DMA",
  ["8155 & 8255 addressing", "8255 PPI", "8253/8254 timer", "8279 keyboard/display", "8257 DMA controller"],
  r"8255|\bppi\b|8253|8254|8279|8257|8259|8155|\bdma\b|keyboard|bit set.?reset|\bbsr\b|control word|handshak|programmable (timer|peripheral|interval)"),
 ("p5", "Embedded processors: ARM and PIC basics", "Embedded processors (ARM and PIC basics)",
  ["ARM & PIC basics"],
  r"\barm\b|\bpic\b|embedded|\brisc\b|\bcisc\b|harvard|von.?neumann"),
 ("s1", "Signals and systems: classification, LTI, convolution, sampling", "Signals and systems",
  ["Impulse & sifting property", "Convolution properties", "BIBO stability", "Energy and power signals", "Discrete periodicity", "Even / odd parts",
   "LTI system", "Convolution length", "Sampling theorem", "Signal operations & system properties", "Aliasing & bandwidth of products",
   "Down-/up-sampling in z", "Discrete periodicity & DTFS", "Sampling a periodic signal", "Correlation & power spectral density", "Hilbert transform",
   "All-pass system ↗ from Control Systems", "Exponential Fourier series ↗ from Fourier Series & Transform",
   "Fourier transform ↗ from Fourier Series & Transform", "Standard pairs ↗ from Z-Transform"],
  r"signal|system|convolution|\blti\b|time.?(in)?variant|causal|bibo|periodic|energy|sampl|alias|nyquist|impulse|unit step|fourier|z.?transform|correlation"),
 ("s2", "DFT properties and FFT", "DFT properties – FFT",
  ["Radix-2 FFT (DIT / DIF)", "DFT", "DFT & conjugation properties", "Circular convolution & the DFT", "Radix-2 FFT", "DIT vs DIF"],
  r"\bdft\b|\bfft\b|\bidft\b|butterfly|radix|twiddle|parseval|circular convolution|goertzel|dtmf|decimation.?in|\bdit\b|\bdif\b"),
 ("s3", "FIR and IIR filters: Butterworth, Chebyshev", "FIR and IIR Filters: Butterworth, Chebyshev",
  ["Filter realisation", "Bilinear transformation", "Impulse invariance", "IIR vs FIR", "Butterworth order", "Windows", "Normalized transition width",
   "Analog filter families", "FIR window design", "Chebyshev order", "Filter types from transfer function ↗ from Control Systems"],
  r"filter|butterworth|chebyshev|\bfir\b|\biir\b|bilinear|impulse invariance|window|pass.?band|stop.?band|word length"),
 ("c1", "PCM, delta and adaptive delta modulation, line codes", "Digital Communication: PCM, Adaptive Delta Modulation",
  ["PCM", "Quantization", "Delta modulation", "Adaptive delta modulation", "Line codes, telephony & noise", "Sampling types"],
  r"\bpcm\b|pulse code|quanti[sz]|delta modulation|\badm\b|slope overload|granular|line cod|manchester|bi.?phase|\bnrz|\brz\b|companding|code word|kb/s|modem"),
 ("c2", "FDM and TDM, and the modulation they use", "FDM and TDM",
  ["Modulation", "AM wave", "AM power", "AM efficiency", "Bandwidth", "FDM", "TDM"],
  r"\bfdm\b|\btdm\b|frequency.?division|time.?division|modulat|carrier|sideband|\bam\b|\bssb\b|\bdsb\b|guard band"),
 ("n1", "Network topologies and the 7-layer OSI model", "Network Topologies – 7-layer OSI",
  ["Switching", "OSI & TCP/IP models", "Data link control", "BISYNC, SDLC, HDLC", "Media access (MAC) protocols", "Ethernet & Arcnet", "Network topologies", "Networks"],
  r"topolog|\bosi\b|\blayers?\b|mesh|\bstar\b|bus topology|\bring\b|protocol|\btcp|switching|ethernet|hdlc|sdlc|bisync|\bmac\b|\bbaud|data link|\blan\b|\bwan\b|router"),
 ("n2", "IoT concepts", "IoT concepts",
  ["Topologies & IoT layers", "IoT basics"],
  r"\biot\b|internet of things|perception layer|rfid|zigbee|mqtt|\bsensor"),
]
SB_FIRST = False
KW_ORDER = ["n2", "n1", "c1", "c2", "p5", "p4", "p3", "p2", "p1", "s3", "s2", "s1"]
DEFAULT = {"941": "p1", "953": "p2", "1008": "s1", "1027": "c1", "1042": "s2", "1048": "n1"}
ORDER = ["p", "s", "c", "n"]
PART = {"p": "Processors and interfacing", "s": "Digital signal processing", "c": "Digital communication", "n": "Networks and IoT"}

# analog-only communication topics are not in the Unit 9 syllabus (Digital Communication: PCM, ADM, FDM, TDM)
MOVE_OUT = dict(re=re.compile(r"^(FM|Superheterodyne|Information theory|Shannon capacity|Noise|Antenna|Shot & thermal noise|Pre-emphasis)"
                              r"|frequency modulation|superhet|shannon|entropy|antenna|noise figure|thermal noise|shot noise|pre.?emphasis|capture effect|^(Sum \d+\.|R\d+\.) FM:|channel capacity|^AM vs FM|^Frequency deviation", re.I),
                ids=set(), keep=set())
PIN = {"u941.A19": "p1", "u1027.A7": "c1"}
