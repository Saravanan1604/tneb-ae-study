"""Unit 5 textbook diagrams, drawn from the equations so every curve and connection is right.
Circuits: schemdraw. Curves and phasors: matplotlib. Output: tnpsc-app/img/fig/u05-*.svg
Usage: python3 tools/tnpsc/figs_u05.py [png]   ('png' also writes previews to /tmp)"""
import os, sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'tnpsc-app/img/fig'); os.makedirs(OUT, exist_ok=True)
PNG = 'png' in sys.argv
plt.rcParams.update({'mathtext.fontset': 'stix', 'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.linewidth': 1.4,
                     'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False})
NAVY, BLUE, RED, GREEN, ORANGE, PURPLE, GREY = '#13265a', '#1d5fc4', '#c62839', '#2e7d32', '#e67e00', '#6d3fc0', '#8a96ab'

def save_fig(fig, name):
    fig.savefig(f'{OUT}/u05-{name}.svg', bbox_inches='tight', transparent=True)
    if PNG: fig.savefig(f'/tmp/claude-0/s/113493049848/scratchpad/fig/{name}.png', dpi=70, bbox_inches='tight', facecolor='white')
    plt.close(fig)

def save_d(d, name):
    d.save(f'{OUT}/u05-{name}.svg', transparent=True)
    if PNG: d.save(f'/tmp/claude-0/s/113493049848/scratchpad/fig/{name}.png', dpi=70)

def axes(ax, xl, yl):
    ax.set_xlabel(xl, loc='right'); ax.set_ylabel(yl, loc='top', rotation=0, labelpad=-10)
    ax.yaxis.set_label_coords(0.0, 1.02); ax.set_xticks([]); ax.set_yticks([])
    ax.plot(1, 0, '>k', transform=ax.transAxes, clip_on=False, ms=6); ax.plot(0, 1, '^k', transform=ax.transAxes, clip_on=False, ms=6)

def arrow(ax, p, q, c, lab='', off=(0, 0), lw=2.4, ls='-', fs=12, ha='center'):
    ax.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, ls=ls, mutation_scale=16, shrinkA=0, shrinkB=0))
    if lab: ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], lab, color=c, fontsize=fs, ha=ha, va='center')

# ===================== DC machines =====================
def dc_occ():
    # OCC: small residual voltage, straight initial part (slope 190), then saturation
    fig, ax = plt.subplots(figsize=(6.2, 4))
    occ = lambda x: 250 * np.tanh(np.sqrt(10 ** 2 + (190 * x) ** 2) / 250)
    If = np.linspace(0, 3, 400); E = occ(If)
    ax.plot(If, E, color=NAVY, lw=2.6); ax.text(2.95, 236, 'OCC (no-load)', color=NAVY, ha='right', va='top')
    ax.plot([0, 1.25], [0, 1.25 * 190], ls='--', color=RED, lw=2)
    ax.text(0.04, 252, '$R_{critical}$ line\n(tangent to the straight\nstarting part of the OCC)', color=RED, fontsize=10, va='top')
    Rsh = 130; xs = np.linspace(0.5, 3, 3000); k = xs[np.argmin(np.abs(occ(xs) - Rsh * xs))]
    ax.plot([0, 1.9], [0, 1.9 * Rsh], color=GREEN, lw=2); ax.text(1.95, 170, '$R_{sh}$ line (slope = $R_{sh}$)\n$R_{sh} < R_{critical}$: builds up', color=GREEN, va='top', fontsize=10)
    ax.plot(k, occ(k), 'o', color=GREEN, ms=7); ax.annotate('operating point\n(voltage settles here)', (k, occ(k)), (1.25, 55), color=GREEN, fontsize=10, ha='center', arrowprops=dict(arrowstyle='->', color=GREEN))
    ax.annotate('residual magnetism', (0, 10), (0.75, 12), color=GREY, fontsize=10, va='center', arrowprops=dict(arrowstyle='->', color=GREY))
    ax.set_xlim(0, 3); ax.set_ylim(0, 255); axes(ax, 'field current $I_f$', '$E_0$')
    save_fig(fig, 'dc-occ')

def dc_external():
    fig, ax = plt.subplots(figsize=(6.4, 4.1))
    I = np.linspace(0, 1, 200)
    ax.plot(I, 1.00 - 0.08 * I, color=BLUE, lw=2.4); ax.text(1.01, 0.92, 'separately excited', color=BLUE, va='center')
    ax.plot(I, 1.00 - 0.08 * I - 0.14 * I ** 2.2, color=NAVY, lw=2.4); ax.text(1.01, 0.77, 'shunt', color=NAVY, va='center')
    ax.plot(I, 1.00 + 0.18 * I - 0.06 * I ** 2, color=GREEN, lw=2.4); ax.text(1.01, 1.12, 'over-compound', color=GREEN, va='center')
    ax.plot(I, 1.00 + 0.08 * I - 0.08 * I ** 2, color=PURPLE, lw=2.4, ls='--'); ax.text(1.01, 1.0, 'flat-compound', color=PURPLE, va='center')
    ax.plot(I, 1.00 - 0.06 * I - 0.38 * I ** 1.5, color=RED, lw=2.4); ax.text(1.01, 0.56, 'differential', color=RED, va='center')
    ax.plot(I, 0.05 + 1.25 * I * (1.25 - I), color=ORANGE, lw=2.4); ax.text(0.2, 0.12, 'series\n(rises with load)', color=ORANGE, fontsize=10)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.3); axes(ax, 'load current $I_L$', '$V$')
    save_fig(fig, 'dc-external')

