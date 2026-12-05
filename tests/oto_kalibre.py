# Otomatik Yerinde Kalibrasyon (2.5 sn): 4 sensor siyah/beyaz + motor ve IMU yon dogrulamasi
# Hub: kuzeyking (Bogazici 2) | Sol=E (CCW), Sag=F (CW) | Sensorler soldan saga: C, A, B, D
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Axis
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
sol_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
sag_m = Motor(Port.F, Direction.CLOCKWISE)
s_l2 = ColorSensor(Port.C)
s_l1 = ColorSensor(Port.A)
s_r1 = ColorSensor(Port.B)
s_r2 = ColorSensor(Port.D)

hub.imu.reset_heading(0)
sol_m.reset_angle(0)
sag_m.reset_angle(0)
wait(120)

p_min = [999.0, 999.0, 999.0, 999.0]
p_max = [-1.0, -1.0, -1.0, -1.0]
ornek_sol = None
ornek_sag = None

def olc():
    vals = (s_l2.reflection(), s_l1.reflection(), s_r1.reflection(), s_r2.reflection())
    for i in range(4):
        if vals[i] < p_min[i]:
            p_min[i] = vals[i]
        if vals[i] > p_max[i]:
            p_max[i] = vals[i]
    return vals

hub.speaker.beep(880, 100)
try:
    # 1. Sola ~35 derece don (sol geri, sag ileri)
    sw = StopWatch()
    sol_m.dc(-35)
    sag_m.dc(35)
    while sw.time() < 1100:
        olc()
        hd = hub.imu.heading()
        if ornek_sol is None and sw.time() >= 150:
            ornek_sol = (round(hd, 1), round(hub.imu.angular_velocity(Axis.Z), 1), sol_m.angle(), sag_m.angle())
        if abs(hd) >= 35:
            break
        wait(5)
    sol_m.brake()
    sag_m.brake()
    wait(100)

    # 2. Saga ~+35 dereceye don (sol ileri, sag geri) -> toplam ~70 derece tarama
    sw.reset()
    sol_m.dc(35)
    sag_m.dc(-35)
    bas_hd = hub.imu.heading()
    while sw.time() < 1900:
        olc()
        hd = hub.imu.heading()
        if ornek_sag is None and sw.time() >= 200:
            ornek_sag = (round(hd, 1), round(hub.imu.angular_velocity(Axis.Z), 1), sol_m.angle(), sag_m.angle())
        if abs(hd - bas_hd) >= 70:
            break
        wait(5)
    sol_m.brake()
    sag_m.brake()
    wait(100)

    # 3. Merkeze (0 dereceye) geri don
    sw.reset()
    hd = hub.imu.heading()
    yon = -1 if hd > 0 else 1
    sol_m.dc(32 * yon)
    sag_m.dc(-32 * yon)
    while sw.time() < 900:
        olc()
        if (yon == -1 and hub.imu.heading() <= 2) or (yon == 1 and hub.imu.heading() >= -2):
            break
        wait(5)
finally:
    sol_m.brake()
    sag_m.brake()

hub.speaker.beep(1046, 150)
print("OTO_KALIBRE BAS | pil_mV=", hub.battery.voltage())
print("SOL_KOMUT(-35,+35) => hd,angvel_z,sol_ang,sag_ang =", ornek_sol)
print("SAG_KOMUT(+35,-35) => hd,angvel_z,sol_ang,sag_ang =", ornek_sag)
adlar = ("L2(C)", "L1(A)", "R1(B)", "R2(D)")
for i in range(4):
    print("CAL", adlar[i], "SIYAH=", round(p_min[i], 1), "BEYAZ=", round(p_max[i], 1), "ARALIK=", round(p_max[i] - p_min[i], 1))
print("OTO_KALIBRE SON")
