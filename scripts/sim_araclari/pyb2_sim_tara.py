import re, sys, os, tempfile
sys.path.insert(0, '/home/kuzey/Projeler/fast-lego-follower/scripts')
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
from pybricks_sim_kalibre import run_sim
SCR = tempfile.gettempdir()
KAYNAK = open(os.environ.get('PYB2_KOD', '/home/kuzey/Masaüstü/robotlar/pyb-2/pyb2_yay.py')).read()
# PYB2 modeli (gercek donus loguna kalibre): olu bolge 9.6 PWM, donus verimi 1.0, 953 derece/sn @ %100 / 8050 mV.
# ESKI_SIM=1 ile kuzeyking kalibrasyonu (PYB2 yayini ~%45 genis cizer).
if os.environ.get('ESKI_SIM'):
    VMAX, OLU, VERIM, GRIP = 1095.0 * 0.91, 0.0, 0.90, 280.0
else:
    VMAX, OLU, VERIM, GRIP = 953.0, 9.6, 1.0, 600.0
DIS_Y = float(os.environ.get('DIS_Y', '48'))
def kos(kademe, yon, dis_y=None, iz=136.0, grip=None, fren=None, log=False):
    dis_y = DIS_Y if dis_y is None else dis_y
    grip = GRIP if grip is None else grip
    s = re.sub(r'^HIZ_KADEME = [0-9.]+', 'HIZ_KADEME = %.2f' % kademe, KAYNAK, flags=re.M)
    if fren is not None:
        s = re.sub(r'^YAY_FREN_MS = [0-9]+', 'YAY_FREN_MS = %d' % fren, s, flags=re.M)
    f = tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, dir=SCR); f.write(s); f.close()
    try:
        txt, w = run_sim(f.name, yon=yon, pil_mv=8100, grip_omega=grip, sensor_ileri=150.0, dis_one=0.0,
                         ic_y=16.0, dis_y=dis_y, iz_mm=iz, vmax_ref_deg=VMAX, olu_dc=OLU, don_verim=VERIM,
                         port_sira='CEFD', cal_min=(12.2,12.7,12.8,11.9), cal_max=(99.8,)*4, sol_port='A',
                         disli_oran=1.4, max_sure_ms=45000)
    finally:
        os.unlink(f.name)
    satir = txt.splitlines()
    bit = [l for l in satir if 'BITIS_ADAY' in l]
    dur = [l for l in satir if ' DUR_' in l or 'DUR_' in l.split()[2:3][0] if len(l.split())>2] if False else [l for l in satir if 'DUR_' in l]
    olay = {}
    for l in satir:
        p = l.split()
        if len(p) > 2 and p[0] == 'KZK':
            olay[p[2]] = olay.get(p[2], 0) + 1
    t = float(bit[0].split()[1]) / 1000 if bit else None
    if log:
        return t, dur, olay, txt
    return t, dur, olay
if __name__ == '__main__':
    for kd in [float(a) for a in sys.argv[1:]] or [0.6, 0.8, 1.0]:
        for yon in ('ccw', 'cw'):
            t, dur, olay = kos(kd, yon)
            ozet = {k: v for k, v in olay.items() if k.endswith(('_ACI', '_GERI', 'K_IPTAL')) or k.startswith('DUR')}
            son = [l for l in dur if 'DUR' in l]
            yaw_son = int(son[0].split()[-1]) if son else 0
            yol_son = int(son[0].split()[-2]) if son else 0
            if t and not (900 <= abs(yaw_son) <= 1400 and yol_son < 14500):
                t = None; dur = ['GECERSIZ (yol disi, aci %d yol %d)' % (yaw_son, yol_son)]
            print(f'kademe {kd:.2f} {yon}: {"%.2f sn" % t if t else "KOPTU"}  SOL_BIT {olay.get("SOL_BIT",0)} SAG_BIT {olay.get("SAG_BIT",0)} {ozet} {dur[:1]}', flush=True)
