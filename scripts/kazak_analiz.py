#!/usr/bin/env python3
"""Kazak kodu kosu analizi: robotun logundan sahada NEREDE, NE ZAMAN, NASIL ve NEDEN hata yaptigini cikarir.

Yontem
  1. Log okunur: KZK seyrek satirlari (50 ms + olaylar) ve varsa KZD yogun bellek dokumu (her dongu).
     Kosular zaman sifirlanmasindan ayrilir.
  2. HIZALAMA: robotun jiroskop yonu (kesin olcum) yola gore orneklenir ve sahanin referans rotasinin
     "rota konumuna gore yon" profiliyle DTW (dinamik zaman bukme) ile hizalanir. Sonuc: her an robotun
     sensor dizisinin rotada nerede oldugu (s) ve yon hatasi. Rotadan sapma, ters gezme, rota atlama
     bu hizalamanin bozuldugu yerlerdir.
  3. Konum: enkoder + jiroskop olu hesap, hizali ve saglam orneklerde rotaya yavasca cekilir (cizim icin).
  4. Olaylar: rotadan sapma (yon hatasi), ters donus, gereksiz duzeltme donusu, kavsak gecisi, kayip/dur,
     duzluk titremesi (jiroskop salinimi, komut degisimi, ic sensor zikzaki), tur suresi, eleman zamanlari.
  5. Cikti: metin rapor (md) + JSON + saha uzerinde genel PNG + yon grafigi + her kritik olay icin yakin PNG.

Robot koduna saha bilgisi KOYMAZ; saha sadece bu analizde (bilgisayarda) kullanilir (Kuzey karari, 20 Kas 2026).

Kullanim (sistem python3):
  python3 scripts/kazak_analiz.py LOG [--kosu -1] [--cikti docs/analiz] [--ad AD] [--ileri 120 --ic 16 --dis 40]
  python3 scripts/kazak_analiz.py LOG_A --karsilastir LOG_B [--kosu -1 --kosu2 -1]
  python3 scripts/kazak_analiz.py LOG --liste          # logdaki kosulari listele
"""
import argparse
import binascii
import json
import math
import struct
import sys
from itertools import groupby
from pathlib import Path
from textwrap import fill

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from simulator import MM_PX, saha_goruntusu  # noqa: E402
import saha_olcu  # noqa: E402

KOK = Path(__file__).resolve().parent.parent
CACHE = Path.home() / ".cache" / "line-follower"
OLCU = Path(__file__).resolve().parent / "saha_olcu.json"
ADIM = 8.0          # hizalama ornekleme adimi (mm)
DTW_GECIKME_MM = 130.0   # hizalanan rota konumunun gercek sensor konumuna gore gecikmesi (sim kalibrasyonu)

# yogun kayit bicimi (kazak_kodu.py ile ayni)
# t(ms, 16 bit sarar), mod, D, C, E, F, cmdL, cmdR, velL, velR, yaw (desiderece, sarmasiz), yol (mm)
KAYIT = "<HB4BhhhhhH"
KAYIT_BOY = struct.calcsize(KAYIT)
MOD_KOD = {0: "T", 1: "K", 2: "SOL", 3: "SAG", 4: "DUR"}
A_DONUSLER = {}   # id(orn) -> donus listesi (anlat() kok sebep notu icin)
KRITIK = ("ROTADAN_KOPMA", "SAPMA", "TERS_DONUS", "ROTA_ATLAMA", "FAZLA_YOL", "DUR_YAY", "DUR_KAYIP")

# ------------------------------------------------------------------ log okuma


def kosulari_oku(yol):
    kosular, cur, prev = [], None, None
    for satir in open(yol, encoding="utf-8", errors="replace"):
        p = satir.split()
        if not p:
            continue
        if p[0] == "KZK" and len(p) >= 11:
            try:
                t = int(p[1])
                v = [int(x) for x in p[3:11]]
            except ValueError:
                continue
            if cur is None or t < prev - 500:
                cur = {"satirlar": [], "parca": {}, "bilgi": None}
                kosular.append(cur)
            cur["satirlar"].append((t, p[2], v))
            prev = t
        elif p[0] == "KZD" and cur is not None and len(p) >= 2:
            # KZD BAS n_kayit kayit_boy | KZD i HEX CRC16 | KZD SON
            if p[1] == "BAS" and len(p) >= 4:
                cur["bilgi"] = {"n": int(p[2]), "boy": int(p[3])}
                cur["parca"] = {}
            elif p[1] not in ("SON", "BELLEK") and len(p) >= 4:
                try:
                    veri = binascii.unhexlify(p[2])
                    if (sum(veri) & 0xFFFF) == int(p[3], 16):
                        cur["parca"][int(p[1])] = veri
                except (ValueError, binascii.Error):
                    pass
    for k in kosular:
        k["yogun"] = yogun_coz(k["parca"], k["bilgi"]) if (k["bilgi"] and k["parca"]) else None
    return kosular


def yogun_coz(parcalar, bilgi):
    boy = bilgi["boy"]
    out, eksik = [], []
    for i in range(max(parcalar) + 1):
        veri = parcalar.get(i)
        if veri is None:
            eksik.append(i)
            continue
        for j in range(0, len(veri) - boy + 1, boy):
            out.append(struct.unpack_from(KAYIT, veri, j))
    return {"kayitlar": out, "eksik": eksik, "beklenen": bilgi["n"]}


def ornekler_seyrek(satirlar):
    o = []
    for t, mod, v in satirlar:
        l2, l1, r1, r2, sl, sg, yol, yaw = v
        maske = [True] * 4
        if mod in ("TUR", "BITTI", "DUR_SURE", "DUR_YAY"):
            maske = [False] * 4
        elif mod.endswith("_BIT"):
            maske = [False, True, True, False]   # dis sensorler BAS anindan kalma (kod oyle yaziyor)
        o.append({"t": float(t), "mod": mod, "s": [l2, l1, r1, r2], "m": maske, "cmd": (sl, sg),
                  "yol": float(yol), "yaw": float(yaw), "vel": None})
    return o


def ornekler_yogun(kayitlar):
    o, t_ofs, onceki = [], 0, None
    for r in kayitlar:
        t, mk, d, c, e, f, cl, cr, vl, vr, yaw, yol = r
        if onceki is not None and t + t_ofs < onceki - 30000:
            t_ofs += 65536
        tt = t + t_ofs
        onceki = tt
        o.append({"t": float(tt), "mod": MOD_KOD.get(mk, "?"), "s": [d, c, e, f], "m": [True] * 4,
                  "cmd": (cl, cr), "yol": float(yol), "yaw": yaw / 10.0, "vel": (vl, vr)})
    # yogun kayitta donus basi/sonu ayri satir yok: mod gecislerinden uret
    out, onceki_m = [], "T"
    for x in o:
        m = x["mod"]
        if m in ("SOL", "SAG") and onceki_m not in ("SOL", "SAG"):
            out.append(dict(x, mod=m + "_BAS"))
        elif m not in ("SOL", "SAG") and onceki_m in ("SOL", "SAG"):
            out.append(dict(x, mod=onceki_m + "_BIT"))
        else:
            out.append(x)
        onceki_m = m
    return out


# ------------------------------------------------------------------ saha ve rota


def saha():
    img = saha_goruntusu()
    CACHE.mkdir(parents=True, exist_ok=True)
    rc = CACHE / "ref_yol_cw.npy"
    if rc.exists():
        ref = np.load(rc)
    else:
        yol = saha_olcu.izle(img)
        ref = np.array([(p[0], p[1], p[2], {"T": 0, "K": 1, "G": 2}[p[3]]) for p in yol], dtype=np.float64)
        np.save(rc, ref)
    return img, ref, json.load(open(OLCU))


