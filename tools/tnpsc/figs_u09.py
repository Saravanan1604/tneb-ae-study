"""Unit 9 textbook diagrams, drawn from the equations so every curve and number is right.
Output: tnpsc-app/img/fig/u09-*.svg.   Usage: python3 tools/tnpsc/figs_u09.py [png] [names...]"""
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
    fig.savefig(f'{OUT}/u09-{name}.svg', bbox_inches='tight', transparent=True)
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
    d.save(f'{OUT}/u09-{name}.svg', transparent=True)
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

# ===================== p1: 8085 block diagram =====================
def arch8085():
    fig, ax = blank(11, 5.6, (0, 12), (0, 7))
    ax.add_patch(FancyBboxPatch((0.4, 4.25), 11.2, 0.5, boxstyle='round,pad=0.02,rounding_size=0.1', fc='#fde3c8', ec=ORANGE, lw=2))
    ax.text(6, 4.5, '8-bit internal data bus (two-way)', ha='center', va='center', color='#8a4a00', fontsize=11.5, fontweight='bold')
    rect(ax, 3.0, 6.0, 4.6, 1.0, 'Interrupt control', RED, sub='TRAP, RST 7.5, 6.5, 5.5, INTR (INTA out)')
    rect(ax, 8.6, 6.0, 4.2, 1.0, 'Serial I/O control', PURPLE, sub='SID in, SOD out')
    for x in (3.0, 8.6): dbl(ax, (x, 5.5), (x, 4.75), GREY)
    cols = [(1.35, 'Accumulator', BLUE, 'A, 8-bit'), (3.55, 'ALU', RED, '+ temp reg'), (5.6, 'Flags', GREEN, 'S Z AC P CY'),
            (7.75, 'Instruction reg.', TEAL, '→ decoder'), (10.3, 'Register array', PURPLE, 'B C, D E, H L\nSP, PC (16-bit)')]
    for x, t, c, s in cols:
        rect(ax, x, 3.1, 1.95 if x < 10 else 2.3, 1.15, t, c, fs=10, sub=s); dbl(ax, (x, 4.25), (x, 3.68), GREY)
    arr(ax, (2.33, 3.1), (2.57, 3.1), NAVY, lw=1.6); arr(ax, (4.53, 3.1), (4.62, 3.1), NAVY, lw=1.6)
    rect(ax, 3.0, 1.0, 5.2, 1.1, 'Timing and control', NAVY, sub='CLK, ALE, RD, WR, IO/M, S1 S0, READY, HOLD')
    arr(ax, (7.75, 2.52), (5.6, 1.35), NAVY, lw=1.6)
    rect(ax, 7.6, 1.0, 2.2, 1.1, 'A15–A8', TEAL, sub='address buffer')
    rect(ax, 10.3, 1.0, 2.5, 1.1, 'AD7–AD0', ORANGE, sub='address/data buffer')
    for x in (7.6, 10.3): ax.plot([x, x], [1.55, 2.52], color=GREY, lw=2)
    ax.text(6.0, 0.05, 'ALE = 1: AD7–AD0 carry the low address (latched); ALE = 0: they carry data', ha='center', fontsize=9.5, color='#555')
    save_fig(fig, 'arch8085')

# ===================== p4: 8255 control word =====================
def cw8255():
    fig, ax = blank(11, 3.9, (0, 16), (0, 5.6))
    bits = [('D7', '1', 'I/O mode\n(0 = BSR)', NAVY), ('D6', '', 'Group A mode\n00 = 0, 01 = 1,\n1X = 2', RED), ('D5', '', '', RED),
            ('D4', '', 'Port A\n1 = in\n0 = out', RED), ('D3', '', 'Port C upper\n1 = in\n0 = out', RED),
            ('D2', '', 'Group B mode\n0 = 0\n1 = 1', BLUE), ('D1', '', 'Port B\n1 = in\n0 = out', BLUE), ('D0', '', 'Port C lower\n1 = in\n0 = out', BLUE)]
    for i, (b, v, m, c) in enumerate(bits):
        x = 0.6 + i * 1.85
        ax.add_patch(plt.Rectangle((x, 3.0), 1.85, 1.0, fc='#eef3fb' if c == BLUE else ('#fdecee' if c == RED else '#e8ebf3'), ec=c, lw=2))
        ax.text(x + 0.925, 4.3, b, ha='center', fontsize=12, fontweight='bold', color=c)
        if v: ax.text(x + 0.925, 3.5, v, ha='center', va='center', fontsize=14, fontweight='bold', color=c)
        if m: ax.text(x + (1.85 if b == 'D6' else 0.925), 2.75, m, ha='center', va='top', fontsize=9.5, color=c)
    ax.text(0.6 + 1.85 * 2.5, 5.2, 'Group A  (port A + port C upper)', ha='center', color=RED, fontsize=11, fontweight='bold')
    ax.text(0.6 + 1.85 * 6.5, 5.2, 'Group B  (port B + port C lower)', ha='center', color=BLUE, fontsize=11, fontweight='bold')
    ax.text(8, 0.35, 'All ports output, mode 0:  1 00 0 0 0 0 0 = 80H        All ports input, mode 0:  1 00 1 1 0 1 1 = 9BH',
            ha='center', fontsize=10.5, color=NAVY, fontweight='bold')
    save_fig(fig, 'cw8255')

