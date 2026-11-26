# Fast LEGO Follower - Pybricks v4.1.3 (PYB-3 / Bogazici 4 - v4.4 Sifir-Ters-Darbe Akici 4-Sensor Kontrol)
# Dip-dibe 4 sensor (+-12 / +-36 mm) icin sifir negatif PWM, sifir cikis balyozu, kademeli 4-sensor PD!
# pyb-3 donanimi (dogrulanmis):
#   Sol motor Port F (CLOCKWISE), Sag motor Port E (COUNTERCLOCKWISE), 1.40x (28T->20T), 88 mm teker
#   Sensorler soldan saga: D (L2), A (L1), B (R1), C (R2), tek hizada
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

# --- KALIBRASYON (26 Kas 2026 pyb3_oto_kalibre.py olcumu, 0=siyah, 100=beyaz) ---
# Sira: L2(D), L1(A), R1(B), R2(C)
CAL_MIN = (13.5, 14.0, 13.9, 13.7)
CAL_MAX = (99.3, 99.5, 99.6, 99.5)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

# --- AKICI 4-SENSOR HIZ VE KONTROL AYARLARI [pyb3 v4.4: sifir negatif PWM + voltaj dengeli sakin PD] ---
REF_PIL_MV = 7250.0      # Referans pil gerilimi (7200..8400 mV arasi ayni fiziksel hiz)
TEMEL_DC = 58.0          # Duzluk hedef PWM (7250 mV referansinda)
VIRAJ_DC = 44.0          # Viraj ici yumusak hedef PWM
KAVSAK_DC = 56.0         # Kavsak (+) gecis PWM
KOSE_DIS_DC = 50.0       # Keskin 90S dis teker PWM (tasma yapmayan sakin hiz)
KOSE_IC_DC = 0.0         # Keskin 90S ic teker (brake, sifir patinaj, sifir ters darbe)

KP_LIN = 7.5             # Ic sensor (|pos|~1) yumusak duzluk kazanci (tirtil zikzak YOK!)
KP_QUAD = 4.2            # Dis sensor (|pos|~2..3) kademeli viraj kazanci (yuvarlak virajda akici yay)
KD = 4.0                 # 10 ms pencereli yumusak turev
K_GYRO = 0.10            # Cizgi uzerinde sakin jiroskop sonumleme
K_GYRO_BOS = 0.08        # 4 sensor beyazken (olu bolge / GAP) sakin dogrultma
GYRO_CAP_BOS = 10.0      # 4 sensor beyazken tavan (kendi kendine salinim YOK!)
SLEW = 8.0               # Her adimda yumusak degisim -> sifir ani sicrama / sifir epilepsi!

# --- SENSOR VE KOSE ESIKLERI ---
SIYAH_BEYAZ_SINIR = 82   # Beyaz zemin 85-99 gurultusu tamamen 0 olur
KAVSAK_KOR_MM = 50       # Kavsak sonrasi koruma mesafesi (mm)
KOSE_HAFIZA_MM = 55      # Dis sensor gorup cizgi kaybolursa keskin 90S arama mesafesi
KOSE_IPTAL_MS = 35       # Ilk 35 ms karsi dis + iki ic siyahsa kavsak iptali
KOSE_MIN_MS = 45
KOSE_MIN_ACI = 18.0
KOSE_KARSI_IC_ACI = 38.0
KOSE_MAX_ACI = 125.0
KOSE_MAX_MS = 1200

# --- HAM GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_ESIK = 85
KAYIP_DUR_MS = 2200
MAX_SURE_MS = 55000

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