def dc_motor_char():
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4)); I = np.linspace(0.08, 1, 200)
    sh, se, cp = NAVY, RED, GREEN
    a = axs[0]; a.plot(I, 1 - 0.08 * I, color=sh, lw=2.4); a.plot(I, 0.13 / I, color=se, lw=2.4); a.plot(I, 1.02 - 0.4 * I, color=cp, lw=2.4)
    a.set_ylim(0, 1.4); axes(a, '$I_a$', '$N$'); a.set_title('Speed – current', color=NAVY, fontsize=11)
    a = axs[1]; a.plot(I, 0.9 * (I - 0.05), color=sh, lw=2.4); a.plot(I, np.where(I < 0.5, 2.2 * I ** 2, 1.1 * I), color=se, lw=2.4); a.plot(I, (0.9 * (I - 0.05) + np.where(I < 0.5, 2.2 * I ** 2, 1.1 * I)) / 2, color=cp, lw=2.4)
    a.set_ylim(0, 1.4); axes(a, '$I_a$', '$T$'); a.set_title('Torque – current', color=NAVY, fontsize=11)
    a = axs[2]; T = np.linspace(0.02, 1, 200); a.plot(T, 1 - 0.09 * T, color=sh, lw=2.4); a.plot(T, 0.22 / np.sqrt(T), color=se, lw=2.4); a.plot(T, 1.02 - 0.4 * T, color=cp, lw=2.4)
    a.set_ylim(0, 1.4); axes(a, '$T$', '$N$'); a.set_title('Speed – torque', color=NAVY, fontsize=11)
    for c, t in ((sh, 'shunt: almost constant speed'), (se, 'series: $N \\propto 1/I_a$, $T \\propto I_a^2$ (before saturation)'), (cp, 'cumulative compound: in between')):
        axs[0].plot([], [], color=c, lw=2.4, label=t)
    fig.legend(loc='lower center', ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.1), fontsize=10)
    fig.tight_layout(); save_fig(fig, 'dc-motor-char')

def dc_speed_control():
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); N = np.linspace(0, 2, 300)
    T = np.where(N <= 1, 1, 1 / np.maximum(N, 1e-3)); P = np.where(N <= 1, N, 1)
    ax.plot(N, T, color=BLUE, lw=2.6, label='torque available'); ax.plot(N, P, color=ORANGE, lw=2.6, ls='--', label='power')
    ax.axvline(1, color=GREY, ls=':', lw=1.4); ax.text(1, 1.32, 'base (rated) speed', ha='center', color=GREY, fontsize=10)
    ax.text(0.5, 1.12, 'armature voltage control\n(constant torque)', ha='center', color=BLUE, fontsize=10)
    ax.text(1.5, 1.12, 'field weakening\n(constant power)', ha='center', color=ORANGE, fontsize=10)
    ax.set_ylim(0, 1.45); ax.set_xlim(0, 2); axes(ax, 'speed $N$', ''); ax.legend(loc='lower right', frameon=False, fontsize=10)
    save_fig(fig, 'dc-speed-control')

# ===================== Transformers =====================
def tr_load_phasor():
    fig, ax = plt.subplots(figsize=(6.2, 4.4)); ax.set_aspect('equal'); ax.axis('off')
    phi = np.radians(32); V2 = np.array([5.0, 0]); Iu = np.array([np.cos(-phi), np.sin(-phi)])
    IR = 0.55 * Iu; IX = 1.35 * np.array([-Iu[1], Iu[0]])
    arrow(ax, (0, 0), V2, NAVY, '$V_2$', (0, -0.3))
    arrow(ax, (0, 0), 2.6 * Iu, RED, '$I_2$ (lags by $\\varphi$)', (-0.1, -0.55), fs=11)
    p1 = V2 + IR; arrow(ax, V2, p1, ORANGE, '$I_2R_{02}$', (0.15, -0.35), fs=11)
    p2 = p1 + IX; arrow(ax, p1, p2, GREEN, '$I_2X_{02}$', (0.75, 0), fs=11)
    arrow(ax, (0, 0), p2, PURPLE, '$E_2 = KV_1$ (no-load $V_2$)', (-0.7, 0.45), fs=11)
    ax.text(0.9, -0.2, '$\\varphi$', color=RED, fontsize=12)
    ax.text(3.0, -2.35, 'Regulation ≈ $\\dfrac{I_2R_{02}\\cos\\varphi + I_2X_{02}\\sin\\varphi}{V_2}$  (+ lagging, − leading)', ha='center', fontsize=11, color=NAVY)
    ax.set_xlim(-0.3, 6.6); ax.set_ylim(-2.7, 1.9); save_fig(fig, 'tr-load-phasor')

