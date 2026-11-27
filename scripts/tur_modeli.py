"""Kaba tur suresi modeli: tasarim seceneklerini KARSILASTIRMAK icin (gercek sure tahmini degil).
Pist: saha_olcu.json eleman listesi (duzluk uzunluklari + kose tipleri).
Hiz profili: ileri-geri gecis (hizlanma / fren sinirli), kose hizi = min(dis teker siniri, tutunma siniri).
"""
import json, math, sys

EL = json.load(open('/home/kuzey/Projeler/line-follower-4sensor/scripts/saha_olcu.json'))['elemanlar']
G = 9.81


def segmentler(L, yontem):
    """[(uzunluk_m, egrilik_yaricapi_m veya None, tip)] listesi. Keskin kosede yay yaricapi
    look-ahead (L) ve komsu duzluklerle sinirli."""
    n = len(EL)
    seg = []
    for i, e in enumerate(EL):
        once = e['oncesi_mm'] / 1000.0
        sonra = EL[(i + 1) % n]['oncesi_mm'] / 1000.0
        ad = e['ad']
        if ad == 'X':
            seg.append((once, None, 'D')); continue
        if ad == 'GAP':
            seg.append((once, None, 'D')); seg.append(((e['bit_mm'] - e['bas_mm']) / 1000.0, None, 'GAP')); continue
        aci = math.radians(abs(e['aci']))
        if ad.endswith('C'):  # yuvarlak: cizgi yaricapi
            R = (e['bit_mm'] - e['bas_mm']) / 1000.0 / aci
            seg.append((once, None, 'D')); seg.append((R * aci, R, 'C')); continue
        # keskin kose
        if yontem == 'pivot':
            seg.append((once, None, 'D')); seg.append((0.0, 0.0, 'P%.0f' % math.degrees(aci))); continue
        t = lambda R: R * math.tan(aci / 2)
        R = L
        # tegetler komsu duzluklerin yarisini gecmesin
        R = min(R, (once * 0.5) / math.tan(aci / 2), (sonra * 0.5) / math.tan(aci / 2))
        R = max(R, 0.03)
        seg.append((max(once - t(R), 0.0), None, 'D'))
        seg.append((R * aci, R, 'S'))
        # sonraki duzlukten t(R) dusulecek: basitce bir sonraki elemanin oncesini kisaltmak yerine
        # burada negatif duzeltme ekle
        seg.append((-t(R), None, 'ADJ'))
    # ADJ: bir sonraki duz parcadan dus
    out = []
    borc = 0.0
    for s in seg:
        if s[2] == 'ADJ':
            borc += -s[0]; continue
        if s[2] in ('D', 'GAP') and borc > 0:
            u = max(s[0] - borc, 0.0); borc = 0.0; out.append((u, s[1], s[2])); continue
        out.append(s)
    return out


def tur(k=1.0, L=0.13, b=0.143, V1=0.84, a1=4.0, d1=6.0, mu=0.6, yontem='yay', omega_pivot=6.0, v_pivot=0.15):
    V = V1 * k
    a = a1 / k
    d = d1 / k
    seg = segmentler(L, yontem)
    # ayriklastir: her nokta icin hiz siniri
    ds = 0.005
    lim = []
    ekstra = 0.0  # pivot sureleri
    for u, R, tip in seg:
        if tip.startswith('P'):
            aci = math.radians(float(tip[1:]))
            ekstra += aci / omega_pivot + 0.04
            lim.append(v_pivot)  # pivot noktasinda hiz ~0
            continue
        n = max(int(u / ds), 0)
        if R:
            vc = min(V / (1 + b / (2 * R)), math.sqrt(mu * G * R))
        else:
            vc = V
        lim += [vc] * n
    N = len(lim)
    v = lim[:]
    # ileri gecis (hizlanma) - turu iki kez donerek dairesel
    for _ in range(2):
        for i in range(1, N):
            v[i] = min(v[i], math.sqrt(v[i - 1] ** 2 + 2 * a * ds))
        v[0] = min(v[0], math.sqrt(v[-1] ** 2 + 2 * a * ds))
    for _ in range(2):
        for i in range(N - 2, -1, -1):
            v[i] = min(v[i], math.sqrt(v[i + 1] ** 2 + 2 * d * ds))
        v[-1] = min(v[-1], math.sqrt(v[0] ** 2 + 2 * d * ds))
    t = sum(ds / max(x, 0.05) for x in v) + ekstra
    yol = N * ds
    return t, yol


if __name__ == '__main__':
    print('Yay yontemi (ideal kontrol), V1=0.84 m/s dolu pil 1:1, mu=0.6')
    for k in (1.0, 1.2, 1.29, 1.4):
        for L in (0.13, 0.15, 0.18):
            for b in (0.12, 0.136, 0.143, 0.20):
                t, yol = tur(k=k, L=L, b=b)
                print(f'k={k:4.2f} L={L*1000:3.0f} b={b*1000:3.0f}  tur={t:5.2f} sn  yol={yol:5.2f} m')
    print('\nPivot yontemi (fren + yerinde donus), keskin koselerde')
    for k in (1.0, 1.4):
        for b, om in ((0.143, 5.0), (0.143, 7.0), (0.20, 7.0), (0.20, 9.0)):
            t, yol = tur(k=k, b=b, yontem='pivot', omega_pivot=om)
            print(f'k={k:4.2f} b={b*1000:3.0f} omega={math.degrees(om):4.0f} d/s  tur={t:5.2f} sn')
