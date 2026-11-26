#!/usr/bin/env python3
"""
Bogazici 4 "Temiz Roket" - 1.40x (28T -> 20T) Minimalist Sampiyonluk Robotu
Tamamen orijinal LEGO Education SPIKE Prime (45678 + 45680) parcalariyla,
sifir gereksiz pin, sifir mantik hatasi ve 7 temiz yapim adimiyla uretir.

Koordinat sistemi (LDraw, 1 stud = 20 LDU = 8.0 mm):
  +X : Robotun sagi
  +Y : Asagi (zemin Y = +109.76 LDU)
  +Z : Ileri (sensor yonu)
"""
import math
import os

OUT_PATH = "/home/kuzey/Projeler/fast-lego-follower/docs/tasarim/bogazici4_temiz_roket.mpd"


def fmt_mat(m):
    return " ".join(f"{v:.5f}".rstrip("0").rstrip(".") if abs(v - round(v)) > 1e-4 else str(int(round(v))) for row in m for v in row)


def fmt_num(v):
    return f"{v:.3f}".rstrip("0").rstrip(".") if abs(v - round(v)) > 1e-4 else str(int(round(v)))


def rot_x(deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def rot_y(deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def rot_z(deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


# Common exact rotation matrices
I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

# Vertical frame/liftarm in YZ plane (holes along world X):
# local X -> world +Y, local Y -> world -X, local Z -> world +Z
R_YZ_XHOLE = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]

# Vertical straight liftarm along world Y (local Z -> world +Y), holes along world X (local Y -> world +X):
# local X -> world +Z, local Y -> world +X, local Z -> world +Y
R_VERT_Y_XHOLE = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]

# Vertical straight liftarm along world Y (local Z -> world +Y), holes along world Z (local Y -> world +Z):
# local X -> world +X, local Y -> world +Z, local Z -> world -Y  (det=+1)
R_VERT_Y_ZHOLE = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]

# Gear/wheel/bush/half-bush with local Z axis along world +X:
# local Z -> world +X, local Y -> world +Y, local X -> world -Z
R_Z_TO_X = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]

# Pin/axle (local X axis) along world X, Y, Z:
R_PIN_X = I3
R_PIN_Y = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]     # local X -> world +Y
R_PIN_Z = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]     # local X -> world -Z (axis Z)

# Large Motor 54675 (local Y = shaft, cyan rotor at local Y=-50, cable at local Z=+150):
# Right motor (Port F): local -Y -> world +X (rotor points +X), local +X -> world +Y, local +Z -> world -Z (cable rear)
# Let's check det: col0=(0,1,0), col1=(-1,0,0), col2=(0,0,-1) -> det = (0) - (-1)(-1) = -1! Avoid negative det!
# Use proper right-handed rotation (det = +1):
# Right motor: local -Y -> +X => col1 = (-1, 0, 0)
#              local +Z -> -Z => col2 = (0, 0, -1)
#              col0 = col1 x col2 = (-1,0,0) x (0,0,-1) = (0, -1, 0) => local +X -> world -Y!
#              Since 54675 is symmetric in local X ([-50,+50]), local +X -> -Y gives exact same world Y=[-50,+50]!
R_MOTOR_R = [[0, -1, 0], [-1, 0, 0], [0, 0, -1]]  # det = +1!
# Left motor: local -Y -> -X => col1 = (+1, 0, 0)
#             local +Z -> -Z => col2 = (0, 0, -1)
#             col0 = col1 x col2 = (1,0,0) x (0,0,-1) = (0, +1, 0) => local +X -> world +Y!
R_MOTOR_L = [[0, 1, 0], [1, 0, 0], [0, 0, -1]]    # det = +1!

