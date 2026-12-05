# Fast LEGO Follower - Pybricks v4.1.3 (kuzeyking / Bogazici 2 sasisi - v2.6 Stabil+Hizli Aday)
# Taban: surum/v22_temiz_27sn.py (sifir patinaj, yumusak PD, temiz dis sensor tetikli mimari)
# Sol motor: Port E (CCW), Sag motor: Port F (CW)
# Renk sensorleri soldan saga: C (L2 dis, +8 mm onde), A (L1 ic), B (R1 ic), D (R2 dis, +8 mm onde)
# Gercek geometri: iz=143.0 mm, sensor_ileri=130.0 mm, dis_one=+8.0 mm, ic_y=+-16.0 mm, dis_y=+-56.0 mm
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

# --- HIZ VE PWM AYARLARI (-100 .. +100 %) [v2.6 asil yarisma sahasi kaygan zemin] ---
TEMEL_DC = 76.0          # Donus cikisi temel PWM (kaygan matta sifir tasma)
DUZ_MAX_DC = 88.0        # Duzluk hizi (90S koselere kaymadan girer)
DUZ_RAMPA_10MS = 6.0     # Her 10 ms'de PWM artisi
KAVSAK_DC = 88.0         # Kavsak hizi

# --- DUZLUK PD + DONANIM JIROSKOP SONUMLEMESI (v2.6 test10 kanitli ayar) ---
KP_DC = 0.44             # Ic sensor farki (l1 - r1) oransal kazanci
KD_DC = 0.20             # 10 ms pencereli turev kazanci
DIS_GRI_KAZANC = 0.22    # Dis sensor gri bolgedeyken erken yumusak duzeltme
K_GYRO = 0.15            # hub.imu.angular_velocity(Axis.Z) sonumlemesi
OLU_BANT = 5             # Gurultu olu bandi
MAX_DUZ_DC = 60.0        # PD duzeltme ust siniri (T modunda asla ters darbe yok!)

# --- NORMALIZE SENSOR ESIKLERI (0=siyah, 100=beyaz) ---
SIYAH_ESIK = 45          # Ic sensor siyah esigi
YAY_BIT_SIYAH = 46       # Virajdan cizgi kenarindan erken cikmayi onler, paralel cikar
IC_BEYAZ_ESIK = 72       # Ic sensor beyaz esigi (eski cizgiyi birakti kontrolu)
DIS_SIYAH_ESIK = 34      # Dis sensor kose/kavsak tetik esigi
DIS_BEYAZ_ESIK = 70      # Dis sensor cizgiyi birakti esigi
DIS_GRI_ESIK = 82        # Dis sensor erken gri destek siniri (test10 degeri)
KAVSAK_DIS_ESIK = 35     # Iki dis sensor de siyaha yakin olmali
KAVSAK_IPTAL_ESIK = 52   # Kavsak onay/iptal esigi

# --- HAM (RAW) GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_DUR_MS = 2500
MAX_SURE_MS = 55000

# --- SAHA KENARI / KOYU ZEMIN AYIRICI (bant 8.2-10.1 vs saha kenari 3.5-4.8) ---
KENAR_RAW_PAY = 3.2      # CAL_MIN altinda 3.2 ham puan (L2<5.6, R2<5.2): koyu cizgide dusmez, kenarda duser
KENAR_RAW_L2 = CAL_MIN[0] - KENAR_RAW_PAY
KENAR_RAW_R2 = CAL_MIN[3] - KENAR_RAW_PAY
KENAR_IPTAL_MS = 75      # Donus baslangic penceresi (ms, test10 degeri)
KENAR_SURE_MS = 18       # En az 18 ms kesintisiz kenar + bitisik ic sensor beyaz (>=70) sarti
KENAR_KOR_MM = 90        # Kenar goren dis sensoru kisa sure korle
KENAR_ITME_DC = 22.0     # Dis sensor kenardayken ve icler beyazken kenardan uzaklastirma itmesi

# --- PATINAJSIZ HIZLI KOSE DONUSU + YUMUSAK CIKIS ESITLEME [v2.5] ---
YAY_DIS_DC = 80.0        # Asil yarisma sahasi kaygan zemin tutunmali donus hizi
YAY_FREN_DC = -100.0     # Kisa kontrollu fren (55 ms / 400 deg/s: ic tekeri zamaninda durdurur)
YAY_FREN_DUR_HIZ = 400   # deg/s
YAY_FREN_MAX_MS = 55     # fren sure siniri
YAY_IC_NORMAL_DC = 0.0   # 2. asama yuvarlak/normal viraj: motor.brake() (sifir patinaj)
YAY_IC_KESKIN_DC = 0.0   # 2. asama keskin kose: motor.brake() (sifir patinaj, V4 6/6)

