"""Unit 10 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u10-*.svg.   Usage: python3 tools/tnpsc/figs_u10.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u10-{name}.svg', bbox_inches='tight', transparent=True)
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
    d.save(f'{OUT}/u10-{name}.svg', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); d.save(f'{PREV}/{name}.png', dpi=70)

from matplotlib.gridspec import GridSpec
def blank(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis('off'); return fig, ax

def dbl(ax, p, q, c=NAVY, lw=2):
    ax.annotate('', q, p, arrowprops=dict(arrowstyle='<|-|>', color=c, lw=lw, mutation_scale=13, shrinkA=0, shrinkB=0))

def rect(ax, x, y, w, h, t, c, fc='white', fs=10.5, sub=''):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.02,rounding_size=0.1', fc=fc, ec=c, lw=2))
    ax.text(x, y + (0.17 if sub else 0), t, ha='center', va='center', color=c, fontsize=fs, fontweight='bold')
    if sub: ax.text(x, y - 0.22, sub, ha='center', va='center', color='#333', fontsize=fs - 1.5)

# ===================== s1: solar spectrum =====================
def spectrum():
    h, c, k, T = 6.626e-34, 3e8, 1.381e-23, 5778
    l = np.linspace(0.1, 3.0, 1500) * 1e-6; B = 1 / (l ** 5 * (np.exp(h * c / (l * k * T)) - 1)); B = B / B.max()
    um = l * 1e6; fig, ax = plt.subplots(figsize=(10, 4.2))
    for a, b_, col, name in [(0.1, 0.4, PURPLE, 'ultraviolet'), (0.4, 0.7, GREEN, 'visible'), (0.7, 3.0, RED, 'infrared')]:
        m = (um >= a) & (um <= b_); ax.fill_between(um[m], B[m], color=col, alpha=0.22)
        ax.text((a + min(b_, 1.6)) / 2 if name != 'infrared' else 1.5, 0.06 if name != 'visible' else 0.5, name, ha='center', color=col, fontsize=12, fontweight='bold')
    ax.plot(um, B, color=NAVY, lw=2.5)
    ax.annotate('peak ≈ 0.5 µm', (0.5, 1.0), (1.1, 0.92), color=NAVY, fontsize=11, arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=1.3))
    ax.text(2.95, 0.55, 'outside the atmosphere:\nsolar constant ≈ 1367 W/m²\n≈ 99 % of the energy\nlies below 4 µm', ha='right', fontsize=11, color='#333')
    ax.set_xlim(0.1, 3.0); ax.set_ylim(0, 1.12); ax.set_yticks([]); ax.set_xticks([0.4, 0.7, 1, 2, 3])
    axes(ax, 'wavelength (µm)', 'spectral\nirradiance')
    save_fig(fig, 'spectrum')

# ===================== s2: PV I–V and P–V =====================
def pv_iv():
    Vt, n, Ns = 0.02585, 1.3, 36; I0, Isc = 1e-7, 5.0
    V = np.linspace(0, 23, 3000)
    def I(G=1.0, dT=0):
        il = Isc * G * (1 + 0.0005 * dT); vt = Vt * (1 + dT / 298) * n * Ns; i0 = I0 * (1 + dT / 298) ** 3 * np.exp(1.12 / (Vt * n) * dT / (298 + dT))
        return np.clip(il - i0 * (np.exp(V / vt) - 1), 0, None)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw=dict(wspace=0.32))
    i = I(); p = V * i; k = np.argmax(p); voc = V[np.argmax(i <= 0)]
    a1.plot(V, i, color=BLUE, lw=2.6, label='I–V'); b = a1.twinx(); b.plot(V, p, color=RED, lw=2.6, label='P–V')
    a1.add_patch(plt.Rectangle((0, 0), V[k], i[k], fc=GREEN, alpha=0.18, ec=GREEN))
    a1.plot(V[k], i[k], 'o', color=GREEN, ms=7); b.plot(V[k], p[k], 'o', color=RED, ms=7)
    b.annotate('MPP: dP/dV = 0', (V[k], p[k]), (V[k] - 10, p[k] * 1.25), color=RED, fontsize=10.5, arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.2))
    a1.text(V[k] / 2, i[k] / 2, '$V_{mp} I_{mp}$', ha='center', color=GREEN, fontsize=12)
    ff = p[k] / (voc * Isc)
    a1.text(1, 0.6, f'FF = $V_{{mp}}I_{{mp}}/(V_{{oc}}I_{{sc}})$ ≈ {ff:.2f}', fontsize=10.5, color=GREEN)
    a1.set_xticks([0, V[k], voc]); a1.set_xticklabels(['0', '$V_{mp}$', '$V_{oc}$']); a1.set_yticks([0, Isc]); a1.set_yticklabels(['0', '$I_{sc}$'])
    b.set_yticks([]); b.set_ylim(0, p[k] * 1.35); a1.set_ylim(0, Isc * 1.35); a1.set_xlim(0, 24)
    for s in ('top', 'right'): b.spines[s].set_visible(False)
    a1.text(1, Isc * 1.05, 'I–V (blue)   P–V (red)', fontsize=10.5, color=NAVY)
    axes(a1, 'V', 'I')
    for G, c in [(1.0, NAVY), (0.6, BLUE), (0.3, TEAL)]:
        a2.plot(V, I(G), color=c, lw=2.3, label=f'{int(G * 1000)} W/m², 25 °C')
    a2.plot(V, I(1.0, 35), color=RED, lw=2.3, ls='--', label='1000 W/m², 60 °C')
    a2.legend(frameon=False, fontsize=10, loc='lower left'); a2.set_ylim(0, Isc * 1.35); a2.set_xlim(0, 24); a2.set_xticks([]); a2.set_yticks([])
    a2.set_title('Light raises $I_{sc}$; heat lowers $V_{oc}$', fontsize=11.5, color=NAVY, fontweight='bold'); axes(a2, 'V', 'I')
    save_fig(fig, 'pv-iv')

# ===================== w1: wind power curve =====================
def wind_curve():
    v = np.linspace(0, 30, 1000); fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw=dict(wspace=0.28))
    pa = 0.5 * 1.226 * v ** 3
    a1.plot(v, pa, color=NAVY, lw=2.6, label='available ½ρv³'); a1.plot(v, pa * 16 / 27, color=RED, lw=2.4, ls='--', label='Betz maximum (16/27 = 59.3 %)')
    a1.plot(10, 613, 'o', color=NAVY, ms=7); a1.text(10.6, 560, '10 m/s: 613 W/m²', fontsize=10.5, color=NAVY)
    a1.plot(10, 363, 'o', color=RED, ms=7); a1.text(10.6, 300, '363 W/m²', fontsize=10.5, color=RED)
    a1.set_xlim(0, 16); a1.set_ylim(0, 2000); a1.legend(frameon=False, fontsize=10, loc='upper left'); a1.set_xticks([0, 5, 10, 15]); a1.set_yticks([0, 500, 1000, 1500, 2000])
    a1.set_title('Power density ∝ v³', fontsize=11.5, color=NAVY, fontweight='bold'); axes(a1, 'v (m/s)', 'W/m²')
    vc, vr, vo = 3.5, 12, 25; P = np.where(v < vc, 0, np.where(v < vr, (v ** 3 - vc ** 3) / (vr ** 3 - vc ** 3), np.where(v < vo, 1, 0)))
    a2.plot(v, P, color=GREEN, lw=2.8)
    for x, t in [(vc, 'cut-in'), (vr, 'rated'), (vo, 'cut-out')]: a2.axvline(x, color=GREY, ls=':', lw=1.2); a2.text(x, 1.12, t, ha='center', fontsize=10.5, color=NAVY)
    a2.text(18.5, 0.85, 'pitch control\nholds rated power', ha='center', fontsize=10, color='#333')
    a2.set_xlim(0, 30); a2.set_ylim(0, 1.25); a2.set_xticks([vc, vr, vo]); a2.set_xticklabels(['3–4', '11–13', '25']); a2.set_yticks([0, 1]); a2.set_yticklabels(['0', 'rated'])
    a2.set_title('Turbine power curve', fontsize=11.5, color=NAVY, fontweight='bold'); axes(a2, 'v (m/s)', 'P')
    save_fig(fig, 'wind-curve')

# ===================== b1: fuel cell =====================
def fuelcell():
    fig, ax = blank(10.5, 5.2, (0, 12), (0, 7))
    ax.add_patch(plt.Rectangle((3.0, 1.2), 1.4, 4.2, fc='#dfe9f7', ec=BLUE, lw=2)); ax.text(3.7, 3.3, 'anode\n(−)', ha='center', va='center', color=BLUE, fontsize=11, fontweight='bold')
    ax.add_patch(plt.Rectangle((4.4, 1.2), 3.2, 4.2, fc='#fff4dc', ec=ORANGE, lw=2)); ax.text(6.0, 4.9, 'electrolyte\n(PEM: polymer membrane)', ha='center', va='center', color='#8a4a00', fontsize=10.5)
    ax.add_patch(plt.Rectangle((7.6, 1.2), 1.4, 4.2, fc='#fde3e6', ec=RED, lw=2)); ax.text(8.3, 3.3, 'cathode\n(+)', ha='center', va='center', color=RED, fontsize=11, fontweight='bold')
    arr(ax, (4.6, 3.0), (7.4, 3.0), ORANGE, lw=2.4); ax.text(6.0, 3.35, 'H⁺ ions', ha='center', color=ORANGE, fontsize=12, fontweight='bold')
    arr(ax, (1.0, 3.3), (2.9, 3.3), BLUE); ax.text(1.0, 3.7, 'H₂ in', color=BLUE, fontsize=12, fontweight='bold')
    arr(ax, (11.0, 3.8), (9.1, 3.8), RED); ax.text(10.1, 4.2, 'O₂ (air) in', color=RED, fontsize=12, fontweight='bold', ha='center')
    arr(ax, (9.1, 2.2), (11.0, 2.2), TEAL); ax.text(10.1, 1.7, 'H₂O + heat out', color=TEAL, fontsize=11, ha='center')
    ax.plot([3.7, 3.7, 5.4], [5.4, 6.4, 6.4], color=NAVY, lw=2); ax.plot([6.6, 8.3, 8.3], [6.4, 6.4, 5.4], color=NAVY, lw=2)
    ax.add_patch(plt.Rectangle((5.4, 6.1), 1.2, 0.6, fc='white', ec=NAVY, lw=2)); ax.text(6.0, 6.4, 'load', ha='center', va='center', color=NAVY, fontsize=10.5)
    arr(ax, (4.2, 6.4), (5.3, 6.4), NAVY, lw=1.8); ax.text(4.75, 6.7, 'e⁻', ha='center', color=NAVY, fontsize=12)
    ax.text(3.7, 0.6, 'H₂ → 2H⁺ + 2e⁻', ha='center', fontsize=11.5, color=BLUE)
    ax.text(8.3, 0.6, '½O₂ + 2H⁺ + 2e⁻ → H₂O', ha='center', fontsize=11.5, color=RED)
    save_fig(fig, 'fuelcell')

# ===================== b3: Ragone plot =====================
def ragone():
    from matplotlib.patches import Ellipse
    fig, ax = plt.subplots(figsize=(9, 5)); ax.set_xscale('log'); ax.set_yscale('log')
    R = [('electrolytic\ncapacitor', 0.003, 0.1, 1e4, 1e6, PURPLE), ('super-\ncapacitor', 1, 10, 1e3, 2e4, BLUE), ('lead-acid', 25, 45, 50, 400, ORANGE),
         ('Li-ion', 90, 250, 300, 3000, RED), ('fuel cell', 300, 1500, 5, 100, GREEN)]
    for name, e1, e2, p1, p2, c in R:
        ex, py = np.sqrt(e1 * e2), np.sqrt(p1 * p2)
        ax.add_patch(Ellipse((np.log10(ex), np.log10(py)), np.log10(e2 / e1) + 0.25, np.log10(p2 / p1) + 0.25, transform=ax.transData, fc=c, alpha=0.25, ec=c, lw=2))
        ax.text(np.log10(ex), np.log10(py), name, ha='center', va='center', color=c, fontsize=11, fontweight='bold')
    ax.set_xscale('linear'); ax.set_yscale('linear')
    ax.set_xlim(-3, 3.6); ax.set_ylim(0, 6.5)
    ax.set_xticks(range(-3, 4)); ax.set_xticklabels([f'$10^{{{k}}}$' for k in range(-3, 4)]); ax.set_yticks(range(0, 7)); ax.set_yticklabels([f'$10^{{{k}}}$' for k in range(0, 7)])
    ax.text(-2.9, 0.3, 'typical ranges (log scales)', fontsize=10, color='#555')
    axes(ax, 'specific energy (Wh/kg)', 'specific power (W/kg)')
    save_fig(fig, 'ragone')

# ===================== e2: hybrid EV architectures + V2G =====================
def hybrid():
    fig, ax = blank(11.5, 5.6, (0, 13), (0, 7.4))
    ax.text(3.0, 7.0, 'Series hybrid', ha='center', fontsize=12.5, fontweight='bold', color=NAVY)
    rect(ax, 1.2, 5.8, 1.9, 0.8, 'Engine', GREY, fs=10); rect(ax, 3.5, 5.8, 1.9, 0.8, 'Generator', TEAL, fs=10)
    rect(ax, 1.2, 4.3, 1.9, 0.8, 'Battery', GREEN, fs=10); rect(ax, 3.5, 4.3, 1.9, 0.8, 'Motor', BLUE, fs=10); rect(ax, 5.4, 4.3, 1.2, 0.8, 'Wheels', NAVY, fs=10)
    arr(ax, (2.15, 5.8), (2.55, 5.8), NAVY, lw=1.6); arr(ax, (3.5, 5.4), (3.5, 4.7), NAVY, lw=1.6); arr(ax, (2.15, 4.3), (2.55, 4.3), NAVY, lw=1.6); arr(ax, (4.45, 4.3), (4.8, 4.3), NAVY, lw=1.6)
    ax.text(3.0, 3.5, 'only the motor drives the wheels', ha='center', fontsize=10, color='#333')
    ax.text(9.6, 7.0, 'Parallel hybrid', ha='center', fontsize=12.5, fontweight='bold', color=NAVY)
    rect(ax, 7.8, 5.8, 1.9, 0.8, 'Engine', GREY, fs=10); rect(ax, 7.8, 4.3, 1.9, 0.8, 'Battery', GREEN, fs=10); rect(ax, 10.0, 4.3, 1.7, 0.8, 'Motor', BLUE, fs=10)
    rect(ax, 12.1, 5.05, 1.4, 0.8, 'Wheels', NAVY, fs=10)
    arr(ax, (8.75, 5.8), (11.4, 5.25), NAVY, lw=1.6); arr(ax, (8.75, 4.3), (9.15, 4.3), NAVY, lw=1.6); arr(ax, (10.85, 4.3), (11.4, 4.85), NAVY, lw=1.6)
    ax.text(9.9, 3.5, 'engine AND motor both drive the wheels', ha='center', fontsize=10, color='#333')
    rect(ax, 2.5, 1.4, 2.6, 1.0, 'Grid', NAVY, fs=11); rect(ax, 6.5, 1.4, 2.6, 1.0, 'Two-way charger', PURPLE, fs=10.5); rect(ax, 10.5, 1.4, 2.6, 1.0, 'EV battery', GREEN, fs=11)
    arr(ax, (3.85, 1.65), (5.15, 1.65), BLUE, lw=2); arr(ax, (7.85, 1.65), (9.15, 1.65), BLUE, lw=2); ax.text(6.5, 2.2, 'G2V: charging (off-peak)', ha='center', color=BLUE, fontsize=10.5)
    arr(ax, (9.15, 1.15), (7.85, 1.15), RED, lw=2); arr(ax, (5.15, 1.15), (3.85, 1.15), RED, lw=2); ax.text(6.5, 0.35, 'V2G: battery feeds the grid at peak (demand-side management)', ha='center', color=RED, fontsize=10.5)
    save_fig(fig, 'hybrid')

# ===================== e1: smart grid =====================
def smartgrid():
    fig, ax = blank(11, 5.2, (0, 12), (0, 6.6))
    rect(ax, 6, 3.3, 2.8, 1.2, 'Control centre', NAVY, sub='SCADA, EMS, analytics')
    nodes = [(1.6, 5.4, 'Power plants', GREY), (6.0, 5.9, 'Solar & wind', ORANGE), (10.4, 5.4, 'Storage', GREEN),
             (1.6, 1.2, 'Homes: smart meters', BLUE), (6.0, 0.7, 'Industry (DSM)', PURPLE), (10.4, 1.2, 'EVs (V2G)', TEAL)]
    for x, y, t, c in nodes:
        rect(ax, x, y, 2.7, 0.8, t, c, fs=10.5)
        p = np.array([x, y]); q = np.array([6, 3.3]); dv = q - p; L = np.hypot(*dv); u = dv / L
        a = p + u * 0.75; b = q - u * (0.85 if abs(u[0]) < 0.5 else 1.15)
        dbl(ax, tuple(a), tuple(b), GREY, lw=1.8)
    ax.text(6, 0.0, 'Two-way power AND two-way data: sensing, automation, self-healing, and room for distributed renewables', ha='center', fontsize=10, color='#333')
    save_fig(fig, 'smartgrid')

# ===================== r2: microhydel with SEIG and IGC =====================
def microhydel():
    fig, ax = blank(11, 3.8, (0, 12.5), (0, 4.4))
    rect(ax, 1.3, 2.6, 2.0, 1.0, 'Water turbine', BLUE, fs=10.5, sub='run-of-river')
    rect(ax, 4.3, 2.6, 2.2, 1.0, 'Induction gen.', NAVY, fs=10.5, sub='self-excited')
    rect(ax, 4.3, 0.7, 2.2, 0.8, 'Capacitor bank', ORANGE, fs=10, sub='')
    rect(ax, 8.0, 3.4, 2.6, 0.8, 'Consumer load', GREEN, fs=10.5)
    rect(ax, 8.0, 1.7, 2.6, 0.8, 'IGC + dump load', RED, fs=10.5)
    arr(ax, (2.3, 2.6), (3.15, 2.6), NAVY, lw=1.8); ax.text(2.72, 2.9, 'shaft', ha='center', fontsize=9.5, color='#333')
    ax.plot([4.3, 4.3], [2.1, 1.1], color=ORANGE, lw=2); ax.text(4.5, 1.6, 'excitation (Q)', fontsize=9.5, color=ORANGE)
    arr(ax, (5.45, 2.8), (6.65, 3.4), NAVY, lw=1.8); arr(ax, (5.45, 2.4), (6.65, 1.7), NAVY, lw=1.8)
    ax.text(11.0, 2.55, 'load + dump = constant\n→ speed, f and V\nstay constant', ha='center', fontsize=10.5, color=RED)
    save_fig(fig, 'microhydel')

if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in [spectrum, pv_iv, wind_curve, fuelcell, ragone, hybrid, smartgrid, microhydel]:
        if not only or f.__name__ in only: f()
