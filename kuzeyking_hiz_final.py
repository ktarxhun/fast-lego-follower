# Fast LEGO Follower - Pybricks v4.1.3 (kuzeyking - SLOT 2 HIZLI YARISMA FINAL)
# Taban: aday_kuzeyking_hiz_2yon.py (CCW 24,43 sn / 23,33 sn yuksek tutunma, CW 24,51 sn 0 hata @ 7932 mV)
# YARISMA MODU:
# - Log / KZD / print sistemi YOK (sifir RAM/BLE yuk, saf hizli dongu).
# - Havada durma (4 sensor < 3.5, 40 ms) + ok tusu ile durur; saha/beyaz otomatik durma YOK.
# - Sol motor: Port E (CCW), Sag motor: Port F (CW)
# - Renk sensorleri soldan saga: C (L2 dis, +8 mm onde), A (L1 ic), B (R1 ic), D (R2 dis, +8 mm onde)
# - Rota hafizasi YOK: tum kurallar genel ve iki yonde (CCW / CW) tam simetriktir.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis, Button, Icon
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch

# --- KALIBRASYON (25 Kas 2026 oto_kalibre.py olcumu, 0=siyah, 100=beyaz) ---
# Sira: L2(C), L1(A), R1(B), R2(D)
CAL_MIN = (7.2, 7.1, 8.0, 7.0)
CAL_MAX = (56.2, 61.3, 66.0, 57.7)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

# --- HIZ VE PWM AYARLARI (-100 .. +100 %) ---
TEMEL_DC = 100.0
DUZ_MAX_DC = 100.0
DUZ_RAMPA_10MS = 5.0
KAVSAK_DC = 100.0

# --- DUZLUK PD + DIS GRI + DONANIM JIROSKOP ---
KP_DC = 0.44
KD_DC = 0.20
DIS_GRI_KAZANC = 1.20
DIS_GRI_UST = 105.0
MAX_DUZ_DIS_DC = 110.0
K_GYRO_DIS = 0.0
K_GYRO = 0.15
OLU_BANT = 5
MAX_DUZ_DC = 60.0

# --- NORMALIZE SENSOR ESIKLERI (0=siyah, 100=beyaz) ---
SIYAH_ESIK = 45
YAY_BIT_SIYAH = 58
IC_BEYAZ_ESIK = 72
DIS_SIYAH_ESIK = 30
DIS_BEYAZ_ESIK = 70
DIS_GRI_ESIK = 82
KAVSAK_IPTAL_ESIK = 46

# --- ZAMAN VE HAVADA DURMA GUVENLIGI ---
MAX_SURE_MS = 180000
HAVA_RAW_ESIK = 3.5
HAVA_MS = 40

# --- HIZLI KOSE DONUSU + IMU-TCS + ON-HIZLANMA ---
YAY_DIS_DC = 100.0
YAY_FREN_DC = -80.0
YAY_FREN_DUR_HIZ = 420
YAY_FREN_MAX_MS = 48
YAY_IC_NORMAL_DC = 0.0
KESKIN_IC_ESIK = 32
YAY_IC_KESKIN_DC = -30.0
YAY_IC_GERI_SINIR = -40
TCS_ORAN = 0.72
PRE_YUV_ACI = 56.0

YAY_PRE_MIN_ACI = 56.0
YAY_PRE_DIS_ESIK = 40
YAY_PRE_IC_DC = 60.0
YAY_PRE_MAX_MS = 60

