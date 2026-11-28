# PYB-2 "Yay Roketi" tam tur kodu v3 (28 Kas 2026, Antigravity)
# Tek genel kod: rota hafizasi YOK, CCW ve CW %100 simetrik, kapali-dongu aktif ic-teker giris freni.
# Donanim: sol motor A (CW), sag motor B (CCW), 1,40x disli (28T -> 20T, teker yonu terslenir).
# Sensorler soldan saga: C (L2), E (L1), F (R1), D (R2). Kol ~150 mm, ic +-16 mm (1 stud ara), dis +-64 mm (3 stud ara).
# +-64 mm 3-tau dijital ikizde (scripts/pyb2_ikiz.py) PDF + okul sahasi x CCW + CW x pil/tutunma 16/16 dogrulandi.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis, Button, Icon
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch
import umath as math

try:
    import gc
except ImportError:
    gc = None

# --- KALIBRASYON (+-64 mm yeni yuksek bar olcumu, 0=siyah, 100=beyaz) ---
# Sira: L2(C), L1(E), R1(F), R2(D) -> yeni yukseklikte ham beyaz ~67-70 (eski 99.8 yerine)
CAL_MIN = (9.0, 9.0, 9.0, 9.0)
CAL_MAX = (70.0, 72.0, 68.0, 68.0)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

# --- HIZ KADEMESI: v34 = kanitli 0.75 donus mantigi + gercek pistte denenmis 0.80 duzluk (27.45 sn rekor degerleri) ---
HIZ_KADEME = 0.80        # 0.75 (28.31sn, 0 hata) -> 0.80: yalniz duzluk + dis teker, donus mantigi AYNI
REF_PIL_MV = 7200.0      # pil telafisi: 7200 mV'ta olcek 1.0 (7100-8350 mV arasi tutarli)
PIL_OLCEK_MIN = 0.78
PIL_OLCEK_MAX = 1.18

# --- DUZLUK ---
DUZ_MAX_DC = min(100.0, 100.0 * HIZ_KADEME)  # 0.75 -> 75.0%
TEMEL_DC = min(76.0, 86.0 * HIZ_KADEME)      # 0.75 -> 64.5% (yumusak cikis)
DUZ_RAMPA_10MS = 3.0
KAVSAK_DC = min(90.0, 95.0 * HIZ_KADEME)     # 0.75 -> 71.25%

# --- DUZLUK PD + JIROSKOP (salinimsiz, dis_aktif bug'i giderildi) ---
KP_DC = 0.100            # 0.65'teki -16 deg geri-tepmeyi azaltan dengeli P
KD_DC = 0.04             # 10 ms pencereli turev
DIS_GRI_KAZANC = 0.0     # kapali: duzlukte ani dis sensor tekmesi yok
DIS_GRI_UST = 40.0
MAX_DUZ_DIS_DC = 40.0
K_GYRO_DIS = 0.10
K_GYRO = 0.16            # sakin jiroskop sonumleme
YAKALA_MS = 0
YAKALA_KP = 0.10
YAKALA_K_GYRO = 0.16
OLU_BANT = 4
MAX_DUZ_DC = 20.0        # yumusak sinir (doyum koruyucu baz ile tam direksiyon torku)

# --- NORMALIZE SENSOR ESIKLERI (pyb2 +-64 mm analog gri: beyaz ~95-100, siyah ~0) ---
SIYAH_ESIK = 48
YAY_BIT_SIYAH = 52       # yayda ic sensorun cizgiyi yakaladigi esik
IC_BEYAZ_ESIK = 75
DIS_SIYAH_ESIK = 38      # kose / kavsak tetigi
DIS_BEYAZ_ESIK = 72
DIS_GRI_ESIK = 88
KAVSAK_IPTAL_ESIK = 28   # gercek + kavsakta karsi dis 0-15 okur; 38 gibi gri tegetleri sahte kavsak sanmaz (CW 14 R90S!)

# --- HAM (RAW) GUVENLIK ESIKLERI ---
HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
KAYIP_DUR_MS = 3000
MAX_SURE_MS = 55000

