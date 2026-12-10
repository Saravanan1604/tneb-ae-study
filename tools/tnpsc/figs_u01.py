"""Unit 1 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u01-*.svg.   Usage: python3 tools/tnpsc/figs_u01.py [png] [names...]"""
import os, sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'tnpsc-app/img/fig'); os.makedirs(OUT, exist_ok=True)
PNG = 'png' in sys.argv; PREV = '/tmp/claude-0/s/113493049848/scratchpad/fig'
plt.rcParams.update({'mathtext.fontset': 'stix', 'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.linewidth': 1.4,
                     'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False})
NAVY, BLUE, RED, GREEN, ORANGE, PURPLE, GREY, TEAL = '#13265a', '#1d5fc4', '#c62839', '#2e7d32', '#e67e00', '#6d3fc0', '#8a96ab', '#00897b'

def save_fig(fig, name):
    fig.savefig(f'{OUT}/u01-{name}.svg', bbox_inches='tight', transparent=True)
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

def coil(ax, x0, x1, y, c, n=4):
    t = np.linspace(0, n * np.pi, 200); x = np.linspace(x0, x1, 200)
    ax.plot(x, y + 0.22 * np.abs(np.sin(t)), color=c, lw=2.4)

def zigzag(ax, x0, x1, y, c):
    x = np.linspace(x0, x1, 13); yy = y + 0.2 * np.array([0, 1, -1] * 4 + [0])
    ax.plot(x, yy, color=c, lw=2.4)

# ===================== e2: the three passive elements =====================
def elements_vi():
    fig, ax = plt.subplots(figsize=(11, 4.4)); ax.axis('off'); ax.set_xlim(0, 12); ax.set_ylim(0, 4.6)
    cols = [(2, 'RESISTOR  R', RED), (6, 'INDUCTOR  L', BLUE), (10, 'CAPACITOR  C', GREEN)]
    for x, t, c in cols:
        ax.add_patch(FancyBboxPatch((x - 1.85, 0.15), 3.7, 4.25, boxstyle='round,pad=0.02,rounding_size=0.15', fc='white', ec=c, lw=2))
        ax.text(x, 4.05, t, ha='center', color=c, fontsize=12.5, fontweight='bold')
        ax.plot([x - 1.4, x - 0.7], [3.3, 3.3], color=NAVY, lw=2); ax.plot([x + 0.7, x + 1.4], [3.3, 3.3], color=NAVY, lw=2)
    zigzag(ax, 1.3, 2.7, 3.3, RED); coil(ax, 5.3, 6.7, 3.3, BLUE)
    ax.plot([9.9, 9.9], [2.95, 3.65], color=GREEN, lw=3); ax.plot([10.1, 10.1], [2.95, 3.65], color=GREEN, lw=3)
    ax.plot([9.3, 9.9], [3.3, 3.3], color=NAVY, lw=2); ax.plot([10.1, 10.7], [3.3, 3.3], color=NAVY, lw=2)
    rows = [('v = R i', 'v = L di/dt', 'i = C dv/dt'),
            ('P = i²R (heat, lost)', 'W = ½ L i² (stored)', 'W = ½ C v² (stored)'),
            ('DC: same R', 'DC steady: SHORT', 'DC steady: OPEN'),
            ('AC: V, I in phase', 'AC: I lags V by 90°', 'AC: I leads V by 90°'),
            ('X: none (Z = R)', 'X$_L$ = ωL  (∝ f)', 'X$_C$ = 1/ωC  (∝ 1/f)'),
            ('series add', 'series add', 'PARALLEL add'),
            ('', 'i cannot jump', 'v cannot jump')]
    for j, r in enumerate(rows):
        for (x, _, c), txt in zip(cols, r):
            ax.text(x, 2.55 - 0.34 * j, txt, ha='center', fontsize=10.5, color=NAVY if j else c, fontweight='bold' if j in (0, 6) else 'normal')
    save_fig(fig, 'elements-vi')

# ===================== k2: maximum power transfer and efficiency =====================
def max_power():
    Vth, Rth = 10, 5
    RL = np.linspace(0.01, 30, 400); P = Vth**2 * RL / (Rth + RL)**2; eta = RL / (Rth + RL) * 100
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    ax.plot(RL, P, color=RED, lw=2.6); ax.set_xlim(0, 30); ax.set_ylim(0, 6.2)
    axes(ax, 'R$_L$ (Ω)', 'P$_L$ (W)')
    ax.plot([5, 5], [0, 5], ':', color=GREY); ax.plot(5, 5, 'o', color=RED, ms=8)
    ax.text(5.6, 5.45, 'P$_{max}$ = V$_{th}$²/4R$_{th}$ = 100/20 = 5 W\nat R$_L$ = R$_{th}$ = 5 Ω', color=RED, fontsize=10.5)
    ax.text(21, 3.55, 'load power', color=RED, fontsize=11, fontweight='bold')
    b = ax.twinx(); b.plot(RL, eta, '--', color=BLUE, lw=2.2); b.set_ylim(0, 105); b.set_ylabel('efficiency η (%)', color=BLUE)
    b.spines['right'].set_visible(True); b.spines['top'].set_visible(False); b.tick_params(axis='y', colors=BLUE)
    b.plot(5, 50, 's', color=BLUE, ms=7); b.text(6.0, 42, 'η = 50 % at maximum power', color=BLUE, fontsize=10.5)
    b.text(21, 88, 'η = R$_L$/(R$_{th}$ + R$_L$)', color=BLUE, fontsize=10.5)
    ax.text(15, 0.4, 'V$_{th}$ = 10 V, R$_{th}$ = 5 Ω', color=NAVY, fontsize=10.5)
    save_fig(fig, 'max-power')

# ===================== a3: power-factor correction with a shunt capacitor =====================
def pf_correction():
    P = 10; Q1 = P * np.tan(np.arccos(0.8)); Q2 = P * np.tan(np.arccos(0.95))
    fig, ax = plt.subplots(figsize=(8.6, 4.8)); ax.axis('off'); ax.set_xlim(-0.6, 15.5); ax.set_ylim(-2.0, 8.4); ax.set_aspect('equal')
    arr(ax, (0, 0), (P, 0), NAVY, 2.6); ax.text(P / 2, -0.6, 'P = 10 kW (unchanged)', color=NAVY, ha='center', fontsize=10.5, fontweight='bold')
    arr(ax, (P, 0), (P, Q1), RED, 2.4); arr(ax, (0, 0), (P, Q1), RED, 2.4)
    arr(ax, (0, 0), (P, Q2), GREEN, 2.4)
    ax.annotate('', (P + 1.0, Q2), (P + 1.0, Q1), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.4, mutation_scale=15))
    ax.text(P + 1.25, (Q1 + Q2) / 2, 'Q$_C$ = 4.21 kVAR\nfrom the capacitor', color=BLUE, fontsize=10.5, va='center')
    ax.text(P + 0.2, Q1 + 0.15, 'Q₁ = 7.5 kVAR', color=RED, fontsize=10, va='bottom')
    ax.text(P - 0.3, Q2 + 0.45, 'Q₂ = 3.29', color=GREEN, fontsize=10, ha='right')
    ax.text(3.0, 3.4, 'S₁ = 12.5 kVA\n(pf 0.8)', color=RED, fontsize=10.5, ha='center')
    ax.text(4.6, 0.55, 'S₂ = 10.53 kVA (pf 0.95)', color=GREEN, fontsize=10.5)
    ax.text(0, -1.5, 'Q$_C$ = P (tan φ₁ − tan φ₂) = 10 (0.75 − 0.329) = 4.21 kVAR', color=NAVY, fontsize=11)
    save_fig(fig, 'pf-correction')

# ===================== t1: complete response = forced + natural =====================
def complete_response():
    t = np.linspace(0, 5, 400); x0, xf = 2, 10
    nat = (x0 - xf) * np.exp(-t); tot = xf + nat
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    ax.axhline(0, color='k', lw=1.2)
    ax.plot(t, np.full_like(t, xf), '--', color=GREEN, lw=2.2); ax.plot(t, nat, ':', color=RED, lw=2.6); ax.plot(t, tot, color=NAVY, lw=3)
    ax.set_xlim(0, 5); ax.set_ylim(-9, 12.5); ax.spines['bottom'].set_position(('data', -9))
    axes(ax, 't (in τ)', 'x(t)'); ax.set_xticks([1, 2, 3, 4, 5]); ax.set_xticklabels(['τ', '2τ', '3τ', '4τ', '5τ']); ax.set_yticks([-8, 0, 2, 7.06, 10])
    ax.set_yticklabels(['−8', '0', '2', '7.06', '10'])
    ax.text(3.2, 10.6, 'forced part = x(∞) = 10', color=GREEN, fontsize=10.5)
    ax.text(1.35, -5.2, 'natural part = [x(0⁺) − x(∞)] e^(−t/τ)\n= −8 e^(−t/τ) → dies out to 0', color=RED, fontsize=10.5)
    ax.text(2.1, 6.0, 'total x(t) = 10 − 8 e^(−t/τ)', color=NAVY, fontsize=11, fontweight='bold')
    ax.plot(0, 2, 'o', color=ORANGE, ms=8); ax.text(0.1, 0.6, 'x(0⁺) = 2', color=ORANGE, fontsize=10.5)
    ax.plot(1, 7.06, 'o', color=NAVY, ms=7); ax.plot([1, 1], [-9, 7.06], ':', color=GREY)
    ax.text(1.1, 4.4, 'at t = τ: 63.2 % of the way\nfrom 2 to 10 → 7.06', color=NAVY, fontsize=9.5)
    save_fig(fig, 'complete-response')

# ===================== t2: series RLC step response, three damping cases =====================
def rlc_damping():
    L, C, V = 1.0, 1.0, 1.0; dt = 1e-3; T = np.arange(0, 14, dt)
    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    for R, c, lab in [(1, RED, 'R = 1 Ω: ζ = 0.5  UNDER-damped (oscillates)'), (2, NAVY, 'R = 2 Ω: ζ = 1  CRITICALLY damped (fastest, no overshoot)'), (4, GREEN, 'R = 4 Ω: ζ = 2  OVER-damped (slow)')]:
        v = i = 0.0; out = []
        for _ in T:
            out.append(v); di = (V - R * i - v) / L; i += di * dt; v += i / C * dt
        ax.plot(T, out, color=c, lw=2.6, label=lab)
    ax.axhline(1, ls='--', color=GREY, lw=1.2); ax.set_xlim(0, 14); ax.set_ylim(0, 1.38)
    axes(ax, 't (s)', 'v$_C$/V')
    ax.text(3.75, 1.2, 'overshoot 16.3 %', color=RED, fontsize=10)
    ax.legend(loc='lower right', fontsize=9.8, frameon=False)
    ax.text(7.6, 1.08, 'L = 1 H, C = 1 F, step of 1 V\ncritical R = 2√(L/C) = 2 Ω\nζ = (R/2)√(C/L)', color=NAVY, fontsize=10.5, va='bottom')
    save_fig(fig, 'rlc-damping')

# ===================== e1: resistance against temperature =====================
def r_vs_temp():
    T = np.linspace(0, 100, 300)
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    ax.plot(T, 1 + 0.0039 * T * 2.2, color=NAVY, lw=2.6); ax.plot(T, np.full_like(T, 1.55), '--', color=GREEN, lw=2.4)
    ax.plot(T, 0.35 + 2.6 * np.exp(-T / 22), color=RED, lw=2.6)
    ax.set_xlim(0, 100); ax.set_ylim(0, 3.2); ax.set_xticks([]); ax.set_yticks([]); axes(ax, 'temperature', 'R')
    ax.text(62, 2.05, 'metal: α > 0 (R rises)', color=NAVY, fontsize=11, fontweight='bold')
    ax.text(55, 1.38, 'manganin, constantan: α ≈ 0', color=GREEN, fontsize=11, fontweight='bold', va='top')
    ax.text(16, 2.75, 'semiconductor, carbon,\nNTC thermistor: α < 0 (R falls)', color=RED, fontsize=11, fontweight='bold')
    save_fig(fig, 'r-vs-temp')

# ===================== t1: RC charging and discharging =====================
def rc_charge():
    t = np.linspace(0, 5, 300)
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ax.plot(t, 1 - np.exp(-t), color=NAVY, lw=2.8); ax.plot(t, np.exp(-t), color=RED, lw=2.8)
    ax.set_xlim(0, 5.2); ax.set_ylim(0, 1.12); axes(ax, 't', 'v$_C$/V')
    ax.set_xticks([1, 2, 3, 4, 5]); ax.set_xticklabels(['τ', '2τ', '3τ', '4τ', '5τ']); ax.set_yticks([0.368, 0.632, 1]); ax.set_yticklabels(['0.368', '0.632', '1'])
    for y, c in ((0.632, NAVY), (0.368, RED)): ax.plot(1, y, 'o', color=c, ms=8); ax.plot([0, 1], [y, y], ':', color=c, lw=1.2)
    ax.plot([1, 1], [0, 0.632], ':', color=GREY, lw=1.2)
    ax.text(2.3, 0.78, 'charging: v = V(1 − e$^{−t/τ}$)', color=NAVY, fontsize=11, fontweight='bold')
    ax.text(2.3, 0.2, 'discharging: v = V e$^{−t/τ}$', color=RED, fontsize=11, fontweight='bold')
    ax.text(3.6, 1.03, 'at 5τ: 99.3 % done', color=GREY, fontsize=10)
    save_fig(fig, 'rc-charge')

ALL = [r_vs_temp, rc_charge, elements_vi, max_power, pf_correction, complete_response, rlc_damping]
if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