# --- YOGUN KAYIT (scripts/kazak_analiz.py "<HB4BhhhhhH", 19 bayt) ---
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

    def sur_yumusak(sp, gp):
        nonlocal sp_f, gp_f
        if sp < 0.0:
            sp = 0.0
        elif sp > 100.0:
            sp = 100.0
        if gp < 0.0:
            gp = 0.0
        elif gp > 100.0:
            gp = 100.0
        sp_f += kirp(sp - sp_f, SLEW)
        gp_f += kirp(gp - gp_f, SLEW)
        if sp_f < 3.0 and sp == 0.0:
            sol_m.brake()
        else:
            sol_m.dc(sp_f)
        if gp_f < 3.0 and gp == 0.0:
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

    hub.display.char("4")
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
    kose_dis_dc = KOSE_DIS_DC * volt_k
    print("KZD BELLEK", bos, kayit_max, "PIL_MV", pil_mv)
    n_kayit = 0

    sw = StopWatch()
    son_log = -LOG_PERIYOT_MS
    son_kayit_t = -KAYIT_PERIYOT_MS
    son_dt = 0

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

    pos_onceki = 0.0
    dpos = 0.0
    kavsak_yol = -100000
    kav_son_yon = 0
    kose_yon = 0        # -1 = SOL, +1 = SAG, 0 = yok
    kose_yol = -100000
    kose_mod = 0        # 0 = akici 4-sensor PD, -1 = SOL 90S, +1 = SAG 90S
    kose_yaw0 = 0.0
    kose_t0 = 0
    ayni_ic_gordu = False
    dc_hiz = temel_dc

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

            if kose_mod == 0 and l2 >= KAYIP_ESIK and l1 >= KAYIP_ESIK and r1 >= KAYIP_ESIK and r2 >= KAYIP_ESIK:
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

            b0 = max(0, SIYAH_BEYAZ_SINIR - l2)
            b1 = max(0, SIYAH_BEYAZ_SINIR - l1)
            b2 = max(0, SIYAH_BEYAZ_SINIR - r1)
            b3 = max(0, SIYAH_BEYAZ_SINIR - r2)
            bsum = b0 + b1 + b2 + b3
            omega = hub.imu.angular_velocity(Axis.Z)

            # 1. KAVSAK (+): yalniz kose donusu disindayken iki dis + iki ic siyahsa duz gec
            if kose_mod == 0 and l2 < 42 and r2 < 42 and l1 < 60 and r1 < 60:
                if yol - kavsak_yol >= 35:
                    kav_son_yon = kose_yon
                kose_yon = 0
                yeni_kav = (yol - kavsak_yol >= 35)
                kavsak_yol = yol
                sur_yumusak(kavsak_dc, kavsak_dc)
                logla("K", l2, l1, r1, r2, sp_f, gp_f, yol, zorla=yeni_kav)
                kaydet(MOD_K, l2, l1, r1, r2, sp_f, gp_f, zorla=yeni_kav)
                wait(LOOP_MS)
                continue

            kavsak_kor = (yol - kavsak_yol < KAVSAK_KOR_MM)

            # 2. KESKIN KOSE DONUSU (tek akici donus, sifir ters darbe!)
            if kose_mod != 0:
                dyaw = abs(yaw_top - kose_yaw0)
                dt_k = t - kose_t0
                karsi_dis = r2 if kose_mod < 0 else l2
                if dt_k <= KOSE_IPTAL_MS and karsi_dis < 42 and l1 < 55 and r1 < 55:
                    kav_son_yon = kose_mod
                    kose_mod = 0
                    kose_yon = 0
                    kavsak_yol = yol
                    sur_yumusak(kavsak_dc, kavsak_dc)
                    logla("K_IPTAL", l2, l1, r1, r2, sp_f, gp_f, yol, zorla=True)
                    kaydet(MOD_K, l2, l1, r1, r2, sp_f, gp_f, zorla=True)
                    wait(LOOP_MS)
                    continue

                ayni_ic = l1 if kose_mod < 0 else r1
                karsi_ic = r1 if kose_mod < 0 else l1
                ayni_dis = l2 if kose_mod < 0 else r2
                if dyaw >= 10.0 and ayni_ic < 42:
                    ayni_ic_gordu = True

                bitti = False
                # Ayni taraf dis temizse (cizgi disa degil ice geliyor), ayni ic sensor 8 deg'de bile temiz cikis verir!
                if dt_k >= 35 and dyaw >= 8.0 and ayni_dis >= 65 and ayni_ic < 42:
                    bitti = True
                elif dt_k >= KOSE_MIN_MS and dyaw >= KOSE_MIN_ACI and (ayni_dis >= 45 or dyaw >= 55.0):
                    if ayni_ic < 42 or ((ayni_ic_gordu or dyaw >= KOSE_KARSI_IC_ACI) and karsi_ic < 42):
                        bitti = True
                if bitti or dyaw >= KOSE_MAX_ACI or dt_k >= KOSE_MAX_MS:
                    ad = "SOL_BIT" if kose_mod < 0 else "SAG_BIT"
                    kod = MOD_SOL if kose_mod < 0 else MOD_SAG
                    logla(ad, l2, l1, r1, r2, sp_f, gp_f, yol, zorla=True)
                    kaydet(kod, l2, l1, r1, r2, sp_f, gp_f, zorla=True)
                    kose_mod = 0
                    kose_yon = 0
                    pos_onceki = -1.0 if l1 < r1 else 1.0
                    dpos = 0.0
                    dc_hiz = viraj_dc
                    continue

                if kose_mod < 0:
                    sur_yumusak(KOSE_IC_DC, kose_dis_dc)
                    kaydet(MOD_SOL, l2, l1, r1, r2, sp_f, gp_f)
                else:
                    sur_yumusak(kose_dis_dc, KOSE_IC_DC)
                    kaydet(MOD_SAG, l2, l1, r1, r2, sp_f, gp_f)
                wait(LOOP_MS)
                continue

            # 3. Dis sensor hafizasi (sadece keskin 90S cizgi kaybinda devreye girer)
            # Ic sensor cizgiyi gordugu an eski dis sensor hafizasi ANINDA silinir!
            if not kavsak_kor:
                if l2 < 42 and r2 > 72:
                    kose_yon = -1
                    kose_yol = yol
                elif r2 < 42 and l2 > 72:
                    kose_yon = 1
                    kose_yol = yol
                elif (l1 < 55 or r1 < 55) and l2 > 70 and r2 > 70:
                    kose_yon = 0
                    kav_son_yon = 0

            # 4. Tum sensorler beyaz: son 55 mm'de dis sensor gorduyse keskin koseye gir; degilse duz/GAP ak!
            if bsum == 0:
                if kose_yon != 0 and (yol - kose_yol <= KOSE_HAFIZA_MM):
                    kose_mod = kose_yon
                    kose_yaw0 = yaw_top
                    kose_t0 = t
                    ayni_ic_gordu = False
                    ad = "SOL_BAS" if kose_mod < 0 else "SAG_BAS"
                    kod = MOD_SOL if kose_mod < 0 else MOD_SAG
                    if kose_mod < 0:
                        sur_yumusak(KOSE_IC_DC, kose_dis_dc)
                    else:
                        sur_yumusak(kose_dis_dc, KOSE_IC_DC)
                    logla(ad, l2, l1, r1, r2, sp_f, gp_f, yol, zorla=True)
                    kaydet(kod, l2, l1, r1, r2, sp_f, gp_f, zorla=True)
                    wait(LOOP_MS)
                    continue
                if kav_son_yon != 0 and 30 <= (yol - kavsak_yol) <= 65:
                    kose_mod = kav_son_yon
                    kav_son_yon = 0
                    kose_yaw0 = yaw_top
                    kose_t0 = t
                    ayni_ic_gordu = False
                    ad = "SOL_BAS" if kose_mod < 0 else "SAG_BAS"
                    kod = MOD_SOL if kose_mod < 0 else MOD_SAG
                    if kose_mod < 0:
                        sur_yumusak(KOSE_IC_DC, kose_dis_dc)
                    else:
                        sur_yumusak(kose_dis_dc, KOSE_IC_DC)
                    logla(ad, l2, l1, r1, r2, sp_f, gp_f, yol, zorla=True)
                    kaydet(kod, l2, l1, r1, r2, sp_f, gp_f, zorla=True)
                    wait(LOOP_MS)
                    continue
                dpos = 0.0
                duz = kirp(K_GYRO_BOS * omega, GYRO_CAP_BOS)
                dc_hiz = min(temel_dc, dc_hiz + 1.0)
                sur_yumusak(dc_hiz + duz, dc_hiz - duz)
                logla("T", l2, l1, r1, r2, sp_f, gp_f, yol)
                kaydet(MOD_T, l2, l1, r1, r2, sp_f, gp_f)
                wait(LOOP_MS)
                continue

            # 5. Keskin 90S aninda yakalama (ayni taraf ic + dis birlikte koyu siyah)
            if not kavsak_kor and ((l2 < 34 and l1 < 34 and r2 > 75) or (r2 < 34 and r1 < 34 and l2 > 75)):
                kose_mod = -1 if l2 < 34 else 1
                kose_yaw0 = yaw_top
                kose_t0 = t
                ayni_ic_gordu = False
                ad = "SOL_BAS" if kose_mod < 0 else "SAG_BAS"
                kod = MOD_SOL if kose_mod < 0 else MOD_SAG
                if kose_mod < 0:
                    sur_yumusak(KOSE_IC_DC, kose_dis_dc)
                else:
                    sur_yumusak(kose_dis_dc, KOSE_IC_DC)
                logla(ad, l2, l1, r1, r2, sp_f, gp_f, yol, zorla=True)
                kaydet(kod, l2, l1, r1, r2, sp_f, gp_f, zorla=True)
                wait(LOOP_MS)
                continue

            # 6. AKICI 4-SENSOR SUREKLI TAKIP (DUZLUK + TUM YUVARLAK VIRAJLAR TEK AKISTA!)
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

            sp = dc_hiz + duzeltme
            gp = dc_hiz - duzeltme
            sur_yumusak(sp, gp)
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


main()