def tr_efficiency():
    fig, ax = plt.subplots(figsize=(6.4, 4)); x = np.linspace(0.02, 1.25, 300); Pi, Pc = 1.0, 4.0
    eta = 100 * x * 100 / (x * 100 + Pi + x ** 2 * Pc)
    ax.plot(x, eta, color=NAVY, lw=2.6); ax.set_ylim(90, 100); ax.set_xlim(0, 1.25)
    xm = np.sqrt(Pi / Pc); em = 100 * xm * 100 / (xm * 100 + 2 * Pi)
    ax.plot(xm, em, 'o', color=NAVY); ax.text(xm, em + 0.35, '$\\eta_{max}$', ha='center', color=NAVY, fontsize=13)
    ax.axvline(xm, color=GREY, ls=':'); axes(ax, 'load (fraction of full load) $x$', '$\\eta$')
    b = ax.twinx(); b.spines['right'].set_visible(True); b.set_yticks([]); b.set_ylim(0, 6.5)
    b.plot(x, np.full_like(x, Pi), color=ORANGE, ls='--', lw=2.2); b.text(1.24, Pi + 0.25, 'iron loss $P_i$ (constant)', color=ORANGE, ha='right', fontsize=10)
    b.plot(x, x ** 2 * Pc, color=RED, lw=2.2); b.text(1.0, 5.6, 'copper loss $x^2P_{cu}$', color=RED, ha='right', fontsize=10); b.text(1.25, 6.75, 'losses', color=GREY, ha='center', fontsize=10)
    ax.text(xm + 0.02, 90.4, '$x=\\sqrt{P_i/P_{cu}}$\ncopper loss = iron loss', color=GREY, fontsize=10)
    save_fig(fig, 'tr-efficiency')

def tr_parallel():
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2, fontsize=12, lw=1.8)
        elm.SourceSin().up().length(4).label('$E$ (same ratio)', loc='bot').color(RED)
        elm.Line().right().length(1.2); d.push()
        elm.Line().up().length(0.8); elm.RBox().right().length(3).label('$Z_A$', loc='center').color(BLUE); elm.Line().down().length(0.8); d.pop()
        elm.Line().down().length(0.8); elm.RBox().right().length(3).label('$Z_B$', loc='center').color(GREEN); elm.Line().up().length(0.8)
        elm.Line().right().length(1.2); elm.Resistor().down().length(4).label('load', loc='bot'); elm.Line().left().length(5.4)
        elm.Label().at((2.7, 5.4)).label('$I_A$ →', color=BLUE); elm.Label().at((2.7, 2.6)).label('$I_B$ →', color=GREEN)
    save_d(d, 'tr-parallel')

# ===================== Induction machines =====================
def im_torque(s, R2=0.12, X=0.5): return s * R2 / (R2 ** 2 + (s * X) ** 2)

# ===================== Synchronous machines =====================
def sm_phasors():
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.9))
    for a in axs: a.set_aspect('equal'); a.axis('off')
    # generator, lagging pf: E = V + I Ra + j I Xs
    a = axs[0]; phi = np.radians(30); V = np.array([4.0, 0]); I = 1.8 * np.array([np.cos(-phi), np.sin(-phi)]); u = I / np.linalg.norm(I)
    p1 = V + 0.35 * u; p2 = p1 + 1.7 * np.array([-u[1], u[0]])
    arrow(a, (0, 0), V, NAVY, '$V$', (0, -0.3)); arrow(a, (0, 0), I, RED, '$I$ (lagging)', (0.2, -0.45), fs=11)
    arrow(a, V, p1, ORANGE, '$IR_a$', (0.35, -0.3), lw=2, fs=10); arrow(a, p1, p2, GREEN, '$jIX_s$', (0.55, 0), fs=11); arrow(a, (0, 0), p2, PURPLE, '$E$', (-0.3, 0.35))
    a.text(1.25, 0.18, '$\\delta$', color=PURPLE, fontsize=13); a.set_title('Generator, lagging pf\n$E = V + IR_a + jIX_s$ ($E>V$)', color=NAVY, fontsize=11)
    a.set_xlim(-0.3, 5.6); a.set_ylim(-1.6, 2.4)
    # motor over-excited (leading): E = V - jIXs
    for a, lead, t in ((axs[1], True, 'Motor, OVER-excited\n$I$ leads, $E>V$ (gives Q like a capacitor)'), (axs[2], False, 'Motor, UNDER-excited\n$I$ lags, $E<V$ (takes Q like an inductor)')):
        ang = np.radians(35 if lead else -35); I = 1.7 * np.array([np.cos(ang), np.sin(ang)]); u = I / np.linalg.norm(I)
        V = np.array([4.0, 0]); drop = 1.9 * np.array([-u[1], u[0]]); E = V - drop
        arrow(a, (0, 0), V, NAVY, '$V$', (0, 0.3)); arrow(a, (0, 0), I, RED, '$I$', (-0.25, 0.25 if lead else -0.25))
        arrow(a, E, V, GREEN, '$jIX_s$', (0.6, 0), fs=11); arrow(a, (0, 0), E, PURPLE, '$E$', (0, -0.35 if lead else 0.35))
        a.set_title(t, color=NAVY, fontsize=11); a.set_xlim(-0.3, 6); a.set_ylim(-2.2, 2.2)
    fig.tight_layout(); save_fig(fig, 'sm-phasors')

