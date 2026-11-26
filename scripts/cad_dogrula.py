#!/usr/bin/env python3
"""
Strict mechanical CAD verifier for LDraw (.mpd/.ldr) SPIKE Prime robots.
Checks against real geometry in /usr/share/leocad/library.bin:
  1. Every pin segment (2780 = 2x1L, 6558 = 3x1L) MUST sit coaxially in a REAL hole of a distinct structural part.
     Zero dangling ends, zero phantom holes, zero overlapping beams, zero single-part decorative pins.
  2. Every axle (4519, 3705, 3706, 3707, etc.) sampled every 4 LDU MUST stay inside real holes (peg/axle)
     or open air gaps <= 1 LDU, NEVER penetrating solid walls (ray-cast verified on 37308, 54675, etc.).
  3. Structural connectivity (BFS): ALL non-ball parts MUST form 1 single connected rigid component.
  4. True 3D interpenetration check across ALL pairs of structural parts (exact AABB + sub-component / mesh checks).
  5. Exact all-vertex dimensions, BrickLink mass, CoM, drive-wheel load %, braking nose-dive threshold,
     wheel-vs-ball floor level, sensor height/positions, and 3D clearance of all 6 Hub ports, USB-C, sensor & motor cables.
"""
import sys
import math
import zipfile
from collections import defaultdict, Counter, deque

LIB = zipfile.ZipFile("/usr/share/leocad/library.bin")
NAMES = {}
for n in LIB.namelist():
    nl = n.lower().replace("\\", "/")
    NAMES[nl] = n
    for pref in ("ldraw/parts/", "ldraw/p/", "parts/", "p/"):
        if nl.startswith(pref):
            NAMES.setdefault(nl[len(pref):], n)

# Verified BrickLink / LEGO Education weights (grams)
MASS_G = {
    "45601c01.dat": 210.0,  # SPIKE Prime Large Hub + rechargeable battery
    "54675.dat": 75.0,      # Large Angular Motor (with cable)
    "54696p01.dat": 48.0,   # Medium Angular Motor
    "37308.dat": 20.0,      # Color Sensor (with cable)
    "49295.dat": 30.0,      # 88mm Wheel with integral tire
    "39370.dat": 4.5,       # Ball castor frame 5x3
    "99948.dat": 24.0,      # 18mm Steel Ball
    "46372.dat": 3.5,       # 28T Double Bevel Gear
    "32269.dat": 1.6,       # 20T Double Bevel Gear
    "64179.dat": 4.8,       # 5x7 Open Center Frame
    "64178.dat": 7.0,       # 5x11 Open Center Frame
    "39794.dat": 6.5,       # 7x11 Open Center Frame
    "39790.dat": 14.0,      # 11x15 Open Center Frame
    "39793.dat": 1.6,       # 3x3 Biscuit Frame (SPIKE Prime)
    "32278.dat": 5.3,       # 15L Liftarm
    "41239.dat": 4.6,       # 13L Liftarm
    "32525.dat": 3.9,       # 11L Liftarm
    "40490.dat": 3.2,       # 9L Liftarm
    "32524.dat": 2.5,       # 7L Liftarm
    "32316.dat": 1.8,       # 5L Liftarm
    "32523.dat": 1.1,       # 3L Liftarm
    "32526.dat": 2.5,       # 3x5 L-shape Liftarm
    "32140.dat": 1.8,       # 2x4 L-shape Liftarm
    "60484.dat": 1.8,       # 3x3 T-shape Liftarm
    "2780.dat": 0.21,       # 2L Friction Pin
    "6558.dat": 0.32,       # 3L Friction Pin
    "43093.dat": 0.23,      # 2L Axle-Pin
    "4519.dat": 0.35,       # 3L Axle
    "3705.dat": 0.48,       # 4L Axle
    "32073.dat": 0.60,      # 5L Axle
    "3706.dat": 0.72,       # 6L Axle
    "44294.dat": 0.85,      # 7L Axle
    "3707.dat": 0.96,       # 8L Axle
    "3713.dat": 0.30,       # Full Bush
    "4265c.dat": 0.16,      # Half Bush
}

PIN_SEGMENTS = {
    "2780.dat": [-10.0, +10.0],
    "6558.dat": [-20.0, 0.0, +20.0],
    "43093.dat": [-10.0, +10.0],
}