def rota(ref, olcu, yon, bas_mm=None):
    x, y, h = ref[:, 0].copy(), ref[:, 1].copy(), np.unwrap(ref[:, 2])
    s = np.arange(len(x)) * saha_olcu.ADIM
    L = float(s[-1])
    el = [{"no": e["no"], "ad": e["ad"], "aci": e.get("aci", 0), "bas": float(e["bas_mm"]), "bit": float(e["bit_mm"])}
          for e in olcu["elemanlar"]]
    if yon == "ccw":
        x, y = x[::-1].copy(), y[::-1].copy()
        h = np.unwrap(h[::-1] + math.pi)
        el2 = []
        for e in reversed(el):
            ad = e["ad"]
            if ad[0] in "RL":
                ad = ("L" if ad[0] == "R" else "R") + ad[1:]
            el2.append({"no": e["no"], "ad": ad, "aci": -e["aci"], "bas": L - e["bit"], "bit": L - e["bas"]})
        el = el2
    if bas_mm is not None:
        # robot rotanin ortasindan basladi: rotayi bu noktadan baslayacak sekilde dondur (bas_mm saat yonu
        # numaralandirmasinda, yani saha_olcu.json bas_mm/bit_mm koordinatinda)
        off = (float(bas_mm) if yon == "cw" else L - float(bas_mm)) % L
        i = int(round(off / saha_olcu.ADIM)) % len(x)
        adim_h = h[1] - h[0] if len(h) > 1 else 0.0
        top_h = h[-1] - h[0] + adim_h
        x = np.concatenate([x[i:], x[:i]])
        y = np.concatenate([y[i:], y[:i]])
        h = np.concatenate([h[i:], h[:i] + top_h])
        off = i * saha_olcu.ADIM
        el = [dict(e, bas=(e["bas"] - off) % L, bit=(e["bit"] - off) % L) for e in el]
        el.sort(key=lambda e: e["bas"])
    h0 = float(h[0])   # rotanin baslangictaki mutlak yonu (konum cizimi icin)
    h = h - h[0]
    k = 5   # izleyicinin kucuk salinimlarini temizle
    hs = np.convolve(np.pad(h, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
    return {"x": x, "y": y, "h": hs, "s": s, "L": L, "el": el, "toplam": float(hs[-1] - hs[0]), "h0": h0}


def rota_nokta(R, s):
    """s (mm, birden fazla tur olabilir) icin rota noktasi ve sarmasiz yonu."""
    s = np.asarray(s, dtype=np.float64)
    tur = np.floor(s / R["L"])
    ss = s - tur * R["L"]
    return (np.interp(ss, R["s"], R["x"]), np.interp(ss, R["s"], R["y"]),
            np.interp(ss, R["s"], R["h"]) + tur * R["toplam"])


def eleman_isim(R, s):
    L = R["L"]
    ss = s % L
    onc = min(R["el"], key=lambda e: (ss - e["bit"]) % L)
    son = min(R["el"], key=lambda e: (e["bas"] - ss) % L)
    return onc, (ss - onc["bit"]) % L, son, (son["bas"] - ss) % L


# ------------------------------------------------------------------ hizalama (DTW)


def _dtw(ry, rh, bas_maske, ceza):
    """ry (N) robot yonu, rh (M) rota yonu. Doner: her satirin en iyi maliyeti ve geri izleme tablolari."""
    N, M = len(ry), len(rh)
    INF = 1e15
    jj = np.arange(M)
    secim_k = np.zeros((N, M), dtype=np.int32)    # bu satirda yatay yolun basladigi sutun
    secim_d = np.zeros((N, M), dtype=np.bool_)    # o sutuna alttan capraz mi (True) dikey mi geldi
    satirlar = np.zeros((N, M))
    onceki = None
    for i in range(N):
        fark = np.abs(np.remainder(ry[i] - rh + math.pi, 2 * math.pi) - math.pi)
        c = np.degrees(np.minimum(fark, math.radians(90.0)))
        if i == 0:
            B = np.where(bas_maske, c, INF)
            d_sec = np.ones(M, dtype=np.bool_)
        else:
            capraz = np.concatenate(([INF], onceki[:-1]))
            dikey = onceki + ceza
            d_sec = capraz <= dikey
            B = c + np.minimum(capraz, dikey)
        # yatay adim: D[j] = min_{k<=j} (B[k] + sum_{m=k+1..j} (c[m] + ceza))
        Q = np.cumsum(c + ceza)
        w = B - Q
        run = np.minimum.accumulate(w)
        secim_k[i] = np.maximum.accumulate(np.where(w <= run, jj, 0))
        secim_d[i] = d_sec
        onceki = Q + run
        satirlar[i] = onceki
    return satirlar, secim_k, secim_d


def _geri_izle(secim_k, secim_d, i_son, j):
    es = np.zeros(i_son + 1, dtype=np.int64)
    for i in range(i_son, -1, -1):
        k = int(secim_k[i, j])
        es[i] = (k + j) // 2
        if i == 0:
            break
        j = k - 1 if secim_d[i, k] else k
    return es


def _yeniden_bul(ry, rh, rh_r, i_bas, j_kopus, i_kopus, pencere=75, esik=15.0, yakin=250):
    """Kopustan sonra robotun rotaya (ILERI ya da TERS yonde) geri girdigi ilk yeri arar.
    Robotun 600 mm'lik yon profili (icinde en az 60 derece donus olmali; duzluk her yere uyar) rotada
    bir yere ortalama 15 derece altinda uymali. Donus: (i, j_ileri_indeks, yon +1/-1) ya da None."""
    N, M = len(ry), len(rh)
    adim_m = range(0, pencere, 3)
    for i in range(i_bas, N - pencere, 3):
        w = ry[i:i + pencere]
        if np.ptp(w) < math.radians(60):
            continue
        robot_yol = i - i_kopus
        adaylar = []
        for yon, prof in ((1, rh), (-1, rh_r)):
            maliyet = np.zeros(M - pencere)
            for m in adim_m:
                fark = np.abs(np.remainder(w[m] - prof[m:M - pencere + m] + math.pi, 2 * math.pi) - math.pi)
                maliyet += np.degrees(fark)
            maliyet /= len(adim_m)
            iyi = np.where(maliyet < esik)[0]
            if not len(iyi):
                continue
            j_ileri = iyi if yon == 1 else (M - 1 - iyi)      # ileri rota indeksine cevir
            # kopus yerinin cevresi: 2 m geri ile robotun gittigi yol + 2 m ileri arasi
            yakinda = (j_ileri >= j_kopus - yakin - robot_yol) & (j_ileri <= j_kopus + robot_yol + yakin)
            secilen = iyi[yakinda] if yakinda.any() else (iyi if robot_yol > 400 else iyi[:0])
            for jx in secilen:
                ji = jx if yon == 1 else M - 1 - jx
                adaylar.append((maliyet[jx] + 0.02 * abs(ji - j_kopus), i, int(jx), yon))
        if adaylar:
            adaylar.sort()
            _, i, jx, yon = adaylar[0]
            return i, jx, yon
    return None


def hizala(orn, R, ileri, ceza=6.0):
    """Iki gecis: ilk hizalamadan jiroskop kaymasi (yavas degisen yon farki) tahmin edilir, cikarilir, tekrar hizalanir."""
    H = _hizala(orn, R, ileri, ceza)
    q, yh = H["q"], H["yh_q"]
    iyi = ~np.isnan(yh) & (np.abs(np.nan_to_num(yh)) < 25) & (H["yon_q"] == 1)
    if iyi.sum() > 50:
        sig = 1500.0 / ADIM
        idx = np.where(iyi)[0]
        kay = np.zeros(len(q))
        for i in range(len(q)):
            w = np.exp(-0.5 * ((idx - i) / sig) ** 2)
            kay[i] = np.sum(w * yh[idx]) / max(np.sum(w), 1e-9)
        H2 = _hizala(orn, R, ileri, ceza, kayma=np.radians(kay))
        H2["kayma_derece"] = float(kay[-1] - kay[0])
        return H2
    H["kayma_derece"] = 0.0
    return H


def _hizala(orn, R, ileri, ceza=6.0, sapma_esik=35.0, W=25, kayma=None):
    """Robot yonunu (yola gore ADIM aralikla) rota yon profiliyle PARCALI hizalar.
    Her parca bir DTW: satir basina en iyi maliyetin artisi 200 mm boyunca 35 dereceyi gecerse robot rotadan koptu.
    Kopus oncesi geri izlenir, robotun rotaya ILERI ya da TERS yonde geri girdigi yer aranir, oradan devam edilir.
    Sonuc: her ornek icin sensor dizisinin rota konumu s (kopukken NaN), yon hatasi, gidis yonu (+1 / -1)."""
    yol = np.maximum.accumulate(np.array([o["yol"] for o in orn]))
    yaw = np.radians([o["yaw"] for o in orn])
    q = np.arange(0.0, yol[-1] + ADIM, ADIM)
    ry = np.interp(q, yol, yaw)
    rs = np.arange(0.0, 3 * R["L"], ADIM)
    _, _, rh = rota_nokta(R, rs)
    rh_r = rh[::-1] + math.pi                      # rotayi tersten gezen robotun beklenen yonu
    n0 = max(3, int(200 / ADIM))
    ofs = float(np.median(ry[:n0] - rh[0]))        # robot baslangicta cizgiye tam paralel olmayabilir
    ry = ry - ofs
    if kayma is not None:
        ry = ry - kayma
    N, M = len(q), len(rs)
    jj = np.arange(M)
    eslesme = np.full(N, -1, dtype=np.int64)       # ILERI rota indeksi
    yon_q = np.zeros(N, dtype=np.int64)
    sapmalar = []
    i0, yon = 0, 1
    maske = (jj >= (ileri - 80) / ADIM) & (jj <= (ileri + 80) / ADIM)
    while i0 < N:
        prof = rh if yon == 1 else rh_r
        satir, sk, sd = _dtw(ry[i0:], prof, maske, ceza)
        en_iyi = satir.min(axis=1)
        artis = np.diff(en_iyi, prepend=en_iyi[0])
        ort = np.convolve(artis, np.ones(W) / W, mode="full")[:len(artis)]
        kopus = np.where((ort > sapma_esik) & (np.arange(len(ort)) >= W))[0]
        if not len(kopus):
            es = _geri_izle(sk, sd, len(satir) - 1, int(np.argmin(satir[-1])))
            eslesme[i0:] = es if yon == 1 else M - 1 - es
            yon_q[i0:] = yon
            break
        i_d = int(kopus[0])
        pb = max(0, i_d - W + 1)
        buyuk = np.where(artis[pb:i_d + 1] > sapma_esik)[0]
        bas = max(pb + (int(buyuk[0]) if len(buyuk) else 0), 1)
        es = _geri_izle(sk, sd, bas - 1, int(np.argmin(satir[bas - 1])))
        eslesme[i0:i0 + bas] = es if yon == 1 else M - 1 - es
        yon_q[i0:i0 + bas] = yon
        j_kopus = int(eslesme[i0 + bas - 1])
        ik = i0 + bas
        ib = min(ik + min(10, W), N - 1)
        beklenen_yon = rh[j_kopus] if yon == 1 else rh_r[M - 1 - j_kopus]
        sap = {"q0": ik, "j0": j_kopus, "yon0": yon,
               "yon_hatasi": float(np.degrees(np.remainder(ry[ib] - beklenen_yon + math.pi, 2 * math.pi) - math.pi))}
        geri = _yeniden_bul(ry, rh, rh_r, ik + 5, j_kopus, ik)
        if geri is None:
            sap.update({"q1": N - 1, "j1": None, "yon1": None})
            sapmalar.append(sap)
            break
        i_r, jx, yon = geri
        sap.update({"q1": i_r, "j1": jx if yon == 1 else M - 1 - jx, "yon1": yon})
        sapmalar.append(sap)
        i0 = i_r
        maske = np.abs(jj - jx) <= 3
    gecerli = eslesme >= 0
    ei = np.clip(eslesme, 0, M - 1)
    s_q = np.where(gecerli, rs[ei], np.nan)
    beklenen = np.where(yon_q == -1, rh[ei] + math.pi, rh[ei])
    yh_q = np.where(gecerli, np.degrees(np.remainder(ry - beklenen + math.pi, 2 * math.pi) - math.pi), np.nan)
    s = np.interp(yol, q[gecerli], s_q[gecerli])
    yh = np.interp(yol, q[gecerli], yh_q[gecerli])
    yon_o = np.interp(yol, q, yon_q).round().astype(int)
    kopuk = np.zeros(len(orn), dtype=bool)
    for sp in sapmalar:
        kopuk |= (yol >= q[sp["q0"]]) & (yol < q[sp["q1"]])
    s = np.where(kopuk, np.nan, s)
    yh = np.where(kopuk, np.nan, yh)
    return {"q": q, "s_q": s_q, "yh_q": yh_q, "s": s, "yh": yh, "ofs": ofs, "rh_q": np.where(gecerli, beklenen, np.nan),
            "ry_q": ry, "sapmalar": sapmalar, "kopuk": kopuk, "yon_q": yon_q, "yon": yon_o}


# ------------------------------------------------------------------ konum (cizim icin)


def konum(orn, H, R, ileri):
    """Olu hesap (enkoder + jiroskop); saglam hizali orneklerde birikmis kayma yavasca rotaya cekilir."""
    yol = np.array([o["yol"] for o in orn])
    th = np.radians([o["yaw"] for o in orn]) - H["ofs"] + R.get("h0", 0.0)
    K = len(orn)
    x, y = np.zeros(K), np.zeros(K)
    x0, y0, _ = rota_nokta(R, np.array([0.0]))
    x[0], y[0] = x0[0], y0[0]
    for k in range(1, K):
        ds = max(yol[k] - yol[k - 1], 0.0)
        dth = th[k] - th[k - 1]
        hm = (th[k] + th[k - 1]) / 2
        yarim = dth / 2
        kiris = math.sin(yarim) / yarim if abs(yarim) > 1e-4 else 1.0
        x[k] = x[k - 1] + ds * kiris * math.cos(hm)
        y[k] = y[k - 1] + ds * kiris * math.sin(hm)
    fx, fy = x + ileri * np.cos(th), y + ileri * np.sin(th)
    rx, ry, _ = rota_nokta(R, H["s"])
    t = np.array([o["t"] for o in orn])
    saglam = (np.abs(H["yh"]) < 10) & np.array([o["mod"] == "T" for o in orn])
    if saglam.sum() >= 3:
        sig = 1500.0   # 1.5 sn: kisa sapmalar oldugu gibi kalir, birikmis kayma duzelir
        w = np.exp(-0.5 * ((t[:, None] - t[None, saglam]) / sig) ** 2)
        ex = (w * (rx - fx)[saglam][None, :]).sum(1) / np.maximum(w.sum(1), 1e-9)
        ey = (w * (ry - fy)[saglam][None, :]).sum(1) / np.maximum(w.sum(1), 1e-9)
        x, y, fx, fy = x + ex, y + ey, fx + ex, fy + ey
    return {"x": x, "y": y, "th": th, "fx": fx, "fy": fy}


# ------------------------------------------------------------------ olaylar


def yanal_sensor(o, geo):
    """Sensor okumasindan cizginin robota gore yanal yeri (mm, + = cizgi robotun SOLUNDA). None: bilinmiyor."""
    if not all(o["m"]):
        return None
    lat = [geo["dis"], geo["ic"], -geo["ic"], -geo["dis"]]
    kara = [max(0.0, (geo["beyaz"] - v) / max(geo["beyaz"] - geo["siyah"], 1)) for v in o["s"]]
    top = sum(kara)
    if top < 0.25:
        return 0.0 if o["mod"] == "T" else None
    return sum(a * b for a, b in zip(kara, lat)) / top


def olaylari_cikar(orn, H, R, geo):
    geo_ileri = geo["ileri"]
    t = np.array([o["t"] for o in orn])
    yol = np.array([o["yol"] for o in orn])
    mod = [o["mod"] for o in orn]
    L, el = R["L"], R["el"]

    def eleman_yakini(s, once=150, sonra=200):
        en, enf = None, None
        for e in el:
            d = math.remainder(s - e["bas"], L)
            if -once <= d <= (e["bit"] - e["bas"]) + sonra and (en is None or abs(d) < abs(enf)):
                en, enf = e, d
        # kavsak oncelikli: kavsagin +-150 mm'sindeki kucuk donusler kavsagin etkisidir
        for e in el:
            d = math.remainder(s - e["bas"], L)
            if e["ad"] == "X" and abs(d) <= 150 and en is not None and en["ad"] != "X":
                en, enf = e, d
        return en, enf

    donusler, bas = [], None
    for k, m in enumerate(mod):
        if m.endswith("_BAS"):
            bas = k
        elif m.endswith("_BIT") and bas is not None:
            yon = "SOL" if m.startswith("SOL") else "SAG"
            e, d = eleman_yakini(H["s"][bas]) if not np.isnan(H["s"][bas]) else (None, None)
            beklenen = ("SAG" if e["ad"][0] == "R" else "SOL") if (e is not None and e["ad"][0] in "RL") else None
            if np.isnan(H["s"][bas]):
                tur = "kopukken"
            elif e is not None and e["ad"] == "X":
                tur = "kavsakta"
            elif beklenen is None:
                tur = "duzeltme"
            else:
                tur = "kose" if beklenen == yon else ("TERS" if abs(orn[k]["yaw"] - orn[bas]["yaw"]) >= 30 else "ters_kipirti")
            donusler.append({"k0": bas, "k1": k, "t0": t[bas], "t1": t[k], "yon": yon, "aci": orn[k]["yaw"] - orn[bas]["yaw"],
                             "sure": t[k] - t[bas], "s": H["s"][bas], "el": e, "el_mesafe": d, "tur": tur, "tetik": orn[bas]["s"]})
            bas = None

    olaylar = []

    def ekle(tip, k0, k1, **ek):
        k0, k1 = min(k0, len(orn) - 1), min(k1, len(orn) - 1)
        olaylar.append(dict({"tip": tip, "k0": k0, "k1": k1, "t0": t[k0], "t1": t[k1]}, **ek))

    for sp in H["sapmalar"]:
        q_ = H["q"]
        k0 = int(np.searchsorted(yol, q_[sp["q0"]]))
        k1 = int(np.searchsorted(yol, q_[sp["q1"]]))
        s0 = float(H["s_q"][sp["q0"] - 1]) if sp["q0"] > 0 else 0.0
        robot = (sp["q1"] - sp["q0"]) * ADIM
        if sp["j1"] is None:
            sinif, s1 = "robot rotaya bir daha GERI DONMEDI (log sonuna kadar)", None
        elif sp["yon1"] == -1 and sp["yon0"] == 1:
            s1 = sp["j1"] * ADIM
            sinif = "robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor"
        elif sp["yon1"] == 1 and sp["yon0"] == -1:
            s1 = sp["j1"] * ADIM
            sinif = "robot ters gidisten cikip rotaya DOGRU yonde geri girdi"
        else:
            s1 = sp["j1"] * ADIM
            dr = s1 - s0
            if dr < -200:
                sinif = "robot rotanin %.0f mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi" % -dr
            elif dr > robot + 300:
                sinif = "robot rotada %.0f mm ILERIYE atladi: bir bolumu kestirdi" % dr
            else:
                sinif = "robot %.0f mm sonra rotaya yakin bir yerden geri girdi" % robot
        ekle("ROTADAN_KOPMA", k0, k1, s0=s0, s1=s1, robot=robot, sinif=sinif, yon_hatasi=sp["yon_hatasi"])

    def kose_bolgesi(s):
        e, _ = eleman_yakini(s, once=120, sonra=260)
        return e is not None and e["ad"] not in ("X", "GAP")

    q, yhq, sq = H["q"], H["yh_q"], H["s_q"]
    kotu = (np.abs(np.nan_to_num(yhq)) > 45) & np.array([not np.isnan(v) and not kose_bolgesi(v) for v in sq])
    i = 0
    while i < len(q):
        if kotu[i]:
            j = i
            while j + 1 < len(q) and (kotu[j + 1] or (j + 4 < len(q) and kotu[j + 4])):
                j += 1
            if (j - i) * ADIM >= 150:
                ekle("SAPMA", int(np.searchsorted(yol, q[i])), int(np.searchsorted(yol, q[j])),
                     en_buyuk=float(np.max(np.abs(yhq[i:j + 1]))), uzunluk=(j - i) * ADIM)
            i = j + 1
        else:
            i += 1
    pencere = int(300 / ADIM)
    for i in range(0, len(q) - pencere, pencere // 2):
        rota_il, robot_il = sq[i + pencere] - sq[i], q[i + pencere] - q[i]
        k0, k1 = int(np.searchsorted(yol, q[i])), int(np.searchsorted(yol, q[i + pencere]))
        if rota_il - robot_il > 250:
            ekle("ROTA_ATLAMA", k0, k1, rota=rota_il, robot=robot_il)
        elif robot_il - rota_il > 250:
            ekle("FAZLA_YOL", k0, k1, rota=rota_il, robot=robot_il)
    for d in donusler:
        if d["tur"] == "TERS":
            ekle("TERS_DONUS", d["k0"], d["k1"], donus=d)
    for k, m in enumerate(mod):
        if m.startswith("DUR"):
            ekle(m, k, k)

    kavsaklar = []
    for e in el:
        if e["ad"] != "X":
            continue
        ks = [k for k in range(len(orn)) if abs(H["s"][k] - e["bas"]) < 80]   # ilk tur
        if not ks:
            kavsaklar.append({"el": e, "gecildi": False})
            continue
        a, b = max(0, ks[0] - 2), min(len(orn) - 1, ks[-1] + 2)
        kv = {"el": e, "gecildi": True, "t": t[ks[0]], "K": any(mod[k] == "K" for k in range(a, b + 1)),
              "donus": [(d["yon"], round(d["aci"])) for d in donusler if a <= d["k0"] <= b],
              "yon_degisimi": orn[b]["yaw"] - orn[a]["yaw"],
              "okuma": [orn[k]["s"] for k in range(a, b + 1) if all(orn[k]["m"]) and min(orn[k]["s"]) < 60][:4]}
        kv["dogru"] = not kv["donus"]
        kavsaklar.append(kv)
    olaylar.sort(key=lambda o: o["t0"])

    duzler = []
    kopuk_idx = np.where(H["kopuk"])[0]
    ilk_kopuk = int(kopuk_idx[0]) if len(kopuk_idx) else len(orn)
    for a, b in zip(el, el[1:] + el[:1]):
        bas_s, uz = a["bit"], (b["bas"] - a["bit"]) % L
        if uz < 250 or "GAP" in (a["ad"], b["ad"]):
            continue
        ks = [k for k in range(min(len(orn), ilk_kopuk)) if 60 < (H["s"][k] - bas_s) < uz - 60 and abs(H["yh"][k]) < 45]
        if len(ks) < 3:
            continue
        yaw = np.array([orn[k]["yaw"] for k in ks])
        yaw_d = yaw - np.median(yaw)
        ds = yol[ks[-1]] - yol[ks[0]]
        dt = (t[ks[-1]] - t[ks[0]]) / 1000
        lat = [v for v in (yanal_sensor(orn[k], geo) for k in ks) if v is not None]
        zik, son = 0, 0
        for v in lat:
            sg = 1 if v > 4 else (-1 if v < -4 else 0)
            if sg and son and sg != son:
                zik += 1
            if sg:
                son = sg
        isaret = np.sign(np.where(np.abs(yaw_d) > 1.0, yaw_d, 0))
        isaret = isaret[isaret != 0]
        salinim = int(np.sum(isaret[1:] != isaret[:-1])) if len(isaret) > 1 else 0
        duzeltme = sum(1 for k in ks if orn[k]["mod"] == "T" and orn[k]["cmd"][0] != orn[k]["cmd"][1])
        hizlar = [o["vel"][0] - o["vel"][1] for o in (orn[k] for k in ks) if o["vel"]]
        duzler.append({"bas": a, "bit": b, "uzunluk": uz, "t0": t[ks[0]], "hiz": ds / dt if dt > 0 else 0.0,
                       "yon_pp": float(np.ptp(yaw)), "yon_std": float(np.std(yaw_d)), "salinim_m": salinim / max(ds / 1000, 0.05),
                       "zikzak": zik, "duzeltme_orani": duzeltme / max(len(ks), 1),
                       "donus": sum(1 for d in donusler if ks[0] <= d["k0"] <= ks[-1]),
                       "teker_fark_std": float(np.std(hizlar)) if hizlar else None})

    tur_ms = None
    # DTW, robotun yon degisimini donusun ortasina hizaliyor: sensor dizisinin gercek konumundan ~130 mm geride kaliyor
    # (simulatorde gercek konuma karsi kalibre edildi, 20 Kas 2026: 528 ve 650/850 hizlarda +0.30 sn sapma)
    hedef = geo_ileri + L - DTW_GECIKME_MM
    for k in range(1, len(orn)):
        if H["s"][k] >= hedef:
            a_, b_ = H["s"][k - 1], H["s"][k]
            tur_ms = t[k - 1] + ((hedef - a_) / (b_ - a_) if b_ > a_ else 0) * (t[k] - t[k - 1])
            break
    gecis = {}
    for e in el:
        for k in range(len(orn)):
            if H["s"][k] >= e["bas"]:
                gecis[e["no"]] = float(t[k])
                break
    ani = sum(1 for a_, b_ in zip(orn, orn[1:]) if abs(a_["cmd"][0] - b_["cmd"][0]) >= 300 or abs(a_["cmd"][1] - b_["cmd"][1]) >= 300)
    return {"donusler": donusler, "olaylar": olaylar, "kavsaklar": kavsaklar, "duzler": duzler, "tur_ms": tur_ms,
            "gecis": gecis, "ani": ani, "sure_ms": float(t[-1] - t[0])}


def anlat(o, orn, H, R, geo):
    k0, k1 = o["k0"], o["k1"]
    t0 = orn[k0]["t"]
    gecerli = [k for k in range(k0, -1, -1) if not np.isnan(H["s"][k])]
    s = H["s"][gecerli[0]] if gecerli else 0.0
    onc, od, son, sd = eleman_isim(R, s)
    yer = "rota %.0f mm: onceki eleman %d %s (%.0f mm geride), sonraki %d %s (%.0f mm ileride)" % (
        s, onc["no"], onc["ad"], od, son["no"], son["ad"], sd)
    notlar = []
    if o.get("sinif"):
        notlar.append("ROBOT ROTADAN KOPTU: " + o["sinif"])
        notlar.append("kopus aninda robotun yonu rotadan %+.0f derece farkli" % o["yon_hatasi"])
        if o.get("s1") is not None:
            o1, od1, s1_, sd1 = eleman_isim(R, o["s1"])
            notlar.append("geri girdigi yer: rota %.0f mm, eleman %d %s'den %.0f mm sonra (robot arada %.0f mm yol gitti)" % (
                o["s1"] % R["L"], o1["no"], o1["ad"], od1, o["robot"]))
    if o["tip"] == "SAPMA":
        notlar.append("robotun yonu rotadan %.0f dereceye kadar saptI, %.0f mm boyunca" % (o["en_buyuk"], o["uzunluk"]))
    if o["tip"] in ("ROTA_ATLAMA", "FAZLA_YOL"):
        notlar.append("300 mm robot yolunda rota %.0f mm ilerledi (%s)" % (
            o["rota"], "robot bir bolumu kestirdi/atladi" if o["tip"] == "ROTA_ATLAMA" else "robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi"))
    d = o.get("donus")
    if d:
        e = d["el"]
        notlar.append("robot %s dondu (%+.0f derece, %.0f ms); burada beklenen %s" % (
            d["yon"], d["aci"], d["sure"], ("eleman %d %s (%+d derece)" % (e["no"], e["ad"], e["aci"])) if e else "eleman yok (duzluk)"))
        notlar.append("donusu tetikleyen okuma D/C/E/F = %s" % "/".join(str(v) for v in d["tetik"]))
    kv = o.get("kavsak")
    if kv:
        notlar.append("kavsak: K algisi %s, donusler %s, yon degisimi %+.0f derece; siyah iceren okumalar %s" % (
            "VAR" if kv["K"] else "YOK", kv["donus"] or "-", kv["yon_degisimi"], kv["okuma"] or "-"))
    onceki = range(max(0, k0 - 12), k0)
    lat = [(orn[k]["t"] - t0, yanal_sensor(orn[k], geo)) for k in onceki]
    lat = [(a, b) for a, b in lat if b]
    if lat:
        notlar.append("olaydan once cizgi: " + ", ".join("%+.0f ms robotun %s %.0f mm" % (a, "SOLUNDA" if b > 0 else "SAGINDA", abs(b)) for a, b in lat[-5:]))
    kok = A_DONUSLER.get(id(orn), [])
    for d2 in reversed([d2 for d2 in kok if o["t0"] - 3000 <= d2["t0"] <= o["t0"] and d2["el"] is not None and d2["el"]["ad"][0] in "RL"]):
        if abs(d2["aci"]) > abs(d2["el"]["aci"]) + 60:
            notlar.insert(0, "KOK SEBEP ADAYI: %.2f sn'de eleman %d %s'de robot %.0f yerine %.0f derece dondu (fazla donme)" % (
                d2["t0"] / 1000, d2["el"]["no"], d2["el"]["ad"], abs(d2["el"]["aci"]), abs(d2["aci"])))
            break
    kor = sum(1 for k in onceki if all(orn[k]["m"]) and min(orn[k]["s"]) >= 60)
    if kor >= 3:
        notlar.append("olaydan onceki %d ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)" % kor)
    if d and lat:
        son_lat = lat[-1][1]
        if (d["yon"] == "SOL" and son_lat < 0) or (d["yon"] == "SAG" and son_lat > 0):
            notlar.append("TESHIS: cizgi az once robotun %s tarafindaydi ama robot %s dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu" % (
                "SAG" if son_lat < 0 else "SOL", d["yon"]))
    tablo = []
    for k in range(max(0, k0 - 10), min(len(orn), k1 + 5)):
        x = orn[k]
        sv = ["%3d" % v if m else "  -" for v, m in zip(x["s"], x["m"])]
        ry = x["yaw"] - math.degrees(H["ofs"])
        if np.isnan(H["s"][k]):
            tablo.append("  %+6.0f ms %-8s D/C/E/F %s  komut %4d/%4d  yon %+6.0f  (ROTADAN KOPUK)" % (
                x["t"] - t0, x["mod"], " ".join(sv), x["cmd"][0], x["cmd"][1], ry))
            continue
        tablo.append("  %+6.0f ms %-8s D/C/E/F %s  komut %4d/%4d  yon %+6.0f rota %+6.0f hata %+4.0f  rota %5.0f mm" % (
            x["t"] - t0, x["mod"], " ".join(sv), x["cmd"][0], x["cmd"][1], ry, ry - H["yh"][k], H["yh"][k], H["s"][k]))
    return yer, notlar, tablo


# ------------------------------------------------------------------ cizim


def ciz(img, R, orn, H, P, A, cikti, ad, geo):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection

    renk = {"T": "#1f77b4", "K": "#9467bd", "SOL": "#2ca02c", "SAG": "#ff7f0e"}
    renkler, dm = [], "T"
    for o in orn:
        m = o["mod"]
        if m.endswith("_BAS"):
            dm = m[:3]
            renkler.append(renk[dm])
        elif m.endswith("_BIT"):
            renkler.append(renk[dm])
            dm = "T"
        else:
            renkler.append(renk.get(m, "#d62728") if dm == "T" else renk[dm])

    def zemin(ax, x0=0, x1=2000, y0=0, y1=2800):
        ax.imshow(img, cmap="gray", extent=(0, img.shape[1] * MM_PX, 0, img.shape[0] * MM_PX), vmin=0, vmax=255, alpha=0.5)
        ax.set_xlim(x0, x1)
        ax.set_ylim(y0, y1)
        ax.set_aspect("equal")

    seg = np.stack([np.column_stack([P["fx"][:-1], P["fy"][:-1]]), np.column_stack([P["fx"][1:], P["fy"][1:]])], axis=1)
    dosyalar = []
    fig, ax = plt.subplots(figsize=(9, 12.6))
    zemin(ax)
    ax.add_collection(LineCollection(seg, colors=renkler[1:], linewidths=1.5))
    for e in R["el"]:
        x, y, _ = rota_nokta(R, np.array([e["bas"]]))
        ax.text(x[0], y[0], str(e["no"]), fontsize=6, color="#444")
    for n, o in enumerate(A["kritik"], 1):
        k = o["k0"]
        ax.plot(P["fx"][k], P["fy"][k], "o", ms=13, mfc="none", mec="red", mew=2)
        ax.text(P["fx"][k] + 25, P["fy"][k] + 25, str(n), color="red", fontsize=12, weight="bold")
    ax.plot(P["fx"][0], P["fy"][0], "k^", ms=9)
    ax.set_title("%s: sensor dizisinin yolu (mavi takip, yesil sol, turuncu sag, mor kavsak), kirmizi = kritik olay" % ad, fontsize=8)
    p = cikti / ("%s_genel.png" % ad)
    fig.savefig(p, dpi=110, bbox_inches="tight")
    plt.close(fig)
    dosyalar.append(p)

    fig, ax = plt.subplots(figsize=(15, 4))
    ax.plot(H["q"] / 1000, np.degrees(H["ry_q"]), lw=1.2, label="robot (jiroskop)")
    ax.plot(H["q"] / 1000, np.degrees(H["rh_q"]), lw=1, label="rota (hizalanmis)")
    ax.plot(H["q"] / 1000, H["yh_q"], lw=0.8, color="gray", alpha=0.7, label="fark")
    for n, o in enumerate(A["kritik"], 1):
        ax.axvline(orn[o["k0"]]["yol"] / 1000, color="red", lw=0.8)
        ax.text(orn[o["k0"]]["yol"] / 1000, np.degrees(H["ry_q"]).max(), str(n), color="red")
    ax.set_xlabel("robot yolu (m)")
    ax.set_ylabel("yon (derece)")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    p = cikti / ("%s_yon.png" % ad)
    fig.savefig(p, dpi=100, bbox_inches="tight")
    plt.close(fig)
    dosyalar.append(p)

    lat = np.array([geo["dis"], geo["ic"], -geo["ic"], -geo["dis"]])
    for n, o in enumerate(A["kritik"], 1):
        k0, k1 = o["k0"], o["k1"]
        a, b = max(0, k0 - 20), min(len(orn), k1 + 12)
        cx, cy = P["fx"][k0], P["fy"][k0]
        fig, ax = plt.subplots(figsize=(8, 8))
        zemin(ax, cx - 350, cx + 350, cy - 350, cy + 350)
        ax.add_collection(LineCollection(seg[max(a - 1, 0):b - 1], colors=renkler[max(a, 1):b], linewidths=2.2))
        for k in range(a, b):
            c, s = math.cos(P["th"][k]), math.sin(P["th"][k])
            for j in range(4):
                if not orn[k]["m"][j]:
                    continue
                px = P["x"][k] + c * geo["ileri"] - s * lat[j]
                py = P["y"][k] + s * geo["ileri"] + c * lat[j]
                v = orn[k]["s"][j]
                ax.plot(px, py, "s", ms=5, color=str(min(1, max(0, (v - 10) / 90))), mec="red" if v < 50 else "#999", mew=0.8)
            if k in (k0, k1) or (k - a) % 4 == 0:
                ax.text(P["fx"][k] + 8, P["fy"][k] + 8, "%.2f" % (orn[k]["t"] / 1000), fontsize=7, color="#222", clip_on=True)
        ax.plot(P["fx"][k0], P["fy"][k0], "o", ms=15, mfc="none", mec="red", mew=2)
        ax.set_title("Olay %d: %s, %.2f-%.2f sn (kareler sensor okumasi, kirmizi kenar = siyah; konum yaklasik)" % (
            n, o["tip"], o["t0"] / 1000, o["t1"] / 1000), fontsize=9)
        p = cikti / ("%s_olay%d.png" % (ad, n))
        fig.savefig(p, dpi=100, bbox_inches="tight")
        plt.close(fig)
        dosyalar.append(p)
    return dosyalar


# ------------------------------------------------------------------ ozet karti (Kuzey icin)

ELEMAN_AD = {1: "üst kenar sonu köşesi", 2: "iç basamak", 3: "çapraz başlangıcı", 4: "çapraz sonu",
             5: "sağ üst yuvarlak köşe", 6: "kesikli bölüm", 7: "kesikli bölümün alt köşesi", 8: "S viraj 1",
             9: "S viraj 2", 10: "S viraj sonu", 11: "sağ alt yuvarlak köşe", 12: "sağ kare girişi",
             13: "sağ kare kavşağı (1. geçiş)", 14: "sağ kare 1. köşe", 15: "sağ kare 2. köşe", 16: "sağ kare 3. köşe",
             17: "sağ kare kavşağı (2. geçiş)", 18: "kare çıkışı", 19: "alt basamak", 20: "sol alt yuvarlak köşe",
             21: "sol alt yuvarlak köşe 2", 22: "yuvarlak kare girişi", 23: "yuvarlak kare kavşağı (1. geçiş)",
             24: "yuvarlak kare 1. köşe", 25: "yuvarlak kare 2. köşe", 26: "yuvarlak kare 3. köşe",
             27: "yuvarlak kare kavşağı (2. geçiş)", 28: "sol kenar köşesi", 29: "zikzak girişi", 30: "zikzak 1. köşe",
             31: "zikzak 2. köşe", 32: "zikzak 3. köşe", 33: "zikzak çıkışı", 34: "sol üst köşe (bitişten önce)"}
YON_AD = {"SAG": "sağa", "SOL": "sola"}


def yer_adi(R, s):
    onc, od, son, sd = eleman_isim(R, s)
    if sd <= 160:
        return ELEMAN_AD.get(son["no"], son["ad"])
    if od <= 200:
        return ELEMAN_AD.get(onc["no"], onc["ad"]) + " sonrası"
    return "%s ile %s arası" % (ELEMAN_AD.get(onc["no"], onc["ad"]), ELEMAN_AD.get(son["no"], son["ad"]))


def insan_metni(o, orn, H, R, geo, donusler=()):
    """Kritik olayi kod bilmeyen birinin anlayacagi bir iki cumleye cevirir."""
    gecerli = [k for k in range(o["k0"], -1, -1) if not np.isnan(H["s"][k])]
    s = H["s"][gecerli[0]] if gecerli else 0.0
    yer = yer_adi(R, s)
    cumle = []
    sinif = o.get("sinif") or ""
    if "TERS YONDE" in sinif:
        cumle.append("Robot rotadan çıktı ve yolu TERS yönde gitmeye başladı.")
    elif "GERI DONMEDI" in sinif:
        cumle.append("Robot rotadan çıktı ve bir daha geri dönemedi.")
    elif "ILERIYE" in sinif:
        cumle.append("Robot rotadan çıktı, bir bölümü kestirip ileride geri girdi.")
    elif "GERISINE" in sinif:
        cumle.append("Robot rotadan çıktı, geri dönüp bir bölümü tekrar gezdi.")
    elif "DOGRU yonde" in sinif:
        cumle.append("Robot ters gidişten çıkıp doğru yöne döndü.")
    elif "yakin bir yerden" in sinif:
        cumle.append("Robot çizgiden çıktı, %.0f cm sonra çizgiyi yeniden buldu." % (o.get("robot", 0) / 10))
    if o.get("yon_hatasi") is not None and sinif:
        yh = o["yon_hatasi"]
        cumle.append("O anda robot gitmesi gereken yönden %.0f° %s dönüktü." % (abs(yh), "sağa" if yh < 0 else "sola"))
    d = o.get("donus")
    if d and d.get("el") is not None and d["el"]["ad"][0] in "RL":
        beklenen = "sağa" if d["el"]["ad"][0] == "R" else "sola"
        if YON_AD[d["yon"]] != beklenen:
            cumle.append("Burada %s dönmesi gerekiyordu, %s döndü (%.0f°)." % (beklenen, YON_AD[d["yon"]], abs(d["aci"])))
    if o["tip"] == "DUR_YAY":
        cumle.append("Dönüşte 2 saniye çizgi bulamadı, kendini durdurdu.")
    elif o["tip"] == "DUR_KAYIP":
        cumle.append("Çizgiyi 3 saniye göremedi, kendini durdurdu.")
    tipler = set([o["tip"]] + o.get("ekler", []))
    if not cumle and "FAZLA_YOL" in tipler:
        cumle.append("Robot rotayı bıraktı: dönmesi gereken yerde dönmeyip rotanın dışında yol gitti.")
    elif not cumle and "ROTA_ATLAMA" in tipler:
        cumle.append("Rota eşlemesi bu noktada ileri sıçradı.")
    if not cumle:
        cumle.append("Robot rotayı takip etmedi.")
    # kok sebep: olaydan onceki 3 sn'de beklenenden 60 dereceden fazla sapan bir donus
    for d in reversed([d for d in donusler if o["t0"] - 3000 <= d["t0"] <= o["t0"] and d["el"] is not None
                       and d["el"]["ad"][0] in "RL"]):
        beklenen = abs(d["el"]["aci"])
        if abs(d["aci"]) > beklenen + 60:
            cumle.insert(0, "ASIL SORUN ÖNCESİNDE (%.1f. sn, %s): robot %.0f° yerine %.0f° döndü." % (
                d["t0"] / 1000, ELEMAN_AD.get(d["el"]["no"], d["el"]["ad"]), beklenen, abs(d["aci"])))
            break
    _, notlar, _ = anlat(o, orn, H, R, geo)
    if any(n.startswith("TESHIS") for n in notlar):
        cumle.append("Sebep: robot çizgiyi aştı, çizgi karşı taraftaki dış sensörün altına düştü.")
    elif any("4 sensor de beyaz" in n for n in notlar):
        cumle.append("Öncesinde robot çizgiyi görmeden (kör) gidiyordu.")
    return yer, " ".join(cumle)


def donus_tetikleri(orn, H, R, A):
    """İlk turdaki dış sensör dönüş başlangıçları. Yarım koşuda tüm başlangıçlar."""
    tamamlanan = {d["k0"]: d for d in A["donusler"]}
    son = A["tur_ms"] if A["tur_ms"] is not None else float("inf")
    tetikler = []
    for k, o in enumerate(orn):
        if o["t"] >= son:
            break
        if o["mod"] not in ("SOL_BAS", "SAG_BAS"):
            continue
        sol = o["mod"] == "SOL_BAS"
        dis = o["s"][0 if sol else 3]
        ic = o["s"][1 if sol else 2]
        donus = tamamlanan.get(k)
        eleman = donus["el"] if donus else None
        s = H["s"][k]
        if eleman:
            yer = ELEMAN_AD.get(eleman["no"], eleman["ad"])
        else:
            yer = yer_adi(R, s) if np.isfinite(s) else "Konum belirsiz"
        tetikler.append({"k": k, "t": o["t"], "yon": "Sol" if sol else "Sağ",
                         "dis": dis, "ic": ic, "keskin": ic < 50, "yer": yer})
    return tetikler


def donus_tetik_isaretleri(harita, P, tetikler):
    kullanilan = []
    for n, t in enumerate(tetikler, 1):
        k = t["k"]
        x, y = P["fx"][k], P["fy"][k]
        renk = "#a53e10" if t["keskin"] else "#1d4ed8"
        harita.plot(x, y, ".", color=renk, markersize=5)
        yakin = sum((x - px) ** 2 + (y - py) ** 2 < 145 ** 2 for px, py in kullanilan)
        kullanilan.append((x, y))
        dx = (8 + 4 * yakin) * (-1 if t["yon"] == "Sol" else 1)
        dy = 8 + 10 * (yakin % 3)
        harita.annotate(str(n), (x, y), xytext=(dx, dy), textcoords="offset points",
                        ha="center", va="center", fontsize=8.0, weight="bold", color=renk,
                        arrowprops={"arrowstyle": "-", "color": renk, "lw": 0.55},
                        bbox={"boxstyle": "round,pad=0.19", "fc": "white", "ec": renk, "lw": 0.65})


def donus_tetik_tablosu(fig, A, satir_alani):
    tetikler = A["tetikler"]
    yukseklik = fig.get_figheight()
    tablo = fig.add_axes([0.03, 0.3 / yukseklik, 0.94, satir_alani / yukseklik])
    tablo.axis("off")
    kapsam = "İlk tur" if A["tur_ms"] is not None else ("İlk tur (Hub)" if A.get("hub_tam_tur") else "Yarım kalan koşu")
    keskin_sayi = sum(t["keskin"] for t in tetikler)
    tablo.set_title(
        f"Dış sensör tetikleri · {kapsam} · {len(tetikler)} tetik · "
        f'{keskin_sayi} keskin komut · Pistte {A["beklenen_donus"]} dönüş',
        loc="left", fontsize=13, fontweight="bold", pad=22,
    )
    tablo.text(0, 1, "Mavi yay · Turuncu keskin (aynı taraftaki iç okuma < 50) · Konumlar yaklaşık.",
               transform=tablo.transAxes, va="bottom", fontsize=9, color="#374151")
    rows = [[n, f'{t["t"]/1000:.2f}', t["yon"], t["dis"], t["ic"],
             "Keskin" if t["keskin"] else "Yay", t["yer"]] for n, t in enumerate(tetikler, 1)]
    if rows:
        table = tablo.table(cellText=rows, colLabels=["No", "sn", "Yön", "Dış", "İç", "r2 türü", "Tahmini yer"],
                            colWidths=[0.07, 0.09, 0.09, 0.07, 0.07, 0.12, 0.49], cellLoc="left",
                            bbox=[0, 0, 1, 1])
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        for (r, c), cell in table.get_celld().items():
            cell.set_edgecolor("#e5e7eb")
            if r == 0:
                cell.set_facecolor("#e7eef8")
                cell.set_text_props(weight="bold")
            elif c in (0, 5) and tetikler[r - 1]["keskin"]:
                cell.set_text_props(color="#a53e10", weight="bold")
    else:
        tablo.text(0, 0.97, "Dönüş başlangıcı kaydedilmedi.", va="top", fontsize=12)


def kart(img, R, orn, H, P, A, cikti, ad):
    """Tek bakista kosu ozeti: solda saha ve yol, sagda tur suresi, sayilar ve hatalar."""
    import textwrap
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection

    t = np.array([o["t"] for o in orn])
    yol = np.array([o["yol"] for o in orn])
    sure = A["sure_ms"] / 1000
    donus_s = sum(d["sure"] for d in A["donusler"]) / 1000
    YESIL, KIRMIZI, GRI, KOYU = "#1b7f3b", "#c0392b", "#6b7280", "#111827"

    ozet_yukseklik = 9.2
    satir_alani = max(0.42, 0.22 * (len(A["tetikler"]) + 1))
    tablo_yukseklik = satir_alani + 1.0
    yukseklik = ozet_yukseklik + tablo_yukseklik
    ozet_alt = (tablo_yukseklik + 0.03 * ozet_yukseklik) / yukseklik
    ozet_oran = 0.94 * ozet_yukseklik / yukseklik
    fig = plt.figure(figsize=(15, yukseklik), facecolor="white")
    ax = fig.add_axes([0.025, ozet_alt, 0.37, ozet_oran])
    ax.imshow(img, cmap="gray", extent=(0, img.shape[1] * MM_PX, 0, img.shape[0] * MM_PX), vmin=0, vmax=255, alpha=0.35)
    seg = np.stack([np.column_stack([P["fx"][:-1], P["fy"][:-1]]), np.column_stack([P["fx"][1:], P["fy"][1:]])], axis=1)
    kopuk = H["kopuk"]
    renk = [KIRMIZI if kopuk[k + 1] else "#2563eb" for k in range(len(orn) - 1)]
    ax.add_collection(LineCollection(seg, colors=renk, linewidths=2.0))
    ax.plot(P["fx"][0], P["fy"][0], marker="^", color=KOYU, ms=11)
    ax.text(P["fx"][0] + 40, P["fy"][0] + 40, "başlangıç", fontsize=9, color=KOYU)
    donus_tetik_isaretleri(ax, P, A["tetikler"])
    for n, o in enumerate(A["kritik"], 1):
        k = o["k0"]
        x, y = P["fx"][k], P["fy"][k]
        ax.annotate(f"H{n}", (x, y), xytext=(-13, -13), textcoords="offset points",
                    ha="center", va="center", color=KIRMIZI, fontsize=9, weight="bold", zorder=5,
                    arrowprops={"arrowstyle": "-", "color": KIRMIZI, "lw": 0.75},
                    bbox={"boxstyle": "circle,pad=0.24", "fc": "white", "ec": KIRMIZI, "lw": 1.4})
    ax.set_xlim(0, 2000)
    ax.set_ylim(0, 2800)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(10, -60, "mavi: robotun yolu   kırmızı: rota kaybı   H: analiz olayı", fontsize=8.5, color=GRI)

    sag = fig.add_axes([0.43, ozet_alt, 0.56, ozet_oran])
    sag.axis("off")
    y = 0.97
    sag.text(0, y, "Koşu özeti", fontsize=22, weight="bold", color=KOYU, va="top")
    sag.text(0, y - 0.055, ad, fontsize=10, color=GRI, va="top")
    y -= 0.10
    if A["tur_ms"] is not None:
        ilk_tur_olay = sum(o["t0"] < A["tur_ms"] for o in A["kritik"])
        sonraki_olay = len(A["kritik"]) - ilk_tur_olay
        baslik = "İLK TUR %.2f sn" % (A["tur_ms"] / 1000)
        renk_b = "#b45309" if ilk_tur_olay else YESIL
        alt = "Analiz olayları  •  İlk tur %d  •  Tur sonrası %d" % (ilk_tur_olay, sonraki_olay)
    elif A.get("hub_tam_tur"):
        baslik = "İLK TUR ~%.2f sn (Hub)" % (A["bitis_aday_ms"] / 1000)
        renk_b = YESIL
        alt = "Hub BITIS_ADAY %.2f sn  •  DTW %.0f/%.0f mm (erken kaldırma)  •  0 olay" % (
            A["bitis_aday_ms"] / 1000, A["s_ilerleme"], A["rota_L"])
    else:
        baslik, renk_b = "TUR TAMAMLANMADI", KIRMIZI
        ilk = A["kritik"][0]["t0"] / 1000 if A["kritik"] else None
        alt = ("İlk hata %.1f. saniyede." % ilk) if ilk is not None else "Robot turu bitirmeden durdu."
    sag.add_patch(plt.Rectangle((0, y - 0.085), 0.98, 0.085, color=renk_b, alpha=0.12, transform=sag.transAxes))
    sag.text(0.02, y - 0.012, baslik, fontsize=26, weight="bold", color=renk_b, va="top")
    sag.text(0.02, y - 0.062, alt, fontsize=11.5, color=KOYU, va="top")
    y -= 0.12

    kv_duz = sum(1 for kv in A["kavsaklar"] if kv.get("gecildi") and kv.get("dogru"))
    kv_top = sum(1 for kv in A["kavsaklar"] if kv.get("gecildi"))
    duzler = sorted([d for d in A["duzler"] if d["yon_pp"] < 60], key=lambda d: -d["yon_pp"])
    sayilar = [
        ("Süre / yol", "%.1f sn, %.1f m (ortalama %.0f cm/sn)" % (sure, yol[-1] / 1000, yol[-1] / 10 / max(sure, 0.1))),
        ("Dönüşler", "%d dönüş, toplam %.1f sn (tüm sürenin %%%.0f)" % (len(A["donusler"]), donus_s, 100 * donus_s / max(sure, 0.1))),
        ("Dış sensör tetikleri", "%d tetik, tam rotada %d dönüş (haritada numaralı)" % (
            len(A["tetikler"]), A["beklenen_donus"])),
        ("Gaz-fren", "saniyede %.1f ani hız değişimi" % (A["ani"] / max(sure, 1))),
        ("Kavşaklar", "robot kavşaklara varmadı" if kv_top == 0 else (
            "%d kavşağın hepsini düz geçti" % kv_top if kv_duz == kv_top else
            ("%d kavşağın hepsinde sağ-sol zikzak yaptı" % kv_top if kv_duz == 0 else
             "%d kavşağın %d tanesinde sağ-sol zikzak yaptı" % (kv_top, kv_top - kv_duz)))),
    ]
    if duzler:
        d = duzler[0]
        sayilar.append(("En çok sallanan düzlük", "%s → %s (%.0f° sağ-sol)" % (
            ELEMAN_AD.get(d["bas"]["no"], d["bas"]["ad"]), ELEMAN_AD.get(d["bit"]["no"], d["bit"]["ad"]), d["yon_pp"])))
    for etiket, deger in sayilar:
        sag.text(0, y, etiket, fontsize=11, color=GRI, va="top")
        sag.text(0.30, y, deger, fontsize=11.5, color=KOYU, va="top")
        y -= 0.042

    y -= 0.02
    sag.text(0, y, "Analiz olayları" if A["kritik"] else "Kritik olay tespit edilmedi", fontsize=16, weight="bold", color=KIRMIZI if A["kritik"] else YESIL, va="top")
    y -= 0.05
    yazilan = 0
    for n, o in enumerate(A["kritik"][:5], 1):
        yer, metin = insan_metni(o, orn, H, R, A["geo"], A["donusler"])
        sag.text(0, y, f"H{n}", fontsize=10, weight="bold", color="white", va="top", ha="left",
                 bbox=dict(boxstyle="circle,pad=0.25", fc=KIRMIZI, ec="none"))
        sag.text(0.05, y, "%.1f. sn, %s" % (o["t0"] / 1000, yer), fontsize=11.5, weight="bold", color=KOYU, va="top")
        satirlar = textwrap.wrap(metin, 92)
        for i, sat in enumerate(satirlar):
            sag.text(0.05, y - 0.034 - i * 0.029, sat, fontsize=10.5, color=KOYU, va="top")
        y -= 0.045 + 0.029 * len(satirlar)
        yazilan = n
        if y < 0.16:
            break
    if len(A["kritik"]) > yazilan:
        sag.text(0.05, y, "... ve %d hata daha (haritada numaralı, ayrıntı raporda)" % (len(A["kritik"]) - yazilan), fontsize=10, color=GRI, va="top")
        y -= 0.04
    # zaman nerede gidiyor: ilk hatadan onceki en uzun donusler (hizlanmak icin bakilacak yerler)
    sinir_t = A["kritik"][0]["t0"] if A["kritik"] else float("inf")
    uzun = sorted([d for d in A["donusler"] if d["t0"] < sinir_t and d["el"] is not None], key=lambda d: -d["sure"])[:4]
    if uzun and y > 0.22:
        y -= 0.02
        sag.text(0, y, "Zaman nerede gidiyor: en uzun dönüşler", fontsize=14, weight="bold", color=KOYU, va="top")
        y -= 0.048
        for d in uzun:
            sag.text(0.02, y, "%.1f. sn, %s: %.0f° %s dönüş, %.2f sn sürdü" % (
                d["t0"] / 1000, ELEMAN_AD.get(d["el"]["no"], d["el"]["ad"]), abs(d["aci"]), YON_AD[d["yon"]], d["sure"] / 1000),
                fontsize=10.5, color=KOYU, va="top")
            y -= 0.034
    sag.text(0, 0.0, "Kaynak: %s. Sensör ölçüleri tahmini; konum çizimi yaklaşık." % (
        "her döngü kaydı" if A["kaynak"].startswith("YOGUN") else "seyrek canlı log (dönüş içleri yok)"), fontsize=8.5, color=GRI)
    donus_tetik_tablosu(fig, A, satir_alani)
    p = cikti / ("%s_kart.png" % ad)
    fig.savefig(p, dpi=100)
    plt.close(fig)
    return p


# ------------------------------------------------------------------ ana akis


def geometri(args, orn):
    beyaz = [v for o in orn for v, m in zip(o["s"], o["m"]) if m and v > 70]
    siyah = [v for o in orn for v, m in zip(o["s"], o["m"]) if m and 5 < v < 45]
    return {"ileri": args.ileri, "ic": args.ic, "dis": args.dis,
            "beyaz": float(np.median(beyaz)) if beyaz else 97.0, "siyah": float(np.median(siyah)) if siyah else 25.0}


def kosu_analiz(args, log, kosu_no, img, ref, olcu):
    kosular = kosulari_oku(log)
    if not kosular:
        raise SystemExit("logda KZK kosusu yok: %s" % log)
    kosu = kosular[kosu_no]
    if kosu["yogun"] and kosu["yogun"]["kayitlar"]:
        orn = ornekler_yogun(kosu["yogun"]["kayitlar"])
        kaynak = "YOGUN bellek kaydi (%d ornek, eksik parca %d)" % (len(orn), len(kosu["yogun"]["eksik"]))
    else:
        orn = ornekler_seyrek(kosu["satirlar"])
        kaynak = "seyrek KZK satirlari (%d satir; donus icleri yok)" % len(orn)
    orn = [o for o in orn if o["mod"] not in ("TUR", "BITTI")] or orn
    geo = geometri(args, orn)
    secim = []
    for yon in (["cw", "ccw"] if args.yon == "auto" else [args.yon]):
        R = rota(ref, olcu, yon, args.bas_mm)
        H = hizala(orn, R, geo["ileri"])
        secim.append((float(np.mean(np.abs(H["yh_q"][: int(2500 / ADIM)]))), yon, R, H))
    secim.sort(key=lambda v: v[0])
    _, yon, R, H = secim[0]
    P = konum(orn, H, R, geo["ileri"])
    A = olaylari_cikar(orn, H, R, geo)
    A["tetikler"] = donus_tetikleri(orn, H, R, A)
    A["beklenen_donus"] = sum(e["ad"][0] in "RL" for e in R["el"])
    A_DONUSLER[id(orn)] = A["donusler"]
    birlesik = []
    for o in (o for o in A["olaylar"] if o["tip"] in KRITIK):
        if birlesik and o["t0"] - birlesik[-1]["t1"] < 1500:
            b = birlesik[-1]
            b["k1"], b["t1"] = max(b["k1"], o["k1"]), max(b["t1"], o["t1"])
            b.setdefault("ekler", []).append(o["tip"])
            for anahtar in ("donus", "kavsak", "en_buyuk", "uzunluk", "rota", "robot", "sinif", "s0", "s1", "yon_hatasi"):
                if anahtar in o and anahtar not in b:
                    b[anahtar] = o[anahtar]
        else:
            birlesik.append(dict(o))
    A["kritik"] = birlesik[: args.max_olay]
    t0_log = orn[0]["t"] if orn else 0.0
    bitis_aday = next((float(t) - t0_log for t, m, _ in kosu["satirlar"] if m == "BITIS_ADAY"), None)
    s_ilerleme = float(np.nanmax(H["s"]) - H["s"][0]) if len(H["s"]) else 0.0
    hub_tam_tur = (A["tur_ms"] is None and bitis_aday is not None and not A["kritik"] and s_ilerleme >= R["L"] - 250.0)
    A.update({
        "kaynak": kaynak, "yon": yon, "geo": geo, "hiz_ortalama": float(np.nanmean(np.abs(H["yh_q"]))),
        "bitis_aday_ms": bitis_aday, "s_ilerleme": s_ilerleme, "rota_L": float(R["L"]), "hub_tam_tur": hub_tam_tur,
    })
    return orn, H, R, P, A


def dis_sensor_gorusleri(orn, H, R, donusler, tetik_esigi):
    """Dış sensörün art arda çizgi/kenar gördüğü okumaları tek olaya indir."""
    tamamlanan = {d["k0"]: d for d in donusler}
    olaylar = []
    for indeks, taraf in ((0, "SOL"), (3, "SAG")):
        def goruyor(o):
            return o["m"][indeks] and 8 <= o["s"][indeks] < 75

        for algilandi, grup in groupby(enumerate(orn), key=lambda item: goruyor(item[1])):
            if not algilandi:
                continue
            okumalar = list(grup)
            ilk = okumalar[0][1]
            dip_k, dip = min(okumalar, key=lambda item: item[1]["s"][indeks])
            esik_alti = dip["s"][indeks] < tetik_esigi
            tepkiler = []
            konum_k = dip_k
            eleman = None
            for k, o in okumalar:
                if o["mod"] != taraf + "_BAS":
                    continue
                konum_k = k
                donus = tamamlanan.get(k)
                tepki = f'{o["t"] / 1000:.2f} sn dönüş başladı (okuma {o["s"][indeks]})'
                if donus:
                    eleman = donus["el"]
                    tepki += f', {abs(donus["aci"]):.0f}° / {donus["sure"]:.0f} ms'
                    if eleman and eleman["ad"].endswith("S"):
                        tepki += ", keskin köşe"
                tepkiler.append(tepki)
            if not tepkiler:
                tepkiler.append("Kavşak" if any(o["mod"] == "K" for _, o in okumalar) else "Yeni dönüş yok")
            s = H["s"][konum_k]
            yer = yer_adi(R, s) if np.isfinite(s) else "Konum belirsiz"
            if eleman:
                yer = ELEMAN_AD.get(eleman["no"], eleman["ad"])
            olaylar.append((ilk["t"], okumalar[-1][1]["t"], taraf, dip["s"][indeks],
                            "altı" if esik_alti else "üstü veya eşit", yer, ", ".join(tepkiler)))
    return sorted(olaylar)


def rapor(args, orn, H, R, P, A, ad, cikti, img):
    geo = A["geo"]
    sat = []
    p = sat.append
    p("# Kosu analizi: %s" % ad)
    p("")
    p("Kaynak: %s. Yon: %s. Sure %.1f sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri %.0f mm, ic +-%.0f, dis +-%.0f. Beyaz %.0f, siyah %.0f." % (
        A["kaynak"], "saat yonu (CW)" if A["yon"] == "cw" else "saat yonu tersi (CCW)", A["sure_ms"] / 1000,
        geo["ileri"], geo["ic"], geo["dis"], geo["beyaz"], geo["siyah"]))
    p("Hizalama: robot ve rota yonu arasinda ortalama %.1f derece fark (koseler dahil), jiroskop kaymasi tur boyunca %+.0f derece (duzeltildi)." % (
        A["hiz_ortalama"], H.get("kayma_derece", 0.0)))
    if A["tur_ms"]:
        p("TUR SURESI: %.2f sn." % (A["tur_ms"] / 1000))
    elif A.get("hub_tam_tur"):
        p("TUR SURESI: ~%.2f sn (Hub BITIS_ADAY; DTW %.0f / %.0f mm, erken kaldirma)." % (
            A["bitis_aday_ms"] / 1000, A["s_ilerleme"], A["rota_L"]))
    else:
        p("TUR SURESI: TAMAMLANMADI (sensor dizisi rotada %.0f / %.0f mm ilerledi)." % (np.nanmax(H["s"]) - H["s"][0], R["L"]))
    p("Son durum: %s. Donus %d (kose %d, duzlukte duzeltme %d, kavsakta %d, ters taraf kipirtisi %d, TERS %d), donuslerde toplam %.1f sn. Ani teker komut degisimi %d (%.1f/sn)." % (
        orn[-1]["mod"], len(A["donusler"]), sum(d["tur"] == "kose" for d in A["donusler"]),
        sum(d["tur"] == "duzeltme" for d in A["donusler"]), sum(d["tur"] == "kavsakta" for d in A["donusler"]),
        sum(d["tur"] == "ters_kipirti" for d in A["donusler"]), sum(d["tur"] == "TERS" for d in A["donusler"]), sum(d["sure"] for d in A["donusler"]) / 1000,
        A["ani"], A["ani"] / max(A["sure_ms"] / 1000, 1)))
    p("")
    p("## Kritik olaylar")
    if not A["kritik"]:
        p("Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.")
    for n, o in enumerate(A["kritik"], 1):
        yer, notlar, tablo = anlat(o, orn, H, R, geo)
        p("")
        p("### %d. %s%s  (%.2f - %.2f sn)" % (n, o["tip"], (" + " + ", ".join(sorted(set(o["ekler"])))) if o.get("ekler") else "",
                                              o["t0"] / 1000, o["t1"] / 1000))
        p("Yer: " + yer)
        for nt in notlar:
            p("- " + nt)
        p("```")
        sat.extend(tablo)
        p("```")
    p("")
    p("## Kavsaklar")
    for kv in A["kavsaklar"]:
        e = kv["el"]
        if not kv["gecildi"]:
            p("- eleman %d X: robot (hizalamaya gore) buradan GECMEDI" % e["no"])
        else:
            p("- eleman %d X, %.1f sn: K algisi %s, donus %s, yon degisimi %+.0f -> %s" % (
                e["no"], kv["t"] / 1000, "VAR" if kv["K"] else "yok", kv["donus"] or "-", kv["yon_degisimi"],
                "duz gecti" if kv["dogru"] else "ZIKZAKLA gecti (%d donus)" % len(kv["donus"])))
    p("")
    p("## Duzlukler (titreme)")
    p("Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.")
    p("eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus")
    for d in A["duzler"]:
        p("%2d %-5s -> %2d %-5s | %4.0f | %4.0f | %4.1f / %4.1f | %4.1f | %d | %3.0f%% | %d" % (
            d["bas"]["no"], d["bas"]["ad"], d["bit"]["no"], d["bit"]["ad"], d["uzunluk"], d["hiz"], d["yon_pp"], d["yon_std"],
            d["salinim_m"], d["zikzak"], 100 * d["duzeltme_orani"], d["donus"]))
    p("")
    p("## Donusler")
    p("zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F")
    for d in A["donusler"]:
        e = d["el"]
        p("%6.2f | %s | %+4.0f | %4.0f | %s | %s | %s" % (
            d["t0"] / 1000, d["yon"], d["aci"], d["sure"], ("%d %s (%+.0f)" % (e["no"], e["ad"], d["el_mesafe"])) if e else "-",
            d["tur"], "/".join(str(v) for v in d["tetik"])))
    p("")
    p("## Numaralı dış sensör dönüşleri")
    p("%s: %d tetik, %d keskin komut. Tam rotada %d dönüş." % (
        "İlk tur" if A["tur_ms"] is not None else "Yarım kalan koşu",
        len(A["tetikler"]), sum(t["keskin"] for t in A["tetikler"]), A["beklenen_donus"]))
    p("")
    p("| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |")
    p("| ---: | ---: | --- | ---: | ---: | --- | --- |")
    for no, t in enumerate(A["tetikler"], 1):
        tur = "Keskin" if t["keskin"] else "Yay"
        p(f'| {no} | {t["t"]/1000:.2f} | {t["yon"]} | {t["dis"]} | {t["ic"]} | {tur} | {t["yer"]} |')
    p("")
    p("## Dış sensör algılamaları")
    p("Ardışık 8–74 arası okumalar tek olayda toplanır. "
      "Dönüş eşiği karşılaştırması: %d. Yer saha hizalamasından tahmin edilir." % args.dis_tetik_esigi)
    p("")
    p("| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |")
    p("| ---: | ---: | --- | ---: | --- | --- | --- |")
    for t0, t1, taraf, dusuk, esik, yer, tepki in dis_sensor_gorusleri(orn, H, R, A["donusler"], args.dis_tetik_esigi):
        p(f"| {t0 / 1000:.2f} | {t1 / 1000:.2f} | {'Sol' if taraf == 'SOL' else 'Sağ'} | {dusuk} | {esik} | {yer} | {tepki} |")
    p("")
    p("## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)")
    p(", ".join("%d %s %.1f" % (e["no"], e["ad"], A["gecis"][e["no"]] / 1000) for e in R["el"] if e["no"] in A["gecis"]))
    dosyalar = [kart(img, R, orn, H, P, A, cikti, ad)]
    dosyalar += ciz(img, R, orn, H, P, A, cikti, ad, geo)
    p("")
    p("Gorseller:")
    for d in dosyalar:
        p("- %s" % d)
    metin = "\n".join(sat)
    (cikti / ("%s_rapor.md" % ad)).write_text(metin + "\n", encoding="utf-8")
    ozet = {"tur_ms": A["tur_ms"], "sure_ms": A["sure_ms"], "gecis": A["gecis"], "donus": len(A["donusler"]), "ani": A["ani"],
            "kritik": [{"tip": o["tip"], "t0": o["t0"], "s": float(np.nan_to_num(H["s"][o["k0"]]))} for o in A["kritik"]],
            "duzler": [{"bas": d["bas"]["no"], "bit": d["bit"]["no"], "yon_pp": d["yon_pp"], "salinim_m": d["salinim_m"],
                        "zikzak": d["zikzak"], "hiz": d["hiz"]} for d in A["duzler"]]}
    (cikti / ("%s_ozet.json" % ad)).write_text(json.dumps(ozet, indent=1), encoding="utf-8")
    return metin


def donus_karsilastirma_gorseli(eski, yeni, ad1, ad2, cikti, etiket1=None, etiket2=None):
    """Her koşunun numaralarını koruyarak tetikleri tahmini pist yerine göre hizala."""
    import matplotlib.pyplot as plt

    dosya = cikti / f"karsilastirma_{ad1}__{ad2}_donusler.png"
    yerler = {}
    for kosu, analiz in enumerate((eski, yeni)):
        for no, tetik in enumerate(analiz["tetikler"], 1):
            yerler.setdefault(tetik["yer"], ([], []))[kosu].append((no, tetik))

    satirlar = []
    for yer, (sol, sag) in yerler.items():
        yer = fill(yer, width=42)
        yukseklik = max(len(sol), len(sag), len(yer.splitlines()))
        satirlar.append((yer, sol, sag, yukseklik))

    govde = max(1, sum(yukseklik for _, _, _, yukseklik in satirlar))
    boy = 2.0 + 0.29 * govde
    fig = plt.figure(figsize=(13.5, boy), facecolor="white")
    fig.text(0.035, 1 - 0.27 / boy, "Eski ve yeni koşunun dönüşleri", va="top",
             fontsize=23, weight="bold", color="#111827")
    ax = fig.add_axes([0.035, 0.54 / boy, 0.93, (boy - 1.26) / boy])
    ax.set(xlim=(0, 1), ylim=(govde, -1.35))
    ax.axis("off")
    ax.axhspan(-1.35, 0, color="#e7eef8")
    ax.text(0.015, -0.94, "Yaklaşık pist yeri", va="center", fontsize=11, weight="bold")
    for x, etiket, ad, analiz in ((0.33, "Önceki", etiket1 or ad1, eski), (0.665, "Yeni", etiket2 or ad2, yeni)):
        ms = analiz["tur_ms"]
        if ms is not None:
            sure = f"İlk tur {ms / 1000:.2f} sn"
        elif analiz.get("hub_tam_tur"):
            sure = f"İlk tur ~{analiz['bitis_aday_ms'] / 1000:.2f} sn (Hub)"
        else:
            sure = "Tur tamamlanmadı"
        ax.text(x, -1.01, f'{etiket}  •  {sure}  •  {len(analiz["tetikler"])} tetik',
                va="center", fontsize=11, weight="bold")
        ax.text(x, -0.43, ad, va="center", fontsize=8, color="#374151")

    y = 0
    for i, (yer, sol, sag, yukseklik) in enumerate(satirlar):
        if i % 2 == 1:
            ax.axhspan(y, y + yukseklik, color="#f3f6fa")
        ax.text(0.015, y + yukseklik / 2, yer, va="center", fontsize=10, color="#111827")
        for x, tetikler in ((0.33, sol), (0.665, sag)):
            if not tetikler:
                ax.text(x, y + 0.5, "·", va="center", fontsize=12, color="#64748b")
            for n, (no, t) in enumerate(tetikler):
                tur = "Keskin" if t["keskin"] else "Yay"
                renk = "#a53e10" if t["keskin"] else "#1d4ed8"
                ax.text(x, y + n + 0.5,
                        f'#{no:02d}  {t["t"] / 1000:5.2f} sn  {t["yon"]}  {tur}  {t["dis"]}/{t["ic"]}',
                        va="center", fontsize=10, color=renk)
        y += yukseklik
    if not satirlar:
        ax.text(0.015, 0.5, "İki koşuda da dönüş başlangıcı kaydedilmedi.", va="center", fontsize=10)
    fig.text(0.035, 0.27 / boy,
             "Son iki sayı dış/iç sensör okumasıdır. Nokta, o yerde eşleşen tetik kaydı olmadığını gösterir.",
             va="center", fontsize=9, color="#374151")
    fig.savefig(dosya, dpi=130)
    plt.close(fig)
    return dosya


def karsilastir(A1, A2, R, ad1, ad2):
    f = (lambda v: "%.2f" % (v / 1000) if v else "-")
    sat = ["# Karsilastirma: %s  vs  %s" % (ad1, ad2), "",
           "Tur: %s vs %s sn. Donus %d vs %d. Ani komut %d vs %d. Kritik olay %d vs %d." % (
               f(A1["tur_ms"]), f(A2["tur_ms"]), len(A1["donusler"]), len(A2["donusler"]), A1["ani"], A2["ani"],
               len(A1["kritik"]), len(A2["kritik"])), "",
           "eleman | %s | %s | toplam fark | bu bolumde (+ = ikinci yavas)" % (ad1, ad2)]
    onceki = 0.0
    for e in R["el"]:
        a, b = A1["gecis"].get(e["no"]), A2["gecis"].get(e["no"])
        if a is None or b is None:
            continue
        fark = (b - a) / 1000
        sat.append("%2d %-5s | %6.2f | %6.2f | %+5.2f | %+5.2f" % (e["no"], e["ad"], a / 1000, b / 1000, fark, fark - onceki))
        onceki = fark
    sat += ["", "Duzluk titremesi (yon tepe-tepe derece / salinim/m / zikzak):"]
    d2 = {(d["bas"]["no"], d["bit"]["no"]): d for d in A2["duzler"]}
    for d in A1["duzler"]:
        o = d2.get((d["bas"]["no"], d["bit"]["no"]))
        if o:
            sat.append("  %2d->%2d: %4.1f / %4.1f / %d  vs  %4.1f / %4.1f / %d" % (
                d["bas"]["no"], d["bit"]["no"], d["yon_pp"], d["salinim_m"], d["zikzak"], o["yon_pp"], o["salinim_m"], o["zikzak"]))
    return "\n".join(sat)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("log")
    ap.add_argument("--kosu", type=int, default=-1)
    ap.add_argument("--liste", action="store_true")
    ap.add_argument("--karsilastir")
    ap.add_argument("--kosu2", type=int, default=-1)
    ap.add_argument("--cikti", default=str(KOK / "docs" / "analiz"))
    ap.add_argument("--ad")
    ap.add_argument("--ileri", type=float, default=120.0)
    ap.add_argument("--ic", type=float, default=16.0)
    ap.add_argument("--dis", type=float, default=40.0)
    ap.add_argument("--yon", default="auto", choices=["auto", "cw", "ccw"])
    ap.add_argument("--bas-mm", type=float, default=None,
                    help="robotun basladigi rota noktasi (saha_olcu.json saat yonu mm); yoksa rota basi")
    ap.add_argument("--dis-tetik-esigi", type=int, default=35, help="dış sensör raporunda kullanılan dönüş eşiği")
    ap.add_argument("--max-olay", type=int, default=8)
    args = ap.parse_args()
    if args.liste:
        for i, k in enumerate(kosulari_oku(args.log)):
            s = k["satirlar"]
            print("%2d: %5.1f sn, %4d satir, son %s%s" % (i, (s[-1][0] - s[0][0]) / 1000, len(s), s[-1][1],
                                                          ", YOGUN %d kayit" % len(k["yogun"]["kayitlar"]) if k["yogun"] else ""))
        return
    img, ref, olcu = saha()
    cikti = Path(args.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    ad = args.ad or Path(args.log).stem + ("" if args.kosu == -1 else "_k%d" % args.kosu)
    orn, H, R, P, A = kosu_analiz(args, args.log, args.kosu, img, ref, olcu)
    print(rapor(args, orn, H, R, P, A, ad, cikti, img))
    if args.karsilastir:
        etiket1 = Path(args.log).stem + ("" if args.kosu == -1 else "_k%d" % args.kosu)
        ad2 = Path(args.karsilastir).stem + ("" if args.kosu2 == -1 else "_k%d" % args.kosu2)
        orn2, H2, R2, P2, A2 = kosu_analiz(args, args.karsilastir, args.kosu2, img, ref, olcu)
        rapor(args, orn2, H2, R2, P2, A2, ad2, cikti, img)
        gorsel = donus_karsilastirma_gorseli(A, A2, ad, ad2, cikti, etiket1=etiket1, etiket2=ad2)
        metin = karsilastir(A, A2, R, ad, ad2)
        metin += f"\n\n[Numaralı dönüş karşılaştırması]({gorsel.name})"
        (cikti / ("karsilastirma_%s__%s.md" % (ad, ad2))).write_text(metin + "\n", encoding="utf-8")
        print()
        print(metin)


if __name__ == "__main__":
    main()
