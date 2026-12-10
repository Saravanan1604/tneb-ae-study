"""Unit 8 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u08-*.svg.   Usage: python3 tools/tnpsc/figs_u08.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u08-{name}.svg', bbox_inches='tight', transparent=True)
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
    d.save(f'{OUT}/u08-{name}.svg', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); d.save(f'{PREV}/{name}.png', dpi=70)

from matplotlib.gridspec import GridSpec

# ===================== d1: device symbols =====================
def devices():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=2)
        cap = lambda x, t, s, c: (d.add(elm.Label().at((x, -1.2)).label(t, color=c, fontsize=13)), d.add(elm.Label().at((x, -1.85)).label(s, color='#333', fontsize=9.5)))
        x = 0
        d += elm.Diode().up().at((x, -0.2)).length(2.6).color(NAVY).label('A', loc='end', ofst=0.15).label('K', loc='start', ofst=0.15)
        cap(x, 'Power diode', 'no control', NAVY)
        x = 3.6
        d += (s := elm.SCR().up().at((x, -0.2)).length(2.6).color(RED))
        d += elm.Label().at(s.end).label('A', ofst=(0, 0.25)); d += elm.Label().at(s.start).label('K', ofst=(0, -0.35)); d += elm.Label().at(s.gate).label('G', ofst=(0.3, 0))
        cap(x, 'SCR', 'gate turns ON only', RED)
        x = 7.2
        d += (t := elm.Triac().up().at((x, -0.2)).length(2.6).color(ORANGE))
        d += elm.Label().at(t.end).label('MT2', ofst=(0, 0.25)); d += elm.Label().at(t.start).label('MT1', ofst=(0, -0.35)); d += elm.Label().at(t.gate).label('G', ofst=(0.3, 0))
        cap(x, 'TRIAC', 'two-way SCR (AC)', ORANGE)
        x = 10.8
        d += (c := elm.Diac().up().at((x, -0.2)).length(2.6).color(PURPLE))
        d += elm.Label().at(c.end).label('MT2', ofst=(0, 0.25)); d += elm.Label().at(c.start).label('MT1', ofst=(0, -0.35))
        cap(x, 'DIAC', 'no gate, fires at $V_{BO}$', PURPLE)
        x = 14.2
        d += (m := elm.NFet(bulk=True).right().reverse().at((x, 1.1)).anchor('gate').color(BLUE))
        d += elm.Label().at(m.drain).label('D', ofst=(0, 0.25)); d += elm.Label().at(m.source).label('S', ofst=(0, -0.35)); d += elm.Label().at(m.gate).label('G', ofst=(-0.3, 0))
        cap(x + 0.9, 'Power MOSFET', 'voltage-controlled, fastest', BLUE)
        x = 18.2
        d += (g := elm.IgbtN().right().at((x, 1.1)).anchor('base').color(GREEN))
        d += elm.Label().at(g.collector).label('C', ofst=(0, 0.25)); d += elm.Label().at(g.emitter).label('E', ofst=(0, -0.35)); d += elm.Label().at(g.base).label('G', ofst=(-0.3, 0))
        cap(x + 0.9, 'IGBT', 'MOS gate + bipolar', GREEN)
        save_d(d, 'devices')

# ===================== c3: DC-DC gain vs D =====================
def dcdc_gain():
    D = np.linspace(0, 0.9, 400); fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.plot(D, D, color=BLUE, lw=2.6); ax.plot(D, 1 / (1 - D), color=RED, lw=2.6); ax.plot(D, D / (1 - D), color=GREEN, lw=2.6)
    ax.text(0.86, 0.25, 'buck: D', color=BLUE, fontsize=12, ha='right')
    ax.text(0.62, 3.4, 'boost: 1/(1 − D)', color=RED, fontsize=12, ha='right')
    ax.text(0.8, 7.6, 'buck-boost: D/(1 − D)\n(output inverted)', color=GREEN, fontsize=12, ha='right')
    ax.axhline(1, color=GREY, ls='--', lw=1); ax.axvline(0.5, color=GREY, ls=':', lw=1)
    ax.plot(0.5, 1, 'o', color=GREEN, ms=7); ax.text(0.03, 8.6, 'D = 0.5: buck-boost |V₀| = V_s, boost = 2V_s', fontsize=10.5, color=NAVY)
    ax.set_xlim(0, 1); ax.set_ylim(0, 10); ax.set_xticks([0, 0.25, 0.5, 0.75, 1]); ax.set_yticks([0, 1, 2, 4, 6, 8, 10])
    axes(ax, 'duty ratio D', '|V₀| / V_s')
    save_fig(fig, 'dcdc-gain')

# ===================== m2: DC drive speed regions =====================
def dc_regions():
    w = np.linspace(0, 2.5, 500); fig, ax = plt.subplots(figsize=(9, 4.2))
    T = np.where(w <= 1, 1, 1 / np.maximum(w, 1e-9)); P = np.where(w <= 1, w, 1)
    ax.plot(w, T, color=RED, lw=2.8, label='torque available'); ax.plot(w, P, color=BLUE, lw=2.8, label='power')
    ax.axvline(1, color=GREY, ls='--', lw=1.2); ax.axvspan(0, 1, color='#e8f0fd', alpha=0.6); ax.axvspan(1, 2.5, color='#fdf0e0', alpha=0.6)
    ax.text(0.5, 1.22, 'armature-voltage control\n(field full, V_a raised)\nconstant torque', ha='center', fontsize=10.5, color=NAVY)
    ax.text(1.75, 1.22, 'field weakening\n(V_a at rated, φ lowered)\nconstant power', ha='center', fontsize=10.5, color='#8a4a00')
    ax.set_xticks([0, 1]); ax.set_xticklabels(['0', 'base speed']); ax.set_yticks([0, 1]); ax.set_yticklabels(['0', 'rated'])
    ax.set_xlim(0, 2.5); ax.set_ylim(0, 1.6); axes(ax, 'speed', ''); ax.legend(frameon=False, loc='lower right', fontsize=11)
    save_fig(fig, 'dc-regions')

# ===================== m3: induction motor V/f and stator-voltage control =====================
def vf_curves():
    R1, R2, X1, X2 = 0.0, 0.25, 0.8, 0.8; f0, V0, ns0 = 50, 1.0, 1.0
    def torque(V, f, n):           # n in per-unit of 50 Hz synchronous speed
        ns = f / f0; s = (ns - n) / ns; s = np.where(np.abs(s) < 1e-6, 1e-6, s); k = f / f0
        return 3 * V ** 2 * R2 / s / (ns * ((R1 + R2 / s) ** 2 + (k * (X1 + X2)) ** 2))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw=dict(wspace=0.28))
    for f, c in [(50, NAVY), (37.5, BLUE), (25, TEAL), (12.5, GREEN)]:
        n = np.linspace(0, f / f0 * 0.999, 600); a1.plot(n, torque(V0 * f / f0, f, n), color=c, lw=2.4, label=f'{f:g} Hz')
    a1.set_title('V/f control: V ∝ f, flux and T_max constant', fontsize=11.5, color=NAVY, fontweight='bold', pad=14)
    a1.legend(frameon=False, fontsize=10, loc='center right'); a1.set_xticks([0, 1]); a1.set_xticklabels(['0', '$n_s$ (50 Hz)']); a1.set_yticks([]); axes(a1, 'speed', 'T')
    a1.set_xlim(0, 1.45)
    n = np.linspace(0, 0.999, 600)
    for V, c in [(1.0, NAVY), (0.8, BLUE), (0.6, TEAL)]:
        a2.plot(n, torque(V, 50, n), color=c, lw=2.4, label=f'V = {V:g} V_rated')
    a2.plot(n, 1.0 * n ** 2 * torque(1, 50, np.array([0.8]))[0] * 0.55 / 0.64 + 0.02, color=RED, lw=2, ls='--', label='fan load ∝ n²')
    a2.set_title('Stator-voltage control: T ∝ V², s_max same', fontsize=11.5, color=NAVY, fontweight='bold', pad=14)
    a2.legend(frameon=False, fontsize=10, loc='upper left', bbox_to_anchor=(0.0, 1.0)); a2.set_xticks([0, 1]); a2.set_xticklabels(['0', '$n_s$']); a2.set_yticks([]); axes(a2, 'speed', 'T')
    a2.set_xlim(0, 1.15)
    save_fig(fig, 'vf')

if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in [devices, dcdc_gain, dc_regions, vf_curves]:
        if not only or f.__name__ in only: f()