def sm_vcurves():
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.9)); If = np.linspace(0.3, 2.2, 300)
    for P, c, lab in ((0.3, NAVY, '$P_1$'), (0.6, ORANGE, '$P_2$'), (0.9, RED, '$P_3$')):
        f0 = 1 + 0.12 * P; Ia = np.sqrt(P ** 2 + (0.8 * (If - f0)) ** 2); axs[0].plot(If, Ia, color=c, lw=2.4); axs[0].text(2.22, Ia[-1], lab, color=c, va='center')
        pf = P / Ia; axs[1].plot(If, pf, color=c, lw=2.4); axs[1].plot(f0, 1, 'o', color=c, ms=4)
    f0s = [1 + 0.12 * P for P in (0, 0.3, 0.6, 0.9, 1.05)]; axs[0].plot(f0s, [0, .3, .6, .9, 1.05], ':', color=GREEN, lw=2); axs[0].text(1.16, 1.12, 'unity-pf line', color=GREEN, fontsize=10)
    axs[0].text(0.45, 1.45, 'under-excited\n(lagging pf)', color=RED, fontsize=10); axs[0].text(1.65, 1.45, 'over-excited\n(leading pf)', color=BLUE, fontsize=10)
    axs[0].set_ylim(0, 1.7); axes(axs[0], 'field current $I_f$', '$I_a$'); axs[0].set_title('V-curves: armature current vs field', color=NAVY, fontsize=11)
    axs[1].set_ylim(0, 1.15); axes(axs[1], 'field current $I_f$', 'pf'); axs[1].set_title('Inverted V-curves: power factor vs field', color=NAVY, fontsize=11)
    axs[1].text(1.12, 1.04, 'pf = 1', color=GREEN, fontsize=10); axs[1].text(0.4, 0.15, 'lagging', color=RED, fontsize=10); axs[1].text(1.85, 0.15, 'leading', color=BLUE, fontsize=10)
    fig.tight_layout(); save_fig(fig, 'sm-vcurves')

def sm_power_angle():
    fig, ax = plt.subplots(figsize=(6.6, 3.9)); d = np.linspace(-180, 180, 400)
    ax.axhline(0, color='k', lw=1.2); ax.axvline(0, color='k', lw=1.2)
    ax.plot(d, np.sin(np.radians(d)), color=NAVY, lw=2.6)
    ax.axvspan(-90, 90, color=GREEN, alpha=.07); ax.text(-40, 0.6, 'stable\n$|\\delta| < 90°$', color=GREEN, ha='center', fontsize=10)
    ax.plot(90, 1, 'o', color=RED); ax.text(90, 1.1, '$P_{max}=\\dfrac{EV}{X_s}$ at 90°', color=RED, ha='center', fontsize=10)
    ax.text(110, -0.55, 'generator: $\\delta>0$, $P>0$', color=BLUE, fontsize=10); ax.text(-175, 0.45, 'motor: $\\delta<0$\n(rotor lags)', color=ORANGE, fontsize=10)
    ax.set_xticks([-180, -90, 0, 90, 180]); ax.set_yticks([]); ax.set_xlabel('load angle $\\delta$ (degrees)')
    ax.set_title('$P = \\dfrac{EV}{X_s}\\sin\\delta$', color=NAVY); ax.set_ylim(-1.3, 1.35); save_fig(fig, 'sm-power-angle')

def W(a, b): elm.Line().endpoints(a, b)
def L(xy, t, c='black', fs=12, ha='center'): elm.Label().at(xy).label(t, color=c, fontsize=fs, halign=ha)
def COIL(a, b, c, loops=4): return elm.Inductor2(loops=loops).endpoints(a, b).color(c)
def TERM(xy): elm.Dot(open=True).at(xy)

