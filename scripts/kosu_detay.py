"""Kosu detay analizi: pil, hiz, donus, patinaj (KZD yogun kaydindan). Kazak analizini TAMAMLAR, yerine gecmez.

Kullanim:
  python3 scripts/kosu_detay.py LOG [LOG2 ...] [--mm-derece 0.7679] [--iz 143] [--ad ad1,ad2,...]
Birden fazla log verilirse yan yana tablo basar (ilk sutun genelde bugunku kosu, digerleri referans).

Olculenler (her kosu icin):
  pil_mv           : kosu basindaki pil (KZD BELLEK satiri)
  bitis_aday       : robotun kendi bitis tahmini (sn)
  duz_hiz          : duzlukte (T modu) enkoder hizi mm/s: medyan / %90 / en yuksek
  donus            : sayi, toplam sure, ortalama sure
  patinaj          : donuslerde ic teker geri kacma ornekleri (< -50 ve < -100 derece/sn), en kotu geri hiz
  tutunma          : jiroskop donusu / enkoder kinematik donusu (1.0 = kaymasiz; < 1 = teker kayiyor)
  cikis_tasmasi    : donus bittikten sonraki 150 ms'de ayni yone devam eden donme (derece): ortalama / en kotu
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kazak_analiz as ka


def pil_oku(yol):
    for satir in open(yol, encoding="utf-8", errors="replace"):
        p = satir.split()
        if len(p) >= 6 and p[0] == "KZD" and p[1] == "BELLEK" and "PIL_MV" in p:
            return int(p[p.index("PIL_MV") + 1])
        if "PIL_MV" in p:
            try:
                return int(p[p.index("PIL_MV") + 1])
            except (ValueError, IndexError):
                pass
    return None


def bitis_oku(yol):
    for satir in open(yol, encoding="utf-8", errors="replace"):
        p = satir.split()
        if len(p) > 2 and p[0] == "KZK" and p[2] == "BITIS_ADAY":
            return int(p[1]) / 1000.0
    return None


def yuzde(liste, q):
    if not liste:
        return float("nan")
    s = sorted(liste)
    k = min(len(s) - 1, max(0, int(round(q / 100.0 * (len(s) - 1)))))
    return s[k]


def analiz(yol, mm_derece, iz):
    kosular = ka.kosulari_oku(yol)
    yogun = [k for k in kosular if k.get("yogun")]
    if not yogun:
        return {"hata": "yogun kayit yok"}
    k = yogun[-1]
    kay = k["yogun"]
    orn = []
    t_ofs, onceki = 0, None
    for r in kay["kayitlar"]:
        t, mk, d, c, e, f, cl, cr, vl, vr, yaw, yl = r
        if onceki is not None and t + t_ofs < onceki - 30000:
            t_ofs += 65536
        tt = t + t_ofs
        onceki = tt
        # KZD'de teker hizi speed() // 10 olarak saklanir (aday_kuzeyking_hiz.py kaydet)
        orn.append((tt, ka.MOD_KOD.get(mk, "?"), vl * 10, vr * 10, yaw / 10.0, cl, cr))
    sonuc = {"pil_mv": pil_oku(yol), "bitis_aday": bitis_oku(yol), "ornek": len(orn),
             "eksik": len(kay["eksik"])}

    duz = [0.5 * (o[2] + o[3]) * mm_derece for o in orn if o[1] == "T" and o[5] > 0 and o[6] > 0]
    sonuc["duz_med"] = yuzde(duz, 50)
    sonuc["duz_p90"] = yuzde(duz, 90)
    sonuc["duz_max"] = max(duz) if duz else float("nan")

    # donus parcalari
    parcalar, cur = [], None
    for i, o in enumerate(orn):
        if o[1] in ("SOL", "SAG"):
            if cur is None or cur["mod"] != o[1]:
                cur = {"mod": o[1], "i0": i, "i1": i}
                parcalar.append(cur)
            else:
                cur["i1"] = i
        else:
            cur = None
    geri50 = geri100 = 0
    en_kotu = 0.0
    tut_gyro = tut_enc = 0.0
    tasma = []
    sureler = []
    for p in parcalar:
        sol = p["mod"] == "SOL"
        i0, i1 = p["i0"], p["i1"]
        sureler.append((orn[i1][0] - orn[i0][0]) / 1000.0)
        for j in range(i0, i1 + 1):
            v_ic = orn[j][2] if sol else orn[j][3]
            if v_ic < -50:
                geri50 += 1
            if v_ic < -100:
                geri100 += 1
            en_kotu = min(en_kotu, v_ic)
        # tutunma: jiroskop donusu / enkoder kinematik donusu
        enc = 0.0
        for j in range(i0 + 1, i1 + 1):
            dt = (orn[j][0] - orn[j - 1][0]) / 1000.0
            vl, vr = orn[j][2], orn[j][3]
            enc += (vr - vl) * mm_derece / iz * dt * 57.29578
        gy = orn[i1][4] - orn[i0][4]
        if abs(enc) > 20.0:
            tut_gyro += abs(gy)
            tut_enc += abs(enc)
        # cikis tasmasi: donus bittikten sonraki 150 ms'de ayni yone ek donme
        y_bit = orn[i1][4]
        y_ek = 0.0
        for j in range(i1 + 1, len(orn)):
            if orn[j][0] - orn[i1][0] > 150:
                break
            d = orn[j][4] - y_bit
            d = d if sol else -d
            y_ek = max(y_ek, d)
        if abs(gy) >= 30.0:
            tasma.append(y_ek)
    sonuc.update({
        "donus_sayi": len(parcalar), "donus_toplam": sum(sureler),
        "donus_ort_ms": 1000.0 * sum(sureler) / len(sureler) if sureler else float("nan"),
        "geri50": geri50, "geri100": geri100, "en_kotu_geri": en_kotu,
        "tutunma": tut_gyro / tut_enc if tut_enc > 0 else float("nan"),
        "tasma_ort": sum(tasma) / len(tasma) if tasma else float("nan"),
        "tasma_max": max(tasma) if tasma else float("nan"),
        "kose_sayi": len(tasma),
    })
    return sonuc


SATIRLAR = [
    ("Pil (mV)", "pil_mv", "{:.0f}"),
    ("Robot bitis tahmini (sn)", "bitis_aday", "{:.2f}"),
    ("KZD ornek / eksik", None, None),
    ("Duzluk hizi medyan (mm/s)", "duz_med", "{:.0f}"),
    ("Duzluk hizi %90 (mm/s)", "duz_p90", "{:.0f}"),
    ("Duzluk hizi en yuksek (mm/s)", "duz_max", "{:.0f}"),
    ("Donus sayisi", "donus_sayi", "{:d}"),
    ("Donuslerde toplam sure (sn)", "donus_toplam", "{:.2f}"),
    ("Donus ortalama (ms)", "donus_ort_ms", "{:.0f}"),
    ("Ic teker geri < -50 (ornek)", "geri50", "{:d}"),
    ("Ic teker geri < -100 (ornek)", "geri100", "{:d}"),
    ("En kotu ic teker geri (der/sn)", "en_kotu_geri", "{:.0f}"),
    ("Tutunma (jiro/enkoder, 1=kaymasiz)", "tutunma", "{:.2f}"),
    ("Cikis tasmasi ort (der)", "tasma_ort", "{:.1f}"),
    ("Cikis tasmasi en kotu (der)", "tasma_max", "{:.1f}"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("loglar", nargs="+")
    ap.add_argument("--mm-derece", type=float, default=3.14159265 * 88.0 / 360.0)
    ap.add_argument("--iz", type=float, default=143.0)
    ap.add_argument("--ad", default="")
    a = ap.parse_args()
    adlar = a.ad.split(",") if a.ad else [os.path.basename(l).replace(".txt", "")[-24:] for l in a.loglar]
    sonuclar = [analiz(l, a.mm_derece, a.iz) for l in a.loglar]
    print("| Olcum | " + " | ".join(adlar) + " |")
    print("|---|" + "---|" * len(adlar))
    for ad, anahtar, fmt in SATIRLAR:
        hucre = []
        for s in sonuclar:
            if "hata" in s:
                hucre.append(s["hata"])
            elif anahtar is None:
                hucre.append("%d / %d" % (s["ornek"], s["eksik"]))
            else:
                v = s.get(anahtar)
                try:
                    hucre.append(fmt.format(v) if v is not None else "-")
                except (ValueError, TypeError):
                    hucre.append(str(v))
        print("| " + ad + " | " + " | ".join(hucre) + " |")


if __name__ == "__main__":
    main()
