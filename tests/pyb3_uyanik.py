# Motorlara dokunmayan hareketsiz uyanik tutucu (3 dk otomatik uykuyu onler)
from pybricks.hubs import PrimeHub
from pybricks.tools import wait

hub = PrimeHub()
print("PIL_MV", hub.battery.voltage())
print("KZD BEKLE")
acik = False
while True:
    acik = not acik
    hub.display.pixel(2, 2, 40 if acik else 5)
    wait(500)