# ===================== s2: radix-2 butterfly =====================
def butterfly():
    fig, ax = blank(8, 3.6, (0, 10), (0, 4.4))
    a, b = (1.2, 3.4), (1.2, 0.9); A, B = (8.6, 3.4), (8.6, 0.9)
    for p in (a, b, A, B): ax.plot(*p, 'o', color=NAVY, ms=8)
    ax.text(0.9, 3.4, 'a', ha='right', va='center', fontsize=15, color=NAVY); ax.text(0.9, 0.9, 'b', ha='right', va='center', fontsize=15, color=NAVY)
    ax.plot([1.2, 3.0], [0.9, 0.9], color=NAVY, lw=2); ax.text(2.1, 1.25, '$W_N^{\\,k}$', ha='center', fontsize=15, color=ORANGE)
    for p, q, c in [((1.2, 3.4), A, BLUE), ((1.2, 3.4), B, BLUE), ((3.0, 0.9), A, RED), ((3.0, 0.9), B, RED)]:
        arr(ax, p, (q[0] - 0.15, q[1]), c, lw=2)
    ax.text(7.2, 0.55, '−1', fontsize=14, color=RED, fontweight='bold')
    ax.text(8.9, 3.4, '$A = a + W_N^{\\,k}\\,b$', va='center', fontsize=14, color=BLUE)
    ax.text(8.9, 0.9, '$B = a - W_N^{\\,k}\\,b$', va='center', fontsize=14, color=RED)
    save_fig(fig, 'butterfly')

# ===================== s3: Butterworth vs Chebyshev =====================
def bw_cheby():
    w = np.linspace(0, 2.2, 1200); N = 4
    bw = 1 / np.sqrt(1 + w ** (2 * N))
    T = np.where(w <= 1, np.cos(N * np.arccos(np.minimum(w, 1))), np.cosh(N * np.arccosh(np.maximum(w, 1))))
    e = 0.5; ch = 1 / np.sqrt(1 + e * e * T * T)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(w, bw, color=BLUE, lw=2.6, label='Butterworth (N = 4): maximally flat, monotonic')
    ax.plot(w, ch, color=RED, lw=2.6, label='Chebyshev type I (N = 4): equiripple pass band, sharper cut-off')
    ax.axhline(1 / np.sqrt(1 + e * e), xmax=1 / 2.2 / 1.05, color=RED, ls=':', lw=1.2)
    ax.axhline(1 / np.sqrt(2), xmax=1 / 2.2 / 1.05, color=BLUE, ls=':', lw=1.2); ax.axvline(1, color=GREY, ls='--', lw=1)
    ax.set_yticks([0, 1 / np.sqrt(2), 1 / np.sqrt(1 + e * e), 1]); ax.set_yticklabels(['0', '0.707', '$1/\\sqrt{1+\\epsilon^2}$', '1'])
    ax.set_xticks([0, 1, 2]); ax.set_xticklabels(['0', '$\\Omega_c$', '$2\\Omega_c$'])
    ax.set_xlim(0, 2.3); ax.set_ylim(0, 1.25); axes(ax, 'Ω', '|H(jΩ)|')
    ax.legend(frameon=False, fontsize=10.5, loc='upper right')
    save_fig(fig, 'bw-cheby')