def dc_connections():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.7)
        def arm(x): elm.Motor().endpoints((x, 3), (x, 0)); L((x, 1.5), 'A', fs=12)
        def terms(x0, x1): W((x0, 3), (x1, 3)); W((x0, 0), (x1, 0)); TERM((x1, 3)); TERM((x1, 0))
        x = 2.6; L((x - 0.6, 4.1), 'Separately excited', NAVY, 12.5)
        elm.BatteryCell().endpoints((x - 2.4, 0.7), (x - 2.4, 2.3)); W((x - 2.4, 2.3), (x - 1.2, 2.3)); W((x - 2.4, 0.7), (x - 1.2, 0.7))
        COIL((x - 1.2, 2.3), (x - 1.2, 0.7), ORANGE); L((x - 3.0, 1.5), '$V_f$', RED); L((x - 1.75, 2.75), 'F', ORANGE)
        arm(x); terms(x, x + 1.4)
        x = 6.6; L((x + 1.1, 4.1), 'Shunt', NAVY, 12.5); arm(x); terms(x, x + 2.4); COIL((x + 1.6, 3), (x + 1.6, 0), ORANGE, 5); L((x + 2.35, 1.5), '$R_{sh}$', ORANGE)
        x = 11.0; L((x + 1.1, 4.1), 'Series', NAVY, 12.5); arm(x); COIL((x, 3), (x + 1.8, 3), RED, 3); W((x + 1.8, 3), (x + 2.4, 3)); TERM((x + 2.4, 3)); W((x, 0), (x + 2.4, 0)); TERM((x + 2.4, 0)); L((x + 0.9, 3.55), '$R_{se}$', RED)
        x = 15.4; L((x + 1.4, 4.1), 'Long-shunt compound', NAVY, 12.5); arm(x); COIL((x, 3), (x + 1.6, 3), RED, 3); W((x + 1.6, 3), (x + 3.0, 3)); TERM((x + 3.0, 3))
        COIL((x + 2.3, 3), (x + 2.3, 0), ORANGE, 5); W((x, 0), (x + 3.0, 0)); TERM((x + 3.0, 0)); L((x + 0.8, 3.55), '$R_{se}$', RED); L((x + 3.0, 1.0), '$R_{sh}$', ORANGE)
        x = 20.4; L((x + 1.5, 4.1), 'Short-shunt compound', NAVY, 12.5); arm(x); W((x, 3), (x + 1.1, 3)); COIL((x + 1.1, 3), (x + 1.1, 0), ORANGE, 5)
        COIL((x + 1.1, 3), (x + 2.7, 3), RED, 3); W((x + 2.7, 3), (x + 3.2, 3)); TERM((x + 3.2, 3)); W((x, 0), (x + 3.2, 0)); TERM((x + 3.2, 0))
        L((x + 1.9, 3.55), '$R_{se}$', RED); L((x + 1.85, 1.0), '$R_{sh}$', ORANGE)
    save_d(d, 'dc-connections')

def dc_shunt_motor():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, lw=1.8)
        elm.SourceV().endpoints((0, 0), (0, 3.6)).color(RED); L((-0.6, 1.8), '$V$', RED)
        W((0, 3.6), (2.6, 3.6)); L((1.3, 4.0), '$I_L$ →', RED)
        COIL((2.6, 3.6), (2.6, 0), ORANGE, 5); L((3.5, 2.1), '$R_{sh}$', ORANGE); L((3.6, 1.4), '$I_{sh}$ ↓', ORANGE)
        W((2.6, 3.6), (5.6, 3.6)); L((4.1, 4.0), '$I_a$ →', BLUE)
        elm.Resistor().endpoints((5.6, 3.6), (5.6, 2.1)); L((6.2, 2.85), '$R_a$')
        elm.Motor().endpoints((5.6, 2.1), (5.6, 0)); L((5.6, 1.05), 'M', fs=12); L((6.5, 1.05), '$E_b$', BLUE)
        W((5.6, 0), (0, 0))
    save_d(d, 'dc-shunt-motor')

def tr_ideal():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, lw=1.8)
        t = elm.Transformer(t1=6, t2=6, core=True).at((2, 3)).anchor('p1')
        y0 = t.p2[1]
        elm.SourceSin().endpoints((0, y0), (0, 3)).color(RED); L((-0.95, (3 + y0) / 2), '$V_1$', RED)
        W((0, 3), t.p1); W((0, y0), t.p2); L((1.0, 3.4), '$I_1$ →', RED)
        x2 = t.s1[0] + 2.0; W(t.s1, (x2, 3)); W(t.s2, (x2, y0)); L((t.s1[0] + 1.0, 3.4), '$I_2$ →', BLUE)
        elm.Resistor().endpoints((x2, 3), (x2, y0)).color(BLUE); L((x2 + 0.9, (3 + y0) / 2), 'load', BLUE)
        L((t.s1[0] + 0.7, (3 + y0) / 2), '$V_2$', BLUE); L((t.p1[0] - 0.55, (3 + y0) / 2 + 0.6), '$N_1$'); L((t.s1[0] + 0.0, y0 - 0.45), '$N_2$')
        L(((t.p1[0] + t.s1[0]) / 2, 3.6), 'core', GREY, 11)
    save_d(d, 'tr-ideal')

def _shunt(xc, ytop, ybot, c, labs, coil_right=True):
    W((xc, ytop), (xc, ytop - 0.5)); W((xc - 0.6, ytop - 0.5), (xc + 0.6, ytop - 0.5))
    elm.Resistor().endpoints((xc - 0.6, ytop - 0.5), (xc - 0.6, ybot)).color(c); COIL((xc + 0.6, ytop - 0.5), (xc + 0.6, ybot), c, 4)
    L((xc - 1.15, (ytop + ybot) / 2 - 0.2), labs[0], c); L((xc + 1.15, (ytop + ybot) / 2 - 0.2), labs[1], c)

