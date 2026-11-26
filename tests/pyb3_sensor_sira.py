# pyb-3 elle sensor sirasi testi (MOTORLAR HIC DONMEZ)
# Her bip sesinde Kuzey siyah cizgiyi bir sonraki sensorun altina koyar:
# 1. bip = EN SOL sensor, 4. bip = EN SAG sensor.
# Kod, o an siyahi goren (yeni) portu kaydeder, sensor tekrar beyaza donunce sonraki bipi calar.
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port
from pybricks.pupdevices import ColorSensor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
adlar = ("A", "B", "C", "D")
sens = (ColorSensor(Port.A), ColorSensor(Port.B), ColorSensor(Port.C), ColorSensor(Port.D))
SIYAH = 45      # bunun alti siyah (kalibrasyon: siyah ~14, beyaz ~99)
BEYAZ = 75      # bunun ustu beyaz
TUT_MS = 250    # siyah en az bu kadar surekli gorulmeli
ADIM_MS = 25000 # her adim icin bekleme tavani

print("PYB3_SIRA BAS | pil_mV=", hub.battery.voltage())
sira = []
siyah_deger = {}
for adim in range(4):
    hub.speaker.beep(880, 150)
    print("ADIM", adim + 1, "-> cizgiyi", ("EN SOL", "SOL ORTA", "SAG ORTA", "EN SAG")[adim], "sensorun altina koy")
    sw = StopWatch()
    aday = None
    aday_t = 0
    bulundu = None
    while sw.time() < ADIM_MS:
        v = [s.reflection() for s in sens]
        en = min((i for i in range(4) if adlar[i] not in sira), key=lambda i: v[i])
        if v[en] < SIYAH:
            if aday != en:
                aday = en
                aday_t = sw.time()
            elif sw.time() - aday_t >= TUT_MS:
                bulundu = en
                siyah_deger[adlar[en]] = v[en]
                break
        else:
            aday = None
        wait(10)
    if bulundu is None:
        print("ADIM", adim + 1, "ZAMAN ASIMI, siyah gorulmedi")
        break
    sira.append(adlar[bulundu])
    print("ADIM", adim + 1, "= Port.%s (siyah=%.1f)" % (adlar[bulundu], siyah_deger[adlar[bulundu]]))
    hub.speaker.beep(1320, 60)
    # sensor beyaza donene kadar bekle (en fazla 5 sn)
    sw.reset()
    while sw.time() < 5000 and sens[bulundu].reflection() < BEYAZ:
        wait(10)
    wait(300)

hub.speaker.beep(1046, 300)
print("SOLDAN_SAGA:", " ".join(sira))
print("PYB3_SIRA SON")
