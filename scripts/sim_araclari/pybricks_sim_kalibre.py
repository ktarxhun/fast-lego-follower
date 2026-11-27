"""pybricks_sim.py kopyasi + ileri yon tutunma siniri (A_ILERI). 27 Kas 2026, Claude Code.
Gercek loga kalibrasyon: kuzeyking rekor kosusu (23,80 sn) en iyi vmax_ref_deg=1095*0.91..0.92, grip_omega=280, A_ILERI=2500 ile oturuyor.
Orijinal pybricks_sim.py degistirilmedi.
"""
#!/usr/bin/env python3
"""Pybricks dijital ikiz simulatoru: main.py'yi DEGISTIRMEDEN gercek Fibonacci pistinde kosturur.

Gercek kuzeyking (Bogazici 2) KZD loglarindan kalibre edilmis fizik:
- 88 mm tekerlek (0.768 mm/deg), etkin iz 147.1 mm
- 4 renk sensoru (C/L2 +1 stud onde -36 mm, A/L1 -12 mm, B/R1 +12 mm, D/R2 +1 stud onde +36 mm)
- Motor DC hiz egrisi, ivmelenme/fren zaman sabiti ve motor.speed() 30 ms filtre gecikmesi
- Zemin tutunma tavani ve patinaj modeli (tozlu lastik ~275-315 deg/s, temiz lastik ~380+ deg/s)
- Hem CCW hem CW yon destegi; gercek KZK + KZD log formati uretir (kazak_analiz.py ile tam uyumlu).
"""
import argparse
import builtins
import io
import math
import os
import runpy
import sys
import types
from collections import deque
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import saha_olcu  # noqa: E402
from simulator import MM_PX, saha_goruntusu  # noqa: E402

KOK = Path(__file__).resolve().parent.parent
MM_DERECE = 0.768
IZ_MM = 147.1

# oto_kalibre.py ham siyah/beyaz degerleri: L2(C), L1(A), R1(B), R2(D)
CAL_MIN = (7.2, 7.1, 8.0, 7.0)
CAL_MAX = (56.2, 61.3, 66.0, 57.7)


A_ILERI = 1e9  # mm/s^2, varsayilan sinirsiz (orijinal davranis)


class SimStop(Exception):
    pass


