"""pyb2_yay.py uretici: aday_kuzeyking_hiz.py iskeleti + PYB2 donanimi + yay donusu.
Kaynaktan satir araliklari degil, belirgin isaretler arasini degistirir; her degisim assert ile dogrulanir."""
import sys
KAYNAK = '/home/kuzey/Projeler/fast-lego-follower/aday_kuzeyking_hiz.py'
HEDEF = sys.argv[1]
s = open(KAYNAK).read()

# ---------------------------------------------------------------- 1) baslik + ayarlar
bas = s.index('from pybricks.hubs import PrimeHub')
ayar_son = s.index('def kirp(')
govde_bas = s[bas:s.index('# --- KALIBRASYON')]   # import satirlari

BASLIK = '''# PYB-2 "Yay Roketi" tam tur kodu v1 (27 Kas 2026 gece, Claude Code)
# Iskelet: aday_kuzeyking_hiz.py (kuzeyking, 3/3 kusursuz sinav: duzluk takibi, kavsak, guvenlik, KZD kaydi).
# Kose: Kuzey'in pyb2_donus_test.py yay donusu (ic teker ILERI doner, yumusak yay, on-hizlanma, temiz cikis).
# Donanim: sol motor A (CW), sag motor B (CCW), 1,40x disli (28T -> 20T, teker yonu terslenir).
# Sensorler soldan saga: C (L2), E (L1), F (R1), D (R2). Kol ~150 mm, ic +-16, dis +-64 mm (Abdullah 2 stud acacak).
# Rota hafizasi YOK. Iki yonde (CCW / CW) simetrik.
# Kose mantigi gercek pistte tek kosede denendi (donus testi v3, Kuzey: cok iyi). TAM TUR GERCEKTE DENENMEDI.
# Ilk tam tur HIZ_KADEME = 0.56 (donus testinin hizi) ile.

'''

