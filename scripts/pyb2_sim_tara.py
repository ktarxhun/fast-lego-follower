import re, sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir('/home/kuzey/Projeler/fast-lego-follower')
from pybricks_sim_kalibre import run_sim
SCR = tempfile.gettempdir()
KAYNAK = open(os.environ.get('PYB2_KOD', '/home/kuzey/Masaüstü/robotlar/pyb-2/pyb2_yay.py')).read()
def kos(kademe, yon, dis_y=64.0, iz=136.0, grip=280.0, fren=None, log=False):
    s = re.sub(r'^HIZ_KADEME = [0-9.]+', 'HIZ_KADEME = %.2f' % kademe, KAYNAK, flags=re.M)
    if fren is not None:
        s = re.sub(r'^YAY_FREN_MS = [0-9]+', 'YAY_FREN_MS = %d' % fren, s, flags=re.M)
    f = tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, dir=SCR); f.write(s); f.close()
    try:
        txt, w = run_sim(f.name, yon=yon, pil_mv=8100, grip_omega=grip, sensor_ileri=150.0, dis_one=0.0,
                         ic_y=16.0, dis_y=dis_y, iz_mm=iz, vmax_ref_deg=1095.0*0.91,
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
