"""Rakip videosu: her karede iki acik mavi tekeri ayri ayri bul (saha koordinatinda, mm).
Cikti: D/teker.npy [kare, t, n_teker, x1, y1, x2, y2] (n=2 ise iki teker)
"""
import sys, cv2, numpy as np

D = sys.argv[1]
Hs = np.load(D + "/H.npy")
W, Hh = 500, 700
cap = cv2.VideoCapture(D + "/v.avi")
fps = 60000 / 1001
rows = []
i = 0
while True:
    ok, fr = cap.read()
    if not ok:
        break
    wp = cv2.warpPerspective(fr, Hs[i], (W, Hh))
    hsv = cv2.cvtColor(wp, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    mavi = ((h >= 85) & (h <= 110) & (s > 70) & (v > 100)).astype(np.uint8)
    mavi[:6] = 0; mavi[-6:] = 0; mavi[:, :6] = 0; mavi[:, -6:] = 0
    mavi = cv2.morphologyEx(mavi, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(mavi)
    blobs = []
    for j in range(1, n):
        if st[j, 4] < 12:
            continue
        ys, xs = np.nonzero(lab == j)
        thr = np.percentile(ys, 70)          # kameraya yakin alt kisim = zemine yakin
        b = ys >= thr
        blobs.append((st[j, 4], xs[b].mean() * 4.0, ys[b].mean() * 4.0))
    blobs.sort(reverse=True)
    if len(blobs) >= 2:
        # en buyuk iki leke, birbirine 80-320 mm uzaklikta olmali
        a, b = blobs[0], blobs[1]
        d = np.hypot(a[1] - b[1], a[2] - b[2])
        if 80 <= d <= 320:
            rows.append([i, i / fps, 2, a[1], a[2], b[1], b[2]])
        else:
            rows.append([i, i / fps, 1, a[1], a[2], np.nan, np.nan])
    elif len(blobs) == 1:
        a = blobs[0]
        rows.append([i, i / fps, 1, a[1], a[2], np.nan, np.nan])
    else:
        rows.append([i, i / fps, 0, np.nan, np.nan, np.nan, np.nan])
    i += 1
a = np.array(rows)
np.save(D + "/teker.npy", a)
print("kare", len(a), "iki teker", int((a[:, 2] == 2).sum()), "tek", int((a[:, 2] == 1).sum()))
d = np.hypot(a[:, 3] - a[:, 5], a[:, 4] - a[:, 6])
d = d[np.isfinite(d)]
print("iki teker arasi mm: medyan %.0f  p25 %.0f  p75 %.0f" % (np.median(d), np.percentile(d, 25), np.percentile(d, 75)))