AYARLAR = '''# --- KALIBRASYON (pyb-2 olcumu, 0=siyah, 100=beyaz). Bar degisince tests/pyb2_port_tani.py ile yeniden olc! ---
# Sira: L2(C), L1(E), R1(F), R2(D)
CAL_MIN = (12.2, 12.7, 12.8, 11.9)
CAL_MAX = (99.8, 99.8, 99.8, 99.8)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

# --- HIZ KADEMESI: TEK AYAR. 0.56 ile basla (donus testinin hizi), iki yonde temizse 0.65 / 0.75 / 0.85 / 1.00 ---
# 1,40x dislide %60 guc ~ kuzeyking'in %84'u hizinda gider.
HIZ_KADEME = 0.56        # 0.56 = pyb2_donus_test.py v3 ile BIREBIR ayni hiz (DUZ 56, IC 28, DIS 72)
REF_PIL_MV = 7200.0      # pil telafisi: donus testiyle ayni (7200 mV'ta olcek 1.0)
PIL_OLCEK_MIN = 0.78
PIL_OLCEK_MAX = 1.18

# --- DUZLUK ---
DUZ_MAX_DC = 100.0 * HIZ_KADEME
TEMEL_DC = 88.0 * HIZ_KADEME     # donus cikisindan sonra rampa buradan baslar
DUZ_RAMPA_10MS = 3.0
KAVSAK_DC = 90.0 * HIZ_KADEME

# --- DUZLUK PD + JIROSKOP (pyb2 sensorleri gri vermiyor: 0/100; sakin kazanc) ---
KP_DC = 0.18             # ic sensor farki (l1 - r1)
KD_DC = 0.06             # 10 ms pencereli turev
DIS_GRI_KAZANC = 0.45    # dis sensor gri bolgede yon destegi (donus baslatmaz)
DIS_GRI_UST = 40.0
MAX_DUZ_DIS_DC = 40.0
K_GYRO_DIS = 0.10
K_GYRO = 0.16            # hub.imu.angular_velocity(Axis.Z) sonumlemesi
OLU_BANT = 4
MAX_DUZ_DC = 30.0        # PD duzeltme ust siniri (duzlukte ters teker yok)

# --- NORMALIZE SENSOR ESIKLERI (pyb2: beyaz ~99, siyah ~0) ---
SIYAH_ESIK = 48
YAY_BIT_SIYAH = 52       # yayda ic sensorun cizgiyi yakaladigi esik (donus testi: 52)
IC_BEYAZ_ESIK = 75
DIS_SIYAH_ESIK = 38      # kose / kavsak tetigi (donus testi: 38)
DIS_BEYAZ_ESIK = 72
DIS_GRI_ESIK = 88
KAVSAK_IPTAL_ESIK = 55

# --- HAM (RAW) GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_DUR_MS = 3000
MAX_SURE_MS = 55000

# --- YAY DONUSU (Kuzey'in pyb2_donus_test.py v3, DUZ 56 iken IC 28 / DIS 72 kusursuz 90 derece) ---
# Oranlar korunarak hiz kademesiyle olceklenir. Ic/dis = 0,39 -> ~150 mm yaricapli yay.
YAY_DIS_DC = min(100.0, 72.0 * HIZ_KADEME / 0.56)
# Hiza gore ayar (pist ezberi degil): motor gecikmesi sabit SURE, yani hiz arttikca yay gecikme kadar genisler.
# 0.56'da donus testinin 28/72 orani; her +0.10 kademede ic oran 0.03 daralir. (PYB2'ye kalibre sim: 0.56 ve 0.75 iki yonde tam tur)
HIZ_FAZLA = HIZ_KADEME - 0.56 if HIZ_KADEME > 0.56 else 0.0
YAY_IC_ORAN = (28.0 / 72.0) - 0.30 * HIZ_FAZLA
YAY_IC_DC = YAY_DIS_DC * YAY_IC_ORAN
PRE_DIS_DC = YAY_DIS_DC * (64.0 / 72.0)    # on-hizlanma: dis teker hafif yumusar
PRE_IC_DC = YAY_DIS_DC * (46.0 / 72.0)     # on-hizlanma: ic teker duz hiza yaklasir
PRE_MIN_ACI = 999.0      # KAPALI. Donus testinde 35 idi; U donusunde dis sensor 2. kosenin cizgisini ~35 derecede gorup yayi
                         # acıyor ve robot U'nun 200 mm disina savruluyor (PYB2'ye kalibre simde). Tek kosede acmak icin 35.0
PRE_DIS_ESIK = 55        # ayni taraf dis sensor cikis cizgisini gorunce on-hizlanma
YAY_FREN_MS = 0          # giris freni (ms). 0 = yok (donus testinde yoktu). Hiz kademesi >= 0.85'te 25-35 denenir
YAY_FREN_DC = -40.0

YAY_MIN_MS = 45          # 150 mm kolda dis sensor tetiginden hemen sonra ic sensor eski cizgiyi gorebilir
YAY_MIN_ACI = 30.0       # 45S / 60S koseler de temiz yakalansin (donus testinde 45; 30'a indirildi)
YAY_ZORLA_ACI = 34.0     # ic sensor beyaz gormese bile bu acidan sonra yeni cizgi yakalanabilir
YAY_DIS_TEMIZ = 55       # ayni taraf dis hala siyahsa (<55) cikma
YAY_DIS_ZORLA_ACI = 72.0 # bu acidan sonra dis siyah kalsa da cik
YAY_KARSI_IC_ACI = 65.0  # karsi ic sensor yalniz buyuk donus sonunda cikis tetikleyebilir
YAY_KARSI_DIS_ACI = 50.0 # yayda karsi dis sensor eski cizginin ustunden gecer; erken tetiklemesin
YAY_MAX_ACI = 0.0        # KAPALI (kuzeyking karari; 110 iken simde U donuslerinde SAG_ACI ile koptu)
YAY_MAX_MS = 2200

CIKIS_MAX_MS = 45 + int(160 * HIZ_FAZLA)   # temiz cikis (0.56: 45 ms, 0.75: 75 ms)
CIKIS_IC_DC = YAY_DIS_DC * (64.0 / 72.0)
CIKIS_DIS_DC = max(-45.0, -240.0 * HIZ_FAZLA)   # 0.56: brake(); hizlandikca dis tekere ters fren (donme ivmesini oldurur)
CIKIS_OMEGA_DUR = 25.0 + 80.0 * HIZ_FAZLA if HIZ_FAZLA < 0.19 else 40.0

# --- KAVSAK (+) VE ARDISIK KOSE KORUMALARI (kuzeyking'den) ---
KAVSAK_BEKLE_MS = 0      # bekleme YOK (gecikme koseyi kacirtiyor)
KAVSAK_IPTAL_MS = 55
KAVSAK_KOR_MM = 70       # 150 mm kolda biraz daha uzun
YAY_SONRASI_KOR_MM = 45  # yalniz karsi dis sensor (aynı taraf asla korlenmez; 17 X 72 mm)

# --- ACI SINIRI SONRASI TOPARLAMA (yay geometrisi: sensorler yeni cizginin DISINDA kalir) ---
GERI_DON_ACI = 60.0      # once yerinde ters yone don (cizgi o tarafta)
GERI_DON_DC = 36.0
GECIS_DC = 40.0          # bulamazsa duz ara
GECIS_MAX_MM = 300
GECIS_MAX_MS = 1200

# --- DONGU VE KAYIT ---
LOOP_MS = 2
DERIV_DT_MS = 10
KAYIT_PERIYOT_MS = 10
LOG_PERIYOT_MS = 50

# --- BANTSIZ BITIS GOZLEMI ---
BITIS_MIN_MM = 12000
BITIS_HEDEF_X = 200.0
BITIS_TOL_X = 200.0
BITIS_TOL_Y = 180.0
BITIS_TOL_YAW = 22.0

# --- YOGUN KAYIT (scripts/kazak_analiz.py ile ayni "<HB4BhhhhhH", 19 bayt) ---
KAYIT_BOY = 19
KAYIT_MAX = 5000
BELLEK_PAY = 28000
DOKUM_SATIR = 5
DOKUM_ARA_MS = 35
MOD_T, MOD_K, MOD_SOL, MOD_SAG, MOD_DUR = 0, 1, 2, 3, 4
IZ_MM = 136.0
DISLI_ORAN = 28.0 / 20.0
MM_DERECE = (3.14159265 * 88.0 / 360.0) * DISLI_ORAN
RAD_DEG = 3.14159265 / 180.0
ENC_TO_OM = (MM_DERECE / IZ_MM) * (180.0 / 3.14159265)


'''
s = BASLIK + govde_bas + AYARLAR + s[ayar_son:]

