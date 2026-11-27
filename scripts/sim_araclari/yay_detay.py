import sys, os, math
sys.path.insert(0, '/home/kuzey/Projeler/fast-lego-follower/scripts')
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import pybricks_sim_kalibre as ps, pyb2_sim_tara as pt
kd, yon, out = float(sys.argv[1]), sys.argv[2], sys.argv[3]
t_son = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
K = []
eski = ps.PybricksSimWorld.step
def step(self, dt):
    r = eski(self, dt)
    K.append((self.t_ms, self.x, self.y, self.h, self.cmd_dc[0], self.cmd_dc[1]))
    return r
ps.PybricksSimWorld.step = step
t, dur, olay, txt = pt.kos(kd, yon, log=True)
a = np.array(K); a = a[a[:, 0] <= t_son]
ev = [l.split() for l in txt.splitlines() if l.startswith('KZK') and l.split()[2] != 'T']
img = ps.saha_goruntusu()
fig, ax = plt.subplots(figsize=(11, 11))
ax.imshow(img, cmap='gray', extent=[0, 2000, 0, 2800], origin='upper')
ax.plot(a[:, 1], a[:, 2], 'b-', lw=1)
for i in range(0, len(a), 20):
    tm, x, y, h, cl, cr = a[i]; c, s = math.cos(h), math.sin(h)
    p = [(x + 150*c - yy*s, y + 150*s + yy*c) for yy in (64, -64)]
    dn = abs(cl - cr) > 15
    ax.plot([x, (p[0][0]+p[1][0])/2], [y, (p[0][1]+p[1][1])/2], '-', color='orange' if dn else '0.7', lw=0.5)
    ax.plot([p[0][0], p[1][0]], [p[0][1], p[1][1]], '-', color='r' if dn else 'g', lw=1)
for o in ev:
    i = min(np.searchsorted(a[:, 0], float(o[1])), len(a)-1)
    if float(o[1]) <= t_son:
        ax.annotate(o[2] + ' y%s' % o[-1], (a[i, 1], a[i, 2]), fontsize=8, color='purple')
xs, ys = a[:, 1], a[:, 2]
ax.set_xlim(xs.min()-250, xs.max()+250); ax.set_ylim(ys.min()-250, ys.max()+250); ax.set_aspect('equal')
ax.set_title(f'{os.environ.get("PYB2_KOD","yay")} kademe {kd} {yon}: {t} {dur[:1]}')
plt.savefig(out, dpi=80); print(out)
for o in ev:
    if float(o[1]) <= t_son: print(' '.join(o))
