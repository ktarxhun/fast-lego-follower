# Fast LEGO Follower - Pybricks v4.1.3 [v3.0 Aday: F1 Akici Viraj + Pontryagin Pre-Flare + IMU TCS]
# Sol motor: Port E (CCW), Sag motor: Port F (CW)
# Renk sensorleri soldan saga: C (L2 dis, +1 stud), A (L1 ic), B (R1 ic), D (R2 dis, +1 stud)
# Rota hafizasi YOK: tum kurallar genel ve iki yonde (CCW / CW) tam simetriktir.
# Durdurma: Sol veya Sag ok tusu (DUR_DUGME) ya da yerden kaldirma (DUR_HAVADA) -> tam KZD kayit dokumu.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis, Button
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch
import umath as math

try:
    import gc
except ImportError:
    gc = None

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

# --- F1 SUREKLI 4-SENSOR SURUS (DUZLUK + 12 YUVARLAK R=100mm VIRAJ + 45/60 + GAP) ---
DUZ_MAX_DC = 100.0        # Dis teker daima tam gaz (%100 PWM)
KAVSAK_DC = 100.0         # Kavsak (+) gecisi tam gaz (%100 PWM)
KP_IC = 0.30              # Ic sensor farki (l1 - r1) oransal kazanci
KD_IC = 0.42              # 20 ms pencereli ic turev kazanci
KP_DIS = 3.15             # Dis sensor F1 viraj oransal kazanci (R=100mm yayda kesintisiz akis)
KD_DIS = 1.40             # Tek yonlu dis turev (sadece viraj girisinde frenler, cikista frenlemez!)
DIS_BEYAZ_TABAN = 78      # Gercek pist beyaz alt sinirinin (p5=82) altinda gurultusuz taban
K_GYRO_DUZ = 0.72         # Duzlukte kritik sonumleme (sifir salinim, %100 tam gaz seyir)
GYRO_CAP = 23.0           # Jiroskop tavan siniri (viraj cikisinda dis tekeri asiri frenlemez)
K_GYRO_VIRAJ = 0.01       # Viraj icinde jiroskop donuse direnmez
OLU_BANT = 8              # Duz cizgide kucuk gurultuyu yutan olu bant
MAX_DUZ_DC = 200.0        # Giris aninda ic tekeri -100%'e kadar anlik frenleyebilir

# F1 viraj hiz koruma tabani: yuvarlak virajda donus hizi 275 deg/s'ye ulasinca ic tekeri geri dondurme
F1_OM_ESIK = 275.0        # deg/s (sifir gecikmeli donanim jiroskobu)
F1_MIN_DC = 18.0          # % ileri akis (R=100mm yayda 500+ mm/s F1 akisi!)

# --- NORMALIZE SENSOR ESIKLERI (0=siyah, 100=beyaz) ---
SIYAH_ESIK = 45
YAY_BIT_SIYAH = 64        # 20+ deg dondukten sonra yeni cizgi yakalama esigi
DIS_SIYAH_ESIK = 42       # Viraj yon hafizasi kayit esigi
DIS_BEYAZ_ESIK = 72       # Dis sensor cizgiyi birakti esigi
BEYAZ_TUM_ESIK = 66       # Tum 4 sensor beyaz -> keskin 90S apex bosluk yakalama
DIS_HAFIZA_MS = 125       # Bosluga kopunca son dis sensor yonune aninda pivot
ORTALI_TEMIZ_MS = 38      # 38 ms duz ortali gidiste dis hafizayi temizle (GAP %100 guvenli)

# --- KAVSAK (+) TESPITI (SIKI ESLEME: KESKIN KOSEDE YANLIS KAVSAK YOK) ---
KAVSAK_DIS_ESIK = 28      # Iki dis sensor de gercek siyaha (<28) inmeli
KAVSAK_PENCERE_MS = 18    # Iki dis arasindaki maksimum zaman farki (ms)
KAVSAK_KOR_MM = 60        # Kavsak gecisi sonrasi kisa dis sensor korleme