# ===================== c1: PCM chain + delta modulation =====================
def pcm_dm():
    fig = plt.figure(figsize=(11, 6.4)); gs = GridSpec(2, 1, height_ratios=[1, 1.6], hspace=0.25)
    ax = fig.add_subplot(gs[0]); ax.set_xlim(0, 12.6); ax.set_ylim(0, 2.2); ax.axis('off')
    st = [('m(t)', '', GREY), ('Low-pass\nfilter', 'anti-aliasing', TEAL), ('Sampler', '$f_s \\geq 2f_m$', BLUE),
          ('Quantizer', '$L = 2^n$ levels', ORANGE), ('Encoder', 'n bits/sample', PURPLE), ('PCM out', '$R_b = n f_s$', RED)]
    for i, (t, s, c) in enumerate(st):
        x = 0.8 + i * 2.2
        if i in (0, 5): ax.text(x, 1.3, t, ha='center', va='center', fontsize=12, color=c, fontweight='bold'); ax.text(x, 0.55, s, ha='center', fontsize=10.5, color=c)
        else: rect(ax, x, 1.3, 1.7, 1.0, t, c, fs=10.5); ax.text(x, 0.3, s, ha='center', fontsize=10.5, color=c)
        if i < 5: arr(ax, (x + (0.5 if i == 0 else 0.85), 1.3), (x + 2.2 - (0.85 if i < 4 else 0.6), 1.3), NAVY, lw=1.8)
    ax2 = fig.add_subplot(gs[1]); t = np.linspace(0, 10, 2001)
    x = np.where(t < 3, 0.25 * np.sin(2 * np.pi * t / 3) * 0.05, 0) + np.clip((t - 3.5) * 1.4, 0, 3.2) * (t < 7) + 3.2 * (t >= 7) - 0.0
    x = x + np.where(t >= 7, 0.0, 0)
    d = 0.4; n = 41; tk = np.linspace(0, 10, n); y = [0.0]
    for k in range(1, n): y.append(y[-1] + d * (1 if np.interp(tk[k - 1], t, x) >= y[-1] else -1))
    ax2.plot(t, x, color=NAVY, lw=2.4, label='message m(t)')
    ax2.step(tk, y, where='post', color=RED, lw=2, label=f'DM staircase (fixed step Δ)')
    ax2.annotate('slope overload: m(t) rises faster\nthan Δ per sample, staircase lags', (5.2, 1.5), (0.6, 2.7), color=RED, fontsize=10.5,
                 arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.4))
    ax2.annotate('granular noise: flat m(t),\nstaircase hunts ±Δ', (8.6, 3.3), (6.9, 0.6), color=ORANGE, fontsize=10.5,
                 arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.4))
    ax2.text(5.1, -0.85, 'Adaptive DM: step grows on runs of equal bits (beats slope overload)\nand shrinks when bits alternate (cuts granular noise).',
             ha='center', va='top', fontsize=10, color=PURPLE)
    ax2.set_xlim(0, 10.2); ax2.set_ylim(-0.4, 4.2); ax2.set_xticks([]); ax2.set_yticks([]); axes(ax2, 't', '')
    ax2.legend(frameon=False, loc='upper left', fontsize=10.5)
    save_fig(fig, 'pcm-dm')

# ===================== c2: FDM and TDM =====================
def fdm_tdm():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.6), gridspec_kw=dict(wspace=0.25))
    cs = [BLUE, GREEN, ORANGE]
    for i, c in enumerate(cs):
        f0 = 1 + i * 3; a1.add_patch(Polygon([(f0, 0), (f0 + 0.3, 1.6), (f0 + 2.1, 1.6), (f0 + 2.4, 0)], fc=c, alpha=0.25, ec=c, lw=2))
        a1.text(f0 + 1.2, 0.8, f'ch {i + 1}', ha='center', color=c, fontsize=12, fontweight='bold'); a1.text(f0 + 1.2, 1.8, f'$f_{{c{i + 1}}}$', ha='center', color=c, fontsize=12)
        if i: a1.annotate('', (f0, 0.25), (f0 - 0.6, 0.25), arrowprops=dict(arrowstyle='<->', color=RED, lw=1.2))
    a1.text(3.7, -0.45, 'guard band', ha='center', color=RED, fontsize=10)
    a1.set_xlim(0, 10.5); a1.set_ylim(-0.7, 2.4); a1.set_xticks([]); a1.set_yticks([]); axes(a1, 'f', '')
    a1.set_title('FDM: each user its own frequency band, all the time', fontsize=11.5, color=NAVY, fontweight='bold')
    for fr in range(2):
        for i, c in enumerate(cs):
            x = fr * 4.2 + i * 1.3 + 0.3; a2.add_patch(plt.Rectangle((x, 0), 1.2, 1.4, fc=c, alpha=0.25, ec=c, lw=2))
            a2.text(x + 0.6, 0.7, f'{i + 1}', ha='center', va='center', color=c, fontsize=13, fontweight='bold')
        a2.annotate('', (fr * 4.2 + 4.2, 1.75), (fr * 4.2 + 0.3, 1.75), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=1.2))
        a2.text(fr * 4.2 + 2.25, 1.95, f'frame {fr + 1}', ha='center', color=NAVY, fontsize=10)
    a2.set_xlim(0, 9.2); a2.set_ylim(-0.4, 2.4); a2.set_xticks([]); a2.set_yticks([]); axes(a2, 't', '')
    a2.set_title('TDM: each user its own time slot, the whole band', fontsize=11.5, color=NAVY, fontweight='bold')
    save_fig(fig, 'fdm-tdm')

