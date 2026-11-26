# Fast LEGO Follower - Pybricks v4.1.3 (PYB-3 / Bogazici 4 - 1.40x Disli Roket, ilk guvenli surum)
# Taban: pyb2_main.py (= r3 v2.5 26.69 sn + K2 cift_ic_yakala + 1.40x guvenli PWM)
# pyb-3 olculeri (26 Kas 2026, tests/pyb3_sensor_sira.py + pyb3_oto_kalibre.py + pyb3_ileri_test.py):
#   Sol motor Port F (ileri = ham +, CLOCKWISE), Sag motor Port E (ileri = ham -, COUNTERCLOCKWISE) [v1-kosu1 sonrasi]
#   Sensorler soldan saga: D (L2), A (L1), B (R1), C (R2), hepsi tek hizada
# Geometri: iz=128.0 mm, 1.40x (28T->20T), sensor_ileri=104.0 mm, dis_one=0.0, ic_y=+-12.0, dis_y=+-36.0 mm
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

# --- HIZ VE PWM AYARLARI (-100 .. +100 %) [v2.6 K1: 6/6 CCW+CW tam tur] ---
TEMEL_DC = 50.0          # pyb3 v1.1: v1 68'de 1.40x disliyle duzluk ~750 mm/s cikti (kuzeyking %98 hizi), ilk tur icin dusuruldu
DUZ_MAX_DC = 60.0        # pyb3 v1.1: 82 -> 60 (~550 mm/s beklenen), tam turdan sonra kademeli artir
DUZ_RAMPA_10MS = 5.0     # Her 10 ms'de PWM artisi (84 -> 98 ~28 ms)
KAVSAK_DC = 58.0         # Kavsak gecis PWM (pyb3 v1.1: 80 -> 58)

# --- DUZLUK PD + DONANIM JIROSKOP SONUMLEMESI (v2.2 yumusak mimari) ---
KP_DC = 0.22             # pyb3 v1.2: 0.44 -> 0.22. pyb-3 sensorleri gri vermiyor (beyaz 99 / siyah 14), tek sensor degince tam darbe zikzak yapiyordu
KD_DC = 0.10             # pyb3 v1.2: 0.20 -> 0.10
DIS_GRI_KAZANC = 0.22    # Dis sensor gri bolgedeyken (<= 0.25) erken yumusak duzeltme
K_GYRO = 0.20            # pyb3 v1.2: 0.15 -> 0.20 (daha cok jiroskop sonumleme, <= 0.22)
OLU_BANT = 5             # Gurultu olu bandi
MAX_DUZ_DC = 60.0        # PD duzeltme ust siniri (T modunda asla ters darbe yok!)

# --- NORMALIZE SENSOR ESIKLERI (0=siyah, 100=beyaz) ---
SIYAH_ESIK = 45          # Ic sensor siyah esigi
YAY_BIT_SIYAH = 58       # 25+ deg dondukten sonra ortadan yakalanan cizgide erken cikis esigi
IC_BEYAZ_ESIK = 72       # Ic sensor beyaz esigi (eski cizgiyi birakti kontrolu)
DIS_SIYAH_ESIK = 34      # Dis sensor kose/kavsak tetik esigi
DIS_BEYAZ_ESIK = 70      # Dis sensor cizgiyi birakti esigi
DIS_GRI_ESIK = 82        # Dis sensor erken gri destek siniri (gurultu tabani altinda)
KAVSAK_DIS_ESIK = 35     # Iki dis sensor de siyaha yakin olmali
KAVSAK_IPTAL_ESIK = 52   # Kavsak onay/iptal esigi

# --- HAM (RAW) GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_ESIK = 85           # pyb3 v1.4: 90 -> 85 (v1.3 sonunda beyaz zemin 89-97 okuyup sayaci surekli sifirladi). v1.3: kayip = TUM sensorler >= 90 (v1.2 cizgide 56-80 gri okurken SIYAH_ESIK 45 ile sahte DUR_KAYIP verdi)
KAYIP_DUR_MS = 800        # pyb3 v1.2: 400 -> 800 (cizgi iki ic sensor arasinda ortadayken de hepsi beyaz okunuyor). v1.1: 2500 -> 400. En uzun GAP boslugu 60 mm; v1'de robot 81 cm kor gidip sahayi kesti
MAX_SURE_MS = 55000

# --- PATINAJSIZ HIZLI KOSE DONUSU + YUMUSAK CIKIS ESITLEME [v2.5] ---
YAY_DIS_DC = 60.0        # pyb3 v1.1: 78 -> 60, v1'de 10 L90C cikisinda 37 derece savrulma
YAY_FREN_DC = -100.0     # Kisa kontrollu fren (42 ms / 480 deg/s'de kesilir -> geri kacma/patinaj yok)
YAY_FREN_DUR_HIZ = 480   # deg/s (>= 450): speed() gecikmeli -> erken kesilince geri kacmaz
YAY_FREN_MAX_MS = 42     # <= 45 ms fren sure siniri
YAY_IC_NORMAL_DC = 0.0   # 2. asama yuvarlak/normal viraj: motor.brake() (sifir patinaj)
YAY_IC_KESKIN_DC = 0.0   # 2. asama keskin kose: motor.brake() (sifir patinaj, V4 6/6)

