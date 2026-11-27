import sys, os, re, tempfile, math
sys.path.insert(0, '/home/kuzey/Projeler/fast-lego-follower/scripts'); sys.path.insert(0, os.path.dirname(__file__))
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import pybricks_sim_kalibre as ps
import pyb2_sim_tara as pt
kd, yon, out = float(sys.argv[1]), sys.argv[2], sys.argv[3]
kayit = []
eski = ps.PybricksSimWorld.step
def step(self, dt):
    r = eski(self, dt)
    c, s = math.cos(self.h), math.sin(self.h)
    sx = [(self.x + 150*c - y*s, self.y + 150*s + y*c) for y in (64, 16, -16, -64)]
    kayit.append((self.t_ms, self.x, self.y, self.h, *[v for p in sx for v in p]))
    return r
ps.PybricksSimWorld.step = step
t, dur, olay, txt = pt.kos(kd, yon, log=True)
a = np.array(kayit)
img = ps.saha_goruntusu()
olaylar = [l.split() for l in txt.splitlines() if l.startswith('KZK') and l.split()[2] not in ('T',)]
son = a[-1]
x0, x1 = son[1]-450, son[1]+450; y0, y1 = son[2]-450, son[2]+450
fig, axs = plt.subplots(1, 2, figsize=(16, 8))
for ax, tam in zip(axs, (True, False)):
    ax.imshow(img, cmap='gray', extent=[0, 2000, 0, 2800], origin='upper')
    ax.plot(a[:, 1], a[:, 2], 'b-', lw=1, label='aks')
    for k, col in zip((4, 6, 8, 10), ('r', 'm', 'c', 'g')):
        ax.plot(a[:, k], a[:, k+1], '-', color=col, lw=0.6)
    for o in olaylar:
        tm = float(o[1]); i = min(np.searchsorted(a[:, 0], tm), len(a)-1)
        ax.plot(a[i, 1], a[i, 2], 'ko', ms=3)
        if not tam: ax.annotate(o[2]+' %d' % int(float(o[10]) if len(o) > 10 else 0), (a[i, 1], a[i, 2]), fontsize=7, color='orange')
    if not tam: ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    ax.set_aspect('equal')
fig.suptitle(f'kademe {kd} {yon}: {t} {dur[:1]}')
plt.savefig(out, dpi=90); print(out)
print('\n'.join(' '.join(o) for o in olaylar))