class PybricksSimWorld:
    def __init__(self, img, x0, y0, h0_rad, pil_mv=8050, grip_omega=315.0,
                 max_sure_ms=42000, sensor_ileri=85.0, dis_one=8.0,
                 ic_y=12.0, dis_y=36.0, sensor_r=4.5, stop_after_lap_mm=450.0,
                 log_buf=None, iz_mm=IZ_MM, vmax_ref_deg=1095.0,
                 port_sira="CABD", cal_min=CAL_MIN, cal_max=CAL_MAX, sol_port="E",
                 disli_oran=1.0, beyaz_oran=0.90, olu_dc=0.0, don_verim=0.90):
        self.img = img
        # PYB2 (Claude Code, 27 Kas): gercek donus logunda motor hizi v = a*(dc - ~9.6) (surtunme olu bolgesi)
        # ve yaw hizi teker kinematigine ~1.0 oraninda uyuyor; kuzeyking kalibrasyonu (olu bolge yok, 0.90 verim,
        # 280 tavan) PYB2 yayini ~%45 genis cizdiriyordu.
        self.olu_dc = float(olu_dc)
        self.don_verim = float(don_verim)
        self.sol_port = sol_port
        self.cal_min = tuple(cal_min)
        self.cal_max = tuple(cal_max)
        self.disli_oran = float(disli_oran)
        self.mm_derece = MM_DERECE * self.disli_oran
        self.beyaz_oran = float(beyaz_oran)
        self.H_px, self.W_px = img.shape
        self.x = float(x0)
        self.y = float(y0)
        self.h = float(h0_rad)       # rad, CCW = +
        self.h0 = float(h0_rad)
        self.t_ms = 0.0
        self.max_sure_ms = float(max_sure_ms)
        self.pil_mv = int(pil_mv)
        self.grip_omega = float(grip_omega)  # deg/s max sustained turn rate
        self.iz_mm = float(iz_mm)
        self.vmax_ref_deg = float(vmax_ref_deg)
        self.stop_after_lap_mm = float(stop_after_lap_mm)
        self.log_buf = log_buf

        # Sensor offsets in robot frame (x forward, y left). port_sira soldan saga L2, L1, R1, R2
        # (kuzeyking "CABD", pyb-3 "DABC"). cal_min/cal_max ayni sirada (L2, L1, R1, R2).
        ps = port_sira
        self.sensor_pos = {
            ps[0]: (sensor_ileri + dis_one, +dis_y, 0),
            ps[1]: (sensor_ileri, +ic_y, 1),
            ps[2]: (sensor_ileri, -ic_y, 2),
            ps[3]: (sensor_ileri + dis_one, -dis_y, 3),
        }
        self.sensor_r = float(sensor_r)

        # Motor state: index 0=Left(E), 1=Right(F)
        # Calibrated from real r2 (29.86s) / v2.2 (27.25s) / v2.4 (28.44s) KZD logs: ~1095 deg/s @ 100% DC, 8050 mV
        self.v_max_deg = self.vmax_ref_deg * (self.pil_mv / 8050.0)
        self.v = [0.0, 0.0]          # true wheel angular speed (deg/s)
        self.ang = [0.0, 0.0]        # wheel angle (deg)
        self.cmd_mode = ["brake", "brake"]  # "dc", "brake", "hold", "stop"
        self.cmd_dc = [0.0, 0.0]
        # ~30 ms speed() measurement lag
        self.v_hist = [deque([0.0] * 15, maxlen=15), deque([0.0] * 15, maxlen=15)]
        self.omega_z = 0.0           # deg/s, CCW = + (same as Pybricks Axis.Z)
        self.total_yol = 0.0
        self.bitis_t = None
        self.bitis_yol = None
        self.dugme_bas = False
        self.dumping = False
        self.sensor_r = float(sensor_r)

        # Precompute 25-point sub-pixel disk sample offsets in mm (smooth readings on 2 mm/px grid)
        pts = [(0.0, 0.0)]
        for frac in (0.45, 0.85):
            for k in range(12):
                ang = k * math.pi / 6.0
                pts.append((self.sensor_r * frac * math.cos(ang), self.sensor_r * frac * math.sin(ang)))
        self.disk_pts = pts

    def step(self, dt_ms):
        sub = max(1, int(round(dt_ms / 1.0)))
        dt = (dt_ms / 1000.0) / sub
        for _ in range(sub):
            self._substep(dt)
        self.t_ms += dt_ms
        if self.t_ms >= self.max_sure_ms:
            self.dugme_bas = True
        if self.bitis_yol is not None and (self.total_yol - self.bitis_yol) >= self.stop_after_lap_mm:
            self.dugme_bas = True

    def _substep(self, dt):
        # Update both motors with first-order electromechanical dynamics
        for i in range(2):
            mode = self.cmd_mode[i]
            vi = self.v[i]
            if mode == "dc":
                if self.olu_dc > 0.0:
                    mag = max(0.0, abs(self.cmd_dc[i]) - self.olu_dc) / (100.0 - self.olu_dc)
                    vt = math.copysign(mag * self.v_max_deg, self.cmd_dc[i])
                else:
                    vt = (self.cmd_dc[i] / 100.0) * self.v_max_deg
                if vi * vt < 0 or abs(vt) < abs(vi):
                    tau = 0.088
                else:
                    tau = 0.115
                if self.olu_dc <= 0.0 and abs(self.cmd_dc[i]) < 8.0:
                    vt = 0.0
                    tau = 0.092
            elif mode == "brake":
                vt = 0.0
                tau = 0.092
            elif mode == "hold":
                vt = 0.0
                tau = 0.055
            else:
                vt = 0.0
                tau = 0.280
            vi += (vt - vi) * (1.0 - math.exp(-dt / tau))
            self.v[i] = vi
            self.ang[i] += vi * dt

        for i in range(2):
            prev = self.v_hist[i][-1]
            alpha = 1.0 - math.exp(-dt / 0.028)
            self.v_hist[i].append(prev + (self.v[i] - prev) * alpha)

        # Differential drive kinematics + calibrated tire traction & rotational inertia
        vs_mm = self.v[0] * self.mm_derece
        vg_mm = self.v[1] * self.mm_derece
        v_hedef = 0.5 * (vs_mm + vg_mm)
        # ILERI YON TUTUNMA (Claude Code, gercek loga kalibrasyon icin): zemin hizi en fazla A_ILERI mm/s^2 ile degisir,
        # teker (enkoder) fazlasi patinaj olarak doner
        if not hasattr(self, 'v_zemin'):
            self.v_zemin = 0.0
        dv = v_hedef - self.v_zemin
        lim = A_ILERI * dt
        self.v_zemin += max(-lim, min(lim, dv))
        v_lin = self.v_zemin
        om_enc_rad = (vg_mm - vs_mm) / self.iz_mm
        om_enc_deg = math.degrees(om_enc_rad)

        abs_om = abs(om_enc_deg)
        if abs_om < 1e-6:
            om_target_deg = 0.0
            slip_excess = 0.0
        else:
            eff_om = self.don_verim * abs_om
            cap = self.grip_omega
            om_mag = cap * math.tanh(eff_om / cap)
            om_target_deg = math.copysign(om_mag, om_enc_deg)
            slip_excess = max(0.0, abs_om - om_mag)

        # Chassis rotational inertia (~25 ms lag)
        self.omega_z += (om_target_deg - self.omega_z) * (1.0 - math.exp(-dt / 0.025))
        om_real_rad = math.radians(self.omega_z)

        # Slight forward understeer during heavy tire slip (patinaj)
        if slip_excess > 45.0:
            v_lin += 0.30 * (slip_excess - 45.0) * (self.iz_mm / 180.0)

        self.h += om_real_rad * dt
        self.x += v_lin * math.cos(self.h) * dt
        self.y += v_lin * math.sin(self.h) * dt
        self.total_yol = 0.5 * (abs(self.ang[0]) + abs(self.ang[1])) * self.mm_derece

    def read_reflection(self, port_name):
        sx, sy, idx = self.sensor_pos[port_name]
        ch = math.cos(self.h)
        sh = math.sin(self.h)
        wx = self.x + sx * ch - sy * sh
        wy = self.y + sx * sh + sy * ch
        if wx < 0.0 or wx >= 2000.0 or wy < 0.0 or wy >= 2800.0:
            return 1.5
        acc = 0.0
        cnt = 0
        for dx, dy in self.disk_pts:
            ix = int(round((wx + dx) / MM_PX))
            iy = int(round((2800.0 - (wy + dy)) / MM_PX))
            if 0 <= ix < self.W_px and 0 <= iy < self.H_px:
                acc += float(self.img[iy, ix])
                cnt += 1
        if cnt == 0:
            return 1.5
        gray = acc / cnt / 255.0
        # Real sensor reads ~88-99% on white mat depending on sensor height
        return self.cal_min[idx] + gray * self.beyaz_oran * (self.cal_max[idx] - self.cal_min[idx])


