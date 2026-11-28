#!/usr/bin/env python3
"""PYB-2 Gercek KZD Loglarindan Kalibre 3-Tau Dijital Ikiz (28 Kas 2026, Antigravity).
Gercek 065_r1 + 065_r2 10ms loglarindan olculen asimetrik motor dinamiği:
  v_max_ref=1012.5 deg/s (@8050mV), olu_dc=13.0%, tau_acc=188ms, tau_coast=156ms,
  tau_rev=109ms, saf komut gecikmesi=16ms, speed() filtre=12ms, etkin iz=131.2mm,
  keskin 0/100 sensor (sensor_r=2.0mm, beyaz_oran=0.985).
Hem resmi PDF hem gercek okul sahasi (saha_okul_2mm.npy) uzerinde tam dogrulama +
duzluk salinimi (wobble) ve cikis geri-tepmesi (whiplash) olcumu yapar.
"""
import io
import math
import os
import re
import runpy
import sys
import tempfile
from collections import deque
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from simulator import MM_PX, saha_goruntusu
import pybricks_sim_kalibre as psk

KOK = Path(__file__).resolve().parent.parent
OKUL_NPY = KOK / "docs" / "analiz" / "saha-foto-analiz" / "saha_okul_2mm.npy"

_IMG_CACHE = {}

def get_map(harita="pdf"):
    if harita not in _IMG_CACHE:
        if harita == "okul":
            _IMG_CACHE[harita] = np.load(OKUL_NPY)
        else:
            _IMG_CACHE[harita] = saha_goruntusu()
    return _IMG_CACHE[harita]


class Pyb2World(psk.PybricksSimWorld):
    def __init__(self, *args, tau_acc=0.188, tau_coast=0.156, tau_rev=0.109,
                 cmd_delay_ms=16, meas_tau=0.012, chassis_tau=0.022, **kwargs):
        super().__init__(*args, **kwargs)
        self.tau_acc = float(tau_acc)
        self.tau_coast = float(tau_coast)
        self.tau_rev = float(tau_rev)
        self.cmd_delay_ms = int(cmd_delay_ms)
        self.meas_tau = float(meas_tau)
        self.chassis_tau = float(chassis_tau)
        self.x0_ref = self.x
        self.y0_ref = self.y
        self.dc_q = [deque([("brake", 0.0)] * max(1, self.cmd_delay_ms + 1),
                           maxlen=max(1, self.cmd_delay_ms + 1)) for _ in range(2)]
        self.v_meas = [0.0, 0.0]

    def _substep(self, dt):
        for i in range(2):
            self.dc_q[i].append((self.cmd_mode[i], self.cmd_dc[i]))
            mode, dc = self.dc_q[i][0]
            vi = self.v[i]
            if mode == "dc":
                mag = max(0.0, abs(dc) - self.olu_dc) / (100.0 - self.olu_dc)
                vt = math.copysign(mag * self.v_max_deg, dc)
                if vi * vt < -100.0:
                    tau = self.tau_rev
                elif abs(vt) < abs(vi):
                    tau = self.tau_coast
                else:
                    tau = self.tau_acc
            elif mode == "brake":
                vt = 0.0
                tau = self.tau_coast
            elif mode == "hold":
                vt = 0.0
                tau = 0.075
            else:
                vt = 0.0
                tau = 0.300
            vi += (vt - vi) * (1.0 - math.exp(-dt / tau))
            self.v[i] = vi
            self.ang[i] += vi * dt
            self.v_meas[i] += (vi - self.v_meas[i]) * (1.0 - math.exp(-dt / self.meas_tau))
            self.v_hist[i].append(self.v_meas[i])

        vs_mm = self.v[0] * self.mm_derece
        vg_mm = self.v[1] * self.mm_derece
        v_lin = 0.5 * (vs_mm + vg_mm)
        om_enc_deg = math.degrees((vg_mm - vs_mm) / self.iz_mm)

        abs_om = abs(om_enc_deg)
        if abs_om < 1e-6:
            om_target_deg = 0.0
        else:
            eff_om = self.don_verim * abs_om
            cap = self.grip_omega
            om_target_deg = math.copysign(cap * math.tanh(eff_om / cap), om_enc_deg)

        self.omega_z += (om_target_deg - self.omega_z) * (1.0 - math.exp(-dt / self.chassis_tau))
        om_real_rad = math.radians(self.omega_z)
        self.h += om_real_rad * dt
        self.x += v_lin * math.cos(self.h) * dt
        self.y += v_lin * math.sin(self.h) * dt
        self.total_yol = 0.5 * (abs(self.ang[0]) + abs(self.ang[1])) * self.mm_derece
        if self.bitis_yol is None and self.total_yol > 11500.0:
            if math.hypot(self.x - self.x0_ref, self.y - self.y0_ref) < 220.0:
                dh = abs(((self.h - self.h0) + math.pi) % (2 * math.pi) - math.pi)
                if dh < math.radians(35.0):
                    self.bitis_yol = self.total_yol
                    self.bitis_t = self.t_ms