# --- KESKIN 90S BOSLUK PIVOTU + HIZ LIMITLI ADAPTIF IMU TCS + PONTRYAGIN PRE-FLARE ---
YAY_DIS_DC = 100.0        # Dis teker tam gaz
YAY_KES_IC_MIN = -56.0    # Temiz lastikte en fazla ters ic teker PWM
V_IC_MIN_DEG = -340.0     # Ic tekeri -340 deg/s (-260 mm/s) altina itme -> hizli cikis + sifir patinaj
TCS_ALT_ORAN = 0.73       # omega_imu / omega_enc < 0.73 ise patinaj var -> torku azalt
TCS_UST_ORAN = 0.80       # > 0.80 ise tutunma var -> torku geri ac
TCS_MIN_ENC_OM = 240.0    # deg/s

# Pontryagin Pre-Flare: dis sensor yeni cizgiyi gorunce IKI TEKERE DE TAM GAZ (%100/%100)
# Motor gecikmesi son 18-20 deg donusu kendiliginden tamamlar ve 600+ mm/s ile cikar!
# Gercek pist (pb-v3-kosu1) kalibrasyonu: 50 deg/+100% yuvarlak 90C'de erken kilitlenip
# 95 ms duz giderek 6 GAP bosluguna tasiyordu; 64 deg / +40% yumusak ileri yayla
# hem cizgiyi kacirmaz hem de ic tekeri geri dondurmeden akici cikar.
PREFLARE_MIN_ACI = 64.0   # Toplam kose acisi (dis ilk gordugunden itibaren)
PREFLARE_DIS_ESIK = 40
PREFLARE_DIS_DC = 100.0
PREFLARE_IC_DC = 40.0
PREFLARE_MAX_MS = 65

# Yedek cikis esitleme (sadece pre-flare tetiklenmeyen nadir donusler icin)
CIKIS_MAX_MS = 16
CIKIS_IC_DC = 100.0
CIKIS_DIS_DC = 55.0
CIKIS_HIZ_ORAN = 0.55
CIKIS_OMEGA_DUR = 55.0

YAY_MIN_MS = 18
YAY_MIN_ACI = 12.0
YAY_MAX_ACI = 135.0
YAY_MAX_MS = 1100
YAY_SONRASI_KOR_MM = 22

# --- HAM (RAW) GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_DUR_MS = 2500
MAX_SURE_MS = 55000

# --- ACI SINIRI SONRASI TOPARLAMA ---
GECIS_DC = 55.0
GECIS_MAX_MM = 260
GECIS_MAX_MS = 900
GERI_DON_ACI = 50.0
GERI_DON_DC = 42.0

# --- DONGU VE KAYIT ---
LOOP_MS = 2
DERIV_DT_MS = 20
KAYIT_PERIYOT_MS = 10
LOG_PERIYOT_MS = 50

# --- FIZIKSEL OLCULER ---
TEKER_CAP_MM = 88.0
MM_DERECE = (math.pi * TEKER_CAP_MM) / 360.0
RAD_DEG = math.pi / 180.0
ENC_TO_OM = (MM_DERECE / 147.1) * (180.0 / math.pi)

# --- BITIS ADAYI TELEMETRISI ---
BITIS_MIN_MM = 12000
BITIS_HEDEF_X = 200.0
BITIS_TOL_X = 160.0
BITIS_TOL_Y = 140.0
BITIS_TOL_YAW = 18.0

# --- YOGUN BELLEK KAYDI (KZD - kazak_analiz.py ile birebir uyumlu 19 byte) ---
KAYIT_BOY = 19
KAYIT_MAX = 5000
MOD_T = 0
MOD_K = 1
MOD_SOL = 2
MOD_SAG = 3
MOD_DUR = 4


def norm(ham, idx):
    v = int((ham - CAL_MIN[idx]) * CAL_INV[idx] + 0.5)
    if v < 0:
        return 0
    if v > 100:
        return 100
    return v


def kirp(v, alt=-100.0, ust=100.0):
    if v < alt:
        return alt
    if v > ust:
        return ust
    return v


def pack_u16(buf, off, val):
    v = int(val) & 0xFFFF
    buf[off] = v & 0xFF
    buf[off + 1] = (v >> 8) & 0xFF


