"""pyb2_yay.py (v1) -> v2: yari capa gore oran, giris fren darbesi, hiz geri beslemeli oran, kuzeyking duzluk ayarlari."""
import sys, re
s = open(sys.argv[1]).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a)
    s = s.replace(a, b)
def rset(ad, deger, yorum=''):
    global s
    s, k = re.subn(r'^%s = .*$' % ad, '%s = %s%s' % (ad, deger, ('    # ' + yorum) if yorum else ''), s, flags=re.M)
    assert k == 1, ad

rep('# PYB-2 "Yay Roketi" tam tur kodu v1', '# PYB-2 "Yay Roketi" tam tur kodu v2')
# Duzluk: kuzeyking'in kanitli ayarlari (pyb2_pivot simde bunlarla iki yonde tur atti)
for ad, d in (('KP_DC', '0.44'), ('KD_DC', '0.20'), ('DIS_GRI_KAZANC', '1.20'), ('DIS_GRI_UST', '105.0'),
              ('MAX_DUZ_DIS_DC', '110.0'), ('K_GYRO_DIS', '0.0'), ('K_GYRO', '0.15'), ('OLU_BANT', '5'),
              ('MAX_DUZ_DC', '60.0'), ('DUZ_RAMPA_10MS', '5.0'),
              ('SIYAH_ESIK', '45'), ('IC_BEYAZ_ESIK', '72'), ('DIS_SIYAH_ESIK', '30'), ('DIS_BEYAZ_ESIK', '70'),
              ('DIS_GRI_ESIK', '82'), ('KAVSAK_IPTAL_ESIK', '46')):
    rset(ad, d, 'kuzeyking')
rset('TEMEL_DC', '100.0 * HIZ_KADEME')
rset('KAVSAK_DC', '100.0 * HIZ_KADEME')

# Yay: oran artik yari captan hesaplanir
rep('YAY_IC_DC = YAY_DIS_DC * (28.0 / 72.0)\n',
    '''# Yari cap (aks merkezinin cizdigi yay, mm). Geometri: dis sensor yeni cizgiyi gordugunde aks koseye ~140-170 mm
# uzakta (kol 150 mm). 90 derece kosede aksin yeni cizgiye tam oturmasi icin R = bu mesafe olmali.
YAY_R_MM = 140.0
YAY_GIRIS_IC_DC = -70.0  # giris darbesi: ic teker hedef hiza inene kadar ters guc (motor gecikmesi ~200 ms'yi yer)
YAY_GIRIS_MAX_MS = 90
YAY_HIZ_K = 0.12         # ic teker hiz geri beslemesi (PWM / derece/sn): oran motor yukunden bagimsiz tutulur
''')
rep('YAY_KARSI_IC_ACI = 65.0', 'YAY_KARSI_IC_ACI = 40.0')
pass
rep("ENC_TO_OM = ", '''YAY_ORAN = (YAY_R_MM - IZ_MM / 2.0) / (YAY_R_MM + IZ_MM / 2.0)   # ic/dis teker hiz orani (R140, iz136: 0,35)
YAY_IC_DC = YAY_DIS_DC * YAY_ORAN
ENC_TO_OM = ''')

# Donus: baslangic komutu
rep('''                ic_d = YAY_FREN_DC if YAY_FREN_MS > 0 else YAY_IC_DC
                dis_d = YAY_FREN_DC if YAY_FREN_MS > 0 else YAY_DIS_DC
''', '''                giris = True
                ic_d = YAY_GIRIS_IC_DC
                dis_d = YAY_DIS_DC
''')
rep('''                    if YAY_FREN_MS > 0 and dt_y < YAY_FREN_MS:
                        ic_d = YAY_FREN_DC
                        dis_d = YAY_FREN_DC
                    elif pre_flare:
                        ic_d = PRE_IC_DC
                        dis_d = PRE_DIS_DC
                    else:
                        ic_d = YAY_IC_DC
                        dis_d = YAY_DIS_DC
''', '''                    if pre_flare:
                        ic_d = PRE_IC_DC
                        dis_d = PRE_DIS_DC
                    else:
                        dis_d = YAY_DIS_DC
                        v_dis = dis_m.speed()
                        v_ic = ic_m.speed()
                        hedef_ic = YAY_ORAN * v_dis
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
''')
rep('ic_yakala = (ayni_ic_k < YAY_BIT_SIYAH) or (dyaw >= YAY_KARSI_IC_ACI and karsi_ic_k < YAY_BIT_SIYAH)',
    'ic_yakala = (ayni_ic_k < YAY_BIT_SIYAH) or (ic_birakti and dyaw >= YAY_KARSI_IC_ACI and karsi_ic_k < YAY_BIT_SIYAH)')
# Kullanilmayan fren sabitleri
s = re.sub(r'^YAY_FREN_MS = .*\n', '', s, flags=re.M)
s = re.sub(r'^YAY_FREN_DC = .*\n', '', s, flags=re.M)
assert 'YAY_FREN' not in s
rep('karsi_dis_tetik = (dt_y > KAVSAK_IPTAL_MS) and (dyaw >= YAY_KARSI_DIS_ACI) and ic_birakti and (karsi_dis_k < DIS_SIYAH_ESIK)',
    'karsi_dis_tetik = (dt_y > KAVSAK_IPTAL_MS) and (dyaw >= YAY_KARSI_DIS_ACI) and ic_birakti and (karsi_dis_k < YAY_BIT_SIYAH)')
rep('YAY_KARSI_DIS_ACI = 50.0', 'YAY_KARSI_DIS_ACI = 60.0')
rep('PRE_MIN_ACI = 35.0 ', 'PRE_ORTA_ACI = 60.0      # on-hizlanmadan sonra dis sensor tekrar beyaz: cizgi iki ic sensorun ARASINA girdi, cik\nPRE_MIN_ACI = 35.0 ')
rep('''                    cikabilir = (dt_y >= YAY_MIN_MS)''', '''                    if pre_flare and ayni_dis_k >= DIS_BEYAZ_ESIK and dyaw >= PRE_ORTA_ACI:
                        pre_orta = True
                    cikabilir = (dt_y >= YAY_MIN_MS)''')
rep('if (cikabilir and ic_yakala) or karsi_dis_tetik:', 'if (cikabilir and ic_yakala) or karsi_dis_tetik or pre_orta:')
rep('''                pre_flare = False
''', '''                pre_flare = False
                pre_orta = False
''')
open(sys.argv[2], 'w').write(s)
print('v2 yazildi')
