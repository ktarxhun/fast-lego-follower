# Sarj takip (Pybricks, PrimeHub). MOTOR KULLANMAZ, robot hareket etmez.
# Kullanim: hub'i USB'ye tak, bu kodu calistir (./run.sh sarj_takip.py veya HUB=pyb-2 ...), istersen baglantiyi kes.
# Ekran: yuzde (0-99). Dolunca gulen yuz + 3 bip (her 60 sn tekrar).
# Uyari (alcak bip): USB takili degil / takili ama sarj etmiyor / sarj devresi sorun bildiriyor.
# Durdurmak: orta tus.

from pybricks.hubs import PrimeHub
from pybricks.parameters import Icon, Button
from pybricks.tools import wait, StopWatch

BOS_MV = 7000      # ~%0 (2S Li-ion, yuk altinda)
DOLU_MV = 8300     # ~%100
UYARI_SN = 30      # sorun bu kadar surerse uyar

hub = PrimeHub()
hub.system.set_stop_button(None)
sw = StopWatch()
DURUM = {0: "SARJ_YOK", 1: "SARJ_OLUYOR", 2: "DOLU", 3: "SORUN"}


def yuzde(mv):
    p = (mv - BOS_MV) * 100 // (DOLU_MV - BOS_MV)
    return max(0, min(100, p))


sorun_t0 = -1
son_log = -30000
son_dolu_bip = -60000
# Programi baslatan orta tus hala basili olabilir: birakilana kadar bekle (yoksa hemen kapanir)
while Button.CENTER in hub.buttons.pressed():
    wait(20)
wait(300)
bas_mv = hub.battery.voltage()
print("SARJ_TAKIP BAS mV", bas_mv, "yuzde", yuzde(bas_mv))
hub.speaker.beep(880, 80)

while True:
    if Button.CENTER in hub.buttons.pressed():
        break
    t = sw.time()
    mv = hub.battery.voltage()
    bagli = hub.charger.connected()
    durum = hub.charger.status()
    p = yuzde(mv)

    if durum == 2:
        hub.display.icon(Icon.HAPPY)
        if t - son_dolu_bip >= 60000:
            for _ in range(3):
                hub.speaker.beep(1500, 150)
                wait(150)
            son_dolu_bip = t
        sorun_t0 = -1
    else:
        # Kayan yazi: "57%" gibi, her karakter yavas ve tek tek (okunur)
        hub.display.text(str(p) + "%", 700, 150)
        sorunlu = (not bagli) or durum in (0, 3)
        if sorunlu:
            if sorun_t0 < 0:
                sorun_t0 = t
            elif t - sorun_t0 >= UYARI_SN * 1000:
                hub.speaker.beep(220, 400)   # alcak uyari
                sorun_t0 = t                 # 30 sn'de bir tekrar
        else:
            sorun_t0 = -1

    if t - son_log >= 30000:
        print("SARJ t=%ds mV=%d yuzde=%d usb=%d durum=%s akim_mA=%d" % (
            t // 1000, mv, p, 1 if bagli else 0, DURUM.get(durum, "?"), hub.charger.current()))
        son_log = t
    wait(1000)

hub.display.icon(Icon.SAD)
print("SARJ_TAKIP SON mV", hub.battery.voltage())
