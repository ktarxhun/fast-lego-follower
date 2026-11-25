#!/usr/bin/env python3
"""Sanal robot: main.py'yi DEGISTIRMEDEN bilgisayarda calistirir.

Sahte hub/motor/color_sensor/runloop modulleri, sahanin gercek cizimi (docs/saha-fibonacci-klasik.pdf,
2 mm/piksel) ve robotun gercek olculeri (tekerlek 88 mm, iz 143 mm, sensorler 24 mm arayla) kullanilir.
Cikti gercek robot logu ile ayni formatta yazilir, scripts/eslestir.py ve canli_izle.py onu okuyabilir.

Kullanim (sistem python3, numpy gerekir):
  python3 scripts/simulator.py [--sure 200] [--orta-ileri 135] [--log sim_konsol.log] [--main main.py]
              [--gurultu 0] [--tohum 1] [--baslangic X,Y,YON_DERECE]
Dikkat: sim geometriyi dogru verir (kose yaricapi, sensor mesafesi), surtunme/isik/pil gibi
gercek dunya farklarini vermez. Gercekle karsilastirmadan guvenme (docs/loglar uzerinde dogrula).
"""
import argparse
import builtins
import math
import os
import random
import runpy
import subprocess
import sys
import tempfile
import time
import types
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parent.parent
PDF = KOK / "docs" / "saha-fibonacci-klasik.pdf"
CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "line-follower" / "saha_2mm.npy"
MM_PX = 2.0
W_MM, H_MM = 2000, 2800
MM_PER_DERECE = 0.768        # 88 mm tekerlek
IZ_MM = 147.1   # etkin iz genisligi: 11 gercek logda IMU/enkoder = 0.972 (scripts/kalibre.py), 143 mm olcusu degil
SENSOR_YAR = 6.0             # sensor gorus alani yaricapi (mm), scripts/kalibre_sensor.py ile gercek durum gecisi oranlarina uydu
BEYAZ, SIYAH = 94.0, 24.0    # gercek logdaki medyan okumalar


def saha_goruntusu():
    if CACHE.exists():
        return np.load(CACHE)
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "s"
        subprocess.run(["pdftoppm", "-gray", "-scale-to-x", str(int(W_MM / MM_PX)), "-scale-to-y",
                        str(int(H_MM / MM_PX)), "-singlefile", str(PDF), str(out)], check=True)
        raw = out.with_suffix(".pgm").read_bytes()
    parcalar = raw.split(b"\n", 3)
    w, h = map(int, parcalar[1].split())
    img = np.frombuffer(parcalar[3], dtype=np.uint8).reshape(h, w).copy()
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    np.save(CACHE, img)
    return img


class SimDur(Exception):
    pass


