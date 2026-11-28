# Kosu analizi: 2026-11-27-pyb3-v52-kosu1

Kaynak: YOGUN bellek kaydi (838 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 9.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 5.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1673 / 14096 mm ilerledi).
Son durum: DUR. Donus 14 (kose 9, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 5, TERS 0), donuslerde toplam 1.9 sn. Ani teker komut degisimi 17 (1.8/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (3.07 - 5.53 sn)
Yer: rota 1128 mm: onceki eleman 10 L90C (0 mm geride), sonraki 9 R90C (432 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -126 ms robotun SAGINDA 35 mm, -114 ms robotun SAGINDA 36 mm, -103 ms robotun SAGINDA 36 mm, -92 ms robotun SAGINDA 34 mm, -82 ms robotun SAGINDA 27 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -103 ms SAG      D/C/E/F 100  98  98   5  komut  519/  35  yon   +112 rota    +89 hata  +23  rota  1128 mm
     -92 ms SAG      D/C/E/F  99  96  96  41  komut  519/  35  yon   +113 rota    +89 hata  +24  rota  1128 mm
     -82 ms SAG      D/C/E/F  99  95  96  81  komut  519/  35  yon   +114 rota    +89 hata  +25  rota  1128 mm
     -71 ms SAG      D/C/E/F  99  96  97  97  komut  519/  35  yon   +114 rota    +89 hata  +25  rota  1128 mm
     -61 ms SAG      D/C/E/F  99  96  97  98  komut  519/  35  yon   +114 rota    +89 hata  +25  rota  1128 mm
     -51 ms SAG      D/C/E/F  98  94  96  97  komut  519/  35  yon   +114 rota    +89 hata  +25  rota  1128 mm
     -41 ms SAG      D/C/E/F  97  93  95  97  komut  519/  35  yon   +114 rota    +89 hata  +25  rota  1128 mm
     -31 ms SAG      D/C/E/F  97  94  95  97  komut  519/  35  yon   +113 rota    +90 hata  +23  rota  1128 mm
     -20 ms SAG      D/C/E/F  97  94  96  98  komut  519/  35  yon   +112 rota    +89 hata  +22  rota  1128 mm
     -10 ms SAG      D/C/E/F  96  93  95  93  komut  519/  35  yon   +110 rota    +89 hata  +21  rota  1128 mm
      +0 ms SAG      D/C/E/F  95  94  95  45  komut  519/  35  yon   +108 rota    +89 hata  +19  rota  1128 mm
     +10 ms SAG      D/C/E/F  96  95  96   1  komut  519/  35  yon   +106 rota    +89 hata  +17  rota  1128 mm
     +20 ms SAG      D/C/E/F  96  95  96   0  komut  519/  35  yon   +104 rota    +88 hata  +16  rota  1128 mm
     +30 ms SAG      D/C/E/F  96  94  98   0  komut  519/  35  yon   +102 rota    +89 hata  +13  rota  1128 mm
     +41 ms SAG      D/C/E/F  96  97  98  31  komut  519/  35  yon   +100 rota    +89 hata  +11  rota  1128 mm
     +51 ms SAG      D/C/E/F  96  97  99  95  komut  519/  35  yon    +98 rota    +89 hata   +9  rota  1128 mm
     +61 ms SAG      D/C/E/F  97  97  82  99  komut  519/  35  yon    +96 rota    +88 hata   +8  rota  1128 mm
     +69 ms SAG      D/C/E/F  97  98  12  99  komut  519/  35  yon    +94 rota    +89 hata   +5  rota  1128 mm
     +81 ms SAG_BIT  D/C/E/F  97  98   0  99  komut  454/ 305  yon    +92 rota    +89 hata   +3  rota  1128 mm
     +94 ms T        D/C/E/F  94  98   0  98  komut  454/ 472  yon    +89 rota    +88 hata   +1  rota  1128 mm
    +108 ms T        D/C/E/F  92  98  98  98  komut  379/ 579  yon    +86 rota    +89 hata   -3  rota  1128 mm
    +120 ms T        D/C/E/F  98  99  99  98  komut  401/ 601  yon    +83 rota    +89 hata   -5  rota  1128 mm
    +132 ms T        D/C/E/F  99  27  98  98  komut  221/ 781  yon    +81 rota    +89 hata   -8  rota  1128 mm
    +145 ms T        D/C/E/F  99   0  98  98  komut  192/ 734  yon    +78 rota    +89 hata  -11  rota  1128 mm
    +157 ms T        D/C/E/F  99   0  97  98  komut  192/ 734  yon    +76 rota    +89 hata  -12  rota  1128 mm
    +169 ms T        D/C/E/F 100  93  96  98  komut  323/ 616  yon    +74 rota    +89 hata  -14  rota  1128 mm
    +181 ms T        D/C/E/F 100  97  96  98  komut  424/ 577  yon    +73 rota    +89 hata  -16  rota  1128 mm
    +194 ms T        D/C/E/F  71  97  97  98  komut  351/ 605  yon    +72 rota    +89 hata  -17  rota  1128 mm
    +207 ms T        D/C/E/F   7  97  97  98  komut   81/ 875  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +216 ms SOL_BAS  D/C/E/F   0  98  96  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +227 ms SOL      D/C/E/F   0  98  97  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +237 ms SOL      D/C/E/F   0  99  97  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +247 ms SOL      D/C/E/F   0  99  98  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +258 ms SOL      D/C/E/F   0  99  99  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +268 ms SOL      D/C/E/F   0  99  99  99  komut   35/ 519  yon    +72 rota    +89 hata  -17  rota  1128 mm
    +278 ms SOL      D/C/E/F   0  99  99  99  komut   35/ 519  yon    +73 rota    +89 hata  -16  rota  1128 mm
    +288 ms SOL      D/C/E/F   0  99  99  99  komut   35/ 519  yon    +73 rota    +89 hata  -15  rota  1128 mm
    +298 ms SOL      D/C/E/F   0  99  99  99  komut   35/ 519  yon    +74 rota    +89 hata  -14  rota  1128 mm
    +309 ms SOL      D/C/E/F   0  99  99  99  komut   35/ 519  yon    +76 rota    +89 hata  -13  rota  1128 mm
    +319 ms SOL      D/C/E/F   3  99 100  99  komut   35/ 519  yon    +77 rota    +89 hata  -12  rota  1128 mm
    +329 ms SOL      D/C/E/F  39  98 100  99  komut   35/ 519  yon    +79 rota    +89 hata  -10  rota  1128 mm
    +339 ms SOL      D/C/E/F  93  98  99  99  komut   35/ 519  yon    +81 rota    +89 hata   -8  rota  1128 mm
    +350 ms SOL      D/C/E/F 100  98  99  99  komut   35/ 519  yon    +83 rota    +89 hata   -5  rota  1128 mm
    +361 ms SOL      D/C/E/F  99  46  98  99  komut   35/ 519  yon    +85 rota    +89 hata   -4  rota  1128 mm
    +365 ms SOL      D/C/E/F  99   1  98  99  komut   35/ 519  yon    +86 rota    +89 hata   -3  rota  1128 mm
    +377 ms SOL_BIT  D/C/E/F  99   0  98  99  komut  305/ 454  yon    +89 rota    +89 hata   -0  rota  1128 mm
    +389 ms T        D/C/E/F  99  23  99  99  komut  472/ 454  yon    +92 rota    +89 hata   +3  rota  1128 mm
    +401 ms T        D/C/E/F  97  98  99  99  komut  583/ 383  yon    +95 rota    +91 hata   +4  rota  1128 mm
    +412 ms T        D/C/E/F  97  96  94  99  komut  601/ 401  yon    +97 rota    +90 hata   +6  rota  1128 mm
    +424 ms T        D/C/E/F  98  96  19  99  komut  781/ 221  yon    +99 rota    +89 hata  +10  rota  1128 mm
    +437 ms T        D/C/E/F  98  97   0  99  komut  734/ 192  yon   +102 rota    +89 hata  +13  rota  1128 mm
    +447 ms T        D/C/E/F  97  97   0  99  komut  734/ 192  yon   +104 rota    +89 hata  +15  rota  1128 mm
    +467 ms T        D/C/E/F  97  97  55 100  komut  644/ 282  yon   +105 rota    +89 hata  +15  rota  1128 mm
    +479 ms T        D/C/E/F  97  98  99  58  komut  721/ 192  yon   +108 rota    +89 hata  +18  rota  1128 mm
    +492 ms T        D/C/E/F  98  99 100  31  komut  897/   6  yon   +109 rota    +89 hata  +20  rota  1128 mm
    +505 ms T        D/C/E/F  98  96  99   0  komut 1000/   0  yon   +109 rota    +89 hata  +20  rota  1128 mm
    +509 ms SAG_BAS  D/C/E/F  98  96  99   0  komut  519/  35  yon   +109 rota    +89 hata  +20  rota  1128 mm
    +520 ms SAG      D/C/E/F  98  99  99   0  komut  519/  35  yon   +109 rota    +89 hata  +20  rota  1128 mm
    +531 ms SAG      D/C/E/F  98  99  99   0  komut  519/  35  yon   +109 rota    +89 hata  +20  rota  1128 mm
    +542 ms SAG      D/C/E/F  99  99  99   0  komut  519/  35  yon   +109 rota    +89 hata  +19  rota  1128 mm
    +553 ms SAG      D/C/E/F  99  98  99   0  komut  519/  35  yon   +108 rota    +89 hata  +18  rota  1128 mm
    +563 ms SAG      D/C/E/F  99  98  98   0  komut  519/  35  yon   +107 rota    +89 hata  +18  rota  1128 mm
    +573 ms SAG      D/C/E/F  99  98  98   0  komut  519/  35  yon   +106 rota    +90 hata  +16  rota  1128 mm
    +583 ms SAG      D/C/E/F  99  98  98   2  komut  519/  35  yon   +104 rota    +90 hata  +14  rota  1128 mm
    +593 ms SAG      D/C/E/F  99  98  97  42  komut  519/  35  yon   +102 rota    +90 hata  +12  rota  1128 mm
    +603 ms SAG      D/C/E/F  99  98  97  99  komut  519/  35  yon   +100 rota    +89 hata  +11  rota  1128 mm
    +614 ms SAG      D/C/E/F  99  98  97 100  komut  519/  35  yon    +97 rota    +89 hata   +8  rota  1128 mm
    +618 ms SAG      D/C/E/F  99  98  24 100  komut  519/  35  yon    +96 rota    +89 hata   +7  rota  1128 mm
    +630 ms SAG_BIT  D/C/E/F  99  98   0 100  komut  454/ 305  yon    +94 rota    +89 hata   +5  rota  1128 mm
    +643 ms T        D/C/E/F  98  99   0 100  komut  454/ 472  yon    +91 rota    +89 hata   +1  rota  1128 mm
    +653 ms T        D/C/E/F  99  98  48 100  komut  432/ 523  yon    +88 rota    +89 hata   -1  rota  1128 mm
    +664 ms T        D/C/E/F 100  98  99  99  komut  401/ 601  yon    +85 rota    +89 hata   -4  rota  1128 mm
    +677 ms T        D/C/E/F  99  26  98  99  komut  221/ 781  yon    +82 rota    +88 hata   -6  rota  1128 mm
    +689 ms T        D/C/E/F  99   0  98  99  komut  192/ 734  yon    +79 rota    +89 hata   -9  rota  1128 mm
    +702 ms T        D/C/E/F  99   4  98  99  komut  192/ 734  yon    +77 rota    +89 hata  -12  rota  1128 mm
    +714 ms T        D/C/E/F  99  99  98  99  komut  400/ 600  yon    +74 rota    +89 hata  -14  rota  1128 mm
    +727 ms T        D/C/E/F  74  98  98  99  komut  332/ 637  yon    +73 rota    +89 hata  -16  rota  1128 mm
    +740 ms T        D/C/E/F   0  98  98  99  komut   62/ 907  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +753 ms T        D/C/E/F   0  97  98  99  komut    0/1000  yon    +70 rota    +89 hata  -19  rota  1128 mm
    +758 ms SOL_BAS  D/C/E/F   0  97  98  99  komut   35/ 519  yon    +69 rota    +89 hata  -20  rota  1128 mm
    +768 ms SOL      D/C/E/F  10  95  96  98  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
    +778 ms SOL      D/C/E/F  44  94  96  98  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
    +788 ms SOL      D/C/E/F  75  94  96  99  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
    +798 ms SOL      D/C/E/F  95  95  96  99  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
    +808 ms SOL      D/C/E/F  98  95  95  98  komut   35/ 519  yon    +68 rota    +88 hata  -21  rota  1128 mm
    +818 ms SOL      D/C/E/F  97  94  94  98  komut   35/ 519  yon    +68 rota    +89 hata  -20  rota  1128 mm
    +828 ms SOL      D/C/E/F  97  95  95  98  komut   35/ 519  yon    +69 rota    +89 hata  -20  rota  1128 mm
    +838 ms SOL      D/C/E/F  98  96  95  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
    +849 ms SOL      D/C/E/F  63  97  95  98  komut   35/ 519  yon    +72 rota    +89 hata  -17  rota  1128 mm
    +859 ms SOL      D/C/E/F  18  97  94  98  komut   35/ 519  yon    +74 rota    +89 hata  -15  rota  1128 mm
    +869 ms SOL      D/C/E/F   0  98  95  98  komut   35/ 519  yon    +76 rota    +88 hata  -13  rota  1128 mm
    +879 ms SOL      D/C/E/F   0  99  96  98  komut   35/ 519  yon    +78 rota    +89 hata  -12  rota  1128 mm
    +890 ms SOL      D/C/E/F   4  99  96  98  komut   35/ 519  yon    +80 rota    +89 hata   -9  rota  1128 mm
    +900 ms SOL      D/C/E/F  64  99  97  98  komut   35/ 519  yon    +82 rota    +88 hata   -6  rota  1128 mm
    +910 ms SOL      D/C/E/F 100 100  97  98  komut   35/ 519  yon    +84 rota    +88 hata   -4  rota  1128 mm
    +920 ms SOL      D/C/E/F 100  32  97  98  komut   35/ 519  yon    +86 rota    +88 hata   -2  rota  1128 mm
    +921 ms SOL      D/C/E/F 100  32  97  98  komut   35/ 519  yon    +86 rota    +88 hata   -2  rota  1128 mm
    +933 ms SOL_BIT  D/C/E/F 100   1  97  97  komut  305/ 454  yon    +89 rota    +89 hata   +0  rota  1128 mm
    +945 ms T        D/C/E/F 100   1  97  97  komut  472/ 454  yon    +92 rota    +89 hata   +3  rota  1128 mm
    +958 ms T        D/C/E/F 100  46  97  97  komut  515/ 438  yon    +95 rota    +90 hata   +5  rota  1128 mm
    +969 ms T        D/C/E/F 100  99  97  97  komut  601/ 401  yon    +97 rota    +89 hata   +8  rota  1128 mm
    +981 ms T        D/C/E/F 100  99  37  97  komut  769/ 221  yon   +100 rota    +90 hata  +10  rota  1128 mm
    +991 ms T        D/C/E/F 100  99   0  97  komut  742/ 185  yon   +102 rota    +89 hata  +13  rota  1128 mm
   +1003 ms T        D/C/E/F 100  98   0  98  komut  734/ 192  yon   +104 rota    +90 hata  +14  rota  1128 mm
   +1017 ms T        D/C/E/F  99  97  73  98  komut  644/ 282  yon   +106 rota    +89 hata  +17  rota  1128 mm
   +1029 ms T        D/C/E/F  99  96  96  89  komut  583/ 418  yon   +108 rota    +89 hata  +19  rota  1128 mm
   +1042 ms T        D/C/E/F  99  97  96  60  komut  662/ 339  yon   +109 rota    +89 hata  +20  rota  1128 mm
   +1052 ms T        D/C/E/F  99  96  96  25  komut  827/ 159  yon   +110 rota    +89 hata  +21  rota  1128 mm
   +1057 ms SAG_BAS  D/C/E/F  99  96  96   0  komut  519/  35  yon   +110 rota    +89 hata  +21  rota  1128 mm
   +1067 ms SAG      D/C/E/F  98  92  96   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1077 ms SAG      D/C/E/F  98  96  96   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1088 ms SAG      D/C/E/F  98  97  96   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1098 ms SAG      D/C/E/F  98  96  97   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1109 ms SAG      D/C/E/F  97  96  97   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1119 ms SAG      D/C/E/F  97  96  98   0  komut  519/  35  yon   +111 rota    +89 hata  +21  rota  1128 mm
   +1129 ms SAG      D/C/E/F  96  96  98   1  komut  519/  35  yon   +110 rota    +89 hata  +21  rota  1128 mm
   +1139 ms SAG      D/C/E/F  96  96  98   0  komut  519/  35  yon   +109 rota    +90 hata  +19  rota  1128 mm
   +1150 ms SAG      D/C/E/F  96  96  98   0  komut  519/  35  yon   +108 rota    +90 hata  +18  rota  1128 mm
   +1160 ms SAG      D/C/E/F  96  96  98   0  komut  519/  35  yon   +106 rota    +89 hata  +17  rota  1128 mm
   +1170 ms SAG      D/C/E/F  96  96  98   0  komut  519/  35  yon   +105 rota    +89 hata  +16  rota  1128 mm
   +1180 ms SAG      D/C/E/F  96  96  98  26  komut  519/  35  yon   +103 rota    +89 hata  +13  rota  1128 mm
   +1190 ms SAG      D/C/E/F  96  96  98  88  komut  519/  35  yon   +100 rota    +89 hata  +11  rota  1128 mm
   +1200 ms SAG      D/C/E/F  96  96  98  99  komut  519/  35  yon    +98 rota    +89 hata   +9  rota  1128 mm
   +1211 ms SAG      D/C/E/F  97  95  76  99  komut  519/  35  yon    +96 rota    +88 hata   +8  rota  1128 mm
   +1216 ms SAG      D/C/E/F  97  95   3  99  komut  519/  35  yon    +95 rota    +88 hata   +7  rota  1128 mm
   +1227 ms SAG_BIT  D/C/E/F  97  97   0  99  komut  454/ 305  yon    +92 rota    +89 hata   +2  rota  1128 mm
   +1240 ms T        D/C/E/F  98  98   1  98  komut  454/ 472  yon    +89 rota    +89 hata   +0  rota  1128 mm
   +1253 ms T        D/C/E/F  98  98  98  98  komut  397/ 597  yon    +86 rota    +89 hata   -3  rota  1128 mm
   +1265 ms T        D/C/E/F  98  98  97  97  komut  401/ 601  yon    +83 rota    +89 hata   -6  rota  1128 mm
   +1279 ms T        D/C/E/F  98   0  97  97  komut  138/ 789  yon    +80 rota    +89 hata   -9  rota  1128 mm
   +1291 ms T        D/C/E/F  99   3  97  97  komut  192/ 734  yon    +77 rota    +89 hata  -12  rota  1128 mm
   +1301 ms T        D/C/E/F  99  66  97  97  komut  372/ 590  yon    +75 rota    +89 hata  -14  rota  1128 mm
   +1330 ms T        D/C/E/F 100  99  97  97  komut  401/ 601  yon    +73 rota    +89 hata  -16  rota  1128 mm
   +1344 ms T        D/C/E/F   0  99  98  97  komut  131/ 871  yon    +70 rota    +89 hata  -19  rota  1128 mm
   +1356 ms SOL_BAS  D/C/E/F   0  99  98  97  komut   35/ 519  yon    +69 rota    +89 hata  -20  rota  1128 mm
   +1367 ms SOL      D/C/E/F   0  99  98  97  komut   35/ 519  yon    +68 rota    +89 hata  -20  rota  1128 mm
   +1377 ms SOL      D/C/E/F  10  99  98  98  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
   +1387 ms SOL      D/C/E/F  24  98  99  98  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
   +1397 ms SOL      D/C/E/F  40  97  98  98  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
   +1407 ms SOL      D/C/E/F  51  96  98  98  komut   35/ 519  yon    +69 rota    +89 hata  -20  rota  1128 mm
   +1417 ms SOL      D/C/E/F  63  96  97  98  komut   35/ 519  yon    +69 rota    +89 hata  -20  rota  1128 mm
   +1427 ms SOL      D/C/E/F  71  96  97  98  komut   35/ 519  yon    +70 rota    +89 hata  -19  rota  1128 mm
   +1437 ms SOL      D/C/E/F  70  96  97  98  komut   35/ 519  yon    +70 rota    +89 hata  -19  rota  1128 mm
   +1448 ms SOL      D/C/E/F  59  95  97  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
   +1458 ms SOL      D/C/E/F  41  96  97  98  komut   35/ 519  yon    +73 rota    +89 hata  -16  rota  1128 mm
   +1468 ms SOL      D/C/E/F   9  96  97  98  komut   35/ 519  yon    +74 rota    +89 hata  -15  rota  1128 mm
   +1479 ms SOL      D/C/E/F   0  96  97  98  komut   35/ 519  yon    +76 rota    +89 hata  -13  rota  1128 mm
   +1489 ms SOL      D/C/E/F   0  97  97  99  komut   35/ 519  yon    +78 rota    +89 hata  -10  rota  1128 mm
   +1499 ms SOL      D/C/E/F   3  98  98  99  komut   35/ 519  yon    +80 rota    +89 hata   -9  rota  1128 mm
   +1509 ms SOL      D/C/E/F 100  98  98  99  komut   35/ 519  yon    +83 rota    +89 hata   -7  rota  1128 mm
   +1519 ms SOL      D/C/E/F  99  99  99  99  komut   35/ 519  yon    +85 rota    +89 hata   -4  rota  1128 mm
   +1527 ms SOL      D/C/E/F  99  43  99  99  komut   35/ 519  yon    +87 rota    +88 hata   -2  rota  1128 mm
   +1539 ms SOL_BIT  D/C/E/F  99   0  99  99  komut  305/ 454  yon    +89 rota    +89 hata   +0  rota  1128 mm
   +1549 ms T        D/C/E/F  99   0  99  99  komut  472/ 454  yon    +91 rota    +88 hata   +3  rota  1128 mm
   +1562 ms T        D/C/E/F  97  28  99  99  komut  477/ 451  yon    +94 rota    +88 hata   +6  rota  1128 mm
   +1574 ms T        D/C/E/F  97  97 100 100  komut  594/ 394  yon    +97 rota    +89 hata   +8  rota  1128 mm
   +1586 ms T        D/C/E/F  97  97  37 100  komut  781/ 221  yon   +100 rota    +89 hata  +11  rota  1128 mm
   +1599 ms T        D/C/E/F  97  98   0 100  komut  742/ 185  yon   +103 rota    +89 hata  +13  rota  1128 mm
   +1609 ms T        D/C/E/F  97  97   0 100  komut  734/ 192  yon   +104 rota    +89 hata  +15  rota  1128 mm
   +1622 ms T        D/C/E/F  97  97  76  99  komut  644/ 282  yon   +106 rota    +89 hata  +17  rota  1128 mm
   +1634 ms T        D/C/E/F  97  96  98  99  komut  585/ 416  yon   +108 rota    +89 hata  +18  rota  1128 mm
   +1648 ms T        D/C/E/F  98  97  97  74  komut  586/ 383  yon   +109 rota    +89 hata  +20  rota  1128 mm
   +1661 ms T        D/C/E/F  98  98  97   7  komut  856/ 113  yon   +110 rota    +89 hata  +21  rota  1128 mm
   +1666 ms SAG_BAS  D/C/E/F  98  97  97   7  komut  519/  35  yon   +110 rota    +89 hata  +21  rota  1128 mm
   +1676 ms SAG      D/C/E/F  98  97  97   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1686 ms SAG      D/C/E/F  99  98  97   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1697 ms SAG      D/C/E/F  99  98  97   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1707 ms SAG      D/C/E/F 100  99  98   0  komut  519/  35  yon   +111 rota    +89 hata  +22  rota  1128 mm
   +1717 ms SAG      D/C/E/F 100  99  98   0  komut  519/  35  yon   +111 rota    +90 hata  +21  rota  1128 mm
   +1728 ms SAG      D/C/E/F  99  99  98   0  komut  519/  35  yon   +110 rota    +89 hata  +21  rota  1128 mm
   +1738 ms SAG      D/C/E/F 100  99  99   0  komut  519/  35  yon   +109 rota    +89 hata  +20  rota  1128 mm
   +1748 ms SAG      D/C/E/F 100  99  99   0  komut  519/  35  yon   +108 rota    +90 hata  +19  rota  1128 mm
   +1759 ms SAG      D/C/E/F 100  99  99   0  komut  519/  35  yon   +107 rota    +90 hata  +17  rota  1128 mm
   +1769 ms SAG      D/C/E/F 100  99 100   0  komut  519/  35  yon   +105 rota    +89 hata  +16  rota  1128 mm
   +1779 ms SAG      D/C/E/F 100  99 100   0  komut  519/  35  yon   +104 rota    +89 hata  +14  rota  1128 mm
   +1789 ms SAG      D/C/E/F 100  99 100  36  komut  519/  35  yon   +101 rota    +90 hata  +11  rota  1128 mm
   +1799 ms SAG      D/C/E/F 100  99 100  99  komut  519/  35  yon    +99 rota    +89 hata  +10  rota  1128 mm
   +1809 ms SAG      D/C/E/F 100  98  77 100  komut  519/  35  yon    +97 rota    +89 hata   +8  rota  1128 mm
   +1819 ms SAG      D/C/E/F  99  97   5 100  komut  519/  35  yon    +95 rota    +90 hata   +5  rota  1128 mm
   +1821 ms SAG      D/C/E/F  99  97   5 100  komut  519/  35  yon    +95 rota    +90 hata   +5  rota  1128 mm
   +1831 ms SAG_BIT  D/C/E/F  99  97   0 100  komut  454/ 305  yon    +91 rota    +90 hata   +2  rota  1128 mm
   +1844 ms T        D/C/E/F  98  97   0 100  komut  454/ 472  yon    +88 rota    +89 hata   -1  rota  1128 mm
   +1856 ms T        D/C/E/F  99  96  39 100  komut  457/ 486  yon    +86 rota    +89 hata   -4  rota  1128 mm
   +1867 ms T        D/C/E/F  98  96  98 100  komut  401/ 601  yon    +82 rota    +89 hata   -7  rota  1128 mm
   +1880 ms T        D/C/E/F  98  47  98 100  komut  247/ 706  yon    +80 rota    +89 hata   -9  rota  1128 mm
   +1893 ms T        D/C/E/F  98   0  98  99  komut  178/ 749  yon    +77 rota    +89 hata  -13  rota  1128 mm
   +1906 ms T        D/C/E/F  98   9  97  99  komut  192/ 734  yon    +74 rota    +89 hata  -15  rota  1128 mm
   +1919 ms T        D/C/E/F  98  64  96  99  komut  383/ 594  yon    +72 rota    +89 hata  -17  rota  1128 mm
   +1931 ms T        D/C/E/F  98  99  97  99  komut  404/ 597  yon    +70 rota    +89 hata  -19  rota  1128 mm
   +1942 ms T        D/C/E/F  97  99  98  99  komut  421/ 581  yon    +69 rota    +89 hata  -20  rota  1128 mm
   +1953 ms T        D/C/E/F  70  99  98  99  komut  303/ 650  yon    +68 rota    +89 hata  -21  rota  1128 mm
   +1966 ms T        D/C/E/F  19  98  98  99  komut   33/ 920  yon    +67 rota    +89 hata  -22  rota  1128 mm
   +1970 ms SOL_BAS  D/C/E/F  19  98  98  99  komut   35/ 519  yon    +67 rota    +89 hata  -22  rota  1128 mm
   +1981 ms SOL      D/C/E/F   8  99  98  99  komut   35/ 519  yon    +66 rota    +89 hata  -23  rota  1128 mm
   +1991 ms SOL      D/C/E/F   6  99  98  99  komut   35/ 519  yon    +66 rota    +89 hata  -23  rota  1128 mm
   +2001 ms SOL      D/C/E/F   8  99  98  99  komut   35/ 519  yon    +66 rota    +89 hata  -23  rota  1128 mm
   +2011 ms SOL      D/C/E/F  14  98  98  99  komut   35/ 519  yon    +66 rota    +89 hata  -23  rota  1128 mm
   +2021 ms SOL      D/C/E/F  57  98  98  99  komut   35/ 519  yon    +67 rota    +89 hata  -22  rota  1128 mm
   +2031 ms SOL      D/C/E/F  86  98  97  98  komut   35/ 519  yon    +67 rota    +88 hata  -21  rota  1128 mm
   +2041 ms SOL      D/C/E/F 100  98  97  98  komut   35/ 519  yon    +68 rota    +89 hata  -21  rota  1128 mm
   +2051 ms SOL      D/C/E/F 100  92  96  98  komut   35/ 519  yon    +69 rota    +89 hata  -20  rota  1128 mm
   +2061 ms SOL      D/C/E/F 100  38  96  98  komut   35/ 519  yon    +70 rota    +89 hata  -19  rota  1128 mm
   +2071 ms SOL      D/C/E/F 100   1  95  98  komut   35/ 519  yon    +71 rota    +89 hata  -18  rota  1128 mm
   +2081 ms SOL      D/C/E/F 100   0  96  98  komut   35/ 519  yon    +73 rota    +88 hata  -16  rota  1128 mm
   +2091 ms SOL      D/C/E/F 100   4  96  98  komut   35/ 519  yon    +74 rota    +89 hata  -15  rota  1128 mm
   +2101 ms SOL      D/C/E/F 100  69  97  98  komut   35/ 519  yon    +76 rota    +89 hata  -13  rota  1128 mm
   +2111 ms SOL      D/C/E/F 100  99   9  98  komut   35/ 519  yon    +79 rota    +89 hata  -11  rota  1128 mm
   +2113 ms SOL      D/C/E/F 100  99   9  98  komut   35/ 519  yon    +79 rota    +89 hata  -11  rota  1128 mm
   +2125 ms SOL_BIT  D/C/E/F 100  99   0  99  komut  305/ 249  yon    +81 rota    +89 hata   -8  rota  1128 mm
   +2137 ms T        D/C/E/F 100  99   0  22  komut  575/ 102  yon    +84 rota    +89 hata   -5  rota  1129 mm
   +2149 ms T        D/C/E/F 100  99  41   0  komut  845/   0  yon    +87 rota    +91 hata   -4  rota  1130 mm
   +2161 ms T        D/C/E/F 100  99  98   0  komut 1000/   0  yon    +89 rota    +91 hata   -2  rota  1133 mm
   +2172 ms T        D/C/E/F 100  99  98  17  komut 1000/   0  yon    +91 rota    +90 hata   +1  rota  1137 mm
   +2185 ms T        D/C/E/F 100  99  98  98  komut  730/ 270  yon    +94 rota    +91 hata   +3  rota  1141 mm
   +2211 ms T        D/C/E/F 100  98  97  97  komut  581/ 381  yon    +95 rota    +91 hata   +4  rota  1145 mm
   +2224 ms T        D/C/E/F  99  97  97  97  komut  531/ 470  yon    +98 rota    +91 hata   +7  rota  1152 mm
   +2235 ms T        D/C/E/F  99  98  98  98  komut  534/ 468  yon    +98 rota    +91 hata   +8  rota  1152 mm
   +2247 ms T        D/C/E/F  96  94  96  97  komut  519/ 482  yon    +99 rota    +91 hata   +8  rota  1152 mm
   +2259 ms T        D/C/E/F  89  93  95  97  komut  491/ 510  yon    +99 rota    +91 hata   +8  rota  1152 mm
   +2272 ms T        D/C/E/F  95  94  95  97  komut  478/ 523  yon    +99 rota    +91 hata   +8  rota  1152 mm
   +2283 ms T        D/C/E/F  90  94  94  97  komut  461/ 540  yon    +98 rota    +91 hata   +8  rota  1152 mm
   +2295 ms T        D/C/E/F  88  94  94  97  komut  439/ 562  yon    +98 rota    +91 hata   +7  rota  1152 mm
   +2307 ms T        D/C/E/F  95  94  94  97  komut  451/ 551  yon    +97 rota    +91 hata   +6  rota  1152 mm
   +2320 ms T        D/C/E/F  97  94  93  96  komut  459/ 542  yon    +96 rota    +91 hata   +6  rota  1152 mm
   +2332 ms T        D/C/E/F  96  94  93  96  komut  473/ 528  yon    +96 rota    +91 hata   +5  rota  1152 mm
   +2345 ms T        D/C/E/F  96  95  94  96  komut  481/ 521  yon    +95 rota    +91 hata   +5  rota  1152 mm
   +2358 ms T        D/C/E/F  96  97  95  97  komut  490/ 512  yon    +95 rota    +91 hata   +4  rota  1152 mm
   +2370 ms T        D/C/E/F  96  97  96  97  komut  497/ 504  yon    +95 rota    +91 hata   +4  rota  1152 mm
   +2381 ms T        D/C/E/F  97  98  96  96  komut  500/ 501  yon    +95 rota    +91 hata   +4  rota  1152 mm
   +2392 ms T        D/C/E/F  97  98  97  96  komut  500/ 501  yon    +95 rota    +91 hata   +4  rota  1152 mm
   +2404 ms T        D/C/E/F  97  98  97  96  komut  502/ 499  yon    +95 rota    +91 hata   +4  rota  1152 mm
   +2414 ms T        D/C/E/F  98  99  97  96  komut  501/ 500  yon    +95 rota    +91 hata   +4  rota  1152 mm
   +2425 ms T        D/C/E/F  98  99  97  97  komut  502/ 499  yon    +95 rota    +91 hata   +4  rota  1156 mm
   +2436 ms T        D/C/E/F  99  99  97  97  komut  504/ 498  yon    +95 rota    +91 hata   +4  rota  1160 mm
   +2448 ms T        D/C/E/F  99  98  97  97  komut  502/ 500  yon    +95 rota    +91 hata   +4  rota  1167 mm
   +2460 ms T        D/C/E/F  99  98  97  97  komut  502/ 499  yon    +95 rota    +91 hata   +4  rota  1171 mm
   +2471 ms T        D/C/E/F  99  97  96  97  komut  494/ 507  yon    +95 rota    +91 hata   +4  rota  1177 mm
   +2484 ms T        D/C/E/F  96  97  95  97  komut  495/ 506  yon    +94 rota    +91 hata   +4  rota  1182 mm
   +2496 ms T        D/C/E/F  99  97  95  97  komut  493/ 508  yon    +94 rota    +91 hata   +4  rota  1187 mm
   +2508 ms T        D/C/E/F  99  97  95  97  komut  499/ 502  yon    +94 rota    +91 hata   +4  rota  1193 mm
```

### 2. FAZLA_YOL + FAZLA_YOL  (7.37 - 9.30 sn)
Yer: rota 1648 mm: onceki eleman 10 L90C (520 mm geride), sonraki 8 R90C (180 mm ileride)
- 300 mm robot yolunda rota 8 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -119 ms T        D/C/E/F  96  92  97  99  komut  501/ 500  yon    +48 rota    +50 hata   -2  rota  1640 mm
    -108 ms T        D/C/E/F  96  92  96  99  komut  499/ 502  yon    +48 rota    +50 hata   -2  rota  1640 mm
     -95 ms T        D/C/E/F  96  93  96  99  komut  495/ 506  yon    +48 rota    +50 hata   -2  rota  1640 mm
     -84 ms T        D/C/E/F  96  93  96  99  komut  499/ 503  yon    +48 rota    +50 hata   -2  rota  1640 mm
     -71 ms T        D/C/E/F  96  93  96  99  komut  495/ 506  yon    +48 rota    +50 hata   -2  rota  1640 mm
     -60 ms T        D/C/E/F  95  94  97  99  komut  493/ 508  yon    +47 rota    +50 hata   -2  rota  1640 mm
     -49 ms T        D/C/E/F  95  95  97  99  komut  491/ 510  yon    +47 rota    +48 hata   -1  rota  1642 mm
     -37 ms T        D/C/E/F  96  96  98  99  komut  492/ 509  yon    +47 rota    +45 hata   +2  rota  1648 mm
     -25 ms T        D/C/E/F  96  97  98  99  komut  501/ 500  yon    +47 rota    +45 hata   +2  rota  1648 mm
     -12 ms T        D/C/E/F  95  98  99  99  komut  493/ 508  yon    +47 rota    +45 hata   +2  rota  1648 mm
      +0 ms T        D/C/E/F  97  98  99  99  komut  500/ 502  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +13 ms T        D/C/E/F  97  98  99  99  komut  500/ 502  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +24 ms T        D/C/E/F  97  98  99  99  komut  500/ 501  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +36 ms T        D/C/E/F  98  99  99  99  komut  499/ 502  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +49 ms T        D/C/E/F  98  98  98  99  komut  495/ 506  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +61 ms T        D/C/E/F  99  97  98  99  komut  498/ 504  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +72 ms T        D/C/E/F  99  97  97  99  komut  497/ 505  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +84 ms T        D/C/E/F  99  96  96  99  komut  495/ 506  yon    +47 rota    +45 hata   +2  rota  1648 mm
     +96 ms T        D/C/E/F  99  97  96  99  komut  502/ 499  yon    +47 rota    +45 hata   +2  rota  1648 mm
    +108 ms T        D/C/E/F  99  97  95  99  komut  499/ 503  yon    +47 rota    +45 hata   +2  rota  1648 mm
    +121 ms T        D/C/E/F  99  97  96  99  komut  501/ 501  yon    +47 rota    +45 hata   +2  rota  1648 mm
    +132 ms T        D/C/E/F  99  97  95  99  komut  496/ 505  yon    +47 rota    +45 hata   +2  rota  1648 mm
    +144 ms T        D/C/E/F 100  98  95  99  komut  498/ 504  yon    +47 rota    +45 hata   +2  rota  1648 mm
    +156 ms T        D/C/E/F  99  98  95  99  komut  495/ 506  yon    +47 rota    +45 hata   +2  rota  1648 mm
    +166 ms T        D/C/E/F  99  98  96  99  komut  504/ 497  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +177 ms T        D/C/E/F  99  98  96  99  komut  504/ 497  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +190 ms T        D/C/E/F  99  98  97  99  komut  500/ 502  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +202 ms T        D/C/E/F  99  98  97  98  komut  497/ 505  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +212 ms T        D/C/E/F  98  97  97  98  komut  502/ 500  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +223 ms T        D/C/E/F  98  97  97  98  komut  490/ 512  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +236 ms T        D/C/E/F  98  96  97  98  komut  495/ 506  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +248 ms T        D/C/E/F  97  95  97  98  komut  494/ 507  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +259 ms T        D/C/E/F  97  95  97  98  komut  490/ 511  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +272 ms T        D/C/E/F  97  95  96  98  komut  496/ 505  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +285 ms T        D/C/E/F  96  94  95  98  komut  497/ 504  yon    +46 rota    +45 hata   +1  rota  1648 mm
    +298 ms T        D/C/E/F  96  94  95  98  komut  494/ 507  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +309 ms T        D/C/E/F  96  93  94  97  komut  494/ 507  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +322 ms T        D/C/E/F  96  93  94  97  komut  494/ 507  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +332 ms T        D/C/E/F  96  94  94  97  komut  493/ 508  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +344 ms T        D/C/E/F  96  95  94  97  komut  493/ 508  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +354 ms T        D/C/E/F  96  96  94  97  komut  499/ 502  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +364 ms T        D/C/E/F  96  96  95  97  komut  498/ 503  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +374 ms T        D/C/E/F  96  97  95  97  komut  497/ 504  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +387 ms T        D/C/E/F  97  98  96  97  komut  500/ 501  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +397 ms T        D/C/E/F  97  98  96  97  komut  497/ 504  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +410 ms T        D/C/E/F  98  99  97  97  komut  496/ 505  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +421 ms T        D/C/E/F  98  99  97  97  komut  495/ 506  yon    +45 rota    +45 hata   +0  rota  1648 mm
    +433 ms T        D/C/E/F  99  99  97  97  komut  497/ 504  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +446 ms T        D/C/E/F  99  99  97  97  komut  496/ 505  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +457 ms T        D/C/E/F  99  99  97  97  komut  500/ 502  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +468 ms T        D/C/E/F  99  98  96  97  komut  502/ 499  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +478 ms T        D/C/E/F  99  98  96  97  komut  505/ 496  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +490 ms T        D/C/E/F  99  98  95  97  komut  498/ 503  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +500 ms T        D/C/E/F  99  97  95  97  komut  498/ 503  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +512 ms T        D/C/E/F  99  97  94  97  komut  497/ 504  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +523 ms T        D/C/E/F  99  97  94  97  komut  494/ 508  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +535 ms T        D/C/E/F  99  97  94  97  komut  502/ 499  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +547 ms T        D/C/E/F  99  96  94  97  komut  498/ 503  yon    +44 rota    +45 hata   -1  rota  1648 mm
    +557 ms T        D/C/E/F  99  96  94  97  komut  498/ 503  yon    +44 rota    +45 hata   -1  rota  1648 mm
    +569 ms T        D/C/E/F 100  96  94  97  komut  472/ 529  yon    +45 rota    +45 hata   -0  rota  1648 mm
    +579 ms T        D/C/E/F  99  96  94  97  komut  401/ 601  yon    +43 rota    +43 hata   +0  rota  1653 mm
    +591 ms T        D/C/E/F  98  96  94  96  komut  401/ 601  yon    +40 rota    +40 hata   +0  rota  1656 mm
    +603 ms T        D/C/E/F  98  96  95  96  komut  412/ 590  yon    +38 rota    +40 hata   -2  rota  1656 mm
    +616 ms T        D/C/E/F  97  95  96  95  komut  444/ 557  yon    +37 rota    +37 hata   -0  rota  1661 mm
    +628 ms T        D/C/E/F  97  95  96  95  komut  401/ 601  yon    +36 rota    +36 hata   +0  rota  1664 mm
    +639 ms T        D/C/E/F  97  96  97  96  komut  416/ 585  yon    +35 rota    +36 hata   -1  rota  1664 mm
    +651 ms T        D/C/E/F  97  96  97  96  komut  419/ 582  yon    +33 rota    +34 hata   -0  rota  1667 mm
    +663 ms T        D/C/E/F  96  95  97  96  komut  420/ 581  yon    +32 rota    +31 hata   +1  rota  1672 mm
    +675 ms T        D/C/E/F  96  95  97  96  komut  428/ 573  yon    +31 rota    +31 hata   +0  rota  1672 mm
    +686 ms T        D/C/E/F  96  94  97  96  komut  416/ 585  yon    +30 rota    +31 hata   -1  rota  1672 mm
    +696 ms T        D/C/E/F  96  94  97  97  komut  409/ 593  yon    +29 rota    +30 hata   -1  rota  1674 mm
    +708 ms T        D/C/E/F  96  94  96  97  komut  433/ 568  yon    +28 rota    +27 hata   +0  rota  1679 mm
    +721 ms T        D/C/E/F  96  94  96  97  komut  438/ 563  yon    +27 rota    +27 hata   -0  rota  1680 mm
    +751 ms T        D/C/E/F  96  94  96  97  komut  426/ 575  yon    +25 rota    +27 hata   -1  rota  1680 mm
    +763 ms T        D/C/E/F  97  95  96  97  komut  429/ 573  yon    +23 rota    +22 hata   +1  rota  1688 mm
    +775 ms T        D/C/E/F  98  96  96  98  komut  431/ 570  yon    +22 rota    +22 hata   -0  rota  1688 mm
    +787 ms T        D/C/E/F  98  97  96  98  komut  424/ 578  yon    +21 rota    +21 hata   -0  rota  1690 mm
    +798 ms T        D/C/E/F  98  99  97  98  komut  437/ 564  yon    +20 rota    +19 hata   +1  rota  1695 mm
    +811 ms T        D/C/E/F  99  99  98  98  komut  452/ 550  yon    +19 rota    +18 hata   +1  rota  1696 mm
    +823 ms T        D/C/E/F  99  99  99  98  komut  439/ 562  yon    +18 rota    +18 hata   +0  rota  1696 mm
    +834 ms T        D/C/E/F 100 100  99  98  komut  438/ 563  yon    +17 rota    +18 hata   -1  rota  1696 mm
    +847 ms T        D/C/E/F 100 100 100  98  komut  457/ 545  yon    +17 rota    +18 hata   -1  rota  1696 mm
    +858 ms T        D/C/E/F 100 100 100  99  komut  447/ 554  yon    +16 rota    +18 hata   -2  rota  1696 mm
    +869 ms T        D/C/E/F 100 100 100  99  komut  455/ 546  yon    +15 rota    +18 hata   -3  rota  1696 mm
    +881 ms T        D/C/E/F 100  99 100  99  komut  434/ 567  yon    +14 rota    +18 hata   -4  rota  1696 mm
    +892 ms T        D/C/E/F 100  99 100  99  komut  463/ 538  yon    +13 rota    +18 hata   -4  rota  1696 mm
    +905 ms T        D/C/E/F 100  98  99  99  komut  510/ 491  yon    +13 rota    +18 hata   -5  rota  1696 mm
    +915 ms T        D/C/E/F 100  98  98  99  komut  514/ 487  yon    +13 rota    +18 hata   -5  rota  1696 mm
    +926 ms T        D/C/E/F 100  95  97  99  komut  504/ 497  yon    +13 rota    +18 hata   -5  rota  1696 mm
    +938 ms T        D/C/E/F 100  95  97  99  komut  511/ 490  yon    +13 rota    +18 hata   -5  rota  1696 mm
    +951 ms T        D/C/E/F  99  94  96  99  komut  498/ 503  yon    +14 rota    +18 hata   -4  rota  1696 mm
    +963 ms T        D/C/E/F  98  94  96  99  komut  484/ 517  yon    +14 rota    +18 hata   -5  rota  1696 mm
    +975 ms T        D/C/E/F  98  93  96  99  komut  479/ 522  yon    +13 rota    +18 hata   -5  rota  1696 mm
    +986 ms T        D/C/E/F  97  94  96  99  komut  471/ 530  yon    +13 rota    +18 hata   -5  rota  1696 mm
    +998 ms T        D/C/E/F  97  94  97  99  komut  482/ 519  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1009 ms T        D/C/E/F  97  94  97  99  komut  482/ 520  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1021 ms T        D/C/E/F  96  95  98  99  komut  492/ 510  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1035 ms T        D/C/E/F  95  95  98  99  komut  498/ 504  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1047 ms T        D/C/E/F  95  95  99  99  komut  503/ 498  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1059 ms T        D/C/E/F  94  95  99  99  komut  512/ 489  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1071 ms T        D/C/E/F  94  94  99  99  komut  504/ 497  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1082 ms T        D/C/E/F  94  94  99  99  komut  504/ 497  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1094 ms T        D/C/E/F  94  94  99  99  komut  505/ 496  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1106 ms T        D/C/E/F  94  95  99  99  komut  504/ 497  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1118 ms T        D/C/E/F  95  94  98  99  komut  512/ 489  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1130 ms T        D/C/E/F  95  93  97  99  komut  514/ 487  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1143 ms T        D/C/E/F  95  93  96  99  komut  510/ 491  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1155 ms T        D/C/E/F  96  94  95  96  komut  490/ 511  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1167 ms T        D/C/E/F  78  89  89  86  komut  530/ 455  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1179 ms T        D/C/E/F  59  67  52  62  komut  453/ 545  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1192 ms T        D/C/E/F  40  50  35  44  komut  438/ 562  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1197 ms K        D/C/E/F  27  35  19  33  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1207 ms K        D/C/E/F  18  26  11  23  komut  536/ 536  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1217 ms K        D/C/E/F  13  21   8  16  komut  536/ 536  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1227 ms K        D/C/E/F   8  18   5  10  komut  536/ 536  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1237 ms K        D/C/E/F   4  13   3   6  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1248 ms K        D/C/E/F   1   6   1  10  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1258 ms K        D/C/E/F   0   1   0  20  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1268 ms K        D/C/E/F   3   0   0  32  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1281 ms T        D/C/E/F   3   2   0  44  komut  414/ 555  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1291 ms T        D/C/E/F   0  13   9  54  komut  396/ 558  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1303 ms T        D/C/E/F   0  24  18  46  komut  392/ 568  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1311 ms K        D/C/E/F   0  24  14  14  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1322 ms K        D/C/E/F   0  29   7  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1332 ms K        D/C/E/F   0  34   5  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1342 ms K        D/C/E/F   0  36   3  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1354 ms K        D/C/E/F   0  32   0  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1365 ms K        D/C/E/F   7  29   0  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1375 ms K        D/C/E/F  16  29   0  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1385 ms K        D/C/E/F  26  34   0  12  komut  536/ 536  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1398 ms T        D/C/E/F  44  46   4  12  komut  568/ 387  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1412 ms T        D/C/E/F  47  59  12  12  komut  550/ 394  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1424 ms T        D/C/E/F  52  75  39  13  komut  573/ 352  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1437 ms T        D/C/E/F  65  69  54  14  komut  640/ 262  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1447 ms T        D/C/E/F  65  54  67  14  komut  591/ 328  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1452 ms SAG_BAS  D/C/E/F  70  40  67  14  komut  519/  35  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1462 ms SAG      D/C/E/F  72  35  64  15  komut  519/  35  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1473 ms SAG      D/C/E/F  67  34  59  15  komut  519/  35  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1483 ms SAG      D/C/E/F  58  31  54  15  komut  519/  35  yon    +11 rota    +18 hata   -7  rota  1696 mm
   +1487 ms SAG_BIT  D/C/E/F  48  31  54  16  komut  536/ 536  yon    +12 rota    +18 hata   -7  rota  1696 mm
   +1499 ms T        D/C/E/F  45  30  50  16  komut  545/ 430  yon    +12 rota    +18 hata   -6  rota  1696 mm
   +1513 ms T        D/C/E/F  43  27  39  17  komut  572/ 405  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1526 ms T        D/C/E/F  35  26  31  17  komut  560/ 424  yon    +13 rota    +18 hata   -5  rota  1696 mm
   +1534 ms K        D/C/E/F  33  26  27  18  komut  536/ 536  yon    +14 rota    +18 hata   -4  rota  1696 mm
   +1544 ms K        D/C/E/F  30  26  25  18  komut  536/ 536  yon    +14 rota    +18 hata   -4  rota  1696 mm
   +1554 ms K        D/C/E/F  27  26  28  18  komut  536/ 536  yon    +15 rota    +18 hata   -3  rota  1696 mm
   +1565 ms K        D/C/E/F  25  26  37  20  komut  536/ 536  yon    +16 rota    +18 hata   -3  rota  1696 mm
   +1575 ms K        D/C/E/F  24  26  44  22  komut  536/ 536  yon    +16 rota    +18 hata   -2  rota  1696 mm
   +1585 ms K        D/C/E/F  24  26  52  23  komut  536/ 536  yon    +17 rota    +18 hata   -1  rota  1696 mm
   +1595 ms K        D/C/E/F  23  26  57  25  komut  536/ 536  yon    +17 rota    +18 hata   -1  rota  1696 mm
   +1605 ms K        D/C/E/F  23  26  60  25  komut  536/ 536  yon    +17 rota    +18 hata   -1  rota  1696 mm
   +1616 ms K        D/C/E/F  25  27  63  26  komut  536/ 536  yon    +18 rota    +18 hata   -0  rota  1696 mm
   +1626 ms K        D/C/E/F  25  27  65  27  komut  536/ 536  yon    +18 rota    +18 hata   +0  rota  1696 mm
   +1637 ms K        D/C/E/F  27  28  68  27  komut  536/ 536  yon    +18 rota    +18 hata   +0  rota  1696 mm
   +1648 ms K        D/C/E/F  29  28  69  29  komut  536/ 536  yon    +19 rota    +18 hata   +1  rota  1696 mm
   +1658 ms K        D/C/E/F  29  29  70  30  komut  536/ 536  yon    +19 rota    +18 hata   +1  rota  1696 mm
   +1669 ms K        D/C/E/F  30  29  70  31  komut  536/ 536  yon    +20 rota    +18 hata   +2  rota  1696 mm
   +1688 ms K        D/C/E/F  30  30  68  32  komut  536/ 536  yon    +21 rota    +18 hata   +3  rota  1696 mm
   +1698 ms K        D/C/E/F  29  31  65  32  komut  536/ 536  yon    +22 rota    +18 hata   +4  rota  1696 mm
   +1708 ms K        D/C/E/F  29  31  62  32  komut  536/ 536  yon    +23 rota    +18 hata   +5  rota  1696 mm
   +1718 ms K        D/C/E/F  29  31  59  32  komut  536/ 536  yon    +23 rota    +18 hata   +5  rota  1696 mm
   +1728 ms K        D/C/E/F  29  31  54  33  komut  536/ 536  yon    +24 rota    +18 hata   +6  rota  1696 mm
   +1738 ms K        D/C/E/F  29  31  50  33  komut  536/ 536  yon    +25 rota    +18 hata   +6  rota  1696 mm
   +1749 ms K        D/C/E/F  29  32  45  33  komut  536/ 536  yon    +25 rota    +18 hata   +7  rota  1696 mm
   +1759 ms K        D/C/E/F  29  32  42  33  komut  536/ 536  yon    +26 rota    +18 hata   +8  rota  1696 mm
   +1769 ms T        D/C/E/F  29  32  38  34  komut  533/ 460  yon    +26 rota    +18 hata   +8  rota  1696 mm
   +1782 ms T        D/C/E/F  30  33  35  36  komut  548/ 445  yon    +27 rota    +18 hata   +9  rota  1696 mm
   +1794 ms T        D/C/E/F  30  33  32  36  komut  554/ 441  yon    +28 rota    +18 hata  +10  rota  1696 mm
   +1807 ms T        D/C/E/F  31  34  32  37  komut  556/ 439  yon    +29 rota    +18 hata  +11  rota  1696 mm
   +1820 ms T        D/C/E/F  31  35  31  37  komut  562/ 434  yon    +30 rota    +18 hata  +11  rota  1696 mm
   +1824 ms SOL_BAS  D/C/E/F  32  35  31  37  komut    0/ 519  yon    +30 rota    +18 hata  +12  rota  1696 mm
   +1829 ms SOL_BIT  D/C/E/F  32  36  31  37  komut  536/ 536  yon    +30 rota    +18 hata  +12  rota  1696 mm
   +1841 ms T        D/C/E/F  32  38  31  38  komut  574/ 423  yon    +31 rota    +18 hata  +13  rota  1696 mm
   +1851 ms T        D/C/E/F  33  39  32  40  komut  568/ 427  yon    +32 rota    +18 hata  +14  rota  1696 mm
   +1863 ms T        D/C/E/F  36  40  33  42  komut  570/ 427  yon    +34 rota    +18 hata  +16  rota  1696 mm
   +1876 ms T        D/C/E/F  45  44  33  44  komut  565/ 430  yon    +35 rota    +18 hata  +17  rota  1696 mm
   +1888 ms T        D/C/E/F  57  51  27  45  komut  592/ 379  yon    +36 rota    +18 hata  +18  rota  1696 mm
   +1901 ms T        D/C/E/F  78  50  22  42  komut  659/ 267  yon    +37 rota    +18 hata  +19  rota  1696 mm
   +1911 ms T        D/C/E/F  65  43  19  39  komut  597/ 358  yon    +38 rota    +18 hata  +20  rota  1696 mm
   +1923 ms T        D/C/E/F  49  37  15  35  komut  556/ 420  yon    +39 rota    +18 hata  +21  rota  1696 mm
   +1931 ms SAG_BAS  D/C/E/F  35  29  13  30  komut  519/   0  yon    +40 rota    +18 hata  +22  rota  1696 mm
   +1937 ms SAG_BIT  D/C/E/F  35  23  11  30  komut  536/ 536  yon    +41 rota    +18 hata  +23  rota  1696 mm
   +1949 ms K        D/C/E/F  18  19   8  21  komut  536/ 536  yon    +42 rota    +18 hata  +24  rota  1696 mm
   +1960 ms K        D/C/E/F  13  15   6  17  komut  536/ 536  yon    +43 rota    +18 hata  +24  rota  1696 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  490 |  3.2 /  1.0 |  3.0 | 0 |  98% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.09 | SOL |  +52 |  279 | 10 L90C (-12) | kose | 30/100/100/99
  2.71 | SOL |  +18 |  138 | 10 L90C (+120) | kose | 23/99/97/98
  2.96 | SAG |  -19 |  195 | 10 L90C (+168) | ters_kipirti | 100/99/99/0
  3.29 | SOL |  +18 |  161 | 10 L90C (+168) | kose | 0/98/96/98
  3.58 | SAG |  -16 |  121 | 10 L90C (+168) | ters_kipirti | 98/96/99/0
  3.83 | SOL |  +20 |  175 | 10 L90C (+168) | kose | 0/97/98/99
  4.13 | SAG |  -18 |  170 | 10 L90C (+168) | ters_kipirti | 99/96/96/0
  4.43 | SOL |  +20 |  183 | 10 L90C (+168) | kose | 0/99/98/97
  4.74 | SAG |  -19 |  165 | 10 L90C (+168) | ters_kipirti | 98/97/97/7
  5.04 | SOL |  +15 |  155 | 10 L90C (+168) | kose | 19/98/98/99
  6.91 | SAG |  -14 |  141 | 9 R90C (+0) | kose | 97/96/97/5
  8.82 | SAG |   +1 |   35 | 8 R90C (-132) | kose | 70/40/67/14
  9.20 | SOL |   +0 |    5 | 8 R90C (-132) | ters_kipirti | 32/35/31/37
  9.30 | SAG |   +0 |    6 | 8 R90C (-132) | kose | 35/29/13/30

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 14 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.09 | Sol | 30 | 100 | Yay | S viraj sonu |
| 2 | 2.71 | Sol | 23 | 99 | Yay | S viraj sonu |
| 3 | 2.96 | Sağ | 0 | 99 | Yay | S viraj sonu |
| 4 | 3.29 | Sol | 0 | 98 | Yay | S viraj sonu |
| 5 | 3.58 | Sağ | 0 | 99 | Yay | S viraj sonu |
| 6 | 3.83 | Sol | 0 | 97 | Yay | S viraj sonu |
| 7 | 4.13 | Sağ | 0 | 96 | Yay | S viraj sonu |
| 8 | 4.43 | Sol | 0 | 99 | Yay | S viraj sonu |
| 9 | 4.74 | Sağ | 7 | 97 | Yay | S viraj sonu |
| 10 | 5.04 | Sol | 19 | 98 | Yay | S viraj sonu |
| 11 | 6.91 | Sağ | 5 | 97 | Yay | S viraj 2 |
| 12 | 8.82 | Sağ | 14 | 67 | Yay | S viraj 1 |
| 13 | 9.20 | Sol | 32 | 35 | Keskin | S viraj 1 |
| 14 | 9.30 | Sağ | 30 | 13 | Keskin | S viraj 1 |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.06 | 2.06 | Sol | 60 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.09 | 2.09 | Sol | 30 | altı | S viraj sonu | 2.09 sn dönüş başladı (okuma 30), 52° / 279 ms |
| 2.13 | 2.13 | Sol | 41 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.29 | 2.30 | Sol | 30 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.34 | 2.35 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.69 | 2.72 | Sol | 11 | altı | S viraj sonu | 2.71 sn dönüş başladı (okuma 23), 18° / 138 ms |
| 2.78 | 2.80 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.94 | 2.94 | Sağ | 56 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.98 | 2.98 | Sağ | 41 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.07 | 3.07 | Sağ | 45 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.11 | 3.11 | Sağ | 31 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.27 | 3.27 | Sol | 71 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.40 | 3.40 | Sol | 39 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.55 | 3.56 | Sağ | 31 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.67 | 3.67 | Sağ | 42 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.80 | 3.80 | Sol | 74 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.84 | 3.85 | Sol | 10 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.92 | 3.93 | Sol | 18 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.97 | 3.97 | Sol | 64 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 4.11 | 4.12 | Sağ | 25 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 4.25 | 4.25 | Sağ | 26 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 4.45 | 4.54 | Sol | 9 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 4.72 | 4.72 | Sağ | 74 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 4.86 | 4.86 | Sağ | 36 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 5.03 | 5.05 | Sol | 8 | altı | S viraj sonu | 5.04 sn dönüş başladı (okuma 19), 15° / 155 ms |
| 5.07 | 5.09 | Sol | 8 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 5.21 | 5.21 | Sağ | 22 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 5.24 | 5.24 | Sağ | 17 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 6.95 | 6.95 | Sağ | 41 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 7.05 | 7.06 | Sol | 22 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 8.55 | 8.60 | Sağ | 10 | altı | S viraj 1 | Kavşak |
| 8.55 | 8.60 | Sol | 8 | altı | S viraj 1 | Kavşak |
| 8.62 | 9.35 | Sağ | 10 | altı | S viraj 1 | 8.82 sn dönüş başladı (okuma 14), 1° / 35 ms, 9.30 sn dönüş başladı (okuma 30), 0° / 6 ms |
| 8.75 | 9.26 | Sol | 16 | altı | S viraj 1 | 9.20 sn dönüş başladı (okuma 32), 0° / 5 ms |
| 9.28 | 9.34 | Sol | 10 | altı | S viraj 1 | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.1, 9 R90C 6.8

Gorseller:
- docs/analiz/pyb3_v52_kosu1/2026-11-27-pyb3-v52-kosu1_kart.png
- docs/analiz/pyb3_v52_kosu1/2026-11-27-pyb3-v52-kosu1_donusler.png
- docs/analiz/pyb3_v52_kosu1/2026-11-27-pyb3-v52-kosu1_genel.png
- docs/analiz/pyb3_v52_kosu1/2026-11-27-pyb3-v52-kosu1_yon.png
- docs/analiz/pyb3_v52_kosu1/2026-11-27-pyb3-v52-kosu1_olay1.png
- docs/analiz/pyb3_v52_kosu1/2026-11-27-pyb3-v52-kosu1_olay2.png
