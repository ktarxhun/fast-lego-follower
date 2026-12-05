# Fast LEGO Follower - Pybricks v4.1.3 (kuzeyking / Bogazici 2 sasisi - YARISMA FINAL)
# Taban: aday_kuzeyking_v26.py (5/5 yenilgisiz: CCW 24,82 sn / 2,4 deg, CW 25,51 sn; 16/16 sim)
# YARISMA MODU:
# - Log / KZD / print sistemi YOK (sifir RAM/BLE yuk, saf hizli dongu).
# - Sahadan cikinca / beyazda / donuste otomatik durma YOK (sadece hub tusu ile durur).
# - Sol motor: Port E (CCW), Sag motor: Port F (CW)
# - Renk sensorleri soldan saga: C (L2 dis, +8 mm onde), A (L1 ic), B (R1 ic), D (R2 dis, +8 mm onde)
# - Rota hafizasi YOK: tum kurallar genel ve iki yonde (CCW / CW) tam simetriktir.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis, Button, Icon
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch

# --- KALIBRASYON (1 Ara 2026 asil yarisma sahasi oto_kalibre.py olcumu, 0=siyah, 100=beyaz) ---
# Sira: L2(C), L1(A), R1(B), R2(D)
CAL_MIN = (9.4, 9.1, 9.2, 8.7)
CAL_MAX = (55.1, 57.2, 62.2, 51.3)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

# --- HIZ VE PWM AYARLARI (-100 .. +100 %) [v2.6 26.04 sn Yarisma Final] ---
TEMEL_DC = 82.0
DUZ_MAX_DC = 94.0
DUZ_RAMPA_10MS = 6.0
KAVSAK_DC = 94.0

# --- DUZLUK PD + DONANIM JIROSKOP SONUMLEMESI ---
KP_DC = 0.44
KD_DC = 0.20
DIS_GRI_KAZANC = 0.22
K_GYRO = 0.15
OLU_BANT = 5
MAX_DUZ_DC = 60.0

# --- NORMALIZE SENSOR ESIKLERI (0=siyah, 100=beyaz) ---
SIYAH_ESIK = 45
YAY_BIT_SIYAH = 46
IC_BEYAZ_ESIK = 72
DIS_SIYAH_ESIK = 34
DIS_BEYAZ_ESIK = 70
DIS_GRI_ESIK = 82
KAVSAK_IPTAL_ESIK = 52

# --- ZAMAN VE HAVADA DURMA GUVENLIGI ---
MAX_SURE_MS = 180000
HAVA_RAW_ESIK = 3.5      # 4 sensor birden bu ham degerin altindaysa robot havadadir (siyah ~7-8)
SAHA_DISI_RAW_ESIK = 3.0 # Tek dis sensor bu degerin altindaysa koyu zemin/kenardir (donus tetiklemez)
HAVA_MS = 40             # 40 ms boyunca 4 sensor birden havadaysa dur

# --- SAHA KENARI / KOYU ZEMIN AYIRICI (bant 8.2-10.1 vs saha kenari 3.5-4.8) ---
KENAR_RAW_PAY = 3.2      # CAL_MIN altinda 3.2 ham puan (L2<5.6, R2<5.2)
KENAR_RAW_L2 = CAL_MIN[0] - KENAR_RAW_PAY
KENAR_RAW_R2 = CAL_MIN[3] - KENAR_RAW_PAY
KENAR_IPTAL_MS = 75      # Donus baslangic penceresi (ms)
KENAR_SURE_MS = 18       # En az 18 ms kesintisiz kenar + bitisik ic sensor beyaz (>=70)
KENAR_KOR_MM = 90        # Kenar goren dis sensoru kisa sure korle
KENAR_ITME_DC = 22.0     # Dis sensor kenardayken ve icler beyazken kenardan uzaklastirma itmesi

# --- PATINAJSIZ HIZLI KOSE DONUSU + YUMUSAK CIKIS ESITLEME ---
YAY_DIS_DC = 88.0
YAY_FREN_DC = -100.0
YAY_FREN_DUR_HIZ = 480
YAY_FREN_MAX_MS = 42
YAY_IC_NORMAL_DC = 0.0
YAY_IC_KESKIN_DC = 0.0

CIKIS_MAX_MS = 50
CIKIS_IC_DC = 100.0
CIKIS_DIS_DC = 15.0
CIKIS_HIZ_ORAN = 0.50
CIKIS_OMEGA_DUR = 90.0