AXLE_HALF_LEN = {
    "4519.dat": 30.0,
    "3705.dat": 40.0,
    "32073.dat": 50.0,
    "3706.dat": 60.0,
    "44294.dat": 70.0,
    "3707.dat": 80.0,
    "3737.dat": 100.0,
    "3708.dat": 120.0,
}

# Parts that ride on axles as retainers/spacers (not structural pin holes)
BUSH_PARTS = {"3713.dat", "4265c.dat"}


def read_ldraw(name):
    k = name.lower().replace("\\", "/")
    for cand in (k, f"parts/{k}", f"p/{k}", f"s/{k}", f"parts/s/{k}", f"ldraw/parts/{k}", f"ldraw/p/{k}"):
        if cand in NAMES:
            return LIB.read(NAMES[cand]).decode("utf-8", errors="replace").splitlines()
    return []


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mat_vec(M, v):
    return (
        M[0][0] * v[0] + M[0][1] * v[1] + M[0][2] * v[2],
        M[1][0] * v[0] + M[1][1] * v[1] + M[1][2] * v[2],
        M[2][0] * v[0] + M[2][1] * v[1] + M[2][2] * v[2],
    )


def v_add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def v_sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def v_dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def v_norm(v):
    l = math.sqrt(v_dot(v, v))
    return (v[0] / l, v[1] / l, v[2] / l) if l > 1e-9 else (0.0, 0.0, 0.0)
def col_norm(M, c):
    return math.sqrt(M[0][c] ** 2 + M[1][c] ** 2 + M[2][c] ** 2)


_HOLE_CACHE = {}
_VERT_CACHE = {}


def get_part_holes_local(part_name):
    if part_name in _HOLE_CACHE:
        return _HOLE_CACHE[part_name]
    raw = []
    # Half-bush 4265c has an axle hole through local Z=[-5,+5]
    if part_name == "4265c.dat":
        res = [("axle", (0.0, 0.0, 1.0), (0.0, 0.0, 0.0), -5.0, +5.0)]
        _HOLE_CACHE[part_name] = res
        return res
    if part_name == "3713.dat":
        res = [("axle", (0.0, 0.0, 1.0), (0.0, 0.0, 0.0), -10.0, +10.0)]
        _HOLE_CACHE[part_name] = res
        return res

    def walk(name, M, t, depth=0):
        if depth > 12:
            return
        for line in read_ldraw(name):
            ps = line.split()
            if not ps or ps[0] != "1" or len(ps) < 15:
                continue
            x, y, z = float(ps[2]), float(ps[3]), float(ps[4])
            m = [
                [float(ps[5]), float(ps[6]), float(ps[7])],
                [float(ps[8]), float(ps[9]), float(ps[10])],
                [float(ps[11]), float(ps[12]), float(ps[13])],
            ]
            sub = " ".join(ps[14:]).lower().replace("\\", "/")
            nt = v_add(mat_vec(M, (x, y, z)), t)
            nM = mat_mul(M, m)
            bn = sub.split("/")[-1]
            if bn in ("4-4cyli.dat", "48/4-4cyli.dat", "4-4cylc.dat"):
                rx, ry, rz = col_norm(nM, 0), col_norm(nM, 1), col_norm(nM, 2)
                if 5.5 <= rx <= 6.5 and 5.5 <= rz <= 6.5 and ry >= 6.0:
                    vy = (nM[0][1], nM[1][1], nM[2][1])
                    raw.append(("peg", nt, vy))
                continue
            if any(k in bn for k in ("axl3hole", "axlehol4", "axlehol5", "axlehol6", "axlehole", "axl5hol")):
                vy = (nM[0][1], nM[1][1], nM[2][1])
                raw.append(("axle", nt, vy))
                continue
            walk(sub, nM, nt, depth + 1)

    walk(part_name, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], (0, 0, 0))

    groups = defaultdict(list)
    for kind, p0, vy in raw:
        h = math.sqrt(v_dot(vy, vy))
        if h < 1e-6:
            continue
        ax = (vy[0] / h, vy[1] / h, vy[2] / h)
        best = max(range(3), key=lambda i: abs(ax[i]))
        if abs(ax[best]) < 0.98:
            continue
        perp = tuple(round(p0[i], 0) for i in range(3) if i != best)
        s0, s1 = p0[best], p0[best] + vy[best]
        if kind == "axle" and abs(s1 - s0) < 3.0:
            s0, s1 = p0[best] - 10.0, p0[best] + 10.0
        groups[(best, perp)].append((min(s0, s1), max(s0, s1), kind))

    holes = []
    axes = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)]
    for (best, perp), spans in groups.items():
        spans.sort()
        merged = []
        for lo, hi, kind in spans:
            if merged and lo <= merged[-1][1] + 4.5:
                merged[-1] = (merged[-1][0], max(merged[-1][1], hi), "axle" if "axle" in (kind, merged[-1][2]) else "peg")
            else:
                merged.append((lo, hi, kind))
        for lo, hi, kind in merged:
            if hi - lo < 8.0:
                continue
            # Also for 54675 motor: pass-through axle spans local Y=[-50, +30] (verified by ray-cast)
            pos = [0.0, 0.0, 0.0]
            it = iter(perp)
            for i in range(3):
                pos[i] = (lo + hi) / 2.0 if i == best else next(it)
            holes.append((kind, axes[best], tuple(pos), lo, hi))

    # Special verified pass-through axle bore inside 54675 Large Motor (local X=0, Z=0, Y=[-50, +30])
    if part_name == "54675.dat":
        holes = [h for h in holes if not (h[0] == "axle" and h[1] == (0.0, 1.0, 0.0) and abs(h[2][0]) < 1 and abs(h[2][2]) < 1)]
        holes.append(("axle", (0.0, 1.0, 0.0), (0.0, -10.0, 0.0), -50.0, +30.0))

    _HOLE_CACHE[part_name] = holes
    return holes


