# Pybricks 4 Sensor Beyaz / Siyah / Hava Kalibrasyonu (MOTORLAR KAPALI)
# Hub: kuzeyking (Bogazici 2 sasisi) | Soldan saga: C (L2), A (L1), B (R1), D (R2)
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port
from pybricks.pupdevices import ColorSensor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
s_l2 = ColorSensor(Port.C)
s_l1 = ColorSensor(Port.A)
s_r1 = ColorSensor(Port.B)
s_r2 = ColorSensor(Port.D)

print("KALIBRE BAS | pil_mV=", hub.battery.voltage())
hub.speaker.beep(880, 150)

# Asama 1 (4.5 sn): Cizgi ustunde saga-sola gezdir (beyaz + siyah min/max)
p_min = [999.0, 999.0, 999.0, 999.0]
p_max = [-1.0, -1.0, -1.0, -1.0]
sw = StopWatch()
while sw.time() < 4500:
    vals = (s_l2.reflection(), s_l1.reflection(), s_r1.reflection(), s_r2.reflection())
    for i in range(4):
        if vals[i] < p_min[i]:
            p_min[i] = vals[i]
        if vals[i] > p_max[i]:
            p_max[i] = vals[i]
    wait(10)

# Asama 2: 2 bip -> robotu havaya kaldir (2.5 sn)
hub.speaker.beep(660, 120)
wait(150)
hub.speaker.beep(660, 120)
print("KALDIR")
wait(600)

h_min = [999.0, 999.0, 999.0, 999.0]
h_max = [-1.0, -1.0, -1.0, -1.0]
sw.reset()
while sw.time() < 1800:
    vals = (s_l2.reflection(), s_l1.reflection(), s_r1.reflection(), s_r2.reflection())
    for i in range(4):
        if vals[i] < h_min[i]:
            h_min[i] = vals[i]
        if vals[i] > h_max[i]:
            h_max[i] = vals[i]
    wait(10)

hub.speaker.beep(1046, 200)
adlar = ("L2(C)", "L1(A)", "R1(B)", "R2(D)")
for i in range(4):
    print("SONUC", adlar[i], "SIYAH=", round(p_min[i], 1), "BEYAZ=", round(p_max[i], 1), "HAVA_MAX=", round(h_max[i], 1))
print("KALIBRE SON")
