"""Unit 7 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u07-*.svg.   Usage: python3 tools/tnpsc/figs_u07.py [png] [names...]"""
import os, sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'tnpsc-app/img/fig'); os.makedirs(OUT, exist_ok=True)
PNG = 'png' in sys.argv; PREV = '/tmp/claude-0/s/113493049848/scratchpad/fig'
plt.rcParams.update({'mathtext.fontset': 'stix', 'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.linewidth': 1.4,
                     'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False})
NAVY, BLUE, RED, GREEN, ORANGE, PURPLE, GREY, TEAL = '#13265a', '#1d5fc4', '#c62839', '#2e7d32', '#e67e00', '#6d3fc0', '#8a96ab', '#00897b'

def save_fig(fig, name):
    fig.savefig(f'{OUT}/u07-{name}.svg', bbox_inches='tight', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); fig.savefig(f'{PREV}/{name}.png', dpi=70, bbox_inches='tight', facecolor='white')
    plt.close(fig)

def axes(ax, xl, yl):
    ax.set_xlabel(xl, loc='right'); ax.set_ylabel(yl, loc='top', rotation=0, labelpad=-10)
    ax.yaxis.set_label_coords(0.0, 1.02)
    ax.plot(1, 0, '>k', transform=ax.transAxes, clip_on=False, ms=6); ax.plot(0, 1, '^k', transform=ax.transAxes, clip_on=False, ms=6)

def box(ax, x, y, w, h, t, c, fs=10.5, bold=True):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', fc='white', ec=c, lw=2))
    ax.text(x, y, t, ha='center', va='center', color=c, fontsize=fs, fontweight='bold' if bold else 'normal')

def arr(ax, p, q, c, lw=2.2, lab='', off=(0, 0.18), fs=9.5, ls='-'):
    ax.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, ls=ls, mutation_scale=15, shrinkA=0, shrinkB=0))
    if lab: ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], lab, color=c, fontsize=fs, ha='center', va='center')

def save_d(d, name):
    d.save(f'{OUT}/u07-{name}.svg', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); d.save(f'{PREV}/{name}.png', dpi=70)

def W(a, b, c='black'): elm.Line().endpoints(a, b).color(c)
def L(xy, t, c='black', fs=12, ha='center'): elm.Label().at(xy).label(t, color=c, fontsize=fs, halign=ha)

# ===================== d2: Zener shunt regulator (Zener REVERSE biased: cathode to the + rail) =====================
def zener_reg():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, lw=1.8)
        elm.SourceV().endpoints((0, 0), (0, 3)); L((-0.9, 1.5), '$V_{in}$', fs=13)
        W((0, 3), (0.6, 3)); elm.Resistor().endpoints((0.6, 3), (3.4, 3)).label('$R_S$').color(NAVY)
        L((2.0, 2.45), '$I_S$ →', NAVY, 12)
        W((3.4, 3), (6.4, 3)); elm.Dot().at((4.0, 3)); elm.Dot().at((5.6, 3))
        elm.Zener().endpoints((4.0, 0), (4.0, 3)).color(RED).label('$V_Z$', loc='bottom')
        elm.Resistor().endpoints((5.6, 3), (5.6, 0)).label('$R_L$', loc='bottom').color(NAVY)
        W((0, 0), (6.4, 0)); elm.Dot().at((4.0, 0)); elm.Dot().at((5.6, 0))
        elm.Dot(open=True).at((6.4, 3)); elm.Dot(open=True).at((6.4, 0)); L((6.9, 1.5), '$V_o = V_Z$', RED, 13)
        L((4.35, 2.1), '$I_Z$ ↓', RED, 11, 'left'); L((5.85, 2.1), '$I_L$ ↓', NAVY, 11, 'left')
        L((4.0, -0.75), 'cathode (bar) to the + rail: the Zener is REVERSE biased', GREY, 11)
    save_d(d, 'zener-reg')

# ===================== d2: capacitor filter after a full-wave rectifier =====================
def cap_filter():
    wt = np.linspace(0, 4 * np.pi, 2000); full = np.abs(np.sin(wt))
    v = np.zeros_like(wt); v[0] = 0; tau = 6.0   # RC in radians of ωt (2πfRC) – chosen to show a clear ripple
    for i in range(1, len(wt)):
        dec = v[i - 1] * np.exp(-(wt[i] - wt[i - 1]) / tau)
        v[i] = max(full[i], dec)
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    ax.plot(wt, full, '--', color=GREY, lw=1.4); ax.plot(wt, v, color=TEAL, lw=2.8)
    ax.set_xlim(0, 4 * np.pi); ax.set_ylim(0, 1.25); axes(ax, 'ωt', 'v'); ax.set_xticks([np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi]); ax.set_xticklabels(['π', '2π', '3π', '4π']); ax.set_yticks([])
    lo = v[(wt > 2.2 * np.pi) & (wt < 3 * np.pi)].min()
    ax.annotate('', (3.0 * np.pi, 1.0), (3.0 * np.pi, lo), arrowprops=dict(arrowstyle='<->', color=RED, lw=1.8))
    ax.text(3.05 * np.pi, (1 + lo) / 2, 'ripple\n$V_{r(p-p)}$', color=RED, fontsize=10.5, va='center')
    ax.text(0.15, 1.12, 'diodes conduct only near each peak; between peaks C discharges into R', color=NAVY, fontsize=10)
    ax.axhline(1, ls=':', color=GREY, lw=1); ax.text(0.1, 0.94, '$V_m$', color=GREY, fontsize=10)
    save_fig(fig, 'cap-filter')