def make_pybricks_modules(world):
    # pybricks.parameters
    params = types.ModuleType("pybricks.parameters")

    class Port:
        A = "A"
        B = "B"
        C = "C"
        D = "D"
        E = "E"
        F = "F"

    class Direction:
        CLOCKWISE = 1
        COUNTERCLOCKWISE = -1

    class Axis:
        X = "X"
        Y = "Y"
        Z = "Z"

    class Button:
        LEFT = "LEFT"
        RIGHT = "RIGHT"
        CENTER = "CENTER"
        BLUETOOTH = "BLUETOOTH"

    class Icon:
        ARROW_UP = "ARROW_UP"
        HAPPY = "HAPPY"
        SAD = "SAD"
        TRUE = "TRUE"

    params.Port = Port
    params.Direction = Direction
    params.Axis = Axis
    params.Button = Button
    params.Icon = Icon

    # pybricks.tools
    tools = types.ModuleType("pybricks.tools")

    class StopWatch:
        def __init__(self):
            self._t0 = world.t_ms

        def time(self):
            return int(round(world.t_ms - self._t0))

        def reset(self):
            self._t0 = world.t_ms

    def wait(ms):
        if ms <= 0 or world.dumping:
            return
        world.step(float(ms))

    tools.StopWatch = StopWatch
    tools.wait = wait

    # pybricks.pupdevices
    pup = types.ModuleType("pybricks.pupdevices")

    class Motor:
        def __init__(self, port, positive_direction=Direction.CLOCKWISE):
            self.port = port
            self.idx = 0 if port == world.sol_port else 1  # 0 = sol teker
            self._zero = 0.0

        def reset_angle(self, angle=0):
            self._zero = world.ang[self.idx] - float(angle)

        def angle(self):
            return world.ang[self.idx] - self._zero

        def speed(self):
            return world.v_hist[self.idx][-1]

        def dc(self, duty):
            world.cmd_mode[self.idx] = "dc"
            world.cmd_dc[self.idx] = max(-100.0, min(100.0, float(duty)))

        def brake(self):
            world.cmd_mode[self.idx] = "brake"
            world.cmd_dc[self.idx] = 0.0

        def hold(self):
            world.cmd_mode[self.idx] = "hold"
            world.cmd_dc[self.idx] = 0.0

        def stop(self):
            world.cmd_mode[self.idx] = "stop"
            world.cmd_dc[self.idx] = 0.0

    class ColorSensor:
        def __init__(self, port):
            self.port = port

        def reflection(self):
            return world.read_reflection(self.port)

    pup.Motor = Motor
    pup.ColorSensor = ColorSensor

    # pybricks.hubs
    hubs = types.ModuleType("pybricks.hubs")

    class _IMU:
        def __init__(self):
            self._h0 = world.h

        def ready(self):
            return True

        def reset_heading(self, angle=0.0):
            self._h0 = world.h + math.radians(float(angle))

        def heading(self):
            # Pybricks SPIKE Prime heading: CW = +, CCW = -
            return -math.degrees(world.h - self._h0)

        def angular_velocity(self, axis=Axis.Z):
            # Empirically verified on kuzeyking: left turn (CCW) = +deg/s
            return world.omega_z

    class _Buttons:
        def pressed(self):
            if world.dugme_bas:
                return {Button.RIGHT}
            return set()

    class _Battery:
        def voltage(self):
            return world.pil_mv

    class _Display:
        def icon(self, _):
            pass

        def char(self, _):
            pass

        def number(self, _):
            pass

        def text(self, _):
            pass

        def off(self):
            pass

    class _Light:
        def on(self, _):
            pass

        def off(self):
            pass

    class _Speaker:
        def beep(self, freq=500, dur=100):
            pass

    class PrimeHub:
        def __init__(self):
            self.imu = _IMU()
            self.buttons = _Buttons()
            self.battery = _Battery()
            self.display = _Display()
            self.light = _Light()
            self.speaker = _Speaker()

    hubs.PrimeHub = PrimeHub

    pb = types.ModuleType("pybricks")
    pb.hubs = hubs
    pb.parameters = params
    pb.pupdevices = pup
    pb.tools = tools
    return {
        "pybricks": pb,
        "pybricks.hubs": hubs,
        "pybricks.parameters": params,
        "pybricks.pupdevices": pup,
        "pybricks.tools": tools,
        "umath": math,
    }


