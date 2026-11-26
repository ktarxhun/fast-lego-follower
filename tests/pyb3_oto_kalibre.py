# pyb-3 (Bogazici 4) otomatik yerinde kalibrasyon: robot kendisi saga sola donup
# 4 sensoru cizginin ustunden gecirir, port sirasini ve siyah/beyaz degerlerini bulur.
# Motor yonleri bilinmedigi icin once kisa bir deneme darbesiyle donus komutunu bulur.
# Sinirlar: en fazla +-30 derece, %30 guc, her asama zaman tavanli.
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Axis
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
mE = Motor(Port.E)
mF = Motor(Port.F)
adlar = ("A", "B", "C", "D")
sens = (ColorSensor(Port.A), ColorSensor(Port.B), ColorSensor(Port.C), ColorSensor(Port.D))

GUC = 25
ACI = 30.0
PAY = 10.0  # frenden sonraki kayma payi (1. kosuda ~14 derece kaydi)

p_min = [999.0] * 4
p_max = [-1.0] * 4
min_hd = [0.0] * 4


def dur():
    mE.brake()
    mF.brake()


def olc():
    hd = hub.imu.heading()
    for i in range(4):
        v = sens[i].reflection()
        if v < p_min[i]:
            p_min[i] = v
            min_hd[i] = hd
        if v > p_max[i]:
            p_max[i] = v
    return hd


print("PYB3_OTO BAS | pil_mV=", hub.battery.voltage())
hub.imu.reset_heading(0)
mE.reset_angle(0)
mF.reset_angle(0)
wait(150)
hub.speaker.beep(880, 100)

donus_isaret = None
try:
    # 0. Deneme darbesi: E=+GUC, F=+GUC (aynali montajda yerinde doner)
    sw = StopWatch()
    mE.dc(GUC)
    mF.dc(GUC)
    while sw.time() < 120:
        olc()
        wait(5)
    dur()
    wait(150)
    d_hd = hub.imu.heading()
    aE = mE.angle()
    aF = mF.angle()
    print("DENEME (+,+): heading=", round(d_hd, 1), "E_aci=", aE, "F_aci=", aF)
    if abs(d_hd) >= 4:
        donus_isaret = 1   # (+,+) doner
    else:
        donus_isaret = -1  # (+,-) doner
    print("DONUS KOMUTU: E=+, F=", "+" if donus_isaret == 1 else "-")

    def don(yon):
        mE.dc(GUC * yon)
        mF.dc(GUC * yon * donus_isaret)

    # 1. Bir yone ACI kadar don
    ref = 0.0  # baslangic yonu (deneme darbesi sonrasi degil)
    yon1 = 1
    don(yon1)
    sw.reset()
    while sw.time() < 1500:
        hd = olc()
        if abs(hd - ref) >= ACI - PAY and (hd - ref) * yon1 * donus_isaret >= 0:
            break
        wait(5)
    dur()
    wait(120)
    hd1 = hub.imu.heading()
    print("ASAMA1 komut=", yon1, "heading=", round(hd1, 1))

    # 2. Ters yone gec (merkezin ACI kadar otesine)
    don(-yon1)
    sw.reset()
    while sw.time() < 2800:
        hd = olc()
        if abs(hd - ref) >= ACI - PAY and (hd - ref) * (hd1 - ref) < 0:
            break
        wait(5)
    dur()
    wait(120)
    hd2 = hub.imu.heading()
    print("ASAMA2 komut=", -yon1, "heading=", round(hd2, 1))

    # 3. Baslangic yonune geri don
    yon3 = yon1 if (hd2 - ref) * (hd1 - ref) < 0 else -yon1
    don(yon3)
    sw.reset()
    bas = hub.imu.heading()
    while sw.time() < 1500:
        hd = olc()
        if abs(hd - ref) <= 6 or (hd - ref) * (bas - ref) < 0:
            break
        wait(5)
finally:
    dur()

wait(150)
hub.speaker.beep(1046, 150)
print("SON heading=", round(hub.imu.heading(), 1), "E_aci=", mE.angle(), "F_aci=", mF.angle())
for i in range(4):
    print("CAL Port.%s SIYAH=%.1f BEYAZ=%.1f ARALIK=%.1f siyah_heading=%.1f" % (
        adlar[i], p_min[i], p_max[i], p_max[i] - p_min[i], min_hd[i]))
# Pybricks heading: saat yonu (saga donus) pozitif. Sola donunce cizgi saga kayar, once sag
# sensorler gorur -> siyah_heading en negatif olan en sag sensordur.
sira = sorted(range(4), key=lambda i: min_hd[i], reverse=True)
print("SOLDAN_SAGA (siyah_heading buyukten kucuge):", " ".join(adlar[i] for i in sira))
print("PYB3_OTO SON")
