"""Simulasyonu yan yana video olarak cizer: ayni kod, iki farkli teker araligi."""
import os, re, sys, math, tempfile
sys.path.insert(0, '/home/kuzey/Projeler/fast-lego-follower/scripts')
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from matplotlib.animation import FFMpegWriter
import pybricks_sim_kalibre as ps
ps.A_ILERI = 2500.0

SCR = tempfile.gettempdir()
KAYNAK = open('aday_kuzeyking_hiz.py').read()
G0 = 280.0
P = 0.5


def kopya(iz):
    s = re.sub(r'^IZ_MM = [0-9.]+', 'IZ_MM = %.1f' % iz, KAYNAK, flags=re.M)
    f = tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, dir=SCR)
    f.write(s); f.close()
    return f.name


def kaydet_kos(iz, yon):
    iz_kayit = []
    eski = ps.PybricksSimWorld.step

    def step(self, dt_ms):
        r = eski(self, dt_ms)
        if not hasattr(self, '_son') or self.t_ms - self._son >= 20:
            self._son = self.t_ms
            iz_kayit.append((self.t_ms, self.x, self.y, self.h, self.omega_z))
        return r
    ps.PybricksSimWorld.step = step
    yol = kopya(iz)
    try:
        txt, w = ps.run_sim(yol, yon=yon, pil_mv=8325, grip_omega=G0 * (iz / 143.0) ** P,
                            sensor_ileri=130.0, dis_one=8.0, ic_y=16.0, dis_y=56.0, iz_mm=iz, vmax_ref_deg=1095.0*0.91)
    finally:
        ps.PybricksSimWorld.step = eski
        os.unlink(yol)
    bit = [l for l in txt.splitlines() if 'BITIS_ADAY' in l]
    t_bit = float(bit[0].split()[1]) / 1000 if bit else None
    return np.array(iz_kayit), t_bit


def govde(x, y, h, iz):
    """Robot ustten: aks (x,y), govde dikdortgeni, iki teker, sensor bari."""
    c, s = math.cos(h), math.sin(h)
    def p(fx, fy):  # robot koordinati (ileri, sol) -> dunya
        return (x + fx * c - fy * s, y + fx * s + fy * c)
    gov = [p(-60, -iz / 2 + 8), p(80, -iz / 2 + 8), p(80, iz / 2 - 8), p(-60, iz / 2 - 8)]
    tek_sol = [p(-44, iz / 2 - 7), p(44, iz / 2 - 7), p(44, iz / 2 + 7), p(-44, iz / 2 + 7)]
    tek_sag = [p(-44, -iz / 2 - 7), p(44, -iz / 2 - 7), p(44, -iz / 2 + 7), p(-44, -iz / 2 + 7)]
    sens = [p(130 + (8 if abs(yy) > 40 else 0), yy) for yy in (56, 16, -16, -56)]
    return gov, tek_sol, tek_sag, sens


def video(yon='ccw', izler=(143.0, 180.0), cikti=None, hiz=1.0):
    kosular = [kaydet_kos(iz, yon) for iz in izler]
    img = ps.saha_goruntusu()
    fps = 25
    t_son = max(k[0][-1, 0] for k in kosular) / 1000.0
    n = int(t_son * fps / hiz) + fps
    fig, axs = plt.subplots(1, len(izler), figsize=(6.4 * len(izler) / 1.6, 7.2), dpi=100)
    fig.patch.set_facecolor('white')
    parca = []
    for ax, iz, (kayit, t_bit) in zip(axs, izler, kosular):
        ax.imshow(img, cmap='gray', extent=[0, 2000, 0, 2800], origin='upper', vmin=0, vmax=255)
        ax.set_xlim(0, 2000); ax.set_ylim(0, 2800); ax.set_aspect('equal'); ax.axis('off')
        sonuc = f'{t_bit:.2f} sn' if t_bit else 'KOPTU'
        ax.set_title(f'Teker araligi {iz:.0f} mm  |  tur: {sonuc}', fontsize=12)
        izc, = ax.plot([], [], '-', color='#1f77b4', lw=1.4, alpha=0.8)
        gov = Polygon([[0, 0]] * 4, closed=True, fc='#ff7f0e', ec='k', alpha=0.85)
        ts = Polygon([[0, 0]] * 4, closed=True, fc='k'); tg = Polygon([[0, 0]] * 4, closed=True, fc='k')
        for q in (gov, ts, tg):
            ax.add_patch(q)
        sns = [Circle((0, 0), 9, fc='#d62728', ec='k') for _ in range(4)]
        for q in sns:
            ax.add_patch(q)
        txt = ax.text(30, 2740, '', fontsize=12, va='top', family='monospace',
                      bbox=dict(fc='white', ec='none', alpha=0.85))
        parca.append((kayit, t_bit, iz, izc, gov, ts, tg, sns, txt))
    fig.suptitle(f'kuzeyking kodu, simulasyon, {"saat yonu tersi" if yon == "ccw" else "saat yonu"}, dolu pil, gercek loga kalibre', fontsize=13)
    plt.tight_layout(rect=(0, 0, 1, 0.96))
    yaz = FFMpegWriter(fps=fps, bitrate=2500)
    with yaz.saving(fig, cikti, dpi=100):
        for f in range(n):
            t = f / fps * hiz * 1000.0
            for kayit, t_bit, iz, izc, gov, ts, tg, sns, txt in parca:
                i = min(np.searchsorted(kayit[:, 0], t), len(kayit) - 1)
                _, x, y, h, om = kayit[i]
                izc.set_data(kayit[:i + 1, 1], kayit[:i + 1, 2])
                g, a, b, s = govde(x, y, h, iz)
                gov.set_xy(g); ts.set_xy(a); tg.set_xy(b)
                for q, pnt in zip(sns, s):
                    q.center = pnt
                sure = min(t, kayit[-1, 0]) / 1000.0
                bitti = t_bit is not None and sure >= t_bit
                txt.set_text(f'{sure:5.2f} sn   donus {abs(om):3.0f} d/s' + ('   TUR!' if bitti else ''))
            yaz.grab_frame()
    plt.close(fig)
    return [(iz, k[1]) for iz, k in zip(izler, kosular)]


if __name__ == '__main__':
    yon = sys.argv[1] if len(sys.argv) > 1 else 'ccw'
    out = sys.argv[2] if len(sys.argv) > 2 else f'{SCR}/sim_iz_{yon}.mp4'
    print(video(yon=yon, cikti=out))
    print(out)