# Yay ici on-hizlanma (pre-flare): 0 = kapali
YAY_PRE_MIN_ACI = 0.0
YAY_PRE_DIS_ESIK = 44
YAY_PRE_IC_DC = 40.0

CIKIS_MAX_MS = 50        # Donus bitisinde ic tekeri hiz esitleme azami suresi (ms)
CIKIS_IC_DC = 100.0      # Cikis esitlemede ic tekere tam gaz
CIKIS_DIS_DC = 15.0      # Cikis savrulmasini oldurup dis tekeri hafif ileri tutar (okul 5/5 degeri)
CIKIS_HIZ_ORAN = 0.50    # v_ic >= v_dis * 0.50 olunca normal PD'ye gec
CIKIS_OMEGA_DUR = 90.0   # |omega| < 90 deg/s olunca normal PD'ye gec

YAY_MIN_MS = 48          # 8 mm ondeki dis sensor tetiginden sonra ic sensor ayni koseyi erken bitirmesin
YAY_MIN_ACI = 20.0       # derece: en az 20 deg donmeden cikisa izin verme (10 R90C 15 deg erken cikisini onler)
YAY_ZORLA_ACI = 22.0     # derece: ic sensor beyaz gormese bile bu acidan sonra yeni cizgi yakalanabilir
YAY_DIS_CIKIS_ESIK = 45  # Donus tarafindaki dis sensor hala siyahsa (<45) erken cikma
YAY_DIS_ZORLA_ACI = 56.0 # Bu acidan sonra dis sensor siyah kalsa bile cikisa izin ver
YAY_MAX_ACI = 0.0        # Aci siniri KAPALI (Kuzey karari: cizgiyi bulana kadar doner, SAG_ACI/SOL_ACI yok)
YAY_MAX_ACI_KESKIN = 0.0
YAY_MAX_MS = 1400

# --- KAVSAK (+) VE ARDISIK KOSE KORUMALARI ---
KAVSAK_BEKLE_MS = 0      # 0 = aninda kose tetigi (18 ms bekleme 5 L90C'yi kaciriyordu; KAVSAK_IPTAL_MS=38 kavsagi korur!)
KAVSAK_IPTAL_MS = 55     # Donus basladiktan sonra da karsi dis siyahsa kavsak iptali (CW 13 X 8 deg egik giriste 40 ms -> 55 ms)
KAVSAK_KOR_MM = 55       # Kavsak sonrasi tek dis yoksayma mesafesi
YAY_SONRASI_KOR_MM = 45  # Donus sonrasi YALNIZ karsi dis sensoru korle

# --- ACI SINIRI SONRASI TOPARLAMA ---
GECIS_DC = 52.0
GECIS_MAX_MM = 280
GECIS_MAX_MS = 1200
GERI_DON_ACI = 50.0
GERI_DON_DC = 38.0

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

