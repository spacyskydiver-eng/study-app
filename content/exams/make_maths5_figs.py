import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Ellipse, Circle

OUT = '/home/claude/study-app/assets/exam-img/'
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans',
                     'axes.grid': True, 'grid.alpha': .3, 'axes.axisbelow': True})

def save(fig, name):
    fig.savefig(OUT + name, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print('wrote', name)

# 1. Calibration curve: protein assay. A = 0.0125 c (c in µg/ml), unknown A=0.46
c = np.array([0, 20, 40, 60, 80, 100])
a = 0.0125 * c
fig, ax = plt.subplots(figsize=(5.2, 3.8))
ax.plot(c, a, 'o', color='#1b4965', ms=6, zorder=3)
xs = np.linspace(0, 100, 50)
ax.plot(xs, 0.0125 * xs, '-', color='#c1121f', lw=1.4)
ax.set_xlabel('protein concentration (µg ml$^{-1}$)')
ax.set_ylabel('absorbance at 595 nm')
ax.set_xlim(0, 105); ax.set_ylim(0, 1.35)
ax.set_title('Standard curve, Bradford protein assay', fontsize=11)
save(fig, 'mb5_calibration.png')

# 2. Straight line through two clear points: y = -1.5x + 9  (through (2,6) and (6,0))
fig, ax = plt.subplots(figsize=(5.2, 3.8))
xs = np.linspace(0, 7, 20)
ax.plot(xs, -1.5 * xs + 9, '-', color='#1b4965', lw=1.6)
ax.plot([2, 6], [6, 0], 'o', color='#c1121f', ms=7, zorder=3)
ax.annotate('A (2, 6)', (2, 6), textcoords='offset points', xytext=(8, 6))
ax.annotate('B (6, 0)', (6, 0), textcoords='offset points', xytext=(-10, 12))
ax.set_xlabel('time (minutes)'); ax.set_ylabel('substrate (mmol l$^{-1}$)')
ax.set_xlim(0, 7.5); ax.set_ylim(0, 10)
ax.set_xticks(range(8)); ax.set_yticks(range(0, 11, 2))
save(fig, 'mb5_line.png')

# 3. Semi-log growth: ln N vs t, N0 = 1e3, k = 0.35 /h
t = np.array([0, 2, 4, 6, 8, 10])
lnN = np.log(1e3) + 0.35 * t
fig, ax = plt.subplots(figsize=(5.2, 3.8))
ax.plot(t, lnN, 'o-', color='#1b4965', ms=6, lw=1.4)
ax.set_xlabel('time (hours)'); ax.set_ylabel('ln (cells ml$^{-1}$)')
ax.set_title('Bacterial growth, semi-log plot', fontsize=11)
ax.set_xlim(-0.4, 10.6)
save(fig, 'mb5_semilog.png')

# 4. Lineweaver-Burk: 1/v = (Km/Vmax)(1/s) + 1/Vmax ; Vmax=0.5, Km=2 -> int 2, grad 4
s_inv = np.linspace(-0.6, 1.0, 50)
fig, ax = plt.subplots(figsize=(5.2, 3.8))
ax.plot(s_inv, 4 * s_inv + 2, '-', color='#1b4965', lw=1.6)
pts = np.array([0.1, 0.25, 0.5, 0.8])
ax.plot(pts, 4 * pts + 2, 'o', color='#c1121f', ms=6, zorder=3)
ax.axhline(0, color='k', lw=.8); ax.axvline(0, color='k', lw=.8)
ax.set_xlabel('1/[S]  (mmol l$^{-1}$)$^{-1}$')
ax.set_ylabel('1/v  (µmol min$^{-1}$)$^{-1}$')
ax.set_xlim(-0.7, 1.05); ax.set_ylim(-1, 6)
ax.set_title('Lineweaver–Burk plot', fontsize=11)
save(fig, 'mb5_lb.png')

# 5. Parabola y = x^2 - 5x + 6, roots 2 and 3, turning point (2.5, -0.25)
x = np.linspace(0, 5, 200)
fig, ax = plt.subplots(figsize=(5.2, 3.8))
ax.plot(x, x**2 - 5 * x + 6, '-', color='#1b4965', lw=1.6)
ax.axhline(0, color='k', lw=.8)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('$y = x^2 - 5x + 6$', fontsize=11)
ax.set_xlim(0, 5); ax.set_ylim(-1.5, 6.5)
save(fig, 'mb5_parabola.png')

# 6. Scale bar figure: schematic cell, image 60 mm wide drawn, bar labelled
fig, ax = plt.subplots(figsize=(5.2, 3.4))
ax.add_patch(Ellipse((0.5, 0.55), 0.62, 0.42, facecolor='#cfe3ee', edgecolor='#1b4965', lw=1.5))
ax.add_patch(Ellipse((0.44, 0.58), 0.18, 0.14, facecolor='#1b4965', alpha=.55, edgecolor='none'))
for cx, cy in [(0.62, 0.48), (0.68, 0.62), (0.36, 0.45)]:
    ax.add_patch(Ellipse((cx, cy), 0.07, 0.035, facecolor='#c1121f', alpha=.6, edgecolor='none'))
ax.plot([0.22, 0.42], [0.2, 0.2], '-', color='k', lw=3.5)
ax.text(0.32, 0.14, '20 µm', ha='center', fontsize=11)
ax.text(0.5, 0.88, 'Light micrograph of a plant cell', ha='center', fontsize=11)
ax.set_xlim(0, 1); ax.set_ylim(0.05, 0.95); ax.axis('off'); ax.grid(False)
save(fig, 'mb5_scalebar.png')

# 7. Serial dilution plates
fig, axes = plt.subplots(1, 4, figsize=(8.6, 2.5))
rng = np.random.default_rng(7)
counts = [('10$^{-3}$', 'TNTC'), ('10$^{-4}$', 412), ('10$^{-5}$', 68), ('10$^{-6}$', 5)]
for ax, (lab, n) in zip(axes, counts):
    ax.add_patch(Circle((0.5, 0.5), 0.42, facecolor='#f6f2e7', edgecolor='#555', lw=1.3))
    draw = 220 if n == 'TNTC' else int(n)
    draw = min(draw, 220)
    r = 0.40 * np.sqrt(rng.random(draw)); th = rng.random(draw) * 2 * np.pi
    ax.plot(0.5 + r * np.cos(th), 0.5 + r * np.sin(th), 'o', ms=1.9,
            color='#2a3d45', alpha=.85)
    ax.set_title(f'{lab}\n{n if n=="TNTC" else str(n)+" colonies"}', fontsize=9.5)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off'); ax.grid(False)
fig.suptitle('Spread plates, 100 µl plated from each dilution', fontsize=10.5, y=1.04)
save(fig, 'mb5_plates.png')

# 8. Exponential (untransformed) decay curve for reading half-life
t = np.linspace(0, 24, 200)
fig, ax = plt.subplots(figsize=(5.2, 3.8))
ax.plot(t, 800 * np.exp(-0.0866 * t), '-', color='#1b4965', lw=1.6)
ax.set_xlabel('time (hours)'); ax.set_ylabel('drug concentration (ng ml$^{-1}$)')
ax.set_xlim(0, 24); ax.set_ylim(0, 850)
ax.set_xticks(range(0, 25, 2)); ax.set_yticks(range(0, 900, 100))
ax.set_title('Plasma clearance of a drug', fontsize=11)
save(fig, 'mb5_decay.png')
