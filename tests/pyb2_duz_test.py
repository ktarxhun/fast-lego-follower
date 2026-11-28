# PYB-2 Yavas ve Yumusak Duz Cizgi Testi (28 Kas 2026, Antigravity)
# Sadece ic sensorler (L1/R1) + jiroskop sonumlemesi. Dis sensorler donus tetiklemez, yalniz loglanir.
# Ters fren yok, sert darbe yok, yumusak kalkis rampasi.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis, Button, Icon
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch

try:
    import gc
except ImportError:
    gc = None

CAL_MIN = (9.0, 9.0, 9.0, 9.0)
CAL_MAX = (70.0, 72.0, 68.0, 68.0)
CAL_INV = (
    100.0 / (CAL_MAX[0] - CAL_MIN[0]),
    100.0 / (CAL_MAX[1] - CAL_MIN[1]),
    100.0 / (CAL_MAX[2] - CAL_MIN[2]),
    100.0 / (CAL_MAX[3] - CAL_MIN[3]),
)

REF_PIL_MV = 7200.0
PIL_OLCEK_MIN = 0.78
PIL_OLCEK_MAX = 1.18

# Yavas, yumusak duz cizgi ayarlari
BASLA_DC = 30.0          # yumusak kalkis (ziplama yok)
HEDEF_DC = 55.0          # yavas ve sakin duzluk hizi (~460 mm/s)
RAMPA_10MS = 1.5         # ~170 ms yumusak hizlanma

KP_DC = 0.09             # sakin ic sensor P
KD_DC = 0.04             # 10 ms turev
K_GYRO = 0.16            # sakin jiroskop sonumleme
OLU_BANT = 4
MAX_DUZ_DC = 15.0        # sert tepki yok

HAVA_RAW_ESIK = 3.5
SAHA_DISI_RAW_ESIK = 3.0
HAVA_MS = 30
SAHA_DISI_MS = 45
MAX_SURE_MS = 6000
MAX_YOL_MM = 2200

LOOP_MS = 2
DERIV_DT_MS = 10
KAYIT_PERIYOT_MS = 10
LOG_PERIYOT_MS = 50

KAYIT_BOY = 19
KAYIT_MAX = 2000
DOKUM_SATIR = 5
DOKUM_ARA_MS = 35
DISLI_ORAN = 28.0 / 20.0
MM_DERECE = (3.14159265 * 88.0 / 360.0) * DISLI_ORAN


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

    pil_mv = hub.battery.voltage()
    pil_olcek = REF_PIL_MV / pil_mv if pil_mv > 5500 else 1.0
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

    hub.display.char("D")
    hub.speaker.beep(880, 100)
    hub.imu.reset_heading(0)
    sol_m.reset_angle(0)
    sag_m.reset_angle(0)
    wait(100)

    if gc is not None:
        gc.collect()
    tampon = bytearray(KAYIT_MAX * KAYIT_BOY)
    print("KZD BELLEK 0", KAYIT_MAX, "PIL_MV", hub.battery.voltage())
    n_kayit = 0

    sw = StopWatch()
    son_log = -LOG_PERIYOT_MS
    son_kayit_t = -KAYIT_PERIYOT_MS
    son_deriv_t = 0
    son_rampa_t = 0
    hata_pencere = 0
    turev_son = 0
    dc_duz = BASLA_DC
    hava_t0 = -1
    saha_t0 = -1

    def kaydet(mod, l2, l1, r1, r2, sp, gp, yaw_top, yol, zorla=False):
        nonlocal n_kayit, son_kayit_t
        t = sw.time()
        if not zorla and (t - son_kayit_t < KAYIT_PERIYOT_MS):
            return
        son_kayit_t = t
        vs = int(sol_m.speed() // 10)
        vg = int(sag_m.speed() // 10)
        off = (n_kayit % KAYIT_MAX) * KAYIT_BOY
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
        pack_u16(tampon, off + 17, min(yol, 65535))
        n_kayit += 1

    try:
        while True:
            t = sw.time()
            yaw_top = -hub.imu.heading()
            yol = int((abs(sol_m.angle()) + abs(sag_m.angle())) * 0.5 * MM_DERECE)

            if ok_dugme():
                dur()
                print("KZK", t, "DUR_DUGME", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
                break
            if t >= MAX_SURE_MS or yol >= MAX_YOL_MM:
                dur()
                print("KZK", t, "DUR_TEST_BITTI", 0, 0, 0, 0, 0, 0, yol, int(yaw_top))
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
                    print("KZK", t, "DUR_HAVADA", l2, l1, r1, r2, 0, 0, yol, int(yaw_top))
                    kaydet(4, l2, l1, r1, r2, 0, 0, yaw_top, yol, zorla=True)
                    break
            else:
                hava_t0 = -1

            if min(rl2, rl1, rr1, rr2) < SAHA_DISI_RAW_ESIK:
                if saha_t0 < 0:
                    saha_t0 = t
                elif t - saha_t0 >= SAHA_DISI_MS:
                    dur()
                    print("KZK", t, "DUR_SAHA_DISI", l2, l1, r1, r2, 0, 0, yol, int(yaw_top))
                    kaydet(4, l2, l1, r1, r2, 0, 0, yaw_top, yol, zorla=True)
                    break
            else:
                saha_t0 = -1

            # Sadece ic sensor PD + jiroskop (dis sensorler tamamen devre disi)
            hata = l1 - r1
            if abs(hata) <= OLU_BANT:
                hata = 0

            if t - son_deriv_t >= DERIV_DT_MS:
                turev_son = hata - hata_pencere
                hata_pencere = hata
                son_deriv_t = t

            omega = hub.imu.angular_velocity(Axis.Z)
            duzeltme = kirp(KP_DC * hata + KD_DC * turev_son + K_GYRO * omega, MAX_DUZ_DC)

            if t - son_rampa_t >= 10:
                dc_duz = min(HEDEF_DC, dc_duz + RAMPA_10MS)
                son_rampa_t = t

            sol_p = kirp(dc_duz + duzeltme)
            sag_p = kirp(dc_duz - duzeltme)
            sur_dc(sol_p, sag_p)

            if t - son_log >= LOG_PERIYOT_MS:
                print("KZK", t, "T", l2, l1, r1, r2, int(sol_p * 10), int(sag_p * 10), yol, int(yaw_top))
                son_log = t
            kaydet(0, l2, l1, r1, r2, sol_p, sag_p, yaw_top, yol)
            wait(LOOP_MS)
    finally:
        dur()

    hub.display.icon(Icon.HAPPY)
    adet = min(n_kayit, KAYIT_MAX)
    bas = n_kayit % KAYIT_MAX if n_kayit > KAYIT_MAX else 0
    print("KZD BAS", adet, KAYIT_BOY)
    j = 0
    no = 0
    while j < adet:
        k = min(DOKUM_SATIR, adet - j)
        hx, csum = hex_parca(tampon, bas, KAYIT_MAX, j, k)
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