class Dunya:
    def __init__(self, img, args):
        self.img = img
        self.args = args
        self.rng = random.Random(args.tohum)
        bx, by, byon = args.baslangic
        if args.sapma:
            bx += self.rng.uniform(-10, 10) * args.sapma
            by += self.rng.uniform(-5, 5) * args.sapma
            byon += self.rng.uniform(-3, 3) * args.sapma
        self.x, self.y, self.th = bx, by, math.radians(byon)
        self.t = 0.0                      # ms
        self.hedef = {0: 0.0, 1: 0.0}     # port A=0 (sag), B=1 (sol) hedef hiz (deg/s)
        self.hiz = {0: 0.0, 1: 0.0}
        self.ivme = {0: 1000.0, 1: 1000.0}
        self.poz = {0: 0.0, 1: 0.0}
        self.yaw0 = 0.0
        self.yol = 0.0
        self.disari = False
        self.orta_ileri = args.orta_ileri
        self.yar = getattr(args, "yar", SENSOR_YAR)
        self.beyaz = getattr(args, "beyaz", BEYAZ)
        self.siyah = getattr(args, "siyah", SIYAH)
        self.iz = [] if getattr(args, "iz", True) else None
        self.gozlem = getattr(args, "gozlem", None)   # GUI kancasi: her ~20 sim-ms'de cagrilir
        self._son_gozlem = 0.0
        # sensor: (ileri mm, yanal mm, sol +)
        yi = getattr(args, "yan_ileri", 120.0)
        yy = getattr(args, "yan_yan", 24.0)
        self.sensor = {3: (self.orta_ileri, 0.0), 4: (yi, yy), 5: (yi, -yy)}  # D, E, F
        if getattr(args, "sensorler", None):   # ozel yerlesim: {port: (ileri mm, yanal mm sol +)}
            self.sensor = dict(args.sensorler)

    def adim(self, ms):
        dt = ms / 1000.0
        # motor hiz kaymasi (ivme siniri)
        k = 1.0 - math.exp(-ms / self.args.tau)
        for p in (0, 1):
            self.hiz[p] += (self.hedef[p] - self.hiz[p]) * k
            self.poz[p] += self.hiz[p] * dt
        vL = -self.hiz[1] * MM_PER_DERECE * self.args.hiz_faktor      # port B ters
        vR = self.hiz[0] * MM_PER_DERECE * self.args.hiz_faktor
        v = (vL + vR) / 2.0
        w = (vR - vL) / IZ_MM
        self.x += v * math.cos(self.th + w * dt / 2) * dt
        self.y += v * math.sin(self.th + w * dt / 2) * dt
        self.th += w * dt
        self.yol += v * dt
        self.t += ms
        if self.iz is not None and int(self.t) % 20 == 0:
            self.iz.append((self.t, self.x, self.y, self.th))
        if self.gozlem is not None and self.t - self._son_gozlem >= 20:
            self._son_gozlem = self.t
            self.gozlem(self)

    def ilerle(self, ms):
        kalan = ms
        while kalan > 0:
            a = min(1.0, kalan)
            self.adim(a)
            kalan -= a
        if self.t > self.args.sure * 1000:
            raise SimDur("sure doldu")

    def yansima(self, port):
        ileri, yanal = self.sensor[port]
        c, s = math.cos(self.th), math.sin(self.th)
        cx = self.x + c * ileri - s * yanal
        cy = self.y + s * ileri + c * yanal
        top = 0.0
        n = 0
        disarida = 0
        for dx, dy in ((0, 0),) + tuple((self.yar * math.cos(k * math.pi / 4), self.yar * math.sin(k * math.pi / 4)) for k in range(8)):
            px = int(round((cx + dx) / MM_PER_PX_))
            py = int(round((H_MM - (cy + dy)) / MM_PER_PX_))
            if 0 <= py < self.img.shape[0] and 0 <= px < self.img.shape[1]:
                top += float(self.img[py, px]) / 255.0
            else:
                disarida += 1   # saha disi: gercekte robot dusunce 0 okudu
            n += 1
        if disarida == n:
            return 0
        g = top / n
        v = self.siyah + g * (self.beyaz - self.siyah)
        if self.args.gurultu:
            v += self.rng.gauss(0, self.args.gurultu)
        return int(max(0, min(100, round(v))))


MM_PER_PX_ = MM_PX


def sahte_moduller(dunya, log):
    # time (MicroPython uzantilari)
    time.ticks_ms = lambda: int(dunya.t)
    time.ticks_diff = lambda a, b: a - b
    time.sleep_ms = lambda ms: None

    class _Bekle:
        def __init__(self, ms):
            self.ms = ms

        def __await__(self):
            yield self.ms

    ek = 1.2  # gercekte 10 ms uyku + sensor okuma vb. ~11.2 ms dongu

    runloop = types.ModuleType("runloop")
    runloop.sleep_ms = lambda ms: _Bekle(ms + ek)

    def run(*coros):
        for c in coros:
            while True:
                try:
                    ms = c.send(None)
                except StopIteration:
                    break
                dunya.ilerle(ms)
    runloop.run = run

    motor = types.ModuleType("motor")

    def m_run(port, velocity, *, acceleration=1000):
        dunya.hedef[port] = float(velocity)
        dunya.ivme[port] = float(acceleration)
    motor.run = m_run

    def m_stop(port, *, stop=0):
        dunya.hedef[port] = 0.0
        dunya.hiz[port] = 0.0
    motor.stop = m_stop
    motor.relative_position = lambda port: int(dunya.poz[port])
    motor.absolute_position = lambda port: int(dunya.poz[port]) % 360
    motor.reset_relative_position = lambda port, pos: dunya.poz.__setitem__(port, float(pos))
    motor.velocity = lambda port: int(dunya.hiz[port])

    color_sensor = types.ModuleType("color_sensor")
    color_sensor.reflection = lambda port: dunya.yansima(port)

    hub = types.ModuleType("hub")
    hub.port = types.SimpleNamespace(A=0, B=1, C=2, D=3, E=4, F=5)
    lm = types.SimpleNamespace(show_image=lambda *a, **k: None, IMAGE_ARROW_N=0, IMAGE_NO=1,
                               show=lambda *a, **k: None, write=lambda *a, **k: None)
    hub.light_matrix = lm
    hub.sound = types.SimpleNamespace(volume=lambda v: None,
                                      beep=lambda f=440, ms=200, *a, **k: _Bekle(ms))

    def tilt():
        yaw = math.degrees(dunya.th) * 10 - dunya.yaw0
        yaw = (yaw + 1800) % 3600 - 1800
        return (int(yaw), 0, 0)

    def reset_yaw(a):
        dunya.yaw0 = math.degrees(dunya.th) * 10 - a * 10
    hub.motion_sensor = types.SimpleNamespace(tilt_angles=tilt, reset_yaw=reset_yaw)

    for ad, mod in (("hub", hub), ("motor", motor), ("color_sensor", color_sensor), ("runloop", runloop)):
        sys.modules[ad] = mod


