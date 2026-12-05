# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test20

Kaynak: YOGUN bellek kaydi (2297 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 25.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 96, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 6.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 7664 / 14096 mm ilerledi).
Son durum: DUR. Donus 32 (kose 18, duzlukte duzeltme 2, kavsakta 0, ters taraf kipirtisi 1, TERS 4), donuslerde toplam 12.8 sn. Ani teker komut degisimi 128 (5.0/sn).

## Kritik olaylar

### 1. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA  (2.04 - 4.45 sn)
Yer: rota 896 mm: onceki eleman 1 R90S (240 mm geride), sonraki 2 L90S (76 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -97 derece farkli
- geri girdigi yer: rota 600 mm, eleman 34 R90S'den 632 mm sonra (robot arada 296 mm yol gitti)
- robot SAG dondu (-93 derece, 553 ms); burada beklenen eleman 2 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 97/25/79/2
- olaydan once cizgi: -59 ms robotun SOLUNDA 14 mm, -48 ms robotun SOLUNDA 14 mm, -37 ms robotun SOLUNDA 15 mm, -25 ms robotun SOLUNDA 15 mm, -12 ms robotun SOLUNDA 12 mm
- olaydan onceki 3 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SOL tarafindaydi ama robot SAG dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -116 ms T        D/C/E/F  93  94  40  95  komut 1000/ 867  yon    -94 rota    -93 hata   -2  rota   880 mm
    -104 ms T        D/C/E/F  94  96  75  95  komut  824/1000  yon    -95 rota    -93 hata   -2  rota   889 mm
     -93 ms T        D/C/E/F  95  89  91  94  komut  782/1000  yon    -96 rota    -93 hata   -3  rota   895 mm
     -83 ms T        D/C/E/F  97  75  97  94  komut  724/1000  yon    -97 rota    -93 hata   -4  rota   896 mm
     -70 ms T        D/C/E/F 100  58  98  92  komut  678/1000  yon    -98 rota    -93 hata   -4  rota   896 mm
     -59 ms T        D/C/E/F  99  31  99  94  komut  553/1000  yon    -98 rota    -93 hata   -5  rota   896 mm
     -48 ms T        D/C/E/F  98  24 100  94  komut  568/1000  yon    -98 rota    -93 hata   -5  rota   896 mm
     -37 ms T        D/C/E/F  94  17 100  93  komut  586/1000  yon    -98 rota    -93 hata   -5  rota   896 mm
     -25 ms T        D/C/E/F  98  14 100  94  komut  621/1000  yon    -98 rota    -93 hata   -5  rota   896 mm
     -12 ms T        D/C/E/F  96  15 100  89  komut  676/1000  yon    -97 rota    -93 hata   -4  rota   896 mm
      +0 ms SAG_BAS  D/C/E/F  97  25  79   2  komut  880/-1000  yon    -96 rota    -93 hata   -3  rota   896 mm
     +10 ms SAG      D/C/E/F  93  35   3   6  komut  880/-1000  yon    -95 rota    -93 hata   -2  rota   898 mm
     +23 ms SAG      D/C/E/F  96  57  15  56  komut  880/-1000  yon    -94 rota    -93 hata   -1  rota   904 mm
     +33 ms SAG      D/C/E/F  96  90  69  88  komut  880/-1000  yon    -93 rota    -93 hata   -0  rota   910 mm
     +44 ms SAG      D/C/E/F  96 100 100  91  komut  880/   0  yon    -92 rota    -92 hata   +0  rota   914 mm
     +54 ms SAG      D/C/E/F  94 100 100  93  komut  880/   0  yon    -92 rota    -92 hata   +0  rota   917 mm
     +65 ms SAG      D/C/E/F  94 100 100  95  komut  880/   0  yon    -91 rota    -92 hata   +1  rota   921 mm
     +75 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon    -91 rota    -92 hata   +0  rota   924 mm
     +86 ms SAG      D/C/E/F  92 100 100  97  komut  880/   0  yon    -91 rota    -92 hata   +0  rota   926 mm
     +96 ms SAG      D/C/E/F  93 100 100  93  komut  880/   0  yon    -92 rota    -91 hata   -0  rota   930 mm
    +108 ms SAG      D/C/E/F  96 100 100  97  komut  880/   0  yon    -93 rota    -91 hata   -1  rota   934 mm
    +118 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon    -94 rota    -91 hata   -2  rota   937 mm
    +130 ms SAG      D/C/E/F  94 100 100  99  komut  880/   0  yon    -95 rota    -91 hata   -4  rota   941 mm
    +142 ms SAG      D/C/E/F  97 100 100  98  komut  880/   0  yon    -96 rota    -91 hata   -5  rota   943 mm
    +154 ms SAG      D/C/E/F  93 100 100  99  komut  880/   0  yon    -98 rota    -91 hata   -7  rota   947 mm
    +164 ms SAG      D/C/E/F  96 100 100 100  komut  880/   0  yon    -99 rota    -92 hata   -8  rota   949 mm
    +175 ms SAG      D/C/E/F  97  99 100 100  komut  880/   0  yon   -101 rota    -91 hata  -11  rota   954 mm
    +186 ms SAG      D/C/E/F  93  99 100  97  komut  880/   0  yon   -103 rota    -91 hata  -12  rota   957 mm
    +196 ms SAG      D/C/E/F  98 100 100 100  komut  880/   0  yon   -105 rota    -91 hata  -14  rota   960 mm
    +207 ms SAG      D/C/E/F  97 100 100  99  komut  880/   0  yon   -107 rota    -91 hata  -17  rota   963 mm
    +218 ms SAG      D/C/E/F  97  97 100  96  komut  880/   0  yon   -109 rota    -91 hata  -18  rota   965 mm
    +229 ms SAG      D/C/E/F  96  97 100  99  komut  880/   0  yon   -112 rota    -90 hata  -22  rota   969 mm
    +240 ms SAG      D/C/E/F  97  96 100  98  komut  880/   0  yon   -114 rota    -89 hata  -25  rota   973 mm
    +250 ms SAG      D/C/E/F  97  95 100  99  komut  880/   0  yon   -116 rota    -88 hata  -28  rota   976 mm
    +261 ms SAG      D/C/E/F  98  97 100  97  komut  880/   0  yon   -119 rota    -91 hata  -27  rota   971 mm
    +271 ms SAG      D/C/E/F  97  96  98  97  komut  880/   0  yon   -121 rota    -94 hata  -27  rota   965 mm
    +282 ms SAG      D/C/E/F  99  95  98  95  komut  880/   0  yon   -124  (ROTADAN KOPUK)
    +292 ms SAG      D/C/E/F  97  95  98  97  komut  880/   0  yon   -126  (ROTADAN KOPUK)
    +302 ms SAG      D/C/E/F  97  96  98  96  komut  880/   0  yon   -128  (ROTADAN KOPUK)
    +312 ms SAG      D/C/E/F  97  94  98  97  komut  880/   0  yon   -131  (ROTADAN KOPUK)
    +324 ms SAG      D/C/E/F  97  94  98  96  komut  880/   0  yon   -134  (ROTADAN KOPUK)
    +335 ms SAG      D/C/E/F  96  93  99  97  komut  880/   0  yon   -137  (ROTADAN KOPUK)
    +346 ms SAG      D/C/E/F  96  94  99  96  komut  880/   0  yon   -139  (ROTADAN KOPUK)
    +365 ms SAG      D/C/E/F  96  94  99  96  komut  880/   0  yon   -140  (ROTADAN KOPUK)
    +377 ms SAG      D/C/E/F  95  96 100  97  komut  880/   0  yon   -147  (ROTADAN KOPUK)
    +388 ms SAG      D/C/E/F  94  96  99  97  komut  880/   0  yon   -149  (ROTADAN KOPUK)
    +399 ms SAG      D/C/E/F  94  98 100  97  komut  880/   0  yon   -152  (ROTADAN KOPUK)
    +409 ms SAG      D/C/E/F  94  97 100  97  komut  880/   0  yon   -154  (ROTADAN KOPUK)
    +420 ms SAG      D/C/E/F  93 100 100  97  komut  880/   0  yon   -157  (ROTADAN KOPUK)
    +431 ms SAG      D/C/E/F  92 100 100  97  komut  880/   0  yon   -160  (ROTADAN KOPUK)
    +441 ms SAG      D/C/E/F  93 100 100  95  komut  880/   0  yon   -162  (ROTADAN KOPUK)
    +451 ms SAG      D/C/E/F  93 100 100  81  komut  880/   0  yon   -165  (ROTADAN KOPUK)
    +462 ms SAG      D/C/E/F  93 100 100   6  komut  880/   0  yon   -167  (ROTADAN KOPUK)
    +472 ms SAG      D/C/E/F  93 100 100   2  komut  880/   0  yon   -169  (ROTADAN KOPUK)
    +483 ms SAG      D/C/E/F  93 100 100  14  komut  880/   0  yon   -172  (ROTADAN KOPUK)
    +494 ms SAG      D/C/E/F  94 100 100  55  komut  880/   0  yon   -175  (ROTADAN KOPUK)
    +505 ms SAG      D/C/E/F  93 100 100  93  komut  880/   0  yon   -177  (ROTADAN KOPUK)
    +516 ms SAG      D/C/E/F  94 100 100  97  komut  880/   0  yon   -180  (ROTADAN KOPUK)
    +528 ms SAG      D/C/E/F  93 100  98  98  komut  880/   0  yon   -183  (ROTADAN KOPUK)
    +540 ms SAG      D/C/E/F  92 100   9  99  komut  880/   0  yon   -186  (ROTADAN KOPUK)
    +541 ms SAG      D/C/E/F  92 100   9  99  komut  880/   0  yon   -186  (ROTADAN KOPUK)
    +553 ms SAG_BIT  D/C/E/F  92 100   3  95  komut    0/1000  yon   -189  (ROTADAN KOPUK)
    +563 ms T        D/C/E/F  91 100  17  95  komut    0/1000  yon   -191  (ROTADAN KOPUK)
    +573 ms T        D/C/E/F  92 100  64  93  komut    0/1000  yon   -194  (ROTADAN KOPUK)
    +584 ms T        D/C/E/F  93  77 100  95  komut    0/1000  yon   -196  (ROTADAN KOPUK)
    +596 ms T        D/C/E/F  93   6 100  95  komut  220/1000  yon   -198  (ROTADAN KOPUK)
    +609 ms T        D/C/E/F  93   4 100  97  komut  331/1000  yon   -199  (ROTADAN KOPUK)
    +621 ms T        D/C/E/F  94   5 100  96  komut  487/1000  yon   -200  (ROTADAN KOPUK)
    +632 ms T        D/C/E/F 100  13 100  92  komut  597/1000  yon   -200  (ROTADAN KOPUK)
    +642 ms T        D/C/E/F  94  21 100  97  komut  666/1000  yon   -200  (ROTADAN KOPUK)
    +654 ms T        D/C/E/F  99  27 100  93  komut  707/1000  yon   -199  (ROTADAN KOPUK)
    +666 ms T        D/C/E/F  94  28 100  94  komut  740/1000  yon   -199  (ROTADAN KOPUK)
    +677 ms T        D/C/E/F  97  23 100  93  komut  722/1000  yon   -198  (ROTADAN KOPUK)
    +690 ms T        D/C/E/F  99  17 100  92  komut  711/1000  yon   -196  (ROTADAN KOPUK)
    +701 ms T        D/C/E/F  97  10 100  97  komut  657/1000  yon   -195  (ROTADAN KOPUK)
    +714 ms T        D/C/E/F  91   2 100  95  komut  620/1000  yon   -194  (ROTADAN KOPUK)
    +726 ms T        D/C/E/F  95   1 100  96  komut  624/1000  yon   -193  (ROTADAN KOPUK)
    +738 ms T        D/C/E/F  94   1 100  92  komut  654/1000  yon   -192  (ROTADAN KOPUK)
    +750 ms T        D/C/E/F  97   1 100  94  komut  680/1000  yon   -191  (ROTADAN KOPUK)
    +762 ms T        D/C/E/F  95   1 100  93  komut  686/1000  yon   -189  (ROTADAN KOPUK)
    +773 ms T        D/C/E/F  97   6  98  91  komut  743/1000  yon   -188  (ROTADAN KOPUK)
    +783 ms T        D/C/E/F  93  20  98  93  komut  818/1000  yon   -187  (ROTADAN KOPUK)
    +793 ms T        D/C/E/F  95  38  98  91  komut  909/ 970  yon   -185  (ROTADAN KOPUK)
    +806 ms T        D/C/E/F  92  58  94  91  komut 1000/ 853  yon   -184  (ROTADAN KOPUK)
    +818 ms T        D/C/E/F  92  76  87  91  komut 1000/ 773  yon   -182 rota   -181 hata   -1  rota   577 mm
    +830 ms T        D/C/E/F  93  88  68  91  komut 1000/ 658  yon   -181 rota   -181 hata   -0  rota   568 mm
    +843 ms T        D/C/E/F  92  94  46  93  komut 1000/ 571  yon   -180 rota   -181 hata   +1  rota   561 mm
    +855 ms T        D/C/E/F  92  96  15  93  komut 1000/ 442  yon   -179 rota   -181 hata   +2  rota   551 mm
    +866 ms T        D/C/E/F  92  98   6  94  komut 1000/ 466  yon   -179 rota   -181 hata   +2  rota   545 mm
    +878 ms T        D/C/E/F  92  98   2  95  komut 1000/ 488  yon   -178 rota   -181 hata   +2  rota   537 mm
    +892 ms T        D/C/E/F  93 100   1  92  komut 1000/ 521  yon   -178 rota   -181 hata   +2  rota   527 mm
    +904 ms T        D/C/E/F  93 100   2  94  komut 1000/ 572  yon   -179 rota   -181 hata   +2  rota   521 mm
    +916 ms T        D/C/E/F  97 100   3  93  komut 1000/ 572  yon   -179 rota   -181 hata   +2  rota   513 mm
    +928 ms T        D/C/E/F  97 100   3  93  komut 1000/ 602  yon   -180 rota   -181 hata   +1  rota   508 mm
    +940 ms T        D/C/E/F  97 100   3  95  komut 1000/ 603  yon   -180 rota   -181 hata   +0  rota   498 mm
    +951 ms T        D/C/E/F  94 100   9  92  komut 1000/ 665  yon   -181 rota   -181 hata   -1  rota   493 mm
    +962 ms T        D/C/E/F  88 100  19  64  komut 1000/ 666  yon   -182 rota   -181 hata   -1  rota   488 mm
    +974 ms SAG_BAS  D/C/E/F  36  98  30  24  komut  880/-1000  yon   -183 rota   -181 hata   -2  rota   481 mm
    +978 ms SAG_BIT  D/C/E/F   2  48  26  24  komut  940/ 940  yon   -184 rota   -181 hata   -3  rota   478 mm
    +990 ms K        D/C/E/F   4   5   7   2  komut  940/ 940  yon   -185 rota   -181 hata   -4  rota   470 mm
   +1002 ms T        D/C/E/F  46   2   2  20  komut  874/1000  yon   -186 rota   -181 hata   -5  rota   463 mm
   +1012 ms T        D/C/E/F  89  24  11  59  komut  972/ 907  yon   -186 rota   -181 hata   -6  rota   458 mm
   +1025 ms T        D/C/E/F  94  53  57  85  komut  803/1000  yon   -187 rota   -181 hata   -7  rota   449 mm
   +1038 ms T        D/C/E/F  94  34 100  92  komut  486/1000  yon   -188 rota   -181 hata   -7  rota   442 mm
   +1050 ms T        D/C/E/F  97  21 100  92  komut  506/1000  yon   -189 rota   -181 hata   -8  rota   432 mm
   +1063 ms T        D/C/E/F  98  12 100  92  komut  554/1000  yon   -189 rota   -181 hata   -8  rota   424 mm
   +1074 ms T        D/C/E/F 100   7 100  91  komut  570/1000  yon   -189 rota   -181 hata   -8  rota   414 mm
   +1086 ms T        D/C/E/F  94   7 100  96  komut  612/1000  yon   -188 rota   -181 hata   -7  rota   407 mm
   +1097 ms T        D/C/E/F 100   9 100  91  komut  663/1000  yon   -187 rota   -181 hata   -7  rota   400 mm
   +1110 ms T        D/C/E/F  96  15 100  95  komut  735/1000  yon   -186 rota   -181 hata   -6  rota   391 mm
   +1122 ms T        D/C/E/F  97  24 100  92  komut  789/1000  yon   -185 rota   -181 hata   -4  rota   385 mm
   +1134 ms T        D/C/E/F  96  38 100  94  komut  868/1000  yon   -184 rota   -181 hata   -3  rota   375 mm
   +1146 ms T        D/C/E/F  97  73 100  94  komut 1000/ 844  yon   -182 rota   -181 hata   -1  rota   369 mm
   +1169 ms T        D/C/E/F  96  92  73  94  komut 1000/ 561  yon   -180 rota   -181 hata   +1  rota   353 mm
   +1180 ms T        D/C/E/F 100  92  26  92  komut 1000/ 405  yon   -178 rota   -181 hata   +2  rota   347 mm
   +1193 ms T        D/C/E/F  96  95   7  95  komut 1000/ 408  yon   -177 rota   -181 hata   +3  rota   341 mm
   +1205 ms T        D/C/E/F  95  95   2  96  komut 1000/ 462  yon   -176 rota   -181 hata   +4  rota   331 mm
   +1217 ms T        D/C/E/F  94  95   2  97  komut 1000/ 502  yon   -176 rota   -181 hata   +5  rota   323 mm
   +1227 ms T        D/C/E/F  96  97   3  95  komut 1000/ 540  yon   -176 rota   -181 hata   +5  rota   318 mm
   +1240 ms T        D/C/E/F  99  99   2  95  komut 1000/ 555  yon   -176 rota   -181 hata   +4  rota   309 mm
   +1250 ms T        D/C/E/F  96  97   3  95  komut 1000/ 597  yon   -177 rota   -181 hata   +4  rota   303 mm
   +1261 ms T        D/C/E/F 100  97   3  94  komut 1000/ 602  yon   -177 rota   -181 hata   +4  rota   297 mm
   +1272 ms T        D/C/E/F  99  97   3  94  komut 1000/ 628  yon   -178 rota   -181 hata   +3  rota   290 mm
   +1284 ms T        D/C/E/F 100  99   3  94  komut 1000/ 630  yon   -178 rota   -181 hata   +2  rota   281 mm
   +1297 ms T        D/C/E/F  99  99   2  94  komut 1000/ 642  yon   -179 rota   -181 hata   +1  rota   275 mm
   +1307 ms T        D/C/E/F  98 100   2  95  komut 1000/ 644  yon   -180 rota   -181 hata   +0  rota   268 mm
   +1319 ms T        D/C/E/F  98 100   2  95  komut 1000/ 658  yon   -182 rota   -181 hata   -1  rota   260 mm
   +1331 ms T        D/C/E/F  96 100   6  95  komut 1000/ 672  yon   -183 rota   -181 hata   -2  rota   253 mm
   +1342 ms T        D/C/E/F  96 100  33  94  komut 1000/ 839  yon   -184 rota   -181 hata   -3  rota   245 mm
   +1353 ms T        D/C/E/F  95 100  52  93  komut  960/ 919  yon   -185 rota   -181 hata   -4  rota   238 mm
   +1365 ms T        D/C/E/F  95 100  73  92  komut  864/1000  yon   -186 rota   -181 hata   -5  rota   233 mm
   +1375 ms T        D/C/E/F  94  94  93  93  komut  765/1000  yon   -187 rota   -181 hata   -6  rota   226 mm
   +1388 ms T        D/C/E/F  97  75 100  92  komut  659/1000  yon   -188 rota   -181 hata   -7  rota   220 mm
   +1400 ms T        D/C/E/F  98  39 100  91  komut  559/1000  yon   -189 rota   -181 hata   -8  rota   210 mm
   +1413 ms T        D/C/E/F  96  25 100  92  komut  537/1000  yon   -189 rota   -181 hata   -8  rota   203 mm
   +1425 ms T        D/C/E/F  96  15 100  90  komut  542/1000  yon   -189 rota   -181 hata   -9  rota   193 mm
   +1437 ms T        D/C/E/F  94   8 100  91  komut  551/1000  yon   -189 rota   -181 hata   -8  rota   186 mm
   +1448 ms T        D/C/E/F  96   7 100  93  komut  629/1000  yon   -189 rota   -181 hata   -8  rota   177 mm
   +1461 ms T        D/C/E/F  93  11 100  91  komut  678/1000  yon   -188 rota   -181 hata   -7  rota   170 mm
   +1472 ms T        D/C/E/F  94  17 100  91  komut  722/1000  yon   -187 rota   -181 hata   -6  rota   163 mm
   +1485 ms T        D/C/E/F  95  24 100  89  komut  780/1000  yon   -185 rota   -181 hata   -5  rota   155 mm
   +1497 ms T        D/C/E/F  94  53 100  85  komut  938/ 941  yon   -184 rota   -181 hata   -3  rota   147 mm
   +1502 ms SAG_BAS  D/C/E/F  95  53 100  28  komut  880/-1000  yon   -184 rota   -181 hata   -3  rota   145 mm
   +1512 ms SAG      D/C/E/F  91  71  61   3  komut  880/-1000  yon   -182 rota   -181 hata   -2  rota   136 mm
   +1522 ms SAG      D/C/E/F  94  89   7  16  komut  880/-1000  yon   -181 rota   -181 hata   -1  rota   131 mm
   +1532 ms SAG      D/C/E/F  92  98   3  69  komut  880/-1000  yon   -180 rota   -181 hata   +0  rota   124 mm
   +1542 ms SAG      D/C/E/F  93  99  32  89  komut  880/-1000  yon   -179 rota   -181 hata   +1  rota   118 mm
   +1553 ms SAG      D/C/E/F  92 100  88  89  komut  880/   0  yon   -178 rota   -180 hata   +2  rota   116 mm
   +1564 ms SAG      D/C/E/F  92 100 100  92  komut  880/   0  yon   -178 rota   -181 hata   +3  rota   112 mm
   +1575 ms SAG      D/C/E/F  98 100 100  91  komut  880/   0  yon   -178 rota   -180 hata   +3  rota   110 mm
   +1586 ms SAG      D/C/E/F  95 100 100  94  komut  880/   0  yon   -178 rota   -181 hata   +2  rota   107 mm
   +1598 ms SAG      D/C/E/F  99 100 100  95  komut  880/   0  yon   -179 rota   -180 hata   +2  rota   102 mm
   +1609 ms SAG      D/C/E/F  95 100 100  97  komut  880/   0  yon   -179 rota   -181 hata   +1  rota    99 mm
   +1620 ms SAG      D/C/E/F  96  97 100  95  komut  880/   0  yon   -180 rota   -181 hata   +0  rota    95 mm
   +1631 ms SAG      D/C/E/F  99  97 100  98  komut  880/   0  yon   -181 rota   -181 hata   -1  rota    93 mm
   +1641 ms SAG      D/C/E/F  98  97 100  95  komut  880/   0  yon   -183 rota   -181 hata   -1  rota    91 mm
   +1652 ms SAG      D/C/E/F  94  96 100  98  komut  880/   0  yon   -184 rota   -180 hata   -4  rota    84 mm
   +1663 ms SAG      D/C/E/F  96  97 100  97  komut  880/   0  yon   -186 rota   -180 hata   -5  rota    82 mm
   +1673 ms SAG      D/C/E/F  97  97  98  95  komut  880/   0  yon   -187 rota   -180 hata   -7  rota    79 mm
   +1684 ms SAG      D/C/E/F 100  97  99  97  komut  880/   0  yon   -189 rota   -180 hata   -9  rota    75 mm
   +1695 ms SAG      D/C/E/F  96  97  98  98  komut  880/   0  yon   -191 rota   -181 hata  -10  rota    73 mm
   +1706 ms SAG      D/C/E/F  99  97 100  97  komut  880/   0  yon   -193 rota   -180 hata  -12  rota    69 mm
   +1717 ms SAG      D/C/E/F  99  96  99  96  komut  880/   0  yon   -195 rota   -180 hata  -14  rota    65 mm
   +1728 ms SAG      D/C/E/F  98  95  99  96  komut  880/   0  yon   -197 rota   -180 hata  -17  rota    61 mm
   +1738 ms SAG      D/C/E/F 100  95  97  96  komut  880/   0  yon   -199 rota   -180 hata  -19  rota    58 mm
   +1749 ms SAG      D/C/E/F  97  94  99  98  komut  880/   0  yon   -202 rota   -180 hata  -21  rota    55 mm
   +1760 ms SAG      D/C/E/F  96  96  98  97  komut  880/   0  yon   -204 rota   -180 hata  -24  rota    51 mm
   +1770 ms SAG      D/C/E/F  97  95  99  95  komut  880/   0  yon   -206 rota   -180 hata  -26  rota    48 mm
   +1780 ms SAG      D/C/E/F  97  96  96  92  komut  880/   0  yon   -209 rota   -180 hata  -29  rota    44 mm
   +1792 ms SAG      D/C/E/F  96  99  98  96  komut  880/   0  yon   -211 rota   -180 hata  -32  rota    40 mm
   +1803 ms SAG      D/C/E/F  96  98 100  93  komut  880/   0  yon   -214 rota   -186 hata  -28  rota   119 mm
   +1813 ms SAG      D/C/E/F  95 100 100  95  komut  880/   0  yon   -217 rota   -191 hata  -25  rota   178 mm
   +1824 ms SAG      D/C/E/F  95 100 100  94  komut  880/   0  yon   -219  (ROTADAN KOPUK)
   +1835 ms SAG      D/C/E/F  95 100 100  95  komut  880/   0  yon   -222  (ROTADAN KOPUK)
   +1845 ms SAG      D/C/E/F  95 100 100  93  komut  880/   0  yon   -225  (ROTADAN KOPUK)
   +1855 ms SAG      D/C/E/F  95 100 100  93  komut  880/   0  yon   -227  (ROTADAN KOPUK)
   +1865 ms SAG      D/C/E/F  95 100 100  92  komut  880/   0  yon   -229  (ROTADAN KOPUK)
   +1875 ms SAG      D/C/E/F  95 100 100  91  komut  880/   0  yon   -232  (ROTADAN KOPUK)
   +1886 ms SAG      D/C/E/F  95 100 100  92  komut  880/   0  yon   -234  (ROTADAN KOPUK)
   +1896 ms SAG      D/C/E/F  95 100 100  92  komut  880/   0  yon   -237  (ROTADAN KOPUK)
   +1907 ms SAG      D/C/E/F  95 100 100  93  komut  880/   0  yon   -240  (ROTADAN KOPUK)
   +1917 ms SAG      D/C/E/F  96 100 100  92  komut  880/   0  yon   -242  (ROTADAN KOPUK)
   +1929 ms SAG      D/C/E/F  95 100 100  93  komut  880/   0  yon   -245  (ROTADAN KOPUK)
   +1939 ms SAG      D/C/E/F  96 100 100  92  komut  880/   0  yon   -248  (ROTADAN KOPUK)
   +1949 ms SAG      D/C/E/F  97 100 100  92  komut  880/   0  yon   -250  (ROTADAN KOPUK)
   +1959 ms SAG      D/C/E/F  97 100 100  92  komut  880/   0  yon   -253  (ROTADAN KOPUK)
   +1969 ms SAG      D/C/E/F  98 100 100  91  komut  880/   0  yon   -255  (ROTADAN KOPUK)
   +1991 ms SAG      D/C/E/F  97 100 100   2  komut  880/   0  yon   -257  (ROTADAN KOPUK)
   +2001 ms SAG      D/C/E/F  98 100 100   2  komut  880/   0  yon   -263  (ROTADAN KOPUK)
   +2012 ms SAG      D/C/E/F  97 100 100  20  komut  880/   0  yon   -266  (ROTADAN KOPUK)
   +2024 ms SAG      D/C/E/F  98 100 100  64  komut  880/   0  yon   -269 rota   -301 hata  +32  rota  1464 mm
   +2035 ms SAG      D/C/E/F  98 100 100  92  komut  880/   0  yon   -272 rota   -301 hata  +29  rota  1468 mm
   +2045 ms SAG      D/C/E/F  96 100  98  95  komut  880/   0  yon   -274 rota   -301 hata  +27  rota  1471 mm
   +2055 ms SAG      D/C/E/F  97 100  48  95  komut  880/   0  yon   -276 rota   -301 hata  +25  rota  1474 mm
   +2063 ms SAG      D/C/E/F  97 100   6  97  komut  880/   0  yon   -278 rota   -301 hata  +22  rota  1477 mm
   +2073 ms SAG_BIT  D/C/E/F  95  97   1  95  komut    0/1000  yon   -281 rota   -301 hata  +20  rota  1480 mm
   +2083 ms T        D/C/E/F  94  93  18  94  komut    0/1000  yon   -284 rota   -302 hata  +18  rota  1482 mm
   +2093 ms T        D/C/E/F  94  83  64  92  komut    0/1000  yon   -286 rota   -302 hata  +16  rota  1485 mm
   +2103 ms T        D/C/E/F  94  40  95  93  komut    0/1000  yon   -288 rota   -301 hata  +13  rota  1488 mm
   +2113 ms T        D/C/E/F  94   5  98  93  komut    0/1000  yon   -290 rota   -302 hata  +12  rota  1491 mm
   +2125 ms T        D/C/E/F 100   0  98  93  komut  220/1000  yon   -291 rota   -302 hata  +10  rota  1495 mm
   +2136 ms T        D/C/E/F  94   0  98  97  komut  329/1000  yon   -293 rota   -302 hata   +9  rota  1498 mm
   +2148 ms T        D/C/E/F  93   3  98  92  komut  504/1000  yon   -293 rota   -302 hata   +9  rota  1504 mm
   +2159 ms T        D/C/E/F  97  17  99  93  komut  600/1000  yon   -293 rota   -302 hata   +9  rota  1509 mm
   +2171 ms T        D/C/E/F  94  31  98  96  komut  787/1000  yon   -293 rota   -302 hata   +9  rota  1514 mm
   +2183 ms T        D/C/E/F 100  46  97  90  komut  821/1000  yon   -292 rota   -302 hata  +10  rota  1520 mm
   +2195 ms T        D/C/E/F  95  46  96  93  komut  859/1000  yon   -291 rota   -302 hata  +11  rota  1525 mm
   +2206 ms T        D/C/E/F  99  43  95  91  komut  863/1000  yon   -290 rota   -302 hata  +12  rota  1530 mm
   +2219 ms T        D/C/E/F  96  35  97  93  komut  806/1000  yon   -289 rota   -302 hata  +13  rota  1538 mm
   +2231 ms T        D/C/E/F  94  27  98  97  komut  717/1000  yon   -288 rota   -302 hata  +14  rota  1543 mm
   +2243 ms T        D/C/E/F  94  20  94  91  komut  718/1000  yon   -287 rota   -302 hata  +15  rota  1553 mm
   +2253 ms T        D/C/E/F 100  19  99  97  komut  697/1000  yon   -286 rota   -302 hata  +15  rota  1559 mm
   +2265 ms T        D/C/E/F  97  17  99  92  komut  723/1000  yon   -285 rota   -302 hata  +16  rota  1566 mm
   +2275 ms T        D/C/E/F 100  12 100  95  komut  703/1000  yon   -284 rota   -301 hata  +17  rota  1572 mm
   +2286 ms T        D/C/E/F  96   7  99  93  komut  669/1000  yon   -283 rota   -301 hata  +18  rota  1579 mm
   +2298 ms T        D/C/E/F 100   5 100  95  komut  659/1000  yon   -282 rota   -301 hata  +19  rota  1587 mm
   +2309 ms T        D/C/E/F  97   3 100  94  komut  663/1000  yon   -281 rota   -301 hata  +20  rota  1593 mm
   +2321 ms T        D/C/E/F  98   2 100  91  komut  674/1000  yon   -280 rota   -301 hata  +21  rota  1600 mm
   +2333 ms T        D/C/E/F  99   2 100  92  komut  667/1000  yon   -278 rota   -301 hata  +23  rota  1609 mm
   +2344 ms T        D/C/E/F  98   3 100  84  komut  684/1000  yon   -277 rota   -301 hata  +24  rota  1616 mm
   +2349 ms SAG_BAS  D/C/E/F  98   8 100  30  komut  880/-1000  yon   -277 rota   -301 hata  +25  rota  1619 mm
   +2359 ms SAG      D/C/E/F  95  21   3   0  komut  880/-1000  yon   -275 rota   -301 hata  +26  rota  1625 mm
   +2369 ms SAG      D/C/E/F  94  41   0  16  komut  880/-1000  yon   -274 rota   -301 hata  +27  rota  1631 mm
   +2380 ms SAG      D/C/E/F  95  76  36  72  komut  880/-1000  yon   -273 rota   -302 hata  +29  rota  1637 mm
   +2390 ms SAG      D/C/E/F  94 100  94  91  komut  880/   0  yon   -272 rota   -302 hata  +30  rota  1642 mm
   +2401 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   -271 rota   -302 hata  +30  rota  1645 mm
   +2414 ms SAG      D/C/E/F  95 100 100  96  komut  880/   0  yon   -271 rota   -302 hata  +31  rota  1649 mm
   +2424 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   -271 rota   -302 hata  +31  rota  1652 mm
   +2435 ms SAG      D/C/E/F  97 100 100  97  komut  880/   0  yon   -271 rota   -302 hata  +31  rota  1653 mm
   +2446 ms SAG      D/C/E/F  95 100 100  98  komut  880/   0  yon   -271 rota   -302 hata  +30  rota  1659 mm
   +2457 ms SAG      D/C/E/F  97 100 100  98  komut  880/   0  yon   -272 rota   -302 hata  +30  rota  1662 mm
```

### 2. ROTA_ATLAMA + ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (6.48 - 12.90 sn)
Yer: rota 2394 mm: onceki eleman 5 R90C (226 mm geride), sonraki 7 R90C (346 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1472 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan +95 derece farkli
- geri girdigi yer: rota 3976 mm, eleman 9 L90C'den 184 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 1776 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+95 derece, 490 ms); burada beklenen eleman 12 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 3/71/98/93
- olaydan once cizgi: -70 ms robotun SAGINDA 15 mm, -57 ms robotun SAGINDA 16 mm, -47 ms robotun SAGINDA 17 mm, -36 ms robotun SAGINDA 16 mm, -10 ms robotun SAGINDA 16 mm
- TESHIS: cizgi az once robotun SAG tarafindaydi ama robot SOL dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -129 ms T        D/C/E/F  94 100  30  94  komut 1000/ 411  yon   -444 rota   -445 hata   +1  rota  2312 mm
    -116 ms T        D/C/E/F  95 100   6  94  komut 1000/ 340  yon   -442 rota   -446 hata   +4  rota  2321 mm
    -104 ms T        D/C/E/F  93 100   0  95  komut 1000/ 419  yon   -442 rota   -447 hata   +6  rota  2328 mm
     -93 ms T        D/C/E/F  95 100   3  94  komut 1000/ 512  yon   -441 rota   -448 hata   +7  rota  2337 mm
     -81 ms T        D/C/E/F  96 100  13  96  komut 1000/ 594  yon   -441 rota   -449 hata   +8  rota  2344 mm
     -70 ms T        D/C/E/F  94 100  24  93  komut 1000/ 708  yon   -442 rota   -450 hata   +8  rota  2351 mm
     -57 ms T        D/C/E/F  97 100  34  95  komut 1000/ 732  yon   -442 rota   -450 hata   +8  rota  2359 mm
     -47 ms T        D/C/E/F  97 100  38  93  komut 1000/ 773  yon   -443 rota   -450 hata   +7  rota  2365 mm
     -36 ms T        D/C/E/F  97  98  36  95  komut 1000/ 786  yon   -443 rota   -450 hata   +7  rota  2373 mm
     -10 ms T        D/C/E/F  95  96  20  94  komut 1000/ 693  yon   -444 rota   -450 hata   +6  rota  2379 mm
      +0 ms T        D/C/E/F  94  95  13  96  komut 1000/ 684  yon   -446 rota   -450 hata   +4  rota  2394 mm
     +12 ms T        D/C/E/F  68  94   6  95  komut 1000/ 727  yon   -447 rota   -450 hata   +3  rota  2402 mm
     +21 ms SOL_BAS  D/C/E/F  15  84   0  97  komut -1000/ 880  yon   -448 rota   -450 hata   +2  rota  2406 mm
     +31 ms SOL      D/C/E/F   0  32   0  95  komut -1000/ 880  yon   -449 rota   -450 hata   +1  rota  2414 mm
     +42 ms SOL      D/C/E/F  26   5   3  91  komut -1000/ 880  yon   -450 rota   -450 hata   +1  rota  2420 mm
     +52 ms SOL      D/C/E/F  77  48  39  92  komut -1000/ 880  yon   -450 rota   -450 hata   +0  rota  2426 mm
     +62 ms SOL      D/C/E/F  94  88  85  94  komut    0/ 880  yon   -450 rota   -450 hata   -0  rota  2430 mm
     +73 ms SOL      D/C/E/F 100  95  97  94  komut    0/ 880  yon   -451 rota   -450 hata   -0  rota  2434 mm
     +83 ms SOL      D/C/E/F  99  93  98  93  komut    0/ 880  yon   -450 rota   -450 hata   +0  rota  2437 mm
     +94 ms SOL      D/C/E/F 100  96 100  98  komut    0/ 880  yon   -450 rota   -450 hata   +1  rota  2441 mm
    +105 ms SOL      D/C/E/F 100  93  99  94  komut    0/ 880  yon   -449 rota   -450 hata   +1  rota  2444 mm
    +116 ms SOL      D/C/E/F 100  93 100  96  komut    0/ 880  yon   -448 rota   -450 hata   +2  rota  2447 mm
    +127 ms SOL      D/C/E/F  97  97 100  96  komut    0/ 880  yon   -447 rota   -450 hata   +3  rota  2451 mm
    +137 ms SOL      D/C/E/F  95  95  99  96  komut    0/ 880  yon   -446 rota   -450 hata   +4  rota  2454 mm
    +148 ms SOL      D/C/E/F 100  97 100  96  komut    0/ 880  yon   -445 rota   -451 hata   +6  rota  2459 mm
    +159 ms SOL      D/C/E/F  97  99 100  93  komut    0/ 880  yon   -443 rota   -450 hata   +7  rota  2463 mm
    +169 ms SOL      D/C/E/F 100 100  99  92  komut    0/ 880  yon   -441 rota   -450 hata   +9  rota  2466 mm
    +181 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -439 rota   -450 hata  +11  rota  2471 mm
    +191 ms SOL      D/C/E/F  94 100 100  94  komut    0/ 880  yon   -438 rota   -450 hata  +12  rota  2474 mm
    +202 ms SOL      D/C/E/F  99 100 100  92  komut    0/ 880  yon   -435 rota   -450 hata  +15  rota  2478 mm
    +214 ms SOL      D/C/E/F  97 100 100  96  komut    0/ 880  yon   -433 rota   -451 hata  +17  rota  2483 mm
    +225 ms SOL      D/C/E/F  97 100 100  94  komut    0/ 880  yon   -431 rota   -450 hata  +20  rota  2487 mm
    +235 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon   -429 rota   -450 hata  +21  rota  2490 mm
    +245 ms SOL      D/C/E/F  96 100 100  94  komut    0/ 880  yon   -426 rota   -450 hata  +23  rota  2493 mm
    +255 ms SOL      D/C/E/F  98 100 100  92  komut    0/ 880  yon   -424 rota   -451 hata  +27  rota  2498 mm
    +267 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -422 rota   -450 hata  +29  rota  2501 mm
    +279 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon   -419 rota   -447 hata  +28  rota  2566 mm
    +291 ms SOL      D/C/E/F  98 100 100  91  komut    0/ 880  yon   -416 rota   -440 hata  +24  rota  2691 mm
    +301 ms SOL      D/C/E/F  97 100 100  91  komut    0/ 880  yon   -413  (ROTADAN KOPUK)
    +311 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -411  (ROTADAN KOPUK)
    +322 ms SOL      D/C/E/F  96 100 100  92  komut    0/ 880  yon   -408  (ROTADAN KOPUK)
    +332 ms SOL      D/C/E/F 100 100 100  91  komut    0/ 880  yon   -405  (ROTADAN KOPUK)
    +343 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon   -403  (ROTADAN KOPUK)
    +353 ms SOL      D/C/E/F 100 100 100  91  komut    0/ 880  yon   -400  (ROTADAN KOPUK)
    +365 ms SOL      D/C/E/F  99 100 100  92  komut    0/ 880  yon   -397  (ROTADAN KOPUK)
    +376 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -394  (ROTADAN KOPUK)
    +386 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -391  (ROTADAN KOPUK)
    +397 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -388  (ROTADAN KOPUK)
    +407 ms SOL      D/C/E/F  97  99 100  93  komut    0/ 880  yon   -386  (ROTADAN KOPUK)
    +417 ms SOL      D/C/E/F  96  99 100  91  komut    0/ 880  yon   -383 rota   -360 hata  -22  rota  4003 mm
    +427 ms SOL      D/C/E/F  93  97 100  90  komut    0/ 880  yon   -380 rota   -360 hata  -20  rota  4006 mm
    +437 ms SOL      D/C/E/F  60  94 100  91  komut    0/ 880  yon   -377 rota   -360 hata  -17  rota  4010 mm
    +448 ms SOL      D/C/E/F  14  94 100  92  komut    0/ 880  yon   -374 rota   -360 hata  -14  rota  4015 mm
    +458 ms SOL      D/C/E/F  10  94 100  92  komut    0/ 880  yon   -371 rota   -361 hata  -10  rota  4019 mm
    +470 ms SOL      D/C/E/F  56  92 100  92  komut    0/ 880  yon   -368 rota   -360 hata   -8  rota  4022 mm
    +481 ms SOL      D/C/E/F  93  91  98  93  komut    0/ 880  yon   -365 rota   -360 hata   -5  rota  4030 mm
    +491 ms SOL      D/C/E/F  96  90  97  93  komut    0/ 880  yon   -362 rota   -360 hata   -2  rota  4039 mm
    +501 ms SOL      D/C/E/F  97  61  97  93  komut    0/ 880  yon   -359 rota   -360 hata   +1  rota  4051 mm
    +507 ms SOL      D/C/E/F  96  14  97  93  komut    0/ 880  yon   -358 rota   -360 hata   +2  rota  4057 mm
    +518 ms SOL_BIT  D/C/E/F  95   0  94  92  komut 1000/   0  yon   -354 rota   -361 hata   +6  rota  4073 mm
    +531 ms T        D/C/E/F  95  63  92  89  komut 1000/   0  yon   -351 rota   -360 hata   +9  rota  4076 mm
    +541 ms T        D/C/E/F  95  92  77  89  komut 1000/   0  yon   -348 rota   -360 hata  +12  rota  4079 mm
    +552 ms T        D/C/E/F  95  93  24  90  komut 1000/   0  yon   -345 rota   -360 hata  +15  rota  4084 mm
    +564 ms T        D/C/E/F  96  94   1  95  komut 1000/ 220  yon   -343 rota   -360 hata  +17  rota  4089 mm
    +574 ms T        D/C/E/F  99  96   1  93  komut 1000/ 297  yon   -342 rota   -360 hata  +18  rota  4091 mm
    +585 ms T        D/C/E/F  97  97  54  93  komut 1000/ 795  yon   -341 rota   -360 hata  +19  rota  4096 mm
    +598 ms T        D/C/E/F  95  98  74  95  komut 1000/ 843  yon   -341 rota   -360 hata  +20  rota  4101 mm
    +610 ms T        D/C/E/F  98  98  88  91  komut  933/ 946  yon   -340 rota   -360 hata  +20  rota  4106 mm
    +623 ms T        D/C/E/F  96 100  94  89  komut  940/ 939  yon   -341 rota   -360 hata  +20  rota  4113 mm
    +634 ms T        D/C/E/F  95 100  95  79  komut  916/ 963  yon   -341 rota   -360 hata  +19  rota  4118 mm
    +647 ms T        D/C/E/F  96 100  98  71  komut  955/ 924  yon   -341 rota   -360 hata  +19  rota  4125 mm
    +660 ms T        D/C/E/F  97 100  98  56  komut  990/ 889  yon   -342 rota   -360 hata  +19  rota  4135 mm
    +673 ms T        D/C/E/F  94 100 100  48  komut 1000/ 866  yon   -342 rota   -360 hata  +18  rota  4142 mm
    +684 ms T        D/C/E/F  96 100 100  35  komut 1000/ 835  yon   -342 rota   -360 hata  +18  rota  4150 mm
    +689 ms SAG_BAS  D/C/E/F  94 100 100  25  komut  880/-1000  yon   -342 rota   -360 hata  +18  rota  4151 mm
    +699 ms SAG      D/C/E/F  95 100 100  12  komut  880/-1000  yon   -342 rota   -360 hata  +18  rota  4159 mm
    +709 ms SAG      D/C/E/F  94 100 100   3  komut  880/-1000  yon   -343 rota   -360 hata  +18  rota  4164 mm
    +719 ms SAG      D/C/E/F  93 100 100   1  komut  880/-1000  yon   -343 rota   -360 hata  +17  rota  4170 mm
    +729 ms SAG      D/C/E/F  93 100 100   0  komut  880/-1000  yon   -343 rota   -360 hata  +17  rota  4175 mm
    +741 ms SAG      D/C/E/F  98 100 100   0  komut  880/   0  yon   -344 rota   -360 hata  +17  rota  4177 mm
    +753 ms SAG      D/C/E/F  94 100 100   0  komut  880/   0  yon   -344 rota   -361 hata  +17  rota  4177 mm
    +765 ms SAG      D/C/E/F  97 100 100   0  komut  880/   0  yon   -345 rota   -360 hata  +15  rota  4182 mm
    +775 ms SAG      D/C/E/F  97 100 100   0  komut  880/   0  yon   -346 rota   -360 hata  +14  rota  4185 mm
    +786 ms SAG      D/C/E/F  95 100 100   0  komut  880/   0  yon   -347 rota   -360 hata  +14  rota  4188 mm
    +798 ms SAG      D/C/E/F  93 100 100   0  komut  880/   0  yon   -348 rota   -360 hata  +12  rota  4192 mm
    +810 ms SAG      D/C/E/F  97 100 100   0  komut  880/   0  yon   -349 rota   -360 hata  +11  rota  4197 mm
    +820 ms SAG      D/C/E/F  92 100 100   1  komut  880/   0  yon   -350 rota   -360 hata  +10  rota  4200 mm
    +830 ms SAG      D/C/E/F  96 100 100  12  komut  880/   0  yon   -352 rota   -360 hata   +8  rota  4204 mm
    +854 ms SAG      D/C/E/F  96 100 100  12  komut  880/   0  yon   -353 rota   -360 hata   +8  rota  4205 mm
    +865 ms SAG      D/C/E/F  94  98 100  75  komut  880/   0  yon   -357 rota   -361 hata   +4  rota  4215 mm
    +875 ms SAG      D/C/E/F  94  99 100  90  komut  880/   0  yon   -359 rota   -361 hata   +2  rota  4219 mm
    +885 ms SAG      D/C/E/F  94  99 100  97  komut  880/   0  yon   -361 rota   -361 hata   +1  rota  4222 mm
    +897 ms SAG      D/C/E/F  93  99  99  96  komut  880/   0  yon   -363 rota   -362 hata   -1  rota  4225 mm
    +907 ms SAG      D/C/E/F  96  97  65  97  komut  880/   0  yon   -365 rota   -363 hata   -2  rota  4228 mm
    +912 ms SAG      D/C/E/F  96  97  27  96  komut  880/   0  yon   -366 rota   -363 hata   -3  rota  4230 mm
    +923 ms SAG_BIT  D/C/E/F  94  93   0  98  komut    0/1000  yon   -368 rota   -364 hata   -4  rota  4233 mm
    +933 ms T        D/C/E/F  94  95   0  93  komut    0/1000  yon   -370 rota   -365 hata   -5  rota  4235 mm
    +943 ms T        D/C/E/F  93  92   6  98  komut    0/1000  yon   -372 rota   -366 hata   -6  rota  4240 mm
    +955 ms T        D/C/E/F  93  92  39  99  komut    0/1000  yon   -375 rota   -368 hata   -7  rota  4242 mm
    +965 ms T        D/C/E/F  94  80  74  99  komut  713/ 926  yon   -376 rota   -369 hata   -7  rota  4245 mm
    +977 ms T        D/C/E/F  96  54  92  94  komut  542/1000  yon   -377 rota   -370 hata   -7  rota  4248 mm
    +990 ms T        D/C/E/F  96  35  92  92  komut  657/1000  yon   -377 rota   -373 hata   -4  rota  4255 mm
   +1001 ms T        D/C/E/F 100  11  93  91  komut  536/1000  yon   -377 rota   -374 hata   -4  rota  4256 mm
   +1013 ms T        D/C/E/F  94   7  91  93  komut  635/1000  yon   -377 rota   -374 hata   -3  rota  4256 mm
   +1025 ms T        D/C/E/F  95   5  65  84  komut  790/1000  yon   -376 rota   -374 hata   -3  rota  4256 mm
   +1038 ms T        D/C/E/F  99   5  37  63  komut 1000/ 814  yon   -376 rota   -374 hata   -2  rota  4256 mm
   +1043 ms SAG_BAS  D/C/E/F  96   8  37  23  komut  880/-1000  yon   -375 rota   -374 hata   -2  rota  4256 mm
   +1053 ms SAG      D/C/E/F  95  15   5   1  komut  880/-1000  yon   -374 rota   -374 hata   -1  rota  4256 mm
   +1063 ms SAG      D/C/E/F  98  40   0   0  komut  880/-1000  yon   -373 rota   -374 hata   +0  rota  4256 mm
   +1073 ms SAG      D/C/E/F  93  70  28  22  komut  880/-1000  yon   -372 rota   -374 hata   +1  rota  4256 mm
   +1083 ms SAG      D/C/E/F  95  91  66  64  komut  880/-1000  yon   -372 rota   -374 hata   +1  rota  4256 mm
   +1095 ms SAG      D/C/E/F  91  94  95  89  komut  880/   0  yon   -372 rota   -374 hata   +2  rota  4256 mm
   +1105 ms SAG      D/C/E/F  99 100 100  97  komut  880/   0  yon   -372 rota   -374 hata   +2  rota  4256 mm
   +1115 ms SAG      D/C/E/F  94  99  99  95  komut  880/   0  yon   -372 rota   -374 hata   +1  rota  4256 mm
   +1125 ms SAG      D/C/E/F  89 100 100 100  komut  880/   0  yon   -373 rota   -374 hata   +1  rota  4256 mm
   +1135 ms SAG      D/C/E/F  97 100 100 100  komut  880/   0  yon   -373 rota   -373 hata   +0  rota  4256 mm
   +1147 ms SAG      D/C/E/F  90 100 100  97  komut  880/   0  yon   -374 rota   -374 hata   -0  rota  4256 mm
   +1157 ms SAG      D/C/E/F  93 100 100  96  komut  880/   0  yon   -375 rota   -374 hata   -1  rota  4257 mm
   +1168 ms SAG      D/C/E/F  94 100 100  98  komut  880/   0  yon   -376 rota   -376 hata   -0  rota  4261 mm
   +1179 ms SAG      D/C/E/F  89 100 100 100  komut  880/   0  yon   -378 rota   -378 hata   +0  rota  4264 mm
   +1191 ms SAG      D/C/E/F  93 100 100  98  komut  880/   0  yon   -380 rota   -380 hata   +0  rota  4267 mm
   +1202 ms SAG      D/C/E/F  92 100 100  98  komut  880/   0  yon   -382 rota   -382 hata   +0  rota  4270 mm
   +1213 ms SAG      D/C/E/F  92 100 100 100  komut  880/   0  yon   -384 rota   -384 hata   +0  rota  4275 mm
   +1224 ms SAG      D/C/E/F  89 100 100  98  komut  880/   0  yon   -386 rota   -386 hata   +0  rota  4278 mm
   +1235 ms SAG      D/C/E/F  90 100 100 100  komut  880/   0  yon   -388 rota   -388 hata   -0  rota  4280 mm
   +1246 ms SAG      D/C/E/F  90 100 100  95  komut  880/   0  yon   -390 rota   -390 hata   -0  rota  4284 mm
   +1256 ms SAG      D/C/E/F  92 100 100 100  komut  880/   0  yon   -392 rota   -392 hata   -0  rota  4287 mm
   +1266 ms SAG      D/C/E/F  89 100 100  98  komut  880/   0  yon   -394 rota   -393 hata   -1  rota  4290 mm
   +1277 ms SAG      D/C/E/F  89 100 100  99  komut  880/   0  yon   -396 rota   -395 hata   -2  rota  4293 mm
   +1287 ms SAG      D/C/E/F  90 100 100  96  komut  880/   0  yon   -399 rota   -397 hata   -2  rota  4295 mm
   +1298 ms SAG      D/C/E/F  91 100 100  98  komut  880/   0  yon   -401 rota   -401 hata   -0  rota  4304 mm
   +1308 ms SAG      D/C/E/F  93 100 100  97  komut  880/   0  yon   -404 rota   -405 hata   +1  rota  4310 mm
   +1318 ms SAG      D/C/E/F  92 100 100  97  komut  880/   0  yon   -406 rota   -407 hata   +1  rota  4314 mm
   +1329 ms SAG      D/C/E/F  92 100 100  96  komut  880/   0  yon   -409 rota   -409 hata   +0  rota  4317 mm
   +1339 ms SAG      D/C/E/F  93 100 100  96  komut  880/   0  yon   -411 rota   -411 hata   -0  rota  4320 mm
   +1350 ms SAG      D/C/E/F  94 100 100  93  komut  880/   0  yon   -414 rota   -413 hata   -1  rota  4324 mm
   +1362 ms SAG      D/C/E/F  95  98 100  79  komut  880/   0  yon   -417 rota   -415 hata   -2  rota  4327 mm
   +1372 ms SAG      D/C/E/F  94  99 100  47  komut  880/   0  yon   -419 rota   -417 hata   -2  rota  4330 mm
   +1382 ms SAG      D/C/E/F  94  95 100  14  komut  880/   0  yon   -422 rota   -419 hata   -2  rota  4334 mm
   +1392 ms SAG      D/C/E/F  94  94 100   2  komut  880/   0  yon   -424 rota   -423 hata   -1  rota  4342 mm
   +1402 ms SAG      D/C/E/F  94  91 100   3  komut  880/   0  yon   -427 rota   -426 hata   -1  rota  4346 mm
   +1412 ms SAG      D/C/E/F  94  93 100  25  komut  880/   0  yon   -429 rota   -430 hata   +0  rota  4352 mm
   +1424 ms SAG      D/C/E/F  94  91 100  62  komut  880/   0  yon   -432 rota   -432 hata   -0  rota  4356 mm
   +1434 ms SAG      D/C/E/F  94  91  96  91  komut  880/   0  yon   -434 rota   -434 hata   -1  rota  4359 mm
   +1446 ms SAG      D/C/E/F  93  90  80  95  komut  880/   0  yon   -437 rota   -437 hata   -1  rota  4366 mm
   +1451 ms SAG      D/C/E/F  93  90  43  95  komut  880/   0  yon   -438 rota   -438 hata   -0  rota  4368 mm
   +1461 ms SAG_BIT  D/C/E/F  90  88   9  95  komut  150/1000  yon   -441 rota   -441 hata   -0  rota  4374 mm
   +1474 ms T        D/C/E/F  89  87   1  92  komut  150/1000  yon   -444 rota   -444 hata   -0  rota  4382 mm
   +1484 ms T        D/C/E/F  87  88   1  92  komut  150/1000  yon   -446 rota   -446 hata   -0  rota  4388 mm
   +1494 ms T        D/C/E/F  89  87  29  91  komut  150/1000  yon   -449 rota   -448 hata   -1  rota  4394 mm
   +1504 ms T        D/C/E/F  89  84  91  91  komut  150/1000  yon   -450 rota   -449 hata   -1  rota  4400 mm
   +1515 ms T        D/C/E/F  96  67  96  93  komut  528/1000  yon   -451 rota   -450 hata   -2  rota  4408 mm
   +1526 ms T        D/C/E/F  90  43  96  92  komut  519/1000  yon   -452 rota   -450 hata   -2  rota  4414 mm
   +1538 ms T        D/C/E/F  92  28  99  93  komut  520/1000  yon   -453 rota   -450 hata   -3  rota  4418 mm
   +1551 ms T        D/C/E/F  96  16  98  91  komut  587/1000  yon   -453 rota   -450 hata   -3  rota  4423 mm
   +1561 ms T        D/C/E/F  91  16 100  95  komut  631/1000  yon   -453 rota   -450 hata   -3  rota  4428 mm
   +1573 ms T        D/C/E/F  97  19  99  91  komut  660/1000  yon   -452 rota   -450 hata   -2  rota  4436 mm
   +1585 ms T        D/C/E/F  93  27 100  93  komut  756/1000  yon   -451 rota   -450 hata   -1  rota  4465 mm
   +1598 ms T        D/C/E/F  97  37 100  90  komut  864/1000  yon   -450 rota   -450 hata   -0  rota  4640 mm
   +1610 ms T        D/C/E/F  95  74 100  91  komut  992/ 887  yon   -449 rota   -450 hata   +1  rota  4770 mm
   +1622 ms T        D/C/E/F  94  91  91  93  komut 1000/ 760  yon   -448 rota   -450 hata   +2  rota  4854 mm
   +1634 ms T        D/C/E/F  95 100  75  92  komut 1000/ 645  yon   -447 rota   -450 hata   +3  rota  4860 mm
   +1647 ms T        D/C/E/F  95 100  54  95  komut 1000/ 546  yon   -446 rota   -450 hata   +4  rota  4868 mm
   +1658 ms T        D/C/E/F  94 100  34  92  komut 1000/ 548  yon   -445 rota   -450 hata   +5  rota  4875 mm
   +1684 ms T        D/C/E/F  97 100   8  93  komut 1000/ 464  yon   -445 rota   -450 hata   +5  rota  4881 mm
   +1695 ms T        D/C/E/F  94 100   5  93  komut 1000/ 524  yon   -445 rota   -450 hata   +6  rota  4897 mm
   +1706 ms T        D/C/E/F  94 100   4  95  komut 1000/ 580  yon   -445 rota   -450 hata   +5  rota  4904 mm
   +1718 ms T        D/C/E/F  92 100   5  98  komut 1000/ 625  yon   -445 rota   -450 hata   +5  rota  4912 mm
   +1730 ms T        D/C/E/F  94 100   4  96  komut 1000/ 647  yon   -446 rota   -450 hata   +4  rota  4919 mm
   +1742 ms T        D/C/E/F  95 100   5  98  komut 1000/ 663  yon   -447 rota   -450 hata   +3  rota  4925 mm
   +1753 ms T        D/C/E/F  93 100   5  96  komut 1000/ 671  yon   -448 rota   -450 hata   +2  rota  4932 mm
   +1765 ms T        D/C/E/F  92 100  14  96  komut 1000/ 713  yon   -450 rota   -450 hata   +1  rota  4939 mm
   +1776 ms T        D/C/E/F  93  98  27  96  komut 1000/ 796  yon   -451 rota   -450 hata   -1  rota  4945 mm
   +1788 ms T        D/C/E/F  93  96  42  96  komut  988/ 891  yon   -452 rota   -450 hata   -2  rota  4953 mm
   +1800 ms T        D/C/E/F  94  94  62  96  komut  842/1000  yon   -453 rota   -450 hata   -3  rota  4959 mm
   +1811 ms T        D/C/E/F  92  91  82  96  komut  798/1000  yon   -454 rota   -451 hata   -4  rota  4965 mm
   +1823 ms T        D/C/E/F  95  79 100  95  komut  696/1000  yon   -455 rota   -450 hata   -5  rota  4975 mm
   +1833 ms T        D/C/E/F  97  44 100  96  komut  570/1000  yon   -456 rota   -451 hata   -6  rota  4982 mm
   +1845 ms T        D/C/E/F  93  33 100  96  komut  570/1000  yon   -457 rota   -451 hata   -6  rota  4989 mm
   +1857 ms T        D/C/E/F  97  25 100  94  komut  569/1000  yon   -457 rota   -451 hata   -6  rota  4998 mm
   +1868 ms T        D/C/E/F  95  19 100  95  komut  595/1000  yon   -457 rota   -451 hata   -6  rota  5007 mm
   +1881 ms T        D/C/E/F  96  18 100  98  komut  647/1000  yon   -456 rota   -451 hata   -6  rota  5014 mm
   +1893 ms T        D/C/E/F  96  23 100  97  komut  706/1000  yon   -456 rota   -450 hata   -5  rota  5023 mm
   +1905 ms T        D/C/E/F  97  30 100  96  komut  767/1000  yon   -455 rota   -450 hata   -4  rota  5030 mm
   +1917 ms T        D/C/E/F  98  40 100  96  komut  839/1000  yon   -454 rota   -450 hata   -3  rota  5040 mm
   +1928 ms T        D/C/E/F  95  54  97  94  komut  938/ 941  yon   -453 rota   -450 hata   -2  rota  5046 mm
   +1940 ms T        D/C/E/F  98  71  96  95  komut 1000/ 865  yon   -452 rota   -450 hata   -1  rota  5053 mm
   +1950 ms T        D/C/E/F  97  84  86  93  komut 1000/ 746  yon   -451 rota   -450 hata   -0  rota  5060 mm
   +1962 ms T        D/C/E/F  97  95  68  95  komut 1000/ 633  yon   -449 rota   -450 hata   +1  rota  5069 mm
   +1974 ms T        D/C/E/F  98  98  45  95  komut 1000/ 543  yon   -448 rota   -450 hata   +2  rota  5075 mm
   +1986 ms T        D/C/E/F  97  97  10  98  komut 1000/ 446  yon   -448 rota   -450 hata   +3  rota  5085 mm
   +1999 ms T        D/C/E/F  96  98   3  97  komut 1000/ 441  yon   -447 rota   -450 hata   +3  rota  5092 mm
   +2010 ms T        D/C/E/F  96 100   2  96  komut 1000/ 494  yon   -447 rota   -450 hata   +3  rota  5099 mm
   +2022 ms T        D/C/E/F  99 100   3  95  komut 1000/ 550  yon   -447 rota   -450 hata   +3  rota  5108 mm
   +2034 ms T        D/C/E/F 100 100   3  94  komut 1000/ 597  yon   -447 rota   -450 hata   +3  rota  5114 mm
   +2045 ms T        D/C/E/F  96 100   3  93  komut 1000/ 614  yon   -448 rota   -450 hata   +2  rota  5120 mm
   +2057 ms T        D/C/E/F  96 100   3  94  komut 1000/ 635  yon   -449 rota   -450 hata   +1  rota  5128 mm
   +2069 ms T        D/C/E/F  95 100   3  93  komut 1000/ 647  yon   -450 rota   -450 hata   +0  rota  5191 mm
   +2080 ms T        D/C/E/F  94 100   5  95  komut 1000/ 668  yon   -451 rota   -450 hata   -1  rota  5250 mm
   +2092 ms T        D/C/E/F  95 100  13  94  komut 1000/ 703  yon   -452 rota   -450 hata   -2  rota  5287 mm
   +2103 ms T        D/C/E/F  93 100  25  93  komut 1000/ 791  yon   -453 rota   -450 hata   -3  rota  5293 mm
   +2116 ms T        D/C/E/F  92 100  41  92  komut 1000/ 857  yon   -454 rota   -450 hata   -4  rota  5300 mm
   +2128 ms T        D/C/E/F  94  99  59  93  komut  927/ 952  yon   -455 rota   -450 hata   -5  rota  5309 mm
   +2138 ms T        D/C/E/F  92  89  99  94  komut  712/1000  yon   -456 rota   -450 hata   -6  rota  5315 mm
   +2150 ms T        D/C/E/F  93  70 100  93  komut  633/1000  yon   -457 rota   -450 hata   -7  rota  5323 mm
   +2162 ms T        D/C/E/F  96  50 100  92  komut  619/1000  yon   -458 rota   -450 hata   -8  rota  5333 mm
   +2175 ms T        D/C/E/F  92  36 100  91  komut  601/1000  yon   -458 rota   -450 hata   -8  rota  5340 mm
   +2188 ms T        D/C/E/F  95  17 100  92  komut  542/1000  yon   -458 rota   -450 hata   -8  rota  5349 mm
   +2200 ms T        D/C/E/F  93  14 100  96  komut  575/1000  yon   -458 rota   -450 hata   -8  rota  5355 mm
   +2210 ms T        D/C/E/F  95  12 100  95  komut  636/1000  yon   -458 rota   -450 hata   -8  rota  5364 mm
   +2223 ms T        D/C/E/F  92  14 100  95  komut  685/1000  yon   -457 rota   -450 hata   -7  rota  5371 mm
   +2235 ms T        D/C/E/F  95  21 100  93  komut  756/1000  yon   -456 rota   -450 hata   -6  rota  5377 mm
   +2247 ms T        D/C/E/F  94  58 100  92  komut  954/ 925  yon   -455 rota   -450 hata   -5  rota  5387 mm
   +2259 ms T        D/C/E/F  93  83 100  92  komut 1000/ 741  yon   -454 rota   -450 hata   -3  rota  5393 mm
   +2271 ms T        D/C/E/F  95  98  67  92  komut 1000/ 538  yon   -452 rota   -450 hata   -2  rota  5399 mm
   +2283 ms T        D/C/E/F  93  97   4  93  komut 1000/ 340  yon   -451 rota   -450 hata   -1  rota  5409 mm
   +2295 ms T        D/C/E/F  98  97   6  93  komut 1000/ 374  yon   -450 rota   -450 hata   +0  rota  5416 mm
   +2307 ms T        D/C/E/F  97 100  34  76  komut 1000/ 584  yon   -449 rota   -450 hata   +1  rota  5426 mm
   +2315 ms SAG_BAS  D/C/E/F  93  96  80  23  komut  880/-1000  yon   -448 rota   -450 hata   +2  rota  5429 mm
   +2326 ms SAG      D/C/E/F  96  95 100   2  komut  880/-1000  yon   -448 rota   -450 hata   +2  rota  5439 mm
   +2336 ms SAG      D/C/E/F  92  93 100   7  komut  880/-1000  yon   -448 rota   -450 hata   +2  rota  5445 mm
   +2347 ms SAG      D/C/E/F  96  95 100  44  komut  880/-1000  yon   -449 rota   -450 hata   +2  rota  5449 mm
   +2359 ms SAG      D/C/E/F  94  93  98  79  komut  880/   0  yon   -449 rota   -450 hata   +1  rota  5452 mm
   +2372 ms SAG      D/C/E/F  98  97 100  96  komut  880/   0  yon   -450 rota   -450 hata   +1  rota  5454 mm
   +2383 ms SAG      D/C/E/F  94  96 100 100  komut  880/   0  yon   -451 rota   -451 hata   +0  rota  5458 mm
   +2394 ms SAG      D/C/E/F  99  97 100  94  komut  880/   0  yon   -452 rota   -452 hata   +0  rota  5464 mm
   +2405 ms SAG      D/C/E/F  97  98 100 100  komut  880/   0  yon   -453 rota   -453 hata   +0  rota  5472 mm
   +2416 ms SAG      D/C/E/F  95  94  99  96  komut  880/   0  yon   -454 rota   -454 hata   -0  rota  5476 mm
   +2427 ms SAG      D/C/E/F  98  94 100  97  komut  880/   0  yon   -456 rota   -455 hata   -1  rota  5478 mm
   +2438 ms SAG      D/C/E/F  96  96 100  95  komut  880/   0  yon   -457 rota   -456 hata   -1  rota  5482 mm
   +2450 ms SAG      D/C/E/F 100  96  99  93  komut  880/   0  yon   -459 rota   -460 hata   +1  rota  5490 mm
   +2462 ms SAG      D/C/E/F  97  94 100  99  komut  880/   0  yon   -461 rota   -462 hata   +2  rota  5497 mm
   +2484 ms SAG      D/C/E/F  98  97 100  95  komut  880/   0  yon   -462 rota   -464 hata   +2  rota  5498 mm
   +2495 ms SAG      D/C/E/F  97  98  98  89  komut  880/   0  yon   -467 rota   -468 hata   +1  rota  5508 mm
   +2505 ms SAG      D/C/E/F  92  98 100  97  komut  880/   0  yon   -469 rota   -469 hata   +1  rota  5511 mm
   +2515 ms SAG      D/C/E/F  94  99 100  91  komut  880/   0  yon   -471 rota   -471 hata   +0  rota  5513 mm
   +2525 ms SAG      D/C/E/F  93 100 100  94  komut  880/   0  yon   -473 rota   -473 hata   -0  rota  5518 mm
   +2535 ms SAG      D/C/E/F  93 100 100  95  komut  880/   0  yon   -475 rota   -475 hata   -0  rota  5520 mm
   +2545 ms SAG      D/C/E/F  93 100 100  94  komut  880/   0  yon   -477 rota   -476 hata   -1  rota  5524 mm
   +2557 ms SAG      D/C/E/F  94 100 100  90  komut  880/   0  yon   -480 rota   -479 hata   -2  rota  5527 mm
   +2568 ms SAG      D/C/E/F  92 100 100  96  komut  880/   0  yon   -483 rota   -481 hata   -2  rota  5530 mm
   +2581 ms SAG      D/C/E/F  93 100 100  95  komut  880/   0  yon   -486 rota   -483 hata   -3  rota  5534 mm
   +2591 ms SAG      D/C/E/F  93 100 100  93  komut  880/   0  yon   -488 rota   -486 hata   -2  rota  5540 mm
   +2602 ms SAG      D/C/E/F  92 100 100  95  komut  880/   0  yon   -491 rota   -490 hata   -1  rota  5546 mm
   +2612 ms SAG      D/C/E/F  92 100 100  93  komut  880/   0  yon   -493 rota   -493 hata   -0  rota  5552 mm
   +2622 ms SAG      D/C/E/F  93 100 100  95  komut  880/   0  yon   -496 rota   -495 hata   -1  rota  5555 mm
   +2632 ms SAG      D/C/E/F  93 100 100  92  komut  880/   0  yon   -498 rota   -497 hata   -2  rota  5558 mm
   +2642 ms SAG      D/C/E/F  93 100 100  89  komut  880/   0  yon   -501 rota   -499 hata   -2  rota  5562 mm
   +2653 ms SAG      D/C/E/F  94 100 100  68  komut  880/   0  yon   -503 rota   -502 hata   -1  rota  5568 mm
   +2663 ms SAG      D/C/E/F  94 100 100  40  komut  880/   0  yon   -506 rota   -506 hata   +0  rota  5574 mm
   +2674 ms SAG      D/C/E/F  95 100 100  12  komut  880/   0  yon   -508 rota   -508 hata   +0  rota  5578 mm
   +2685 ms SAG      D/C/E/F  94 100 100   3  komut  880/   0  yon   -511 rota   -511 hata   -1  rota  5582 mm
   +2695 ms SAG      D/C/E/F  94 100 100   4  komut  880/   0  yon   -513 rota   -512 hata   -1  rota  5585 mm
   +2705 ms SAG      D/C/E/F  96 100 100  23  komut  880/   0  yon   -516 rota   -514 hata   -2  rota  5588 mm
   +2717 ms SAG      D/C/E/F  96 100 100  88  komut  880/   0  yon   -519 rota   -516 hata   -2  rota  5592 mm
   +2727 ms SAG      D/C/E/F  95 100 100  93  komut  880/   0  yon   -521 rota   -520 hata   -1  rota  5598 mm
   +2737 ms SAG      D/C/E/F  94 100  73  93  komut  880/   0  yon   -523 rota   -524 hata   +0  rota  5604 mm
   +2743 ms SAG      D/C/E/F  94 100  36  93  komut  880/   0  yon   -525 rota   -526 hata   +1  rota  5608 mm
   +2753 ms SAG_BIT  D/C/E/F  94  97   6  94  komut    0/1000  yon   -527 rota   -528 hata   +0  rota  5611 mm
   +2763 ms T        D/C/E/F  93  95   3  91  komut    0/1000  yon   -530 rota   -529 hata   -1  rota  5614 mm
   +2773 ms T        D/C/E/F  93  93   7  91  komut    0/1000  yon   -532 rota   -531 hata   -1  rota  5618 mm
   +2785 ms T        D/C/E/F  93  91  35  92  komut    0/1000  yon   -535 rota   -535 hata   +0  rota  5630 mm
   +2795 ms T        D/C/E/F  94  89  68  92  komut    0/1000  yon   -536 rota   -537 hata   +0  rota  5633 mm
   +2806 ms T        D/C/E/F 100  78  91  92  komut  635/1000  yon   -537 rota   -538 hata   +0  rota  5637 mm
   +2818 ms T        D/C/E/F  94  61  95  92  komut  591/1000  yon   -538 rota   -538 hata   +0  rota  5641 mm
   +2829 ms T        D/C/E/F  97  51  95  91  komut  653/1000  yon   -538 rota   -539 hata   +0  rota  5644 mm
   +2842 ms T        D/C/E/F  91  48  95  92  komut  769/1000  yon   -538 rota   -540 hata   +1  rota  5652 mm
   +2852 ms T        D/C/E/F  97  52  92  88  komut  823/1000  yon   -538 rota   -540 hata   +2  rota  5656 mm
   +2865 ms T        D/C/E/F  94  63  92  90  komut  911/ 968  yon   -538 rota   -540 hata   +2  rota  5661 mm
   +2875 ms T        D/C/E/F  91  75  89  90  komut 1000/ 833  yon   -537 rota   -540 hata   +3  rota  5667 mm
   +2888 ms T        D/C/E/F  92  87  52  89  komut 1000/ 550  yon   -536 rota   -541 hata   +4  rota  5675 mm
   +2900 ms T        D/C/E/F  90  90  24  93  komut 1000/ 461  yon   -535 rota   -540 hata   +6  rota  5681 mm
   +2911 ms T        D/C/E/F  96  93   3  92  komut 1000/ 404  yon   -534 rota   -540 hata   +6  rota  5687 mm
   +2921 ms T        D/C/E/F  92  93   1  93  komut 1000/ 468  yon   -533 rota   -540 hata   +7  rota  5693 mm
   +2933 ms T        D/C/E/F  96  94   3  89  komut 1000/ 515  yon   -533 rota   -540 hata   +7  rota  5698 mm
   +2946 ms T        D/C/E/F  93  96  54  70  komut 1000/ 818  yon   -533 rota   -540 hata   +7  rota  5707 mm
   +2949 ms SAG_BAS  D/C/E/F  93  97  54  31  komut  880/-1000  yon   -533 rota   -540 hata   +7  rota  5708 mm
   +2960 ms SAG      D/C/E/F  90  96  81   7  komut  880/-1000  yon   -533 rota   -540 hata   +7  rota  5715 mm
   +2970 ms SAG      D/C/E/F  91  97  93   2  komut  880/-1000  yon   -533 rota   -540 hata   +7  rota  5720 mm
   +2980 ms SAG      D/C/E/F  91 100  96   5  komut  880/-1000  yon   -534 rota   -540 hata   +6  rota  5724 mm
   +2990 ms SAG      D/C/E/F  96 100  98  26  komut  880/-1000  yon   -535 rota   -540 hata   +6  rota  5727 mm
   +3000 ms SAG      D/C/E/F  97 100  99  54  komut  880/   0  yon   -535 rota   -540 hata   +5  rota  5754 mm
   +3010 ms SAG      D/C/E/F  97 100 100  74  komut  880/   0  yon   -536 rota   -541 hata   +4  rota  5780 mm
   +3021 ms SAG      D/C/E/F  94 100 100  88  komut  880/   0  yon   -538 rota   -540 hata   +3  rota  5858 mm
   +3032 ms SAG      D/C/E/F  98 100 100  94  komut  880/   0  yon   -539 rota   -540 hata   +1  rota  5936 mm
   +3044 ms SAG      D/C/E/F 100 100 100  93  komut  880/   0  yon   -541 rota   -541 hata   -0  rota  6071 mm
   +3054 ms SAG      D/C/E/F  94 100 100  95  komut  880/   0  yon   -542 rota   -541 hata   -1  rota  6153 mm
   +3064 ms SAG      D/C/E/F  99 100 100  89  komut  880/   0  yon   -544 rota   -542 hata   -2  rota  6156 mm
   +3074 ms SAG      D/C/E/F  97 100 100  96  komut  880/   0  yon   -546 rota   -543 hata   -2  rota  6159 mm
   +3087 ms SAG      D/C/E/F  98 100 100  93  komut  880/   0  yon   -548 rota   -546 hata   -2  rota  6162 mm
   +3099 ms SAG      D/C/E/F  97 100 100  96  komut  880/   0  yon   -550 rota   -548 hata   -2  rota  6165 mm
   +3110 ms SAG      D/C/E/F  97 100 100  98  komut  880/   0  yon   -552 rota   -552 hata   -1  rota  6169 mm
   +3122 ms SAG      D/C/E/F  97 100 100  95  komut  880/   0  yon   -555 rota   -556 hata   +2  rota  6173 mm
   +3134 ms SAG      D/C/E/F  96 100 100  97  komut  880/   0  yon   -557 rota   -561 hata   +3  rota  6176 mm
   +3146 ms SAG      D/C/E/F  96 100 100  96  komut  880/   0  yon   -560 rota   -560 hata   +0  rota  6176 mm
   +3157 ms SAG      D/C/E/F  97 100 100  95  komut  880/   0  yon   -563 rota   -561 hata   -2  rota  6176 mm
   +3167 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon   -565 rota   -564 hata   -1  rota  6178 mm
   +3177 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon   -568 rota   -569 hata   +1  rota  6181 mm
   +3187 ms SAG      D/C/E/F  95 100 100  92  komut  880/   0  yon   -570 rota   -574 hata   +4  rota  6184 mm
   +3199 ms SAG      D/C/E/F  94 100 100  87  komut  880/   0  yon   -573 rota   -574 hata   +1  rota  6184 mm
   +3209 ms SAG      D/C/E/F  94  99 100  73  komut  880/   0  yon   -576 rota   -574 hata   -2  rota  6184 mm
   +3219 ms SAG      D/C/E/F  94  96 100  55  komut  880/   0  yon   -578 rota   -579 hata   +1  rota  6187 mm
   +3229 ms SAG      D/C/E/F  94  94 100  33  komut  880/   0  yon   -581 rota   -585 hata   +4  rota  6190 mm
   +3239 ms SAG      D/C/E/F  93  94 100  12  komut  880/   0  yon   -583 rota   -588 hata   +6  rota  6192 mm
   +3251 ms SAG      D/C/E/F  93  94 100   3  komut  880/   0  yon   -586 rota   -589 hata   +3  rota  6192 mm
   +3261 ms SAG      D/C/E/F  92  92 100   3  komut  880/   0  yon   -588 rota   -588 hata   +0  rota  6192 mm
   +3271 ms SAG      D/C/E/F  92  91  99   6  komut  880/   0  yon   -591 rota   -588 hata   -2  rota  6192 mm
   +3283 ms SAG      D/C/E/F  92  91  95  26  komut  880/   0  yon   -594 rota   -589 hata   -5  rota  6192 mm
   +3294 ms SAG      D/C/E/F  92  93  82  85  komut  880/   0  yon   -596 rota   -593 hata   -3  rota  6195 mm
   +3304 ms SAG      D/C/E/F  94  93  59  93  komut  880/   0  yon   -599 rota   -598 hata   -1  rota  6198 mm
   +3323 ms SAG      D/C/E/F  94  93  34  93  komut  880/   0  yon   -600 rota   -599 hata   -1  rota  6198 mm
   +3328 ms SAG      D/C/E/F  94  93  34  93  komut  880/   0  yon   -600 rota   -599 hata   -1  rota  6198 mm
   +3338 ms SAG_BIT  D/C/E/F  94  95   1  95  komut  150/1000  yon   -607 rota   -604 hata   -3  rota  6201 mm
   +3349 ms T        D/C/E/F  93  94   5  92  komut  150/1000  yon   -610 rota   -608 hata   -1  rota  6204 mm
   +3361 ms T        D/C/E/F  93  93  28  92  komut  150/1000  yon   -613 rota   -613 hata   +1  rota  6207 mm
   +3371 ms T        D/C/E/F  94  84  59  93  komut  150/1000  yon   -615 rota   -616 hata   +1  rota  6208 mm
   +3381 ms T        D/C/E/F  98  67  86  92  komut  514/1000  yon   -616 rota   -615 hata   -1  rota  6208 mm
   +3393 ms T        D/C/E/F  98  51  95  92  komut  474/1000  yon   -618 rota   -615 hata   -2  rota  6208 mm
   +3404 ms T        D/C/E/F  93  37  95  92  komut  575/1000  yon   -619 rota   -615 hata   -4  rota  6208 mm
   +3416 ms T        D/C/E/F  96  30  95  90  komut  602/1000  yon   -619 rota   -615 hata   -4  rota  6208 mm
   +3429 ms T        D/C/E/F  95  30  96  93  komut  657/1000  yon   -619 rota   -615 hata   -4  rota  6208 mm
   +3442 ms T        D/C/E/F  94  35  97  90  komut  735/1000  yon   -619 rota   -615 hata   -4  rota  6208 mm
   +3453 ms T        D/C/E/F  99  43  98  91  komut  796/1000  yon   -618 rota   -615 hata   -4  rota  6208 mm
   +3466 ms T        D/C/E/F  99  56  96  88  komut  911/ 968  yon   -618 rota   -615 hata   -3  rota  6208 mm
   +3478 ms T        D/C/E/F  96  73  93  86  komut  989/ 890  yon   -617 rota   -615 hata   -2  rota  6208 mm
   +3491 ms T        D/C/E/F  92  98  60  90  komut 1000/ 537  yon   -616 rota   -615 hata   -1  rota  6208 mm
   +3503 ms T        D/C/E/F  92 100  36  93  komut 1000/ 533  yon   -615 rota   -615 hata   -0  rota  6208 mm
   +3514 ms T        D/C/E/F  91 100  15  95  komut 1000/ 467  yon   -614 rota   -615 hata   +0  rota  6208 mm
   +3524 ms T        D/C/E/F  97 100   3  89  komut 1000/ 465  yon   -614 rota   -615 hata   +1  rota  6208 mm
   +3536 ms T        D/C/E/F  89 100   3  96  komut 1000/ 520  yon   -614 rota   -615 hata   +1  rota  6208 mm
   +3547 ms T        D/C/E/F  94 100   4  91  komut 1000/ 546  yon   -614 rota   -615 hata   +1  rota  6208 mm
   +3559 ms T        D/C/E/F  89 100   8  95  komut 1000/ 585  yon   -614 rota   -615 hata   +1  rota  6208 mm
   +3571 ms T        D/C/E/F  91 100  15  91  komut 1000/ 622  yon   -615 rota   -615 hata   +0  rota  6208 mm
   +3584 ms T        D/C/E/F  91 100  24  90  komut 1000/ 716  yon   -615 rota   -615 hata   -0  rota  6208 mm
   +3596 ms T        D/C/E/F  90 100  35  93  komut 1000/ 797  yon   -616 rota   -615 hata   -1  rota  6208 mm
   +3608 ms T        D/C/E/F  90 100  36  92  komut 1000/ 780  yon   -617 rota   -615 hata   -2  rota  6208 mm
   +3618 ms T        D/C/E/F  90 100  37  94  komut 1000/ 793  yon   -618 rota   -615 hata   -3  rota  6208 mm
   +3630 ms T        D/C/E/F  90 100  35  95  komut 1000/ 786  yon   -619 rota   -621 hata   +2  rota  6214 mm
   +3643 ms T        D/C/E/F  90 100  31  96  komut 1000/ 771  yon   -620 rota   -623 hata   +3  rota  6216 mm
   +3655 ms T        D/C/E/F  92  99  16  95  komut 1000/ 698  yon   -621 rota   -623 hata   +2  rota  6216 mm
   +3666 ms T        D/C/E/F  93 100   8  95  komut 1000/ 608  yon   -622 rota   -623 hata   +1  rota  6216 mm
   +3679 ms T        D/C/E/F  94 100   4  93  komut 1000/ 612  yon   -623 rota   -623 hata   -0  rota  6216 mm
   +3692 ms T        D/C/E/F  94  98   3  94  komut 1000/ 633  yon   -624 rota   -626 hata   +2  rota  6221 mm
   +3703 ms T        D/C/E/F  93  97   3  94  komut 1000/ 630  yon   -625 rota   -629 hata   +4  rota  6228 mm
   +3715 ms T        D/C/E/F  94  96  17  95  komut 1000/ 720  yon   -626 rota   -631 hata   +5  rota  6236 mm
   +3726 ms T        D/C/E/F  94  94  41  95  komut 1000/ 855  yon   -626 rota   -631 hata   +5  rota  6242 mm
   +3738 ms T        D/C/E/F  94  65  96  95  komut  584/1000  yon   -627 rota   -631 hata   +4  rota  6251 mm
   +3751 ms T        D/C/E/F  95  25 100  95  komut  388/1000  yon   -628 rota   -631 hata   +3  rota  6259 mm
   +3763 ms T        D/C/E/F  86   3  98  95  komut  416/1000  yon   -629 rota   -631 hata   +2  rota  6266 mm
   +3774 ms T        D/C/E/F  40  30  97  93  komut  506/1000  yon   -629 rota   -631 hata   +2  rota  6276 mm
   +3783 ms SOL_BAS  D/C/E/F   3  71  98  93  komut -1000/ 880  yon   -629 rota   -631 hata   +1  rota  6280 mm
   +3793 ms SOL      D/C/E/F   3  91  97  93  komut -1000/ 880  yon   -629 rota   -631 hata   +2  rota  6287 mm
   +3804 ms SOL      D/C/E/F  34  93  98  93  komut -1000/ 880  yon   -628 rota   -631 hata   +2  rota  6294 mm
   +3814 ms SOL      D/C/E/F  78  95  97  94  komut -1000/ 880  yon   -628 rota   -630 hata   +3  rota  6297 mm
   +3824 ms SOL      D/C/E/F  94  94  97  95  komut    0/ 880  yon   -627 rota   -631 hata   +4  rota  6300 mm
   +3834 ms SOL      D/C/E/F  97  95  98  96  komut    0/ 880  yon   -626 rota   -630 hata   +4  rota  6303 mm
   +3845 ms SOL      D/C/E/F  98  95  99  99  komut    0/ 880  yon   -625 rota   -630 hata   +5  rota  6306 mm
   +3856 ms SOL      D/C/E/F 100  97  98  92  komut    0/ 880  yon   -624 rota   -630 hata   +6  rota  6310 mm
   +3866 ms SOL      D/C/E/F 100  97 100  97  komut    0/ 880  yon   -623 rota   -630 hata   +7  rota  6313 mm
   +3877 ms SOL      D/C/E/F 100  99 100  98  komut    0/ 880  yon   -621 rota   -630 hata   +8  rota  6316 mm
   +3888 ms SOL      D/C/E/F 100  99  98  95  komut    0/ 880  yon   -620 rota   -630 hata  +10  rota  6321 mm
   +3898 ms SOL      D/C/E/F  97 100 100  94  komut    0/ 880  yon   -619 rota   -630 hata  +11  rota  6323 mm
   +3908 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 880  yon   -617 rota   -630 hata  +13  rota  6328 mm
   +3920 ms SOL      D/C/E/F  94 100 100  96  komut    0/ 880  yon   -616 rota   -631 hata  +15  rota  6334 mm
   +3931 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 880  yon   -614 rota   -630 hata  +16  rota  6337 mm
   +3942 ms SOL      D/C/E/F  93 100 100  97  komut    0/ 880  yon   -612 rota   -630 hata  +18  rota  6341 mm
   +3953 ms SOL      D/C/E/F  97 100 100  95  komut    0/ 880  yon   -610 rota   -630 hata  +20  rota  6345 mm
   +3964 ms SOL      D/C/E/F  98 100 100 100  komut    0/ 880  yon   -608 rota   -630 hata  +22  rota  6350 mm
   +3975 ms SOL      D/C/E/F  95 100 100  95  komut    0/ 880  yon   -606 rota   -630 hata  +25  rota  6354 mm
   +3986 ms SOL      D/C/E/F  99 100 100  95  komut    0/ 880  yon   -604 rota   -631 hata  +27  rota  6358 mm
   +3998 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -601 rota   -630 hata  +29  rota  6360 mm
   +4010 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -599 rota   -631 hata  +32  rota  6366 mm
   +4021 ms SOL      D/C/E/F  98 100 100  97  komut    0/ 880  yon   -596 rota   -629 hata  +33  rota  6366 mm
   +4032 ms SOL      D/C/E/F  97 100 100  97  komut    0/ 880  yon   -594 rota   -626 hata  +33  rota  6358 mm
   +4043 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -592  (ROTADAN KOPUK)
   +4053 ms SOL      D/C/E/F  96 100 100  94  komut    0/ 880  yon   -589  (ROTADAN KOPUK)
   +4064 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -587  (ROTADAN KOPUK)
   +4074 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -584  (ROTADAN KOPUK)
   +4084 ms SOL      D/C/E/F  96 100 100  93  komut    0/ 880  yon   -582  (ROTADAN KOPUK)
   +4094 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -579  (ROTADAN KOPUK)
   +4104 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon   -577  (ROTADAN KOPUK)
   +4114 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon   -575  (ROTADAN KOPUK)
   +4125 ms SOL      D/C/E/F  98 100 100  96  komut    0/ 880  yon   -572  (ROTADAN KOPUK)
   +4152 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -570  (ROTADAN KOPUK)
   +4166 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon   -562  (ROTADAN KOPUK)
   +4177 ms SOL      D/C/E/F  94  97 100  95  komut    0/ 880  yon   -559  (ROTADAN KOPUK)
   +4188 ms SOL      D/C/E/F  64  96 100  95  komut    0/ 880  yon   -557  (ROTADAN KOPUK)
   +4199 ms SOL      D/C/E/F   2  96 100  95  komut    0/ 880  yon   -554  (ROTADAN KOPUK)
   +4210 ms SOL      D/C/E/F   3  94 100  95  komut    0/ 880  yon   -551  (ROTADAN KOPUK)
   +4221 ms SOL      D/C/E/F  37  93 100  96  komut    0/ 880  yon   -548  (ROTADAN KOPUK)
   +4231 ms SOL      D/C/E/F  85  94 100  96  komut    0/ 880  yon   -546  (ROTADAN KOPUK)
   +4243 ms SOL      D/C/E/F  96  87 100  96  komut    0/ 880  yon   -543  (ROTADAN KOPUK)
   +4253 ms SOL      D/C/E/F  97  52  99  97  komut    0/ 880  yon   -540  (ROTADAN KOPUK)
   +4262 ms SOL      D/C/E/F  98   7  99  95  komut    0/ 880  yon   -538  (ROTADAN KOPUK)
   +4273 ms SOL_BIT  D/C/E/F  97   0 100  96  komut 1000/   0  yon   -534  (ROTADAN KOPUK)
   +4283 ms T        D/C/E/F  97  19  99  92  komut 1000/   0  yon   -532  (ROTADAN KOPUK)
   +4293 ms T        D/C/E/F  96  67  97  92  komut 1000/   0  yon   -529  (ROTADAN KOPUK)
   +4303 ms T        D/C/E/F  98  91  79  93  komut 1000/   0  yon   -527  (ROTADAN KOPUK)
   +4313 ms T        D/C/E/F  95  93  28  96  komut 1000/   0  yon   -525  (ROTADAN KOPUK)
   +4323 ms T        D/C/E/F  95  95   1  97  komut 1000/ 220  yon   -523  (ROTADAN KOPUK)
   +4333 ms T        D/C/E/F  93  95   3  94  komut 1000/ 334  yon   -522  (ROTADAN KOPUK)
   +4343 ms T        D/C/E/F  95  99  49 100  komut 1000/ 647  yon   -521  (ROTADAN KOPUK)
   +4356 ms T        D/C/E/F 100 100  74  92  komut 1000/ 831  yon   -520  (ROTADAN KOPUK)
   +4368 ms T        D/C/E/F  96 100  91  94  komut  936/ 943  yon   -520  (ROTADAN KOPUK)
   +4379 ms T        D/C/E/F  96 100  97  94  komut  848/1000  yon   -520  (ROTADAN KOPUK)
   +4391 ms T        D/C/E/F  99 100 100  79  komut  921/ 958  yon   -520  (ROTADAN KOPUK)
   +4401 ms T        D/C/E/F  96 100 100  83  komut  901/ 978  yon   -521  (ROTADAN KOPUK)
   +4412 ms T        D/C/E/F 100 100 100  72  komut  962/ 917  yon   -521  (ROTADAN KOPUK)
   +4424 ms T        D/C/E/F 100 100 100  69  komut  977/ 902  yon   -521  (ROTADAN KOPUK)
   +4436 ms T        D/C/E/F 100 100 100  59  komut 1000/ 859  yon   -522  (ROTADAN KOPUK)
   +4448 ms SAG_BAS  D/C/E/F 100 100 100  31  komut  880/-1000  yon   -522  (ROTADAN KOPUK)
   +4459 ms SAG      D/C/E/F 100 100 100  17  komut  880/-1000  yon   -522  (ROTADAN KOPUK)
   +4469 ms SAG      D/C/E/F  96 100 100   7  komut  880/-1000  yon   -522  (ROTADAN KOPUK)
   +4479 ms SAG      D/C/E/F  96 100 100   4  komut  880/-1000  yon   -522  (ROTADAN KOPUK)
   +4489 ms SAG      D/C/E/F  97 100 100   4  komut  880/   0  yon   -523  (ROTADAN KOPUK)
   +4500 ms SAG      D/C/E/F 100 100 100   4  komut  880/   0  yon   -523  (ROTADAN KOPUK)
   +4511 ms SAG      D/C/E/F  98 100 100   4  komut  880/   0  yon   -523  (ROTADAN KOPUK)
   +4521 ms SAG      D/C/E/F 100 100 100   4  komut  880/   0  yon   -524  (ROTADAN KOPUK)
   +4531 ms SAG      D/C/E/F 100 100 100   4  komut  880/   0  yon   -525  (ROTADAN KOPUK)
   +4543 ms SAG      D/C/E/F  95 100 100   4  komut  880/   0  yon   -526  (ROTADAN KOPUK)
   +4553 ms SAG      D/C/E/F 100 100 100   4  komut  880/   0  yon   -527  (ROTADAN KOPUK)
   +4563 ms SAG      D/C/E/F  99 100 100   5  komut  880/   0  yon   -528  (ROTADAN KOPUK)
   +4573 ms SAG      D/C/E/F  95 100 100   8  komut  880/   0  yon   -530  (ROTADAN KOPUK)
   +4584 ms SAG      D/C/E/F 100 100 100  22  komut  880/   0  yon   -531  (ROTADAN KOPUK)
   +4595 ms SAG      D/C/E/F  94  99 100  40  komut  880/   0  yon   -533  (ROTADAN KOPUK)
   +4606 ms SAG      D/C/E/F  95 100 100  66  komut  880/   0  yon   -535  (ROTADAN KOPUK)
   +4616 ms SAG      D/C/E/F  98  99 100  92  komut  880/   0  yon   -537  (ROTADAN KOPUK)
   +4627 ms SAG      D/C/E/F  94  97 100 100  komut  880/   0  yon   -539  (ROTADAN KOPUK)
   +4637 ms SAG      D/C/E/F  94  95 100 100  komut  880/   0  yon   -541  (ROTADAN KOPUK)
   +4649 ms SAG      D/C/E/F  94  93  93 100  komut  880/   0  yon   -543  (ROTADAN KOPUK)
   +4659 ms SAG      D/C/E/F  93  95  22 100  komut  880/   0  yon   -545  (ROTADAN KOPUK)
   +4661 ms SAG      D/C/E/F  93  95  22 100  komut  880/   0  yon   -545  (ROTADAN KOPUK)
   +4671 ms SAG_BIT  D/C/E/F  92  94   3  99  komut    0/1000  yon   -548  (ROTADAN KOPUK)
   +4681 ms T        D/C/E/F  91  91   3  96  komut    0/1000  yon   -550  (ROTADAN KOPUK)
   +4691 ms T        D/C/E/F  90  91  22 100  komut    0/1000  yon   -552  (ROTADAN KOPUK)
   +4704 ms T        D/C/E/F  92  88  58  98  komut    0/1000  yon   -554  (ROTADAN KOPUK)
   +4714 ms T        D/C/E/F  93  64  92  99  komut  568/1000  yon   -556  (ROTADAN KOPUK)
   +4726 ms T        D/C/E/F  95  41  96  96  komut  500/1000  yon   -556  (ROTADAN KOPUK)
   +4738 ms T        D/C/E/F  92  23  99  97  komut  564/1000  yon   -557  (ROTADAN KOPUK)
   +4751 ms T        D/C/E/F  94   6  99  94  komut  522/1000  yon   -557  (ROTADAN KOPUK)
   +4762 ms T        D/C/E/F  92   5 100  97  komut  601/1000  yon   -556  (ROTADAN KOPUK)
   +4774 ms T        D/C/E/F 100   5  98  93  komut  618/1000  yon   -556  (ROTADAN KOPUK)
   +4786 ms T        D/C/E/F  95   5  99  94  komut  649/1000  yon   -555  (ROTADAN KOPUK)
   +4798 ms T        D/C/E/F  96   8  99  94  komut  685/1000  yon   -554  (ROTADAN KOPUK)
   +4809 ms T        D/C/E/F  97  21 100  92  komut  784/1000  yon   -553  (ROTADAN KOPUK)
   +4821 ms T        D/C/E/F  93  33 100  96  komut  839/1000  yon   -552  (ROTADAN KOPUK)
   +4832 ms T        D/C/E/F  97  47  97  93  komut  922/ 957  yon   -551  (ROTADAN KOPUK)
   +4845 ms T        D/C/E/F  93  62  98  94  komut  993/ 886  yon   -549  (ROTADAN KOPUK)
   +4856 ms T        D/C/E/F  96  79  96  96  komut 1000/ 815  yon   -548  (ROTADAN KOPUK)
   +4869 ms T        D/C/E/F  96  98  85  96  komut 1000/ 702  yon   -546 rota   -540 hata   -6  rota  5669 mm
   +4881 ms T        D/C/E/F  96  99  61  97  komut 1000/ 638  yon   -545 rota   -540 hata   -5  rota  5677 mm
   +4893 ms T        D/C/E/F  95 100  52  97  komut 1000/ 658  yon   -545 rota   -540 hata   -5  rota  5683 mm
   +4904 ms T        D/C/E/F  94 100  46  97  komut 1000/ 669  yon   -545 rota   -540 hata   -4  rota  5691 mm
   +4917 ms T        D/C/E/F  94 100  43  97  komut 1000/ 683  yon   -544 rota   -540 hata   -4  rota  5699 mm
   +4929 ms T        D/C/E/F  93 100  46  96  komut 1000/ 722  yon   -545 rota   -540 hata   -4  rota  5708 mm
   +4941 ms T        D/C/E/F  93 100  50  97  komut 1000/ 756  yon   -545 rota   -540 hata   -4  rota  5714 mm
   +4968 ms T        D/C/E/F  93 100  54  96  komut 1000/ 787  yon   -545 rota   -540 hata   -5  rota  5724 mm
   +4975 ms SOL_BAS  D/C/E/F  33  99  68  91  komut -1000/ 880  yon   -546 rota   -540 hata   -5  rota  5738 mm
   +4985 ms SOL_BIT  D/C/E/F   0  25  39  44  komut  940/ 940  yon   -546 rota   -540 hata   -6  rota  5744 mm
   +4995 ms K        D/C/E/F   3   1   2   6  komut  940/ 940  yon   -547 rota   -540 hata   -6  rota  5752 mm
   +5008 ms T        D/C/E/F  48   6   1  22  komut  944/ 935  yon   -547 rota   -540 hata   -7  rota  5759 mm
   +5019 ms T        D/C/E/F  92  37  29  70  komut  975/ 904  yon   -547 rota   -540 hata   -7  rota  5766 mm
   +5030 ms T        D/C/E/F  93  54  85  95  komut  791/1000  yon   -548 rota   -540 hata   -8  rota  5775 mm
   +5043 ms T        D/C/E/F  94  46 100  95  komut  585/1000  yon   -548 rota   -540 hata   -8  rota  5782 mm
   +5054 ms T        D/C/E/F  96  39 100  96  komut  701/1000  yon   -548 rota   -540 hata   -8  rota  5792 mm
   +5066 ms T        D/C/E/F  94  35 100  97  komut  699/1000  yon   -547 rota   -540 hata   -7  rota  5798 mm
   +5079 ms T        D/C/E/F  97  38 100  95  komut  758/1000  yon   -547 rota   -540 hata   -7  rota  5807 mm
   +5092 ms T        D/C/E/F  95  45 100  97  komut  830/1000  yon   -546 rota   -540 hata   -6  rota  5815 mm
   +5104 ms T        D/C/E/F  98  65 100  95  komut  923/ 956  yon   -545 rota   -540 hata   -5  rota  5823 mm
   +5117 ms T        D/C/E/F  98  76 100  95  komut  990/ 889  yon   -544 rota   -540 hata   -4  rota  5832 mm
   +5128 ms T        D/C/E/F  98  86  97  94  komut 1000/ 815  yon   -543 rota   -540 hata   -3  rota  5838 mm
   +5139 ms T        D/C/E/F  98  92  83  95  komut 1000/ 725  yon   -542 rota   -540 hata   -2  rota  5846 mm
   +5151 ms T        D/C/E/F  98  95  45  97  komut 1000/ 568  yon   -541 rota   -540 hata   -1  rota  5855 mm
   +5162 ms T        D/C/E/F  97  94  29  98  komut 1000/ 558  yon   -540 rota   -540 hata   -0  rota  5862 mm
   +5174 ms T        D/C/E/F  97  94  17  98  komut 1000/ 536  yon   -540 rota   -540 hata   +0  rota  5871 mm
   +5186 ms T        D/C/E/F  96  95   9  97  komut 1000/ 504  yon   -540 rota   -540 hata   +0  rota  5880 mm
   +5199 ms T        D/C/E/F  97  93   4  96  komut 1000/ 557  yon   -540 rota   -540 hata   +0  rota  5889 mm
   +5210 ms T        D/C/E/F  99  95   3  95  komut 1000/ 584  yon   -540 rota   -540 hata   +0  rota  5898 mm
   +5222 ms T        D/C/E/F  98  93   4  95  komut 1000/ 633  yon   -540 rota   -540 hata   -0  rota  5903 mm
   +5234 ms T        D/C/E/F  96  93   6  95  komut 1000/ 661  yon   -541 rota   -540 hata   -1  rota  5911 mm
   +5244 ms T        D/C/E/F  98  94  11  95  komut 1000/ 695  yon   -542 rota   -540 hata   -2  rota  5918 mm
   +5256 ms T        D/C/E/F  97  92  28  96  komut 1000/ 791  yon   -543 rota   -540 hata   -3  rota  5926 mm
   +5267 ms T        D/C/E/F  95  93  41  96  komut 1000/ 861  yon   -544 rota   -540 hata   -4  rota  5933 mm
   +5279 ms T        D/C/E/F  94  94  55  96  komut  953/ 926  yon   -545 rota   -540 hata   -4  rota  5940 mm
   +5292 ms T        D/C/E/F  93  89  72  97  komut  826/1000  yon   -546 rota   -540 hata   -5  rota  5948 mm
   +5304 ms T        D/C/E/F  94  80  98  95  komut  699/1000  yon   -547 rota   -540 hata   -6  rota  5956 mm
   +5317 ms T        D/C/E/F  96  64 100  95  komut  656/1000  yon   -548 rota   -540 hata   -7  rota  5964 mm
   +5329 ms T        D/C/E/F  98  31 100  93  komut  532/1000  yon   -548 rota   -540 hata   -8  rota  5973 mm
   +5342 ms T        D/C/E/F  99  23 100  92  komut  570/1000  yon   -548 rota   -541 hata   -8  rota  5982 mm
   +5354 ms T        D/C/E/F 100  17 100  93  komut  568/1000  yon   -548 rota   -541 hata   -8  rota  5990 mm
   +5365 ms T        D/C/E/F  94  13 100  95  komut  594/1000  yon   -548 rota   -541 hata   -7  rota  5999 mm
   +5377 ms T        D/C/E/F  99  14 100  94  komut  677/1000  yon   -547 rota   -541 hata   -7  rota  6005 mm
   +5390 ms T        D/C/E/F  99  25 100  95  komut  752/1000  yon   -546 rota   -541 hata   -6  rota  6013 mm
   +5401 ms T        D/C/E/F 100  36 100  92  komut  828/1000  yon   -545 rota   -541 hata   -5  rota  6020 mm
   +5412 ms T        D/C/E/F  99  52 100  93  komut  909/ 970  yon   -544 rota   -541 hata   -4  rota  6027 mm
   +5423 ms T        D/C/E/F 100  70 100  91  komut 1000/ 843  yon   -543 rota   -540 hata   -2  rota  6035 mm
   +5435 ms T        D/C/E/F  98  88 100  95  komut 1000/ 805  yon   -542 rota   -540 hata   -1  rota  6042 mm
   +5447 ms T        D/C/E/F 100 100  67  93  komut 1000/ 606  yon   -541 rota   -540 hata   -0  rota  6050 mm
   +5459 ms T        D/C/E/F  96 100  43  94  komut 1000/ 532  yon   -539 rota   -540 hata   +1  rota  6059 mm
   +5471 ms T        D/C/E/F  99 100  20  96  komut 1000/ 480  yon   -539 rota   -540 hata   +1  rota  6067 mm
   +5484 ms T        D/C/E/F  94 100   4  95  komut 1000/ 417  yon   -538 rota   -540 hata   +2  rota  6076 mm
   +5495 ms T        D/C/E/F  96 100   4  97  komut 1000/ 509  yon   -538 rota   -540 hata   +2  rota  6084 mm
   +5506 ms T        D/C/E/F  98 100  12  95  komut 1000/ 581  yon   -538 rota   -540 hata   +2  rota  6091 mm
   +5517 ms T        D/C/E/F 100 100  34  93  komut 1000/ 731  yon   -538 rota   -540 hata   +2  rota  6098 mm
   +5528 ms T        D/C/E/F  97 100  60  78  komut 1000/ 852  yon   -539 rota   -540 hata   +1  rota  6105 mm
   +5542 ms T        D/C/E/F  97 100  83  43  komut  937/ 942  yon   -540 rota   -540 hata   +0  rota  6113 mm
   +5546 ms SAG_BAS  D/C/E/F  94  99 100  15  komut  880/-1000  yon   -540 rota   -540 hata   +0  rota  6116 mm
   +5557 ms SAG      D/C/E/F  94  94 100   2  komut  880/-1000  yon   -541 rota   -540 hata   -1  rota  6124 mm
   +5568 ms SAG      D/C/E/F  93  92 100   2  komut  880/-1000  yon   -542 rota   -540 hata   -1  rota  6130 mm
   +5579 ms SAG      D/C/E/F  94  92 100  12  komut  880/-1000  yon   -542 rota   -540 hata   -2  rota  6135 mm
   +5589 ms SAG      D/C/E/F  96  92 100  43  komut  880/   0  yon   -543 rota   -540 hata   -3  rota  6138 mm
   +5599 ms SAG      D/C/E/F  97  89 100  72  komut  880/   0  yon   -544 rota   -539 hata   -5  rota  6144 mm
   +5609 ms SAG      D/C/E/F  95  94 100  92  komut  880/   0  yon   -545 rota   -540 hata   -5  rota  6144 mm
   +5621 ms SAG      D/C/E/F  93  92 100  97  komut  880/   0  yon   -546 rota   -541 hata   -5  rota  6150 mm
   +5634 ms SAG      D/C/E/F 100  93 100  96  komut  880/   0  yon   -548 rota   -542 hata   -6  rota  6155 mm
   +5646 ms SAG      D/C/E/F  93  92 100 100  komut  880/   0  yon   -549 rota   -543 hata   -6  rota  6158 mm
   +5656 ms SAG      D/C/E/F  99  94 100  99  komut  880/   0  yon   -551 rota   -545 hata   -5  rota  6162 mm
   +5668 ms SAG      D/C/E/F  94  91 100  99  komut  880/   0  yon   -552 rota   -548 hata   -4  rota  6165 mm
   +5679 ms SAG      D/C/E/F  95  90 100 100  komut  880/   0  yon   -554 rota   -554 hata   -0  rota  6171 mm
   +5691 ms SAG      D/C/E/F  96  92 100  99  komut  880/   0  yon   -556 rota   -558 hata   +2  rota  6174 mm
   +5702 ms SAG      D/C/E/F  93  91  98  93  komut  880/   0  yon   -558 rota   -561 hata   +3  rota  6176 mm
   +5713 ms SAG      D/C/E/F  95  96  99 100  komut  880/   0  yon   -560 rota   -562 hata   +2  rota  6176 mm
   +5723 ms SAG      D/C/E/F  94  95 100  98  komut  880/   0  yon   -562 rota   -561 hata   -1  rota  6176 mm
   +5735 ms SAG      D/C/E/F  96  97  98  93  komut  880/   0  yon   -564 rota   -561 hata   -3  rota  6176 mm
   +5746 ms SAG      D/C/E/F  95  98 100  95  komut  880/   0  yon   -566 rota   -561 hata   -5  rota  6176 mm
   +5757 ms SAG      D/C/E/F  96 100  99  95  komut  880/   0  yon   -568 rota   -564 hata   -4  rota  6178 mm
   +5781 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon   -570 rota   -569 hata   -1  rota  6181 mm
   +5791 ms SAG      D/C/E/F  97 100 100  95  komut  880/   0  yon   -576 rota   -574 hata   -1  rota  6184 mm
   +5803 ms SAG      D/C/E/F  97 100 100  98  komut  880/   0  yon   -578 rota   -576 hata   -2  rota  6185 mm
   +5813 ms SAG      D/C/E/F  96 100 100  96  komut  880/   0  yon   -581 rota   -582 hata   +1  rota  6188 mm
   +5824 ms SAG      D/C/E/F  96 100 100  96  komut  880/   0  yon   -583 rota   -589 hata   +6  rota  6192 mm
   +5834 ms SAG      D/C/E/F  97 100 100  92  komut  880/   0  yon   -585 rota   -588 hata   +3  rota  6192 mm
   +5845 ms SAG      D/C/E/F  98 100 100  93  komut  880/   0  yon   -588 rota   -589 hata   +1  rota  6192 mm
   +5855 ms SAG      D/C/E/F  98 100 100  91  komut  880/   0  yon   -590 rota   -590 hata   -0  rota  6193 mm
   +5867 ms SAG      D/C/E/F  97 100 100  79  komut  880/   0  yon   -593 rota   -597 hata   +4  rota  6197 mm
   +5877 ms SAG      D/C/E/F  97 100 100  50  komut  880/   0  yon   -596 rota   -603 hata   +7  rota  6200 mm
   +5887 ms SAG      D/C/E/F  97 100 100  19  komut  880/   0  yon   -598 rota   -603 hata   +4  rota  6200 mm
   +5898 ms SAG      D/C/E/F  95 100 100   2  komut  880/   0  yon   -601 rota   -603 hata   +1  rota  6200 mm
   +5908 ms SAG      D/C/E/F  95 100 100   4  komut  880/   0  yon   -604 rota   -603 hata   -1  rota  6200 mm
   +5918 ms SAG      D/C/E/F  95 100 100  17  komut  880/   0  yon   -606 rota   -603 hata   -4  rota  6200 mm
   +5928 ms SAG      D/C/E/F  95 100 100  52  komut  880/   0  yon   -609 rota   -603 hata   -6  rota  6200 mm
   +5938 ms SAG      D/C/E/F  93 100 100  94  komut  880/   0  yon   -612 rota   -610 hata   -2  rota  6205 mm
   +5949 ms SAG      D/C/E/F  94 100  75  95  komut  880/   0  yon   -614 rota   -615 hata   +1  rota  6208 mm
   +5957 ms SAG      D/C/E/F  93 100  34  95  komut  880/   0  yon   -616 rota   -617 hata   +1  rota  6210 mm
   +5967 ms SAG_BIT  D/C/E/F  94 100   6  92  komut    0/1000  yon   -619 rota   -620 hata   +1  rota  6213 mm
   +5978 ms T        D/C/E/F  90  97   4  90  komut    0/1000  yon   -621 rota   -622 hata   +1  rota  6215 mm
   +5988 ms T        D/C/E/F  90  95  11  91  komut    0/1000  yon   -624 rota   -625 hata   +1  rota  6218 mm
   +5998 ms T        D/C/E/F  92  93  45  90  komut    0/1000  yon   -626 rota   -627 hata   +1  rota  6223 mm
   +6008 ms T        D/C/E/F  94  86  83  93  komut    0/1000  yon   -628 rota   -629 hata   +1  rota  6225 mm
   +6021 ms T        D/C/E/F  95  66 100  89  komut  497/1000  yon   -629 rota   -630 hata   +1  rota  6229 mm
   +6033 ms T        D/C/E/F  88  41 100  94  komut  563/1000  yon   -630 rota   -631 hata   +0  rota  6242 mm
   +6046 ms T        D/C/E/F  94  18 100  90  komut  522/1000  yon   -631 rota   -631 hata   +0  rota  6262 mm
   +6056 ms T        D/C/E/F  93  15 100  93  komut  603/1000  yon   -631 rota   -631 hata   +0  rota  6404 mm
   +6068 ms T        D/C/E/F  94  13  98  89  komut  653/1000  yon   -630 rota   -631 hata   +0  rota  6594 mm
   +6081 ms T        D/C/E/F  99  16  98  89  komut  687/1000  yon   -629 rota   -631 hata   +1  rota  6739 mm
   +6092 ms T        D/C/E/F  95  24  97  90  komut  754/1000  yon   -629 rota   -631 hata   +2  rota  6773 mm
   +6102 ms T        D/C/E/F  93  32  93  89  komut  806/1000  yon   -628 rota   -630 hata   +3  rota  6778 mm
   +6114 ms T        D/C/E/F  95  59  95  89  komut  963/ 916  yon   -627 rota   -631 hata   +4  rota  6787 mm
   +6126 ms T        D/C/E/F  94  76  91  92  komut 1000/ 840  yon   -626 rota   -630 hata   +5  rota  6791 mm
   +6138 ms T        D/C/E/F  99  89  68  88  komut 1000/ 659  yon   -625 rota   -631 hata   +6  rota  6801 mm
   +6151 ms T        D/C/E/F  94  95  49  93  komut 1000/ 604  yon   -624 rota   -630 hata   +6  rota  6807 mm
   +6164 ms T        D/C/E/F  97  95  30  91  komut 1000/ 580  yon   -623 rota   -630 hata   +7  rota  6816 mm
   +6176 ms T        D/C/E/F  96  97   1  93  komut 1000/ 442  yon   -623 rota   -630 hata   +7  rota  6822 mm
   +6188 ms T        D/C/E/F  97  96   1  92  komut 1000/ 537  yon   -623 rota   -630 hata   +7  rota  6829 mm
   +6200 ms T        D/C/E/F  99  99   1  93  komut 1000/ 536  yon   -623 rota   -630 hata   +7  rota  6838 mm
   +6212 ms T        D/C/E/F  96  98   6  91  komut 1000/ 610  yon   -624 rota   -630 hata   +7  rota  6844 mm
   +6222 ms T        D/C/E/F  98 100  44  87  komut 1000/ 846  yon   -624 rota   -630 hata   +6  rota  6852 mm
   +6234 ms T        D/C/E/F  95  99  67  57  komut 1000/ 865  yon   -625 rota   -630 hata   +5  rota  6860 mm
   +6239 ms SAG_BAS  D/C/E/F  98 100  67  27  komut  880/-1000  yon   -625 rota   -630 hata   +5  rota  6863 mm
   +6249 ms SAG      D/C/E/F  93 100  88   5  komut  880/-1000  yon   -626 rota   -630 hata   +4  rota  6869 mm
   +6259 ms SAG      D/C/E/F  94 100  97   2  komut  880/-1000  yon   -627 rota   -630 hata   +3  rota  6875 mm
   +6269 ms SAG      D/C/E/F  95 100  99   2  komut  880/-1000  yon   -628 rota   -630 hata   +3  rota  6879 mm
   +6280 ms SAG      D/C/E/F  96 100 100  20  komut  880/   0  yon   -629 rota   -630 hata   +1  rota  6883 mm
   +6291 ms SAG      D/C/E/F  95 100 100  47  komut  880/   0  yon   -630 rota   -630 hata   -0  rota  6886 mm
   +6301 ms SAG      D/C/E/F 100 100 100  70  komut  880/   0  yon   -631 rota   -630 hata   -1  rota  6888 mm
   +6313 ms SAG      D/C/E/F  96 100 100  89  komut  880/   0  yon   -633 rota   -630 hata   -3  rota  6893 mm
   +6325 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   -634 rota   -630 hata   -4  rota  6896 mm
   +6336 ms SAG      D/C/E/F  95 100 100  98  komut  880/   0  yon   -636 rota   -631 hata   -5  rota  6900 mm
   +6346 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon   -637 rota   -632 hata   -5  rota  6903 mm
   +6358 ms SAG      D/C/E/F  99 100 100  97  komut  880/   0  yon   -639 rota   -634 hata   -5  rota  6908 mm
   +6368 ms SAG      D/C/E/F  92 100 100  99  komut  880/   0  yon   -641 rota   -636 hata   -5  rota  6912 mm
   +6378 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   -642 rota   -639 hata   -4  rota  6915 mm
   +6390 ms SAG      D/C/E/F  98 100 100  99  komut  880/   0  yon   -644 rota   -643 hata   -2  rota  6919 mm
   +6402 ms SAG      D/C/E/F  97 100 100 100  komut  880/   0  yon   -647 rota   -647 hata   +0  rota  6922 mm
   +6412 ms SAG      D/C/E/F  96 100 100  96  komut  880/   0  yon   -649 rota   -652 hata   +3  rota  6926 mm
   +6422 ms SAG      D/C/E/F  97 100 100  97  komut  880/   0  yon   -651 rota   -656 hata   +4  rota  6928 mm
   +6432 ms SAG      D/C/E/F  94 100 100 100  komut  880/   0  yon   -653 rota   -655 hata   +2  rota  6928 mm
   +6443 ms SAG      D/C/E/F  97 100 100  95  komut  880/   0  yon   -655 rota   -656 hata   +0  rota  6928 mm
   +6454 ms SAG      D/C/E/F  95 100 100  99  komut  880/   0  yon   -658 rota   -655 hata   -2  rota  6928 mm
   +6464 ms SAG      D/C/E/F  96 100 100  98  komut  880/   0  yon   -660 rota   -655 hata   -5  rota  6928 mm
```

### 3. ROTADAN_KOPMA  (15.81 - 19.03 sn)
Yer: rota 7799 mm: onceki eleman 16 R90S (183 mm geride), sonraki 17 X (109 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotanin 1912 mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi
- kopus aninda robotun yonu rotadan -52 derece farkli
- geri girdigi yer: rota 5896 mm, eleman 11 R90C'den 256 mm sonra (robot arada 1408 mm yol gitti)
- olaydan once cizgi: -62 ms robotun SAGINDA 40 mm, -50 ms robotun SAGINDA 40 mm, -40 ms robotun SAGINDA 39 mm, -30 ms robotun SAGINDA 40 mm, -20 ms robotun SAGINDA 40 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -103 ms SAG      D/C/E/F  98 100 100  97  komut  880/   0  yon   -918 rota   -900 hata  -17  rota  7785 mm
     -92 ms SAG      D/C/E/F  97 100 100  86  komut  880/   0  yon   -920 rota   -900 hata  -19  rota  7788 mm
     -82 ms SAG      D/C/E/F  97 100 100  66  komut  880/   0  yon   -922 rota   -901 hata  -21  rota  7790 mm
     -72 ms SAG      D/C/E/F  97 100 100  40  komut  880/   0  yon   -924 rota   -900 hata  -23  rota  7794 mm
     -62 ms SAG      D/C/E/F  97 100 100  11  komut  880/   0  yon   -926 rota   -901 hata  -25  rota  7797 mm
     -50 ms SAG      D/C/E/F  96 100 100   4  komut  880/   0  yon   -929 rota   -900 hata  -28  rota  7802 mm
     -40 ms SAG      D/C/E/F  95 100 100   3  komut  880/   0  yon   -931 rota   -900 hata  -31  rota  7805 mm
     -30 ms SAG      D/C/E/F  96  99 100  23  komut  880/   0  yon   -933 rota   -900 hata  -33  rota  7808 mm
     -20 ms SAG      D/C/E/F  97  98 100  65  komut  880/   0  yon   -936 rota   -903 hata  -33  rota  7803 mm
     -10 ms SAG      D/C/E/F  94  93 100  94  komut  880/   0  yon   -938 rota   -906 hata  -32  rota  7799 mm
      +0 ms SAG      D/C/E/F  95  93  86  97  komut  880/   0  yon   -941  (ROTADAN KOPUK)
      +8 ms SAG      D/C/E/F  95  93  40  98  komut  880/   0  yon   -943  (ROTADAN KOPUK)
     +20 ms SAG_BIT  D/C/E/F  94  91   4  95  komut  150/1000  yon   -946  (ROTADAN KOPUK)
     +31 ms T        D/C/E/F  93  90   0  94  komut  150/1000  yon   -949  (ROTADAN KOPUK)
     +41 ms T        D/C/E/F  92  88  12  94  komut  150/1000  yon   -951  (ROTADAN KOPUK)
     +51 ms T        D/C/E/F  92  86  53  93  komut  150/1000  yon   -953  (ROTADAN KOPUK)
     +63 ms T        D/C/E/F  93  62  90  92  komut  501/1000  yon   -955  (ROTADAN KOPUK)
     +74 ms T        D/C/E/F  93  34  97  94  komut  367/1000  yon   -956  (ROTADAN KOPUK)
     +86 ms T        D/C/E/F  93  11  95  91  komut  442/1000  yon   -958  (ROTADAN KOPUK)
     +98 ms T        D/C/E/F  97   1  98  92  komut  447/1000  yon   -958  (ROTADAN KOPUK)
    +108 ms T        D/C/E/F  95   1  98  94  komut  517/1000  yon   -958  (ROTADAN KOPUK)
    +121 ms T        D/C/E/F  93   1  97  93  komut  588/1000  yon   -958  (ROTADAN KOPUK)
    +133 ms T        D/C/E/F  98   2  97  90  komut  624/1000  yon   -957  (ROTADAN KOPUK)
    +145 ms T        D/C/E/F  91   2  98  93  komut  640/1000  yon   -957  (ROTADAN KOPUK)
    +156 ms T        D/C/E/F  98   2  96  90  komut  676/1000  yon   -956  (ROTADAN KOPUK)
    +169 ms T        D/C/E/F  97   3  98  92  komut  683/1000  yon   -954  (ROTADAN KOPUK)
    +180 ms T        D/C/E/F  99   6  99  91  komut  698/1000  yon   -953  (ROTADAN KOPUK)
    +192 ms T        D/C/E/F  95  16 100  92  komut  761/1000  yon   -952  (ROTADAN KOPUK)
    +202 ms T        D/C/E/F  96  30 100  93  komut  821/1000  yon   -951  (ROTADAN KOPUK)
    +215 ms T        D/C/E/F  99  46 100  93  komut  902/ 977  yon   -949  (ROTADAN KOPUK)
    +227 ms T        D/C/E/F  98  87 100  92  komut 1000/ 757  yon   -948  (ROTADAN KOPUK)
    +240 ms T        D/C/E/F  98 100  83  93  komut 1000/ 681  yon   -947  (ROTADAN KOPUK)
    +252 ms T        D/C/E/F  98 100  65  94  komut 1000/ 670  yon   -946  (ROTADAN KOPUK)
    +265 ms T        D/C/E/F  98 100  49  94  komut 1000/ 622  yon   -945  (ROTADAN KOPUK)
    +275 ms T        D/C/E/F  97 100  34  93  komut 1000/ 580  yon   -945  (ROTADAN KOPUK)
    +285 ms T        D/C/E/F  97 100  16  92  komut 1000/ 513  yon   -945  (ROTADAN KOPUK)
    +297 ms T        D/C/E/F  97 100  11  92  komut 1000/ 542  yon   -944  (ROTADAN KOPUK)
    +309 ms T        D/C/E/F  96 100   9  93  komut 1000/ 575  yon   -945  (ROTADAN KOPUK)
    +322 ms T        D/C/E/F  98 100  10  91  komut 1000/ 622  yon   -945  (ROTADAN KOPUK)
    +333 ms T        D/C/E/F  97 100  16  93  komut 1000/ 687  yon   -946  (ROTADAN KOPUK)
    +344 ms T        D/C/E/F  98 100  24  93  komut 1000/ 745  yon   -947  (ROTADAN KOPUK)
    +355 ms T        D/C/E/F  96 100  34  93  komut 1000/ 796  yon   -947  (ROTADAN KOPUK)
    +367 ms T        D/C/E/F  95 100  47  94  komut 1000/ 873  yon   -948  (ROTADAN KOPUK)
    +378 ms T        D/C/E/F  93  98  62  95  komut  932/ 947  yon   -949  (ROTADAN KOPUK)
    +390 ms T        D/C/E/F  94  93  79  91  komut  816/1000  yon   -950  (ROTADAN KOPUK)
    +402 ms T        D/C/E/F  94  69 100  95  komut  595/1000  yon   -952  (ROTADAN KOPUK)
    +415 ms T        D/C/E/F  96  49 100  92  komut  621/1000  yon   -953  (ROTADAN KOPUK)
    +428 ms T        D/C/E/F  98  35 100  90  komut  598/1000  yon   -953  (ROTADAN KOPUK)
    +439 ms T        D/C/E/F  93  24 100  93  komut  573/1000  yon   -953  (ROTADAN KOPUK)
    +451 ms T        D/C/E/F  74  10 100  90  komut  508/1000  yon   -953  (ROTADAN KOPUK)
    +456 ms SOL_BAS  D/C/E/F  18  10 100  93  komut -1000/ 880  yon   -953  (ROTADAN KOPUK)
    +466 ms SOL      D/C/E/F   1   6 100  91  komut -1000/ 880  yon   -952  (ROTADAN KOPUK)
    +476 ms SOL      D/C/E/F  11   1  99  91  komut -1000/ 880  yon   -952  (ROTADAN KOPUK)
    +486 ms SOL      D/C/E/F  55   1  98  91  komut -1000/ 880  yon   -951  (ROTADAN KOPUK)
    +496 ms SOL      D/C/E/F  90  15  96  92  komut -1000/ 880  yon   -950  (ROTADAN KOPUK)
    +516 ms SOL      D/C/E/F  94  90  95  91  komut    0/ 880  yon   -950  (ROTADAN KOPUK)
    +528 ms SOL      D/C/E/F  99  92  99  95  komut    0/ 880  yon   -947  (ROTADAN KOPUK)
    +541 ms SOL      D/C/E/F  98  96  99  96  komut    0/ 880  yon   -946  (ROTADAN KOPUK)
    +552 ms SOL      D/C/E/F 100  98  98  96  komut    0/ 880  yon   -944  (ROTADAN KOPUK)
    +563 ms SOL      D/C/E/F 100  97  99  94  komut    0/ 880  yon   -942  (ROTADAN KOPUK)
    +574 ms SOL      D/C/E/F 100  99 100  97  komut    0/ 880  yon   -941  (ROTADAN KOPUK)
    +585 ms SOL      D/C/E/F 100  98  99  94  komut    0/ 880  yon   -939  (ROTADAN KOPUK)
    +597 ms SOL      D/C/E/F 100 100  99  98  komut    0/ 880  yon   -937  (ROTADAN KOPUK)
    +607 ms SOL      D/C/E/F  97 100  97  97  komut    0/ 880  yon   -935  (ROTADAN KOPUK)
    +619 ms SOL      D/C/E/F 100 100  99  97  komut    0/ 880  yon   -933  (ROTADAN KOPUK)
    +630 ms SOL      D/C/E/F 100 100 100  98  komut    0/ 880  yon   -931  (ROTADAN KOPUK)
    +641 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -928  (ROTADAN KOPUK)
    +652 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -926  (ROTADAN KOPUK)
    +662 ms SOL      D/C/E/F  97 100 100  98  komut    0/ 880  yon   -924  (ROTADAN KOPUK)
    +672 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -922  (ROTADAN KOPUK)
    +682 ms SOL      D/C/E/F  98 100 100  98  komut    0/ 880  yon   -919  (ROTADAN KOPUK)
    +692 ms SOL      D/C/E/F  98 100 100  96  komut    0/ 880  yon   -917  (ROTADAN KOPUK)
    +702 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -915  (ROTADAN KOPUK)
    +715 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -912  (ROTADAN KOPUK)
    +729 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -909  (ROTADAN KOPUK)
    +740 ms SOL      D/C/E/F  95 100 100  98  komut    0/ 880  yon   -906  (ROTADAN KOPUK)
    +750 ms SOL      D/C/E/F  98 100 100  96  komut    0/ 880  yon   -904  (ROTADAN KOPUK)
    +760 ms SOL      D/C/E/F  96 100 100  97  komut    0/ 880  yon   -901  (ROTADAN KOPUK)
    +770 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -899  (ROTADAN KOPUK)
    +780 ms SOL      D/C/E/F  98 100 100  95  komut    0/ 880  yon   -896  (ROTADAN KOPUK)
    +792 ms SOL      D/C/E/F  97 100 100  96  komut    0/ 880  yon   -893  (ROTADAN KOPUK)
    +804 ms SOL      D/C/E/F  95 100 100  95  komut    0/ 880  yon   -890  (ROTADAN KOPUK)
    +815 ms SOL      D/C/E/F  95 100 100  95  komut    0/ 880  yon   -887  (ROTADAN KOPUK)
    +825 ms SOL      D/C/E/F  93 100 100  95  komut    0/ 880  yon   -884  (ROTADAN KOPUK)
    +835 ms SOL      D/C/E/F  92 100 100  95  komut    0/ 880  yon   -882  (ROTADAN KOPUK)
    +846 ms SOL      D/C/E/F  36 100 100  95  komut    0/ 880  yon   -879  (ROTADAN KOPUK)
    +856 ms SOL      D/C/E/F   3 100 100  95  komut    0/ 880  yon   -876  (ROTADAN KOPUK)
    +866 ms SOL      D/C/E/F   2 100 100  96  komut    0/ 880  yon   -873  (ROTADAN KOPUK)
    +876 ms SOL      D/C/E/F  27  99 100  96  komut    0/ 880  yon   -870  (ROTADAN KOPUK)
    +886 ms SOL      D/C/E/F  74  99 100  96  komut    0/ 880  yon   -868  (ROTADAN KOPUK)
    +896 ms SOL      D/C/E/F  93  96 100  97  komut    0/ 880  yon   -865  (ROTADAN KOPUK)
    +906 ms SOL      D/C/E/F  94  78 100  96  komut    0/ 880  yon   -862  (ROTADAN KOPUK)
    +915 ms SOL      D/C/E/F  95  33 100  95  komut    0/ 880  yon   -860  (ROTADAN KOPUK)
    +927 ms SOL_BIT  D/C/E/F  94   2 100  93  komut 1000/   0  yon   -856  (ROTADAN KOPUK)
    +940 ms T        D/C/E/F  93  41  98  93  komut 1000/   0  yon   -853  (ROTADAN KOPUK)
    +950 ms T        D/C/E/F  95  84  95  92  komut 1000/   0  yon   -850  (ROTADAN KOPUK)
    +963 ms T        D/C/E/F  94  92  57  93  komut 1000/   0  yon   -847  (ROTADAN KOPUK)
    +973 ms T        D/C/E/F  93  94  15  95  komut 1000/ 248  yon   -846  (ROTADAN KOPUK)
    +984 ms T        D/C/E/F  93  95   3  93  komut 1000/ 309  yon   -844  (ROTADAN KOPUK)
    +995 ms T        D/C/E/F  94  95  11  95  komut 1000/ 511  yon   -843  (ROTADAN KOPUK)
   +1007 ms T        D/C/E/F  95  95  27  98  komut 1000/ 626  yon   -843  (ROTADAN KOPUK)
   +1020 ms T        D/C/E/F  94  93  40  92  komut 1000/ 791  yon   -843  (ROTADAN KOPUK)
   +1030 ms T        D/C/E/F  94  92  49  91  komut 1000/ 806  yon   -843  (ROTADAN KOPUK)
   +1042 ms T        D/C/E/F  92  90  59  91  komut  969/ 910  yon   -843  (ROTADAN KOPUK)
   +1055 ms T        D/C/E/F  95  91  62  93  komut  981/ 898  yon   -844  (ROTADAN KOPUK)
   +1066 ms T        D/C/E/F  93  92  60  94  komut  985/ 894  yon   -845  (ROTADAN KOPUK)
   +1077 ms T        D/C/E/F  97  94  54  87  komut 1000/ 814  yon   -845  (ROTADAN KOPUK)
   +1089 ms T        D/C/E/F  92  95  60  90  komut 1000/ 852  yon   -846  (ROTADAN KOPUK)
   +1100 ms T        D/C/E/F  97  96  67  94  komut 1000/ 853  yon   -846  (ROTADAN KOPUK)
   +1112 ms T        D/C/E/F  94  97  72  91  komut 1000/ 874  yon   -846  (ROTADAN KOPUK)
   +1125 ms T        D/C/E/F  92  98  81  93  komut  957/ 922  yon   -847  (ROTADAN KOPUK)
   +1137 ms T        D/C/E/F  93 100  87  93  komut  964/ 915  yon   -847  (ROTADAN KOPUK)
   +1149 ms T        D/C/E/F  93 100 100  92  komut  907/ 972  yon   -847  (ROTADAN KOPUK)
   +1161 ms T        D/C/E/F  94 100 100  90  komut  916/ 963  yon   -847  (ROTADAN KOPUK)
   +1173 ms T        D/C/E/F  95 100 100  91  komut  944/ 935  yon   -847  (ROTADAN KOPUK)
   +1185 ms T        D/C/E/F  97 100 100  89  komut  958/ 921  yon   -847  (ROTADAN KOPUK)
   +1195 ms T        D/C/E/F  95 100 100  86  komut  956/ 923  yon   -847  (ROTADAN KOPUK)
   +1206 ms T        D/C/E/F  96 100 100  77  komut 1000/ 878  yon   -847  (ROTADAN KOPUK)
   +1217 ms T        D/C/E/F  94 100 100  65  komut 1000/ 853  yon   -847  (ROTADAN KOPUK)
   +1228 ms T        D/C/E/F  95 100 100  53  komut 1000/ 828  yon   -847  (ROTADAN KOPUK)
   +1239 ms T        D/C/E/F  97 100 100  38  komut 1000/ 808  yon   -846  (ROTADAN KOPUK)
   +1244 ms SAG_BAS  D/C/E/F  97 100 100  26  komut  880/-1000  yon   -846  (ROTADAN KOPUK)
   +1255 ms SAG      D/C/E/F  93 100 100  16  komut  880/-1000  yon   -846  (ROTADAN KOPUK)
   +1265 ms SAG      D/C/E/F  93 100 100   8  komut  880/-1000  yon   -847  (ROTADAN KOPUK)
   +1275 ms SAG      D/C/E/F  93 100 100   3  komut  880/-1000  yon   -847  (ROTADAN KOPUK)
   +1285 ms SAG      D/C/E/F  97 100 100   2  komut  880/   0  yon   -847  (ROTADAN KOPUK)
   +1296 ms SAG      D/C/E/F  99 100 100   2  komut  880/   0  yon   -847  (ROTADAN KOPUK)
   +1307 ms SAG      D/C/E/F  94 100 100   5  komut  880/   0  yon   -848  (ROTADAN KOPUK)
   +1318 ms SAG      D/C/E/F 100 100 100  39  komut  880/   0  yon   -848  (ROTADAN KOPUK)
   +1329 ms SAG      D/C/E/F 100 100 100  77  komut  880/   0  yon   -849  (ROTADAN KOPUK)
   +1349 ms SAG      D/C/E/F  97 100 100  91  komut  880/   0  yon   -849  (ROTADAN KOPUK)
   +1360 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   -852  (ROTADAN KOPUK)
   +1371 ms SAG      D/C/E/F  93  94 100  93  komut  880/   0  yon   -853  (ROTADAN KOPUK)
   +1381 ms SAG      D/C/E/F  99  98 100  92  komut  880/   0  yon   -854  (ROTADAN KOPUK)
   +1392 ms SAG      D/C/E/F  98  94 100  92  komut  880/   0  yon   -856  (ROTADAN KOPUK)
   +1403 ms SAG      D/C/E/F  94  92 100  94  komut  880/   0  yon   -858  (ROTADAN KOPUK)
   +1416 ms SAG      D/C/E/F  96  93 100  93  komut  880/   0  yon   -860  (ROTADAN KOPUK)
   +1429 ms SAG      D/C/E/F  92  93 100  97  komut  880/   0  yon   -862  (ROTADAN KOPUK)
   +1440 ms SAG      D/C/E/F  96  91 100  95  komut  880/   0  yon   -864  (ROTADAN KOPUK)
   +1450 ms SAG      D/C/E/F  96  88  98  93  komut  880/   0  yon   -866  (ROTADAN KOPUK)
   +1461 ms SAG      D/C/E/F  93  89  99  97  komut  880/   0  yon   -869  (ROTADAN KOPUK)
   +1471 ms SAG      D/C/E/F  94  90  99  94  komut  880/   0  yon   -871  (ROTADAN KOPUK)
   +1482 ms SAG      D/C/E/F  94  91  98  95  komut  880/   0  yon   -873  (ROTADAN KOPUK)
   +1492 ms SAG      D/C/E/F  94  90  98  95  komut  880/   0  yon   -875  (ROTADAN KOPUK)
   +1502 ms SAG      D/C/E/F  96  90  97  94  komut  880/   0  yon   -877  (ROTADAN KOPUK)
   +1512 ms SAG      D/C/E/F  95  92  98  96  komut  880/   0  yon   -880  (ROTADAN KOPUK)
   +1522 ms SAG      D/C/E/F  94  93  98  95  komut  880/   0  yon   -882  (ROTADAN KOPUK)
   +1534 ms SAG      D/C/E/F  95  92  99  95  komut  880/   0  yon   -885  (ROTADAN KOPUK)
   +1544 ms SAG      D/C/E/F  94  93 100  95  komut  880/   0  yon   -888  (ROTADAN KOPUK)
   +1556 ms SAG      D/C/E/F  95  96  99  95  komut  880/   0  yon   -890  (ROTADAN KOPUK)
   +1566 ms SAG      D/C/E/F  93  96  99  95  komut  880/   0  yon   -893  (ROTADAN KOPUK)
   +1577 ms SAG      D/C/E/F  94 100 100  95  komut  880/   0  yon   -896  (ROTADAN KOPUK)
   +1588 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon   -899  (ROTADAN KOPUK)
   +1600 ms SAG      D/C/E/F  95 100 100  95  komut  880/   0  yon   -902  (ROTADAN KOPUK)
   +1611 ms SAG      D/C/E/F  95 100 100  95  komut  880/   0  yon   -905  (ROTADAN KOPUK)
   +1622 ms SAG      D/C/E/F  95 100 100  95  komut  880/   0  yon   -908  (ROTADAN KOPUK)
   +1633 ms SAG      D/C/E/F  96 100 100  96  komut  880/   0  yon   -911  (ROTADAN KOPUK)
   +1644 ms SAG      D/C/E/F  96 100 100  95  komut  880/   0  yon   -913  (ROTADAN KOPUK)
   +1656 ms SAG      D/C/E/F  96 100 100  94  komut  880/   0  yon   -916  (ROTADAN KOPUK)
   +1667 ms SAG      D/C/E/F  96 100 100  57  komut  880/   0  yon   -919  (ROTADAN KOPUK)
   +1678 ms SAG      D/C/E/F  96 100 100  20  komut  880/   0  yon   -922  (ROTADAN KOPUK)
   +1689 ms SAG      D/C/E/F  95 100 100   3  komut  880/   0  yon   -925  (ROTADAN KOPUK)
   +1700 ms SAG      D/C/E/F  95 100 100   5  komut  880/   0  yon   -928  (ROTADAN KOPUK)
   +1711 ms SAG      D/C/E/F  96 100 100  31  komut  880/   0  yon   -930  (ROTADAN KOPUK)
   +1721 ms SAG      D/C/E/F  95 100 100  72  komut  880/   0  yon   -933  (ROTADAN KOPUK)
   +1732 ms SAG      D/C/E/F  94 100 100  96  komut  880/   0  yon   -936  (ROTADAN KOPUK)
   +1742 ms SAG      D/C/E/F  93 100  65  98  komut  880/   0  yon   -938  (ROTADAN KOPUK)
   +1754 ms SAG      D/C/E/F  93 100  21  98  komut  880/   0  yon   -941  (ROTADAN KOPUK)
   +1755 ms SAG      D/C/E/F  93 100  21  98  komut  880/   0  yon   -941  (ROTADAN KOPUK)
   +1766 ms SAG_BIT  D/C/E/F  92 100   6  96  komut    0/1000  yon   -944  (ROTADAN KOPUK)
   +1779 ms T        D/C/E/F  90  98   7  96  komut    0/1000  yon   -947  (ROTADAN KOPUK)
   +1789 ms T        D/C/E/F  90  95  93  94  komut    0/1000  yon   -950  (ROTADAN KOPUK)
   +1800 ms T        D/C/E/F  89  84 100  95  komut    0/1000  yon   -952  (ROTADAN KOPUK)
   +1810 ms T        D/C/E/F  93  46 100  96  komut    0/1000  yon   -954  (ROTADAN KOPUK)
   +1821 ms T        D/C/E/F  91   3 100  98  komut  220/1000  yon   -955  (ROTADAN KOPUK)
   +1832 ms T        D/C/E/F  88   2 100  92  komut  388/1000  yon   -956  (ROTADAN KOPUK)
   +1845 ms T        D/C/E/F  97   2 100  95  komut  515/1000  yon   -956  (ROTADAN KOPUK)
   +1858 ms T        D/C/E/F  93   1 100  94  komut  566/1000  yon   -956  (ROTADAN KOPUK)
   +1870 ms T        D/C/E/F  98   2 100  93  komut  595/1000  yon   -955  (ROTADAN KOPUK)
   +1882 ms T        D/C/E/F  92   2 100  92  komut  636/1000  yon   -954  (ROTADAN KOPUK)
   +1893 ms T        D/C/E/F  96   2 100  90  komut  644/1000  yon   -953  (ROTADAN KOPUK)
   +1906 ms T        D/C/E/F  92   2  99  93  komut  680/1000  yon   -952  (ROTADAN KOPUK)
   +1918 ms T        D/C/E/F  93   2  98  92  komut  674/1000  yon   -951  (ROTADAN KOPUK)
   +1930 ms T        D/C/E/F  95  17  98  93  komut  730/1000  yon   -950  (ROTADAN KOPUK)
   +1942 ms T        D/C/E/F  94  30  99  94  komut  787/1000  yon   -948  (ROTADAN KOPUK)
   +1952 ms T        D/C/E/F  94  45  96  90  komut  903/ 976  yon   -948  (ROTADAN KOPUK)
   +1962 ms T        D/C/E/F  97  61  97  93  komut 1000/ 864  yon   -946  (ROTADAN KOPUK)
   +1974 ms T        D/C/E/F  94  79  86  93  komut 1000/ 771  yon   -945  (ROTADAN KOPUK)
   +1985 ms T        D/C/E/F  94  92  67  91  komut 1000/ 660  yon   -944  (ROTADAN KOPUK)
   +1997 ms T        D/C/E/F  94  96  47  93  komut 1000/ 565  yon   -943  (ROTADAN KOPUK)
   +2010 ms T        D/C/E/F  96  97  29  93  komut 1000/ 558  yon   -943  (ROTADAN KOPUK)
   +2020 ms T        D/C/E/F  95 100  16  94  komut 1000/ 516  yon   -942  (ROTADAN KOPUK)
   +2032 ms T        D/C/E/F  96 100   4  92  komut 1000/ 496  yon   -942  (ROTADAN KOPUK)
   +2042 ms T        D/C/E/F  96 100   3  91  komut 1000/ 527  yon   -942  (ROTADAN KOPUK)
   +2055 ms T        D/C/E/F  97 100   2  91  komut 1000/ 569  yon   -942  (ROTADAN KOPUK)
   +2068 ms T        D/C/E/F  96 100   3  91  komut 1000/ 629  yon   -943  (ROTADAN KOPUK)
   +2080 ms T        D/C/E/F  97 100   4  91  komut 1000/ 646  yon   -944  (ROTADAN KOPUK)
   +2091 ms T        D/C/E/F  96 100  10  92  komut 1000/ 693  yon   -945  (ROTADAN KOPUK)
   +2104 ms T        D/C/E/F  94 100  19  91  komut 1000/ 751  yon   -946  (ROTADAN KOPUK)
   +2116 ms T        D/C/E/F  94 100  32  91  komut 1000/ 828  yon   -948  (ROTADAN KOPUK)
   +2128 ms T        D/C/E/F  93  99  71  90  komut  866/1000  yon   -949  (ROTADAN KOPUK)
   +2139 ms T        D/C/E/F  92  95  90  91  komut  695/1000  yon   -950  (ROTADAN KOPUK)
   +2149 ms T        D/C/E/F  92  79 100  91  komut  664/1000  yon   -951  (ROTADAN KOPUK)
   +2174 ms T        D/C/E/F  92  59 100  91  komut  624/1000  yon   -952  (ROTADAN KOPUK)
   +2185 ms T        D/C/E/F  94  14 100  89  komut  442/1000  yon   -953  (ROTADAN KOPUK)
   +2197 ms T        D/C/E/F  82  12 100  92  komut  535/1000  yon   -953  (ROTADAN KOPUK)
   +2209 ms T        D/C/E/F  36   9 100  92  komut  475/1000  yon   -953  (ROTADAN KOPUK)
   +2219 ms SOL_BAS  D/C/E/F   2   8 100  94  komut -1000/ 880  yon   -952  (ROTADAN KOPUK)
   +2229 ms SOL      D/C/E/F   4   3 100  91  komut -1000/ 880  yon   -952  (ROTADAN KOPUK)
   +2239 ms SOL      D/C/E/F  38   2 100  89  komut -1000/ 880  yon   -951  (ROTADAN KOPUK)
   +2250 ms SOL      D/C/E/F  79   8 100  95  komut -1000/ 880  yon   -950  (ROTADAN KOPUK)
   +2260 ms SOL      D/C/E/F  93  56 100  90  komut    0/ 880  yon   -949  (ROTADAN KOPUK)
   +2270 ms SOL      D/C/E/F  92  97 100  92  komut    0/ 880  yon   -948  (ROTADAN KOPUK)
   +2282 ms SOL      D/C/E/F  97 100 100 100  komut    0/ 880  yon   -947  (ROTADAN KOPUK)
   +2292 ms SOL      D/C/E/F  98 100 100  94  komut    0/ 880  yon   -946  (ROTADAN KOPUK)
   +2303 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -944  (ROTADAN KOPUK)
   +2314 ms SOL      D/C/E/F  97 100 100  97  komut    0/ 880  yon   -943  (ROTADAN KOPUK)
   +2325 ms SOL      D/C/E/F 100  98 100  95  komut    0/ 880  yon   -942  (ROTADAN KOPUK)
   +2336 ms SOL      D/C/E/F 100  97 100  91  komut    0/ 880  yon   -940  (ROTADAN KOPUK)
   +2346 ms SOL      D/C/E/F  98  98 100  97  komut    0/ 880  yon   -939  (ROTADAN KOPUK)
   +2359 ms SOL      D/C/E/F  98  97 100  97  komut    0/ 880  yon   -938  (ROTADAN KOPUK)
   +2369 ms SOL      D/C/E/F  98  98  99  95  komut    0/ 880  yon   -936  (ROTADAN KOPUK)
   +2381 ms SOL      D/C/E/F  97  97  97  95  komut    0/ 880  yon   -935  (ROTADAN KOPUK)
   +2392 ms SOL      D/C/E/F  98  94  98  95  komut    0/ 880  yon   -933  (ROTADAN KOPUK)
   +2402 ms SOL      D/C/E/F  97  96  98  95  komut    0/ 880  yon   -931  (ROTADAN KOPUK)
   +2412 ms SOL      D/C/E/F  98  95  99  95  komut    0/ 880  yon   -930  (ROTADAN KOPUK)
   +2422 ms SOL      D/C/E/F  98  94  98  95  komut    0/ 880  yon   -928  (ROTADAN KOPUK)
   +2434 ms SOL      D/C/E/F  98  94  98  96  komut    0/ 880  yon   -927  (ROTADAN KOPUK)
   +2445 ms SOL      D/C/E/F  98  95  99  95  komut    0/ 880  yon   -925  (ROTADAN KOPUK)
   +2455 ms SOL      D/C/E/F  97  93  99  96  komut    0/ 880  yon   -923  (ROTADAN KOPUK)
   +2467 ms SOL      D/C/E/F  97  95  98  96  komut    0/ 880  yon   -921  (ROTADAN KOPUK)
   +2477 ms SOL      D/C/E/F  96  96  99  96  komut    0/ 880  yon   -919  (ROTADAN KOPUK)
   +2487 ms SOL      D/C/E/F  96  98  98  95  komut    0/ 880  yon   -918  (ROTADAN KOPUK)
   +2498 ms SOL      D/C/E/F  97 100  99  95  komut    0/ 880  yon   -916  (ROTADAN KOPUK)
   +2508 ms SOL      D/C/E/F  98 100 100  94  komut    0/ 880  yon   -914  (ROTADAN KOPUK)
   +2519 ms SOL      D/C/E/F  98 100 100  94  komut    0/ 880  yon   -912  (ROTADAN KOPUK)
   +2529 ms SOL      D/C/E/F  97 100 100  95  komut    0/ 880  yon   -911  (ROTADAN KOPUK)
   +2542 ms SOL      D/C/E/F  96 100 100  95  komut    0/ 880  yon   -909  (ROTADAN KOPUK)
   +2553 ms SOL      D/C/E/F  98 100 100  95  komut    0/ 880  yon   -907  (ROTADAN KOPUK)
   +2564 ms SOL      D/C/E/F  98 100 100  95  komut    0/ 880  yon   -905  (ROTADAN KOPUK)
   +2574 ms SOL      D/C/E/F  98 100 100  95  komut    0/ 880  yon   -903  (ROTADAN KOPUK)
   +2584 ms SOL      D/C/E/F  98 100 100  95  komut    0/ 880  yon   -901  (ROTADAN KOPUK)
   +2594 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -900  (ROTADAN KOPUK)
   +2605 ms SOL      D/C/E/F  99 100 100  96  komut    0/ 880  yon   -898  (ROTADAN KOPUK)
   +2616 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -896  (ROTADAN KOPUK)
   +2628 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -894  (ROTADAN KOPUK)
   +2639 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -891  (ROTADAN KOPUK)
   +2651 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -889  (ROTADAN KOPUK)
   +2663 ms SOL      D/C/E/F  96 100 100  95  komut    0/ 880  yon   -887  (ROTADAN KOPUK)
   +2676 ms SOL      D/C/E/F  96 100 100  97  komut    0/ 880  yon   -884  (ROTADAN KOPUK)
   +2686 ms SOL      D/C/E/F  97 100 100  96  komut    0/ 880  yon   -883  (ROTADAN KOPUK)
   +2697 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   -881  (ROTADAN KOPUK)
   +2707 ms SOL      D/C/E/F  96 100 100  95  komut    0/ 880  yon   -879  (ROTADAN KOPUK)
   +2719 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -876  (ROTADAN KOPUK)
   +2731 ms SOL      D/C/E/F  94 100 100  96  komut    0/ 880  yon   -874  (ROTADAN KOPUK)
   +2742 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon   -872  (ROTADAN KOPUK)
   +2752 ms SOL      D/C/E/F  96  99 100  95  komut    0/ 880  yon   -870  (ROTADAN KOPUK)
   +2763 ms SOL      D/C/E/F  93  98 100  94  komut    0/ 880  yon   -868  (ROTADAN KOPUK)
   +2774 ms SOL      D/C/E/F 100  99 100  97  komut    0/ 880  yon   -866  (ROTADAN KOPUK)
   +2784 ms SOL      D/C/E/F  94  94 100  97  komut    0/ 880  yon   -863  (ROTADAN KOPUK)
   +2794 ms SOL      D/C/E/F  98  95 100  95  komut    0/ 880  yon   -861  (ROTADAN KOPUK)
   +2804 ms SOL      D/C/E/F 100  93 100  97  komut    0/ 880  yon   -859  (ROTADAN KOPUK)
   +2816 ms SOL      D/C/E/F  94  90 100  96  komut    0/ 880  yon   -856  (ROTADAN KOPUK)
   +2826 ms SOL      D/C/E/F  98  94 100  94  komut    0/ 880  yon   -854  (ROTADAN KOPUK)
   +2837 ms SOL      D/C/E/F  93  93  98  95  komut    0/ 880  yon   -852  (ROTADAN KOPUK)
   +2847 ms SOL      D/C/E/F  93  91  99  94  komut    0/ 880  yon   -850  (ROTADAN KOPUK)
   +2858 ms SOL      D/C/E/F  99  94  98  94  komut    0/ 880  yon   -847  (ROTADAN KOPUK)
   +2869 ms SOL      D/C/E/F  74  92  97  94  komut    0/ 880  yon   -845  (ROTADAN KOPUK)
   +2879 ms SOL      D/C/E/F  46  96  98  95  komut    0/ 880  yon   -843  (ROTADAN KOPUK)
   +2889 ms SOL      D/C/E/F   9  93  98  97  komut    0/ 880  yon   -840  (ROTADAN KOPUK)
   +2900 ms SOL      D/C/E/F   2  94  98  95  komut    0/ 880  yon   -838  (ROTADAN KOPUK)
   +2912 ms SOL      D/C/E/F  33  95  99  96  komut    0/ 880  yon   -836  (ROTADAN KOPUK)
   +2923 ms SOL      D/C/E/F  71  94  97  94  komut    0/ 880  yon   -833  (ROTADAN KOPUK)
   +2934 ms SOL      D/C/E/F  96  96  98  94  komut    0/ 880  yon   -830  (ROTADAN KOPUK)
   +2944 ms SOL      D/C/E/F 100  95  98  94  komut    0/ 880  yon   -828  (ROTADAN KOPUK)
   +2955 ms SOL      D/C/E/F  95  55  99  93  komut    0/ 880  yon   -825  (ROTADAN KOPUK)
   +2960 ms SOL      D/C/E/F 100  15  99  93  komut    0/ 880  yon   -824  (ROTADAN KOPUK)
   +2970 ms SOL_BIT  D/C/E/F  96   3  96  93  komut 1000/   0  yon   -821  (ROTADAN KOPUK)
   +2983 ms T        D/C/E/F  94  13  95  92  komut 1000/   0  yon   -818  (ROTADAN KOPUK)
   +2993 ms T        D/C/E/F 100  57  55  90  komut 1000/   0  yon   -816  (ROTADAN KOPUK)
   +3006 ms T        D/C/E/F 100 100   8  90  komut 1000/   0  yon   -813  (ROTADAN KOPUK)
   +3019 ms T        D/C/E/F  96 100  14  95  komut 1000/ 273  yon   -812  (ROTADAN KOPUK)
   +3030 ms T        D/C/E/F 100 100  49  77  komut 1000/ 574  yon   -811  (ROTADAN KOPUK)
   +3055 ms T        D/C/E/F  96 100  85  41  komut  997/ 882  yon   -811  (ROTADAN KOPUK)
   +3066 ms T        D/C/E/F  92 100 100   4  komut 1000/ 812  yon   -811  (ROTADAN KOPUK)
   +3079 ms T        D/C/E/F  97 100 100   4  komut 1000/ 829  yon   -811  (ROTADAN KOPUK)
   +3091 ms T        D/C/E/F  94 100 100   6  komut 1000/ 811  yon   -812  (ROTADAN KOPUK)
   +3103 ms T        D/C/E/F 100 100 100  15  komut 1000/ 819  yon   -813  (ROTADAN KOPUK)
   +3108 ms SAG_BAS  D/C/E/F 100 100 100  15  komut  880/-1000  yon   -813  (ROTADAN KOPUK)
   +3120 ms SAG      D/C/E/F  96 100 100  53  komut  880/   0  yon   -813  (ROTADAN KOPUK)
   +3132 ms SAG      D/C/E/F  97 100 100  78  komut  880/   0  yon   -814  (ROTADAN KOPUK)
   +3144 ms SAG      D/C/E/F  98 100 100  90  komut  880/   0  yon   -815  (ROTADAN KOPUK)
   +3155 ms SAG      D/C/E/F  96 100 100  97  komut  880/   0  yon   -815  (ROTADAN KOPUK)
   +3167 ms SAG      D/C/E/F  97 100 100  95  komut  880/   0  yon   -816  (ROTADAN KOPUK)
   +3178 ms SAG      D/C/E/F  93 100 100  97  komut  880/   0  yon   -817  (ROTADAN KOPUK)
   +3189 ms SAG      D/C/E/F  98 100 100  97  komut  880/   0  yon   -818  (ROTADAN KOPUK)
   +3200 ms SAG      D/C/E/F  98 100 100  97  komut  880/   0  yon   -819  (ROTADAN KOPUK)
   +3211 ms SAG      D/C/E/F  94 100 100  97  komut  880/   0  yon   -821  (ROTADAN KOPUK)
   +3221 ms SAG      D/C/E/F  95 100 100  97  komut  880/   0  yon   -822 rota   -900 hata  +78  rota  5924 mm
   +3231 ms SAG      D/C/E/F  99  96 100  96  komut  880/   0  yon   -824 rota   -900 hata  +77  rota  5926 mm
   +3242 ms SAG      D/C/E/F  93  94 100  96  komut  880/   0  yon   -825 rota   -901 hata  +75  rota  5930 mm
   +3253 ms SAG      D/C/E/F  95  96 100  97  komut  880/   0  yon   -827 rota   -900 hata  +73  rota  5936 mm
   +3263 ms SAG      D/C/E/F  93  93 100  97  komut  880/   0  yon   -829 rota   -901 hata  +72  rota  5938 mm
```

### 4. TERS_DONUS + ROTADAN_KOPMA, TERS_DONUS  (21.66 - 25.69 sn)
Yer: rota 7200 mm: onceki eleman 14 R90S (224 mm geride), sonraki 15 R90S (20 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotanin 640 mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi
- kopus aninda robotun yonu rotadan +96 derece farkli
- geri girdigi yer: rota 6584 mm, eleman 12 R90S'den 356 mm sonra (robot arada 712 mm yol gitti)
- robot SOL dondu (+96 derece, 464 ms); burada beklenen eleman 15 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 4/34/100/95
- olaydan once cizgi: -87 ms robotun SAGINDA 14 mm, -75 ms robotun SAGINDA 14 mm, -38 ms robotun SOLUNDA 15 mm, -26 ms robotun SOLUNDA 13 mm, -13 ms robotun SOLUNDA 14 mm
```
    -123 ms T        D/C/E/F  95  98   1  96  komut 1000/ 667  yon  -1078 rota  -1081 hata   +3  rota  7120 mm
    -111 ms T        D/C/E/F  93  98   3  97  komut 1000/ 669  yon  -1080 rota  -1081 hata   +1  rota  7129 mm
     -98 ms T        D/C/E/F  95  99  13  98  komut 1000/ 741  yon  -1081 rota  -1081 hata   +0  rota  7135 mm
     -87 ms T        D/C/E/F  94 100  26  97  komut 1000/ 803  yon  -1082 rota  -1081 hata   -1  rota  7143 mm
     -75 ms T        D/C/E/F  94 100  45  98  komut  985/ 894  yon  -1083 rota  -1081 hata   -2  rota  7151 mm
     -62 ms T        D/C/E/F  96  98  84  97  komut  817/1000  yon  -1085 rota  -1081 hata   -4  rota  7159 mm
     -50 ms T        D/C/E/F  95  89  96  95  komut  713/1000  yon  -1086 rota  -1081 hata   -5  rota  7168 mm
     -38 ms T        D/C/E/F 100  59 100  95  komut  670/1000  yon  -1086 rota  -1081 hata   -6  rota  7175 mm
     -26 ms T        D/C/E/F 100  46 100  93  komut  650/1000  yon  -1087 rota  -1081 hata   -6  rota  7186 mm
     -13 ms T        D/C/E/F  96  39 100  94  komut  631/1000  yon  -1087 rota  -1081 hata   -6  rota  7192 mm
      +0 ms SOL_BAS  D/C/E/F   4  34 100  95  komut -1000/ 880  yon  -1087 rota  -1081 hata   -6  rota  7200 mm
     +10 ms SOL      D/C/E/F   6   3 100  94  komut -1000/ 880  yon  -1087 rota  -1081 hata   -6  rota  7200 mm
     +20 ms SOL      D/C/E/F  50   5 100  96  komut -1000/ 880  yon  -1086 rota  -1081 hata   -5  rota  7200 mm
     +30 ms SOL      D/C/E/F  91  52 100  94  komut -1000/ 880  yon  -1086 rota  -1081 hata   -4  rota  7200 mm
     +40 ms SOL      D/C/E/F  94  99 100  95  komut -1000/ 880  yon  -1085 rota  -1081 hata   -4  rota  7200 mm
     +50 ms SOL      D/C/E/F  96 100 100  93  komut    0/ 880  yon  -1084 rota  -1081 hata   -3  rota  7200 mm
     +62 ms SOL      D/C/E/F  99 100 100  95  komut    0/ 880  yon  -1082 rota  -1081 hata   -1  rota  7200 mm
     +73 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1081 rota  -1081 hata   +0  rota  7200 mm
     +84 ms SOL      D/C/E/F  99 100 100  97  komut    0/ 880  yon  -1080 rota  -1081 hata   +1  rota  7200 mm
     +97 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon  -1078 rota  -1081 hata   +3  rota  7200 mm
    +109 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1076 rota  -1081 hata   +5  rota  7200 mm
    +120 ms SOL      D/C/E/F  97 100 100  93  komut    0/ 880  yon  -1074 rota  -1081 hata   +7  rota  7200 mm
    +131 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon  -1073 rota  -1081 hata   +8  rota  7200 mm
    +142 ms SOL      D/C/E/F  97 100 100  93  komut    0/ 880  yon  -1071 rota  -1081 hata  +10  rota  7200 mm
    +152 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1069 rota  -1081 hata  +12  rota  7200 mm
    +163 ms SOL      D/C/E/F  92 100 100  94  komut    0/ 880  yon  -1067 rota  -1081 hata  +14  rota  7202 mm
    +173 ms SOL      D/C/E/F  93 100 100  95  komut    0/ 880  yon  -1065 rota  -1081 hata  +16  rota  7205 mm
    +183 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon  -1063 rota  -1081 hata  +18  rota  7209 mm
    +194 ms SOL      D/C/E/F  95  98 100  93  komut    0/ 880  yon  -1061 rota  -1081 hata  +21  rota  7212 mm
    +205 ms SOL      D/C/E/F  93  96 100  94  komut    0/ 880  yon  -1058 rota  -1082 hata  +24  rota  7216 mm
    +215 ms SOL      D/C/E/F 100  99 100  93  komut    0/ 880  yon  -1056 rota  -1083 hata  +27  rota  7220 mm
    +226 ms SOL      D/C/E/F  92  98  99  95  komut    0/ 880  yon  -1054 rota  -1084 hata  +30  rota  7224 mm
    +236 ms SOL      D/C/E/F 100  97  98  93  komut    0/ 880  yon  -1051 rota  -1082 hata  +30  rota  7221 mm
    +247 ms SOL      D/C/E/F  94  94  97  93  komut    0/ 880  yon  -1049  (ROTADAN KOPUK)
    +257 ms SOL      D/C/E/F 100  98  96  94  komut    0/ 880  yon  -1047  (ROTADAN KOPUK)
    +268 ms SOL      D/C/E/F  95  97  97  94  komut    0/ 880  yon  -1044  (ROTADAN KOPUK)
    +278 ms SOL      D/C/E/F 100  97  96  91  komut    0/ 880  yon  -1042  (ROTADAN KOPUK)
    +290 ms SOL      D/C/E/F 100  97  96  93  komut    0/ 880  yon  -1039  (ROTADAN KOPUK)
    +301 ms SOL      D/C/E/F  97  96  97  94  komut    0/ 880  yon  -1036  (ROTADAN KOPUK)
    +311 ms SOL      D/C/E/F 100  97  96  93  komut    0/ 880  yon  -1034  (ROTADAN KOPUK)
    +322 ms SOL      D/C/E/F 100  96  97  93  komut    0/ 880  yon  -1031  (ROTADAN KOPUK)
    +333 ms SOL      D/C/E/F 100  97  97  92  komut    0/ 880  yon  -1028  (ROTADAN KOPUK)
    +343 ms SOL      D/C/E/F  99  95  97  93  komut    0/ 880  yon  -1025  (ROTADAN KOPUK)
    +353 ms SOL      D/C/E/F 100  99  98  92  komut    0/ 880  yon  -1022  (ROTADAN KOPUK)
    +364 ms SOL      D/C/E/F  97  99  96  93  komut    0/ 880  yon  -1020  (ROTADAN KOPUK)
    +375 ms SOL      D/C/E/F  98 100  96  93  komut    0/ 880  yon  -1017  (ROTADAN KOPUK)
    +385 ms SOL      D/C/E/F  73  99  98  94  komut    0/ 880  yon  -1014  (ROTADAN KOPUK)
    +395 ms SOL      D/C/E/F  26 100 100  93  komut    0/ 880  yon  -1011  (ROTADAN KOPUK)
    +405 ms SOL      D/C/E/F   2 100 100  93  komut    0/ 880  yon  -1008  (ROTADAN KOPUK)
    +415 ms SOL      D/C/E/F   3 100 100  93  komut    0/ 880  yon  -1005  (ROTADAN KOPUK)
    +426 ms SOL      D/C/E/F  38 100 100  93  komut    0/ 880  yon  -1002  (ROTADAN KOPUK)
    +436 ms SOL      D/C/E/F  86 100 100  93  komut    0/ 880  yon   -999  (ROTADAN KOPUK)
    +446 ms SOL      D/C/E/F  97  91 100  94  komut    0/ 880  yon   -997  (ROTADAN KOPUK)
    +454 ms SOL      D/C/E/F  97  43 100  94  komut    0/ 880  yon   -995  (ROTADAN KOPUK)
    +464 ms SOL_BIT  D/C/E/F  97   5 100  94  komut 1000/   0  yon   -991  (ROTADAN KOPUK)
    +477 ms T        D/C/E/F  95   4 100  92  komut 1000/   0  yon   -988  (ROTADAN KOPUK)
    +487 ms T        D/C/E/F  95  39 100  91  komut 1000/   0  yon   -985  (ROTADAN KOPUK)
    +507 ms T        D/C/E/F  95  89  91  92  komut 1000/   0  yon   -984  (ROTADAN KOPUK)
    +517 ms T        D/C/E/F  92 100   4  98  komut 1000/ 220  yon   -980  (ROTADAN KOPUK)
    +529 ms T        D/C/E/F  93 100   4  94  komut 1000/ 384  yon   -978  (ROTADAN KOPUK)
    +541 ms T        D/C/E/F  94 100  15 100  komut 1000/ 529  yon   -978  (ROTADAN KOPUK)
    +553 ms T        D/C/E/F  98 100  30  97  komut 1000/ 672  yon   -978  (ROTADAN KOPUK)
    +563 ms T        D/C/E/F  96 100  44  96  komut 1000/ 779  yon   -978  (ROTADAN KOPUK)
    +576 ms T        D/C/E/F  95 100  54  98  komut 1000/ 790  yon   -978  (ROTADAN KOPUK)
    +587 ms T        D/C/E/F  96 100  61  92  komut 1000/ 864  yon   -979  (ROTADAN KOPUK)
    +599 ms T        D/C/E/F  94 100  65 100  komut 1000/ 866  yon   -979  (ROTADAN KOPUK)
    +612 ms T        D/C/E/F  99 100  60  95  komut 1000/ 821  yon   -980  (ROTADAN KOPUK)
    +623 ms T        D/C/E/F  97 100  58  95  komut 1000/ 820  yon   -981  (ROTADAN KOPUK)
    +635 ms T        D/C/E/F  99 100  57  94  komut 1000/ 807  yon   -981  (ROTADAN KOPUK)
    +647 ms T        D/C/E/F  98 100  60  93  komut 1000/ 792  yon   -981  (ROTADAN KOPUK)
    +658 ms T        D/C/E/F  97  99  65  95  komut 1000/ 840  yon   -982  (ROTADAN KOPUK)
    +670 ms T        D/C/E/F  97  95  71  93  komut  982/ 897  yon   -982  (ROTADAN KOPUK)
    +683 ms T        D/C/E/F  95  93  52  95  komut 1000/ 813  yon   -982  (ROTADAN KOPUK)
    +695 ms T        D/C/E/F  94  93  16  97  komut 1000/ 598  yon   -983  (ROTADAN KOPUK)
    +706 ms T        D/C/E/F  97  93   2  95  komut 1000/ 483  yon   -983  (ROTADAN KOPUK)
    +718 ms T        D/C/E/F  96  76   4  96  komut 1000/ 685  yon   -983  (ROTADAN KOPUK)
    +731 ms T        D/C/E/F  95  33  79  95  komut  502/1000  yon   -984  (ROTADAN KOPUK)
    +742 ms T        D/C/E/F  93   3  97  95  komut  340/1000  yon   -984  (ROTADAN KOPUK)
    +754 ms T        D/C/E/F  80  23  98  95  komut  500/1000  yon   -985  (ROTADAN KOPUK)
    +767 ms T        D/C/E/F  41  62  99  94  komut  690/1000  yon   -985  (ROTADAN KOPUK)
    +772 ms SOL_BAS  D/C/E/F   5  62  98  95  komut -1000/ 880  yon   -985  (ROTADAN KOPUK)
    +783 ms SOL      D/C/E/F   1  87  94  91  komut -1000/ 880  yon   -985  (ROTADAN KOPUK)
    +793 ms SOL      D/C/E/F   5  90  95  91  komut -1000/ 880  yon   -984  (ROTADAN KOPUK)
    +803 ms SOL      D/C/E/F  30  92  96  95  komut -1000/ 880  yon   -984  (ROTADAN KOPUK)
    +814 ms SOL      D/C/E/F  59  92  96  90  komut    0/ 880  yon   -983  (ROTADAN KOPUK)
    +826 ms SOL      D/C/E/F  80  98  98  93  komut    0/ 880  yon   -982  (ROTADAN KOPUK)
    +836 ms SOL      D/C/E/F 100  99  99  92  komut    0/ 880  yon   -981  (ROTADAN KOPUK)
    +846 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -980  (ROTADAN KOPUK)
    +857 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -979  (ROTADAN KOPUK)
    +868 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon   -977  (ROTADAN KOPUK)
    +879 ms SOL      D/C/E/F 100 100 100  98  komut    0/ 880  yon   -976  (ROTADAN KOPUK)
    +889 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -974  (ROTADAN KOPUK)
    +899 ms SOL      D/C/E/F  99 100 100  97  komut    0/ 880  yon   -973  (ROTADAN KOPUK)
    +910 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -971  (ROTADAN KOPUK)
    +921 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   -969  (ROTADAN KOPUK)
    +931 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon   -967  (ROTADAN KOPUK)
    +941 ms SOL      D/C/E/F  97 100 100  98  komut    0/ 880  yon   -965  (ROTADAN KOPUK)
    +953 ms SOL      D/C/E/F  88 100 100  95  komut    0/ 880  yon   -962  (ROTADAN KOPUK)
    +965 ms SOL      D/C/E/F  59 100 100  96  komut    0/ 880  yon   -960  (ROTADAN KOPUK)
    +976 ms SOL      D/C/E/F  33 100 100  96  komut    0/ 880  yon   -957  (ROTADAN KOPUK)
    +987 ms SOL      D/C/E/F   8 100 100  95  komut    0/ 880  yon   -955  (ROTADAN KOPUK)
    +998 ms SOL      D/C/E/F   2 100 100  94  komut    0/ 880  yon   -952  (ROTADAN KOPUK)
   +1010 ms SOL      D/C/E/F  25 100 100  97  komut    0/ 880  yon   -949  (ROTADAN KOPUK)
   +1021 ms SOL      D/C/E/F  62 100 100  95  komut    0/ 880  yon   -947  (ROTADAN KOPUK)
   +1032 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   -944  (ROTADAN KOPUK)
   +1043 ms SOL      D/C/E/F  98 100 100  97  komut    0/ 880  yon   -941  (ROTADAN KOPUK)
   +1053 ms SOL      D/C/E/F 100  68 100  96  komut    0/ 880  yon   -939  (ROTADAN KOPUK)
   +1058 ms SOL      D/C/E/F 100  25 100  95  komut    0/ 880  yon   -938  (ROTADAN KOPUK)
   +1068 ms SOL_BIT  D/C/E/F 100   3 100  94  komut 1000/ 150  yon   -935  (ROTADAN KOPUK)
   +1078 ms T        D/C/E/F  96   4 100  94  komut 1000/ 150  yon   -932  (ROTADAN KOPUK)
   +1088 ms T        D/C/E/F  97  31 100  91  komut 1000/ 150  yon   -930  (ROTADAN KOPUK)
   +1098 ms T        D/C/E/F  96  73 100  93  komut 1000/ 150  yon   -928  (ROTADAN KOPUK)
   +1111 ms T        D/C/E/F  96  95  78  93  komut 1000/ 150  yon   -925  (ROTADAN KOPUK)
   +1121 ms T        D/C/E/F  94  94  36  96  komut 1000/ 386  yon   -924  (ROTADAN KOPUK)
   +1133 ms T        D/C/E/F  93  95   3  93  komut 1000/ 280  yon   -923  (ROTADAN KOPUK)
   +1145 ms T        D/C/E/F  91  93   2  99  komut 1000/ 471  yon   -922  (ROTADAN KOPUK)
   +1156 ms T        D/C/E/F  93  93   4  98  komut 1000/ 497  yon   -922  (ROTADAN KOPUK)
   +1169 ms T        D/C/E/F  96  91   9  93  komut 1000/ 591  yon   -921  (ROTADAN KOPUK)
   +1180 ms T        D/C/E/F  93  92  17  97  komut 1000/ 661  yon   -921  (ROTADAN KOPUK)
   +1191 ms T        D/C/E/F  90  91  27  99  komut 1000/ 725  yon   -922  (ROTADAN KOPUK)
   +1204 ms T        D/C/E/F  93  90  27  95  komut 1000/ 769  yon   -922  (ROTADAN KOPUK)
   +1217 ms T        D/C/E/F  91  92  25 100  komut 1000/ 750  yon   -923  (ROTADAN KOPUK)
   +1228 ms T        D/C/E/F  94  94  20  94  komut 1000/ 688  yon   -924  (ROTADAN KOPUK)
   +1240 ms T        D/C/E/F  97  94  10  93  komut 1000/ 634  yon   -925  (ROTADAN KOPUK)
   +1251 ms T        D/C/E/F  98  95   8  97  komut 1000/ 630  yon   -925  (ROTADAN KOPUK)
   +1264 ms T        D/C/E/F  96  97   6  94  komut 1000/ 641  yon   -926  (ROTADAN KOPUK)
   +1277 ms T        D/C/E/F  95  95   4  95  komut 1000/ 632  yon   -927  (ROTADAN KOPUK)
   +1287 ms T        D/C/E/F  99  97   2  96  komut 1000/ 623  yon   -928  (ROTADAN KOPUK)
   +1297 ms T        D/C/E/F  96 100   1  95  komut 1000/ 593  yon   -928  (ROTADAN KOPUK)
   +1309 ms T        D/C/E/F  97  99   1  96  komut 1000/ 608  yon   -929  (ROTADAN KOPUK)
   +1334 ms T        D/C/E/F  95 100   2  94  komut 1000/ 623  yon   -930  (ROTADAN KOPUK)
   +1344 ms T        D/C/E/F  97 100   2  95  komut 1000/ 637  yon   -932  (ROTADAN KOPUK)
   +1355 ms T        D/C/E/F  96 100   9  93  komut 1000/ 673  yon   -933  (ROTADAN KOPUK)
   +1367 ms T        D/C/E/F  96 100  20  95  komut 1000/ 736  yon   -934  (ROTADAN KOPUK)
   +1379 ms T        D/C/E/F  94 100  34  92  komut 1000/ 806  yon   -935  (ROTADAN KOPUK)
   +1392 ms T        D/C/E/F  94 100  50  94  komut  976/ 903  yon   -936  (ROTADAN KOPUK)
   +1405 ms T        D/C/E/F  95  98  86  94  komut  862/1000  yon   -937  (ROTADAN KOPUK)
   +1416 ms T        D/C/E/F  94  88  99  93  komut  787/1000  yon   -938  (ROTADAN KOPUK)
   +1429 ms T        D/C/E/F  94  76 100  93  komut  722/1000  yon   -938  (ROTADAN KOPUK)
   +1440 ms T        D/C/E/F  95  54 100  91  komut  704/1000  yon   -938  (ROTADAN KOPUK)
   +1452 ms T        D/C/E/F  95  49 100  91  komut  705/1000  yon   -938  (ROTADAN KOPUK)
   +1465 ms T        D/C/E/F  95  46 100  91  komut  727/1000  yon   -938  (ROTADAN KOPUK)
   +1476 ms T        D/C/E/F  94  47 100  92  komut  760/1000  yon   -938  (ROTADAN KOPUK)
   +1488 ms T        D/C/E/F  93  50 100  93  komut  815/1000  yon   -937  (ROTADAN KOPUK)
   +1501 ms T        D/C/E/F  92  63 100  95  komut  900/ 979  yon   -937  (ROTADAN KOPUK)
   +1511 ms T        D/C/E/F  92  74 100  95  komut  964/ 915  yon   -936  (ROTADAN KOPUK)
   +1523 ms T        D/C/E/F  93  83 100  94  komut 1000/ 867  yon   -935  (ROTADAN KOPUK)
   +1535 ms T        D/C/E/F  92  93  91  94  komut 1000/ 790  yon   -934  (ROTADAN KOPUK)
   +1547 ms T        D/C/E/F  93  98  28  94  komut 1000/ 452  yon   -933  (ROTADAN KOPUK)
   +1559 ms T        D/C/E/F  92  97   3  82  komut 1000/ 346  yon   -932  (ROTADAN KOPUK)
   +1567 ms SAG_BAS  D/C/E/F  94 100   9  29  komut  880/-1000  yon   -932  (ROTADAN KOPUK)
   +1578 ms SAG      D/C/E/F  93  94  55   2  komut  880/-1000  yon   -931  (ROTADAN KOPUK)
   +1588 ms SAG      D/C/E/F  89  93 100   7  komut  880/-1000  yon   -931  (ROTADAN KOPUK)
   +1599 ms SAG      D/C/E/F  94  96 100  51  komut  880/-1000  yon   -931  (ROTADAN KOPUK)
   +1610 ms SAG      D/C/E/F  90  93 100  87  komut  880/   0  yon   -931  (ROTADAN KOPUK)
   +1621 ms SAG      D/C/E/F  93  94 100  95  komut  880/   0  yon   -932  (ROTADAN KOPUK)
   +1631 ms SAG      D/C/E/F  98  96 100  98  komut  880/   0  yon   -932  (ROTADAN KOPUK)
   +1641 ms SAG      D/C/E/F  94  93 100  98  komut  880/   0  yon   -933  (ROTADAN KOPUK)
   +1651 ms SAG      D/C/E/F  94  94 100 100  komut  880/   0  yon   -934  (ROTADAN KOPUK)
   +1661 ms SAG      D/C/E/F  94  94 100  99  komut  880/   0  yon   -935  (ROTADAN KOPUK)
   +1671 ms SAG      D/C/E/F  98  95  99  97  komut  880/   0  yon   -935  (ROTADAN KOPUK)
   +1681 ms SAG      D/C/E/F  95  94  99  99  komut  880/   0  yon   -936  (ROTADAN KOPUK)
   +1692 ms SAG      D/C/E/F  94  94  99  97  komut  880/   0  yon   -937  (ROTADAN KOPUK)
   +1704 ms SAG      D/C/E/F  95  95 100  96  komut  880/   0  yon   -939  (ROTADAN KOPUK)
   +1716 ms SAG      D/C/E/F  95  92  99  97  komut  880/   0  yon   -940  (ROTADAN KOPUK)
   +1726 ms SAG      D/C/E/F  97  93  98  94  komut  880/   0  yon   -942  (ROTADAN KOPUK)
   +1736 ms SAG      D/C/E/F  95  92 100  96  komut  880/   0  yon   -943  (ROTADAN KOPUK)
   +1747 ms SAG      D/C/E/F  95  94  97  93  komut  880/   0  yon   -945  (ROTADAN KOPUK)
   +1758 ms SAG      D/C/E/F  95  94  99  95  komut  880/   0  yon   -947  (ROTADAN KOPUK)
   +1768 ms SAG      D/C/E/F  94  94  99  98  komut  880/   0  yon   -949  (ROTADAN KOPUK)
   +1778 ms SAG      D/C/E/F  94  95 100  96  komut  880/   0  yon   -951 rota   -992 hata  +41  rota  6609 mm
   +1788 ms SAG      D/C/E/F  93  98 100  95  komut  880/   0  yon   -953 rota   -991 hata  +39  rota  6613 mm
   +1799 ms SAG      D/C/E/F  92  96 100  95  komut  880/   0  yon   -955 rota   -992 hata  +37  rota  6616 mm
   +1810 ms SAG      D/C/E/F  92  99 100  99  komut  880/   0  yon   -957 rota   -992 hata  +35  rota  6619 mm
   +1820 ms SAG      D/C/E/F  93  98 100  97  komut  880/   0  yon   -959 rota   -992 hata  +32  rota  6623 mm
   +1831 ms SAG      D/C/E/F  93 100 100  93  komut  880/   0  yon   -962 rota   -991 hata  +29  rota  6628 mm
   +1841 ms SAG      D/C/E/F  92 100 100  98  komut  880/   0  yon   -964 rota   -992 hata  +27  rota  6631 mm
   +1851 ms SAG      D/C/E/F  92 100 100  93  komut  880/   0  yon   -967 rota   -991 hata  +25  rota  6634 mm
   +1862 ms SAG      D/C/E/F  91 100 100  99  komut  880/   0  yon   -969 rota   -991 hata  +22  rota  6637 mm
   +1873 ms SAG      D/C/E/F  92 100 100  93  komut  880/   0  yon   -972 rota   -992 hata  +20  rota  6640 mm
   +1883 ms SAG      D/C/E/F  92 100 100  57  komut  880/   0  yon   -974 rota   -992 hata  +17  rota  6643 mm
   +1894 ms SAG      D/C/E/F  93 100 100  19  komut  880/   0  yon   -976 rota   -991 hata  +15  rota  6646 mm
   +1904 ms SAG      D/C/E/F  93 100 100   1  komut  880/   0  yon   -979 rota   -992 hata  +12  rota  6649 mm
   +1915 ms SAG      D/C/E/F  92 100 100   3  komut  880/   0  yon   -982 rota   -992 hata  +10  rota  6652 mm
   +1926 ms SAG      D/C/E/F  93 100 100  35  komut  880/   0  yon   -985 rota   -992 hata   +7  rota  6657 mm
   +1936 ms SAG      D/C/E/F  94 100 100  78  komut  880/   0  yon   -987 rota   -992 hata   +5  rota  6660 mm
   +1946 ms SAG      D/C/E/F  93 100 100  92  komut  880/   0  yon   -990 rota   -992 hata   +2  rota  6664 mm
   +1957 ms SAG      D/C/E/F  94 100 100  94  komut  880/   0  yon   -992 rota   -993 hata   +0  rota  6666 mm
   +1968 ms SAG      D/C/E/F  94 100  14  94  komut  880/   0  yon   -995 rota   -992 hata   -3  rota  6670 mm
   +1969 ms SAG      D/C/E/F  94 100  14  94  komut  880/   0  yon   -995 rota   -992 hata   -3  rota  6670 mm
   +1980 ms SAG_BIT  D/C/E/F  91 100   3  92  komut  150/1000  yon   -999 rota   -992 hata   -7  rota  6675 mm
   +1990 ms T        D/C/E/F  91 100  13  92  komut  150/1000  yon  -1001 rota   -992 hata   -9  rota  6678 mm
   +2000 ms T        D/C/E/F  91  98  59  91  komut  150/1000  yon  -1004 rota   -992 hata  -12  rota  6682 mm
   +2012 ms T        D/C/E/F  92  69 100  92  komut  150/1000  yon  -1006 rota   -993 hata  -13  rota  6684 mm
   +2024 ms T        D/C/E/F  91  24 100  91  komut  285/1000  yon  -1008 rota   -992 hata  -16  rota  6689 mm
   +2035 ms T        D/C/E/F  95   5 100  93  komut  280/1000  yon  -1010 rota   -992 hata  -17  rota  6693 mm
   +2047 ms T        D/C/E/F  92   6 100  94  komut  457/1000  yon  -1011 rota   -992 hata  -19  rota  6699 mm
   +2059 ms T        D/C/E/F  99  18 100  93  komut  556/1000  yon  -1011 rota   -992 hata  -19  rota  6703 mm
   +2070 ms T        D/C/E/F  91  30 100  94  komut  701/1000  yon  -1011 rota   -992 hata  -19  rota  6711 mm
   +2083 ms T        D/C/E/F  94  39 100  91  komut  738/1000  yon  -1011 rota   -992 hata  -19  rota  6715 mm
   +2095 ms T        D/C/E/F  95  47  99  89  komut  793/1000  yon  -1010 rota   -992 hata  -18  rota  6723 mm
   +2106 ms T        D/C/E/F  87  47  99  93  komut  822/1000  yon  -1010 rota   -992 hata  -18  rota  6728 mm
   +2119 ms T        D/C/E/F  96  47  97  88  komut  847/1000  yon  -1009 rota   -992 hata  -17  rota  6732 mm
   +2132 ms T        D/C/E/F  89  39  97  92  komut  801/1000  yon  -1008 rota   -992 hata  -15  rota  6741 mm
   +2157 ms T        D/C/E/F  95  33  97  96  komut  781/1000  yon  -1007 rota   -992 hata  -15  rota  6747 mm
   +2168 ms T        D/C/E/F  93  18  97  90  komut  689/1000  yon  -1004 rota   -992 hata  -12  rota  6762 mm
   +2180 ms T        D/C/E/F  92  12  97  93  komut  681/1000  yon  -1003 rota   -992 hata  -11  rota  6770 mm
   +2193 ms T        D/C/E/F  92   7  99  92  komut  664/1000  yon  -1002 rota   -992 hata  -10  rota  6776 mm
   +2204 ms T        D/C/E/F  90   0  99  89  komut  640/1000  yon  -1001 rota   -992 hata   -9  rota  6782 mm
   +2216 ms T        D/C/E/F  92   0  97  91  komut  653/1000  yon  -1000 rota   -992 hata   -8  rota  6791 mm
   +2226 ms T        D/C/E/F  93   1  98  90  komut  662/1000  yon   -999 rota   -992 hata   -7  rota  6798 mm
   +2239 ms T        D/C/E/F  92  15  97  91  komut  767/1000  yon   -998 rota   -992 hata   -6  rota  6805 mm
   +2251 ms T        D/C/E/F  93  45  93  91  komut  970/ 909  yon   -996 rota   -992 hata   -4  rota  6815 mm
   +2264 ms T        D/C/E/F  92  97  62  90  komut 1000/ 490  yon   -995 rota   -992 hata   -3  rota  6821 mm
   +2276 ms T        D/C/E/F  95 100   2  90  komut 1000/ 340  yon   -994 rota   -992 hata   -2  rota  6831 mm
   +2288 ms T        D/C/E/F  95 100   9  70  komut 1000/ 340  yon   -992 rota   -992 hata   -1  rota  6837 mm
   +2296 ms SAG_BAS  D/C/E/F  94 100  53  16  komut  880/-1000  yon   -992 rota   -992 hata   +0  rota  6844 mm
   +2307 ms SAG      D/C/E/F  92 100  97   1  komut  880/-1000  yon   -991 rota   -992 hata   +0  rota  6856 mm
   +2317 ms SAG      D/C/E/F  94 100 100  21  komut  880/-1000  yon   -991 rota   -992 hata   +1  rota  6865 mm
   +2327 ms SAG      D/C/E/F  95 100 100  70  komut  880/-1000  yon   -991 rota   -992 hata   +1  rota  6869 mm
   +2337 ms SAG      D/C/E/F  91 100 100  89  komut  880/-1000  yon   -991 rota   -992 hata   +0  rota  6873 mm
   +2347 ms SAG      D/C/E/F  96 100 100  90  komut  880/   0  yon   -992 rota   -992 hata   +0  rota  6876 mm
   +2358 ms SAG      D/C/E/F  96 100 100  94  komut  880/   0  yon   -992 rota   -992 hata   -0  rota  6878 mm
   +2369 ms SAG      D/C/E/F  95 100 100  95  komut  880/   0  yon   -993 rota   -992 hata   -1  rota  6882 mm
   +2381 ms SAG      D/C/E/F  98 100 100  93  komut  880/   0  yon   -993 rota   -992 hata   -2  rota  6885 mm
   +2391 ms SAG      D/C/E/F  93 100 100  94  komut  880/   0  yon   -994 rota   -992 hata   -2  rota  6887 mm
   +2401 ms SAG      D/C/E/F  93 100 100  97  komut  880/   0  yon   -995 rota   -992 hata   -3  rota  6891 mm
   +2413 ms SAG      D/C/E/F  95 100 100  94  komut  880/   0  yon   -996 rota   -992 hata   -4  rota  6895 mm
   +2424 ms SAG      D/C/E/F 100 100 100  94  komut  880/   0  yon   -997 rota   -993 hata   -4  rota  6897 mm
   +2434 ms SAG      D/C/E/F  91 100 100  94  komut  880/   0  yon   -998 rota   -993 hata   -5  rota  6901 mm
   +2444 ms SAG      D/C/E/F  93 100 100  92  komut  880/   0  yon   -999 rota   -994 hata   -5  rota  6904 mm
   +2455 ms SAG      D/C/E/F  92 100 100  94  komut  880/   0  yon  -1001 rota   -996 hata   -5  rota  6909 mm
   +2466 ms SAG      D/C/E/F  90 100 100  94  komut  880/   0  yon  -1002 rota   -998 hata   -5  rota  6912 mm
   +2476 ms SAG      D/C/E/F  97 100 100  94  komut  880/   0  yon  -1004 rota  -1001 hata   -3  rota  6916 mm
   +2487 ms SAG      D/C/E/F  93  97 100  92  komut  880/   0  yon  -1006 rota  -1005 hata   -1  rota  6919 mm
   +2498 ms SAG      D/C/E/F  91  97 100  95  komut  880/   0  yon  -1007 rota  -1006 hata   -2  rota  6920 mm
   +2509 ms SAG      D/C/E/F  96  96 100  95  komut  880/   0  yon  -1010 rota  -1006 hata   -3  rota  6920 mm
   +2519 ms SAG      D/C/E/F  93  95 100  95  komut  880/   0  yon  -1011 rota  -1009 hata   -2  rota  6923 mm
   +2529 ms SAG      D/C/E/F  91  94 100  90  komut  880/   0  yon  -1013 rota  -1015 hata   +1  rota  6927 mm
   +2539 ms SAG      D/C/E/F  94  93 100  96  komut  880/   0  yon  -1015 rota  -1017 hata   +2  rota  6928 mm
   +2549 ms SAG      D/C/E/F  92  91 100  93  komut  880/   0  yon  -1017 rota  -1016 hata   -1  rota  6928 mm
   +2560 ms SAG      D/C/E/F  93  92 100  99  komut  880/   0  yon  -1020 rota  -1017 hata   -3  rota  6928 mm
   +2571 ms SAG      D/C/E/F  93  93 100  95  komut  880/   0  yon  -1022 rota  -1022 hata   +0  rota  6931 mm
   +2581 ms SAG      D/C/E/F  93  92  98  97  komut  880/   0  yon  -1024 rota  -1028 hata   +3  rota  6934 mm
   +2591 ms SAG      D/C/E/F  94  92  98  95  komut  880/   0  yon  -1027 rota  -1031 hata   +5  rota  6936 mm
   +2601 ms SAG      D/C/E/F  94  94  98  97  komut  880/   0  yon  -1029 rota  -1031 hata   +2  rota  6936 mm
   +2613 ms SAG      D/C/E/F  95  94  98  95  komut  880/   0  yon  -1031 rota  -1031 hata   -0  rota  6936 mm
   +2623 ms SAG      D/C/E/F  94  95  98  94  komut  880/   0  yon  -1034 rota  -1032 hata   -2  rota  6936 mm
   +2633 ms SAG      D/C/E/F  96  95  97  94  komut  880/   0  yon  -1037 rota  -1031 hata   -5  rota  6936 mm
   +2644 ms SAG      D/C/E/F  95  95  97  93  komut  880/   0  yon  -1039 rota  -1036 hata   -3  rota  6939 mm
   +2654 ms SAG      D/C/E/F  97  96  96  94  komut  880/   0  yon  -1041 rota  -1042 hata   +0  rota  6942 mm
   +2665 ms SAG      D/C/E/F  97  94  96  95  komut  880/   0  yon  -1044 rota  -1046 hata   +2  rota  6944 mm
   +2676 ms SAG      D/C/E/F  96  95  96  94  komut  880/   0  yon  -1047 rota  -1046 hata   -1  rota  6944 mm
   +2686 ms SAG      D/C/E/F  96  98  96  94  komut  880/   0  yon  -1049 rota  -1046 hata   -4  rota  6944 mm
   +2696 ms SAG      D/C/E/F  97  97  97  93  komut  880/   0  yon  -1052 rota  -1052 hata   +0  rota  6948 mm
   +2706 ms SAG      D/C/E/F  97  99  96  93  komut  880/   0  yon  -1054 rota  -1058 hata   +3  rota  6951 mm
   +2717 ms SAG      D/C/E/F  97 100  96  92  komut  880/   0  yon  -1057 rota  -1059 hata   +2  rota  6952 mm
   +2728 ms SAG      D/C/E/F  97 100  97  92  komut  880/   0  yon  -1060 rota  -1060 hata   -0  rota  6952 mm
   +2739 ms SAG      D/C/E/F  97 100  99  92  komut  880/   0  yon  -1063 rota  -1063 hata   +0  rota  6955 mm
   +2749 ms SAG      D/C/E/F  95 100 100  91  komut  880/   0  yon  -1065 rota  -1068 hata   +3  rota  6959 mm
   +2760 ms SAG      D/C/E/F  94 100 100  89  komut  880/   0  yon  -1068 rota  -1072 hata   +3  rota  6962 mm
   +2771 ms SAG      D/C/E/F  94 100 100  88  komut  880/   0  yon  -1071 rota  -1074 hata   +3  rota  6965 mm
   +2783 ms SAG      D/C/E/F  94 100 100  90  komut  880/   0  yon  -1074 rota  -1077 hata   +3  rota  6968 mm
   +2794 ms SAG      D/C/E/F  93 100 100  91  komut  880/   0  yon  -1077 rota  -1079 hata   +2  rota  6973 mm
   +2804 ms SAG      D/C/E/F  93 100 100  91  komut  880/   0  yon  -1079 rota  -1081 hata   +1  rota  6976 mm
   +2816 ms SAG      D/C/E/F  91 100 100  93  komut  880/   0  yon  -1082 rota  -1082 hata   -0  rota  6979 mm
   +2826 ms SAG      D/C/E/F  91 100 100  93  komut  880/   0  yon  -1085 rota  -1082 hata   -3  rota  6983 mm
   +2836 ms SAG      D/C/E/F  91 100 100  93  komut  880/   0  yon  -1087 rota  -1083 hata   -5  rota  6986 mm
   +2848 ms SAG      D/C/E/F  91 100 100  92  komut  880/   0  yon  -1090 rota  -1083 hata   -7  rota  6989 mm
   +2861 ms SAG      D/C/E/F  92 100 100  92  komut  880/   0  yon  -1094 rota  -1083 hata  -10  rota  6993 mm
   +2872 ms SAG      D/C/E/F  92 100 100  91  komut  880/   0  yon  -1097 rota  -1084 hata  -13  rota  6996 mm
   +2882 ms SAG      D/C/E/F  92 100 100  92  komut  880/   0  yon  -1099 rota  -1083 hata  -16  rota  7000 mm
   +2892 ms SAG      D/C/E/F  92 100 100  92  komut  880/   0  yon  -1101 rota  -1083 hata  -18  rota  7003 mm
   +2903 ms SAG      D/C/E/F  92 100 100  92  komut  880/   0  yon  -1104 rota  -1084 hata  -21  rota  7006 mm
   +2913 ms SAG      D/C/E/F  90 100 100  94  komut  880/   0  yon  -1107 rota  -1083 hata  -24  rota  7010 mm
   +2923 ms SAG      D/C/E/F  85 100 100  94  komut  880/   0  yon  -1110 rota  -1083 hata  -27  rota  7015 mm
   +2933 ms SAG      D/C/E/F  30 100 100  95  komut  880/   0  yon  -1112 rota  -1083 hata  -29  rota  7018 mm
   +2935 ms SAG      D/C/E/F  30 100 100  95  komut  880/   0  yon  -1112 rota  -1083 hata  -29  rota  7018 mm
   +2947 ms SAG_BIT  D/C/E/F   1  96 100  94  komut -850/1000  yon  -1116 rota  -1083 hata  -33  rota  7023 mm
   +2958 ms T        D/C/E/F  18  94 100  89  komut -850/1000  yon  -1118 rota  -1082 hata  -36  rota  7026 mm
   +2968 ms T        D/C/E/F  71  94 100  90  komut -850/1000  yon  -1121 rota  -1083 hata  -38  rota  7028 mm
   +2978 ms T        D/C/E/F  88  94 100  90  komut -850/1000  yon  -1123 rota  -1083 hata  -39  rota  7029 mm
   +2997 ms T        D/C/E/F  88  94 100  93  komut -850/1000  yon  -1124 rota  -1083 hata  -40  rota  7030 mm
   +3008 ms T        D/C/E/F  92  94 100  89  komut -850/1000  yon  -1126 rota  -1084 hata  -42  rota  7033 mm
   +3021 ms T        D/C/E/F  97  94  97  88  komut -850/1000  yon  -1126 rota  -1084 hata  -42  rota  7037 mm
   +3031 ms T        D/C/E/F  85  92 100 100  komut    0/1000  yon  -1126 rota  -1084 hata  -42  rota  7037 mm
   +3044 ms T        D/C/E/F  98  95  98  88  komut    0/1000  yon  -1125 rota  -1083 hata  -42  rota  7038 mm
   +3054 ms T        D/C/E/F  89  96  97  92  komut    0/1000  yon  -1124 rota  -1082 hata  -41  rota  7041 mm
   +3064 ms T        D/C/E/F 100  94  96  93  komut    0/1000  yon  -1123 rota  -1083 hata  -40  rota  7045 mm
   +3074 ms T        D/C/E/F  90  96  98  89  komut    0/1000  yon  -1121 rota  -1083 hata  -39  rota  7049 mm
   +3084 ms T        D/C/E/F 100  96  95  99  komut    0/1000  yon  -1120 rota  -1082 hata  -38  rota  7052 mm
   +3094 ms T        D/C/E/F 100  96  95  89  komut    0/1000  yon  -1118 rota  -1082 hata  -36  rota  7056 mm
   +3107 ms T        D/C/E/F  93  91  97  93  komut    0/1000  yon  -1116 rota  -1082 hata  -34  rota  7060 mm
   +3117 ms T        D/C/E/F 100  96  96  89  komut    0/1000  yon  -1114 rota  -1082 hata  -33  rota  7062 mm
   +3127 ms T        D/C/E/F  94  91  96  95  komut    0/1000  yon  -1113 rota  -1083 hata  -29  rota  7069 mm
   +3137 ms T        D/C/E/F  96  93  97  89  komut    0/1000  yon  -1110 rota  -1082 hata  -28  rota  7072 mm
   +3147 ms T        D/C/E/F 100  93  96  94  komut    0/1000  yon  -1109 rota  -1083 hata  -26  rota  7076 mm
   +3157 ms T        D/C/E/F  93  92  95  92  komut    0/1000  yon  -1106 rota  -1082 hata  -24  rota  7080 mm
   +3167 ms T        D/C/E/F 100  98  98  91  komut    0/1000  yon  -1104 rota  -1082 hata  -22  rota  7084 mm
   +3178 ms T        D/C/E/F  93  95  95  95  komut 1000/ 465  yon  -1102 rota  -1083 hata  -19  rota  7090 mm
   +3191 ms T        D/C/E/F  99  97  96  90  komut 1000/ 556  yon  -1099 rota  -1083 hata  -16  rota  7094 mm
   +3203 ms T        D/C/E/F  77  97  96  90  komut 1000/ 643  yon  -1096 rota  -1082 hata  -15  rota  7097 mm
   +3215 ms T        D/C/E/F  50  99  99  91  komut 1000/ 767  yon  -1094 rota  -1082 hata  -12  rota  7102 mm
   +3227 ms T        D/C/E/F   1 100 100  94  komut  967/ 912  yon  -1092 rota  -1082 hata  -10  rota  7109 mm
   +3238 ms T        D/C/E/F   1 100 100  92  komut  903/ 976  yon  -1090 rota  -1082 hata   -9  rota  7114 mm
   +3251 ms T        D/C/E/F   2 100 100  93  komut  875/1000  yon  -1089 rota  -1082 hata   -7  rota  7123 mm
   +3259 ms SOL_BAS  D/C/E/F  10 100 100  94  komut -1000/ 880  yon  -1088 rota  -1082 hata   -6  rota  7129 mm
   +3270 ms SOL      D/C/E/F  21 100 100  95  komut    0/ 880  yon  -1087 rota  -1082 hata   -5  rota  7134 mm
   +3282 ms SOL      D/C/E/F  37 100 100  96  komut    0/ 880  yon  -1086 rota  -1082 hata   -4  rota  7140 mm
   +3293 ms SOL      D/C/E/F  73 100 100  96  komut    0/ 880  yon  -1085 rota  -1082 hata   -2  rota  7149 mm
   +3305 ms SOL      D/C/E/F  94 100 100  93  komut    0/ 880  yon  -1084 rota  -1082 hata   -1  rota  7154 mm
   +3316 ms SOL      D/C/E/F  97 100 100  98  komut    0/ 880  yon  -1082 rota  -1082 hata   -0  rota  7157 mm
   +3326 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon  -1081 rota  -1082 hata   +1  rota  7161 mm
   +3336 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon  -1080 rota  -1083 hata   +3  rota  7165 mm
   +3348 ms SOL      D/C/E/F 100 100 100  94  komut    0/ 880  yon  -1078 rota  -1082 hata   +4  rota  7168 mm
   +3358 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1076 rota  -1082 hata   +6  rota  7173 mm
   +3368 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1074 rota  -1082 hata   +8  rota  7177 mm
   +3380 ms SOL      D/C/E/F  97 100 100  93  komut    0/ 880  yon  -1072 rota  -1082 hata  +10  rota  7181 mm
   +3390 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon  -1070 rota  -1082 hata  +13  rota  7185 mm
   +3400 ms SOL      D/C/E/F 100 100 100  92  komut    0/ 880  yon  -1068 rota  -1082 hata  +14  rota  7188 mm
   +3411 ms SOL      D/C/E/F  96 100 100  96  komut    0/ 880  yon  -1065 rota  -1082 hata  +17  rota  7192 mm
   +3422 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1063 rota  -1082 hata  +19  rota  7195 mm
   +3432 ms SOL      D/C/E/F 100 100 100  95  komut    0/ 880  yon  -1061 rota  -1082 hata  +21  rota  7198 mm
   +3443 ms SOL      D/C/E/F  97 100  91  92  komut    0/ 880  yon  -1058 rota  -1083 hata  +25  rota  7204 mm
   +3453 ms SOL      D/C/E/F 100 100  77  94  komut    0/ 880  yon  -1056 rota  -1083 hata  +26  rota  7207 mm
   +3465 ms SOL      D/C/E/F 100  96 100  88  komut    0/ 880  yon  -1053 rota  -1083 hata  +29  rota  7211 mm
   +3476 ms SOL      D/C/E/F 100  97 100  42  komut    0/ 880  yon  -1051 rota  -1083 hata  +32  rota  7214 mm
   +3486 ms SOL      D/C/E/F  94  91 100   3  komut    0/ 880  yon  -1048 rota  -1082 hata  +34  rota  7216 mm
   +3498 ms SOL      D/C/E/F 100  93 100   8  komut    0/ 880  yon  -1045 rota  -1079 hata  +34  rota  7216 mm
   +3509 ms SOL      D/C/E/F  99  92 100  92  komut    0/ 880  yon  -1042  (ROTADAN KOPUK)
   +3519 ms SOL      D/C/E/F  97  91  99  94  komut    0/ 880  yon  -1040  (ROTADAN KOPUK)
   +3530 ms SOL      D/C/E/F  98  95  97  93  komut    0/ 880  yon  -1037  (ROTADAN KOPUK)
   +3540 ms SOL      D/C/E/F  94  92  96  93  komut    0/ 880  yon  -1035  (ROTADAN KOPUK)
   +3550 ms SOL      D/C/E/F 100  93  98  92  komut    0/ 880  yon  -1032  (ROTADAN KOPUK)
   +3561 ms SOL      D/C/E/F  95  92  98  93  komut    0/ 880  yon  -1029  (ROTADAN KOPUK)
   +3571 ms SOL      D/C/E/F 100  93  98  93  komut    0/ 880  yon  -1027  (ROTADAN KOPUK)
   +3581 ms SOL      D/C/E/F  96  94  97  93  komut    0/ 880  yon  -1024  (ROTADAN KOPUK)
   +3591 ms SOL      D/C/E/F  97  92  97  94  komut    0/ 880  yon  -1021  (ROTADAN KOPUK)
   +3602 ms SOL      D/C/E/F  97  93  97  95  komut    0/ 880  yon  -1018  (ROTADAN KOPUK)
   +3613 ms SOL      D/C/E/F  96  95  98  95  komut    0/ 880  yon  -1015  (ROTADAN KOPUK)
   +3623 ms SOL      D/C/E/F  97  97  98  95  komut    0/ 880  yon  -1012  (ROTADAN KOPUK)
   +3633 ms SOL      D/C/E/F  96  99  98  95  komut    0/ 880  yon  -1009  (ROTADAN KOPUK)
   +3645 ms SOL      D/C/E/F  96 100  97  95  komut    0/ 880  yon  -1006  (ROTADAN KOPUK)
   +3657 ms SOL      D/C/E/F  97 100  99  96  komut    0/ 880  yon  -1003  (ROTADAN KOPUK)
   +3669 ms SOL      D/C/E/F  97 100  99  96  komut    0/ 880  yon   -999  (ROTADAN KOPUK)
   +3679 ms SOL      D/C/E/F  97 100 100  96  komut    0/ 880  yon   -996  (ROTADAN KOPUK)
   +3689 ms SOL      D/C/E/F  97 100 100  97  komut    0/ 880  yon   -993  (ROTADAN KOPUK)
   +3700 ms SOL      D/C/E/F  97 100 100  96  komut    0/ 880  yon   -990  (ROTADAN KOPUK)
   +3711 ms SOL      D/C/E/F  98 100 100  96  komut    0/ 880  yon   -987  (ROTADAN KOPUK)
   +3721 ms SOL      D/C/E/F  97 100 100  96  komut    0/ 880  yon   -985  (ROTADAN KOPUK)
   +3731 ms SOL      D/C/E/F  97 100 100  94  komut    0/ 880  yon   -982  (ROTADAN KOPUK)
   +3742 ms SOL      D/C/E/F  96 100 100  92  komut    0/ 880  yon   -979  (ROTADAN KOPUK)
   +3753 ms SOL      D/C/E/F  96 100 100  70  komut    0/ 880  yon   -976  (ROTADAN KOPUK)
   +3764 ms SOL      D/C/E/F  96 100 100  37  komut    0/ 880  yon   -973  (ROTADAN KOPUK)
   +3769 ms SOL      D/C/E/F  97 100 100   6  komut    0/ 880  yon   -971  (ROTADAN KOPUK)
   +3779 ms SOL_BIT  D/C/E/F  92 100 100   0  komut 1000/-850  yon   -968  (ROTADAN KOPUK)
   +3789 ms T        D/C/E/F  92 100 100   0  komut 1000/-850  yon   -965  (ROTADAN KOPUK)
   +3800 ms T        D/C/E/F  91 100 100   0  komut 1000/-850  yon   -962  (ROTADAN KOPUK)
   +3812 ms T        D/C/E/F  92 100 100   0  komut 1000/-850  yon   -960  (ROTADAN KOPUK)
   +3825 ms T        D/C/E/F  87 100 100   0  komut 1000/-850  yon   -957  (ROTADAN KOPUK)
   +3837 ms T        D/C/E/F  95 100 100   0  komut 1000/-850  yon   -955  (ROTADAN KOPUK)
   +3847 ms T        D/C/E/F  94  99 100   0  komut 1000/-850  yon   -954  (ROTADAN KOPUK)
   +3867 ms T        D/C/E/F  99 100 100   0  komut 1000/-850  yon   -954  (ROTADAN KOPUK)
   +3877 ms T        D/C/E/F  87  98 100   0  komut 1000/   0  yon   -953  (ROTADAN KOPUK)
   +3887 ms T        D/C/E/F  93  97  85   0  komut 1000/   0  yon   -954  (ROTADAN KOPUK)
   +3897 ms T        D/C/E/F  93  96  67   0  komut 1000/   0  yon   -955  (ROTADAN KOPUK)
   +3907 ms T        D/C/E/F  91  96  38   0  komut 1000/ 536  yon   -955  (ROTADAN KOPUK)
   +3920 ms T        D/C/E/F  92  89  13   0  komut 1000/ 502  yon   -957  (ROTADAN KOPUK)
   +3931 ms T        D/C/E/F  90  91   0   0  komut 1000/ 510  yon   -959  (ROTADAN KOPUK)
   +3943 ms T        D/C/E/F  90  88   0   0  komut 1000/ 575  yon   -960  (ROTADAN KOPUK)
   +3955 ms T        D/C/E/F  88  73   0   0  komut 1000/ 652  yon   -962  (ROTADAN KOPUK)
   +3965 ms T        D/C/E/F  89  39   0   0  komut 1000/ 847  yon   -963  (ROTADAN KOPUK)
   +3977 ms T        D/C/E/F  88   0   0   0  komut  886/ 993  yon   -965  (ROTADAN KOPUK)
   +3989 ms K        D/C/E/F  27   0   0   0  komut  940/ 940  yon   -966  (ROTADAN KOPUK)
   +3999 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon   -967  (ROTADAN KOPUK)
   +4009 ms K        D/C/E/F   0   0   0   0  komut  940/ 940  yon   -968  (ROTADAN KOPUK)
   +4020 ms T        D/C/E/F   0   0   0   0  komut  834/1000  yon   -969  (ROTADAN KOPUK)
   +4031 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   -969 rota  -1003 hata  +34  rota  7216 mm
```

## Kavsaklar
- eleman 13 X, 12.5 sn: K algisi yok, donus [('SAG', -78), ('SAG', -79), ('SAG', 0), ('SAG', -95), ('SAG', -44), ('SOL', 97), ('SAG', -98), ('SOL', 131), ('SAG', -70), ('SAG', -89), ('SAG', -82), ('SOL', 96), ('SOL', 50), ('SAG', -67)], yon degisimi -380 -> ZIKZAKLA gecti (14 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  627 | 11.9 /  4.0 |  8.0 | 3 |  89% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.75 | SAG |  -79 |  448 | 1 R90S (-6) | kose | 92/100/64/10
  2.04 | SAG |  -93 |  553 | 2 L90S (-76) | TERS | 97/25/79/2
  3.01 | SAG |   -0 |    4 | 1 R90S (-103) | kose | 36/98/30/24
  3.54 | SAG |  -98 |  571 | 34 R90S (+253) | kose | 95/53/100/28
  4.38 | SAG |  -97 |  590 | 4 R60S (-101) | kose | 98/8/100/30
  5.25 | SAG |  -99 |  580 | 5 R90C (-52) | kose | 94/96/53/23
  6.09 | SOL |   +2 |   24 | 6 GAP (+16) | duzeltme | 15/65/98/94
  6.50 | SOL |  +94 |  497 | 6 GAP (+174) | duzeltme | 15/84/0/97
  7.17 | SAG |  -26 |  234 | 10 R90C (-73) | kose | 94/100/100/25
  7.52 | SAG |  -66 |  418 | 10 R90C (+32) | kose | 96/8/37/23
  8.79 | SAG |  -79 |  438 | 11 R90C (-35) | kose | 93/96/80/23
  9.43 | SAG |  -74 |  389 | 11 R90C (+244) | kose | 93/97/54/31
 10.26 | SOL |  +95 |  490 | 12 R90S (+124) | TERS | 3/71/98/93
 10.92 | SAG |  -26 |  223 | - | kopukken | 100/100/100/31
 11.45 | SOL |   -0 |   10 | 11 R90C (+274) | ters_kipirti | 33/99/68/91
 12.02 | SAG |  -79 |  421 | 12 R90S (-40) | kose | 94/99/100/15
 12.71 | SAG |  -78 |  401 | 14 R90S (-41) | kose | 98/100/67/27
 13.53 | SAG |  -79 |  423 | 15 R90S (-17) | kose | 94/92/53/26
 14.22 | SAG |   -0 |   16 | 15 R90S (+156) | kose | 90/100/1/6
 14.83 | SAG |  -95 |  480 | 16 R90S (+0) | kose | 97/98/3/4
 15.54 | SAG |  -44 |  284 | 16 R90S (+181) | kose | 92/99/93/6
 16.26 | SOL |  +97 |  471 | - | kopukken | 18/10/100/93
 17.05 | SAG |  -98 |  522 | - | kopukken | 97/100/100/26
 18.03 | SOL | +131 |  751 | - | kopukken | 2/8/100/94
 18.92 | SAG |  -70 |  383 | - | kopukken | 100/100/100/15
 19.52 | SAG |  -89 |  423 | 12 R90S (-38) | kose | 96/99/4/31
 20.83 | SAG |  -82 |  401 | 14 R90S (-27) | kose | 97/100/1/24
 21.66 | SOL |  +96 |  464 | 15 R90S (-20) | TERS | 4/34/100/95
 22.43 | SOL |  +50 |  296 | - | kopukken | 5/62/98/95
 23.23 | SAG |  -67 |  413 | - | kopukken | 94/100/9/29
 23.96 | SAG | -124 |  651 | 14 R90S (-60) | kose | 94/100/53/16
 24.92 | SOL | +120 |  520 | 15 R90S (-91) | TERS | 10/100/100/94

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 32 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.75 | Sağ | 10 | 64 | Yay | üst kenar sonu köşesi |
| 2 | 2.04 | Sağ | 2 | 79 | Yay | iç basamak |
| 3 | 3.01 | Sağ | 24 | 30 | Keskin | üst kenar sonu köşesi |
| 4 | 3.54 | Sağ | 28 | 100 | Yay | sol üst köşe (bitişten önce) |
| 5 | 4.38 | Sağ | 30 | 100 | Yay | çapraz sonu |
| 6 | 5.25 | Sağ | 23 | 53 | Yay | sağ üst yuvarlak köşe |
| 7 | 6.09 | Sol | 15 | 65 | Yay | kesikli bölüm |
| 8 | 6.50 | Sol | 15 | 84 | Yay | kesikli bölüm |
| 9 | 7.17 | Sağ | 25 | 100 | Yay | S viraj sonu |
| 10 | 7.52 | Sağ | 23 | 37 | Keskin | S viraj sonu |
| 11 | 8.79 | Sağ | 23 | 80 | Yay | sağ alt yuvarlak köşe |
| 12 | 9.43 | Sağ | 31 | 54 | Yay | sağ alt yuvarlak köşe |
| 13 | 10.26 | Sol | 3 | 71 | Yay | sağ kare girişi |
| 14 | 10.92 | Sağ | 31 | 100 | Yay | Konum belirsiz |
| 15 | 11.45 | Sol | 33 | 99 | Yay | sağ alt yuvarlak köşe |
| 16 | 12.02 | Sağ | 15 | 100 | Yay | sağ kare girişi |
| 17 | 12.71 | Sağ | 27 | 67 | Yay | sağ kare 1. köşe |
| 18 | 13.53 | Sağ | 26 | 53 | Yay | sağ kare 2. köşe |
| 19 | 14.22 | Sağ | 6 | 1 | Keskin | sağ kare 2. köşe |
| 20 | 14.83 | Sağ | 4 | 3 | Keskin | sağ kare 3. köşe |
| 21 | 15.54 | Sağ | 6 | 93 | Yay | sağ kare 3. köşe |
| 22 | 16.26 | Sol | 18 | 10 | Keskin | Konum belirsiz |
| 23 | 17.05 | Sağ | 26 | 100 | Yay | Konum belirsiz |
| 24 | 18.03 | Sol | 2 | 8 | Keskin | Konum belirsiz |
| 25 | 18.92 | Sağ | 15 | 100 | Yay | Konum belirsiz |
| 26 | 19.52 | Sağ | 31 | 4 | Keskin | sağ kare girişi |
| 27 | 20.83 | Sağ | 24 | 1 | Keskin | sağ kare 1. köşe |
| 28 | 21.66 | Sol | 4 | 34 | Keskin | sağ kare 2. köşe |
| 29 | 22.43 | Sol | 5 | 62 | Yay | Konum belirsiz |
| 30 | 23.23 | Sağ | 29 | 9 | Keskin | Konum belirsiz |
| 31 | 23.96 | Sağ | 16 | 53 | Yay | sağ kare 1. köşe |
| 32 | 24.92 | Sol | 10 | 100 | Yay | sağ kare 2. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.74 | 0.75 | Sağ | 10 | altı | üst kenar sonu köşesi | 0.75 sn dönüş başladı (okuma 10), 79° / 448 ms, keskin köşe |
| 0.78 | 0.78 | Sağ | 42 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 0.96 | 1.02 | Sol | 41 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.09 | 1.10 | Sağ | 36 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.14 | 1.14 | Sağ | 31 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 2.06 | 2.06 | Sağ | 56 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 2.52 | 2.53 | Sağ | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.00 | 3.01 | Sağ | 24 | altı | üst kenar sonu köşesi | 3.01 sn dönüş başladı (okuma 24), 0° / 4 ms, keskin köşe |
| 3.01 | 3.01 | Sol | 36 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 3.04 | 3.04 | Sol | 46 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 3.04 | 3.05 | Sağ | 20 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 3.54 | 3.54 | Sağ | 28 | altı | sol üst köşe (bitişten önce) | 3.54 sn dönüş başladı (okuma 28), 98° / 571 ms, keskin köşe |
| 3.56 | 3.57 | Sağ | 16 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 4.05 | 4.06 | Sağ | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 4.38 | 4.38 | Sağ | 30 | altı | çapraz sonu | 4.38 sn dönüş başladı (okuma 30), 97° / 590 ms, keskin köşe |
| 4.40 | 4.42 | Sağ | 16 | altı | çapraz sonu | Yeni dönüş yok |
| 4.89 | 4.90 | Sağ | 12 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.92 | 4.92 | Sağ | 52 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 5.25 | 5.25 | Sağ | 23 | altı | sağ üst yuvarlak köşe | 5.25 sn dönüş başladı (okuma 23), 99° / 580 ms |
| 5.27 | 5.28 | Sağ | 17 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.74 | 5.74 | Sağ | 33 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.77 | 5.78 | Sağ | 24 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.08 | 6.09 | Sol | 15 | altı | kesikli bölüm | 6.09 sn dönüş başladı (okuma 15), 2° / 24 ms |
| 6.11 | 6.11 | Sol | 15 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.11 | 6.11 | Sağ | 45 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.15 | 6.15 | Sağ | 56 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.49 | 6.50 | Sol | 15 | altı | kesikli bölüm | 6.50 sn dönüş başladı (okuma 15), 94° / 497 ms |
| 6.52 | 6.52 | Sol | 26 | altı | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.91 | 6.95 | Sol | 10 | altı | S viraj 2 ile S viraj sonu arası | Yeni dönüş yok |
| 7.12 | 7.17 | Sağ | 12 | altı | S viraj sonu | 7.17 sn dönüş başladı (okuma 25), 26° / 234 ms |
| 7.31 | 7.33 | Sağ | 12 | altı | S viraj sonu | Yeni dönüş yok |
| 7.51 | 7.52 | Sağ | 23 | altı | S viraj sonu | 7.52 sn dönüş başladı (okuma 23), 66° / 418 ms |
| 7.55 | 7.56 | Sağ | 22 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.85 | 7.86 | Sağ | 14 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.89 | 7.90 | Sağ | 25 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 8.79 | 8.79 | Sağ | 23 | altı | sağ alt yuvarlak köşe | 8.79 sn dönüş başladı (okuma 23), 79° / 438 ms |
| 8.82 | 8.82 | Sağ | 44 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 9.13 | 9.15 | Sağ | 12 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 9.18 | 9.18 | Sağ | 23 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 9.42 | 9.43 | Sağ | 31 | altı | sağ alt yuvarlak köşe | 9.43 sn dönüş başladı (okuma 31), 74° / 389 ms |
| 9.47 | 9.49 | Sağ | 26 | altı | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.69 | 9.71 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.76 | 9.76 | Sağ | 26 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.25 | 10.25 | Sol | 40 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 10.28 | 10.28 | Sol | 34 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 10.66 | 10.66 | Sol | 64 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 10.70 | 10.70 | Sol | 37 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 10.89 | 10.94 | Sağ | 17 | altı | Konum belirsiz | 10.92 sn dönüş başladı (okuma 31), 26° / 223 ms |
| 11.05 | 11.08 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 11.45 | 11.45 | Sol | 33 | altı | sağ alt yuvarlak köşe | 11.45 sn dönüş başladı (okuma 33), 0° / 10 ms |
| 11.46 | 11.46 | Sağ | 44 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 11.48 | 11.48 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 11.48 | 11.49 | Sağ | 22 | altı | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 12.02 | 12.02 | Sağ | 15 | altı | sağ kare girişi | 12.02 sn dönüş başladı (okuma 15), 79° / 421 ms, keskin köşe |
| 12.05 | 12.07 | Sağ | 12 | altı | sağ kare girişi | Yeni dönüş yok |
| 12.35 | 12.36 | Sağ | 19 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 12.39 | 12.40 | Sağ | 17 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 12.71 | 12.71 | Sağ | 27 | altı | sağ kare 1. köşe | 12.71 sn dönüş başladı (okuma 27), 78° / 401 ms, keskin köşe |
| 12.76 | 12.78 | Sağ | 20 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 13.02 | 13.03 | Sağ | 31 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 13.06 | 13.09 | Sağ | 26 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 13.52 | 13.53 | Sağ | 26 | altı | sağ kare 2. köşe | 13.53 sn dönüş başladı (okuma 26), 79° / 423 ms, keskin köşe |
| 13.56 | 13.56 | Sağ | 11 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 13.87 | 13.87 | Sağ | 39 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 13.89 | 13.91 | Sağ | 10 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 14.21 | 14.21 | Sağ | 49 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 14.24 | 14.24 | Sol | 30 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 14.25 | 14.25 | Sağ | 69 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 14.26 | 14.26 | Sol | 11 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 14.82 | 14.82 | Sağ | 37 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 14.85 | 14.85 | Sağ | 49 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 15.21 | 15.22 | Sağ | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.26 | 15.26 | Sağ | 39 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.54 | 15.54 | Sağ | 43 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 15.57 | 15.59 | Sağ | 28 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 15.73 | 15.75 | Sağ | 11 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.78 | 15.79 | Sağ | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.26 | 16.26 | Sol | 18 | altı | Konum belirsiz | 16.26 sn dönüş başladı (okuma 18), 97° / 471 ms |
| 16.28 | 16.29 | Sol | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 16.65 | 16.65 | Sol | 36 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 16.68 | 16.69 | Sol | 27 | altı | Konum belirsiz | Yeni dönüş yok |
| 17.02 | 17.07 | Sağ | 8 | altı | Konum belirsiz | 17.05 sn dönüş başladı (okuma 26), 98° / 522 ms |
| 17.13 | 17.13 | Sağ | 39 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.48 | 17.49 | Sağ | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 17.52 | 17.53 | Sağ | 31 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.02 | 18.02 | Sol | 36 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 18.05 | 18.05 | Sol | 38 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 18.68 | 18.70 | Sol | 9 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.72 | 18.73 | Sol | 33 | altı | Konum belirsiz | Yeni dönüş yok |
| 18.86 | 18.86 | Sağ | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 18.91 | 18.93 | Sağ | 15 | altı | Konum belirsiz | 18.92 sn dönüş başladı (okuma 15), 70° / 383 ms |
| 19.20 | 19.22 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | Yeni dönüş yok |
| 19.25 | 19.26 | Sağ | 18 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | Yeni dönüş yok |
| 19.52 | 19.52 | Sağ | 31 | altı | sağ kare girişi | 19.52 sn dönüş başladı (okuma 31), 89° / 423 ms, keskin köşe |
| 19.55 | 19.56 | Sağ | 25 | altı | sağ kare girişi | Yeni dönüş yok |
| 19.84 | 19.85 | Sağ | 28 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.89 | 19.90 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.83 | 20.83 | Sağ | 24 | altı | sağ kare 1. köşe | 20.83 sn dönüş başladı (okuma 24), 82° / 401 ms, keskin köşe |
| 20.86 | 20.88 | Sağ | 28 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 21.14 | 21.16 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.18 | 21.19 | Sağ | 30 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.68 | 21.68 | Sol | 50 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.05 | 22.06 | Sol | 26 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.09 | 22.09 | Sol | 38 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 22.43 | 22.43 | Sol | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 22.46 | 22.48 | Sol | 30 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.63 | 22.65 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.67 | 22.68 | Sol | 25 | altı | Konum belirsiz | Yeni dönüş yok |
| 23.23 | 23.23 | Sağ | 29 | altı | Konum belirsiz | 23.23 sn dönüş başladı (okuma 29), 67° / 413 ms |
| 23.26 | 23.26 | Sağ | 51 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 23.55 | 23.56 | Sağ | 19 | altı | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 23.59 | 23.59 | Sağ | 35 | üstü veya eşit | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 23.95 | 23.96 | Sağ | 16 | altı | sağ kare 1. köşe | 23.96 sn dönüş başladı (okuma 16), 124° / 651 ms, keskin köşe |
| 23.98 | 23.99 | Sağ | 21 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 24.59 | 24.60 | Sol | 30 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 24.62 | 24.63 | Sol | 18 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 24.88 | 24.88 | Sol | 50 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.92 | 24.95 | Sol | 10 | altı | sağ kare 2. köşe | 24.92 sn dönüş başladı (okuma 10), 120° / 520 ms, keskin köşe |
| 25.14 | 25.14 | Sağ | 42 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.16 | 25.16 | Sağ | 8 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 25.41 | 25.43 | Sağ | 37 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 25.65 | 25.65 | Sol | 27 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.8, 2 L90S 2.3, 3 L60S 4.1, 4 R60S 4.7, 5 R90C 5.3, 6 GAP 6.0, 7 R90C 6.9, 8 L90C 6.9, 9 L90C 6.9, 10 R90C 7.4, 11 R90C 8.9, 12 R90S 9.5, 13 X 12.6, 14 R90S 12.8, 15 R90S 13.5, 16 R90S 14.6

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_olay1.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_olay2.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_olay3.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test20/2026-12-01-kuzeyking-yarisma-saha-gap-test20_olay4.png
