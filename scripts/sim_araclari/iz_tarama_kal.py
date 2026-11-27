"""kuzeyking (aday_kuzeyking_hiz.py) icin teker araligi taramasi.
Simulatorun tutunma tavani (grip_omega) iz'den bagimsiz; adil olmak icin tavan iz ile olceklenir:
  cap(iz) = g0 * (iz/143)^p   p=0: simulatorun varsayimi (geniz iz tutunmaya yardim etmez)
                              p=0.5: donus hizlanmasi tutunma sinirli (fizige en yakin tahmin)
                              p=1: tork sinirli (iyimser)
Kod kopyasinda yalniz IZ_MM ve keskin kose ic teker geri gucu / geri kilidi degistirilir.
"""
import re, sys, os, tempfile
sys.path.insert(0, '/home/kuzey/Projeler/fast-lego-follower/scripts'); sys.path.insert(0, '/tmp/claude-1000/-home-kuzey/1ff4d915-9592-40b5-886f-770a8ca57401/scratchpad')
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
import pybricks_sim_cekis as pc; pc.A_ILERI = 2500.0; run_sim = pc.run_sim

KAYNAK = open('aday_kuzeyking_hiz.py').read()


def kopya(iz, ic_dc, kilit):
    s = KAYNAK
    s = re.sub(r'^IZ_MM = [0-9.]+', 'IZ_MM = %.1f' % iz, s, flags=re.M)
    s = re.sub(r'^YAY_IC_KESKIN_DC = [-0-9.]+', 'YAY_IC_KESKIN_DC = %.1f' % ic_dc, s, flags=re.M)
    s = re.sub(r'^YAY_IC_GERI_SINIR = [-0-9.]+', 'YAY_IC_GERI_SINIR = %d' % kilit, s, flags=re.M)
    f = tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, dir='/tmp/claude-1000/-home-kuzey/1ff4d915-9592-40b5-886f-770a8ca57401/scratchpad')
    f.write(s); f.close()
    return f.name


def kos(yol, yon, cap):
    txt, w = run_sim(yol, yon=yon, pil_mv=8325, grip_omega=cap, sensor_ileri=130.0, dis_one=8.0,
                     ic_y=16.0, dis_y=56.0, iz_mm=IZ, vmax_ref_deg=1095.0*0.91)
    bit = [l for l in txt.splitlines() if 'BITIS_ADAY' in l]
    dur = [l for l in txt.splitlines() if 'DUR_' in l]
    if bit:
        return float(bit[0].split()[1]) / 1000.0
    return None


DONUSLER = [(-30.0, -40, 'simdiki (-30%)'), (-60.0, -200, 'sert (-60%)'), (-80.0, -400, 'tam pivot (-80%)')]
for g0 in (280.0,):
    print(f'\n=== tutunma tavani g0={g0:.0f} deg/s (temiz=320, tozlu=280) ===')
    for p in (0.0, 0.5, 1.0):
        print(f'-- olcekleme p={p}')
        for ic_dc, kilit, ad in DONUSLER:
            satir = f'{ad:18s}'
            for IZ in (143.0, 160.0, 180.0, 200.0):
                cap = g0 * (IZ / 143.0) ** p
                yol = kopya(IZ, ic_dc, kilit)
                sonuc = []
                for yon in ('ccw', 'cw'):
                    t = kos(yol, yon, cap)
                    sonuc.append('KOPTU' if t is None else f'{t:5.2f}')
                os.unlink(yol)
                satir += f' | iz{IZ:.0f}: {sonuc[0]}/{sonuc[1]}'
            print(satir, flush=True)
