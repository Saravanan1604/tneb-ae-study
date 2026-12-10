"""Unit 4 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u04-*.svg.   Usage: python3 tools/tnpsc/figs_u04.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u04-{name}.svg', bbox_inches='tight', transparent=True)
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
    d.save(f'{OUT}/u04-{name}.svg', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); d.save(f'{PREV}/{name}.png', dpi=70)

from matplotlib.gridspec import GridSpec

def step2(z, wn, t):
    if z < 1:
        wd = wn * np.sqrt(1 - z * z); ph = np.arccos(z)
        return 1 - np.exp(-z * wn * t) / np.sqrt(1 - z * z) * np.sin(wd * t + ph)
    if z == 1: return 1 - np.exp(-wn * t) * (1 + wn * t)
    r = np.sqrt(z * z - 1); s1, s2 = -wn * (z - r), -wn * (z + r)
    return 1 + (s2 * np.exp(s1 * t) - s1 * np.exp(s2 * t)) / (s1 - s2)

# ===================== t1: second-order step response =====================
def step_2nd():
    t = np.linspace(0, 12, 1500); fig, ax = plt.subplots(figsize=(10, 4.4))
    for z, c in [(0.2, RED), (0.5, ORANGE), (1.0, GREEN), (2.0, NAVY)]:
        ax.plot(t, step2(z, 1, t), color=c, lw=2.4, label=f'ζ = {z:g}' + {0.2: '  (under-damped)', 1.0: '  (critical)', 2.0: '  (over-damped)'}.get(z, ''))
    ax.axhline(1, color=GREY, lw=1, ls='--')
    z = 0.5; wd = np.sqrt(1 - z * z); tp = np.pi / wd; mp = np.exp(-np.pi * z / wd)
    ax.plot(tp, 1 + mp, 'o', color=ORANGE, ms=7); ax.plot([tp, tp], [0, 1 + mp], color=ORANGE, lw=1, ls=':')
    arr(ax, (tp + 2.4, 1.55), (tp + 0.12, 1 + mp + 0.02), ORANGE, lw=1.4)
    ax.text(tp + 2.5, 1.55, f'ζ = 0.5: $M_p$ = {100 * mp:.1f} % at $t_p = \\pi/\\omega_d$', color=ORANGE, fontsize=11, va='center')
    ax.text(tp, -0.12, '$t_p$', color=ORANGE, ha='center', fontsize=12)
    ax.legend(frameon=False, fontsize=11, loc='lower right'); axes(ax, 'time (×1/ω_n)', 'c(t)')
    ax.set_ylim(0, 1.8); ax.set_xlim(0, 12); ax.set_xticks([]); ax.set_yticks([1]); ax.set_yticklabels(['1'])
    save_fig(fig, 'step-2nd')

# ===================== f1: Bode plot of 1/(1 + sT) =====================
def bode_first():
    w = np.logspace(-2, 2, 600); mag = -10 * np.log10(1 + w ** 2); ph = -np.degrees(np.arctan(w)); asy = np.where(w < 1, 0, -20 * np.log10(w))
    fig, (a, b) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
    a.semilogx(w, asy, color=RED, lw=1.6, ls='--', label='asymptotes'); a.semilogx(w, mag, color=NAVY, lw=2.6, label='exact')
    a.plot(1, -3.01, 'o', color=NAVY, ms=7); a.text(1.25, -1.0, '−3 dB at the corner ω = 1/T', color=NAVY, fontsize=11)
    a.text(12, -14, '−20 dB/decade', color=RED, fontsize=12, fontweight='bold'); a.text(0.012, 2.0, '0 dB (flat)', color=GREY, fontsize=11)
    a.set_ylabel('dB'); a.set_ylim(-42, 6); a.legend(frameon=False, loc='lower left', fontsize=10.5); a.grid(alpha=0.25, which='both')
    b.semilogx(w, ph, color=TEAL, lw=2.6); b.plot(1, -45, 'o', color=TEAL, ms=7); b.text(1.25, -40, '−45° at ω = 1/T', color=TEAL, fontsize=11)
    b.text(0.012, -80, '0° at low ω, −90° at high ω', color=GREY, fontsize=11)
    b.set_ylabel('phase (°)'); b.set_ylim(-95, 5); b.set_yticks([0, -45, -90]); b.grid(alpha=0.25, which='both')
    b.set_xticks([0.01, 0.1, 1, 10, 100]); b.set_xticklabels(['0.01/T', '0.1/T', '1/T', '10/T', '100/T']); b.set_xlabel('ω (log scale)')
    fig.suptitle('G(s) = 1/(1 + sT)', color=NAVY, fontsize=13, fontweight='bold', y=0.98)
    save_fig(fig, 'bode-first')

# ===================== s1: pole position decides stability =====================
def s_plane():
    fig = plt.figure(figsize=(11, 4.6)); gs = GridSpec(2, 3, figure=fig, width_ratios=[1.25, 1, 1], wspace=0.35, hspace=0.6)
    a = fig.add_subplot(gs[:, 0]); a.axhline(0, color='k', lw=1.2); a.axvline(0, color='k', lw=1.2)
    a.axvspan(-3, 0, color='#e7f4ea', zorder=0); a.axvspan(0, 1.5, color='#fde3e6', zorder=0)
    a.text(-2.9, 1.3, 'left half:\nSTABLE', color=GREEN, fontsize=11, fontweight='bold'); a.text(0.12, 1.3, 'right\nhalf:\nUN-\nSTABLE', color=RED, fontsize=10, fontweight='bold')
    cases = [('real pole −2', [(-2, 0)], NAVY, lambda t: np.exp(-2 * t)), ('−0.5 ± j3', [(-0.5, 3), (-0.5, -3)], GREEN, lambda t: np.exp(-0.5 * t) * np.cos(3 * t)),
             ('±j3 (on the axis)', [(0, 3), (0, -3)], ORANGE, lambda t: np.cos(3 * t)), ('+0.3 ± j3', [(0.3, 3), (0.3, -3)], RED, lambda t: np.exp(0.3 * t) * np.cos(3 * t))]
    for i, (lab, ps, c, f) in enumerate(cases):
        for p in ps: a.plot(*p, 'x', color=c, ms=12, mew=3)
        b = fig.add_subplot(gs[i // 2, 1 + i % 2]); t = np.linspace(0, 8, 600); b.plot(t, f(t), color=c, lw=2.2); b.axhline(0, color=GREY, lw=0.8)
        b.set_title(lab, color=c, fontsize=11, fontweight='bold'); b.set_xticks([]); b.set_yticks([])
    a.set_xlim(-3, 1.5); a.set_ylim(-4, 4); a.set_xlabel('σ'); a.set_ylabel('jω', rotation=0); a.set_xticks([-2, -0.5, 0, 0.3]); a.set_xticklabels(['−2', '', '0', '']); a.set_yticks([])
    a.set_title('closed-loop poles in the s-plane', color=NAVY, fontsize=11.5, fontweight='bold')
    save_fig(fig, 's-plane')

# ===================== f2: gain and phase margin on a Bode plot =====================
def margins():
    w = np.logspace(np.log10(0.3), np.log10(5), 800); G = 5 / (1 + 1j * w) ** 3; m = 20 * np.log10(abs(G)); ph = -3 * np.degrees(np.arctan(w))
    wgc = np.sqrt(5 ** (2 / 3) - 1); wpc = np.sqrt(3); pm = 180 - 3 * np.degrees(np.arctan(wgc)); gm = -20 * np.log10(5 / 8)
    fig, (a, b) = plt.subplots(2, 1, figsize=(9, 6.2), sharex=True)
    a.semilogx(w, m, color=NAVY, lw=2.6); a.axhline(0, color=GREY, lw=1.2)
    a.axvline(wgc, color=GREEN, lw=1, ls=':'); a.axvline(wpc, color=RED, lw=1, ls=':')
    mpc = 20 * np.log10(5 / 8); a.annotate('', (wpc, 0), (wpc, mpc), arrowprops=dict(arrowstyle='<->', color=RED, lw=2, mutation_scale=9, shrinkA=0, shrinkB=0))
    a.text(wpc * 1.08, mpc / 2, f'GM = {gm:.1f} dB', color=RED, fontsize=11.5, fontweight='bold', va='center')
    a.text(wgc * 0.95, 12, f'$\\omega_{{gc}}$ = {wgc:.2f}', color=GREEN, fontsize=11, ha='right'); a.set_ylabel('|GH| (dB)'); a.set_ylim(-16, 16); a.grid(alpha=0.25, which='both')
    b.semilogx(w, ph, color=TEAL, lw=2.6); b.axhline(-180, color=GREY, lw=1.2)
    b.axvline(wgc, color=GREEN, lw=1, ls=':'); b.axvline(wpc, color=RED, lw=1, ls=':')
    phg = -3 * np.degrees(np.arctan(wgc)); b.annotate('', (wgc, -180), (wgc, phg), arrowprops=dict(arrowstyle='<->', color=GREEN, lw=2, mutation_scale=9, shrinkA=0, shrinkB=0))
    b.text(wgc * 0.9, (phg - 180) / 2, f'PM = {pm:.1f}°', color=GREEN, fontsize=11.5, fontweight='bold', ha='right', va='center')
    b.text(wpc * 1.06, -172, f'$\\omega_{{pc}}$ = √3 = {wpc:.2f}', color=RED, fontsize=11)
    b.set_ylabel('phase (°)'); b.set_yticks([-90, -135, -180, -225]); b.set_ylim(-240, -60); b.grid(alpha=0.25, which='both'); b.set_xlabel('ω (rad/s, log scale)'); b.set_xticks([0.3, 0.5, 1, 2, 3, 5]); b.set_xticklabels(['0.3', '0.5', '1', '2', '3', '5']); b.minorticks_off()
    fig.suptitle('GH = 5/(s + 1)³:  GM at the phase crossover, PM at the gain crossover', color=NAVY, fontsize=12.5, fontweight='bold', y=0.98)
    save_fig(fig, 'margins')

def blk(ax, x, y, t, c, w=1.5, h=0.8, fs=12):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.02,rounding_size=0.1', fc='white', ec=c, lw=2))
    ax.text(x, y, t, ha='center', va='center', color=c, fontsize=fs, fontweight='bold')

def summer(ax, x, y, r=0.28):
    ax.add_patch(plt.Circle((x, y), r, fc='white', ec=NAVY, lw=2)); ax.text(x, y, 'Σ', ha='center', va='center', color=NAVY, fontsize=12)

# ===================== c1: PID controller =====================
def pid():
    fig, ax = plt.subplots(figsize=(11, 3.8)); ax.set_xlim(0, 15); ax.set_ylim(0, 5); ax.axis('off')
    summer(ax, 1.4, 2.5); ax.text(0.2, 2.75, 'R(s)', color=NAVY, fontsize=11); arr(ax, (0.1, 2.5), (1.12, 2.5), NAVY, lw=1.6)
    ax.text(1.0, 2.0, '−', fontsize=14, color=RED); ax.text(1.05, 2.75, '+', fontsize=12, color=GREEN)
    ax.plot([1.68, 3.2], [2.5, 2.5], color=NAVY, lw=1.6); ax.text(2.2, 2.7, 'E(s)', color=NAVY, fontsize=11)
    for y, t, c in [(4.0, '$K_p$', BLUE), (2.5, '$K_i/s$', GREEN), (1.0, '$K_d\\,s$', ORANGE)]:
        ax.plot([3.2, 3.2], [2.5, y], color=NAVY, lw=1.6); arr(ax, (3.2, y), (4.1, y), NAVY, lw=1.6); blk(ax, 4.9, y, t, c)
        ax.plot([5.65, 6.9], [y, y], color=NAVY, lw=1.6); arr(ax, (6.9, y), (6.9, 2.5 + (0.28 if y > 2.5 else -0.28 if y < 2.5 else 0)), NAVY, lw=1.6) if y != 2.5 else arr(ax, (5.65, y), (6.62, y), NAVY, lw=1.6)
    summer(ax, 6.9, 2.5); arr(ax, (7.18, 2.5), (8.6, 2.5), NAVY, lw=1.6, lab='U(s)', off=(0, 0.22)); blk(ax, 9.4, 2.5, 'G(s)', NAVY, w=1.5)
    ax.plot([10.15, 12.0], [2.5, 2.5], color=NAVY, lw=1.6); arr(ax, (12.0, 2.5), (13.2, 2.5), NAVY, lw=1.6, lab='C(s)', off=(0, 0.22))
    ax.plot([12.0, 12.0], [2.5, 0.25], color=NAVY, lw=1.6); ax.plot([12.0, 1.4], [0.25, 0.25], color=NAVY, lw=1.6); arr(ax, (1.4, 0.25), (1.4, 2.22), NAVY, lw=1.6)
    ax.text(5.6, 4.6, 'P: acts on the present error', color=BLUE, fontsize=10.5); ax.text(7.4, 3.3, 'I: past error → removes\nsteady-state error', color=GREEN, fontsize=10.5)
    ax.text(5.9, 0.6, 'D: rate of change → damping', color=ORANGE, fontsize=10.5)
    ax.text(13.3, 4.4, '$G_c = K_p + K_i/s + K_d s$', color=RED, fontsize=12.5, ha='right')
    save_fig(fig, 'pid')

# ===================== v1: state-space block diagram =====================
def state_block():
    fig, ax = plt.subplots(figsize=(11, 3.8)); ax.set_xlim(0, 15); ax.set_ylim(0, 5); ax.axis('off')
    ax.text(0.2, 2.8, 'u(t)', color=NAVY, fontsize=12); ax.plot([0.1, 1.2], [2.5, 2.5], color=NAVY, lw=1.6); ax.plot(1.2, 2.5, 'o', color=NAVY, ms=4)
    arr(ax, (1.2, 2.5), (2.3, 2.5), NAVY, lw=1.6); blk(ax, 3.0, 2.5, 'B', BLUE, w=1.3)
    arr(ax, (3.65, 2.5), (4.92, 2.5), NAVY, lw=1.6); summer(ax, 5.2, 2.5)
    arr(ax, (5.48, 2.5), (6.6, 2.5), NAVY, lw=1.6, lab='ẋ', off=(0, 0.25)); blk(ax, 7.3, 2.5, '∫ dt', PURPLE, w=1.3)
    ax.plot([7.95, 9.0], [2.5, 2.5], color=NAVY, lw=1.6); ax.plot(9.0, 2.5, 'o', color=NAVY, ms=4); ax.text(8.3, 2.75, 'x', color=NAVY, fontsize=13)
    arr(ax, (9.0, 2.5), (9.95, 2.5), NAVY, lw=1.6); blk(ax, 10.6, 2.5, 'C', BLUE, w=1.3); arr(ax, (11.25, 2.5), (12.42, 2.5), NAVY, lw=1.6); summer(ax, 12.7, 2.5)
    arr(ax, (12.98, 2.5), (14.6, 2.5), NAVY, lw=1.6, lab='y(t)', off=(0, 0.25))
    ax.plot([9.0, 9.0], [2.5, 0.8], color=NAVY, lw=1.6); arr(ax, (9.0, 0.8), (7.95, 0.8), NAVY, lw=1.6); blk(ax, 7.3, 0.8, 'A', RED, w=1.3)
    ax.plot([6.65, 5.2], [0.8, 0.8], color=NAVY, lw=1.6); arr(ax, (5.2, 0.8), (5.2, 2.22), NAVY, lw=1.6)
    ax.plot([1.2, 1.2], [2.5, 4.2], color=NAVY, lw=1.6); arr(ax, (1.2, 4.2), (6.65, 4.2), NAVY, lw=1.6); blk(ax, 7.3, 4.2, 'D', GREY, w=1.3)
    ax.plot([7.95, 12.7], [4.2, 4.2], color=NAVY, lw=1.6); arr(ax, (12.7, 4.2), (12.7, 2.78), NAVY, lw=1.6)
    ax.text(10.0, 0.6, '$\\dot x = Ax + Bu$\n$y = Cx + Du$', color=NAVY, fontsize=13)
    ax.text(0.2, 0.45, 'T(s) = C(sI − A)⁻¹B + D\npoles = eigenvalues of A', color=RED, fontsize=11.5)
    save_fig(fig, 'state-block')

ALL = [step_2nd, bode_first, s_plane, margins, pid, state_block]

if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