# ===================== n1: OSI layers + topologies =====================
def osi_topo():
    fig = plt.figure(figsize=(11.5, 5.6)); ax = fig.add_axes([0, 0, 0.46, 1]); ax.set_xlim(0, 6); ax.set_ylim(0, 8); ax.axis('off')
    L = [('7', 'Application', 'user services: HTTP, FTP, e-mail', PURPLE), ('6', 'Presentation', 'format, encryption, compression', PURPLE),
         ('5', 'Session', 'opens / closes dialogues', BLUE), ('4', 'Transport', 'process-to-process: TCP, UDP', BLUE),
         ('3', 'Network', 'routing, IP address: router', GREEN), ('2', 'Data link', 'frames, MAC address, HDLC: switch', ORANGE),
         ('1', 'Physical', 'bits on the medium: hub, cable', RED)]
    for i, (n, name, job, c) in enumerate(L):
        y = 7.3 - i * 1.0
        ax.add_patch(FancyBboxPatch((0.25, y - 0.42), 5.5, 0.84, boxstyle='round,pad=0.01,rounding_size=0.08', fc='white', ec=c, lw=2))
        ax.text(0.6, y, n, ha='center', va='center', fontsize=14, fontweight='bold', color=c)
        ax.text(1.0, y + 0.15, name, va='center', fontsize=11.5, fontweight='bold', color=c); ax.text(1.0, y - 0.2, job, va='center', fontsize=9.5, color='#333')
    ax.text(3, 0.05, 'Top to bottom: "All People Seem To Need Data Processing"', ha='center', fontsize=9.5, color='#555')
    pos = [(0.5, 0.55), (0.75, 0.55), (0.5, 0.05), (0.75, 0.05)]
    def node(a, x, y, c): a.plot(x, y, 'o', ms=13, color=c, mec='white', mew=1.5, zorder=3)
    for k, (x0, y0) in enumerate(pos):
        a = fig.add_axes([x0, y0, 0.22, 0.4]); a.set_xlim(-1.4, 1.4); a.set_ylim(-1.5, 1.3); a.axis('off'); a.set_aspect('equal')
        ang = np.pi / 2 + np.arange(5) * 2 * np.pi / 5; P = np.c_[np.cos(ang), np.sin(ang)]
        if k == 0:
            for i in range(5):
                for j in range(i + 1, 5): a.plot(*zip(P[i], P[j]), color=GREY, lw=1.4)
            [node(a, *p, NAVY) for p in P]; t, s = 'Mesh', 'n(n−1)/2 links, n−1 ports each'
        elif k == 1:
            for p in P: a.plot([0, p[0]], [0, p[1]], color=GREY, lw=1.6)
            [node(a, *p, NAVY) for p in P]; node(a, 0, 0, RED); t, s = 'Star', 'hub fails → all fail'
        elif k == 2:
            a.plot([-1.3, 1.3], [-0.2, -0.2], color=GREY, lw=3)
            for x in np.linspace(-1.1, 1.1, 5): a.plot([x, x], [-0.2, 0.4], color=GREY, lw=1.4); node(a, x, 0.4, NAVY)
            t, s = 'Bus', 'one shared cable'
        else:
            a.plot(*np.r_[P, P[:1]].T, color=GREY, lw=1.6); [node(a, *p, NAVY) for p in P]; t, s = 'Ring', 'each node to two neighbours'
        a.text(0, -1.15, t, ha='center', fontsize=12, fontweight='bold', color=NAVY); a.text(0, -1.45, s, ha='center', fontsize=9.5, color='#333')
    save_fig(fig, 'osi-topo')

# ===================== n2: IoT layers =====================
def iot():
    fig, ax = blank(11, 3.2, (0, 12), (0, 3.4))
    L = [('Perception layer', 'sensors, actuators, RFID\nsense the world', GREEN), ('Network layer', 'Wi-Fi, ZigBee, LoRa, 4G/5G,\ngateway: carry the data', BLUE),
         ('Application layer', 'smart home, smart grid,\nmetering: use the data', PURPLE)]
    for i, (t, s, c) in enumerate(L):
        x = 2.0 + i * 4.0; rect(ax, x, 2.0, 3.4, 1.5, t, c, fs=11.5)
        ax.text(x, 0.95, s, ha='center', va='top', fontsize=10, color='#333')
        if i < 2: arr(ax, (x + 1.75, 2.0), (x + 2.25, 2.0), NAVY, lw=2)
    ax.text(6, 3.2, 'Five-layer model adds a processing layer and a business layer', ha='center', fontsize=10, color='#555')
    save_fig(fig, 'iot')

if __name__ == '__main__':
    only = [a for a in sys.argv[1:] if a != 'png']
    for f in [arch8085, cw8255, butterfly, bw_cheby, pcm_dm, fdm_tdm, osi_topo, iot]:
        if not only or f.__name__ in only: f()