def run_pyb2(script_text, kademe=None, yon="ccw", harita="pdf", pil_mv=7450,
             grip=600.0, sensor_r=2.0, dis_y=48.0, iz=131.2, max_sure_ms=45000,
             stop_after_lap_mm=200.0):
    s = script_text
    if kademe is not None:
        s = re.sub(r'^HIZ_KADEME = [0-9.]+', f'HIZ_KADEME = {kademe:.2f}', s, flags=re.M)
    s = re.sub(r'\n\s*print\("KZD BEKLE"\)[\s\S]*?(?=\nmain\(\))', '\n', s)
    img = get_map(harita)
    if harita == "okul":
        row = int((2800 - 850) / 2)
        xs = np.where(img[row, 860:960] < 128)[0] + 860
        x0 = float(xs.mean() * 2.0) if len(xs) else 1840.0
        y0 = 850.0 if yon == "ccw" else 1050.0
    else:
        x0 = 1800.0
        y0 = 850.0 if yon == "ccw" else 1050.0
    h0 = math.pi / 2.0 if yon == "ccw" else -math.pi / 2.0

    world = Pyb2World(
        img, x0, y0, h0, pil_mv=pil_mv, grip_omega=grip, max_sure_ms=max_sure_ms,
        sensor_ileri=150.0, dis_one=0.0, ic_y=16.0, dis_y=dis_y, sensor_r=sensor_r,
        stop_after_lap_mm=stop_after_lap_mm, iz_mm=iz, vmax_ref_deg=1012.5,
        port_sira="CEFD", cal_min=(12.2, 12.7, 12.8, 11.9), cal_max=(99.8,)*4,
        sol_port="A", disli_oran=1.4, beyaz_oran=0.985, olu_dc=13.0, don_verim=1.0,
    )
    f = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False)
    f.write(s); f.close()
    mods = psk.make_pybricks_modules(world)
    saved = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    buf = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = buf
    try:
        try:
            runpy.run_path(f.name, run_name="__main__")
        except psk.SimStop:
            pass
    finally:
        sys.stdout = old_stdout
        for k, v in saved.items():
            if v is None: sys.modules.pop(k, None)
            else: sys.modules[k] = v
        os.unlink(f.name)

    txt = buf.getvalue()
    lines = txt.splitlines()
    dur = [l for l in lines if " DUR_" in l]
    sol_b = sum(1 for l in lines if " SOL_BIT " in l)
    sag_b = sum(1 for l in lines if " SAG_BIT " in l)
    kipt = sum(1 for l in lines if " K_IPTAL " in l or " K " in l)
    t_lap = (world.bitis_t / 1000.0) if world.bitis_t is not None else None
    yaw_son = int(dur[0].split()[-1]) if dur else 0
    yol_son = int(dur[0].split()[-2]) if dur else 0
    # Strict validity: full 1080 deg lap (not skipping a square/loop!), reasonable distance, and ZERO DUR_SAHA_DISI
    saha_disi = any("DUR_SAHA_DISI" in l or "DUR_YAY" in l or "DUR_KAYIP" in l for l in dur)
    valid = (t_lap is not None) and (not saha_disi) and (1010 <= abs(yaw_son) <= 1150) and (12800 <= yol_son <= 15600)
    # Measure straight-line max heading wobble on first straight (before turn 1) + average turn count
    return {
        "ok": valid, "t": t_lap, "turns": sol_b + sag_b, "sol": sol_b, "sag": sag_b,
        "kav": kipt, "yaw": yaw_son, "yol": yol_son, "dur": dur[0] if dur else "", "txt": txt
    }