# --- YOGUN KAYIT (scripts/kazak_analiz.py ile birebir ayni "<HB4BhhhhhH", 19 bayt) ---
KAYIT_BOY = 19
KAYIT_MAX = 5000
BELLEK_PAY = 28000
DOKUM_SATIR = 5
DOKUM_ARA_MS = 35
MOD_T, MOD_K, MOD_SOL, MOD_SAG, MOD_DUR = 0, 1, 2, 3, 4
IZ_MM = 143.0
MM_DERECE = 3.14159265 * 88.0 / 360.0
RAD_DEG = 3.14159265 / 180.0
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

    hub.display.char("P")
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
    print("KZD BELLEK", bos, kayit_max, "PIL_MV", hub.battery.voltage())
    n_kayit = 0

    sw = StopWatch()
    son_log = -LOG_PERIYOT_MS
    son_kayit_t = -KAYIT_PERIYOT_MS
    son_deriv_t = 0
    son_rampa_t = 0

    hata_pencere = 0
    turev_son = 0
    dc_duz = TEMEL_DC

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
    yay_bit_kor_mm = YAY_SONRASI_KOR_MM
    kenar_yol = -1000000
    kenar_sol = None
    aday_sol = None
    aday_t0 = -1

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

            # 1. KAVSAK (+): Iki dis sensor ayni anda (veya aday penceresinde) siyah -> duz gec
            if sol_dis_siyah and sag_dis_siyah:
                aday_sol = None
                yeni_kav = (yol - kavsak_yol >= 20)
                kavsak_yol = yol
                sur_dc(KAVSAK_DC, KAVSAK_DC)
                logla("K", l2, l1, r1, r2, KAVSAK_DC, KAVSAK_DC, yol, zorla=yeni_kav)
                kaydet(MOD_K, l2, l1, r1, r2, KAVSAK_DC, KAVSAK_DC, zorla=yeni_kav)
                hata_pencere = 0
                turev_son = 0
                wait(LOOP_MS)
                continue

            if KAVSAK_KOR_MM > 0 and yol - kavsak_yol < KAVSAK_KOR_MM:
                sol_dis_siyah = sag_dis_siyah = False
                aday_sol = None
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

            # Tek dis siyahsa once kisa kavsak onay penceresinden gecir (egri + kavsakta sahte pivot olmasin)
            donus_baslat = None
            if aday_sol is not None:
                karsi_n = r2 if aday_sol else l2
                ayni_n = l2 if aday_sol else r2
                ic_ortali = (l1 < 70 or r1 < 70)
                if karsi_n < KAVSAK_IPTAL_ESIK and ic_ortali:
                    aday_sol = None
                    kavsak_yol = yol
                    sur_dc(KAVSAK_DC, KAVSAK_DC)
                    logla("K", l2, l1, r1, r2, KAVSAK_DC, KAVSAK_DC, yol, zorla=True)
                    kaydet(MOD_K, l2, l1, r1, r2, KAVSAK_DC, KAVSAK_DC, zorla=True)
                    hata_pencere = 0
                    turev_son = 0
                    wait(LOOP_MS)
                    continue
                if t - aday_t0 >= KAVSAK_BEKLE_MS:
                    if ayni_n < DIS_SIYAH_ESIK + 15:
                        donus_baslat = aday_sol
                    aday_sol = None
            elif sol_dis_siyah or sag_dis_siyah:
                if KAVSAK_BEKLE_MS > 0:
                    aday_sol = sol_dis_siyah
                    aday_t0 = t
                else:
                    donus_baslat = sol_dis_siyah

            # 2. PATINAJSIZ HIZLI KOSE DONUSU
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
                bas_cizgide = not ic_birakti
                dis_birakti = ((l2 if sol_mu else r2) >= DIS_BEYAZ_ESIK)
                pre_cikis = False

                # 1. Asama: kisa yumusak ters fren
                ic_bas = YAY_FREN_DC
                sp = ic_bas if sol_mu else YAY_DIS_DC
                gp = YAY_DIS_DC if sol_mu else ic_bas
                sur_dc(sp, gp)
                logla(ad + "_BAS", l2, l1, r1, r2, sp, gp, yol, zorla=True)
                kaydet(kod, l2, l1, r1, r2, sp, gp, zorla=True)

                bulundu = False
                aci_asti = False
                kavsak_iptal = False
                kenar_iptal = False
                dugme_dur = False
                hava_dur = False
                fren_bitti = False
                pre_flare = False
                karsi_dis_tetik = False
                ic_m = sol_m if sol_mu else sag_m
                dis_m = sag_m if sol_mu else sol_m
                saha_y_t0 = -1
                hava_y_t0 = -1
                kenar_y_t0 = -1
                duz_kav_t0 = -1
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

                    ayni_dis_k = l2_k if sol_mu else r2_k
                    if dt_y <= KAVSAK_IPTAL_MS:
                        karsi_raw = rr2_k if sol_mu else rl2_k
                        karsi_n = r2_k if sol_mu else l2_k
                        karsi_kenar_esik = KENAR_RAW_R2 if sol_mu else KENAR_RAW_L2
                        if karsi_raw >= karsi_kenar_esik and karsi_n < KAVSAK_IPTAL_ESIK and (l1_k < 70 or r1_k < 70) and (bas_cizgide or ayni_dis_k < KAVSAK_IPTAL_ESIK):
                            kavsak_iptal = True
                            break
                        if not keskin and dt_y <= 25:
                            if (l1_k if sol_mu else r1_k) < 70:
                                keskin = True
                                aci_sinir = YAY_MAX_ACI_KESKIN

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

                    if not pre_flare and YAY_PRE_MIN_ACI > 0 and dis_birakti and ic_birakti and dyaw >= YAY_PRE_MIN_ACI and ayni_dis_k < YAY_PRE_DIS_ESIK:
                        pre_flare = True

                    # Hiz kontrollu yumusak fren + 143 mm iz tutunma siniri + yay ici on-hizlanma
                    if not fren_bitti and (ic_m.speed() <= YAY_FREN_DUR_HIZ or dt_y >= YAY_FREN_MAX_MS):
                        fren_bitti = True
                    if fren_bitti:
                        if pre_flare:
                            ic_d = YAY_PRE_IC_DC
                        else:
                            ic_d = YAY_IC_KESKIN_DC if keskin else YAY_IC_NORMAL_DC
                            om_enc = abs(dis_m.speed() - ic_m.speed()) * ENC_TO_OM
                            om_imu = abs(hub.imu.angular_velocity(Axis.Z))
                            if om_enc > 260.0 and om_imu < 0.72 * om_enc and ic_d < 0.0:
                                ic_d = 0.0
                        sp = ic_d if sol_mu else YAY_DIS_DC
                        gp = YAY_DIS_DC if sol_mu else ic_d
                        sur_dc(sp, gp)

                    kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp)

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
                        logla(ad + "_BIT", l2_k, l1_k, r1_k, r2_k, sp, gp, yol, zorla=True)
                        kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp, zorla=True)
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
                    sur_dc(KAVSAK_DC, KAVSAK_DC)
                    logla("K_IPTAL", l2_k, l1_k, r1_k, r2_k, KAVSAK_DC, KAVSAK_DC, yol, zorla=True)
                    kaydet(MOD_K, l2_k, l1_k, r1_k, r2_k, KAVSAK_DC, KAVSAK_DC, zorla=True)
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
                    logla("KENAR_IPTAL", l2_k, l1_k, r1_k, r2_k, sp_k, gp_k, yol, zorla=True)
                    kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, sp_k, gp_k, zorla=True)
                    hata_pencere = l1_k - r1_k
                    turev_son = 0
                    dc_duz = TEMEL_DC
                    son_rampa_t = sw.time()
                    continue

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

                # Donus cikisi:
                # (a) karsi_dis_tetik (85+ deg bosluk ustunden tasma): cizgi karsi disin altinda -> geri toparla!
                # (b) normal cikis: yumusak hiz esitleme (dyaw>=75 keskin kosede 0.0 fren, <75 yuvarlak virajda +15%)
                if not aci_asti and karsi_dis_tetik:
                    cik_t0 = sw.time()
                    geri_pik = yaw_top
                    while sw.time() - cik_t0 < 260:
                        dis_d = -85.0 if dis_m.speed() > 250 else 0.0
                        sp_c = 100.0 if sol_mu else dis_d
                        gp_c = dis_d if sol_mu else 100.0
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
                        if l1_k < SIYAH_ESIK or r1_k < SIYAH_ESIK or geri_dondu >= 22.0:
                            break
                    if dugme_dur:
                        dur()
                        print("KZK", sw.time(), "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                        break
                else:
                    karsi_ic_tetik = ((r1_k < bit_esik) if sol_mu else (l1_k < bit_esik)) and ((l1_k if sol_mu else r1_k) >= bit_esik)
                    cik_sinir = 10 if karsi_ic_tetik else CIKIS_MAX_MS
                    if not aci_asti and cik_sinir > 0:
                        cik_t0 = sw.time()
                        cik_dis = CIKIS_DIS_DC if (35.0 <= dyaw < 75.0) else 0.0
                        sp_c = CIKIS_IC_DC if sol_mu else cik_dis
                        gp_c = cik_dis if sol_mu else CIKIS_IC_DC
                        while sw.time() - cik_t0 < cik_sinir:
                            v_ic = ic_m.speed()
                            v_dis = dis_m.speed()
                            if not pre_cikis and (v_ic >= v_dis * CIKIS_HIZ_ORAN or abs(hub.imu.angular_velocity(Axis.Z)) < CIKIS_OMEGA_DUR):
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
                            kaydet(MOD_T, l2_k, l1_k, r1_k, r2_k, sp_c, gp_c)
                            if ok_dugme():
                                dugme_dur = True
                                break
                            if pre_cikis and (l1_k < YAY_BIT_SIYAH or r1_k < YAY_BIT_SIYAH):
                                break
                            if not pre_cikis and (l2_k if sol_mu else r2_k) < DIS_SIYAH_ESIK:
                                break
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

            logla("T", l2, l1, r1, r2, sol_p, sag_p, yol)
            kaydet(MOD_T, l2, l1, r1, r2, sol_p, sag_p)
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