YAY_MIN_MS = 48
YAY_MIN_ACI = 20.0
YAY_ZORLA_ACI = 22.0
YAY_DIS_CIKIS_ESIK = 45
YAY_DIS_ZORLA_ACI = 56.0
YAY_MAX_MS = 1400

# --- KAVSAK (+) VE ARDISIK KOSE KORUMALARI ---
KAVSAK_IPTAL_MS = 55
KAVSAK_KOR_MM = 55
YAY_SONRASI_KOR_MM = 45

# --- DONGU VE GEOMETRI ---
LOOP_MS = 2
DERIV_DT_MS = 10
MM_DERECE = 3.14159265 * 88.0 / 360.0


def kirp(v, sinir=100.0):
    if v > sinir:
        return sinir
    if v < -sinir:
        return -sinir
    return v


def norm(raw, idx):
    v = int((raw - CAL_MIN[idx]) * CAL_INV[idx])
    if v < 0:
        return 0
    if v > 100:
        return 100
    return v


def main():
    hub = PrimeHub()
    sol_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
    sag_m = Motor(Port.F, Direction.CLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.D)

    pil_mv_bas = hub.battery.voltage()
    pil_olcek = (7980.0 / pil_mv_bas) if pil_mv_bas > 7980 else 1.0

    def sur_dc(sp, gp):
        sp = kirp(sp * pil_olcek) if sp != 0.0 else 0.0
        gp = kirp(gp * pil_olcek) if gp != 0.0 else 0.0
        if sp == 0.0:
            sol_m.brake()
        else:
            sol_m.dc(sp)
        if gp == 0.0:
            sag_m.brake()
        else:
            sag_m.dc(gp)

    def dur():
        sol_m.brake()
        sag_m.brake()

    def ok_dugme():
        p = hub.buttons.pressed()
        return (Button.LEFT in p) or (Button.RIGHT in p)

    hub.display.char("Y")
    hub.speaker.beep(880, 100)

    hub.imu.reset_heading(0)
    sol_m.reset_angle(0)
    sag_m.reset_angle(0)
    wait(100)

    sw = StopWatch()
    son_deriv_t = 0
    son_rampa_t = 0

    hata_pencere = 0
    turev_son = 0
    dc_duz = TEMEL_DC

    yaw_top = 0.0
    kavsak_yol = -1000000
    yay_bit_yol = -1000000
    yay_bit_sol = None
    yay_bit_kor_mm = YAY_SONRASI_KOR_MM
    kenar_yol = -1000000
    kenar_sol = None
    hava_t0 = -1

    def havada_dur(rl2, rl1, rr1, rr2, simdi):
        nonlocal hava_t0
        if rl2 < HAVA_RAW_ESIK and rl1 < HAVA_RAW_ESIK and rr1 < HAVA_RAW_ESIK and rr2 < HAVA_RAW_ESIK:
            if hava_t0 < 0:
                hava_t0 = simdi
            elif simdi - hava_t0 >= HAVA_MS:
                return True
        else:
            hava_t0 = -1
        return False

    def guncelle():
        nonlocal yaw_top
        yaw_top = -hub.imu.heading()
        return int((abs(sol_m.angle()) + abs(sag_m.angle())) * 0.5 * MM_DERECE)

    try:
        while True:
            yol = guncelle()
            t = sw.time()

            if ok_dugme() or t >= MAX_SURE_MS:
                dur()
                break

            rl2 = s_l2.reflection()
            rl1 = s_l1.reflection()
            rr1 = s_r1.reflection()
            rr2 = s_r2.reflection()
            if havada_dur(rl2, rl1, rr1, rr2, t):
                dur()
                break

            l2 = norm(rl2, 0)
            l1 = norm(rl1, 1)
            r1 = norm(rr1, 2)
            r2 = norm(rr2, 3)

            sol_kenar = (rl2 < KENAR_RAW_L2) and (l1 >= 70)
            sag_kenar = (rr2 < KENAR_RAW_R2) and (r1 >= 70)
            if sol_kenar:
                kenar_yol = yol
                kenar_sol = True
            elif sag_kenar:
                kenar_yol = yol
                kenar_sol = False

            sol_dis_siyah = (not sol_kenar) and (rl2 >= SAHA_DISI_RAW_ESIK) and (l2 < DIS_SIYAH_ESIK)
            sag_dis_siyah = (not sag_kenar) and (rr2 >= SAHA_DISI_RAW_ESIK) and (r2 < DIS_SIYAH_ESIK)

            # 1. KAVSAK (+): Iki dis sensor ayni anda siyah -> duz gec
            if sol_dis_siyah and sag_dis_siyah:
                kavsak_yol = yol
                sur_dc(KAVSAK_DC, KAVSAK_DC)
                hata_pencere = 0
                turev_son = 0
                wait(LOOP_MS)
                continue

            if KAVSAK_KOR_MM > 0 and yol - kavsak_yol < KAVSAK_KOR_MM:
                sol_dis_siyah = sag_dis_siyah = False
            if yay_bit_kor_mm > 0 and yay_bit_sol is not None and yol - yay_bit_yol < yay_bit_kor_mm:
                if yay_bit_sol:
                    sag_dis_siyah = False
                else:
                    sol_dis_siyah = False
            if KENAR_KOR_MM > 0 and kenar_sol is not None and yol - kenar_yol < KENAR_KOR_MM:
                if kenar_sol:
                    sol_dis_siyah = False
                else:
                    sag_dis_siyah = False

            # 2. PATINAJSIZ HIZLI KOSE DONUSU
            if sol_dis_siyah or sag_dis_siyah:
                sol_mu = sol_dis_siyah
                yay_t0 = t
                yaw_bas = yaw_top

                ic_birakti = (l1 >= IC_BEYAZ_ESIK and r1 >= IC_BEYAZ_ESIK)
                bas_cizgide = not ic_birakti
                dis_birakti = ((l2 if sol_mu else r2) >= DIS_BEYAZ_ESIK)

                # 1. Asama: kisa kontrollu ters fren
                sp = YAY_FREN_DC if sol_mu else YAY_DIS_DC
                gp = YAY_DIS_DC if sol_mu else YAY_FREN_DC
                sur_dc(sp, gp)

                bulundu = False
                kavsak_iptal = False
                kenar_iptal = False
                dugme_dur = False
                fren_bitti = False
                karsi_dis_tetik = False
                ic_m = sol_m if sol_mu else sag_m
                dis_m = sag_m if sol_mu else sol_m
                kenar_y_t0 = -1
                duz_kav_t0 = -1
                l2_k, l1_k, r1_k, r2_k = l2, l1, r1, r2
                dyaw = 0.0
                bit_esik = SIYAH_ESIK

                while True:
                    wait(LOOP_MS)
                    yol = guncelle()
                    tn = sw.time()
                    dt_y = tn - yay_t0

                    rl2_k = s_l2.reflection()
                    rl1_k = s_l1.reflection()
                    rr1_k = s_r1.reflection()
                    rr2_k = s_r2.reflection()
                    if ok_dugme() or tn >= MAX_SURE_MS or havada_dur(rl2_k, rl1_k, rr1_k, rr2_k, tn):
                        dugme_dur = True
                        break

                    l2_k = norm(rl2_k, 0)
                    l1_k = norm(rl1_k, 1)
                    r1_k = norm(rr1_k, 2)
                    r2_k = norm(rr2_k, 3)

                    ayni_dis_k = l2_k if sol_mu else r2_k
                    if dt_y <= KAVSAK_IPTAL_MS:
                        karsi_raw = rr2_k if sol_mu else rl2_k
                        karsi_n = r2_k if sol_mu else l2_k
                        karsi_kenar_esik = KENAR_RAW_R2 if sol_mu else KENAR_RAW_L2
                        if karsi_raw >= karsi_kenar_esik and karsi_n < KAVSAK_IPTAL_ESIK and (l1_k < 70 or r1_k < 70) and (bas_cizgide or ayni_dis_k < KAVSAK_IPTAL_ESIK):
                            kavsak_iptal = True
                            break

                    if dt_y <= KENAR_IPTAL_MS:
                        ayni_raw = rl2_k if sol_mu else rr2_k
                        ayni_ic_n = l1_k if sol_mu else r1_k
                        if ayni_raw < (KENAR_RAW_L2 if sol_mu else KENAR_RAW_R2) and ayni_ic_n >= 70:
                            if kenar_y_t0 < 0:
                                kenar_y_t0 = tn
                            elif tn - kenar_y_t0 >= KENAR_SURE_MS:
                                kenar_iptal = True
                                break
                        else:
                            kenar_y_t0 = -1

                    if l1_k >= IC_BEYAZ_ESIK and r1_k >= IC_BEYAZ_ESIK:
                        ic_birakti = True
                    ayni_dis_k = l2_k if sol_mu else r2_k
                    if ayni_dis_k >= DIS_BEYAZ_ESIK:
                        dis_birakti = True
                    dyaw = abs(yaw_top - yaw_bas)

                    if dt_y <= 180 and dyaw < 15.0:
                        karsi_raw_e = rr2_k if sol_mu else rl2_k
                        karsi_n_e = r2_k if sol_mu else l2_k
                        karsi_kenar_e = KENAR_RAW_R2 if sol_mu else KENAR_RAW_L2
                        if karsi_raw_e >= karsi_kenar_e and karsi_n_e < DIS_SIYAH_ESIK and (bas_cizgide or ayni_dis_k < KAVSAK_IPTAL_ESIK):
                            kavsak_iptal = True
                            break
                        ayni_ic_e = l1_k if sol_mu else r1_k
                        karsi_ic_e = r1_k if sol_mu else l1_k
                        if bas_cizgide and dis_birakti and karsi_ic_e < 25 and ayni_ic_e >= 70:
                            if duz_kav_t0 < 0:
                                duz_kav_t0 = tn
                            elif tn - duz_kav_t0 >= 18:
                                kavsak_iptal = True
                                break
                        else:
                            duz_kav_t0 = -1
                    else:
                        duz_kav_t0 = -1

                    # 2. Asama: hiz kontrollu fren sonu -> sifir patinajli motor.brake()
                    if not fren_bitti and (ic_m.speed() <= YAY_FREN_DUR_HIZ or dt_y >= YAY_FREN_MAX_MS):
                        fren_bitti = True
                        sp = YAY_IC_NORMAL_DC if sol_mu else YAY_DIS_DC
                        gp = YAY_DIS_DC if sol_mu else YAY_IC_NORMAL_DC
                        sur_dc(sp, gp)

                    dis_temiz = (ayni_dis_k >= YAY_DIS_CIKIS_ESIK) or (dyaw >= YAY_DIS_ZORLA_ACI)
                    bit_esik = YAY_BIT_SIYAH if dyaw >= 25.0 else SIYAH_ESIK
                    min_aci = YAY_MIN_ACI if bas_cizgide else 6.0
                    cikabilir = (dt_y >= YAY_MIN_MS) and (dyaw >= min_aci) and dis_temiz and (dis_birakti or bas_cizgide) and (ic_birakti or dyaw >= YAY_ZORLA_ACI)
                    ayni_ic_k = l1_k if sol_mu else r1_k
                    karsi_ic_k = r1_k if sol_mu else l1_k
                    ic_yakala = (ayni_ic_k < bit_esik) or (dyaw >= 68.0 and karsi_ic_k < bit_esik)
                    karsi_dis_k = r2_k if sol_mu else l2_k
                    karsi_dis_raw = rr2_k if sol_mu else rl2_k
                    karsi_dis_tetik = (dt_y > KAVSAK_IPTAL_MS) and (dyaw >= 75.0) and (karsi_dis_raw >= (KENAR_RAW_R2 if sol_mu else KENAR_RAW_L2)) and (karsi_dis_k < DIS_SIYAH_ESIK)
                    if (cikabilir and ic_yakala) or karsi_dis_tetik:
                        bulundu = True
                        break

                    if dt_y >= YAY_MAX_MS:
                        break

                if dugme_dur:
                    dur()
                    break
                if kavsak_iptal:
                    kavsak_yol = yol
                    sur_dc(KAVSAK_DC, KAVSAK_DC)
                    hata_pencere = 0
                    turev_son = 0
                    continue
                if kenar_iptal:
                    kenar_yol = yol
                    kenar_sol = sol_mu
                    if sol_mu:
                        sp_k = kirp(TEMEL_DC + KENAR_ITME_DC)
                        gp_k = kirp(TEMEL_DC - KENAR_ITME_DC)
                    else:
                        sp_k = kirp(TEMEL_DC - KENAR_ITME_DC)
                        gp_k = kirp(TEMEL_DC + KENAR_ITME_DC)
                    sur_dc(sp_k, gp_k)
                    hata_pencere = l1_k - r1_k
                    turev_son = 0
                    dc_duz = TEMEL_DC
                    son_rampa_t = sw.time()
                    continue

                # Yarisma modu: bulunamasa bile (YAY_MAX_MS) durma, takibe devam et
                if bulundu:
                    if karsi_dis_tetik:
                        cik_t0 = sw.time()
                        geri_pik = yaw_top
                        while sw.time() - cik_t0 < 260:
                            dis_d = -85.0 if dis_m.speed() > 250 else 0.0
                            sp_c = 100.0 if sol_mu else dis_d
                            gp_c = dis_d if sol_mu else 100.0
                            sur_dc(sp_c, gp_c)
                            wait(LOOP_MS)
                            yol = guncelle()
                            l1_k = norm(s_l1.reflection(), 1)
                            r1_k = norm(s_r1.reflection(), 2)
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
                            if l1_k < SIYAH_ESIK or r1_k < SIYAH_ESIK or geri_dondu >= 22.0:
                                break
                        if dugme_dur:
                            dur()
                            break
                    else:
                        karsi_ic_tetik = ((r1_k < bit_esik) if sol_mu else (l1_k < bit_esik)) and ((l1_k if sol_mu else r1_k) >= bit_esik)
                        cik_sinir = 10 if karsi_ic_tetik else CIKIS_MAX_MS
                        if cik_sinir > 0:
                            cik_t0 = sw.time()
                            cik_dis = CIKIS_DIS_DC if (35.0 <= dyaw < 75.0) else 0.0
                            sp_c = CIKIS_IC_DC if sol_mu else cik_dis
                            gp_c = cik_dis if sol_mu else CIKIS_IC_DC
                            while sw.time() - cik_t0 < cik_sinir:
                                v_ic = ic_m.speed()
                                v_dis = dis_m.speed()
                                if v_ic >= v_dis * CIKIS_HIZ_ORAN or abs(hub.imu.angular_velocity(Axis.Z)) < CIKIS_OMEGA_DUR:
                                    break
                                sur_dc(sp_c, gp_c)
                                wait(LOOP_MS)
                                yol = guncelle()
                                l2_k = norm(s_l2.reflection(), 0)
                                l1_k = norm(s_l1.reflection(), 1)
                                r1_k = norm(s_r1.reflection(), 2)
                                r2_k = norm(s_r2.reflection(), 3)
                                if ok_dugme():
                                    dugme_dur = True
                                    break
                                if (l2_k if sol_mu else r2_k) < DIS_SIYAH_ESIK:
                                    break
                            if dugme_dur:
                                dur()
                                break

                hata_pencere = l1_k - r1_k
                turev_son = 0
                dc_duz = TEMEL_DC
                son_rampa_t = sw.time()
                yay_bit_yol = yol
                yay_bit_sol = sol_mu
                yay_bit_kor_mm = 85 if karsi_dis_tetik else (YAY_SONRASI_KOR_MM if dyaw >= 45.0 else 15)
                continue

            # 3. DUZ CIZGI: Temiz PD + Dis Gri Destegi + Donanim Jiroskop Sonumlemesi
            hata = l1 - r1
            if abs(hata) <= OLU_BANT:
                hata = 0

            dis_katki = 0.0
            sol_kenar_kor = sol_kenar or (kenar_sol is True and yol - kenar_yol < KENAR_KOR_MM)
            sag_kenar_kor = sag_kenar or (kenar_sol is False and yol - kenar_yol < KENAR_KOR_MM)
            l2_g = 100 if sol_kenar_kor else l2
            r2_g = 100 if sag_kenar_kor else r2
            if l2_g < DIS_GRI_ESIK or r2_g < DIS_GRI_ESIK:
                df = l2_g - r2_g
                if abs(df) > OLU_BANT:
                    dis_katki = DIS_GRI_KAZANC * df
            if sol_kenar and l1 >= SIYAH_ESIK and r1 >= SIYAH_ESIK:
                dis_katki += KENAR_ITME_DC
            elif sag_kenar and l1 >= SIYAH_ESIK and r1 >= SIYAH_ESIK:
                dis_katki -= KENAR_ITME_DC

            if t - son_deriv_t >= DERIV_DT_MS:
                turev_son = hata - hata_pencere
                hata_pencere = hata
                son_deriv_t = t

            omega = hub.imu.angular_velocity(Axis.Z)
            duzeltme = KP_DC * hata + KD_DC * turev_son + dis_katki + K_GYRO * omega
            duzeltme = kirp(duzeltme, MAX_DUZ_DC)

            if t - son_rampa_t >= 10:
                dc_duz = min(DUZ_MAX_DC, dc_duz + DUZ_RAMPA_10MS)
                son_rampa_t = t

            sol_p = kirp(dc_duz + duzeltme)
            sag_p = kirp(dc_duz - duzeltme)
            sur_dc(sol_p, sag_p)
            wait(LOOP_MS)
    finally:
        dur()

    hub.display.icon(Icon.HAPPY)
    hub.speaker.beep(1046, 200)


main()