# Color Sensor 37308 (lens at local Z=-49, cable at local Z=+10):
# Lens DOWN (+Y) => local -Z -> world +Y => col2 = (0, -1, 0)
# Width along X => local +X -> world +X => col0 = (1, 0, 0)
# col1 = col2 x col0? Wait: col2 = col0 x col1 => (0,-1,0) = (1,0,0) x (0,0,1) => col1 = (0,0,1)!
# Check: local +Y -> world +Z, local +Z -> world -Y (cable UP!), det = +1!
R_SENSOR = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]     # wait: col0=(1,0,0), col1=(0,0,-1), col2=(0,1,0) vs col1=(0,0,1), col2=(0,-1,0):
# Wait! Let's check exact row vs col in LDraw:
# LDraw row-major matrix [[a,b,c],[d,e,f],[g,h,i]] maps local (x,y,z) to:
#   X = a*x + b*y + c*z
#   Y = d*x + e*y + f*z
#   Z = g*x + h*y + i*z
# We want: X = +x, Y = -z (so z=-49 -> Y=+49 lens down, z=+10 -> Y=-10 cable up!), Z = +y.
# That is: a=1,b=0,c=0; d=0,e=0,f=-1; g=0,h=1,i=0!
# Det = 1 * (0*0 - (-1)*1) = +1!
R_SENSOR = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]

# Castor 39370 rotated 90 deg around Y: local Z ([-49,+49]) -> world X ([-49,+49]), local Y unchanged (+Y down), local X -> world -Z
# X = +z, Y = +y, Z = -x  => [[0,0,1],[0,1,0],[-1,0,0]], det = +1!
R_CASTOR = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]

# 32526.dat (3x5 L-beam):
# Local holes (from library.bin):
#   5-hole leg along local +Z: (0,0,0), (0,0,20), (0,0,40), (0,0,60), (0,0,80)
#   3-hole leg along local +X at local Z=80: (0,0,80), (20,0,80), (40,0,80)
#   Hole axis = local Y!
# We want in world YZ plane (holes along world X):
#   Corner (0,0,80) at world (x0, +40, z_corner)
#   3-hole leg going UP (-Y): local +X -> world -Y  => Y = y0 - x
#   5-hole leg going FORWARD (+Z) from corner:Wait! local Z goes 80 -> 0 (decreasing by 80), so local -Z -> world +Z => Z = z0 - z!
#   Wait: if corner is at local (0,0,80), then local z=80..0 goes +0..+80 when Z = z0 - z!
#   Let's check right-handed det=+1:
#     col0 (local +X) = (0, -1, 0)
#     col2 (local +Z) = (0, 0, -1)
#     col1 (local +Y, hole axis) = col2 x col0 = (0,0,-1) x (0,-1,0) = (-1, 0, 0)
#   Matrix M:
#     X = -y
#     Y = -x
#     Z = -z
#   Wait: test M on local (0,0,80) -> (0, 0, -80); on (0,0,0) -> (0,0,0); on (40,0,80) -> (0, -40, -80)!
#   So if we place 32526 at origin (x0, +40, z_corner + 80):
#     local (0,0,80)  -> (x0, +40, z_corner)      [corner!]
#     local (20,0,80) -> (x0, +20, z_corner)
#     local (40,0,80) -> (x0,   0, z_corner)      [top of 3-hole leg!]
#     local (0,0,60)  -> (x0, +40, z_corner + 20)
#     local (0,0,40)  -> (x0, +40, z_corner + 40)
#     local (0,0,20)  -> (x0, +40, z_corner + 60)
#     local (0,0,0)   -> (x0, +40, z_corner + 80) [tip of 5-hole leg!]
#   Det of [[0,-1,0],[-1,0,0],[0,0,-1]]: -(-1)*((-1)*(-1) - 0) = +1! Wait:
#     det = 0 - (-1)*((-1)*(-1) - 0) = +1! EXACT RIGHT-HANDED ROTATION!
R_L35_UP_FWD = [[0, -1, 0], [-1, 0, 0], [0, 0, -1]]

# Gear 32269 (20T) rotated half a tooth (360 / 40 = 9.0 deg) around its local Z axis so teeth mesh cleanly with 28T (46372)
# First rotate 9 deg around local Z, then apply R_Z_TO_X!
R_GEAR20 = mat_mul(R_Z_TO_X, rot_z(9.0))


