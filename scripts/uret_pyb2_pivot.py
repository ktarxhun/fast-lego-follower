"""pyb2_pivot.py: aday_kuzeyking_hiz.py BIREBIR, yalniz PYB2 donanimi + disli + guc kademesi."""
import sys, re
s = open('/home/kuzey/Projeler/fast-lego-follower/aday_kuzeyking_hiz.py').read()
kd = float(sys.argv[2]) if len(sys.argv) > 2 else 0.70
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('CAL_MIN = (7.2, 7.1, 8.0, 7.0)\nCAL_MAX = (56.2, 61.3, 66.0, 57.7)',
    'CAL_MIN = (12.2, 12.7, 12.8, 11.9)   # PYB2 olcumu, sira C E F D\nCAL_MAX = (99.8, 99.8, 99.8, 99.8)')
rep('IZ_MM = 143.0', 'IZ_MM = 136.0    # PYB2 (efektif ~120 olabilir, olcunce duzelt)')
rep('MM_DERECE = 3.14159265 * 88.0 / 360.0', 'MM_DERECE = (3.14159265 * 88.0 / 360.0) * (28.0 / 20.0)   # 1,40x disli')
rep('''    sol_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
    sag_m = Motor(Port.F, Direction.CLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.D)''', '''    sol_m = Motor(Port.A, Direction.CLOCKWISE)
    sag_m = Motor(Port.B, Direction.COUNTERCLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.E)
    s_r1 = ColorSensor(Port.F)
    s_r2 = ColorSensor(Port.D)''')
# Guc kademesi: tum ileri PWM tavanlari tek carpanla
for ad in ('TEMEL_DC', 'DUZ_MAX_DC', 'KAVSAK_DC', 'YAY_DIS_DC', 'YAY_PRE_IC_DC', 'CIKIS_IC_DC'):
    s, n = re.subn(r'^(%s = )([0-9.]+)' % ad, lambda m: '%s%.1f * HIZ_KADEME' % (m.group(1), float(m.group(2))), s, flags=re.M)
    assert n == 1, ad
rep('CAL_MIN = (12.2', 'HIZ_KADEME = %.2f   # TEK AYAR: 1,40x dislide 0.70 ~ kuzeyking hizi; 0.70 -> 0.80 -> 0.90 -> 1.00\n\nCAL_MIN = (12.2' % kd)
bas = '''# PYB-2 pivot surumu (27 Kas 2026, Claude Code): aday_kuzeyking_hiz.py ile AYNI mantik.
# Degisen tek sey donanim: motor A(CW)/B(CCW), sensor C E F D, PYB2 kalibrasyonu, 1,40x disli, iz 136, HIZ_KADEME.
# Rota hafizasi YOK. GERCEK ROBOTTA DENENMEDI: once robot elde motor yonu testi.

'''
open(sys.argv[1], 'w').write(bas + s)
print('yazildi', sys.argv[1])