def ana():
    ap = argparse.ArgumentParser()
    ap.add_argument("--main", default=str(KOK / "main.py"))
    ap.add_argument("--sure", type=float, default=200.0, help="sim suresi siniri (sn)")
    ap.add_argument("--orta-ileri", type=float, default=135.0, help="orta sensorun aksa mesafesi (mm)")
    ap.add_argument("--log", default=str(KOK / "sim_konsol.log"))
    ap.add_argument("--tau", type=float, default=60.0, help="motor hiz gecikmesi zaman sabiti (ms), gercek pivot ramp'ina gore")
    ap.add_argument("--ayar", action="append", default=[], help="main.py sabitini gecici degistir: ANAHTAR=DEGER (tekrarlanabilir)")
    ap.add_argument("--gurultu", type=float, default=6.0, help="sensor gurultusu (std), kalibre: 6")
    ap.add_argument("--sapma", type=float, default=0.0, help="baslangic konum/yon sapmasi olcegi (1 = +-10 mm, +-3 derece)")
    ap.add_argument("--hiz-faktor", type=float, default=1.0, help="gercek tekerlek hizi / komut (kalibrasyon)")
    ap.add_argument("--tohum", type=int, default=1)
    ap.add_argument("--baslangic", default="300,2600,0", help="X,Y,YON_DERECE (sol alt kose 0,0; dogu 0)")
    a = ap.parse_args()
    a.baslangic = tuple(float(v) for v in a.baslangic.split(","))
    return a


def kos(a):
    img = saha_goruntusu()
    dunya = Dunya(img, a)
    logf = open(a.log, "w", encoding="utf-8")

    satir_cb = getattr(a, "satir_cb", None)

    def sim_print(*args, **kw):
        satir = " ".join(str(x) for x in args)
        logf.write(satir + "\n")
        if satir_cb is not None:
            satir_cb(satir)
    eski_print = builtins.print
    builtins.print = sim_print
    sahte_moduller(dunya, logf)
    sebep = "program bitti"
    try:
        sys.path.insert(0, str(Path(a.main).resolve().parent))
        kaynak = open(a.main, encoding="utf-8").read()
        for kv in getattr(a, "ayar", []):
            k, v = kv.split("=", 1)
            import re
            kaynak, n = re.subn(r"(?m)^%s\s*=\s*[^#\n]*" % re.escape(k), "%s = %s" % (k, v), kaynak, count=1)
            if n != 1:
                raise SystemExit("ayar bulunamadi: " + k)
        exec(compile(kaynak, a.main, "exec"), {"__name__": "__sim_main__", "__file__": a.main})
    except SimDur as e:
        sebep = str(e)
    finally:
        builtins.print = eski_print
        logf.close()
    return dunya, sebep


def ozet(dunya, sebep, logyol):
    ks, axs = [], []
    onceki = None
    for satir in open(logyol, encoding="utf-8"):
        p = satir.split()
        if len(p) >= 2 and p[0].isdigit():
            d = p[1]
            t = int(p[0])
            if d == "K" and (not ks or t - ks[-1] > 500):
                ks.append(t)
            if d in ("A", "X") and d != onceki and t > 3000:
                axs.append((t, d))
            onceki = d
    print(f"bitis sebebi: {sebep}, sim suresi {dunya.t / 1000:.1f} sn, net yol {dunya.yol:.0f} mm")
    print(f"son konum x={dunya.x:.0f} y={dunya.y:.0f} yon={math.degrees(dunya.th) % 360:.0f} derece")
    print(f"kavsak gruplari ({len(ks)}): {[round(t / 1000, 1) for t in ks]}")
    print(f"kayip (A/X) olaylari: {[(round(t / 1000, 1), d) for t, d in axs]}")
    kurt = [l.split() for l in open(logyol, encoding="utf-8") if l.startswith("KURT ")]
    print(f"kurtarma denemeleri ({len(kurt)}): " + str([(round(int(k[1]) / 1000, 1), int(k[2]), int(k[-1])) for k in kurt]))
    for l in open(logyol, encoding="utf-8"):
        if l.startswith(("PARK", "KURTARMA_BASARISIZ", "SURE_DOLDU", "HAVADA")):
            print("son durum satiri:", l.strip())


if __name__ == "__main__":
    args = ana()
    d, sebep = kos(args)
    ozet(d, sebep, args.log)