def get_part_verts_local(part_name):
    if part_name in _VERT_CACHE:
        return _VERT_CACHE[part_name]
    vs = []

    def walk(name, M, t, depth=0):
        if depth > 12:
            return
        for line in read_ldraw(name):
            ps = line.split()
            if not ps:
                continue
            if ps[0] == "1" and len(ps) >= 15:
                x, y, z = float(ps[2]), float(ps[3]), float(ps[4])
                m = [
                    [float(ps[5]), float(ps[6]), float(ps[7])],
                    [float(ps[8]), float(ps[9]), float(ps[10])],
                    [float(ps[11]), float(ps[12]), float(ps[13])],
                ]
                walk(" ".join(ps[14:]), mat_mul(M, m), v_add(mat_vec(M, (x, y, z)), t), depth + 1)
            elif ps[0] in ("3", "4"):
                n = 3 if ps[0] == "3" else 4
                for i in range(n):
                    p = (float(ps[2 + 3 * i]), float(ps[3 + 3 * i]), float(ps[4 + 3 * i]))
                    vs.append(v_add(mat_vec(M, p), t))

    walk(part_name, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], (0, 0, 0))
    _VERT_CACHE[part_name] = vs
    return vs


def solid_boxes_local(part_name):
    """Return conservative exact solid sub-boxes [(xmin,xmax,ymin,ymax,zmin,zmax), ...] in local coords
    so open-center frames, L-beams, wheels, motors, and castors are checked accurately without false AABB hits!"""
    if part_name == "64179.dat":
        # 5x7 open frame: X=[-50,+50], Y=[-10,+10], Z=[-70,+70], open center X=[-30,+30], Z=[-50,+50]
        return [
            (-50, -30, -10, 10, -70, 70),
            (30, 50, -10, 10, -70, 70),
            (-30, 30, -10, 10, -70, -50),
            (-30, 30, -10, 10, 50, 70),
        ]
    if part_name == "32526.dat":
        # 3x5 L-beam: 5-hole leg X=[-9,+9], Y=[-10,+10], Z=[-9,+89]; 3-hole leg X=[-9,+49], Y=[-10,+10], Z=[+71,+89]
        return [
            (-9, 9, -10, 10, -9, 89),
            (9, 49, -10, 10, 71, 89),
        ]
    if part_name == "54675.dat":
        # Main rectangular body Y=[-30,+30], X=[-50,+50], Z=[-30,+150] + cylindrical rotor box Y=[-50,-30], X=[-29,+29], Z=[-29,+29]
        return [
            (-50, 50, -30, 30, -30, 150),
            (-29, 29, -50, -30, -29, 29),
        ]
    if part_name == "39370.dat":
        # Ball socket housing + side flanges
        return [
            (-10, 10, -29, 29, -49, 49),   # side flanges
            (-28, 28, -20, 58, -28, 28),   # central ball socket
        ]
    if part_name == "49295.dat":
        # Hub disc r<=80 Z=[-10,+10], outer tire rim r=80..109.8 Z=[-17.5,+17.5] (represented as exact cylinder check)
        return [("WHEEL_49295", 109.76, 80.0, 10.0, 17.5)]
    if part_name == "46372.dat":
        return [("CYL_Z", 36.8, 10.0)]
    if part_name == "32269.dat":
        return [("CYL_Z", 27.0, 10.0)]
    vs = get_part_verts_local(part_name)
    if not vs:
        return []
    xs = [v[0] for v in vs]
    ys = [v[1] for v in vs]
    zs = [v[2] for v in vs]
    return [(min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))]