# ===================== o1: inverting and non-inverting amplifiers =====================
def opamp_basic():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, lw=1.8)
        op = elm.Opamp(leads=True).at((3, 0)).anchor('in1').color(NAVY)
        elm.Resistor().endpoints((0.4, op.in1[1]), op.in1).label('$R_1$').color(BLUE); elm.Dot(open=True).at((0.4, op.in1[1])); L((0.0, op.in1[1]), '$V_{in}$', fs=12)
        W(op.in2, (op.in2[0], op.in2[1] - 0.8)); elm.Ground().at((op.in2[0], op.in2[1] - 0.8))
        elm.Line().at(op.in1).up(1.6); p = d.here
        elm.Resistor().right().to((op.out[0] + 0.4, p[1])).label('$R_f$').color(RED); elm.Line().down().toy(op.out[1]); W((op.out[0], op.out[1]), (op.out[0] + 1.0, op.out[1])); elm.Dot().at((op.out[0] + 0.4, op.out[1]))
        L((op.out[0] + 1.5, op.out[1]), '$V_o$', fs=12)
        L((3.6, -3.4), 'Inverting: $V_o = -\\frac{R_f}{R_1} V_{in}$', PURPLE, 13)
        L((3.6, -4.1), '(−) is a virtual ground; $R_{in} = R_1$', GREY, 11)
        x0 = 9.5
        op2 = elm.Opamp(leads=True).at((x0 + 2.6, 0)).anchor('in1').color(NAVY)
        elm.Line().at(op2.in2).left(0.6); elm.Line().down(1.0); elm.Line().left(1.4); elm.Dot(open=True); L((d.here[0] - 0.5, d.here[1]), '$V_{in}$', fs=12)
        elm.Line().at(op2.in1).left(0.6); q = d.here; elm.Resistor().left(1.8).at(q).label('$R_1$').color(BLUE); elm.Line().down(0.6); elm.Ground()
        elm.Line().at(q).up(1.6); r = d.here
        elm.Resistor().right().to((op2.out[0] + 0.4, r[1])).label('$R_f$').color(RED); elm.Line().down().toy(op2.out[1]); W(op2.out, (op2.out[0] + 1.0, op2.out[1])); elm.Dot().at((op2.out[0] + 0.4, op2.out[1]))
        L((op2.out[0] + 1.5, op2.out[1]), '$V_o$', fs=12)
        L((x0 + 3.2, -3.4), 'Non-inverting: $V_o = (1 + \\frac{R_f}{R_1}) V_{in}$', PURPLE, 13)
        L((x0 + 3.2, -4.1), 'very high $R_{in}$; $R_f$ = 0 → voltage follower (gain 1)', GREY, 11)
    save_d(d, 'opamp-basic')

# ===================== g3: 4:1 multiplexer and 2:4 decoder =====================
def mux_decoder():
    fig, ax = plt.subplots(figsize=(10.5, 4.4)); ax.axis('off'); ax.set_xlim(0, 12); ax.set_ylim(0, 5)
    ax.add_patch(Polygon([(1.6, 4.4), (3.0, 3.8), (3.0, 1.2), (1.6, 0.6)], closed=True, fc='#e8f0fc', ec=BLUE, lw=2))
    ax.text(2.3, 2.5, 'MUX\n4 : 1', ha='center', va='center', color=BLUE, fontsize=12, fontweight='bold')
    for k, y in enumerate([3.8, 3.0, 2.2, 1.4]):
        ax.plot([0.7, 1.6], [y, y], color=NAVY, lw=1.8); ax.text(0.6, y, f'I{k}', ha='right', va='center', fontsize=11)
    ax.plot([3.0, 3.8], [2.5, 2.5], color=NAVY, lw=1.8); ax.text(3.9, 2.5, 'Y', va='center', fontsize=12, color=RED, fontweight='bold')
    for x, t in ((2.05, 'S₁'), (2.55, 'S₀')): ax.plot([x, x], [0.85 if x < 2.3 else 1.05, 0.25], color=NAVY, lw=1.8); ax.text(x, 0.05, t, ha='center', fontsize=11)
    ax.text(0.2, 4.75, 'Y = S₁′S₀′I₀ + S₁′S₀I₁ + S₁S₀′I₂ + S₁S₀I₃', color=NAVY, fontsize=10.5)
    ax.add_patch(FancyBboxPatch((6.4, 0.8), 1.6, 3.4, boxstyle='round,pad=0.02,rounding_size=0.1', fc='#f1ebfb', ec=PURPLE, lw=2))
    ax.text(7.2, 2.5, '2 : 4\ndecoder', ha='center', va='center', color=PURPLE, fontsize=12, fontweight='bold')
    for t, y in (('A', 3.3), ('B', 1.7)): ax.plot([5.6, 6.4], [y, y], color=NAVY, lw=1.8); ax.text(5.5, y, t, ha='right', va='center', fontsize=11)
    for k, y in enumerate([3.8, 3.0, 2.2, 1.4]): ax.plot([8.0, 8.8], [y, y], color=NAVY, lw=1.8); ax.text(8.9, y, f'D{k} = ' + ["A′B′", "A′B", "AB′", "AB"][k], va='center', fontsize=11)
    ax.text(5.4, 4.75, 'each output = one minterm; OR the right outputs → any function', color=PURPLE, fontsize=10.5)
    ax.text(0.2, -0.45, 'n select lines → 2ⁿ inputs.   DEMUX = one input sent to the selected output (a decoder with an enable input).', color=GREY, fontsize=10.5)
    save_fig(fig, 'mux-decoder')

