"""pyb2_yay.py (pre-flare kapali) -> yalniz yay girisi: ic teker ters darbe + hiz geri beslemeli oran.
Hedef hiz orani gercek donus testinden (ic ~150 / dis ~510 derece/sn = 0.30). Baska hicbir sey degismez."""
import sys
s = open(sys.argv[1]).read()
oran = sys.argv[3] if len(sys.argv) > 3 else '0.30'
darbe = sys.argv[4] if len(sys.argv) > 4 else '-70.0'
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('PRE_DIS_DC = YAY_DIS_DC', '''YAY_HIZ_ORAN = %s       # ic/dis TEKER HIZI orani (gercek donus testi: ic ~150 / dis ~510 derece/sn)
YAY_GIRIS_IC_DC = %s    # giris darbesi: ic teker hedef hiza inene kadar ters guc (motor gecikmesini yer)
YAY_GIRIS_MAX_MS = 90
YAY_HIZ_K = 0.08         # ic teker hiz geri beslemesi (PWM / derece/sn)
PRE_DIS_DC = YAY_DIS_DC''' % (oran, darbe))
rep('''                ic_d = YAY_FREN_DC if YAY_FREN_MS > 0 else YAY_IC_DC
                dis_d = YAY_FREN_DC if YAY_FREN_MS > 0 else YAY_DIS_DC
''', '''                giris = True
                ic_d = YAY_GIRIS_IC_DC
                dis_d = YAY_DIS_DC
''')
rep('''                    else:
                        ic_d = YAY_IC_DC
                        dis_d = YAY_DIS_DC
                    sp = ic_d if sol_mu else dis_d''', '''                    else:
                        dis_d = YAY_DIS_DC
                        v_dis = dis_m.speed()
                        v_ic = ic_m.speed()
                        hedef_ic = YAY_HIZ_ORAN * v_dis
                        if giris and (v_ic <= hedef_ic + 30 or dt_y >= YAY_GIRIS_MAX_MS):
                            giris = False
                        if giris:
                            ic_d = YAY_GIRIS_IC_DC
                        else:
                            ic_d = YAY_IC_DC + YAY_HIZ_K * (hedef_ic - v_ic)
                            if ic_d < YAY_GIRIS_IC_DC:
                                ic_d = YAY_GIRIS_IC_DC
                            elif ic_d > YAY_DIS_DC:
                                ic_d = YAY_DIS_DC
                    sp = ic_d if sol_mu else dis_d''')
open(sys.argv[2], 'w').write(s)
print('yay3 yazildi')