def tr_equivalent():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.7)
        y = 0; TERM((0, 3)); elm.Resistor().endpoints((0, 3), (1.8, 3)).label('$R_1$'); COIL((1.8, 3), (3.6, 3), 'black', 3); L((2.7, 3.55), '$X_1$')
        W((3.6, 3), (5.4, 3)); _shunt(4.5, 3, 0, ORANGE, ('$R_0$', '$X_0$'))
        elm.Resistor().endpoints((5.4, 3), (7.2, 3)).label("$R_2'$"); COIL((7.2, 3), (9.0, 3), 'black', 3); L((8.1, 3.55), "$X_2'$"); TERM((9.0, 3))
        W((0, 0), (9.0, 0)); TERM((0, 0)); TERM((9.0, 0)); L((-0.55, 1.5), '$V_1$', RED); L((9.6, 1.5), "$V_2'$", BLUE)
        L((4.5, 4.35), 'Exact equivalent circuit (referred to primary)', NAVY, 12.5)
        y = -5.6; TERM((0, y + 3)); W((0, y + 3), (2.5, y + 3)); _shunt(1.6, y + 3, y, ORANGE, ('$R_0$', '$X_0$'))
        elm.Resistor().endpoints((2.5, y + 3), (4.7, y + 3)).label('$R_{01}$'); COIL((4.7, y + 3), (6.9, y + 3), 'black', 3); L((5.8, y + 3.55), '$X_{01}$'); W((6.9, y + 3), (7.7, y + 3)); TERM((7.7, y + 3))
        W((0, y), (7.7, y)); TERM((0, y)); TERM((7.7, y)); L((-0.55, y + 1.5), '$V_1$', RED); L((8.3, y + 1.5), "$V_2'$", BLUE)
        L((3.85, y + 4.35), 'Approximate circuit: shunt branch moved to the input', NAVY, 12.5)
        L((5.1, y + 1.4), "$R_{01}=R_1+R_2'$\n$X_{01}=X_1+X_2'$", GREY, 11)
    save_d(d, 'tr-equivalent')

def tr_tests():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.7)
        def test(x0, title, src, sides):
            t = elm.Transformer(t1=5, t2=5, core=True).at((x0 + 5.6, 3)).anchor('p1'); y0 = t.p2[1]
            elm.SourceSin().endpoints((x0, y0), (x0, 3)).color(RED); L((x0 - 0.2, y0 - 0.55), src, RED, 11)
            elm.MeterA().endpoints((x0, 3), (x0 + 1.8, 3)); elm.RBox().endpoints((x0 + 1.8, 3), (x0 + 3.6, 3)); L((x0 + 2.7, 3), 'W', fs=11); elm.Line().endpoints((x0 + 2.7, 2.75), (x0 + 2.7, y0)).linestyle('--').color(GREY); L((x0 + 3.1, (3 + y0) / 2), 'PC', GREY, 10)
            W((x0 + 3.6, 3), t.p1); elm.MeterV().endpoints((x0 + 4.4, 3), (x0 + 4.4, y0)); W((x0, y0), t.p2)
            L((t.p1[0] - 0.5, y0 - 0.45), sides[0]); L((t.s1[0] + 0.5, y0 - 0.45), sides[1]); L((x0 + 3.2, 4.3), title, NAVY, 12.5)
            return t, y0
        t, y0 = test(0, 'Open-circuit test → iron loss', 'rated $V$ on LV', ('LV', 'HV'))
        TERM(t.s1); TERM(t.s2); L((t.s1[0] + 1.0, (3 + y0) / 2), 'open', GREY)
        t, y0 = test(11, 'Short-circuit test → copper loss', 'low $V$ (5–10 %) on HV', ('HV', 'LV'))
        W(t.s1, (t.s1[0] + 0.9, 3)); W((t.s1[0] + 0.9, 3), (t.s1[0] + 0.9, y0)); W((t.s1[0] + 0.9, y0), t.s2); L((t.s1[0] + 1.6, (3 + y0) / 2), 'short', GREY)
    save_d(d, 'tr-tests')

def tr_auto():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.8)
        elm.SourceSin().endpoints((0, 0), (0, 4.2)).color(RED); L((-0.6, 2.1), '$V_1$', RED)
        W((0, 4.2), (3, 4.2)); L((1.5, 4.6), '$I_1$ →', RED)
        COIL((3, 4.2), (3, 2.4), ORANGE, 3); elm.Dot().at((3, 2.4)); COIL((3, 2.4), (3, 0), GREEN, 4); W((3, 0), (0, 0))
        L((2.0, 3.3), '$N_1-N_2$', ORANGE); L((2.2, 1.2), '$N_2$', GREEN)
        W((3, 2.4), (5.4, 2.4)); L((4.2, 2.8), '$I_2$ →', BLUE); elm.Resistor().endpoints((5.4, 2.4), (5.4, 0)).color(BLUE); W((5.4, 0), (3, 0))
        L((6.4, 1.2), 'load $V_2$', BLUE); L((3.9, 0.5), '$I_2-I_1$', GREEN, 11, 'left')
    save_d(d, 'tr-auto')

def im_equivalent():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.7)
        TERM((0, 3)); elm.Resistor().endpoints((0, 3), (1.8, 3)).label('$R_1$'); COIL((1.8, 3), (3.6, 3), 'black', 3); L((2.7, 3.55), '$X_1$')
        W((3.6, 3), (5.4, 3)); _shunt(4.5, 3, 0, ORANGE, ('$R_c$', '$X_m$'))
        elm.Resistor().endpoints((5.4, 3), (7.2, 3)).label("$R_2'$"); COIL((7.2, 3), (9.0, 3), 'black', 3); L((8.1, 3.55), "$X_2'$")
        elm.ResistorVar().endpoints((9.0, 3), (9.0, 0)).color(RED); L((11.3, 1.5), "$R_2'\\,\\dfrac{1-s}{s}$\n(mechanical load)", RED, 11)
        W((9.0, 0), (0, 0)); TERM((0, 0)); L((-0.55, 1.5), '$V_1$', RED)
        L((4.6, 4.4), "$\\dfrac{R_2'}{s} = R_2'$ (rotor copper loss) $+\\ R_2'\\dfrac{1-s}{s}$ (mechanical power)", NAVY, 11.5)
    save_d(d, 'im-equivalent')