# --- YAY DONUSU (sifir-ziplama: ters giris freni KAPALI, yumusak akici yay) ---
YAY_DIS_DC = 84.0                            # 0.80 rekorundaki gibi (%85 civari), ic teker oranlari degismedi
HIZ_FAZLA = HIZ_KADEME - 0.56 if HIZ_KADEME > 0.56 else 0.0
YAY_IC_ORAN = 0.33                           # %26.4 ic (durmaz, sifir ziplama, daha temiz kose)
YAY_IC_DC = YAY_DIS_DC * YAY_IC_ORAN
KESKIN_IC_ESIK = 45      # ilk 35 ms icinde ayni taraf ic siyahsa sivri 90S/135S kose
KESKIN_PENCERE_MS = 35
YAY_IC_KESKIN_DC = YAY_DIS_DC * 0.21         # sivri kosede kulaksiz dar yay (~16.8%)
# Ters giris freni KAPALI (ziplamayi onlemek icin)
YAY_IC_FREN_DC = 0.0
YAY_IC_FREN_MS = 0
YAY_IC_FREN_V = 9999
KESKIN_IC_FREN_DC = 0.0
KESKIN_IC_FREN_MS = 0
KESKIN_IC_FREN_V = 9999
PRE_DIS_DC = YAY_DIS_DC * (64.0 / 72.0)
PRE_IC_DC = YAY_DIS_DC * (46.0 / 72.0)
PRE_MIN_ACI = 999.0      # kapali (U donuslerinde erken yay acmasini onler)
PRE_DIS_ESIK = 55
YAY_FREN_MS = 0
YAY_FREN_DC = 0.0

YAY_MIN_MS = 45          # 150 mm kolda dis tetiginden hemen sonra ic eski cizgiyi gorebilir
YAY_MIN_ACI = 12.0       # kucuk duzeltmelerde ic sensoru erken bloklamaz
YAY_ZORLA_ACI = 36.0     # ic sensor beyaz gormese bile bu acidan sonra yeni cizgi yakalanabilir
YAY_DIS_TEMIZ = 68       # +-64 mm analog gri: 68 gercek beyaz (CW 33-34 erken cikisi onlendi!)
YAY_DIS_ZORLA_ACI = 72.0 # bu acidan sonra dis siyah kalsa da cik
YAY_KARSI_IC_ACI = 28.0  # karsi ic sensorle toparlanma esigi (GAP cikisinda bloklanmaz)
YAY_KARSI_DIS_ACI = 90.0 # yalniz 90+ deg tasmada karsi dis tetiklenir
GAP_MIN_DY = 55.0        # geometrik GAP korumasi: ters frensiz yayda 25 deg
GAP_DIS_ESIK = 50
GAP_CIK_ACI = 25.0
YAY_MAX_ACI = 0.0        # kapali (180 deg U donuslerini kesmemesi icin)
YAY_MAX_MS = 2200

# --- YUMUSAK SIFIR-WHIPLASH CIKIS ESITLEMESI (0.75: geri-tepmesiz dengeli cikis) ---
CIKIS_MAX_MS = 58        # 0.80 rekor degeri
CIKIS_IC_DC = 78.0       # 0.80 rekor degerine yakin (74 -> 78)
CIKIS_FREN_UST_DC = -24.0  # 0.80 rekor degeri (%2,3 kayma, ziplama yok)
CIKIS_V_FREN_UST = 260
CIKIS_FREN_DC = 0.0
CIKIS_V_FREN = 200
CIKIS_V_BRK = 160
CIKIS_OMEGA_DUR = 45.0

