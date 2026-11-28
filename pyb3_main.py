# Fast LEGO Follower - Pybricks v4.1.3 (PYB-3 / Bogazici 4 - v5.2 Lazer PD + Kazak Kose + Sifir Negatif PWM)
# Taban: v4.6 lazer 4-sensor PD (1.7 deg) + v5.0 Kazak dis-sensor kose mimarisi (GAP'ta sifir donus!)
# Sol motor: Port F (CLOCKWISE), Sag motor: Port E (COUNTERCLOCKWISE), 88 mm teker.
# Sensorler soldan saga: D (L2), A (L1), B (R1), C (R2), tek hizada (+104 mm).
# Rota hafizasi YOK: tum kurallar genel ve iki yonde (CCW / CW) tam simetriktir.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis, Button, Icon
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch
import umath as math

try:
    import gc
except ImportError:
    gc = None

# --- KALIBRASYON (pyb3_oto_kalibre.py olcumu, 0=siyah, 100=beyaz) ---
CAL_MIN = (13.5, 14.0, 13.9, 13.7)
CAL_MAX = (99.3, 99.5, 99.6, 99.5)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

# --- HIZ VE PWM AYARLARI (0..100 % SIFIR NEGATIF PWM, voltaj dengeli) [v5.2] ---
REF_PIL_MV = 7250.0      # 7200..8400 mV arasi ayni fiziksel hiz
TEMEL_DC = 56.0          # Duzluk hedef PWM (7250 mV referansinda)
VIRAJ_DC = 46.0          # Viraj ici sakin hedef PWM
KAVSAK_DC = 60.0         # Kavsak (+) gecis PWM

# --- v4.6 AKICI 4-SENSOR LAZER PD (sifir yilanlama) ---
SIYAH_BEYAZ_SINIR = 82
KP_LIN = 8.5
KP_QUAD = 4.6
KD = 4.0
K_GYRO = 0.10
K_GYRO_BOS = 0.08
GYRO_CAP_BOS = 10.0
SLEW_DUZ = 9.0

# --- NORMALIZE SENSOR ESIKLERI (0=siyah, 100=beyaz) ---
SIYAH_ESIK = 45
YAY_BIT_SIYAH = 55
IC_BEYAZ_ESIK = 68
DIS_SIYAH_ESIK = 34
DIS_BEYAZ_ESIK = 68
KAVSAK_IPTAL_ESIK = 55

# --- HAM (RAW) GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_ESIK = 86
KAYIP_DUR_MS = 2600
MAX_SURE_MS = 55000

# --- KAZAK KOSE DONUSU (SIFIR NEGATIF PWM) ---
YAY_DIS_DC = 58.0        # Daha net ve hizli donus (7250 mV referansinda)
YAY_IC_NORMAL_DC = 4.0   # Cok hafif akis (sifir patinaj, sifir ters PWM)
YAY_IC_KESKIN_DC = 0.0   # motor.brake()

CIKIS_MAX_MS = 45
CIKIS_IC_DC = 62.0
CIKIS_DIS_DC = 14.0
CIKIS_HIZ_ORAN = 0.55
CIKIS_OMEGA_DUR = 85.0

YAY_MIN_MS = 32
YAY_MIN_ACI = 10.0
YAY_ZORLA_ACI = 20.0
YAY_DIS_CIKIS_ESIK = 45
YAY_DIS_ZORLA_ACI = 52.0
YAY_MAX_ACI = 105.0
YAY_MAX_ACI_KESKIN = 135.0
YAY_MAX_MS = 1400

# --- KAVSAK (+) VE ARDISIK KOSE KORUMALARI ---
KAVSAK_IPTAL_MS = 42
KAVSAK_KOR_MM = 35
YAY_SONRASI_KOR_MM = 45  # 3. kosu 27.61s (38 mm) ters donusunu onler!

# --- ACI SINIRI SONRASI TOPARLAMA ---
GECIS_DC = 48.0
GECIS_MAX_MM = 280
GECIS_MAX_MS = 1200

# --- DONGU VE KAYIT ---
LOOP_MS = 2
DERIV_DT_MS = 10
KAYIT_PERIYOT_MS = 10
LOG_PERIYOT_MS = 50

