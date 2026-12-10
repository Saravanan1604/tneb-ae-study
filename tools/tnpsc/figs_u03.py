"""Unit 3 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u03-*.svg.   Usage: python3 tools/tnpsc/figs_u03.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u03-{name}.svg', bbox_inches='tight', transparent=True)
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
    d.save(f'{OUT}/u03-{name}.svg', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); d.save(f'{PREV}/{name}.png', dpi=70)

def W(a, b, c='black'): elm.Line().endpoints(a, b).color(c)
def L(xy, t, c='black', fs=12, ha='center'): elm.Label().at(xy).label(t, color=c, fontsize=fs, halign=ha)


# ===================== m1: accuracy versus precision =====================
def accuracy_precision():
    rng = np.random.default_rng(7)
    cases = [('accurate and precise', (0, 0), 0.12, GREEN), ('precise, not accurate', (0.85, 0.75), 0.12, ORANGE),
             ('accurate, not precise', (0, 0), 0.75, BLUE), ('neither', (-0.7, 0.8), 0.6, RED)]
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.2))
    for ax, (t, c, s, col) in zip(axs, cases):
        for r, fc in [(2, '#eef2fa'), (1.4, '#dfe7f7'), (0.8, '#c9d6f2'), (0.25, '#13265a')]:
            ax.add_patch(plt.Circle((0, 0), r, fc=fc, ec=NAVY, lw=1))
        p = rng.normal(0, 1, (7, 2)) * s + np.array(c)
        ax.plot(p[:, 0], p[:, 1], 'o', ms=7, mfc=col, mec='white', mew=1.2)
        ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(t, color=col, fontsize=12, fontweight='bold')
    fig.text(0.5, 0.0, 'centre = true value · accuracy = closeness to the true value · precision = closeness of readings to each other',
             ha='center', color=GREY, fontsize=10.5)
    save_fig(fig, 'accuracy-precision')

# ===================== m5: CT in series, PT in parallel =====================
def ct_pt():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.8)
        elm.SourceSin().endpoints((0, 0), (0, 5)); L((-0.75, 2.5), 'supply', GREY, 11, 'right')
        W((0, 5), (2, 5)); elm.Inductor2(loops=1).endpoints((2, 5), (3.4, 5)).color(RED)
        W((3.4, 5), (12, 5)); W((0, 0), (12, 0))
        W((2.1, 4.55), (3.3, 4.55), NAVY); W((2.1, 4.45), (3.3, 4.45), NAVY)
        elm.Inductor2(loops=3).endpoints((3.4, 4.0), (2, 4.0)).color(RED)
        W((3.4, 4.0), (4.6, 4.0)); W((2, 4.0), (2, 2.4)); W((2, 2.4), (4.6, 2.4))
        elm.MeterA().endpoints((4.6, 4.0), (4.6, 2.4)).color(RED)
        L((2.7, 5.75), 'CT 1000/5 A', RED, 12); L((3.1, 1.75), 'primary in SERIES (1 turn)', RED, 10.5)
        L((3.1, 1.2), 'secondary → ammeter (5 A)', RED, 10.5)
        elm.Dot().at((7, 5)); elm.Dot().at((7, 0))
        W((7, 5), (7, 4.2)); elm.Inductor2(loops=4).endpoints((7, 4.2), (7, 1.7)).color(BLUE); W((7, 1.7), (7, 0))
        W((7.45, 4.1), (7.45, 1.8), NAVY); W((7.55, 4.1), (7.55, 1.8), NAVY)
        elm.Inductor2(loops=3).endpoints((8.0, 1.7), (8.0, 4.2)).color(BLUE)
        W((8.0, 4.2), (9.4, 4.2)); W((8.0, 1.7), (9.4, 1.7)); elm.MeterV().endpoints((9.4, 4.2), (9.4, 1.7)).color(BLUE)
        L((8.2, 5.75), 'PT 11 kV/110 V', BLUE, 12); L((7.75, 0.85), 'primary in PARALLEL', BLUE, 10.5, 'left')
        elm.Resistor().endpoints((12, 5), (12, 0)).label('load', loc='bottom').color(NAVY)
        L((5.8, -0.8), 'Never open a CT secondary on load: no back-mmf → huge flux → dangerous voltage. Short it first.', RED, 11)
    save_d(d, 'ct-pt')

# ===================== e2: CRO – sawtooth on X, signal on Y =====================
def cro_sweep():
    fig = plt.figure(figsize=(11, 3.4))
    a1 = fig.add_axes([0.03, 0.18, 0.28, 0.62]); a2 = fig.add_axes([0.36, 0.18, 0.28, 0.62]); a3 = fig.add_axes([0.70, 0.08, 0.28, 0.84])
    t = np.linspace(0, 2.2, 1000); saw = np.where((t % 1.1) < 1.0, (t % 1.1) / 1.0, 1 - ((t % 1.1) - 1.0) / 0.1) * 2 - 1
    a1.plot(t, saw, color=ORANGE, lw=2.4); axes(a1, 't', '$v_x$'); a1.set_xticks([]); a1.set_yticks([])
    a1.set_title('X plates: sawtooth sweep', color=ORANGE, fontsize=12, fontweight='bold')
    a1.text(0.05, 0.75, 'ramp = trace', color=NAVY, fontsize=10); a1.text(1.75, -0.92, 'fly-back (blanked)', color=GREY, fontsize=9, ha='center')
    a2.plot(t, np.sin(2 * np.pi * t / 1.1), color=TEAL, lw=2.4); axes(a2, 't', '$v_y$'); a2.set_xticks([]); a2.set_yticks([])
    a2.set_title('Y plates: signal (sine)', color=TEAL, fontsize=12, fontweight='bold')
    a3.add_patch(FancyBboxPatch((-1.1, -1.1), 2.2, 2.2, boxstyle='round,pad=0.02,rounding_size=0.15', fc='#0d1b2a', ec=NAVY, lw=2))
    for g in np.linspace(-1, 1, 5): a3.plot([g, g], [-1, 1], color='#2f4a66', lw=0.8); a3.plot([-1, 1], [g, g], color='#2f4a66', lw=0.8)
    x = np.linspace(-1, 1, 400); a3.plot(x, 0.75 * np.sin(np.pi * (x + 1)), color='#39ff88', lw=2.4)
    a3.set_xlim(-1.2, 1.2); a3.set_ylim(-1.2, 1.2); a3.set_aspect('equal'); a3.axis('off')
    a3.set_title('screen: one cycle (f_sweep = f_signal)', color=NAVY, fontsize=11, fontweight='bold')
    save_fig(fig, 'cro-sweep')

# ===================== t1: LVDT =====================
def lvdt():
    fig = plt.figure(figsize=(11, 3.8))
    a = fig.add_axes([0.0, 0.0, 0.5, 1.0]); a.set_xlim(0, 10); a.set_ylim(0, 6); a.axis('off')
    for x0, lab, c in [(1.2, '$S_1$', RED), (3.9, 'P', BLUE), (6.6, '$S_2$', RED)]:
        a.add_patch(FancyBboxPatch((x0, 2.3), 2.2, 1.6, boxstyle='round,pad=0.02,rounding_size=0.1', fc='white', ec=c, lw=2, hatch='///'))
        a.text(x0 + 1.1, 4.25, lab, ha='center', color=c, fontsize=14, fontweight='bold')
    a.add_patch(FancyBboxPatch((3.0, 2.9), 4.0, 0.4, boxstyle='round,pad=0.01', fc=GREY, ec=NAVY, lw=1.5))
    a.text(5.0, 1.75, 'soft-iron core (moves)', ha='center', color=NAVY, fontsize=11)
    arr(a, (5.6, 1.2), (7.2, 1.2), NAVY); arr(a, (4.4, 1.2), (2.8, 1.2), NAVY)
    a.text(5.0, 5.1, 'P: AC excitation · $S_1$, $S_2$ in series opposition', ha='center', color=NAVY, fontsize=11)
    a.text(5.0, 0.4, '$V_o = V_{S1} - V_{S2}$', ha='center', color=RED, fontsize=14)
    b = fig.add_axes([0.58, 0.16, 0.4, 0.72]); x = np.linspace(-1, 1, 400); y = np.abs(np.tanh(2.2 * x))
    b.plot(x, y, color=TEAL, lw=2.6); b.axvline(0, color=GREY, lw=1, ls=':'); b.set_xticks([0]); b.set_xticklabels(['null']); b.set_yticks([])
    b.spines['left'].set_position(('data', -1)); axes(b, 'core displacement', '$|V_o|$')
    b.text(-0.55, 0.85, 'phase 180°', color=RED, fontsize=11, ha='center'); b.text(0.55, 0.85, 'phase 0°', color=GREEN, fontsize=11, ha='center')
    b.text(0, 0.45, 'linear\nrange', color=NAVY, fontsize=10, ha='center')
    save_fig(fig, 'lvdt')

# ===================== t2: 4-bit R-2R ladder DAC =====================
def r2r_dac():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.8)
        xs = [2, 4.5, 7, 9.5]
        W((0.5, 4), (xs[0], 4)); elm.Resistor().endpoints((0.5, 4), (0.5, 0.6)).label('2R', loc='bottom').color(GREY)
        elm.Ground().at((0.5, 0.6))
        for i, x in enumerate(xs):
            elm.Dot().at((x, 4))
            elm.Resistor().endpoints((x, 4), (x, 1.2)).label('2R', loc='bottom').color(BLUE)
            elm.Dot(open=True).at((x, 1.2)); L((x, 0.6), f'$b_{i}$', BLUE, 13)
            if i < 3: elm.Resistor().endpoints((x, 4), (xs[i + 1], 4)).label('R').color(NAVY)
        W((xs[3], 4), (11, 4)); elm.Dot(open=True).at((11, 4)); L((11.3, 4.0), '$V_{out}$', RED, 13, 'left')
        L((2, 0.0), 'LSB', GREY, 10); L((9.5, 0.0), 'MSB', GREY, 10)
        L((5.8, -0.8), 'each 2R leg goes to $V_{ref}$ when its bit is 1, to ground when 0', GREY, 11)
        L((5.8, -1.5), '$V_{out} = V_{ref}\\,(8b_3 + 4b_2 + 2b_1 + b_0)/16$   (unloaded)', RED, 12)
    save_d(d, 'r2r-dac')

ALL = [accuracy_precision, ct_pt, cro_sweep, lvdt, r2r_dac]

if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