# --- KAVSAK (+) VE ARDISIK KOSE KORUMALARI (+-64 mm bar = 128 mm dis genislik) ---
KAVSAK_BEKLE_MS = 0
KAVSAK_IPTAL_MM = 48     # +-64 mm barda egik + kavsaklarda tam yakalama
KAVSAK_IPTAL_MS = 95
KAVSAK_KOR_MM = 55       # kisa sag kare mesafesinde (PDF 18 R90S -> 17 X) kavsagi korlemez
YAY_SONRASI_KOR_MM = 25  # 18 R90S -> 17 X kavsagini PDF ve okulda asla korlemez!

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
    sol_m = Motor(Port.A, Direction.CLOCKWISE)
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
    dc_duz = min(35.0, TEMEL_DC)   # kalkista yumusak baslangic (ziplama yok)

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
    yakala_bit_t = -1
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
            if yay_bit_kor_mm > 0 and yay_bit_sol is not None and yol - yay_bit_yol < yay_bit_kor_mm:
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

            # 2. YAY DONUSU (ic teker ileri; pyb2_donus_test.py tabanli, iki yone simetrik)
            if donus_baslat is not None:
                sol_mu = donus_baslat
                ad = "SOL" if sol_mu else "SAG"
                kod = MOD_SOL if sol_mu else MOD_SAG
                yay_t0 = t
                yay_bas_yol = yol
                yaw_bas = yaw_top
                keskin_mi = (l1 if sol_mu else r1) < KESKIN_IC_ESIK
                ic_birakti = (l1 >= IC_BEYAZ_ESIK and r1 >= IC_BEYAZ_ESIK)
                dis_birakti = False
                dis_ikinci_yaw = None
                karsi_ic_tetik = False
                pre_flare = False

                ic_hedef = YAY_IC_KESKIN_DC if keskin_mi else YAY_IC_DC
                f_ms0 = KESKIN_IC_FREN_MS if keskin_mi else YAY_IC_FREN_MS
                f_v0 = KESKIN_IC_FREN_V if keskin_mi else YAY_IC_FREN_V
                f_dc0 = KESKIN_IC_FREN_DC if keskin_mi else YAY_IC_FREN_DC
                ic_d = f_dc0 if (f_ms0 > 0 and abs((sol_m if sol_mu else sag_m).speed()) > f_v0) else ic_hedef
                dis_d = YAY_DIS_DC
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

                    # Kavsak iptali: mesafe bazli (hizdan bagimsiz; acili koseyi sahte + kavsak sanmaz)
                    if (yol - yay_bas_yol) <= KAVSAK_IPTAL_MM and dt_y <= KAVSAK_IPTAL_MS:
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

                    # Geometrik GAP korumasi: dis sensor cikis cizgisini gordukten GAP_CIK_ACI sonra cik
                    if dis_ikinci_yaw is None and dis_birakti and dyaw >= GAP_MIN_DY and ayni_dis_k < GAP_DIS_ESIK:
                        dis_ikinci_yaw = yaw_top

                    # On-hizlanma (varsayilan kapali)
                    if not pre_flare and dis_birakti and dyaw >= PRE_MIN_ACI and ayni_dis_k < PRE_DIS_ESIK:
                        pre_flare = True

                    # Ilk 35 ms penceresinde ayni taraf ic siyahsa sivri 90S koseyi yakala
                    if not keskin_mi and dt_y <= KESKIN_PENCERE_MS and ayni_ic_k < KESKIN_IC_ESIK:
                        keskin_mi = True
                        ic_hedef = YAY_IC_KESKIN_DC
                    if YAY_FREN_MS > 0 and dt_y < YAY_FREN_MS:
                        ic_d = YAY_FREN_DC
                        dis_d = YAY_FREN_DC
                    elif pre_flare:
                        ic_d = PRE_IC_DC
                        dis_d = PRE_DIS_DC
                    else:
                        f_ms = KESKIN_IC_FREN_MS if keskin_mi else YAY_IC_FREN_MS
                        f_v = KESKIN_IC_FREN_V if keskin_mi else YAY_IC_FREN_V
                        f_dc = KESKIN_IC_FREN_DC if keskin_mi else YAY_IC_FREN_DC
                        if f_ms > 0 and dt_y < f_ms and abs(ic_m.speed()) > f_v:
                            ic_d = f_dc
                        else:
                            ic_d = ic_hedef
                        dis_d = YAY_DIS_DC
                    sp = ic_d if sol_mu else dis_d
                    gp = dis_d if sol_mu else ic_d
                    sur_dc(sp, gp)
                    kaydet(kod, l2_k, l1_k, r1_k, r2_k, sp, gp)

                    dis_temiz = (ayni_dis_k >= YAY_DIS_TEMIZ) or (dyaw >= YAY_DIS_ZORLA_ACI)
                    cikabilir = (dt_y >= YAY_MIN_MS) and (dyaw >= YAY_MIN_ACI) and dis_temiz and (ic_birakti or dyaw >= YAY_ZORLA_ACI)
                    karsi_ic_tetik = (ayni_ic_k >= YAY_BIT_SIYAH) and (dyaw >= YAY_KARSI_IC_ACI and karsi_ic_k < YAY_BIT_SIYAH)
                    ic_yakala = (ayni_ic_k < YAY_BIT_SIYAH) or karsi_ic_tetik
                    karsi_dis_tetik = (dt_y > KAVSAK_IPTAL_MS) and (dyaw >= YAY_KARSI_DIS_ACI) and ic_birakti and (karsi_dis_k < DIS_SIYAH_ESIK)
                    gap_cik = (dis_ikinci_yaw is not None) and dis_temiz and (abs(yaw_top - dis_ikinci_yaw) >= GAP_CIK_ACI)
                    if (cikabilir and ic_yakala) or karsi_dis_tetik or gap_cik:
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
                    # 3-kademeli kapali-dongu sifir-whiplash cikis esitleme:
                    # vfark > 300: -50%, vfark > 220: -30%, vfark > 110: brake(), <= 110: HEMEN cik!
                    cik_t0 = sw.time()
                    while sw.time() - cik_t0 < CIKIS_MAX_MS:
                        om_c = abs(hub.imu.angular_velocity(Axis.Z))
                        vfark = abs(dis_m.speed()) - abs(ic_m.speed())
                        if om_c < CIKIS_OMEGA_DUR or vfark <= CIKIS_V_BRK:
                            break
                        if vfark > CIKIS_V_FREN_UST:
                            dis_c = CIKIS_FREN_UST_DC
                        elif vfark > CIKIS_V_FREN:
                            dis_c = CIKIS_FREN_DC
                        else:
                            dis_c = 0.0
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
                son_deriv_t = son_rampa_t
                yay_bit_yol = yol
                yay_bit_sol = sol_mu
                yay_bit_kor_mm = YAY_SONRASI_KOR_MM if (dyaw >= 45.0 and not karsi_dis_tetik and not karsi_ic_tetik) else 0
                yakala_bit_t = sw.time() + YAKALA_MS
                continue

            # 3. DUZ CIZGI: Temiz PD + Dis Gri Destegi + Donanim Jiroskop Sonumlemesi
            hata = l1 - r1
            if abs(hata) <= OLU_BANT:
                hata = 0

            dis_aktif = (DIS_GRI_KAZANC > 0.0) and (l2 < DIS_GRI_ESIK or r2 < DIS_GRI_ESIK)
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
            if t < yakala_bit_t:
                kp_akt, kd_akt, kg = YAKALA_KP, 0.0, YAKALA_K_GYRO
            else:
                kp_akt, kd_akt, kg = KP_DC, KD_DC, (K_GYRO_DIS if dis_aktif else K_GYRO)
            duzeltme = kp_akt * hata + kd_akt * turev_son + dis_katki + kg * omega
            duzeltme = kirp(duzeltme, MAX_DUZ_DIS_DC if dis_aktif else MAX_DUZ_DC)

            if t - son_rampa_t >= 10:
                dc_duz = min(DUZ_MAX_DC, dc_duz + DUZ_RAMPA_10MS)
                son_rampa_t = t

            baz = dc_duz
            if baz + abs(duzeltme) > 100.0:
                baz = 100.0 - abs(duzeltme)
            sol_p = kirp(baz + duzeltme)
            sag_p = kirp(baz - duzeltme)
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
    print("KZD BEKLE")
    acik = False
    while True:
        acik = not acik
        hub.display.pixel(2, 2, 40 if acik else 5)
        wait(500)


main()