# Yay ici on-hizlanma (pre-flare): 0 = kapali (pb-v26-test1: 19 L90S'de erken +50% robotu 50mm saga itti)
YAY_PRE_MIN_ACI = 0.0
YAY_PRE_DIS_ESIK = 44
YAY_PRE_IC_DC = 50.0

CIKIS_MAX_MS = 58        # Donus bitisinde ic tekeri hiz esitleme azami suresi (ms)
CIKIS_IC_DC = 100.0      # Cikis esitlemede ic tekere tam gaz
CIKIS_DIS_DC = 0.0       # Dis teker brake(): yuksek pilde bile sifir cikis tasmasi (K1 6/6)
CIKIS_HIZ_ORAN = 0.50    # v_ic >= v_dis * 0.50 olunca normal PD'ye gec
CIKIS_OMEGA_DUR = 90.0   # |omega| < 90 deg/s olunca normal PD'ye gec

YAY_MIN_MS = 48          # 8 mm ondeki dis sensor tetiginden sonra ic sensor ayni koseyi erken bitirmesin
YAY_MIN_ACI = 15.0       # derece: en az bu kadar donmeden cikisa izin verme
YAY_ZORLA_ACI = 22.0     # derece: ic sensor beyaz gormese bile bu acidan sonra yeni cizgi yakalanabilir
YAY_DIS_CIKIS_ESIK = 45  # Donus tarafindaki dis sensor hala siyahsa (<45) erken cikma
YAY_DIS_ZORLA_ACI = 56.0 # Bu acidan sonra dis sensor siyah kalsa bile cikisa izin ver
YAY_MAX_ACI = 98.0       # Normal kose/GAP aci siniri (derece)
YAY_MAX_ACI_KESKIN = 138.0
YAY_MAX_MS = 1400

# --- KAVSAK (+) VE ARDISIK KOSE KORUMALARI ---
KAVSAK_BEKLE_MS = 0      # 0 = aninda kose tetigi (18 ms bekleme 5 L90C'yi kaciriyordu; KAVSAK_IPTAL_MS=38 kavsagi korur!)
KAVSAK_IPTAL_MS = 38     # Donus basladiktan sonra da karsi dis siyahsa kavsak iptali
KAVSAK_KOR_MM = 55       # Kavsak sonrasi tek dis yoksayma mesafesi
YAY_SONRASI_KOR_MM = 45  # 90 mm 17 X kavsagini (72 mm) korluyordu; 45 mm guvenli!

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
DISLI_ORAN = 28.0 / 20.0
IZ_MM = 128.0
MM_DERECE = (3.14159265 * 88.0 / 360.0) * DISLI_ORAN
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
    sol_m = Motor(Port.F, Direction.CLOCKWISE)         # pyb3-v1-kosu1: robot geri gitti -> sol = F (ham + ileri)
    sag_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)  # sag = E (ham - ileri)
    s_l2 = ColorSensor(Port.D)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.C)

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
            if YAY_SONRASI_KOR_MM > 0 and yay_bit_sol is not None and yol - yay_bit_yol < YAY_SONRASI_KOR_MM:
                if yay_bit_sol:
                    sag_dis_siyah = False
                else:
                    sol_dis_siyah = False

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
                ic_beyaz_bas = (l1 >= IC_BEYAZ_ESIK and r1 >= IC_BEYAZ_ESIK)
                ic_birakti = ic_beyaz_bas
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
                dugme_dur = False
                hava_dur = False
                fren_bitti = False
                pre_flare = False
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
                    cikabilir = (dt_y >= YAY_MIN_MS) and (dyaw >= YAY_MIN_ACI) and dis_temiz and (ic_birakti or dyaw >= YAY_ZORLA_ACI)
                    cift_ic_yakala = ic_beyaz_bas and dis_birakti and (dt_y >= 65) and (dyaw >= 5.0) and (l1_k < 32 and r1_k < 32)
                    if (cikabilir and (l1_k < bit_esik or r1_k < bit_esik)) or cift_ic_yakala:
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

                # Donus cikisi yumusak hiz esitleme: dis tekeri 0'a frenlemeden hiz koruyarak ic tekeri topla
                # Eger cikisi karsi ic sensor tetiklediyse robot zaten cizgiyi gecti -> cok kisa esitleme
                karsi_ic_tetik = ((r1_k < bit_esik) if sol_mu else (l1_k < bit_esik)) and ((l1_k if sol_mu else r1_k) >= bit_esik)
                cik_sinir = 10 if karsi_ic_tetik else CIKIS_MAX_MS
                if not aci_asti and cik_sinir > 0:
                    cik_t0 = sw.time()
                    sp_c = CIKIS_IC_DC if sol_mu else CIKIS_DIS_DC
                    gp_c = CIKIS_DIS_DC if sol_mu else CIKIS_IC_DC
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
                continue

            # 3. DUZ CIZGI: Temiz PD + Dis Gri Destegi + Donanim Jiroskop Sonumlemesi
            hata = l1 - r1
            if abs(hata) <= OLU_BANT:
                hata = 0

            dis_katki = 0.0
            if l2 < DIS_GRI_ESIK or r2 < DIS_GRI_ESIK:
                df = l2 - r2
                if abs(df) > OLU_BANT:
                    dis_katki = DIS_GRI_KAZANC * df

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
