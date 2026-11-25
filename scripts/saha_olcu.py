#!/usr/bin/env python3
"""Saha olculeri: saha PDF'ini 2 mm/piksel goruntuye cevirir, uzerinde sanal bir cizgi izleyici
surer (kavsakta duz, boslukta duz devam) ve rota elemanlarinin konumunu ve aralarindaki mesafeyi
milimetre olarak cikarir. Cikti: scripts/saha_olcu.json + ekrana tablo.

PDF gercek olcekte: 2000 x 2800 mm (eski sartname Sekil 1, 200x280 cm).
Koordinatlar: x saga, y yukari (mm), sol alt kose (0, 0).
"""
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from saha import ROTA_CW  # noqa: E402

KOK = Path(__file__).resolve().parent.parent
PDF = KOK / "docs" / "saha-fibonacci-klasik.pdf"
CIKTI = Path(__file__).resolve().parent / "saha_olcu.json"
MM_PX = 2.0
W_MM, H_MM = 2000, 2800
BAS = (300.0, 2600.0)   # sol ust koseden 9 cm saga, ust kenar merkez cizgisi
BAS_YON = 0.0           # doguya
ADIM = 4.0
BAKIS = 26.0
BOSLUK_MAX = 90.0


def goruntu():
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "s"
        subprocess.run(["pdftoppm", "-gray", "-scale-to-x", str(int(W_MM / MM_PX)), "-scale-to-y",
                        str(int(H_MM / MM_PX)), "-singlefile", str(PDF), str(out)], check=True)
        raw = (out.with_suffix(".pgm")).read_bytes()
    # P5 basligi
    parcalar = raw.split(b"\n", 3)
    w, h = map(int, parcalar[1].split())
    return np.frombuffer(parcalar[3], dtype=np.uint8).reshape(h, w)


def koyu(img, x, y):
    px, py = int(round(x / MM_PX)), int(round((H_MM - y) / MM_PX))
    if 0 <= py < img.shape[0] and 0 <= px < img.shape[1]:
        return img[py, px] < 128
    return False


def izle(img):
    x, y = BAS
    h = BAS_YON
    yol = [(x, y, h, "T")]
    bosluk = 0.0
    toplam = 0.0
    while toplam < 20000:
        # bakis yayinda koyu yonler (derece, sol +)
        koyular = [d for d in range(-120, 121, 2)
                   if koyu(img, x + BAKIS * math.cos(h + math.radians(d)), y + BAKIS * math.sin(h + math.radians(d)))]
        mod = "T"
        if koyular:
            # 0'a en yakin koyu bandin merkezi (kavsakta duz bant secilir)
            bantlar, b = [], [koyular[0]]
            for d in koyular[1:]:
                if d - b[-1] <= 4:
                    b.append(d)
                else:
                    bantlar.append(b)
                    b = [d]
            bantlar.append(b)
            bant = min(bantlar, key=lambda bb: min(abs(v) for v in bb))
            hedef = (bant[0] + bant[-1]) / 2
            if len(bantlar) > 1:
                mod = "K"
            h += math.radians(hedef) * 0.35
            bosluk = 0.0
        else:
            bosluk += ADIM
            mod = "G"
            if bosluk > BOSLUK_MAX:
                raise RuntimeError(f"cizgi kayboldu: ({x:.0f}, {y:.0f})")
        x += ADIM * math.cos(h)
        y += ADIM * math.sin(h)
        toplam += ADIM
        yol.append((x, y, h, mod))
        if toplam > 5000 and math.dist((x, y), BAS) < 15 and abs(math.remainder(h - BAS_YON, 2 * math.pi)) < 0.5:
            break
    return yol


