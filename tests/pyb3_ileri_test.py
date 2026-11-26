# pyb-3 ileri yon testi: ~3 cm "ileri" (varsayim: E sol, F sag) gidip ayni miktar geri gelir.
# Kalibrasyonda (+E,+F) saga (saat yonu) dondurdu; buna gore ileri = E +, F - olmali.
# Kuzey gozle bakar: robot ONCE sensor tarafina mi gitti, arkaya mi?
from pybricks.hubs import PrimeHub
from pybricks.parameters import Port
from pybricks.pupdevices import Motor
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
mE = Motor(Port.E)
mF = Motor(Port.F)
mE.reset_angle(0)
mF.reset_angle(0)
hub.imu.reset_heading(0)
print("PYB3_ILERI BAS | pil_mV=", hub.battery.voltage())
hub.speaker.beep(880, 100)
wait(700)
try:
    sw = StopWatch()
    mE.dc(28)
    mF.dc(-28)
    while sw.time() < 180:
        wait(5)
    mE.brake()
    mF.brake()
    wait(250)
    print("ILERI_KOMUT(E+,F-) sonrasi: E_aci=", mE.angle(), "F_aci=", mF.angle(), "heading=", round(hub.imu.heading(), 1))
    wait(1000)
    mE.run_target(300, 0, wait=False)
    mF.run_target(300, 0)
    wait(200)
finally:
    mE.brake()
    mF.brake()
hub.speaker.beep(1046, 150)
print("GERI_DONUS sonrasi: E_aci=", mE.angle(), "F_aci=", mF.angle(), "heading=", round(hub.imu.heading(), 1))
print("PYB3_ILERI SON")
