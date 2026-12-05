# SLOT 3 - SPIKE Prime Batarya Yuzdesi Gosterici (Pybricks v4.1.3)
# 5x5 ekranda % sarji (0-99) ve hub isiginda durumu gosterir (YESIL >= 8000 mV, SARI >= 7600 mV, KIRMIZI < 7600 mV).

from pybricks.hubs import PrimeHub
from pybricks.parameters import Color, Button
from pybricks.tools import wait

hub = PrimeHub()
mv = hub.battery.voltage()

# SPIKE Prime 2S Li-ion: ~7000 mV (%0) .. ~8350 mV (%100)
pct = int((mv - 7000) * 100 / 1350)
if pct < 0:
    pct = 0
elif pct > 99:
    pct = 99

if mv >= 8000:
    hub.light.on(Color.GREEN)
elif mv >= 7600:
    hub.light.on(Color.YELLOW)
else:
    hub.light.on(Color.RED)

hub.speaker.beep(1200 if mv >= 8000 else 600, 80)
print("PIL_MV", mv, "PCT", pct)
hub.display.number(pct)

# 4 saniye ekranda tut (herhangi bir ok tusuna basilirsa hemen cikar)
for _ in range(80):
    p = hub.buttons.pressed()
    if Button.LEFT in p or Button.RIGHT in p:
        break
    wait(50)