CIKIS_MAX_MS = 35
CIKIS_IC_DC = 100.0
CIKIS_DIS_DC = 25.0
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
IZ_MM = 143.0
MM_DERECE = 3.14159265 * 88.0 / 360.0
ENC_TO_OM = (MM_DERECE / IZ_MM) * (180.0 / 3.14159265)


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
    pil_olcek = (8050.0 / pil_mv_bas) if pil_mv_bas > 8050 else 1.0
    cik_dis_pil = 18.0 if pil_mv_bas >= 8150 else CIKIS_DIS_DC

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

    hub.display.char("H")
    hub.speaker.beep(1100, 100)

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

            sol_dis_siyah = (l2 < DIS_SIYAH_ESIK)
            sag_dis_siyah = (r2 < DIS_SIYAH_ESIK)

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

            # 2. HIZLI KOSE DONUSU
            if sol_dis_siyah or sag_dis_siyah:
                sol_mu = sol_dis_siyah
                yay_t0 = t
                yaw_bas = yaw_top

                ayni_ic = l1 if sol_mu else r1
                keskin = (ayni_ic < SIYAH_ESIK)
                ic_birakti = (l1 >= IC_BEYAZ_ESIK and r1 >= IC_BEYAZ_ESIK)
                dis_birakti = ((l2 if sol_mu else r2) >= DIS_BEYAZ_ESIK)

                sp = YAY_FREN_DC if sol_mu else YAY_DIS_DC
                gp = YAY_DIS_DC if sol_mu else YAY_FREN_DC
                sur_dc(sp, gp)

                bulundu = False
                kavsak_iptal = False
                dugme_dur = False
                fren_bitti = False
                pre_flare = False
                pre_t0 = -1
                karsi_dis_tetik = False
                ic_m = sol_m if sol_mu else sag_m
                dis_m = sag_m if sol_mu else sol_m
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

                    if dt_y <= KAVSAK_IPTAL_MS:
                        karsi_n = r2_k if sol_mu else l2_k
                        if karsi_n < KAVSAK_IPTAL_ESIK and (l1_k < 70 or r1_k < 70):
                            kavsak_iptal = True
                            break
                        if not keskin and dt_y <= 25:
                            if (l1_k if sol_mu else r1_k) < KESKIN_IC_ESIK:
                                keskin = True

                    if l1_k >= IC_BEYAZ_ESIK and r1_k >= IC_BEYAZ_ESIK:
                        ic_birakti = True
                    ayni_dis_k = l2_k if sol_mu else r2_k
                    if ayni_dis_k >= DIS_BEYAZ_ESIK:
                        dis_birakti = True

                    dyaw = abs(yaw_top - yaw_bas)
                    pre_aci = YAY_PRE_MIN_ACI if keskin else PRE_YUV_ACI
                    if not pre_flare and pre_t0 < 0 and pre_aci > 0 and dis_birakti and ic_birakti and dyaw >= pre_aci and ayni_dis_k < YAY_PRE_DIS_ESIK:
                        pre_flare = True
                        pre_t0 = tn
                    if pre_flare and (tn - pre_t0) >= YAY_PRE_MAX_MS:
                        pre_flare = False

                    if not fren_bitti and (ic_m.speed() <= YAY_FREN_DUR_HIZ or dt_y >= YAY_FREN_MAX_MS):
                        fren_bitti = True
                    if fren_bitti:
                        if pre_flare:
                            ic_d = YAY_PRE_IC_DC
                        else:
                            ic_d = YAY_IC_KESKIN_DC if keskin else YAY_IC_NORMAL_DC
                            om_enc = abs(dis_m.speed() - ic_m.speed()) * ENC_TO_OM
                            om_imu = abs(hub.imu.angular_velocity(Axis.Z))
                            if ic_m.speed() < YAY_IC_GERI_SINIR and ic_d < 0.0:
                                ic_d = 0.0
                            elif om_enc > 240.0 and om_imu < TCS_ORAN * om_enc and ic_d < 0.0:
                                ic_d = ic_d * 0.35 if om_imu > (TCS_ORAN - 0.10) * om_enc else 0.0
                        sp = ic_d if sol_mu else YAY_DIS_DC
                        gp = YAY_DIS_DC if sol_mu else ic_d
                        sur_dc(sp, gp)

                    dis_temiz = (ayni_dis_k >= YAY_DIS_CIKIS_ESIK) or (dyaw >= YAY_DIS_ZORLA_ACI)
                    bit_esik = YAY_BIT_SIYAH if dyaw >= 25.0 else SIYAH_ESIK
                    cikabilir = (dt_y >= YAY_MIN_MS) and (dyaw >= YAY_MIN_ACI) and dis_temiz and (ic_birakti or dyaw >= YAY_ZORLA_ACI)
                    ayni_ic_k = l1_k if sol_mu else r1_k
                    karsi_ic_k = r1_k if sol_mu else l1_k
                    ic_yakala = (ayni_ic_k < bit_esik) or (dyaw >= 45.0 and karsi_ic_k < bit_esik)
                    karsi_dis_k = r2_k if sol_mu else l2_k
                    karsi_dis_tetik = (dt_y > KAVSAK_IPTAL_MS) and (dyaw >= 30.0) and (karsi_dis_k < DIS_SIYAH_ESIK)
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
                        cik_sinir = 0 if pre_flare else (10 if karsi_ic_tetik else CIKIS_MAX_MS)
                        if cik_sinir > 0:
                            cik_t0 = sw.time()
                            cik_dis = cik_dis_pil if (35.0 <= dyaw < 75.0) else 0.0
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
                                if dyaw < 45.0 and (r2_k if sol_mu else l2_k) < DIS_SIYAH_ESIK:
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
                yay_bit_kor_mm = YAY_SONRASI_KOR_MM if dyaw >= 45.0 else 0
                continue

            # 3. DUZ CIZGI: Temiz PD + Dis Gri Destegi + Donanim Jiroskop Sonumlemesi
            hata = l1 - r1
            if abs(hata) <= OLU_BANT:
                hata = 0

            dis_aktif = (l2 < DIS_GRI_ESIK or r2 < DIS_GRI_ESIK)
            dis_katki = 0.0
            if dis_aktif:
                dl = max(0, DIS_GRI_ESIK - l2)
                dr = max(0, DIS_GRI_ESIK - r2)
                if not (dl > 35 and dr > 35):
                    dis_katki = DIS_GRI_KAZANC * (dr - dl)
                    if dis_katki > DIS_GRI_UST:
                        dis_katki = DIS_GRI_UST
                    elif dis_katki < -DIS_GRI_UST:
                        dis_katki = -DIS_GRI_UST

            if t - son_deriv_t >= DERIV_DT_MS:
                turev_son = hata - hata_pencere
                hata_pencere = hata
                son_deriv_t = t

            omega = hub.imu.angular_velocity(Axis.Z)
            kg = K_GYRO_DIS if dis_aktif else K_GYRO
            duzeltme = KP_DC * hata + KD_DC * turev_son + dis_katki + kg * omega
            duzeltme = kirp(duzeltme, MAX_DUZ_DIS_DC if dis_aktif else MAX_DUZ_DC)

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