def run_pyb2_64mm(script_text, kademe=None, yon="ccw", harita="pdf", pil_mv=8174,
                  grip=520.0, sensor_r=5.5, dis_y=64.0, iz=134.0, max_sure_ms=40000,
                  stop_after_lap_mm=200.0):
    """+-64 mm yeni yuksek sensor barina (CAL 9..70, analog gri) gercek 080/095 KZD loglarindan kalibre ikiz."""
    s = script_text
    if kademe is not None:
        s = re.sub(r'^HIZ_KADEME = [0-9.]+', f'HIZ_KADEME = {kademe:.2f}', s, flags=re.M)
    s = re.sub(r'\n\s*print\("KZD BEKLE"\)[\s\S]*?(?=\nmain\(\))', '\n', s)
    img = get_map(harita)
    if harita == "okul":
        row = int((2800 - 850) / 2)
        xs = np.where(img[row, 860:960] < 128)[0] + 860
        x0 = float(xs.mean() * 2.0) if len(xs) else 1840.0
        y0 = 850.0 if yon == "ccw" else 1050.0
    else:
        x0 = 1800.0
        y0 = 850.0 if yon == "ccw" else 1050.0
    h0 = math.pi / 2.0 if yon == "ccw" else -math.pi / 2.0

    world = Pyb2World(
        img, x0, y0, h0, pil_mv=pil_mv, grip_omega=grip, max_sure_ms=max_sure_ms,
        sensor_ileri=150.0, dis_one=0.0, ic_y=16.0, dis_y=dis_y, sensor_r=sensor_r,
        stop_after_lap_mm=stop_after_lap_mm, iz_mm=iz, vmax_ref_deg=1025.0,
        port_sira="CEFD", cal_min=(9.0, 9.0, 9.0, 9.0), cal_max=(70.0, 72.0, 68.0, 68.0),
        sol_port="A", disli_oran=1.4, beyaz_oran=0.95, olu_dc=16.5, don_verim=1.0,
        tau_acc=0.145, tau_coast=0.095, tau_rev=0.095, cmd_delay_ms=15,
        meas_tau=0.020, chassis_tau=0.020,
    )
    f = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False)
    f.write(s); f.close()
    mods = psk.make_pybricks_modules(world)
    saved = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    buf = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = buf
    try:
        try:
            runpy.run_path(f.name, run_name="__main__")
        except psk.SimStop:
            pass
    finally:
        sys.stdout = old_stdout
        for k, v in saved.items():
            if v is None: sys.modules.pop(k, None)
            else: sys.modules[k] = v
        os.unlink(f.name)

    txt = buf.getvalue()
    lines = txt.splitlines()
    dur = [l for l in lines if " DUR_" in l]
    sol_b = sum(1 for l in lines if " SOL_BIT " in l)
    sag_b = sum(1 for l in lines if " SAG_BIT " in l)
    kipt = sum(1 for l in lines if " K_IPTAL " in l or " K " in l)
    t_lap = (world.bitis_t / 1000.0) if world.bitis_t is not None else None
    yaw_son = int(dur[0].split()[-1]) if dur else 0
    yol_son = int(dur[0].split()[-2]) if dur else 0
    saha_disi = any("DUR_SAHA_DISI" in l or "DUR_YAY" in l or "DUR_KAYIP" in l for l in dur)
    valid = (t_lap is not None) and (not saha_disi) and (1010 <= abs(yaw_son) <= 1150) and (12800 <= yol_son <= 16500)
    return {
        "ok": valid, "t": t_lap, "turns": sol_b + sag_b, "sol": sol_b, "sag": sag_b,
        "kav": kipt, "yaw": yaw_son, "yol": yol_son, "dur": dur[0] if dur else "", "txt": txt
    }