def start_pose(yon="ccw", bas_mm=5350.0, sensor_ileri=85.0):
    img = saha_goruntusu()
    import kazak_analiz as ka
    _, ref, olcu = ka.saha()
    R = ka.rota(ref, olcu, yon, bas_mm)
    h0 = R["h0"]
    x0 = float(R["x"][0]) - sensor_ileri * math.cos(h0)
    y0 = float(R["y"][0]) - sensor_ileri * math.sin(h0)
    return img, x0, y0, h0


def run_sim(script_path, yon="ccw", bas_mm=5350.0, pil_mv=8050, grip_omega=300.0,
            sensor_ileri=85.0, max_sure_ms=42000, log_out=None,
            iz_mm=IZ_MM, dis_one=8.0, ic_y=12.0, dis_y=36.0, vmax_ref_deg=1095.0,
            port_sira="CABD", cal_min=CAL_MIN, cal_max=CAL_MAX, sol_port="E",
            disli_oran=1.0, sensor_r=4.5, beyaz_oran=0.90, olu_dc=0.0, don_verim=0.90):
    img, x0, y0, h0 = start_pose(yon=yon, bas_mm=bas_mm, sensor_ileri=sensor_ileri)
    buf = io.StringIO()
    world = PybricksSimWorld(
        img, x0, y0, h0, pil_mv=pil_mv, grip_omega=grip_omega,
        sensor_ileri=sensor_ileri, max_sure_ms=max_sure_ms, log_buf=buf,
        iz_mm=iz_mm, dis_one=dis_one, ic_y=ic_y, dis_y=dis_y, vmax_ref_deg=vmax_ref_deg,
        port_sira=port_sira, cal_min=cal_min, cal_max=cal_max, sol_port=sol_port,
        disli_oran=disli_oran, sensor_r=sensor_r, beyaz_oran=beyaz_oran, olu_dc=olu_dc, don_verim=don_verim
    )
    mods = make_pybricks_modules(world)
    saved_mods = {k: sys.modules.get(k) for k in mods}
    orig_print = builtins.print

    def sim_print(*args, **kwargs):
        line = " ".join(str(a) for a in args)
        buf.write(line + "\n")
        if "BITIS_ADAY" in line and world.bitis_t is None:
            world.bitis_t = world.t_ms
            world.bitis_yol = world.total_yol
        if line.startswith("KZD BAS"):
            world.dumping = True
        if line.strip() == "KZD BEKLE":
            raise SimStop("KZD BEKLE")

    try:
        sys.modules.update(mods)
        builtins.print = sim_print
        runpy.run_path(str(script_path), run_name="__main__")
    except SimStop:
        pass
    finally:
        builtins.print = orig_print
        for k, v in saved_mods.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v

    text = buf.getvalue()
    if log_out:
        Path(log_out).parent.mkdir(parents=True, exist_ok=True)
        Path(log_out).write_text(text, encoding="utf-8")
    return text, world


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script", default=str(KOK / "main.py"), nargs="?")
    ap.add_argument("--yon", default="ccw", choices=["ccw", "cw"])
    ap.add_argument("--bas-mm", type=float, default=5350.0)
    ap.add_argument("--pil-mv", type=int, default=8050)
    ap.add_argument("--grip", type=float, default=300.0, help="Zemin tutunma tavan acisal hizi (deg/s)")
    ap.add_argument("--ileri", type=float, default=85.0, help="Ic sensorlerin aksa uzakligi (mm)")
    ap.add_argument("--iz", type=float, default=IZ_MM, help="Etkin iz genisligi (mm)")
    ap.add_argument("--dis-one", type=float, default=8.0, help="Dis sensorlerin iclere gore one farki (mm)")
    ap.add_argument("--ic-y", type=float, default=12.0, help="Ic sensor yanal mesafesi (+-mm)")
    ap.add_argument("--dis-y", type=float, default=36.0, help="Dis sensor yanal mesafesi (+-mm)")
    ap.add_argument("--vmax-ref", type=float, default=1095.0, help="8050 mV referans motor hizi (deg/s)")
    ap.add_argument("--port-sira", default="CABD", help="Soldan saga L2 L1 R1 R2 portlari (pyb-3: DABC)")
    ap.add_argument("--cal-min", default=None, help="Virgullu ham siyah degerleri, L2,L1,R1,R2 sirasinda")
    ap.add_argument("--cal-max", default=None, help="Virgullu ham beyaz degerleri, L2,L1,R1,R2 sirasinda")
    ap.add_argument("--sol-port", default="E", help="Sol tekerin motor portu (kuzeyking E, pyb-3 F)")
    ap.add_argument("--disli-oran", type=float, default=1.0, help="Disli hiz carpani (1:1=1.0, pyb-3 28T->20T=1.40)")
    ap.add_argument("--sensor-r", type=float, default=4.5, help="Sensor gorus noktasi yaricapi (mm; alcak sensor ~2.0)")
    ap.add_argument("--beyaz-oran", type=float, default=0.90, help="Zemin beyaz yansima orani (0.90-0.99)")
    ap.add_argument("--sure", type=int, default=42000)
    ap.add_argument("--log", required=True)
    args = ap.parse_args()
    text, world = run_sim(args.script, yon=args.yon, bas_mm=args.bas_mm,
                          pil_mv=args.pil_mv, grip_omega=args.grip,
                          sensor_ileri=args.ileri, max_sure_ms=args.sure, log_out=args.log,
                          iz_mm=args.iz, dis_one=args.dis_one, ic_y=args.ic_y,
                          dis_y=args.dis_y, vmax_ref_deg=args.vmax_ref,
                          port_sira=args.port_sira, sol_port=args.sol_port,
                          disli_oran=args.disli_oran, sensor_r=args.sensor_r,
                          beyaz_oran=args.beyaz_oran,
                          cal_min=tuple(float(x) for x in args.cal_min.split(",")) if args.cal_min else CAL_MIN,
                          cal_max=tuple(float(x) for x in args.cal_max.split(",")) if args.cal_max else CAL_MAX)
    print(f"Sim bitti: t={world.t_ms/1000:.2f}s, yol={world.total_yol:.0f}mm, bitis_aday={world.bitis_t/1000 if world.bitis_t else None}")


if __name__ == "__main__":
    main()
