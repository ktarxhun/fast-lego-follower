"""Orta cikis: ayni taraf dis sensor cizgiyi (35+ derecede) gorup tekrar beyaza donunce donusu bitir.
Cizgi o an dis ve ic sensorun arasinda (ic sensorler 32 mm aralikli, cizgi 20 mm: ortadayken hicbiri gormez)."""
import sys
s = open(sys.argv[1]).read()
aci = sys.argv[3] if len(sys.argv) > 3 else '55.0'
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('PRE_DIS_ESIK = 55 ', '''ORTA_MIN_ACI = %s       # orta cikis: dis sensor cizgiyi gorup birakinca, en az bu acida
PRE_DIS_ESIK = 55 ''' % aci)
rep('''                pre_flare = False
''', '''                pre_flare = False
                dis_gordu = False
''')
rep('''                    if not pre_flare and dis_birakti and dyaw >= PRE_MIN_ACI and ayni_dis_k < PRE_DIS_ESIK:
                        pre_flare = True
''', '''                    if not pre_flare and dis_birakti and dyaw >= PRE_MIN_ACI and ayni_dis_k < PRE_DIS_ESIK:
                        pre_flare = True
                    if dis_birakti and dyaw >= 35.0 and ayni_dis_k < PRE_DIS_ESIK:
                        dis_gordu = True
                    orta_cikis = dis_gordu and ayni_dis_k >= DIS_BEYAZ_ESIK and dyaw >= ORTA_MIN_ACI
''')
rep('if (cikabilir and ic_yakala) or karsi_dis_tetik:', 'if (cikabilir and ic_yakala) or karsi_dis_tetik or orta_cikis:')
open(sys.argv[2], 'w').write(s)
print('orta yazildi')