# ===================== b3: power-amplifier classes by conduction angle =====================
def amp_classes():
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.0), sharey=True)
    th = np.linspace(0, 2 * np.pi, 400)
    data = [('Class A', 0, RED, '360°', 'η ≤ 25 % (50 % with\ntransformer coupling)'), ('Class AB', -0.25, ORANGE, '180°–360°', 'η between A and B;\nno crossover distortion'),
            ('Class B', 0.0, BLUE, '180°', 'η ≤ 78.5 % (π/4);\npush-pull pair'), ('Class C', 0.5, GREEN, '< 180°', 'η > 90 %;\ntuned RF amplifiers')]
    for ax, (t, cut, c, ang, eff) in zip(axs, data):
        i = np.sin(th); on = i > cut if t != 'Class A' else np.ones_like(th, bool)
        ax.plot(th, i, ':', color=GREY, lw=1.2); ax.plot(th, np.where(on, i if t != 'Class A' else 0.45 + 0.5 * i, np.nan), color=c, lw=2.6)
        if t != 'Class A': ax.axhline(cut, color=c, lw=1, ls='--')
        ax.set_title(t, color=c, fontsize=12, fontweight='bold'); ax.axis('off'); ax.set_ylim(-1.2, 1.25)
        ax.text(np.pi, -1.15, f'conducts {ang}\n{eff}', ha='center', va='top', fontsize=9.5, color=NAVY)
    fig.text(0.5, -0.25, 'solid = collector current; dashed line = bias (cut-off) level. Lower conduction angle → higher efficiency, more distortion.', ha='center', color=GREY, fontsize=10)
    save_fig(fig, 'amp-classes')

# ===================== g5: PROM, PAL, PLA — which array is programmable =====================
def pld_arrays():
    fig, ax = plt.subplots(figsize=(10.5, 3.8)); ax.axis('off'); ax.set_xlim(0, 12); ax.set_ylim(0, 4.4)
    rows = [('PROM', 'fixed', 'programmable', 'AND array = full decoder (all 2ⁿ minterms)'),
            ('PAL', 'programmable', 'fixed', 'cheap, fast; each OR gets a fixed set of AND terms'),
            ('PLA', 'programmable', 'programmable', 'most flexible, slower; shared product terms')]
    for k, (n, a, o, note) in enumerate(rows):
        y = 3.4 - 1.25 * k
        ax.text(0.2, y, n, fontsize=14, fontweight='bold', color=NAVY, va='center')
        for x, lab, st in ((1.6, 'AND array', a), (4.3, 'OR array', o)):
            c = GREEN if st == 'programmable' else GREY
            ax.add_patch(FancyBboxPatch((x, y - 0.4), 2.2, 0.8, boxstyle='round,pad=0.02,rounding_size=0.1', fc='white', ec=c, lw=2.2, ls='-' if st == 'programmable' else '--'))
            ax.text(x + 1.1, y + 0.1, lab, ha='center', fontsize=10.5, color=NAVY); ax.text(x + 1.1, y - 0.22, st, ha='center', fontsize=10, color=c, fontweight='bold')
        arr(ax, (1.0, y), (1.6, y), NAVY, 1.6); arr(ax, (3.8, y), (4.3, y), NAVY, 1.6); arr(ax, (6.5, y), (7.0, y), NAVY, 1.6)
        ax.text(7.15, y, note, fontsize=10, color=GREY, va='center')
    ax.text(0.2, -0.15, 'FPGA: many logic blocks (look-up tables + flip-flops) joined by programmable interconnect; SRAM-based, re-programmable.', fontsize=10.5, color=PURPLE)
    save_fig(fig, 'pld-arrays')

ALL = [zener_reg, cap_filter, opamp_basic, mux_decoder, amp_classes, pld_arrays]
if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