def im_cap_start():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, lw=1.8)
        elm.SourceSin().endpoints((0, 0), (0, 4.4)).color(RED); L((-1.6, 2.2), '1-φ AC', RED)
        W((0, 4.4), (5.0, 4.4)); COIL((2.0, 4.4), (2.0, 0), BLUE, 5); L((3.3, 2.6), 'main', BLUE); L((3.3, 2.0), 'winding', BLUE)
        elm.Capacitor().endpoints((5.0, 4.4), (5.0, 3.2)).color(GREEN); L((5.6, 3.8), '$C$', GREEN)
        elm.Switch().endpoints((5.0, 3.2), (5.0, 1.9)); L((7.6, 2.55), 'centrifugal switch\n(opens near 75 % speed)', 'black', 10.5)
        COIL((5.0, 1.9), (5.0, 0), ORANGE, 3); L((6.4, 0.95), 'auxiliary\nwinding', ORANGE, 11); W((5.0, 0), (0, 0))
    save_d(d, 'im-cap-start')

def tr_noload():
    fig, ax = plt.subplots(figsize=(5.4, 4.6)); ax.set_aspect('equal'); ax.axis('off')
    arrow(ax, (0, 0), (3.6, 0), NAVY); ax.text(3.6, -0.32, '$\\Phi_m$ (reference)', color=NAVY, fontsize=12, ha='right')
    arrow(ax, (0, 0), (0, 2.8), RED, '$V_1$', (-0.35, 0.7))
    arrow(ax, (0, 0), (0, -2.4), GREY, '$E_1$', (-0.35, -0.6))
    a = np.radians(14); I0 = 2.3 * np.array([np.cos(a), np.sin(a)])
    arrow(ax, (0, 0), I0, GREEN, '$I_0$', (0.1, 0.38)); arrow(ax, (0, 0), (I0[0], 0), PURPLE, '$I_\\mu$', (0.25, -0.62), lw=2)
    ax.plot([I0[0], I0[0]], [0, I0[1]], ':', color=GREY); arrow(ax, (0, 0), (0, I0[1]), ORANGE, '$I_w$', (-0.4, 0), lw=2.6)
    t = np.linspace(np.radians(14), np.radians(90), 30); ax.plot(0.8 * np.cos(t), 0.8 * np.sin(t), color=GREEN, lw=1); ax.text(0.62, 0.95, '$\\varphi_0$', color=GREEN, fontsize=12)
    ax.text(0.6, -3.05, '$I_0$ lies close to $\\Phi$: it is mostly magnetising current\n$I_w=I_0\\cos\\varphi_0$ (core loss),  $I_\\mu=I_0\\sin\\varphi_0$ ($\\varphi_0$ ≈ 75–85°)', fontsize=10.5, color=NAVY, ha='center')
    ax.set_xlim(-1.2, 3.9); ax.set_ylim(-3.5, 3.1); save_fig(fig, 'tr-noload-phasor')

def im_rmf():
    # three stator axes A, B, C at 120°; i_A = cos wt, i_B = cos(wt-120), i_C = cos(wt-240)
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 4.2)); ax_ang = {'A': 90, 'B': 210, 'C': 330}; col = {'A': RED, 'B': ORANGE, 'C': BLUE}
    for a, wt in zip(axs, (0, 60, 120)):
        a.set_aspect('equal'); a.axis('off'); t = np.linspace(0, 2 * np.pi, 200); a.plot(1.5 * np.cos(t), 1.5 * np.sin(t), ':', color=GREY, lw=1.2)
        tot = np.zeros(2)
        for k, sh in (('A', 0), ('B', 120), ('C', 240)):
            ang = np.radians(ax_ang[k]); ax_u = np.array([np.cos(ang), np.sin(ang)])
            a.plot([0, 1.85 * ax_u[0]], [0, 1.85 * ax_u[1]], color=col[k], lw=0.8, alpha=.5); a.text(2.05 * ax_u[0], 2.05 * ax_u[1], k + ' axis', color=col[k], ha='center', va='center', fontsize=10)
            i = np.cos(np.radians(wt - sh)); v = i * ax_u; tot += v
            if abs(i) > 1e-6: arrow(a, (0, 0), v, col[k], lw=2)
        arrow(a, (0, 0), tot, NAVY, lw=3.4); r = np.linalg.norm(tot)
        a.text(0, -2.35, f'$\\omega t$ = {wt}°:  $i_A$={np.cos(np.radians(wt)):.1f}, $i_B$={np.cos(np.radians(wt-120)):.1f}, $i_C$={np.cos(np.radians(wt-240)):.1f}\n|B| = {r:.1f} $B_m$', ha='center', fontsize=10, color=NAVY)
        a.set_xlim(-2.4, 2.4); a.set_ylim(-2.75, 2.3)
    fig.suptitle('Resultant field (navy) = $B_A+B_B+B_C$: always $1.5\\,B_m$, turns 60° when $\\omega t$ moves 60°  (A → B → C)', color=NAVY, fontsize=11.5, y=1.0)
    fig.tight_layout(); save_fig(fig, 'im-rmf')