def pack_i16(buf, off, val):
    v = int(val)
    if v < -32768:
        v = -32768
    elif v > 32767:
        v = 32767
    if v < 0:
        v += 65536
    buf[off] = v & 0xFF
    buf[off + 1] = (v >> 8) & 0xFF


def hex_satir(buf, bas, j, adet, kmax):
    hc = "0123456789abcdef"
    out = []
    csum = 0
    for q in range(adet):
        idx = ((bas + j + q) % kmax) * KAYIT_BOY
        for b in range(KAYIT_BOY):
            val = buf[idx + b]
            csum = (csum + val) & 0xFFFF
            out.append(hc[val >> 4])
            out.append(hc[val & 0x0F])
    return "".join(out), csum


def main():
    hub = PrimeHub()
    sol_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
    sag_m = Motor(Port.F, Direction.CLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.D)

    def sur_dc(sp, gp):
        sp = kirp(sp)
        gp = kirp(gp)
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

    hub.display.char("3")
    hub.imu.reset_heading(0)
    sol_m.reset_angle(0)
    sag_m.reset_angle(0)

    bos = -1
    if gc is not None:
        gc.collect()
        try:
            bos = gc.mem_free()
        except AttributeError:
            bos = -1
    kayit_max = KAYIT_MAX
    tampon = None
    while kayit_max >= 500:
        try:
            tampon = bytearray(kayit_max * KAYIT_BOY)
            break
        except MemoryError:
            kayit_max //= 2
    if tampon is None:
        kayit_max = 0

    pil_mv = hub.battery.voltage()
    print("KZD BELLEK", bos, kayit_max, "PIL_MV", pil_mv)

    sw = StopWatch()
    n_kayit = 0
    son_kayit_t = -KAYIT_PERIYOT_MS
    son_log = -LOG_PERIYOT_MS
    onceki_s = 0.0
    onceki_g = 0.0
    px = 0.0
    py = 0.0
    yaw_top = 0.0
    yol_son = 0
    bitis_yazildi = False

    ic_pencere = 0.0
    dis_pencere = 0.0
    turev_ic = 0.0
    turev_dis = 0.0
    son_deriv_t = 0
    hava_t0 = -1
    saha_t0 = -1
    kayip_t0 = -1
    kavsak_yol = -1000000
    yay_bit_yol = -1000000
    yay_bit_sol = None
    son_ic_siyah_t = -10000
    son_l2_t = -10000
    son_r2_t = -10000
    son_dis_siyah_t = -10000
    son_dis_sol = True
    yaw_dis_ilk = 0.0
    ortali_t0 = -1

    def guncelle():
        nonlocal onceki_s, onceki_g, px, py, bitis_yazildi, yaw_top, yol_son
        yaw_top = -hub.imu.heading()
        s = sol_m.angle()
        g = sag_m.angle()
        ds = (s - onceki_s) * MM_DERECE
        dg = (g - onceki_g) * MM_DERECE
        onceki_s = s
        onceki_g = g
        dm = 0.5 * (ds + dg)
        ang = yaw_top * RAD_DEG
        px += dm * math.cos(ang)
        py += dm * math.sin(ang)
        yol = int((abs(s) + abs(g)) * 0.5 * MM_DERECE)
        yol_son = yol
        if not bitis_yazildi and yol >= BITIS_MIN_MM:
            yw_mod = ((yaw_top % 360.0) + 540.0) % 360.0 - 180.0
            if (abs(px - BITIS_HEDEF_X) <= BITIS_TOL_X
                    and abs(py) <= BITIS_TOL_Y
                    and abs(yw_mod) <= BITIS_TOL_YAW):
                bitis_yazildi = True
                print("KZK", sw.time(), "BITIS_ADAY", int(px), int(py), int(yw_mod), 0, 0, 0, yol, int(yaw_top))
        return yol

    def kaydet(mod, l2, l1, r1, r2, sp, gp, zorla=False):
        nonlocal n_kayit, son_kayit_t
        if kayit_max <= 0:
            return
        t = sw.time()
        if not zorla and (t - son_kayit_t < KAYIT_PERIYOT_MS):
            return
        son_kayit_t = t
        off = (n_kayit % kayit_max) * KAYIT_BOY
        pack_u16(tampon, off, t)
        tampon[off + 2] = mod & 0xFF
        tampon[off + 3] = l2 & 0xFF
        tampon[off + 4] = l1 & 0xFF
        tampon[off + 5] = r1 & 0xFF
        tampon[off + 6] = r2 & 0xFF
        pack_i16(tampon, off + 7, int(sp * 10))
        pack_i16(tampon, off + 9, int(gp * 10))
        pack_i16(tampon, off + 11, int(sol_m.speed() // 10))
        pack_i16(tampon, off + 13, int(sag_m.speed() // 10))
        pack_i16(tampon, off + 15, int(yaw_top * 10))
        pack_u16(tampon, off + 17, min(yol_son, 65535))
        n_kayit += 1

    def logla(mod, l2, l1, r1, r2, sp, gp, yol, zorla=False):
        nonlocal son_log
        t = sw.time()
        if zorla or (t - son_log >= LOG_PERIYOT_MS):
            print("KZK", t, mod, l2, l1, r1, r2, int(sp * 10), int(gp * 10), yol, int(yaw_top))
            son_log = t

    try:
        while True:
            yol = guncelle()
            t = sw.time()

            if ok_dugme():
                dur()
                print("KZK", t, "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                break
            if t >= MAX_SURE_MS:
                dur()
                print("KZK", t, "DUR_SURE", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                break

            rl2 = s_l2.reflection()
            rl1 = s_l1.reflection()
            rr1 = s_r1.reflection()
            rr2 = s_r2.reflection()
            l2 = norm(rl2, 0)
            l1 = norm(rl1, 1)
            r1 = norm(rr1, 2)
            r2 = norm(rr2, 3)

            # Guvenlik 1: Havada
            if rl2 < HAVA_RAW_ESIK and rl1 < HAVA_RAW_ESIK and rr1 < HAVA_RAW_ESIK and rr2 < HAVA_RAW_ESIK:
                if hava_t0 < 0:
                    hava_t0 = t
                elif t - hava_t0 >= HAVA_MS:
                    dur()
                    logla("DUR_HAVADA", l2, l1, r1, r2, 0, 0, yol, zorla=True)
                    kaydet(MOD_DUR, l2, l1, r1, r2, 0, 0, zorla=True)
                    break
            else:
                hava_t0 = -1

            # Guvenlik 2: Saha disi
            if min(rl2, rl1, rr1, rr2) < SAHA_DISI_RAW_ESIK:
                if saha_t0 < 0:
                    saha_t0 = t
                elif t - saha_t0 >= SAHA_DISI_MS:
                    dur()
                    logla("DUR_SAHA_DISI", l2, l1, r1, r2, 0, 0, yol, zorla=True)
                    kaydet(MOD_DUR, l2, l1, r1, r2, 0, 0, zorla=True)
                    hub.speaker.beep(300, 200)
                    break
            else:
                saha_t0 = -1

            # Guvenlik 3: Uzun sure tum sensorler beyaz
            if l2 >= SIYAH_ESIK and l1 >= SIYAH_ESIK and r1 >= SIYAH_ESIK and r2 >= SIYAH_ESIK:
                if kayip_t0 < 0:
                    kayip_t0 = t
                elif t - kayip_t0 >= KAYIP_DUR_MS:
                    dur()
                    logla("DUR_KAYIP", l2, l1, r1, r2, 0, 0, yol, zorla=True)
                    kaydet(MOD_DUR, l2, l1, r1, r2, 0, 0, zorla=True)
                    hub.speaker.beep(300, 200)
                    break
            else:
                kayip_t0 = -1

            if l1 < 55 or r1 < 55:
                son_ic_siyah_t = t

            kavsak_kor = (KAVSAK_KOR_MM > 0 and yol - kavsak_yol < KAVSAK_KOR_MM)

            # 1. KAVSAK (+): Iki dis sensor de gercek siyah (<28) ve 18 ms icinde + ic cizgi taze -> tam gaz duz!
            kav_l2 = (not kavsak_kor) and (rl2 >= SAHA_DISI_RAW_ESIK) and (l2 < KAVSAK_DIS_ESIK)
            kav_r2 = (not kavsak_kor) and (rr2 >= SAHA_DISI_RAW_ESIK) and (r2 < KAVSAK_DIS_ESIK)
            if kav_l2:
                son_l2_t = t
            if kav_r2:
                son_r2_t = t
            if (not kavsak_kor) and (
                (kav_l2 and kav_r2)
                or (kav_l2 and (t - son_r2_t) <= KAVSAK_PENCERE_MS and (t - son_ic_siyah_t) <= 30)
                or (kav_r2 and (t - son_l2_t) <= KAVSAK_PENCERE_MS and (t - son_ic_siyah_t) <= 30)
            ):
                yeni_kav = (yol - kavsak_yol >= 20)
                kavsak_yol = yol
                son_dis_siyah_t = -10000
                sur_dc(KAVSAK_DC, KAVSAK_DC)
                logla("K", l2, l1, r1, r2, KAVSAK_DC, KAVSAK_DC, yol, zorla=yeni_kav)
                kaydet(MOD_K, l2, l1, r1, r2, KAVSAK_DC, KAVSAK_DC, zorla=yeni_kav)
                ic_pencere = dis_pencere = turev_ic = turev_dis = 0.0
                wait(LOOP_MS)
                continue

            # Dis sensor yon hafizasi (keskin 90S apex bosluguna girildiginde yon bilinsin; 38 ms duzde temizlenir -> GAP guvenli)
            sol_dis_siyah = (not kavsak_kor) and (rl2 >= SAHA_DISI_RAW_ESIK) and (l2 < DIS_SIYAH_ESIK)
            sag_dis_siyah = (not kavsak_kor) and (rr2 >= SAHA_DISI_RAW_ESIK) and (r2 < DIS_SIYAH_ESIK)
            if sol_dis_siyah:
                if (t - son_dis_siyah_t) > 140 or (not son_dis_sol):
                    yaw_dis_ilk = yaw_top
                son_dis_siyah_t = t
                son_dis_sol = True
                ortali_t0 = -1
            elif sag_dis_siyah:
                if (t - son_dis_siyah_t) > 140 or son_dis_sol:
                    yaw_dis_ilk = yaw_top
                son_dis_siyah_t = t
                son_dis_sol = False
                ortali_t0 = -1
            elif l2 >= DIS_BEYAZ_ESIK and r2 >= DIS_BEYAZ_ESIK and (l1 < 55 or r1 < 55):
                if ortali_t0 < 0:
                    ortali_t0 = t
                elif t - ortali_t0 >= ORTALI_TEMIZ_MS:
                    son_dis_siyah_t = -10000
            else:
                ortali_t0 = -1

            # 2. KESKIN 90S BOSLUK PIVOTU (Sadece cizgi bosluga kopunca devreye girer; 12 yuvarlak viraj ve 45/60 kesintisiz F1 akar!)
            tum_beyaz = (
                l2 >= BEYAZ_TUM_ESIK
                and l1 >= BEYAZ_TUM_ESIK
                and r1 >= BEYAZ_TUM_ESIK
                and r2 >= BEYAZ_TUM_ESIK
            )
            if (not kavsak_kor) and tum_beyaz and (t - son_dis_siyah_t) <= DIS_HAFIZA_MS:
                sol_mu = son_dis_sol
                ad = "SOL" if sol_mu else "SAG"
                kod = MOD_SOL if sol_mu else MOD_SAG
                yay_t0 = t
                yaw_bas = yaw_top
                yaw_ref = yaw_dis_ilk
                son_dis_siyah_t = -10000

                preflare = False
                preflare_kullanildi = False
                preflare_t0 = 0
                fren_bitti = False
                ic_dc = -100.0
                sp = ic_dc if sol_mu else YAY_DIS_DC
                gp = YAY_DIS_DC if sol_mu else ic_dc
                sur_dc(sp, gp)
                logla(ad + "_BAS", l2, l1, r1, r2, sp, gp, yol, zorla=True)
                kaydet(kod, l2, l1, r1, r2, sp, gp, zorla=True)

                bulundu = False
                aci_asti = False
                dugme_dur = False
                hava_dur = False
                ic_m = sol_m if sol_mu else sag_m
                dis_m = sag_m if sol_mu else sol_m
                saha_y_t0 = -1
                hava_y_t0 = -1
                l2_k, l1_k, r1_k, r2_k = l2, l1, r1, r2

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

                    dyaw = abs(yaw_top - yaw_bas)
                    dyaw_tot = abs(yaw_top - yaw_ref)
                    ayni_dis_k = l2_k if sol_mu else r2_k
                    om_imu = abs(hub.imu.angular_velocity(Axis.Z))

                    # Pontryagin Pre-Flare: dis sensor yeni cizgiyi gorunce iki tekere birden %100 tam gaz!
                    if (
                        (not preflare_kullanildi)
                        and dt_y >= YAY_MIN_MS
                        and dyaw_tot >= PREFLARE_MIN_ACI
                        and ayni_dis_k < PREFLARE_DIS_ESIK
                        and l1_k >= 68
                        and r1_k >= 68
                    ):
                        preflare = True
                        preflare_kullanildi = True
                        preflare_t0 = tn

                    if preflare:
                        if tn - preflare_t0 > PREFLARE_MAX_MS:
                            preflare = False
                        else:
                            sp = PREFLARE_IC_DC if sol_mu else PREFLARE_DIS_DC
                            gp = PREFLARE_DIS_DC if sol_mu else PREFLARE_IC_DC
                            sur_dc(sp, gp)
                    if not preflare:
                        v_i = ic_m.speed()
                        v_d = dis_m.speed()
                        om_enc = abs(v_d - v_i) * ENC_TO_OM
                        if not fren_bitti:
                            if v_i <= (V_IC_MIN_DEG + 260.0) or dt_y >= 45 or (om_enc >= TCS_MIN_ENC_OM and om_imu < TCS_ALT_ORAN * om_enc):
                                fren_bitti = True
                                ic_dc = YAY_KES_IC_MIN if (om_enc < TCS_MIN_ENC_OM or om_imu >= TCS_ALT_ORAN * om_enc) else 0.0
                        if fren_bitti:
                            if v_i < V_IC_MIN_DEG:
                                ic_dc = 0.0
                            elif om_enc >= TCS_MIN_ENC_OM:
                                oran = om_imu / om_enc
                                if oran < TCS_ALT_ORAN:
                                    ic_dc = min(0.0, ic_dc + 14.0)
                                elif oran > TCS_UST_ORAN:
                                    ic_dc = max(YAY_KES_IC_MIN, ic_dc - 8.0)
                            else:
                                ic_dc = YAY_KES_IC_MIN
                        sp = ic_dc if sol_mu else YAY_DIS_DC
                        gp = YAY_DIS_DC if sol_mu else ic_dc
                        sur_dc(sp, gp)

                    kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp)

                    bit_esik = YAY_BIT_SIYAH if dyaw >= 20.0 else SIYAH_ESIK
                    if dt_y >= YAY_MIN_MS and dyaw >= YAY_MIN_ACI and (l1_k < bit_esik or r1_k < bit_esik):
                        logla(ad + "_BIT", l2_k, l1_k, r1_k, r2_k, sp, gp, yol, zorla=True)
                        kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp, zorla=True)
                        bulundu = True
                        break
                    if dyaw >= YAY_MAX_ACI:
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

                if aci_asti:
                    logla(ad + "_ACI", l2_k, l1_k, r1_k, r2_k, GECIS_DC, GECIS_DC, yol, zorla=True)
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
                        if rl2_k < HAVA_RAW_ESIK and rl1_k < HAVA_RAW_ESIK and rr1_k < HAVA_RAW_ESIK and rr2_k < HAVA_RAW_ESIK:
                            if hava_g_t0 < 0:
                                hava_g_t0 = tn
                            elif tn - hava_g_t0 >= HAVA_MS:
                                hava_dur = True
                                break
                        else:
                            hava_g_t0 = -1
                        if l1_k < SIYAH_ESIK or r1_k < SIYAH_ESIK:
                            bulundu = True
                            break

                    if not bulundu and not dugme_dur and not hava_dur and GERI_DON_ACI > 0:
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

                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break
                    if hava_dur:
                        dur()
                        logla("DUR_HAVADA", l2_k, l1_k, r1_k, r2_k, 0, 0, yol, zorla=True)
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

                # Pre-flare kullanildiysa sifir fren; kullanilmadiysa 16 ms kisa esitleme
                if (not aci_asti) and (not preflare_kullanildi) and CIKIS_MAX_MS > 0:
                    cik_t0 = sw.time()
                    sp_c = CIKIS_IC_DC if sol_mu else CIKIS_DIS_DC
                    gp_c = CIKIS_DIS_DC if sol_mu else CIKIS_IC_DC
                    while sw.time() - cik_t0 < CIKIS_MAX_MS:
                        if ic_m.speed() >= dis_m.speed() * CIKIS_HIZ_ORAN or abs(hub.imu.angular_velocity(Axis.Z)) < CIKIS_OMEGA_DUR:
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
                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break

                ic_pencere = dis_pencere = turev_ic = turev_dis = 0.0
                yay_bit_yol = yol
                yay_bit_sol = sol_mu
                continue

            # 3. F1 SUREKLI 4-SENSOR SURUS (DUZLUK + 12 YUVARLAK R=100mm VIRAJ + 45/60 + GAP)
            bl2 = (DIS_BEYAZ_TABAN - l2) if (l2 < DIS_BEYAZ_TABAN and not kavsak_kor) else 0
            br2 = (DIS_BEYAZ_TABAN - r2) if (r2 < DIS_BEYAZ_TABAN and not kavsak_kor) else 0
            if yay_bit_sol is not None and (yol - yay_bit_yol) < YAY_SONRASI_KOR_MM:
                if yay_bit_sol:
                    br2 = 0
                else:
                    bl2 = 0

            err_ic = l1 - r1
            if abs(err_ic) <= OLU_BANT and bl2 == 0 and br2 == 0:
                err_ic = 0
            err_dis = br2 - bl2

            if t - son_deriv_t >= DERIV_DT_MS:
                turev_ic = err_ic - ic_pencere
                raw_td = err_dis - dis_pencere
                # Tek yonlu dis turev: sadece viraj girisinde vur, cikista dis tekeri frenleme!
                turev_dis = raw_td if abs(err_dis) > abs(dis_pencere) else 0.0
                ic_pencere = err_ic
                dis_pencere = err_dis
                son_deriv_t = t

            virajda = (bl2 > 6 or br2 > 6)
            omega = hub.imu.angular_velocity(Axis.Z)
            if virajda:
                g_terim = K_GYRO_VIRAJ * omega
            else:
                g_terim = kirp(K_GYRO_DUZ * omega, -GYRO_CAP, GYRO_CAP)

            duzelt = KP_IC * err_ic + KD_IC * turev_ic + KP_DIS * err_dis + KD_DIS * turev_dis + g_terim
            duzelt = kirp(duzelt, -MAX_DUZ_DC, MAX_DUZ_DC)

            f1_akis = (abs(omega) >= F1_OM_ESIK)
            if duzelt >= 0.0:
                sp = DUZ_MAX_DC
                gp = kirp(DUZ_MAX_DC - duzelt)
                if f1_akis and gp < F1_MIN_DC:
                    gp = F1_MIN_DC
            else:
                gp = DUZ_MAX_DC
                sp = kirp(DUZ_MAX_DC + duzelt)
                if f1_akis and sp < F1_MIN_DC:
                    sp = F1_MIN_DC

            sur_dc(sp, gp)
            kaydet(MOD_T, l2, l1, r1, r2, sp, gp)
            logla("T", l2, l1, r1, r2, sp, gp, yol)
            wait(LOOP_MS)

    finally:
        dur()
        if kayit_max > 0 and n_kayit > 0:
            toplam = n_kayit if n_kayit < kayit_max else kayit_max
            bas = 0 if n_kayit < kayit_max else (n_kayit % kayit_max)
            print("KZD BAS", toplam, KAYIT_BOY)
            paket = 5
            i = 0
            j = 0
            while j < toplam:
                adet = paket if (j + paket <= toplam) else (toplam - j)
                hx, cs = hex_satir(tampon, bas, j, adet, kayit_max)
                print("KZD", i, hx, "%04x" % cs)
                i += 1
                j += adet
                wait(18)
            print("KZD SON", i)


if __name__ == "__main__":
    main()
