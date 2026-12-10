"""Unit 6 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u06-*.svg.   Usage: python3 tools/tnpsc/figs_u06.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u06-{name}.svg', bbox_inches='tight', transparent=True)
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

# ===================== p2: thermal plant water–steam and gas paths =====================
def thermal_cycle():
    fig, ax = plt.subplots(figsize=(11, 5.6)); ax.axis('off'); ax.set_xlim(0, 12.6); ax.set_ylim(0, 6.2)
    box(ax, 1.8, 4.2, 2.6, 1.5, 'BOILER\n(furnace + drum)', RED, 11)
    box(ax, 5.2, 5.4, 2.0, 0.6, 'super-heater', RED)
    box(ax, 9.0, 5.4, 2.0, 0.7, 'TURBINE → G', NAVY, 11)
    box(ax, 9.0, 2.8, 2.0, 0.7, 'condenser', BLUE)
    box(ax, 9.0, 0.9, 2.0, 0.6, 'cooling tower', BLUE, 9.5, False)
    box(ax, 5.2, 2.8, 2.0, 0.6, 'feed pump', BLUE)
    box(ax, 5.2, 4.0, 2.0, 0.6, 'economiser', ORANGE)
    box(ax, 1.8, 1.9, 2.4, 0.6, 'air pre-heater', TEAL)
    box(ax, 1.8, 0.6, 2.0, 0.5, 'chimney', GREY, 9.5, False)
    arr(ax, (3.1, 4.8), (4.2, 5.4), RED, lab='steam', off=(-0.3, 0.25))
    arr(ax, (6.2, 5.4), (8.0, 5.4), RED, lab='super-heated', off=(0, 0.25))
    arr(ax, (9.0, 5.05), (9.0, 3.15), NAVY, lab='exhaust\nsteam', off=(-0.55, 0))
    arr(ax, (8.0, 2.8), (6.2, 2.8), BLUE, lab='condensate', off=(0, 0.25))
    arr(ax, (5.2, 3.1), (5.2, 3.7), BLUE)
    arr(ax, (4.2, 4.0), (3.1, 4.0), ORANGE, lab='feed\nwater', off=(0, 0.42), fs=9)
    arr(ax, (8.7, 2.45), (8.7, 1.2), BLUE, lw=1.4, ls='--'); arr(ax, (9.3, 1.2), (9.3, 2.45), BLUE, lw=1.4, ls='--'); ax.text(9.45, 1.8, 'cooling\nwater', color=BLUE, fontsize=9, va='center')
    arr(ax, (3.1, 3.55), (4.2, 3.85), GREY, lw=1.8, ls=':')
    arr(ax, (4.4, 3.7), (3.0, 2.15), GREY, lw=1.8, ls=':', lab='flue gas', off=(-0.75, 0.05))
    arr(ax, (1.8, 1.6), (1.8, 0.85), GREY, lw=1.8, ls=':')
    arr(ax, (0.0, 1.9), (0.6, 1.9), TEAL, lw=1.6); ax.text(0.0, 2.15, 'air in', color=TEAL, fontsize=9)
    arr(ax, (1.2, 2.2), (1.2, 3.45), TEAL, lw=1.6, lab='hot air', off=(-0.45, 0))
    ax.text(10.3, 4.1, 'Rankine cycle:\nwater → steam →\nwork → water', color=NAVY, fontsize=10, va='center')
    ax.text(6.3, 0.05, 'solid = water / steam     dotted = flue gas: its waste heat warms the feed water, then the air', color=GREY, fontsize=9.5, ha='center')
    save_fig(fig, 'thermal-cycle')

# ===================== p2: which hydro turbine for which head =====================
def hydro_turbines():
    fig, ax = plt.subplots(figsize=(8.4, 3.8))
    rows = [('Kaplan (propeller)', 2, 30, 300, 1000, GREEN), ('Francis', 30, 300, 50, 300, BLUE), ('Pelton (impulse)', 300, 1800, 10, 35, RED)]
    for i, (n, h0, h1, s0, s1, c) in enumerate(rows):
        ax.barh(i, np.log10(h1) - np.log10(h0), left=np.log10(h0), color=c, alpha=.25, ec=c, lw=2, height=0.55)
        ax.text(np.log10(h1) + 0.06, i, f'{n}\nhead {h0}–{h1} m,  $N_s$ {s0}–{s1}', ha='left', va='center', color=c, fontsize=10, fontweight='bold')
    ax.set_xticks(np.log10([2, 10, 30, 100, 300, 1000])); ax.set_xticklabels(['2', '10', '30', '100', '300', '1000'])
    ax.set_yticks([]); ax.set_xlabel('head H (m, log scale)'); ax.spines['left'].set_visible(False)
    ax.set_title('Low head → Kaplan,  medium head → Francis,  high head → Pelton', color=NAVY, fontsize=11)
    ax.text(0.3, -0.75, '$P = 9.81\\,Q\\,H\\,\\eta$ kW   (Q in m³/s, H in m)', color=NAVY, fontsize=11)
    ax.set_ylim(-0.95, 2.5); ax.set_xlim(0.2, 4.6); save_fig(fig, 'hydro-turbines')

# ===================== p3: load curve and load-duration curve (TNPSC PG paper Q60 data) =====================
def load_curve():
    blocks = [(23, 6, 2000), (6, 8, 3500), (8, 12, 8000), (12, 13, 3000), (13, 17, 7500), (17, 19, 8500), (19, 21, 10000), (21, 23, 4500)]
    hrs = np.zeros(24)
    for a, b, p in blocks:
        h = a
        while h != b: hrs[h] = p; h = (h + 1) % 24
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.9))
    a = axs[0]; a.step(np.arange(25), np.r_[hrs, hrs[-1]], where='post', color=NAVY, lw=2.4)
    avg = hrs.mean(); a.axhline(avg, color=GREEN, ls='--', lw=2); a.text(0.3, avg + 300, f'average = {avg:.0f} kW', color=GREEN, fontsize=10)
    a.axhline(10000, color=RED, ls=':', lw=1.5); a.text(0.3, 10250, 'maximum demand 10 000 kW', color=RED, fontsize=10)
    a.set_xlim(0, 24); a.set_ylim(0, 11500); a.set_xticks([0, 6, 12, 18, 24]); axes(a, 'hour of day', 'kW'); a.set_title('Daily load curve', color=NAVY, fontsize=11)
    s = np.sort(hrs)[::-1]; b = axs[1]; b.step(np.arange(25), np.r_[s, s[-1]], where='post', color=PURPLE, lw=2.4)
    b.fill_between(np.arange(25), np.r_[s, s[-1]], step='post', color=PURPLE, alpha=.12)
    b.text(7, 900, f'area = energy = {hrs.sum():,.0f} kWh'.replace(',', ' '), color=PURPLE, ha='center', fontsize=10)
    b.set_xlim(0, 24); b.set_ylim(0, 11500); b.set_xticks([0, 6, 12, 18, 24]); axes(b, 'hours (largest load first)', 'kW'); b.set_title('Load-duration curve (same data, sorted)', color=NAVY, fontsize=11)
    fig.suptitle(f'Load factor = average/maximum = {hrs.sum():,.0f}'.replace(',', ' ') + f'/(10 000 × 24) = {100 * avg / 10000:.0f} %', color=NAVY, fontsize=11.5, y=1.02)
    fig.tight_layout(); save_fig(fig, 'load-curve')

# ===================== a2: governor droop and load sharing (TNPSC Q on 12 MW + 8 MW, 4 % droop) =====================
def droop_sharing():
    fig, ax = plt.subplots(figsize=(6.8, 4.1)); P = np.linspace(0, 13, 100)
    for R, c, n in ((12, BLUE, 'alternator 1 (12 MW)'), (8, ORANGE, 'alternator 2 (8 MW)')):
        Pm = P[P <= R]; ax.plot(Pm, 50 * (1 - 0.04 * Pm / R), color=c, lw=2.6); ax.text(R + 0.15, 48.0, n, color=c, fontsize=10, va='center') if R == 12 else ax.text(R, 47.82, n, color=c, fontsize=10, ha='center')
        ax.plot(R, 48, 'o', color=c)
    f = 50 * (1 - 0.04 * 6 / 12); ax.axhline(f, color=GREEN, ls='--', lw=1.8); ax.text(0.2, f + 0.08, f'common frequency {f:.0f} Hz at 10 MW total', color=GREEN, fontsize=10)
    for p, c in ((6, BLUE), (4, ORANGE)): ax.plot([p, p], [47.6, f], ':', color=c); ax.plot(p, f, 'o', color=c); ax.text(p, 47.7, f'{p} MW', color=c, ha='center', fontsize=10, fontweight='bold')
    ax.set_xlim(0, 16.5); ax.set_ylim(47.6, 50.4); axes(ax, 'load (MW)', 'f (Hz)'); ax.set_yticks([48, 49, 50])
    ax.set_title('Same 4 % droop: both fall to the same frequency,\nso each takes load in proportion to its rating', color=NAVY, fontsize=10.5)
    save_fig(fig, 'droop-sharing')

# ===================== a2: series compensation raises the P–δ curve =====================
def series_comp():
    fig, ax = plt.subplots(figsize=(6.6, 3.9)); d = np.linspace(0, 180, 300); s = np.sin(np.radians(d))
    for k, c, t in ((0, NAVY, 'no compensation: $P_{max}=EV/X_L$'), (0.4, GREEN, '40 % series C: $P_{max}=EV/(X_L-X_C)$ = 1.67×')):
        ax.plot(d, s / (1 - k), color=c, lw=2.6); ax.text(92, 1 / (1 - k) + 0.07, t, color=c, ha='center', fontsize=10)
    ax.axhline(0.8, color=ORANGE, ls='--', lw=1.8); ax.text(178, 0.86, 'same load $P$', color=ORANGE, ha='right', fontsize=10)
    for k, c in ((0, NAVY), (0.4, GREEN)):
        dd = np.degrees(np.arcsin(0.8 * (1 - k))); ax.plot(dd, 0.8, 'o', color=c); ax.text(dd, 0.6 - 0.12 * (k > 0), f'δ = {dd:.0f}°', color=c, ha='center', fontsize=10)
    ax.set_xlim(0, 180); ax.set_ylim(0, 1.95); ax.set_xticks([0, 30, 60, 90, 120, 150, 180]); axes(ax, 'load angle δ (°)', 'P (pu)'); ax.set_yticks([])
    ax.set_title('Series capacitor cancels part of $X_L$: more power, smaller δ, bigger stability margin', color=NAVY, fontsize=10.5, pad=16)
    save_fig(fig, 'series-comp')

# ===================== a5: travelling wave at an open end and a short-circuited end =====================
def travelling_waves():
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.4)); x = np.linspace(0, 10, 400)
    for a, (title, G, end) in zip(axs, (('Open end:  Γ = +1  →  voltage DOUBLES, current = 0', 1, 'open'), ('Short-circuited end:  Γ = −1  →  voltage = 0, current doubles', -1, 'short'))):
        a.axis('off'); a.set_xlim(-0.4, 11); a.set_ylim(-1.3, 2.6)
        a.plot([0, 10], [0, 0], color='k', lw=1.2)
        a.plot(x, np.where(x < 10, 1, 0), color=BLUE, lw=2.2); a.text(1.2, 1.15, 'incident $V$', color=BLUE, fontsize=10)
        a.annotate('', (8.2, 1 + G), (8.2, 1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=14))
        a.text(8.35, 1 + G / 2, f'reflected {"+" if G > 0 else "−"}$V$', color=RED, fontsize=10, va='center')
        a.plot(x, np.where(x > 6.5, 1 + G, 1), color=PURPLE, lw=3, alpha=.8); a.text(7.0 if G > 0 else 6.7, 2.2 if G > 0 else -0.35, f'total = {1 + G:g}$V$', color=PURPLE, fontsize=10.5, fontweight='bold')
        arr(a, (6.0, 0.55 if G < 0 else 1.55), (4.8, 0.55 if G < 0 else 1.55), RED, lw=1.8)
        a.plot([10, 10], [-0.15, 0.15] if end == 'open' else [-0.6, 0.0], color='k', lw=3)
        a.text(10.1, -0.4 if end == 'open' else -0.8, 'open' if end == 'open' else 'shorted\nto earth', fontsize=9.5)
        a.set_title(title, color=NAVY, fontsize=10.5)
    fig.text(0.5, -0.04, 'Reflection coefficient Γ = (Z₂ − Z₁)/(Z₂ + Z₁);  open end Z₂ = ∞ → +1;  short Z₂ = 0 → −1;  Z₂ = Z₁ → 0 (no reflection)', ha='center', color=NAVY, fontsize=10.5)
    fig.tight_layout(); save_fig(fig, 'travelling-waves')

# ===================== r1: restriking voltage after the arc goes out =====================
def restriking():
    fig, ax = plt.subplots(figsize=(7.2, 3.9)); fn = 1.0; t = np.linspace(0, 3.2, 600); wn = 2 * np.pi * fn
    ax.plot(t, 1 - np.cos(wn * t), color=RED, lw=2.4, label='no damping: $v = V_m(1-\\cos\\omega_n t)$, peak $2V_m$')
    L, C = 1.0, 1 / wn ** 2; R = 0.5 * np.sqrt(L / C); a = 1 / (2 * R * C); wd = np.sqrt(max(wn ** 2 - a ** 2, 0))
    v = 1 - np.exp(-a * t) * (1 + a * t) if wd == 0 else 1 - np.exp(-a * t) * (np.cos(wd * t) + a / wd * np.sin(wd * t))
    ax.plot(t, v, color=GREEN, lw=2.4, label='resistor $R=\\frac{1}{2}\\sqrt{L/C}$ across contacts: no overshoot')
    ax.axhline(1, color=GREY, ls=':', lw=1.4); ax.text(3.15, 1.06, 'recovery voltage $V_m$', ha='right', color=GREY, fontsize=10)
    ax.plot([0, 0.25], [0, 1 - np.cos(wn * 0.25)], color=ORANGE, lw=2); ax.text(0.27, 0.35, 'RRRV = slope', color=ORANGE, fontsize=10)
    ax.text(0.5, 2.05, '$f_n = \\dfrac{1}{2\\pi\\sqrt{LC}}$', color=RED, fontsize=11)
    ax.set_ylim(0, 2.35); ax.set_xlim(0, 3.2); axes(ax, 'time after current zero', 'v'); ax.set_xticks([]); ax.set_yticks([0, 1, 2]); ax.set_yticklabels(['0', '$V_m$', '$2V_m$'])
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.16), frameon=False, fontsize=9.5, ncol=1); save_fig(fig, 'restriking')

# ===================== e1: regulated vs deregulated structure =====================
def deregulation():
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.4), gridspec_kw=dict(width_ratios=[1, 1.35]))
    a = axs[0]; a.axis('off'); a.set_xlim(0, 5); a.set_ylim(0, 5)
    a.add_patch(FancyBboxPatch((0.8, 0.9), 3.4, 3.4, boxstyle='round,pad=0.05', fc='#f2f7fe', ec=NAVY, lw=2))
    a.text(2.5, 4.0, 'ONE state utility (old TNEB)', ha='center', color=NAVY, fontweight='bold')
    for y, t in ((3.3, 'generation'), (2.5, 'transmission'), (1.7, 'distribution + billing')): box(a, 2.5, y, 2.6, 0.55, t, NAVY, 10, False)
    arr(a, (2.5, 3.02), (2.5, 2.78), NAVY, lw=1.6); arr(a, (2.5, 2.22), (2.5, 1.98), NAVY, lw=1.6)
    a.text(2.5, 0.45, 'consumers: no choice, prices fixed by government', ha='center', color=GREY, fontsize=10)
    a.set_title('Regulated (vertically integrated)', color=RED, fontsize=11.5)
    b = axs[1]; b.axis('off'); b.set_xlim(0, 6.4); b.set_ylim(0, 5)
    for x in (0.8, 1.9, 3.0): box(b, x, 4.3, 1.0, 0.5, 'GENCO', ORANGE, 9)
    box(b, 4.3, 4.3, 1.2, 0.6, 'power\nexchange', PURPLE, 8.5)
    box(b, 2.6, 2.9, 4.8, 0.6, 'TRANSCO + system operator\n(open access for all)', BLUE, 9)
    for x in (1.3, 3.9): box(b, x, 1.5, 1.6, 0.5, 'DISCOM', GREEN, 9.5)
    box(b, 5.6, 1.5, 1.2, 0.6, 'meter service\nprovider', TEAL, 8)
    for x in (0.8, 1.9, 3.0): arr(b, (x, 4.05), (x, 3.2), ORANGE, lw=1.6)
    for x in (1.3, 3.9): arr(b, (x, 2.6), (x, 1.75), BLUE, lw=1.6)
    b.text(2.6, 0.75, 'consumers (large ones may buy directly)', ha='center', color=GREY, fontsize=10)
    box(b, 5.7, 4.3, 1.2, 0.6, 'regulator\nCERC/SERC', RED, 8.5)
    b.set_title('Deregulated (unbundled + competition)', color=GREEN, fontsize=11.5)
    save_fig(fig, 'deregulation')

ALL = [thermal_cycle, hydro_turbines, load_curve, droop_sharing, series_comp, travelling_waves, restriking, deregulation]
if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