# ---------------------------------------------------------------- 2) donanim
eski = '''    sol_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
    sag_m = Motor(Port.F, Direction.CLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.D)

    pil_mv_bas = hub.battery.voltage()
    pil_olcek = 1.0
    cik_dis_pil = 18.0 if pil_mv_bas >= 8150 else CIKIS_DIS_DC
'''
yeni = '''    sol_m = Motor(Port.A, Direction.CLOCKWISE)
    sag_m = Motor(Port.B, Direction.COUNTERCLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.E)
    s_r1 = ColorSensor(Port.F)
    s_r2 = ColorSensor(Port.D)

    pil_mv_bas = hub.battery.voltage()
    pil_olcek = REF_PIL_MV / pil_mv_bas if pil_mv_bas > 5500 else 1.0
    if pil_olcek < PIL_OLCEK_MIN:
        pil_olcek = PIL_OLCEK_MIN
    elif pil_olcek > PIL_OLCEK_MAX:
        pil_olcek = PIL_OLCEK_MAX
'''
assert s.count(eski) == 1; s = s.replace(eski, yeni)
s = s.replace('hub.display.char("P")', 'hub.display.char("Y")', 1)

# ---------------------------------------------------------------- 3) donus blogu
d_bas = s.index('            # 2. PATINAJSIZ HIZLI KOSE DONUSU')
d_son = s.index('            # 3. DUZ CIZGI')
DONUS = '''            # 2. YAY DONUSU (ic teker ileri; pyb2_donus_test.py tabanli, iki yone simetrik)
            if donus_baslat is not None:
                sol_mu = donus_baslat
                ad = "SOL" if sol_mu else "SAG"
                kod = MOD_SOL if sol_mu else MOD_SAG
                yay_t0 = t
                yaw_bas = yaw_top
                ic_birakti = (l1 >= IC_BEYAZ_ESIK and r1 >= IC_BEYAZ_ESIK)
                dis_birakti = False
                pre_flare = False

                ic_d = YAY_FREN_DC if YAY_FREN_MS > 0 else YAY_IC_DC
                dis_d = YAY_FREN_DC if YAY_FREN_MS > 0 else YAY_DIS_DC
                sp = ic_d if sol_mu else dis_d
                gp = dis_d if sol_mu else ic_d
                sur_dc(sp, gp)
                logla(ad + "_BAS", l2, l1, r1, r2, sp, gp, yol, zorla=True)
                kaydet(kod, l2, l1, r1, r2, sp, gp, zorla=True)

                bulundu = False
                aci_asti = False
                kavsak_iptal = False
                dugme_dur = False
                hava_dur = False
                karsi_dis_tetik = False
                ic_m = sol_m if sol_mu else sag_m
                dis_m = sag_m if sol_mu else sol_m
                saha_y_t0 = -1
                hava_y_t0 = -1
                l2_k, l1_k, r1_k, r2_k = l2, l1, r1, r2
                dyaw = 0.0

                while True:
                    wait(LOOP_MS)
                    yol = guncelle()
                    tn = sw.time()
                    dt_y = tn - yay_t0

                    rl2_k = s_l2.reflection()
                    rl1_k = s_l1.reflection()
                    rr1_k = s_r1.reflection()
                    rr2_k = s_r2.reflection()
                    l2_k = norm(rl2_k, 0)
                    l1_k = norm(rl1_k, 1)
                    r1_k = norm(rr1_k, 2)
                    r2_k = norm(rr2_k, 3)

                    if ok_dugme():
                        dugme_dur = True
                        break
                    if rl2_k < HAVA_RAW_ESIK and rl1_k < HAVA_RAW_ESIK and rr1_k < HAVA_RAW_ESIK and rr2_k < HAVA_RAW_ESIK:
                        if hava_y_t0 < 0:
                            hava_y_t0 = tn
                        elif tn - hava_y_t0 >= HAVA_MS:
                            hava_dur = True
                            break
                    else:
                        hava_y_t0 = -1
                    if min(rl2_k, rl1_k, rr1_k, rr2_k) < SAHA_DISI_RAW_ESIK:
                        if saha_y_t0 < 0:
                            saha_y_t0 = tn
                        elif tn - saha_y_t0 >= SAHA_DISI_MS:
                            hava_dur = True
                            break
                    else:
                        saha_y_t0 = -1

                    # Kavsak iptali: ilk 55 ms icinde karsi dis da siyah -> kavsak, duz gec
                    if dt_y <= KAVSAK_IPTAL_MS:
                        karsi_raw = rr2_k if sol_mu else rl2_k
                        karsi_n = r2_k if sol_mu else l2_k
                        if karsi_raw >= SAHA_DISI_RAW_ESIK and karsi_n < KAVSAK_IPTAL_ESIK and (l1_k < 70 or r1_k < 70):
                            kavsak_iptal = True
                            break

                    if l1_k >= IC_BEYAZ_ESIK and r1_k >= IC_BEYAZ_ESIK:
                        ic_birakti = True
                    ayni_dis_k = l2_k if sol_mu else r2_k
                    karsi_dis_k = r2_k if sol_mu else l2_k
                    ayni_ic_k = l1_k if sol_mu else r1_k
                    karsi_ic_k = r1_k if sol_mu else l1_k
                    if ayni_dis_k >= DIS_BEYAZ_ESIK:
                        dis_birakti = True
                    dyaw = abs(yaw_top - yaw_bas)

                    # On-hizlanma: ayni taraf dis sensor cikis cizgisini gordu (90 dereceye ~20 derece kala)
                    if not pre_flare and dis_birakti and dyaw >= PRE_MIN_ACI and ayni_dis_k < PRE_DIS_ESIK:
                        pre_flare = True

                    if YAY_FREN_MS > 0 and dt_y < YAY_FREN_MS:
                        ic_d = YAY_FREN_DC
                        dis_d = YAY_FREN_DC
                    elif pre_flare:
                        ic_d = PRE_IC_DC
                        dis_d = PRE_DIS_DC
                    else:
                        ic_d = YAY_IC_DC
                        dis_d = YAY_DIS_DC
                    sp = ic_d if sol_mu else dis_d
                    gp = dis_d if sol_mu else ic_d
                    sur_dc(sp, gp)
                    kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp)

                    dis_temiz = (ayni_dis_k >= YAY_DIS_TEMIZ) or (dyaw >= YAY_DIS_ZORLA_ACI)
                    cikabilir = (dt_y >= YAY_MIN_MS) and (dyaw >= YAY_MIN_ACI) and dis_temiz and (ic_birakti or dyaw >= YAY_ZORLA_ACI)
                    ic_yakala = (ayni_ic_k < YAY_BIT_SIYAH) or (dyaw >= YAY_KARSI_IC_ACI and karsi_ic_k < YAY_BIT_SIYAH)
                    karsi_dis_tetik = (dt_y > KAVSAK_IPTAL_MS) and (dyaw >= YAY_KARSI_DIS_ACI) and ic_birakti and (karsi_dis_k < DIS_SIYAH_ESIK)
                    if (cikabilir and ic_yakala) or karsi_dis_tetik:
                        logla(ad + "_BIT", l2_k, l1_k, r1_k, r2_k, sp, gp, yol, zorla=True)
                        kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp, zorla=True)
                        bulundu = True
                        break
                    if YAY_MAX_ACI > 0 and dyaw >= YAY_MAX_ACI:
                        aci_asti = True
                        break
                    if dt_y >= YAY_MAX_MS:
                        break

                if dugme_dur:
                    dur()
                    print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                    break
                if hava_dur:
                    dur()
                    logla("DUR_HAVADA", l2_k, l1_k, r1_k, r2_k, 0, 0, yol, zorla=True)
                    kaydet(MOD_DUR, l2_k, l1_k, r1_k, r2_k, 0, 0, zorla=True)
                    break
                if kavsak_iptal:
                    kavsak_yol = yol
                    sur_dc(KAVSAK_DC, KAVSAK_DC)
                    logla("K_IPTAL", l2_k, l1_k, r1_k, r2_k, KAVSAK_DC, KAVSAK_DC, yol, zorla=True)
                    kaydet(MOD_K, l2_k, l1_k, r1_k, r2_k, KAVSAK_DC, KAVSAK_DC, zorla=True)
                    hata_pencere = 0
                    turev_son = 0
                    continue

                if aci_asti:
                    # Yay 110 dereceyi gecti, cizgi bulunamadi: sensorler yeni cizginin DIS tarafinda.
                    # 1) Yerinde ters yone don (en fazla 60 derece), 2) bulamazsa duz ara.
                    logla(ad + "_ACI", l2_k, l1_k, r1_k, r2_k, 0, 0, yol, zorla=True)
                    yon = 1.0 if sol_mu else -1.0
                    yaw_g = yaw_top
                    while abs(yaw_top - yaw_g) < GERI_DON_ACI:
                        sp_g = GERI_DON_DC * yon
                        gp_g = -GERI_DON_DC * yon
                        sur_dc(sp_g, gp_g)
                        wait(LOOP_MS)
                        yol = guncelle()
                        l2_k = norm(s_l2.reflection(), 0)
                        l1_k = norm(s_l1.reflection(), 1)
                        r1_k = norm(s_r1.reflection(), 2)
                        r2_k = norm(s_r2.reflection(), 3)
                        kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp_g, gp_g)
                        if ok_dugme():
                            dugme_dur = True
                            break
                        if l1_k < 62 or r1_k < 62:
                            bulundu = True
                            logla(ad + "_GERI", l2_k, l1_k, r1_k, r2_k, sp_g, gp_g, yol, zorla=True)
                            break
                    if not bulundu and not dugme_dur:
                        yol_g = yol
                        gecis_t0 = sw.time()
                        hava_g_t0 = -1
                        while yol - yol_g < GECIS_MAX_MM and sw.time() - gecis_t0 < GECIS_MAX_MS:
                            sur_dc(GECIS_DC, GECIS_DC)
                            wait(LOOP_MS)
                            yol = guncelle()
                            tn = sw.time()
                            rl2_k = s_l2.reflection()
                            rl1_k = s_l1.reflection()
                            rr1_k = s_r1.reflection()
                            rr2_k = s_r2.reflection()
                            l2_k = norm(rl2_k, 0)
                            l1_k = norm(rl1_k, 1)
                            r1_k = norm(rr1_k, 2)
                            r2_k = norm(rr2_k, 3)
                            kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, GECIS_DC, GECIS_DC)
                            if ok_dugme():
                                dugme_dur = True
                                break
                            if min(rl2_k, rl1_k, rr1_k, rr2_k) < SAHA_DISI_RAW_ESIK:
                                if hava_g_t0 < 0:
                                    hava_g_t0 = tn
                                elif tn - hava_g_t0 >= SAHA_DISI_MS:
                                    hava_dur = True
                                    break
                            else:
                                hava_g_t0 = -1
                            if l1_k < SIYAH_ESIK or r1_k < SIYAH_ESIK:
                                bulundu = True
                                break
                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break
                    if hava_dur:
                        dur()
                        logla("DUR_SAHA_DISI", l2_k, l1_k, r1_k, r2_k, 0, 0, yol, zorla=True)
                        kaydet(MOD_DUR, l2_k, l1_k, r1_k, r2_k, 0, 0, zorla=True)
                        break
                    if not bulundu:
                        dur()
                        logla("DUR_ACI", l2_k, l1_k, r1_k, r2_k, 0, 0, yol, zorla=True)
                        kaydet(MOD_DUR, l2_k, l1_k, r1_k, r2_k, 0, 0, zorla=True)
                        hub.speaker.beep(300, 200)
                        break

                if not bulundu:
                    dur()
                    logla("DUR_YAY", l2, l1, r1, r2, 0, 0, yol, zorla=True)
                    kaydet(MOD_DUR, l2, l1, r1, r2, 0, 0, zorla=True)
                    hub.speaker.beep(300, 200)
                    break

                # Cikis
                if not aci_asti and karsi_dis_tetik:
                    # Cizgi ic bosluktan karsi tarafa gecti: dis tekeri kisa frenle, cizgiye geri toparla
                    cik_t0 = sw.time()
                    geri_pik = yaw_top
                    while sw.time() - cik_t0 < 220:
                        dis_c = -60.0 if dis_m.speed() > 250 else 0.0
                        sp_c = CIKIS_IC_DC if sol_mu else dis_c
                        gp_c = dis_c if sol_mu else CIKIS_IC_DC
                        sur_dc(sp_c, gp_c)
                        wait(LOOP_MS)
                        yol = guncelle()
                        l2_k = norm(s_l2.reflection(), 0)
                        l1_k = norm(s_l1.reflection(), 1)
                        r1_k = norm(s_r1.reflection(), 2)
                        r2_k = norm(s_r2.reflection(), 3)
                        kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, sp_c, gp_c)
                        if ok_dugme():
                            dugme_dur = True
                            break
                        if sol_mu:
                            if yaw_top > geri_pik:
                                geri_pik = yaw_top
                            geri_dondu = geri_pik - yaw_top
                        else:
                            if yaw_top < geri_pik:
                                geri_pik = yaw_top
                            geri_dondu = yaw_top - geri_pik
                        if l1_k < SIYAH_ESIK or r1_k < SIYAH_ESIK or geri_dondu >= 18.0:
                            break
                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break
                elif not aci_asti:
                    # Temiz cikis (donus testi): ic teker hizlanir, dis teker brake(); donme hizi dusunce duz takibe gec
                    cik_t0 = sw.time()
                    sp_c = CIKIS_IC_DC if sol_mu else CIKIS_DIS_DC
                    gp_c = CIKIS_DIS_DC if sol_mu else CIKIS_IC_DC
                    while sw.time() - cik_t0 < CIKIS_MAX_MS:
                        if abs(hub.imu.angular_velocity(Axis.Z)) < CIKIS_OMEGA_DUR:
                            break
                        sur_dc(sp_c, gp_c)
                        wait(LOOP_MS)
                        yol = guncelle()
                        l2_k = norm(s_l2.reflection(), 0)
                        l1_k = norm(s_l1.reflection(), 1)
                        r1_k = norm(s_r1.reflection(), 2)
                        r2_k = norm(s_r2.reflection(), 3)
                        kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, sp_c, gp_c)
                        if ok_dugme():
                            dugme_dur = True
                            break
                        if (l2_k if sol_mu else r2_k) < DIS_SIYAH_ESIK:
                            break   # ardisik kose: ayni taraf yeni cizgi
                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break

                hata_pencere = l1_k - r1_k
                turev_son = 0
                dc_duz = TEMEL_DC
                son_rampa_t = sw.time()
                yay_bit_yol = yol
                yay_bit_sol = sol_mu
                yay_bit_kor_mm = YAY_SONRASI_KOR_MM if (dyaw >= 45.0 and not karsi_dis_tetik) else 0
                continue

'''
s = s[:d_bas] + DONUS + s[d_son:]

# kuzeyking'e ozel kalan isim (cik_dis_pil) kullanilmiyor olmali
assert 'cik_dis_pil' not in s, 'cik_dis_pil kaldi'
assert 'YAY_IC_KESKIN' not in s
open(HEDEF, 'w').write(s)
print('yazildi', HEDEF, len(s.splitlines()), 'satir')
