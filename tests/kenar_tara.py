# Hareketsiz + yerinde yavas salinimla saha kenari vs siyah bant ham reflection olcumu
# Robot ileri gitmez: 0 -> +50 deg (sola, L2 kenara) -> -35 deg (saga, L2 cizgiye) -> 0 deg
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port, Direction, Button
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait, StopWatch


def main():
    hub = PrimeHub()
    sol_m = Motor(Port.E, Direction.COUNTERCLOCKWISE)
    sag_m = Motor(Port.F, Direction.CLOCKWISE)
    s_l2 = ColorSensor(Port.C)
    s_l1 = ColorSensor(Port.A)
    s_r1 = ColorSensor(Port.B)
    s_r2 = ColorSensor(Port.D)

    def dur():
        sol_m.brake()
        sag_m.brake()

    def ok_dugme():
        p = hub.buttons.pressed()
        return (Button.LEFT in p) or (Button.RIGHT in p)

    print("PIL_MV", hub.battery.voltage())
    hub.imu.reset_heading(0)
    wait(100)
    sw = StopWatch()

    def oku(faz):
        yaw = -hub.imu.heading()
        rl2 = s_l2.reflection()
        rl1 = s_l1.reflection()
        rr1 = s_r1.reflection()
        rr2 = s_r2.reflection()
        print("TAR", sw.time(), faz, int(yaw * 10), rl2, rl1, rr1, rr2)
        return yaw, rl2, rl1, rr1, rr2

    try:
        # 1. Baslangic noktasinda hareketsiz 5 okuma
        for _ in range(5):
            oku("BAS")
            wait(30)

        # 2. Yavasca sola (+52 deg) don: L2 saha kenarina/disina cikar
        t0 = sw.time()
        sol_m.run(-150)
        sag_m.run(150)
        while sw.time() - t0 < 2200:
            if ok_dugme():
                break
            yaw, rl2, rl1, rr1, rr2 = oku("SOL")
            if yaw >= 52.0:
                break
            if rl2 < 2.0 and rl1 < 2.0 and rr1 < 2.0 and rr2 < 2.0:
                break
            wait(25)
        dur()
        wait(120)
        # Kenar ucunda HSV de oku
        print("HSV_SOL", s_l2.hsv(), s_l1.hsv(), s_r1.hsv(), s_r2.hsv())

        # 3. Yavasca saga (-38 deg) don: L2 ve L1 gercek GAP siyah cizgisinden gecer
        t0 = sw.time()
        sol_m.run(150)
        sag_m.run(-150)
        while sw.time() - t0 < 3200:
            if ok_dugme():
                break
            yaw, rl2, rl1, rr1, rr2 = oku("SAG")
            if yaw <= -38.0:
                break
            wait(25)
        dur()
        wait(120)

        # 4. Baslangic acisina (0 deg) geri don
        t0 = sw.time()
        sol_m.run(-150)
        sag_m.run(150)
        while sw.time() - t0 < 1800:
            if ok_dugme():
                break
            yaw = -hub.imu.heading()
            if yaw >= -1.0:
                break
            wait(20)
        dur()
        oku("SON")
    finally:
        dur()
    print("TAR_BITTI")


main()
