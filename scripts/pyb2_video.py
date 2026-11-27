"""PYB2 sim videosu: iki kod yan yana (ayni hiz kademesi, ayni yon)."""
import os, sys, math
sys.path.insert(0, '/home/kuzey/Projeler/fast-lego-follower/scripts'); sys.path.insert(0, os.path.dirname(__file__))
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from matplotlib.animation import FFMpegWriter
import pybricks_sim_kalibre as ps
import pyb2_sim_tara as pt
IZ = 136.0

def kos(kod, kd, yon):
    kayit = []
    eski = ps.PybricksSimWorld.step
    def step(self, dt):
        r = eski(self, dt)
        if not hasattr(self, '_son') or self.t_ms - self._son >= 20:
            self._son = self.t_ms
            kayit.append((self.t_ms, self.x, self.y, self.h, self.omega_z))
        return r
    ps.PybricksSimWorld.step = step
    pt.KAYNAK = open(kod).read()
    try:
        t, dur, olay = pt.kos(kd, yon)
    finally:
        ps.PybricksSimWorld.step = eski
    return np.array(kayit), t, dur

def govde(x, y, h):
    c, s = math.cos(h), math.sin(h)
    p = lambda fx, fy: (x + fx * c - fy * s, y + fx * s + fy * c)
    gov = [p(-60, -IZ/2 + 8), p(100, -IZ/2 + 8), p(100, IZ/2 - 8), p(-60, IZ/2 - 8)]
    ts = [p(-44, IZ/2 - 7), p(44, IZ/2 - 7), p(44, IZ/2 + 7), p(-44, IZ/2 + 7)]
    tg = [p(-44, -IZ/2 - 7), p(44, -IZ/2 - 7), p(44, -IZ/2 + 7), p(-44, -IZ/2 + 7)]
    kol = [p(100, -6), p(150, -6), p(150, 6), p(100, 6)]
    sens = [p(150, yy) for yy in (64, 16, -16, -64)]
    return gov, ts, tg, kol, sens

def video(kodlar, kd, yon, cikti, hiz=1.0):
    kosular = [(ad, *kos(k, kd, yon)) for ad, k in kodlar]
    img = ps.saha_goruntusu()
    fps = 25
    t_son = max(k[1][-1, 0] for k in kosular) / 1000.0
    n = int(t_son * fps / hiz) + fps
    fig, axs = plt.subplots(1, len(kosular), figsize=(5.2 * len(kosular), 7.4), dpi=100)
    axs = np.atleast_1d(axs)
    parca = []
    for ax, (ad, kayit, t_bit, dur) in zip(axs, kosular):
        ax.imshow(img, cmap='gray', extent=[0, 2000, 0, 2800], origin='upper')
        ax.set_xlim(0, 2000); ax.set_ylim(0, 2800); ax.set_aspect('equal'); ax.axis('off')
        sonuc = f'{t_bit:.2f} sn' if t_bit else 'TUR BITMEDI'
        ax.set_title(f'{ad}\n{sonuc}', fontsize=12)
        izc, = ax.plot([], [], '-', color='#1f77b4', lw=1.4, alpha=0.8)
        gov = Polygon([[0, 0]] * 4, closed=True, fc='#ff7f0e', ec='k', alpha=0.85)
        ts = Polygon([[0, 0]] * 4, closed=True, fc='k'); tg = Polygon([[0, 0]] * 4, closed=True, fc='k')
        kol = Polygon([[0, 0]] * 4, closed=True, fc='#999999', ec='k')
        for q in (gov, ts, tg, kol): ax.add_patch(q)
        sns = [Circle((0, 0), 9, fc='#d62728', ec='k') for _ in range(4)]
        for q in sns: ax.add_patch(q)
        txt = ax.text(30, 2760, '', fontsize=11, va='top', family='monospace', bbox=dict(fc='white', ec='none', alpha=0.85))
        parca.append((kayit, t_bit, izc, gov, ts, tg, kol, sns, txt))
    yon_ad = 'saat yonu tersi' if yon == 'ccw' else 'saat yonu'
    fig.suptitle(f'PYB2 simulasyon (kalibre), hiz kademesi {kd:.2f}, {yon_ad}', fontsize=13)
    plt.tight_layout(rect=(0, 0, 1, 0.95))
    yaz = FFMpegWriter(fps=fps, bitrate=2500)
    with yaz.saving(fig, cikti, dpi=100):
        for f in range(n):
            t = f / fps * hiz * 1000.0
            for kayit, t_bit, izc, gov, ts, tg, kol, sns, txt in parca:
                i = min(np.searchsorted(kayit[:, 0], t), len(kayit) - 1)
                _, x, y, h, om = kayit[i]
                izc.set_data(kayit[:i + 1, 1], kayit[:i + 1, 2])
                g, a, b, k, s = govde(x, y, h)
                gov.set_xy(g); ts.set_xy(a); tg.set_xy(b); kol.set_xy(k)
                for q, pnt in zip(sns, s): q.center = pnt
                sure = min(t, kayit[-1, 0]) / 1000.0
                bitti = t_bit is not None and sure >= t_bit
                koptu = t_bit is None and t >= kayit[-1, 0]
                txt.set_text(f'{sure:5.2f} sn  donus {abs(om):3.0f} d/s' + ('  TUR!' if bitti else '') + ('  KOPTU' if koptu else ''))
            yaz.grab_frame()
    plt.close(fig)
    return [(k[0], k[2]) for k in kosular]

if __name__ == '__main__':
    kd = float(sys.argv[1]); yon = sys.argv[2]; cikti = sys.argv[3]
    kodlar = [tuple(a.split('=', 1)) for a in sys.argv[4:]]
    print(video(kodlar, kd, yon, cikti)); print(cikti)