# --- BANTSIZ BITIS GOZLEMI ---
BITIS_MIN_MM = 12000
BITIS_HEDEF_X = 200.0
BITIS_TOL_X = 160.0
BITIS_TOL_Y = 140.0
BITIS_TOL_YAW = 18.0

# --- YOGUN KAYIT ("<HB4BhhhhhH", 19 bayt) ---
KAYIT_BOY = 19
KAYIT_MAX = 5000
BELLEK_PAY = 28000
DOKUM_SATIR = 5
DOKUM_ARA_MS = 35
MOD_T, MOD_K, MOD_SOL, MOD_SAG, MOD_DUR = 0, 1, 2, 3, 4
DISLI_ORAN = 28.0 / 20.0
MM_DERECE = (3.14159265 * 88.0 / 360.0) * DISLI_ORAN
RAD_DEG = 3.14159265 / 180.0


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


def pack_u16(buf, off, v):
    v = int(v) & 0xFFFF
    buf[off] = v & 0xFF
    buf[off + 1] = (v >> 8) & 0xFF


def pack_i16(buf, off, v):
    v = int(v)
    if v > 32767:
        v = 32767
    elif v < -32768:
        v = -32768
    v &= 0xFFFF
    buf[off] = v & 0xFF
    buf[off + 1] = (v >> 8) & 0xFF


def hex_parca(buf, bas, kmax, j, k):
    hex_chars = "0123456789abcdef"
    out = []
    csum = 0
    for q in range(k):
        idx = ((bas + j + q) % kmax) * KAYIT_BOY
        for b in range(KAYIT_BOY):
            val = buf[idx + b]
            csum = (csum + val) & 0xFFFF
            out.append(hex_chars[val >> 4])
            out.append(hex_chars[val & 0x0F])
    return "".join(out), csum