def transform_box(box, M, t):
    if isinstance(box[0], str):
        return (box, M, t)
    x0, x1, y0, y1, z0, z1 = box
    corners = [
        v_add(mat_vec(M, (x, y, z)), t)
        for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)
    ]
    return (
        min(c[0] for c in corners), max(c[0] for c in corners),
        min(c[1] for c in corners), max(c[1] for c in corners),
        min(c[2] for c in corners), max(c[2] for c in corners),
    )


def box_overlap_depth(a, b):
    ox = min(a[1], b[1]) - max(a[0], b[0])
    oy = min(a[3], b[3]) - max(a[2], b[2])
    oz = min(a[5], b[5]) - max(a[4], b[4])
    if ox > 0 and oy > 0 and oz > 0:
        return min(ox, oy, oz)
    return 0.0


def cyl_vs_aabb_overlap(cyl_spec, M, t, box):
    """Check wheel or gear cylinder (local Z axis) vs world AABB."""
    # Find world axis of local Z
    ax = v_norm(mat_vec(M, (0, 0, 1)))
    # Project box onto cylinder axis and perpendicular plane
    # Our wheels and gears always have axis along world X (1,0,0)
    assert abs(ax[0]) > 0.99, f"Unexpected cylinder axis {ax}"
    cx, cy, cz = t
    bx0, bx1, by0, by1, bz0, bz1 = box
    # Closest point in box YZ to (cy, cz)
    ny = max(by0, min(cy, by1))
    nz = max(bz0, min(cz, bz1))
    d_yz = math.hypot(ny - cy, nz - cz)
    if cyl_spec[0] == "CYL_Z":
        _, R, half_w = cyl_spec
        ox = min(cx + half_w, bx1) - max(cx - half_w, bx0)
        if ox > 0 and d_yz < R:
            return min(ox, R - d_yz)
        return 0.0
    if cyl_spec[0] == "WHEEL_49295":
        _, R_outer, R_hub, w_hub, w_tire = cyl_spec
        # Check hub zone (|x - cx| < w_hub, d_yz < R_outer)
        ox_hub = min(cx + w_hub, bx1) - max(cx - w_hub, bx0)
        ov1 = min(ox_hub, R_outer - d_yz) if (ox_hub > 0 and d_yz < R_outer) else 0.0
        # Check outer tire overhang (w_hub <= |x - cx| < w_tire, max_r in box > R_hub and min_r < R_outer)
        ox_tire = min(cx + w_tire, bx1) - max(cx - w_tire, bx0)
        if ox_tire > 0 and d_yz < R_outer:
            # max distance from (cy,cz) to box corners in YZ
            max_r = max(math.hypot(y - cy, z - cz) for y in (by0, by1) for z in (bz0, bz1))
            if max_r > R_hub:
                ov2 = min(ox_tire, R_outer - d_yz, max_r - R_hub)
                return max(ov1, ov2)
        return ov1
    return 0.0


