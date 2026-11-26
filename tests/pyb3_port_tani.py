# pyb-3 (Bogazici 4) SIFIR HAREKETLI Port Tanima + Siyah/Beyaz Kalibrasyon (15 sn)
# Motorlari HIC calistirmaz! Robotu elle siyah cizginin ustunden SOLDAN SAGA yavasca gecir.
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port
from pybricks.pupdevices import ColorSensor, Motor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
print("PYB3_TANI BAS | pil_mV=", hub.battery.voltage())

portlar = (("A", Port.A), ("B", Port.B), ("C", Port.C), ("D", Port.D), ("E", Port.E), ("F", Port.F))
sensorler = []
motorlar = []

for ad, p in portlar:
    try:
        s = ColorSensor(p)
        sensorler.append((ad, s))
        print("PORT", ad, "= COLOR_SENSOR")
        continue
    except Exception:
        pass
    try:
        m = Motor(p)
        motorlar.append((ad, m))
        print("PORT", ad, "= MOTOR (angle=", m.angle(), ")")
        continue
    except Exception:
        pass
    print("PORT", ad, "= BOS")

if len(sensorler) == 4:
    hub.speaker.beep(880, 120)
    print("SIMDI 15 SN BOYUNCA ROBOTU ELLE CIZGININ USTUNDEN SOLDAN SAGA KAYDIR (veya tek tek siyah goster)...")
    pmin = [999.0] * 4
    pmax = [-1.0] * 4
    ilk_siyah_ms = [None] * 4
    sw = StopWatch()
    son_yaz = -500
    while sw.time() < 15000:
        t = sw.time()
        vals = []
        for i, (ad, s) in enumerate(sensorler):
            v = s.reflection()
            vals.append(v)
            if v < pmin[i]:
                pmin[i] = v
            if v > pmax[i]:
                pmax[i] = v
            if ilk_siyah_ms[i] is None and v < pmax[i] - 30:
                ilk_siyah_ms[i] = t
        if t - son_yaz >= 250:
            son_yaz = t
            satir = " ".join(f"{sensorler[i][0]}={vals[i]:4.1f}" for i in range(4))
            print(f"T={t:4d}ms | {satir}")
        wait(10)
    hub.speaker.beep(1046, 150)
    print("--- OZET ---")
    for i, (ad, _) in enumerate(sensorler):
        print(f"CAL Port.{ad}: SIYAH={pmin[i]:.1f} BEYAZ={pmax[i]:.1f} ARALIK={pmax[i]-pmin[i]:.1f} ilk_siyah_ms={ilk_siyah_ms[i]}")
print("PYB3_TANI SON")