def main():
    hub = PrimeHub()
    sol_m = Motor(Port.F, Direction.CLOCKWISE)
    sag_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
    s_l2 = ColorSensor(Port.D)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.C)

    sp_f = 0.0
    gp_f = 0.0

    def sur_dc(sp, gp, yumusak=False):
        nonlocal sp_f, gp_f
        if sp < 0.0:
            sp = 0.0
        elif sp > 100.0:
            sp = 100.0
        if gp < 0.0:
            gp = 0.0
        elif gp > 100.0:
            gp = 100.0
        if yumusak:
            sp_f += kirp(sp - sp_f, SLEW_DUZ)
            gp_f += kirp(gp - gp_f, SLEW_DUZ)
        else:
            sp_f = sp
            gp_f = gp
        if sp_f < 2.0 and sp == 0.0:
            sol_m.brake()
        else:
            sol_m.dc(sp_f)
        if gp_f < 2.0 and gp == 0.0:
            sag_m.brake()
        else:
            sag_m.dc(gp_f)

    def dur():
        nonlocal sp_f, gp_f
        sp_f = 0.0
        gp_f = 0.0
        sol_m.brake()
        sag_m.brake()

    def ok_dugme():
        p = hub.buttons.pressed()
        return (Button.LEFT in p) or (Button.RIGHT in p)

    hub.display.char("5")
    hub.speaker.beep(880, 100)

    hub.imu.reset_heading(0)
    sol_m.reset_angle(0)
    sag_m.reset_angle(0)
    wait(100)

    bos = 100000
    if gc is not None:
        gc.collect()
        if hasattr(gc, "mem_free"):
            bos = gc.mem_free()
    kayit_max = max(0, min(KAYIT_MAX, (bos - BELLEK_PAY) // KAYIT_BOY))
    tampon = bytearray(kayit_max * KAYIT_BOY)
    pil_mv = hub.battery.voltage()
    volt_k = REF_PIL_MV / max(6800.0, min(8600.0, float(pil_mv)))
    temel_dc = TEMEL_DC * volt_k
    viraj_dc = VIRAJ_DC * volt_k
    kavsak_dc = KAVSAK_DC * volt_k
    yay_dis_dc = YAY_DIS_DC * volt_k
    yay_ic_norm_dc = YAY_IC_NORMAL_DC * volt_k
    yay_ic_keskin_dc = YAY_IC_KESKIN_DC * volt_k
    cikis_ic_dc = CIKIS_IC_DC * volt_k
    cikis_dis_dc = CIKIS_DIS_DC * volt_k
    gecis_dc = GECIS_DC * volt_k
    print("KZD BELLEK", bos, kayit_max, "PIL_MV", pil_mv)
    n_kayit = 0

    sw = StopWatch()
    son_log = -LOG_PERIYOT_MS
    son_kayit_t = -KAYIT_PERIYOT_MS
    son_dt = 0

    pos_onceki = 0.0
    dpos = 0.0
    dc_hiz = temel_dc

    onceki_s = 0
    onceki_g = 0
    px = 0.0
    py = 0.0
    bitis_yazildi = False
    yol_son = 0
    yaw_top = 0.0

    hava_t0 = -1
    saha_t0 = -1
    kayip_t0 = -1
    kavsak_yol = -1000000
    yay_bit_yol = -1000000
    yay_bit_sol = None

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
        vs = int(sol_m.speed() // 10)
        vg = int(sag_m.speed() // 10)
        off = (n_kayit % kayit_max) * KAYIT_BOY
        pack_u16(tampon, off, t)
        tampon[off + 2] = mod & 0xFF
        tampon[off + 3] = l2 & 0xFF
        tampon[off + 4] = l1 & 0xFF
        tampon[off + 5] = r1 & 0xFF
        tampon[off + 6] = r2 & 0xFF
        pack_i16(tampon, off + 7, int(sp * 10))
        pack_i16(tampon, off + 9, int(gp * 10))
        pack_i16(tampon, off + 11, vs)
        pack_i16(tampon, off + 13, vg)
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

            if l2 >= KAYIP_ESIK and l1 >= KAYIP_ESIK and r1 >= KAYIP_ESIK and r2 >= KAYIP_ESIK:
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

            sol_dis_siyah = (rl2 >= SAHA_DISI_RAW_ESIK) and (l2 < DIS_SIYAH_ESIK)
            sag_dis_siyah = (rr2 >= SAHA_DISI_RAW_ESIK) and (r2 < DIS_SIYAH_ESIK)

            # 1. KAVSAK (+): Iki dis sensor siyah -> duz gec
            if sol_dis_siyah and sag_dis_siyah:
                yeni_kav = (yol - kavsak_yol >= 20)
                kavsak_yol = yol
                sur_dc(kavsak_dc, kavsak_dc)
                logla("K", l2, l1, r1, r2, sp_f, gp_f, yol, zorla=yeni_kav)
                kaydet(MOD_K, l2, l1, r1, r2, sp_f, gp_f, zorla=yeni_kav)
                dpos = 0.0
                wait(LOOP_MS)
                continue

            if KAVSAK_KOR_MM > 0 and yol - kavsak_yol < KAVSAK_KOR_MM:
                sol_dis_siyah = sag_dis_siyah = False
            if YAY_SONRASI_KOR_MM > 0 and yay_bit_sol is not None and yol - yay_bit_yol < YAY_SONRASI_KOR_MM:
                if yay_bit_sol:
                    sag_dis_siyah = False
                else:
                    sol_dis_siyah = False

            donus_baslat = None
            if sol_dis_siyah or sag_dis_siyah:
                donus_baslat = sol_dis_siyah

            # 2. KAZAK KOSE DONUSU (SIFIR NEGATIF PWM)
            if donus_baslat is not None:
                sol_mu = donus_baslat
                ad = "SOL" if sol_mu else "SAG"
                kod = MOD_SOL if sol_mu else MOD_SAG
                yay_t0 = t
                yaw_bas = yaw_top

                ayni_ic = l1 if sol_mu else r1
                keskin = (ayni_ic < SIYAH_ESIK)
                aci_sinir = YAY_MAX_ACI_KESKIN if keskin else YAY_MAX_ACI
                ic_birakti = (l1 >= IC_BEYAZ_ESIK and r1 >= IC_BEYAZ_ESIK)
                dis_birakti = ((l2 if sol_mu else r2) >= DIS_BEYAZ_ESIK)

                ic_d = yay_ic_keskin_dc if keskin else yay_ic_norm_dc
                sp = ic_d if sol_mu else yay_dis_dc
                gp = yay_dis_dc if sol_mu else ic_d
                sur_dc(sp, gp)
                logla(ad + "_BAS", l2, l1, r1, r2, sp_f, gp_f, yol, zorla=True)
                kaydet(kod, l2, l1, r1, r2, sp_f, gp_f, zorla=True)

                bulundu = False
                aci_asti = False
                kavsak_iptal = False
                dugme_dur = False
                hava_dur = False
                ic_m = sol_m if sol_mu else sag_m
                dis_m = sag_m if sol_mu else sol_m
                saha_y_t0 = -1
                hava_y_t0 = -1
                l2_k, l1_k, r1_k, r2_k = l2, l1, r1, r2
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

                    if dt_y <= KAVSAK_IPTAL_MS:
                        karsi_raw = rr2_k if sol_mu else rl2_k
                        karsi_n = r2_k if sol_mu else l2_k
                        if karsi_raw >= SAHA_DISI_RAW_ESIK and karsi_n < KAVSAK_IPTAL_ESIK and (l1_k < 70 or r1_k < 70):
                            kavsak_iptal = True
                            break
                        if not keskin and dt_y <= 25:
                            if (l1_k if sol_mu else r1_k) < SIYAH_ESIK:
                                keskin = True
                                aci_sinir = YAY_MAX_ACI_KESKIN

                    if l1_k >= IC_BEYAZ_ESIK and r1_k >= IC_BEYAZ_ESIK:
                        ic_birakti = True
                    ayni_dis_k = l2_k if sol_mu else r2_k
                    if ayni_dis_k >= DIS_BEYAZ_ESIK:
                        dis_birakti = True

                    dyaw = abs(yaw_top - yaw_bas)
                    ic_d = yay_ic_keskin_dc if keskin else yay_ic_norm_dc
                    sp = ic_d if sol_mu else yay_dis_dc
                    gp = yay_dis_dc if sol_mu else ic_d
                    sur_dc(sp, gp)
                    kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp_f, gp_f)

                    dis_temiz = (ayni_dis_k >= YAY_DIS_CIKIS_ESIK) or (dyaw >= YAY_DIS_ZORLA_ACI)
                    bit_esik = YAY_BIT_SIYAH if dyaw >= 25.0 else SIYAH_ESIK
                    cift_ic_yakala = ic_birakti and dis_birakti and dt_y >= 24 and dyaw >= 2.0 and l1_k < 38 and r1_k < 38
                    cikabilir = (dt_y >= YAY_MIN_MS) and (dyaw >= YAY_MIN_ACI) and dis_temiz and (ic_birakti or dyaw >= YAY_ZORLA_ACI)
                    if cift_ic_yakala or (cikabilir and (l1_k < bit_esik or r1_k < bit_esik)):
                        logla(ad + "_BIT", l2_k, l1_k, r1_k, r2_k, sp_f, gp_f, yol, zorla=True)
                        kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp_f, gp_f, zorla=True)
                        bulundu = True
                        break

                    if aci_sinir > 0 and dyaw >= aci_sinir:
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
                    sur_dc(kavsak_dc, kavsak_dc)
                    logla("K_IPTAL", l2_k, l1_k, r1_k, r2_k, sp_f, gp_f, yol, zorla=True)
                    kaydet(MOD_K, l2_k, l1_k, r1_k, r2_k, sp_f, gp_f, zorla=True)
                    dpos = 0.0
                    continue

                if aci_asti:
                    logla(ad + "_ACI", l2_k, l1_k, r1_k, r2_k, gecis_dc, gecis_dc, yol, zorla=True)
                    yol_g = yol
                    gecis_t0 = sw.time()
                    hava_g_t0 = -1
                    while yol - yol_g < GECIS_MAX_MM and sw.time() - gecis_t0 < GECIS_MAX_MS:
                        sur_dc(gecis_dc, gecis_dc)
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
                        kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, sp_f, gp_f)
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

                # Donus cikisi yumusak hiz esitleme (sifir negatif PWM)
                karsi_ic_tetik = ((r1_k < bit_esik) if sol_mu else (l1_k < bit_esik)) and ((l1_k if sol_mu else r1_k) >= bit_esik)
                cik_sinir = 0 if dyaw < 68.0 else (8 if karsi_ic_tetik else CIKIS_MAX_MS)
                if not aci_asti and cik_sinir > 0:
                    cik_t0 = sw.time()
                    sp_c = cikis_ic_dc if sol_mu else cikis_dis_dc
                    gp_c = cikis_dis_dc if sol_mu else cikis_ic_dc
                    while sw.time() - cik_t0 < cik_sinir:
                        v_ic = ic_m.speed()
                        v_dis = dis_m.speed()
                        if v_ic >= v_dis * CIKIS_HIZ_ORAN or abs(hub.imu.angular_velocity(Axis.Z)) < CIKIS_OMEGA_DUR:
                            break
                        sur_dc(sp_c, gp_c)
                        wait(LOOP_MS)
                        yol = guncelle()
                        rl2_k = s_l2.reflection()
                        rl1_k = s_l1.reflection()
                        rr1_k = s_r1.reflection()
                        rr2_k = s_r2.reflection()
                        l2_k = norm(rl2_k, 0)
                        l1_k = norm(rl1_k, 1)
                        r1_k = norm(rr1_k, 2)
                        r2_k = norm(rr2_k, 3)
                        kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, sp_f, gp_f)
                        if ok_dugme():
                            dugme_dur = True
                            break
                        if (l2_k if sol_mu else r2_k) < DIS_SIYAH_ESIK:
                            break
                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break

                pos_onceki = -1.0 if l1_k < r1_k else (1.0 if r1_k < l1_k else 0.0)
                dpos = 0.0
                dc_hiz = temel_dc
                son_dt = sw.time()
                yay_bit_yol = yol
                yay_bit_sol = sol_mu
                continue

            # 3. DUZ CIZGI: v4.6 AKICI 4-SENSOR LAZER PD + K_GYRO_BOS
            b0 = max(0, SIYAH_BEYAZ_SINIR - l2)
            b1 = max(0, SIYAH_BEYAZ_SINIR - l1)
            b2 = max(0, SIYAH_BEYAZ_SINIR - r1)
            b3 = max(0, SIYAH_BEYAZ_SINIR - r2)
            bsum = b0 + b1 + b2 + b3
            omega = hub.imu.angular_velocity(Axis.Z)

            if bsum == 0:
                dpos = 0.0
                duz = kirp(K_GYRO_BOS * omega, GYRO_CAP_BOS)
                dc_hiz = min(temel_dc, dc_hiz + 1.0)
                sur_dc(dc_hiz + duz, dc_hiz - duz, yumusak=True)
            else:
                denom = bsum if bsum >= 55 else 55
                pos = (-3.0 * b0 - 1.0 * b1 + 1.0 * b2 + 3.0 * b3) / denom
                if t - son_dt >= DERIV_DT_MS:
                    dpos = pos - pos_onceki
                    pos_onceki = pos
                    son_dt = t
                ap = abs(pos)
                hedef_hiz = temel_dc - (temel_dc - viraj_dc) * min(1.0, ap / 2.4)
                dc_hiz += kirp(hedef_hiz - dc_hiz, 2.0)
                p_terim = KP_LIN * pos + KP_QUAD * pos * ap + KD * dpos
                g_cap = 10.0 if ap < 0.8 else 14.0
                duzeltme = p_terim + kirp(K_GYRO * omega, g_cap)
                sur_dc(dc_hiz + duzeltme, dc_hiz - duzeltme, yumusak=True)

            logla("T", l2, l1, r1, r2, sp_f, gp_f, yol)
            kaydet(MOD_T, l2, l1, r1, r2, sp_f, gp_f)
            wait(LOOP_MS)
    finally:
        dur()

    hub.display.icon(Icon.HAPPY)
    if kayit_max > 0:
        adet = min(n_kayit, kayit_max)
        bas = n_kayit % kayit_max if n_kayit > kayit_max else 0
        print("KZD BAS", adet, KAYIT_BOY)
        j = 0
        no = 0
        while j < adet:
            k = min(DOKUM_SATIR, adet - j)
            hx, csum = hex_parca(tampon, bas, kayit_max, j, k)
            print("KZD", no, hx, "%04x" % csum)
            j += k
            no += 1
            wait(DOKUM_ARA_MS)
        print("KZD SON", no)
    hub.speaker.beep(1046, 200)
    sol_m.stop()
    sag_m.stop()
    print("KZD BEKLE")
    piksel_acik = False
    while True:
        piksel_acik = not piksel_acik
        if hasattr(hub.display, "pixel"):
            hub.display.pixel(2, 2, 40 if piksel_acik else 5)
        wait(500)


main()
