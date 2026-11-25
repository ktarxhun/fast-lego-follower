"""Fibonacci klasik saha rotasi (docs/saha-fibonacci-klasik.pdf).

Isimlendirme: <yon><aci><tip>
  yon: R sag, L sol
  aci: 45 / 60 / 90. Saha PDF vektorunden olculdu: zikzak giris/cikis tam 45, zikzak ic koseler
       tam 90, ustteki capraz 59 derece (60 olarak adlandirildi). Zikzak kolu 400 mm.
       Olcek: PDF sayfasi 2000 x 2800 mm ve gercek olcek (1 pt = 0.3528 mm); kanit: cizgi kalinligi
       render'da 19.8-20.5 mm (sartname 2 cm). Eski sartname (docs/LEGO_Line_Following_Rules_EN_eski-2026-01.pdf) Sekil 1 bu sahanin aynisi, 200x280 cm.
       Kesikli bolum: cizgi ~103 mm, bosluk ~56 mm, 3 bosluk (2 ara parca; PDF vektoru ve sanal izleyiciyle dogrulandi).
       Gecerli sartname: docs/LEGO_Line_Following_Rules_EN_eski-2026-01.pdf.
  tip: S keskin kose (sharp), C yumusak viraj (curve)
  X  : + kavsak (duz gecilir)
  GAP: kesikli bolum (duz hat, 3 bosluk)

ROTA_CW: baslangic sol ust kose, robot saga (dogu) bakiyor, saat yonu.
Her eleman: (isim, aciklama). Sira Kuzey'in 8 Eki 2026 saha gozlemiyle dogrulandi.
"""

ROTA_CW = [
    ("R90S", "ust kenar sonu, asagi"),
    ("L90S", "ic basamak, saga"),
    ("L60S", "capraz yukari baslangici (59 derece)"),
    ("R60S", "capraz sonu, saga (59 derece)"),
    ("R90C", "sag ust yuvarlak kose"),
    ("GAP", "kesikli bolum (sag dikey)"),
    ("R90C", "kesikli sonrasi, sola"),
    ("L90C", "S viraj 1"),
    ("L90C", "S viraj 2"),
    ("R90C", "S viraj sonu, asagi"),
    ("R90C", "sag alt yuvarlak kose"),
    ("R90S", "alt kenar, yukari (sag kare girisi)"),
    ("X", "sag kare kavsagi (1. gecis)"),
    ("R90S", "sag kare 1"),
    ("R90S", "sag kare 2"),
    ("R90S", "sag kare 3"),
    ("X", "sag kare kavsagi (2. gecis)"),
    ("L90S", "kare cikisi, asagi"),
    ("R90S", "alt basamak, sola"),
    ("R90C", "sol alt yuvarlak kose"),
    ("R90C", "sol alt yuvarlak 2"),
    ("L90C", "yuvarlak kareye giris"),
    ("X", "yuvarlak kare kavsagi (1. gecis)"),
    ("R90C", "yuvarlak kare 1"),
    ("R90C", "yuvarlak kare 2"),
    ("R90C", "yuvarlak kare 3"),
    ("X", "yuvarlak kare kavsagi (2. gecis)"),
    ("R90S", "sol kenar, yukari"),
    ("R45S", "zikzak girisi"),
    ("L90S", "zikzak 1"),
    ("R90S", "zikzak 2"),
    ("L90S", "zikzak 3"),
    ("R45S", "zikzak cikisi"),
    ("R90S", "sol ust kose, saga (baslangic)"),
]


def _ters_yon(isim):
    if isim[0] == "R":
        return "L" + isim[1:]
    if isim[0] == "L":
        return "R" + isim[1:]
    return isim


def rota(baslangic=0, yon="cw"):
    """Baslangic indeksinden itibaren bir turluk rota. yon='ccw' ise ters yonde."""
    r = list(ROTA_CW)
    if yon == "ccw":
        r = [(_ters_yon(i), a) for i, a in reversed(r)]
    n = len(r)
    return [r[(baslangic + k) % n] for k in range(n)]