def donusler(yol):
    """Yumusatilmis yondeki toplam degisimden donus elemanlari: [(bas_i, bit_i, aci)]."""
    h = np.unwrap([p[2] for p in yol])
    k = 3
    hs = np.convolve(h, np.ones(2 * k + 1) / (2 * k + 1), mode="same")
    dh = np.degrees(np.diff(hs))
    gruplar, akim = [], None
    for i, d in enumerate(dh):
        if abs(d) > 0.6:
            if akim and (d > 0) == (akim[2] > 0) and i - akim[1] <= 4:
                akim[1], akim[2] = i, akim[2] + d
            else:
                if akim:
                    gruplar.append(akim)
                akim = [i, i, d]
    if akim:
        gruplar.append(akim)
    return [g for g in gruplar if abs(g[2]) >= 35]


def main():
    img = goruntu()
    yol = izle(img)
    toplam = (len(yol) - 1) * ADIM
    don = donusler(yol)
    beklenen = [(i, ad) for i, (ad, _) in enumerate(ROTA_CW) if ad[0] in "RL"]
    print(f"sanal tur: {toplam / 1000:.2f} m, olculen donus: {len(don)}, rotadaki donus: {len(beklenen)}")

    # Kavsak ve bosluk bolgeleri
    def bolgeler(mod):
        out, bas = [], None
        for i, p in enumerate(yol):
            if p[3] == mod and bas is None:
                bas = i
            elif p[3] != mod and bas is not None:
                out.append((bas, i - 1))
                bas = None
        return out
    kavsak = [b for b in bolgeler("K")]
    bosluk = bolgeler("G")

    tablo = []
    don_i = 0
    onceki_mm = 0.0
    kav_i = 0
    for ri, (ad, yer) in enumerate(ROTA_CW):
        if ad[0] in "RL":
            if don_i >= len(don):
                break
            b, e, a = don[don_i]
            don_i += 1
            bas_mm, bit_mm = b * ADIM, e * ADIM
            tablo.append({"no": ri + 1, "ad": ad, "aci": int(round(a)), "bas_mm": round(bas_mm), "bit_mm": round(bit_mm),
                          "oncesi_mm": round(bas_mm - onceki_mm),
                          "yon_ok": bool((ad[0] == "L") == (a > 0))})
            onceki_mm = bit_mm
        elif ad == "GAP":
            if bosluk:
                b0, e0 = bosluk[0][0] * ADIM, bosluk[-1][1] * ADIM
                tablo.append({"no": ri + 1, "ad": ad, "bas_mm": round(b0), "bit_mm": round(e0),
                              "oncesi_mm": round(b0 - onceki_mm), "bosluklar": len(bosluk),
                              "bosluk_mm": [round((e - b + 1) * ADIM) for b, e in bosluk]})
        elif ad == "X":
            # rota konumuna gore siradaki kavsak bolgesi
            while kav_i < len(kavsak) and kavsak[kav_i][0] * ADIM < onceki_mm:
                kav_i += 1
            if kav_i < len(kavsak):
                m = (kavsak[kav_i][0] + kavsak[kav_i][1]) / 2 * ADIM
                tablo.append({"no": ri + 1, "ad": ad, "bas_mm": round(m), "bit_mm": round(m),
                              "oncesi_mm": round(m - onceki_mm)})
                kav_i += 1

    print(f"{'no':>3} {'ad':5} {'aci':>5} {'konum(mm)':>10} {'oncesi duz(mm)':>14}")
    for r in tablo:
        ek = ""
        if r["ad"] == "GAP":
            ek = f"  bosluk sayisi {r['bosluklar']}, boslukta duz giden mm {r['bosluk_mm']}"
        elif "yon_ok" in r and not r["yon_ok"]:
            ek = "  YON UYUSMUYOR"
        print(f"{r['no']:>3} {r['ad']:5} {r.get('aci', ''):>5} {r['bas_mm']:>10} {r['oncesi_mm']:>14}{ek}")
    CIKTI.write_text(json.dumps({"tur_mm": round(toplam), "elemanlar": tablo}, indent=1, ensure_ascii=False))
    print(f"yazildi: {CIKTI}")


if __name__ == "__main__":
    main()