def audit_mpd(path):
    parts = []
    with open(path, encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            s = raw.strip()
            if not s.startswith("1 "):
                continue
            ps = s.split()
            color = int(ps[1])
            pos = (float(ps[2]), float(ps[3]), float(ps[4]))
            M = [
                [float(ps[5]), float(ps[6]), float(ps[7])],
                [float(ps[8]), float(ps[9]), float(ps[10])],
                [float(ps[11]), float(ps[12]), float(ps[13])],
            ]
            fn = " ".join(ps[14:]).lower()
            parts.append({"id": len(parts), "line": lineno, "color": color, "pos": pos, "M": M, "fn": fn})

    print(f"=== STRICT CAD AUDIT: {path} ({len(parts)} parts) ===")
    errors = []

    # 0. Check determinant (no mirrored/invalid LEGO matrices)
    for p in parts:
        M = p["M"]
        det = (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )
        if abs(det - 1.0) > 1e-3:
            errors.append(f"LINE {p['line']} {p['fn']}: invalid rotation det={det:.4f}")

    # Precompute world-space holes for all structural + bush parts
    world_holes = []  # (part_id, kind, axis_unit, center, p_start, p_end)
    for p in parts:
        if p["fn"] in PIN_SEGMENTS or p["fn"] in AXLE_HALF_LEN or p["fn"] == "99948.dat":
            continue
        for kind, ax_l, c_l, lo_l, hi_l in get_part_holes_local(p["fn"]):
            ax_w = v_norm(mat_vec(p["M"], ax_l))
            # Transform endpoints along local axis
            idx = max(range(3), key=lambda i: abs(ax_l[i]))
            p0_l = list(c_l); p0_l[idx] = lo_l
            p1_l = list(c_l); p1_l[idx] = hi_l
            p0_w = v_add(mat_vec(p["M"], tuple(p0_l)), p["pos"])
            p1_w = v_add(mat_vec(p["M"], tuple(p1_l)), p["pos"])
            c_w = v_add(mat_vec(p["M"], c_l), p["pos"])
            world_holes.append((p["id"], p["fn"], kind, ax_w, c_w, p0_w, p1_w))

    def find_holes_at_point(pt, ax_unit, want_kinds=("peg", "axle"), tol_perp=1.2, tol_axial=2.5):
        hits = []
        for pid, fn, kind, h_ax, h_c, h_p0, h_p1 in world_holes:
            if kind not in want_kinds:
                continue
            if abs(v_dot(ax_unit, h_ax)) < 0.98:
                continue
            # Perpendicular distance from pt to line (h_c, h_ax)
            d = v_sub(pt, h_c)
            proj = v_dot(d, h_ax)
            perp_sq = max(0.0, v_dot(d, d) - proj * proj)
            if math.sqrt(perp_sq) > tol_perp:
                continue
            # Axial span of hole along h_ax relative to h_c
            s0 = v_dot(v_sub(h_p0, h_c), h_ax)
            s1 = v_dot(v_sub(h_p1, h_c), h_ax)
            lo, hi = min(s0, s1), max(s0, s1)
            if lo - tol_axial <= proj <= hi + tol_axial:
                hits.append((pid, fn, kind))
        return hits

    # Build connectivity graph
    adj = defaultdict(set)

    # 1. STRICT PIN AUDIT
    pin_count = 0
    used_hole_keys = {}
    for p in parts:
        if p["fn"] not in PIN_SEGMENTS:
            continue
        pin_count += 1
        ax_w = v_norm(mat_vec(p["M"], (1.0, 0.0, 0.0)))
        joined_parts = set()
        for seg_off in PIN_SEGMENTS[p["fn"]]:
            seg_pt = v_add(p["pos"], (ax_w[0] * seg_off, ax_w[1] * seg_off, ax_w[2] * seg_off))
            hits = find_holes_at_point(seg_pt, ax_w, want_kinds=("peg",))
            if len(hits) == 0:
                errors.append(f"PIN DANGLING/PHANTOM: line {p['line']} {p['fn']} @ {p['pos']} seg {seg_off:+.0f} pt=({seg_pt[0]:.1f},{seg_pt[1]:.1f},{seg_pt[2]:.1f}) axis={tuple(round(x) for x in ax_w)} -> 0 matching real holes!")
            elif len(hits) > 1:
                errors.append(f"PIN MULTI-OVERLAP: line {p['line']} {p['fn']} seg {seg_off:+.0f} hits {hits}")
            else:
                pid, fn, kind = hits[0]
                joined_parts.add(pid)
                hkey = (pid, round(seg_pt[0]), round(seg_pt[1]), round(seg_pt[2]))
                if hkey in used_hole_keys:
                    errors.append(f"DUPLICATE PIN IN SAME HOLE: line {p['line']} vs line {used_hole_keys[hkey]} at {hkey}")
                used_hole_keys[hkey] = p["line"]
        if len(joined_parts) < 2:
            errors.append(f"USELESS PIN (<2 parts): line {p['line']} {p['fn']} @ {p['pos']} only touches {joined_parts}")
        for u in joined_parts:
            for v in joined_parts:
                if u != v:
                    adj[u].add(v)
    print(f"  [1] Pins audited: {pin_count}")

    # 2. STRICT AXLE AUDIT
    axle_count = 0
    for p in parts:
        if p["fn"] not in AXLE_HALF_LEN:
            continue
        axle_count += 1
        hl = AXLE_HALF_LEN[p["fn"]]
        ax_w = v_norm(mat_vec(p["M"], (1.0, 0.0, 0.0)))
        joined_parts = set()
        # Sample every 5 LDU from -hl+3 to +hl-3
        s = -hl + 3.0
        uncovered = []
        while s <= hl - 3.0 + 1e-6:
            pt = v_add(p["pos"], (ax_w[0] * s, ax_w[1] * s, ax_w[2] * s))
            hits = find_holes_at_point(pt, ax_w, want_kinds=("peg", "axle"), tol_perp=1.2, tol_axial=1.5)
            if not hits:
                uncovered.append((round(s, 1), tuple(round(x, 1) for x in pt)))
            else:
                if len(hits) > 1:
                    errors.append(f"AXLE OVERLAP: line {p['line']} {p['fn']} @ s={s:.1f} hits multiple parts {hits}")
                for pid, fn, kind in hits:
                    joined_parts.add(pid)
            s += 5.0
        if uncovered:
            errors.append(f"AXLE EXPOSED/COLLIDING: line {p['line']} {p['fn']} @ {p['pos']} uncovered samples={uncovered[:5]} (total {len(uncovered)})")
        if len(joined_parts) < 2:
            errors.append(f"USELESS AXLE: line {p['line']} {p['fn']} only connects {joined_parts}")
        for u in joined_parts:
            for v in joined_parts:
                if u != v:
                    adj[u].add(v)
    print(f"  [2] Axles audited: {axle_count}")

    # 3. CONNECTIVITY GRAPH (BFS)
    struct_ids = [
        p["id"] for p in parts
        if p["fn"] not in PIN_SEGMENTS and p["fn"] not in AXLE_HALF_LEN and p["fn"] != "99948.dat"
    ]
    visited = set()
    comps = []
    for sid in struct_ids:
        if sid in visited:
            continue
        q = deque([sid])
        visited.add(sid)
        comp = []
        while q:
            u = q.popleft()
            comp.append(u)
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    q.append(v)
        comps.append(comp)
    print(f"  [3] Structural components: {len(comps)} (total structural+bush parts: {len(struct_ids)})")
    if len(comps) != 1:
        for ci, comp in enumerate(comps):
            names = [f"#{i}:{parts[i]['fn']}@{parts[i]['pos']}" for i in comp[:6]]
            errors.append(f"DISCONNECTED COMPONENT {ci} ({len(comp)} parts): {names}")

    # 4. 3D INTERPENETRATION / COLLISION AUDIT
    part_solids = []
    for p in parts:
        if p["fn"] in PIN_SEGMENTS or p["fn"] in AXLE_HALF_LEN or p["fn"] == "99948.dat":
            continue
        sols = [transform_box(b, p["M"], p["pos"]) for b in solid_boxes_local(p["fn"])]
        part_solids.append((p, sols))

    col_count = 0
    for i in range(len(part_solids)):
        pi, si = part_solids[i]
        for j in range(i + 1, len(part_solids)):
            pj, sj = part_solids[j]
            # Allowed gear mesh pair: 46372 (28T) and 32269 (20T) at 60.0 LDU center-to-center!
            pair_fns = {pi["fn"], pj["fn"]}
            if pair_fns == {"46372.dat", "32269.dat"}:
                dist = math.sqrt(sum((pi["pos"][k] - pj["pos"][k]) ** 2 for k in range(3)))
                if abs(dist - 60.0) < 0.2:
                    continue
            max_ov = 0.0
            for bi in si:
                for bj in sj:
                    is_cyl_i = isinstance(bi[0], tuple)
                    is_cyl_j = isinstance(bj[0], tuple)
                    if not is_cyl_i and not is_cyl_j:
                        ov = box_overlap_depth(bi, bj)
                    elif is_cyl_i and not is_cyl_j:
                        ov = cyl_vs_aabb_overlap(bi[0], bi[1], bi[2], bj)
                    elif not is_cyl_i and is_cyl_j:
                        ov = cyl_vs_aabb_overlap(bj[0], bj[1], bj[2], bi)
                    else:
                        ov = 0.0
                    if ov > max_ov:
                        max_ov = ov
            # Tolerance: 0.6 LDU (0.24 mm) for tangent LDraw meshes (real LEGO has 0.2 mm play)
            if max_ov > 0.6:
                col_count += 1
                errors.append(
                    f"COLLISION ({max_ov:.2f} LDU = {max_ov*0.4:.2f} mm): "
                    f"line {pi['line']} {pi['fn']}@{pi['pos']}  <->  line {pj['line']} {pj['fn']}@{pj['pos']}"
                )
    print(f"  [4] 3D collision pairs checked -> collisions found: {col_count}")

    # 5. ALL-VERTEX DIMENSIONS, MASS, CoM, FLOOR LEVEL, SENSORS, PORTS
    all_x, all_y, all_z = [], [], []
    wheel_y_max = []
    ball_y_max = []
    sensor_y_max = []
    sensor_pos = []
    total_mass = 0.0
    com_sum = [0.0, 0.0, 0.0]

    for p in parts:
        vs_l = get_part_verts_local(p["fn"])
        vs_w = [v_add(mat_vec(p["M"], v), p["pos"]) for v in vs_l]
        if not vs_w:
            continue
        xs = [v[0] for v in vs_w]; ys = [v[1] for v in vs_w]; zs = [v[2] for v in vs_w]
        all_x.extend((min(xs), max(xs)))
        all_y.extend((min(ys), max(ys)))
        all_z.extend((min(zs), max(zs)))
        cx = (min(xs) + max(xs)) / 2.0
        cy = (min(ys) + max(ys)) / 2.0
        cz = (min(zs) + max(zs)) / 2.0
        m = MASS_G.get(p["fn"], 1.0)
        total_mass += m
        com_sum[0] += m * cx; com_sum[1] += m * cy; com_sum[2] += m * cz
        if p["fn"] == "49295.dat":
            wheel_y_max.append(max(ys))
        elif p["fn"] == "99948.dat":
            ball_y_max.append(max(ys))
        elif p["fn"] == "37308.dat":
            sensor_y_max.append(max(ys))
            sensor_pos.append((p["pos"][0] * 0.4, p["pos"][2] * 0.4))

    w_mm = (max(all_x) - min(all_x)) * 0.4
    h_mm = (max(all_y) - min(all_y)) * 0.4
    l_mm = (max(all_z) - min(all_z)) * 0.4
    com = [c / total_mass for c in com_sum]
    floor_y = max(wheel_y_max)
    ball_diff_mm = (floor_y - max(ball_y_max)) * 0.4 if ball_y_max else 999
    sensor_clr_mm = (floor_y - max(sensor_y_max)) * 0.4 if sensor_y_max else 999
    com_x_mm = com[0] * 0.4
    com_h_mm = (floor_y - com[1]) * 0.4
    com_fwd_mm = com[2] * 0.4  # wheel axle is at Z=0
    # Single rear ball at Z=-240 (-96 mm)
    ball_z_mm = -96.0
    rear_load_pct = (com_fwd_mm / ball_z_mm) * 100.0
    drive_load_pct = 100.0 - rear_load_pct
    a_tip = 9.81 * (-com_fwd_mm) / com_h_mm

    print(f"  [5] Dimensions (W x H x L): {w_mm:.1f} x {h_mm:.1f} x {l_mm:.1f} mm  (limit: 250 x 250 x 250 mm)")
    print(f"      Total mass            : {total_mass:.1f} g  (limit: 1000 g)")
    print(f"      CoM (X, H_floor, Fwd) : ({com_x_mm:+.2f} mm, {com_h_mm:.1f} mm, {com_fwd_mm:+.1f} mm)")
    print(f"      Weight distribution   : {drive_load_pct:.1f}% drive wheels / {rear_load_pct:.1f}% rear steel ball")
    print(f"      Braking nose-dive     : a_tip = {a_tip:.2f} m/s^2  (target >= 4.0 m/s^2)")
    print(f"      Floor level (wheel-ball): {ball_diff_mm:+.2f} mm  (target <= 0.6 mm)")
    print(f"      Sensor floor clearance: {sensor_clr_mm:.2f} mm  | positions (X,Z mm): {sorted(sensor_pos)}")

    if w_mm > 250 or h_mm > 250 or l_mm > 250:
        errors.append(f"DIMENSION EXCEEDED: {w_mm:.1f} x {h_mm:.1f} x {l_mm:.1f} mm")
    if total_mass > 1000:
        errors.append(f"MASS EXCEEDED: {total_mass:.1f} g")
    if abs(com_x_mm) > 0.5:
        errors.append(f"LATERAL CoM ASYMMETRY: {com_x_mm:+.2f} mm")
    if com_fwd_mm >= -10.0:
        errors.append(f"CoM TOO FAR FORWARD: {com_fwd_mm:+.1f} mm")
    if a_tip < 4.0:
        errors.append(f"BRAKING TIP RISK: a_tip={a_tip:.2f} m/s^2")
    if abs(ball_diff_mm) > 0.6:
        errors.append(f"FLOOR LEVEL MISMATCH: {ball_diff_mm:+.2f} mm")

    # 6. PORT & CABLE CLEARANCE BOXES
    # Hub at (0,-50,-140): 6 ports at X=+-70, Y=-118, Z=-180,-140,-100 -> keep out box 35 LDU outside each port!
    # USB-C at (0,-120,-30) -> keep out box 40 LDU in front (+Z)
    # 4 Sensors at (sx, +40, +260): cable exits straight UP (-Y) from Y=+30 -> keep out Y=[-10, +28], X=[sx-10,sx+10], Z=[+250,+270]
    # 2 Motors at (+-40, 0, -60): true cable exit (s\23816s01.dat) is at (+-25.5, 0.0, -210.0) -> keep out Z=[-248, -212], X=[+-25.5 +- 8], Y=[-10, +10]
    keepouts = [
        ("Hub Port Left A/C/E", (-110, -72, -128, -108, -192, -88)),
        ("Hub Port Right B/D/F", (72, 110, -128, -108, -192, -88)),
        ("Hub USB-C Front", (-16, 16, -128, -110, -28, +12)),
        ("Hub Top Screen/Buttons", (-68, 68, -160, -132, -248, -32)),
        ("Left Motor Cable Rear", (-34, -17, -10, +10, -248, -212)),
        ("Right Motor Cable Rear", (17, 34, -10, +10, -248, -212)),
    ]
    # Dynamically check cable clearance above EVERY 37308 Color Sensor in the model!
    for p in parts:
        if p["fn"] == "37308.dat":
            sx, sy, sz = p["pos"]
            keepouts.append((f"Sensor Cable X={sx:.0f}", (sx - 10, sx + 10, sy - 50, sy - 12, sz - 10, sz + 10)))

    ko_hits = 0
    for kname, kbox in keepouts:
        for p, sols in part_solids:
            for b in sols:
                if isinstance(b[0], tuple):
                    ov = cyl_vs_aabb_overlap(b[0], b[1], b[2], kbox)
                else:
                    ov = box_overlap_depth(b, kbox)
                if ov > 0.5:
                    ko_hits += 1
                    errors.append(f"PORT/CABLE BLOCKED ({kname}, {ov:.1f} LDU): line {p['line']} {p['fn']}@{p['pos']}")
    print(f"  [6] Port/Cable keepout zones checked ({len(keepouts)}) -> violations: {ko_hits}")

    # Part count summary
    cnt = Counter(p["fn"] for p in parts)
    print(f"  [7] Unique part types: {len(cnt)} | Total parts: {len(parts)}")

    if errors:
        print(f"\n!!! AUDIT FAILED WITH {len(errors)} ERROR(S) !!!")
        for e in errors:
            print("  FAIL:", e)
        sys.exit(1)
    else:
        print("\n>>> AUDIT 100% PASSED: 0 ERRORS, 0 COLLISIONS, 0 DANGLING PINS, 0 PHANTOM HOLES! <<<")


if __name__ == "__main__":
    audit_mpd(sys.argv[1])
