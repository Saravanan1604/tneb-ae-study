"""Unit 2 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u02-*.svg.   Usage: python3 tools/tnpsc/figs_u02.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u02-{name}.svg', bbox_inches='tight', transparent=True)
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
    d.save(f'{OUT}/u02-{name}.svg', transparent=True)
    if PNG: os.makedirs(PREV, exist_ok=True); d.save(f'{PREV}/{name}.png', dpi=70)

def W(a, b, c='black'): elm.Line().endpoints(a, b).color(c)
def L(xy, t, c='black', fs=12, ha='center'): elm.Label().at(xy).label(t, color=c, fontsize=fs, halign=ha)

from matplotlib.patches import Ellipse, Circle, Rectangle

def charge(ax, x, y, s, c):
    ax.add_patch(Circle((x, y), 0.16, fc=c, ec='white', lw=1.5, zorder=5)); ax.text(x, y, s, color='white', ha='center', va='center', fontsize=14, fontweight='bold', zorder=6)

# ===================== e1: field lines of two charges =====================
def field_lines():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.2))
    Y, X = np.mgrid[-2:2:300j, -2.6:2.6:300j]
    for ax, (q2, title) in zip(axs, [(-1, 'unlike charges: lines go from + to −'), (1, 'like charges: lines repel, neutral point N')]):
        Ex = Ey = 0
        for (cx, q) in [(-1, 1), (1, q2)]:
            r3 = ((X - cx) ** 2 + Y ** 2) ** 1.5 + 1e-9; Ex = Ex + q * (X - cx) / r3; Ey = Ey + q * Y / r3
        ax.streamplot(X, Y, Ex, Ey, color=BLUE, density=1.1, linewidth=1.1, arrowsize=1.1)
        charge(ax, -1, 0, '+', RED); charge(ax, 1, 0, '+' if q2 > 0 else '−', RED if q2 > 0 else BLUE)
        if q2 > 0: ax.plot(0, 0, 'o', color=ORANGE, ms=7, zorder=6); ax.text(0, -0.42, 'N (E = 0)', color=ORANGE, fontsize=11, fontweight='bold', ha='center', bbox=dict(fc='white', ec='none', pad=1), zorder=7)
        ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2, 2); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title, color=NAVY, fontsize=12, fontweight='bold')
    fig.text(0.5, 0.02, 'Lines start on + and end on −, never cross, and meet a conductor at 90°. Closer lines = stronger field.', ha='center', color=GREY, fontsize=11)
    save_fig(fig, 'field-lines')

# ===================== e2: Gaussian surfaces =====================
def gauss_surfaces():
    fig, axs = plt.subplots(1, 3, figsize=(11, 4.0))
    for ax in axs: ax.set_xlim(-2, 2); ax.set_ylim(-2, 2.2); ax.set_aspect('equal'); ax.axis('off')
    a = axs[0]; a.add_patch(Circle((0, 0), 1.2, fc='#eef2fa', ec=NAVY, lw=2, ls='--')); charge(a, 0, 0, '+', RED)
    for t in np.linspace(0, 2 * np.pi, 8, endpoint=False): arr(a, (0.3 * np.cos(t), 0.3 * np.sin(t)), (1.6 * np.cos(t), 1.6 * np.sin(t)), BLUE, lw=1.6)
    a.set_title('point charge: sphere', color=NAVY, fontsize=12, fontweight='bold'); a.text(0, -1.95, '$E\\,(4\\pi r^2) = Q/\\varepsilon \\;\\Rightarrow\\; E = Q/4\\pi\\varepsilon r^2$', ha='center', color=RED, fontsize=11.5)
    b = axs[1]; b.plot([0, 0], [-1.6, 1.6], color=RED, lw=4)
    b.add_patch(Ellipse((0, 1.0), 1.8, 0.45, fc='#eef2fa', ec=NAVY, lw=2, ls='--')); b.add_patch(Ellipse((0, -1.0), 1.8, 0.45, fill=False, ec=NAVY, lw=2, ls='--'))
    b.plot([-0.9, -0.9], [-1.0, 1.0], color=NAVY, lw=2, ls='--'); b.plot([0.9, 0.9], [-1.0, 1.0], color=NAVY, lw=2, ls='--')
    for y in [-0.5, 0.0, 0.5]: arr(b, (0.1, y), (1.6, y), BLUE, lw=1.6); arr(b, (-0.1, y), (-1.6, y), BLUE, lw=1.6)
    b.text(0.12, 1.55, 'λ', color=RED, fontsize=14); b.text(1.0, 1.05, 'L', color=NAVY, fontsize=12)
    b.set_title('line charge: cylinder', color=NAVY, fontsize=12, fontweight='bold'); b.text(0, -1.95, '$E\\,(2\\pi r L) = \\lambda L/\\varepsilon \\;\\Rightarrow\\; E = \\lambda/2\\pi\\varepsilon r$', ha='center', color=RED, fontsize=11.5)
    c = axs[2]; c.add_patch(Polygon([(-1.8, -0.35), (1.0, -0.35), (1.8, 0.35), (-1.0, 0.35)], fc='#fde3e6', ec=RED, lw=2)); c.text(1.3, -0.25, 'σ', color=RED, fontsize=14)
    c.add_patch(Rectangle((-0.45, -0.9), 0.9, 1.8, fill=False, ec=NAVY, lw=2, ls='--'))
    arr(c, (0, 0.95), (0, 1.8), BLUE); arr(c, (0, -0.95), (0, -1.75), BLUE); c.text(0.15, 1.45, 'E', color=BLUE, fontsize=12); c.text(0.15, -1.5, 'E', color=BLUE, fontsize=12)
    c.set_title('infinite sheet: pill-box', color=NAVY, fontsize=12, fontweight='bold'); c.text(0, -1.95, '$2EA = \\sigma A/\\varepsilon \\;\\Rightarrow\\; E = \\sigma/2\\varepsilon$', ha='center', color=RED, fontsize=11.5)
    save_fig(fig, 'gauss-surfaces')

# ===================== e3: E and V of a charged sphere =====================
def sphere_field():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.8)); r = np.linspace(0.001, 3, 600); o = r > 1
    a = axs[0]; E = np.where(o, 1 / r ** 2, 0); V = np.where(o, 1 / r, 1)
    a.plot(r[~o], E[~o], color=RED, lw=2.6); a.plot(r[o], E[o], color=RED, lw=2.6, label='E'); a.plot([1, 1], [0, 1], color=RED, lw=1, ls=':')
    a.plot(r, V, color=BLUE, lw=2.6, label='V'); a.legend(frameon=False, fontsize=11, loc='upper right')
    a.set_title('conducting sphere (charge on its surface)', color=NAVY, fontsize=11.5, fontweight='bold', pad=14)
    a.text(0.5, 0.08, 'E = 0 inside', color=RED, ha='center', fontsize=10.5); a.text(0.55, 1.06, 'V constant inside', color=BLUE, ha='center', fontsize=10.5)
    b = axs[1]; E2 = np.where(o, 1 / r ** 2, r)
    b.plot(r, E2, color=RED, lw=2.6); b.plot([1, 1], [0, 1], color=GREY, lw=1, ls=':')
    b.set_title('uniformly charged solid sphere', color=NAVY, fontsize=11.5, fontweight='bold', pad=14)
    b.text(0.45, 0.62, 'E ∝ r inside', color=RED, fontsize=10.5, ha='center'); b.text(1.9, 0.5, 'E ∝ 1/r² outside', color=RED, fontsize=10.5)
    b.text(1.0, 1.06, 'max at r = a', color=NAVY, fontsize=10.5, ha='center')
    for ax, yl in [(a, 'E, V'), (b, 'E')]:
        axes(ax, 'r', yl); ax.set_xticks([1]); ax.set_xticklabels(['a']); ax.set_yticks([]); ax.set_ylim(0, 1.25); ax.set_xlim(0, 3)
    save_fig(fig, 'sphere-field')

def triad(ax, o, up, right, diag, labs, cols):
    for v, (t, c) in zip([up, right, diag], zip(labs, cols)):
        q = (o[0] + v[0], o[1] + v[1]); arr(ax, o, q, c, lw=3)
        ax.text(q[0] + 0.12 * np.sign(v[0] or 1), q[1] + 0.12 * np.sign(v[1] or 0.001), t, color=c, fontsize=11.5, fontweight='bold',
                ha='left' if v[0] >= 0 else 'right', va='center')

# ===================== h4: Fleming's left-hand rule and the Lorentz force =====================
def fleming_left():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.0))
    a = axs[0]; a.set_xlim(-2, 2.6); a.set_ylim(-1.8, 2); a.axis('off'); a.set_aspect('equal')
    triad(a, (0, 0), (0, 1.4), (1.2, 0), (-1.0, -1.0), ['thuMb: Motion (force F)', 'First finger: Field B', 'seCond finger: Current I'], [RED, BLUE, GREEN])
    a.set_title("Fleming's LEFT-hand rule (motor)", color=NAVY, fontsize=12, fontweight='bold')
    a.text(0.3, -1.65, '$\\vec F = I\\,\\vec L \\times \\vec B$,  F = BIL sin θ', color=NAVY, fontsize=12)
    b = axs[1]; b.set_xlim(-2, 2); b.set_ylim(-1.9, 1.9); b.axis('off'); b.set_aspect('equal')
    for x in np.linspace(-1.7, 1.7, 6):
        for y in np.linspace(-1.6, 1.6, 6): b.text(x, y, '×', color=GREY, fontsize=11, ha='center', va='center')
    b.add_patch(Circle((0, 0.1), 1.1, fill=False, ec=PURPLE, lw=2.2, ls='--')); charge(b, 0, -1.0, '+', RED)
    arr(b, (0.18, -1.0), (1.2, -1.0), GREEN, lab='v', off=(0.3, -0.22)); arr(b, (0, -0.82), (0, -0.05), RED, lab='F', off=(0.25, 0))
    b.text(-1.95, 1.75, 'B into page (×)', color=GREY, fontsize=10.5)
    b.set_title('Lorentz force: circular path', color=NAVY, fontsize=12, fontweight='bold')
    b.text(0, -1.85, '$\\vec F = q(\\vec E + \\vec v \\times \\vec B)$;  r = mv/qB', color=NAVY, fontsize=12, ha='center')
    save_fig(fig, 'fleming-left')

# ===================== h3: Fleming's right-hand rule and motional emf =====================
def fleming_right():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.0))
    a = axs[0]; a.set_xlim(-2, 2.6); a.set_ylim(-1.8, 2); a.axis('off'); a.set_aspect('equal')
    triad(a, (-0.6, 0), (0, 1.4), (1.1, 0), (0.9, 0.9), ['thuMb: Motion v', 'First finger: Field B', 'seCond: induced emf / I'], [RED, BLUE, GREEN])
    a.set_title("Fleming's RIGHT-hand rule (generator)", color=NAVY, fontsize=12, fontweight='bold')
    a.text(0.2, -1.4, 'same Motion and Field as the left hand\n→ the current is reversed', color=GREY, fontsize=10, ha='center')
    b = axs[1]; b.set_xlim(-2.2, 2.4); b.set_ylim(-1.9, 1.9); b.axis('off'); b.set_aspect('equal')
    for x in np.linspace(-1.2, 2.1, 6):
        for y in [-0.6, 0, 0.6]: b.text(x, y, '×', color=GREY, fontsize=11, ha='center', va='center')
    b.plot([-1.8, 2.3], [1.0, 1.0], color=NAVY, lw=3); b.plot([-1.8, 2.3], [-1.0, -1.0], color=NAVY, lw=3)
    b.add_patch(Rectangle((-1.95, -0.45), 0.3, 0.9, fc='white', ec=NAVY, lw=2)); b.plot([-1.8, -1.8], [0.45, 1.0], color=NAVY, lw=2); b.plot([-1.8, -1.8], [-1.0, -0.45], color=NAVY, lw=2)
    b.text(-1.5, 0, 'R', color=NAVY, fontsize=12)
    b.plot([0.9, 0.9], [-1.15, 1.15], color=ORANGE, lw=6, solid_capstyle='round'); arr(b, (1.05, 0), (1.9, 0), RED, lab='v', off=(0.0, 0.22))
    arr(b, (0.72, -0.5), (0.72, 0.5), GREEN, lab='I', off=(-0.25, 0))
    b.text(-2.15, 1.55, 'B into page (×)', color=GREY, fontsize=10.5)
    b.set_title('moving rod: e = Blv', color=NAVY, fontsize=12, fontweight='bold')
    b.text(0.1, -1.6, 'Lenz: force on the rod is to the LEFT,\nopposing v', color=RED, fontsize=10.5, ha='center')
    save_fig(fig, 'fleming-right')

# ===================== c2: series coupled coils =====================
def series_coupled():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.8)
        for x0, title, dot2, leq, c in [(0, 'series AIDING', 'start', '$L_{eq} = L_1 + L_2 + 2M$', GREEN), (8, 'series OPPOSING', 'end', '$L_{eq} = L_1 + L_2 - 2M$', RED)]:
            elm.Dot(open=True).at((x0, 2)); W((x0, 2), (x0 + 0.6, 2))
            elm.Inductor2(loops=3).endpoints((x0 + 0.6, 2), (x0 + 2.6, 2)).color(ORANGE).label('$L_1$')
            W((x0 + 2.6, 2), (x0 + 3.4, 2))
            elm.Inductor2(loops=3).endpoints((x0 + 3.4, 2), (x0 + 5.4, 2)).color(ORANGE).label('$L_2$')
            W((x0 + 5.4, 2), (x0 + 6, 2)); elm.Dot(open=True).at((x0 + 6, 2))
            elm.Dot().at((x0 + 0.75, 2.45)).color(RED); elm.Dot().at(((x0 + 3.55) if dot2 == 'start' else (x0 + 5.25), 2.45)).color(RED)
            L((x0 + 1.0, 1.35), 'I →', NAVY, 12); L((x0 + 3.0, 3.25), title, c, 13); L((x0 + 3.0, 0.7), leq, c, 13)
            L((x0 + 3.0, 0.05), 'I enters both dots' if dot2 == 'start' else 'I enters one dot, leaves the other', GREY, 11)
        L((7.0, -0.9), 'Parallel:  $L_{eq} = (L_1L_2 - M^2)/(L_1 + L_2 \\mp 2M)$  (− aiding, + opposing);   $M = k\\sqrt{L_1L_2}$', NAVY, 12)
    save_d(d, 'series-coupled')

ALL = [field_lines, gauss_surfaces, sphere_field, fleming_left, fleming_right, series_coupled]

if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