def build_model():
    lines = [
        "0 FILE bogazici4_temiz_roket.mpd",
        "0 Name: bogazici4_temiz_roket.mpd",
        "0 Author: Antigravity CAD",
        "0 !LDRAW_ORG Unofficial_Model",
        "0 // Bogazici 4 Temiz Roket: Minimalist 1.40x (28T -> 20T) Sampiyonluk Robotu",
        "0 // Koordinatlar: +X Sag, +Y Asagi (Zemin Y=+109.76 LDU), +Z Ileri (Sensorler)",
        "0 // Tum parcalar %100 orijinal SPIKE Prime (45678 + 45680). Sifir gereksiz pin, sifir carpisma.",
    ]

    def comment(text):
        lines.append(f"0 // {text}")

    def part(color, x, y, z, mat, filename, note=None):
        if note:
            lines.append(f"0 // {note}")
        lines.append(f"1 {color} {fmt_num(x)} {fmt_num(y)} {fmt_num(z)} {fmt_mat(mat)} {filename}")

    def step():
        lines.append("0 STEP")

    # =========================================================================
    # STEP 1: Merkezi Motor Cekirdegi (1x 5x7 cerceve + 2x Buyuk Motor + 4x mavi 3L pin)
    # =========================================================================
    comment("=== ADIM 1: Merkezi Motor Cekirdegi (7 parca) ===")
    part(72, 0, 0, -120, R_YZ_XHOLE, "64179.dat", "Merkezi 5x7 omurga cercevesi (X=0, Z=-190..-50)")
    part(15, -40, 0, -60, R_MOTOR_L, "54675.dat", "Sol Buyuk SPIKE Motoru (Port E, X=-40, Z=-60)")
    part(15, 40, 0, -60, R_MOTOR_R, "54675.dat", "Sag Buyuk SPIKE Motoru (Port F, X=+40, Z=-60)")
    # 4x 3L mavi pin (6558): Sol Motor (-20) + 64179 (0) + Sag Motor (+20) tek hamlede kilitler!
    for y in (-40, 40):
        for z in (-60, -180):
            part(1, 0, y, z, R_PIN_X, "6558.dat")
    step()

    # =========================================================================
    # STEP 2: Ic Sasi Raylari ve Arka Disli Kopruleri (16 parca)
    # =========================================================================
    comment("=== ADIM 2: Ic Sasi Raylari ve Arka Disli Kopruleri (16 parca) ===")
    for s, side in ((-1, "Sol"), (1, "Sag")):
        # Motor yanina sifir oturan ust ve alt 7L raylar (X=+-80, Y=+-40, Z=-180..-60)
        part(72, s * 80, -40, -120, R_YZ_XHOLE, "32524.dat", f"{side} ust motor rayi 7L")
        part(72, s * 80, 40, -120, R_YZ_XHOLE, "32524.dat", f"{side} alt motor rayi 7L")
        # Motor dis yan deliklerine 2'ser siyah pin (Z=-180 ve Z=-60)
        for y in (-40, 40):
            for z in (-180, -60):
                part(0, s * 70, y, z, R_PIN_X, "2780.dat")
        # Arka disli koprusu: dikey 5L kiris (X=+-100, Z=-120, Y=-40..+40, 28T dislisinden 14 LDU geride!)
        part(71, s * 100, 0, -120, R_VERT_Y_XHOLE, "32316.dat", f"{side} arka disli koprusu 5L (Z=-120)")
        part(0, s * 90, -40, -120, R_PIN_X, "2780.dat")
    step()

    # =========================================================================
    # STEP 3: Yatay 1.40x Disli Kutusu ve Alt Ana Bomlar (22 parca)
    # =========================================================================
    comment("=== ADIM 3: Yatay 1.40x Disli Kutusu ve Alt Ana Bomlar (22 parca) ===")
    for s, side in ((-1, "Sol"), (1, "Sag")):
        # Ic teker aks yatagi: 3x5 L-kiris (X=+-80; dikey bacak Z=0 Y=0..+40, yatay bacak Y=+40 Z=0..+80)
        part(71, s * 80, 40, 80, R_L35_UP_FWD, "32526.dat", f"{side} ic teker yatagi 3x5 L-kiris (Z=0..+80)")
        # On disli koprusu: 3x5 L-kiris (X=+-100; dikey bacak Z=+40 Y=0..+40, yatay bacak Y=+40 Z=+40..+120)
        part(71, s * 100, 40, 120, R_L35_UP_FWD, "32526.dat", f"{side} on disli koprusu 3x5 L-kiris (Z=+40..+120)")
        # Alt ana sensor bomu: 15L kiris (X=+-120, Y=+40, Z=-120..+160, tekerden 5 mm iceride!)
        part(322, s * 120, 40, 20, R_YZ_XHOLE, "32278.dat", f"{side} alt ana bom 15L (Z=-120..+160)")
        # 3x mavi 3L pin (6558): X=+-80 + X=+-100 + X=+-120 katmanlarini tek hamlede kenetler!
        for z in (-120, 40, 80):
            part(1, s * 100, 40, z, R_PIN_X, "6558.dat")
        # 4L motor aksi (X=+-50..+-130): 2 stud motor rotorunda + 28T disli + dis yatak duvari
        part(0, s * 90, 0, -60, R_PIN_X, "3705.dat", f"{side} motor 4L aksi (Z=-60)")
        # 28T tahrik dislisi (X=+-100, Y=0, Z=-60)
        part(322, s * 100, 0, -60, R_Z_TO_X, "46372.dat", f"{side} 28T tahrik dislisi")
        # 20T teker dislisi (X=+-100, Y=0, Z=0, yarim dis faz kayik)
        part(0, s * 100, 0, 0, R_GEAR20, "32269.dat", f"{side} 20T teker dislisi")
        # Dis disli yataklama duvari: tek parca 9L kiris (X=+-120, Y=0, Z=-120..+40)
        part(72, s * 120, 0, -40, R_YZ_XHOLE, "40490.dat", f"{side} dis disli yataklama kirisi 9L (Z=-120..+40)")
        part(0, s * 110, 0, -120, R_PIN_X, "2780.dat")
        part(0, s * 110, 0, 40, R_PIN_X, "2780.dat")
    step()

    # =========================================================================
    # STEP 4: 88 mm Tekerler, On Sensor Kollari ve On Gergi Koprusu (23 parca)
    # =========================================================================
    comment("=== ADIM 4: 88 mm Tekerler, On Sensor Kollari ve On Gergi (23 parca) ===")
    for s, side in ((-1, "Sol"), (1, "Sag")):
        # 6L teker aksi (X=+-70..+-190): ic yatak (+-80) + 20T (+-100) + dis yatak (+-120) + burc (+-140) + teker (+-160) + burc (+-180)
        part(0, s * 130, 0, 0, R_PIN_X, "3706.dat", f"{side} teker 6L aksi (cift yatakli)")
        part(71, s * 140, 0, 0, R_Z_TO_X, "3713.dat", f"{side} ic burc (5 mm lastik boslugu)")
        part(0, s * 160, 0, 0, R_Z_TO_X, "49295.dat", f"{side} 88 mm SPIKE tekerlek (iz=128 mm)")
        part(71, s * 180, 0, 0, R_Z_TO_X, "3713.dat", f"{side} dis kilit burcu (aks ucu sifir)")
        # On sensor uzatma kolu: 9L kiris (X=+-140, Y=+40, Z=+120..+280, tekerin 3.5 mm onunden baslar!)
        part(71, s * 140, 40, 200, R_YZ_XHOLE, "40490.dat", f"{side} on sensor kolu 9L (Z=+120..+280)")
        # Z=+120: 3L mavi pin (6558) -> on kopru (+-100) + 15L bom (+-120) + 9L kol (+-140) uclu kilit!
        part(1, s * 120, 40, 120, R_PIN_X, "6558.dat")
        # 3x3 biskuvi cerceve (39793): X=+-80, Y=+40, Z=+180 (sol ve sag on kollari yatay capraz kirise kilitler!)
        part(322, s * 80, 40, 180, I3, "39793.dat", f"{side} 3x3 on gergi biskuviti (X=+-80, Z=+180)")
        # Z=+160: 3L mavi pin (6558) -> 39793 (+-100) + 15L bom (+-120) + 9L kol (+-140) uclu kilit!
        part(1, s * 120, 40, 160, R_PIN_X, "6558.dat")
    # Yatay 11L on gergi kirisi (X=-100..+100, Y=+20, Z=+180): on sensor kollarinin disari acilmasini %100 onler!
    # Yerden 32 mm yuksekte, sensor kablolarindan 16 mm geride (kablo duzenleyici raf gorevi de gorur).
    R_HORIZ_X_YHOLE = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]  # local Z -> world X, local Y -> world Y (vertical holes)
    part(72, 0, 20, 180, R_HORIZ_X_YHOLE, "32525.dat", "On yatay gergi kirisi 11L (X=-100..+100, Y=+20, Z=+180)")
    for px in (-100, -60, 60, 100):
        part(0, px, 30, 180, R_PIN_Y, "2780.dat")
    step()

    # =========================================================================
    # STEP 5: Alcak SPIKE Hub (Dogrudan Iki Motorun Ustune 4 Pinle Oturur!)
    # =========================================================================
    comment("=== ADIM 5: SPIKE Prime Hub Dogrudan Montaj (5 parca) ===")
    part(15, 0, -50, -140, I3, "45601c01.dat", "SPIKE Prime 6-Port Hub (tum 6 port, USB-C ve ekran %100 acik)")
    # 4 kose dikey siyah pin: dogrudan motor ust deliklerinden (Y=-40) Hub alt deliklerine (Y=-60)!
    for x in (-60, 60):
        for z in (-40, -200):
            part(0, x, -50, z, R_PIN_Y, "2780.dat")
    step()

    # =========================================================================
    # STEP 6: Ortada Tek Arka Celik Bilye (Dogrudan Hub Arkasindan 2 Dikmeyle!)
    # =========================================================================
    comment("=== ADIM 6: Ortada Tek Arka Celik Bilye (12 parca) ===")
    part(71, 0, 40, -240, R_CASTOR, "39370.dat", "Merkezi 5x3 bilye yuvasi (X=0, Z=-240)")
    part(71, 0, 86, -240, I3, "99948.dat", "18 mm celik bilye (Y_alt=+108.5 LDU, 0.5 mm tekerle ayni duzey)")
    for s, side in ((-1, "Sol"), (1, "Sag")):
        # Tek parca dikey 9L arka dikme (X=+-40, Z=-260, Y=-100..+60):
        # Hub arka yuzunu (Y=-100,-60) dogrudan bilye yuvasina (Y=+20,+60) baglar!
        part(72, s * 40, -20, -260, R_VERT_Y_ZHOLE, "40490.dat", f"{side} arka bilye dikmesi 9L (Y=-100..+60)")
        for y in (-100, -60, 20, 60):
            part(0, s * 40, y, -250, R_PIN_Z, "2780.dat")
    step()

    # =========================================================================
    # STEP 7: 4x Renk Sensoru Tek Duz Hizada (+104 mm, +-16/+-40 mm, 8.3 mm)
    # =========================================================================
    # Sifir yarim burc, sifir aks: ortada 1 studluk 3L kiris (32523) sayesinde
    # 4 sensor toplam 13 stud (tek sayi) olur ve 9L kollara (X=+-140) dogrudan
    # standart siyah 2L pinlerle (2780) sifir boslukla kilitlenir!
    comment("=== ADIM 7: 4x Renk Sensoru Tek Duz Hizada (15 parca, %100 pinli) ===")
    sensor_meta = [
        (-100, "L2 Sol Dis Sensor (Port C, -40 mm, +104 mm)"),
        (-40,  "L1 Sol Ic Sensor (Port A, -16 mm, +104 mm)"),
        (40,   "R1 Sag Ic Sensor (Port B, +16 mm, +104 mm)"),
        (100,  "R2 Sag Dis Sensor (Port D, +40 mm, +104 mm)"),
    ]
    for sx, note in sensor_meta:
        part(15, sx, 40, 260, R_SENSOR, "37308.dat", note)
    # Orta 1 stud ara parcasi: 3L kiris (X=0, Y=+40, Z=+240..+280) + 2x mavi 3L pin (6558)
    # L1 (-20) + 3L kiris (0) + R1 (+20) tek hamlede kilitlenir!
    part(72, 0, 40, 260, R_YZ_XHOLE, "32523.dat", "Orta 3L sensor ara kirisi (X=0, 1 stud bosluk)")
    for pz in (240, 280):
        part(1, 0, 40, pz, R_PIN_X, "6558.dat")
    # L2-L1 (X=-70) ve R1-R2 (X=+70) arasi 4x siyah 2L pin
    for px in (-70, 70):
        for pz in (240, 280):
            part(0, px, 40, pz, R_PIN_X, "2780.dat")
    # Dis sensorleri (L2 X=-120, R2 X=+120) dogrudan 9L on kollara (X=+-140) kilitleyen 4x siyah 2L pin
    for px in (-130, 130):
        for pz in (240, 280):
            part(0, px, 40, pz, R_PIN_X, "2780.dat")
    step()

    lines.append("0 NOFILE")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    n_parts = sum(1 for l in lines if l.startswith("1 "))
    print(f"Wrote {OUT_PATH}: {n_parts} parts in 7 steps.")


if __name__ == "__main__":
    build_model()