def im_torque_slip():
    fig, ax = plt.subplots(figsize=(7.4, 4.4)); s = np.linspace(2, -1, 800); N = 1 - s; T = im_torque(s)
    ax.plot(N, T, color=NAVY, lw=2.6)
    ax.axvspan(-1, 0, color=RED, alpha=.07); ax.axvspan(0, 1, color=BLUE, alpha=.07); ax.axvspan(1, 2, color=GREEN, alpha=.07)
    ax.text(-0.5, -1.05, 'braking / plugging\n$s>1$', ha='center', color=RED, fontsize=10.5); ax.text(0.5, -1.05, 'motoring\n$0<s<1$', ha='center', color=BLUE, fontsize=10.5)
    ax.text(1.5, 0.95, 'generating\n$s<0$ ($N>N_s$)', ha='center', color=GREEN, fontsize=10.5)
    sm = 0.12 / 0.5; Tm = im_torque(sm); ax.plot(1 - sm, Tm, 'o', color=RED); ax.text(0.55, Tm + 0.1, '$T_{max}$ at $s_m=R_2/X_2$', ha='center', color=RED, fontsize=10.5)
    ax.plot(0, im_torque(1), 'o', color=ORANGE); ax.text(0.05, im_torque(1) - 0.16, 'starting torque\n($s=1$, $N=0$)', color=ORANGE, fontsize=10)
    ax.plot(1, 0, 'o', color=GREEN); ax.text(1.05, -0.17, '$N_s$: $s=0$, $T=0$', color=GREEN, fontsize=10)
    ax.set_xlim(-1, 2); ax.set_ylim(-1.3, 1.3); ax.spines['bottom'].set_position('zero'); ax.spines['left'].set_position('zero')
    ax.set_xticks([]); ax.set_yticks([]); ax.text(2.0, 0.07, 'speed', ha='right', fontsize=11); ax.text(0.04, 1.22, '$T$', fontsize=12)
    save_fig(fig, 'im-torque-slip')

def im_rotor_resistance():
    fig, ax = plt.subplots(figsize=(6.6, 4.2)); s = np.linspace(1, 0.0005, 500); N = 1 - s
    for R2, c, l, dx in ((0.05, NAVY, 'low $R_2$', 0), (0.2, ORANGE, 'medium $R_2$', 0), (0.5, RED, '$R_2=X_2$: $T_{st}=T_{max}$', 0.17)):
        T = im_torque(s, R2); ax.plot(N, T, color=c, lw=2.4); k = np.argmax(T); ax.text(N[k] + dx, T[k] + 0.06, l, color=c, fontsize=10, ha='center')
    ax.axhline(1.0, color=GREY, ls=':', lw=1.3)
    ax.set_title('Adding rotor resistance: $T_{max}$ stays the SAME,\nit only moves to a higher slip (lower speed)', color=NAVY, fontsize=10.5, pad=22)
    ax.set_xlim(0, 1.02); ax.set_ylim(0, 1.25); axes(ax, 'speed  (0 → $N_s$)', '$T$'); save_fig(fig, 'im-rotor-resistance')

def sm_occ_scc():
    fig, ax = plt.subplots(figsize=(6.4, 4)); If = np.linspace(0, 2.5, 300)
    E = 2.56 * If / (0.6 + If); ax.plot(If, E, color=NAVY, lw=2.6); ax.text(2.45, E[-1] + 0.12, 'OCC: $E$', color=NAVY, ha='right')
    ax.plot(If, 0.75 * If, color=RED, lw=2.6); ax.text(2.45, 0.75 * 2.45 - 0.3, 'SCC: $I_{sc}$ (straight line)', color=RED, ha='right')
    x = 1.0; e = 2.56 * x / 1.6; ax.plot([x, x], [0, e], ':', color=GREY); ax.plot(x, e, 'o', color=NAVY); ax.plot(x, 0.75 * x, 'o', color=RED)
    ax.text(x + 0.06, 0.32, '$Z_s=\\dfrac{E_{oc}}{I_{sc}}$ at the same $I_f$', color=GREEN, fontsize=11)
    ax.set_xlim(0, 2.5); ax.set_ylim(0, 2.6); axes(ax, 'field current $I_f$', ''); save_fig(fig, 'sm-occ-scc')

ALL = [dc_connections, dc_shunt_motor, dc_occ, dc_external, dc_motor_char, dc_speed_control, tr_ideal, tr_equivalent, tr_noload, tr_load_phasor,
       tr_tests, tr_efficiency, tr_auto, tr_parallel, im_rmf, im_torque_slip, im_rotor_resistance, im_equivalent, im_cap_start, sm_phasors, sm_vcurves, sm_occ_scc, sm_power_angle]
if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in ALL:
        if only and f.__name__ not in only: continue
        try: f(); print('ok', f.__name__)
        except Exception as e: print('FAIL', f.__name__, repr(e)[:300])
