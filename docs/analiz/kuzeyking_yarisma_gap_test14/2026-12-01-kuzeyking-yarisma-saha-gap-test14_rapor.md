# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test14

Kaynak: YOGUN bellek kaydi (2946 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 33.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 92, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12239 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 39 (kose 28, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 4, TERS 4), donuslerde toplam 15.7 sn. Ani teker komut degisimi 145 (4.4/sn).

## Kritik olaylar

### 1. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (27.70 - 33.06 sn)
Yer: rota 12276 mm: onceki eleman 15 L90S (120 mm geride), sonraki 14 L90S (124 mm ileride)
- KOK SEBEP ADAYI: 27.70 sn'de eleman 14 L90S'de robot 90 yerine 247 derece dondu (fazla donme)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -99 derece farkli
- geri girdigi yer: rota 12304 mm, eleman 15 L90S'den 148 mm sonra (robot arada 328 mm yol gitti)
- robot SAG dondu (-247 derece, 1233 ms); burada beklenen eleman 14 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 84/83/85/15
- olaydan once cizgi: -56 ms robotun SOLUNDA 2 mm, -46 ms robotun SOLUNDA 4 mm, -34 ms robotun SOLUNDA 0 mm, -21 ms robotun SAGINDA 17 mm, -9 ms robotun SAGINDA 30 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -116 ms T        D/C/E/F  79  88  50  89  komut 1000/ 892  yon   +839 rota   +814 hata  +24  rota 12212 mm
    -103 ms T        D/C/E/F  83  88  77  91  komut  879/1000  yon   +838 rota   +814 hata  +24  rota 12218 mm
     -91 ms T        D/C/E/F  73  81  83  86  komut  834/1000  yon   +838 rota   +814 hata  +24  rota 12223 mm
     -79 ms T        D/C/E/F  77  84  85  82  komut  835/1000  yon   +838 rota   +814 hata  +23  rota 12228 mm
     -69 ms T        D/C/E/F  78  82  87  87  komut  878/1000  yon   +837 rota   +814 hata  +23  rota 12234 mm
     -56 ms T        D/C/E/F  75  80  83  77  komut  889/1000  yon   +837 rota   +814 hata  +22  rota 12243 mm
     -46 ms T        D/C/E/F  73  79  81  78  komut  914/1000  yon   +836 rota   +814 hata  +22  rota 12249 mm
     -34 ms T        D/C/E/F  76  82  83  76  komut  952/ 967  yon   +836 rota   +814 hata  +22  rota 12255 mm
     -21 ms T        D/C/E/F  84  87  84  65  komut  975/ 944  yon   +836 rota   +814 hata  +22  rota 12264 mm
      -9 ms T        D/C/E/F  88  87  87  37  komut 1000/ 786  yon   +836 rota   +814 hata  +22  rota 12270 mm
      +0 ms SAG_BAS  D/C/E/F  84  83  85  15  komut  880/-1000  yon   +837 rota   +814 hata  +22  rota 12276 mm
     +10 ms SAG      D/C/E/F  79  79  82   2  komut  880/-1000  yon   +837 rota   +814 hata  +23  rota 12282 mm
     +20 ms SAG      D/C/E/F  82  81  80   0  komut  880/-1000  yon   +837 rota   +814 hata  +23  rota 12287 mm
     +32 ms SAG      D/C/E/F  89  87  89   0  komut  880/-1000  yon   +837 rota   +814 hata  +23  rota 12296 mm
     +42 ms SAG      D/C/E/F  92  89  90   0  komut  880/-1000  yon   +837 rota   +814 hata  +23  rota 12298 mm
     +53 ms SAG      D/C/E/F 100  95  92   0  komut  880/   0  yon   +837 rota   +814 hata  +23  rota 12301 mm
     +64 ms SAG      D/C/E/F  99  92  86   6  komut  880/   0  yon   +836 rota   +814 hata  +22  rota 12303 mm
     +75 ms SAG      D/C/E/F  94  89  43  42  komut  880/   0  yon   +836 rota   +814 hata  +22  rota 12306 mm
     +85 ms SAG      D/C/E/F 100  83   8  78  komut  880/   0  yon   +835 rota   +814 hata  +21  rota 12309 mm
     +97 ms SAG      D/C/E/F  98  33   1  93  komut  880/   0  yon   +835 rota   +814 hata  +21  rota 12312 mm
    +107 ms SAG      D/C/E/F  45   2  30  83  komut  880/   0  yon   +834 rota   +814 hata  +20  rota 12315 mm
    +117 ms SAG      D/C/E/F   2   1  73  83  komut  880/   0  yon   +833 rota   +814 hata  +19  rota 12319 mm
    +129 ms SAG      D/C/E/F   0  17 100  90  komut  880/   0  yon   +831 rota   +814 hata  +18  rota 12321 mm
    +139 ms SAG      D/C/E/F  11  64 100  95  komut  880/   0  yon   +830 rota   +814 hata  +16  rota 12324 mm
    +150 ms SAG      D/C/E/F  57  92 100  85  komut  880/   0  yon   +829 rota   +814 hata  +15  rota 12327 mm
    +162 ms SAG      D/C/E/F 100  96 100  80  komut  880/   0  yon   +827 rota   +814 hata  +13  rota 12331 mm
    +172 ms SAG      D/C/E/F  96 100 100  87  komut  880/   0  yon   +825 rota   +814 hata  +12  rota 12334 mm
    +183 ms SAG      D/C/E/F  88  99 100  81  komut  880/   0  yon   +824 rota   +814 hata  +10  rota 12337 mm
    +195 ms SAG      D/C/E/F  86 100  95  81  komut  880/   0  yon   +822 rota   +813 hata   +9  rota 12339 mm
    +206 ms SAG      D/C/E/F  87 100  96  86  komut  880/   0  yon   +819 rota   +814 hata   +6  rota 12344 mm
    +217 ms SAG      D/C/E/F  92  98  99  94  komut  880/   0  yon   +817 rota   +813 hata   +4  rota 12347 mm
    +229 ms SAG      D/C/E/F  94  97 100  98  komut  880/   0  yon   +815 rota   +813 hata   +2  rota 12350 mm
    +240 ms SAG      D/C/E/F  97  96  98 100  komut  880/   0  yon   +813 rota   +814 hata   -1  rota 12354 mm
    +253 ms SAG      D/C/E/F 100  96 100 100  komut  880/   0  yon   +810 rota   +813 hata   -4  rota 12357 mm
    +264 ms SAG      D/C/E/F 100  97  98 100  komut  880/   0  yon   +807 rota   +813 hata   -6  rota 12360 mm
    +274 ms SAG      D/C/E/F 100  94  96 100  komut  880/   0  yon   +805 rota   +813 hata   -7  rota 12363 mm
    +285 ms SAG      D/C/E/F  95  94 100 100  komut  880/   0  yon   +803 rota   +813 hata  -10  rota 12368 mm
    +296 ms SAG      D/C/E/F  91  92 100 100  komut  880/   0  yon   +800 rota   +813 hata  -12  rota 12371 mm
    +306 ms SAG      D/C/E/F  88  91 100  99  komut  880/   0  yon   +798 rota   +813 hata  -15  rota 12374 mm
    +316 ms SAG      D/C/E/F  88  90 100  96  komut  880/   0  yon   +796 rota   +813 hata  -17  rota 12376 mm
    +327 ms SAG      D/C/E/F  87  89 100  93  komut  880/   0  yon   +794 rota   +813 hata  -19  rota 12379 mm
    +338 ms SAG      D/C/E/F  89  88 100  96  komut  880/   0  yon   +791 rota   +812 hata  -21  rota 12382 mm
    +350 ms SAG      D/C/E/F  89  91  98  99  komut  880/   0  yon   +789 rota   +813 hata  -25  rota 12386 mm
    +360 ms SAG      D/C/E/F  90  91  97 100  komut  880/   0  yon   +786 rota   +813 hata  -27  rota 12389 mm
    +370 ms SAG      D/C/E/F  89  92  97 100  komut  880/   0  yon   +784 rota   +813 hata  -29  rota 12391 mm
    +381 ms SAG      D/C/E/F  88  93  98 100  komut  880/   0  yon   +782 rota   +811 hata  -30  rota 12391 mm
    +391 ms SAG      D/C/E/F  92  89  99  97  komut  880/   0  yon   +780 rota   +810 hata  -30  rota 12390 mm
    +401 ms SAG      D/C/E/F  93  90 100  96  komut  880/   0  yon   +777 rota   +807 hata  -30  rota 12390 mm
    +411 ms SAG      D/C/E/F  94  89 100  95  komut  880/   0  yon   +775  (ROTADAN KOPUK)
    +424 ms SAG      D/C/E/F  99  90 100  95  komut  880/   0  yon   +773  (ROTADAN KOPUK)
    +434 ms SAG      D/C/E/F 100  90 100  99  komut  880/   0  yon   +770  (ROTADAN KOPUK)
    +445 ms SAG      D/C/E/F  97  93  99 100  komut  880/   0  yon   +767  (ROTADAN KOPUK)
    +455 ms SAG      D/C/E/F  93  91  96 100  komut  880/   0  yon   +765  (ROTADAN KOPUK)
    +466 ms SAG      D/C/E/F  93  93  96  97  komut  880/   0  yon   +763  (ROTADAN KOPUK)
    +477 ms SAG      D/C/E/F  94  94  95  95  komut  880/   0  yon   +760  (ROTADAN KOPUK)
    +487 ms SAG      D/C/E/F  95  91  93  94  komut  880/   0  yon   +758  (ROTADAN KOPUK)
    +498 ms SAG      D/C/E/F  96  88  93  91  komut  880/   0  yon   +756  (ROTADAN KOPUK)
    +509 ms SAG      D/C/E/F  96  85  98  89  komut  880/   0  yon   +753  (ROTADAN KOPUK)
    +519 ms SAG      D/C/E/F  94  86 100  87  komut  880/   0  yon   +751  (ROTADAN KOPUK)
    +531 ms SAG      D/C/E/F  94  87 100  89  komut  880/   0  yon   +748  (ROTADAN KOPUK)
    +543 ms SAG      D/C/E/F  96  91  99  91  komut  880/   0  yon   +746  (ROTADAN KOPUK)
    +554 ms SAG      D/C/E/F  98  93  96  92  komut  880/   0  yon   +743  (ROTADAN KOPUK)
    +564 ms SAG      D/C/E/F 100  94  94  91  komut  880/   0  yon   +741  (ROTADAN KOPUK)
    +575 ms SAG      D/C/E/F 100  96  94  93  komut  880/   0  yon   +738  (ROTADAN KOPUK)
    +586 ms SAG      D/C/E/F 100  97  94  96  komut  880/   0  yon   +736  (ROTADAN KOPUK)
    +597 ms SAG      D/C/E/F  99  98  99  97  komut  880/   0  yon   +734  (ROTADAN KOPUK)
    +608 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +731  (ROTADAN KOPUK)
    +637 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +729  (ROTADAN KOPUK)
    +648 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +722  (ROTADAN KOPUK)
    +659 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +720  (ROTADAN KOPUK)
    +670 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +717  (ROTADAN KOPUK)
    +682 ms SAG      D/C/E/F 100 100 100  96  komut  880/   0  yon   +715  (ROTADAN KOPUK)
    +693 ms SAG      D/C/E/F 100 100 100  94  komut  880/   0  yon   +712  (ROTADAN KOPUK)
    +706 ms SAG      D/C/E/F  98 100 100  94  komut  880/   0  yon   +709  (ROTADAN KOPUK)
    +717 ms SAG      D/C/E/F  99 100 100  95  komut  880/   0  yon   +707  (ROTADAN KOPUK)
    +730 ms SAG      D/C/E/F  98 100 100  95  komut  880/   0  yon   +704  (ROTADAN KOPUK)
    +740 ms SAG      D/C/E/F  96 100 100  93  komut  880/   0  yon   +702  (ROTADAN KOPUK)
    +750 ms SAG      D/C/E/F  98 100 100  92  komut  880/   0  yon   +699  (ROTADAN KOPUK)
    +761 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   +697  (ROTADAN KOPUK)
    +772 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   +694  (ROTADAN KOPUK)
    +783 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   +692  (ROTADAN KOPUK)
    +794 ms SAG      D/C/E/F 100 100 100  93  komut  880/   0  yon   +689  (ROTADAN KOPUK)
    +805 ms SAG      D/C/E/F 100  99 100  95  komut  880/   0  yon   +687  (ROTADAN KOPUK)
    +816 ms SAG      D/C/E/F 100  98 100  95  komut  880/   0  yon   +684  (ROTADAN KOPUK)
    +826 ms SAG      D/C/E/F 100  98 100  94  komut  880/   0  yon   +682  (ROTADAN KOPUK)
    +838 ms SAG      D/C/E/F 100  97 100  96  komut  880/   0  yon   +679  (ROTADAN KOPUK)
    +849 ms SAG      D/C/E/F  99  94  96  95  komut  880/   0  yon   +677  (ROTADAN KOPUK)
    +861 ms SAG      D/C/E/F  96  90  94  95  komut  880/   0  yon   +674  (ROTADAN KOPUK)
    +871 ms SAG      D/C/E/F  96  86  94  95  komut  880/   0  yon   +672  (ROTADAN KOPUK)
    +881 ms SAG      D/C/E/F  95  87  92  93  komut  880/   0  yon   +669  (ROTADAN KOPUK)
    +893 ms SAG      D/C/E/F  95  89  93  93  komut  880/   0  yon   +667  (ROTADAN KOPUK)
    +905 ms SAG      D/C/E/F  95  91  93  90  komut  880/   0  yon   +664  (ROTADAN KOPUK)
    +916 ms SAG      D/C/E/F  94  91  92  89  komut  880/   0  yon   +662  (ROTADAN KOPUK)
    +926 ms SAG      D/C/E/F  92  90  90  87  komut  880/   0  yon   +660  (ROTADAN KOPUK)
    +937 ms SAG      D/C/E/F  94  90  92  85  komut  880/   0  yon   +657  (ROTADAN KOPUK)
    +948 ms SAG      D/C/E/F  97  91  94  86  komut  880/   0  yon   +655  (ROTADAN KOPUK)
    +958 ms SAG      D/C/E/F 100  90  94  88  komut  880/   0  yon   +652  (ROTADAN KOPUK)
    +970 ms SAG      D/C/E/F 100  87  94  87  komut  880/   0  yon   +650  (ROTADAN KOPUK)
    +981 ms SAG      D/C/E/F 100  87  90  86  komut  880/   0  yon   +647  (ROTADAN KOPUK)
    +993 ms SAG      D/C/E/F 100  90  91  90  komut  880/   0  yon   +644  (ROTADAN KOPUK)
   +1004 ms SAG      D/C/E/F 100  92  90  92  komut  880/   0  yon   +642  (ROTADAN KOPUK)
   +1016 ms SAG      D/C/E/F 100  95  88  92  komut  880/   0  yon   +639  (ROTADAN KOPUK)
   +1026 ms SAG      D/C/E/F 100  93  87  92  komut  880/   0  yon   +637  (ROTADAN KOPUK)
   +1037 ms SAG      D/C/E/F 100  93  88  92  komut  880/   0  yon   +635  (ROTADAN KOPUK)
   +1048 ms SAG      D/C/E/F 100  95  91  93  komut  880/   0  yon   +632  (ROTADAN KOPUK)
   +1060 ms SAG      D/C/E/F 100  94  91  93  komut  880/   0  yon   +629  (ROTADAN KOPUK)
   +1071 ms SAG      D/C/E/F 100  94  93  93  komut  880/   0  yon   +627  (ROTADAN KOPUK)
   +1083 ms SAG      D/C/E/F 100  95  95  95  komut  880/   0  yon   +624  (ROTADAN KOPUK)
   +1095 ms SAG      D/C/E/F 100  97 100 100  komut  880/   0  yon   +621  (ROTADAN KOPUK)
   +1106 ms SAG      D/C/E/F 100  98  99  97  komut  880/   0  yon   +619  (ROTADAN KOPUK)
   +1117 ms SAG      D/C/E/F 100 100  99  96  komut  880/   0  yon   +616  (ROTADAN KOPUK)
   +1129 ms SAG      D/C/E/F 100 100 100  92  komut  880/   0  yon   +613  (ROTADAN KOPUK)
   +1140 ms SAG      D/C/E/F 100  99 100  54  komut  880/   0  yon   +611  (ROTADAN KOPUK)
   +1152 ms SAG      D/C/E/F  98 100 100  14  komut  880/   0  yon   +608  (ROTADAN KOPUK)
   +1163 ms SAG      D/C/E/F  95  96 100   5  komut  880/   0  yon   +606  (ROTADAN KOPUK)
   +1173 ms SAG      D/C/E/F  93  98 100  32  komut  880/   0  yon   +603  (ROTADAN KOPUK)
   +1185 ms SAG      D/C/E/F  91  97 100  76  komut  880/   0  yon   +601  (ROTADAN KOPUK)
   +1196 ms SAG      D/C/E/F  88  96 100  97  komut  880/   0  yon   +598  (ROTADAN KOPUK)
   +1207 ms SAG      D/C/E/F  89  97  96  98  komut  880/   0  yon   +596  (ROTADAN KOPUK)
   +1217 ms SAG      D/C/E/F  89  99  52  98  komut  880/   0  yon   +593  (ROTADAN KOPUK)
   +1223 ms SAG      D/C/E/F  89  96   9  96  komut  880/   0  yon   +592  (ROTADAN KOPUK)
   +1233 ms SAG_BIT  D/C/E/F  89  93   6  91  komut    0/1000  yon   +590  (ROTADAN KOPUK)
   +1244 ms T        D/C/E/F  87  85   7  88  komut    0/1000  yon   +587  (ROTADAN KOPUK)
   +1254 ms T        D/C/E/F  87  47  41  88  komut    0/1000  yon   +585  (ROTADAN KOPUK)
   +1264 ms T        D/C/E/F  86   7  83  90  komut    0/1000  yon   +583  (ROTADAN KOPUK)
   +1275 ms T        D/C/E/F  83   0 100  89  komut    0/1000  yon   +582  (ROTADAN KOPUK)
   +1286 ms T        D/C/E/F  64   4 100  93  komut  335/1000  yon   +581  (ROTADAN KOPUK)
   +1299 ms T        D/C/E/F  29  23 100  95  komut  520/1000  yon   +580  (ROTADAN KOPUK)
   +1311 ms T        D/C/E/F   6  72  97  84  komut  854/1000  yon   +580  (ROTADAN KOPUK)
   +1325 ms T        D/C/E/F   0  82  95  84  komut  926/ 993  yon   +581  (ROTADAN KOPUK)
   +1338 ms T        D/C/E/F   1  92 100  89  komut  952/ 967  yon   +582  (ROTADAN KOPUK)
   +1350 ms T        D/C/E/F   2  86  96  74  komut  969/ 950  yon   +583  (ROTADAN KOPUK)
   +1363 ms T        D/C/E/F   0  81  95  78  komut  903/1000  yon   +584  (ROTADAN KOPUK)
   +1376 ms T        D/C/E/F   0  83  93  73  komut  896/1000  yon   +585  (ROTADAN KOPUK)
   +1381 ms SOL_BAS  D/C/E/F   0  82  93  73  komut -1000/ 880  yon   +585  (ROTADAN KOPUK)
   +1392 ms SOL      D/C/E/F   6  76  92  76  komut    0/ 880  yon   +586  (ROTADAN KOPUK)
   +1404 ms SOL      D/C/E/F  20  80  94  75  komut    0/ 880  yon   +587  (ROTADAN KOPUK)
   +1416 ms SOL      D/C/E/F  38  77  90  77  komut    0/ 880  yon   +588  (ROTADAN KOPUK)
   +1429 ms SOL      D/C/E/F  57  78  90  82  komut    0/ 880  yon   +589  (ROTADAN KOPUK)
   +1439 ms SOL      D/C/E/F  72  82  91  83  komut    0/ 880  yon   +590 rota   +634 hata  -44  rota 12278 mm
   +1460 ms SOL      D/C/E/F  72  82  93  84  komut    0/ 880  yon   +590 rota   +634 hata  -43  rota 12276 mm
   +1471 ms SOL      D/C/E/F  70  86  86  82  komut    0/ 880  yon   +594 rota   +634 hata  -40  rota 12266 mm
   +1481 ms SOL      D/C/E/F  67  89  88  86  komut    0/ 880  yon   +596 rota   +634 hata  -38  rota 12263 mm
   +1491 ms SOL      D/C/E/F  59  90  91  85  komut    0/ 880  yon   +598 rota   +634 hata  -36  rota 12259 mm
   +1502 ms SOL      D/C/E/F  46  91  91  82  komut    0/ 880  yon   +600 rota   +634 hata  -34  rota 12256 mm
   +1513 ms SOL      D/C/E/F  10  90  94  85  komut    0/ 880  yon   +602 rota   +634 hata  -32  rota 12253 mm
   +1524 ms SOL      D/C/E/F   0  92  96  89  komut    0/ 880  yon   +604 rota   +634 hata  -30  rota 12249 mm
   +1534 ms SOL      D/C/E/F   0  89  98  86  komut    0/ 880  yon   +606 rota   +634 hata  -28  rota 12246 mm
   +1544 ms SOL      D/C/E/F   0  89  96  83  komut    0/ 880  yon   +609 rota   +635 hata  -26  rota 12244 mm
   +1554 ms SOL      D/C/E/F   3  92 100  86  komut    0/ 880  yon   +611 rota   +634 hata  -23  rota 12240 mm
   +1565 ms SOL      D/C/E/F  25  95 100  89  komut    0/ 880  yon   +613 rota   +633 hata  -20  rota 12234 mm
   +1575 ms SOL      D/C/E/F  55  95  97  86  komut    0/ 880  yon   +615 rota   +634 hata  -19  rota 12232 mm
   +1586 ms SOL      D/C/E/F  75  91  96  85  komut    0/ 880  yon   +617 rota   +634 hata  -17  rota 12229 mm
   +1596 ms SOL      D/C/E/F  75  80  97  91  komut    0/ 880  yon   +620 rota   +634 hata  -14  rota 12224 mm
   +1607 ms SOL      D/C/E/F  80  55  97  88  komut    0/ 880  yon   +622 rota   +634 hata  -12  rota 12221 mm
   +1614 ms SOL      D/C/E/F  85  21  98  88  komut    0/ 880  yon   +624 rota   +634 hata  -11  rota 12219 mm
   +1626 ms SOL_BIT  D/C/E/F  78   0  95  85  komut 1000/ 150  yon   +627 rota   +633 hata   -6  rota 12213 mm
   +1636 ms T        D/C/E/F  82   0  96  85  komut 1000/ 150  yon   +629 rota   +633 hata   -4  rota 12210 mm
   +1646 ms T        D/C/E/F  87   9  96  83  komut 1000/ 150  yon   +632 rota   +634 hata   -2  rota 12208 mm
   +1657 ms T        D/C/E/F  86  40  91  68  komut 1000/ 150  yon   +634 rota   +634 hata   -0  rota 12203 mm
   +1669 ms SAG_BAS  D/C/E/F  81  71  85  30  komut  880/-1000  yon   +635 rota   +634 hata   +1  rota 12198 mm
   +1679 ms SAG      D/C/E/F  76  80  50   4  komut  880/-1000  yon   +637 rota   +634 hata   +3  rota 12190 mm
   +1689 ms SAG      D/C/E/F  91  87  20   0  komut  880/-1000  yon   +637 rota   +634 hata   +4  rota 12184 mm
   +1700 ms SAG      D/C/E/F  87  89   0   2  komut  880/-1000  yon   +638 rota   +635 hata   +3  rota 12182 mm
   +1710 ms SAG      D/C/E/F  87  92   0  15  komut  880/-1000  yon   +638 rota   +635 hata   +2  rota 12180 mm
   +1720 ms SAG      D/C/E/F  90  94   0  38  komut  880/   0  yon   +637 rota   +635 hata   +2  rota 12179 mm
   +1730 ms SAG      D/C/E/F  93  94   5  64  komut  880/   0  yon   +637 rota   +635 hata   +2  rota 12178 mm
   +1740 ms SAG      D/C/E/F  97  96  25  92  komut  880/   0  yon   +636 rota   +634 hata   +2  rota 12177 mm
   +1751 ms SAG      D/C/E/F  96  94  50  96  komut  880/   0  yon   +635 rota   +634 hata   +1  rota 12175 mm
   +1762 ms SAG      D/C/E/F  95  92  75 100  komut  880/   0  yon   +633 rota   +634 hata   -1  rota 12171 mm
   +1772 ms SAG      D/C/E/F  97  92  96 100  komut  880/   0  yon   +632 rota   +634 hata   -2  rota 12168 mm
   +1782 ms SAG      D/C/E/F  97  91 100 100  komut  880/   0  yon   +630 rota   +633 hata   -3  rota 12166 mm
   +1793 ms SAG      D/C/E/F  93  90 100 100  komut  880/   0  yon   +628 rota   +632 hata   -4  rota 12163 mm
   +1804 ms SAG      D/C/E/F  89  89 100 100  komut  880/   0  yon   +627 rota   +632 hata   -5  rota 12160 mm
   +1814 ms SAG      D/C/E/F  89  90 100  96  komut  880/   0  yon   +625 rota   +631 hata   -6  rota 12157 mm
   +1826 ms SAG      D/C/E/F  90  91  99  99  komut  880/   0  yon   +623 rota   +630 hata   -7  rota 12154 mm
   +1836 ms SAG      D/C/E/F  86  91  96 100  komut  880/   0  yon   +621 rota   +628 hata   -7  rota 12151 mm
   +1846 ms SAG      D/C/E/F  84  90  94  92  komut  880/   0  yon   +619 rota   +624 hata   -5  rota 12146 mm
   +1858 ms SAG      D/C/E/F  86  85  93  91  komut  880/   0  yon   +616 rota   +621 hata   -5  rota 12144 mm
   +1869 ms SAG      D/C/E/F  88  82  93  92  komut  880/   0  yon   +614 rota   +618 hata   -4  rota 12142 mm
   +1880 ms SAG      D/C/E/F  85  78  92  91  komut  880/   0  yon   +612 rota   +614 hata   -2  rota 12139 mm
   +1891 ms SAG      D/C/E/F  87  76  91  87  komut  880/   0  yon   +609 rota   +610 hata   -0  rota 12136 mm
   +1902 ms SAG      D/C/E/F  92  76  92  85  komut  880/   0  yon   +607 rota   +611 hata   -4  rota 12136 mm
   +1913 ms SAG      D/C/E/F  95  77  91  88  komut  880/   0  yon   +605 rota   +610 hata   -5  rota 12136 mm
   +1924 ms SAG      D/C/E/F  89  75  87  77  komut  880/   0  yon   +602 rota   +608 hata   -6  rota 12135 mm
   +1935 ms SAG      D/C/E/F  84  79  83  62  komut  880/   0  yon   +600 rota   +603 hata   -3  rota 12132 mm
   +1948 ms SAG      D/C/E/F  85  82  83  46  komut  880/   0  yon   +597 rota   +596 hata   +1  rota 12128 mm
   +1959 ms SAG      D/C/E/F  87  82  85  26  komut  880/   0  yon   +595 rota   +596 hata   -1  rota 12128 mm
   +1971 ms SAG      D/C/E/F  91  79  87   0  komut  880/   0  yon   +592 rota   +596 hata   -4  rota 12128 mm
   +1981 ms SAG      D/C/E/F  91  80  90   0  komut  880/   0  yon   +590 rota   +593 hata   -3  rota 12126 mm
   +1991 ms SAG      D/C/E/F  91  81  93   1  komut  880/   0  yon   +587 rota   +588 hata   -1  rota 12124 mm
   +2003 ms SAG      D/C/E/F  88  81  96  12  komut  880/   0  yon   +585 rota   +582 hata   +3  rota 12120 mm
   +2013 ms SAG      D/C/E/F  86  82  96  32  komut  880/   0  yon   +583 rota   +582 hata   +1  rota 12120 mm
   +2023 ms SAG      D/C/E/F  84  87  95  56  komut  880/   0  yon   +581 rota   +582 hata   -2  rota 12120 mm
   +2035 ms SAG      D/C/E/F  84  93  61  76  komut  880/   0  yon   +578 rota   +580 hata   -2  rota 12119 mm
   +2045 ms SAG      D/C/E/F  85  96  35  80  komut  880/   0  yon   +576 rota   +574 hata   +1  rota 12116 mm
   +2047 ms SAG      D/C/E/F  85  96  35  80  komut  880/   0  yon   +576 rota   +574 hata   +1  rota 12116 mm
   +2057 ms SAG_BIT  D/C/E/F  87  99  12  78  komut  150/1000  yon   +573 rota   +568 hata   +4  rota 12112 mm
   +2067 ms T        D/C/E/F  85  98   0  80  komut  150/1000  yon   +570 rota   +568 hata   +2  rota 12112 mm
   +2079 ms T        D/C/E/F  84  97   0  81  komut  150/1000  yon   +568 rota   +567 hata   +1  rota 12112 mm
   +2089 ms T        D/C/E/F  83  97   1  84  komut  150/1000  yon   +566 rota   +568 hata   -2  rota 12112 mm
   +2099 ms T        D/C/E/F  83  97  12  82  komut  150/1000  yon   +564 rota   +568 hata   -3  rota 12112 mm
   +2110 ms T        D/C/E/F  85  95  27  87  komut  831/ 848  yon   +563 rota   +565 hata   -2  rota 12110 mm
   +2123 ms T        D/C/E/F  88  97  53  97  komut  924/ 875  yon   +562 rota   +558 hata   +4  rota 12105 mm
   +2135 ms T        D/C/E/F  88  92  57  92  komut 1000/ 905  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2146 ms T        D/C/E/F  79  87  52  82  komut 1000/ 859  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2157 ms T        D/C/E/F  79  90  50  85  komut 1000/ 752  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2169 ms T        D/C/E/F  91  97  45  82  komut 1000/ 741  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2182 ms T        D/C/E/F  77  89  17  86  komut 1000/ 665  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2192 ms T        D/C/E/F  88  94   9  80  komut 1000/ 658  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2205 ms T        D/C/E/F  87  90   0  88  komut 1000/ 651  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2218 ms T        D/C/E/F  96  89   0  91  komut 1000/ 715  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2230 ms T        D/C/E/F  91  91   1  91  komut 1000/ 743  yon   +562 rota   +557 hata   +5  rota 12104 mm
   +2254 ms T        D/C/E/F  87  91   0  94  komut 1000/ 742  yon   +561 rota   +557 hata   +4  rota 12104 mm
   +2267 ms T        D/C/E/F  84  87   1  94  komut 1000/ 788  yon   +560 rota   +557 hata   +3  rota 12104 mm
   +2277 ms T        D/C/E/F  90  93   2  96  komut 1000/ 760  yon   +560 rota   +557 hata   +3  rota 12104 mm
   +2287 ms T        D/C/E/F  91  94   4  98  komut 1000/ 751  yon   +559 rota   +557 hata   +2  rota 12104 mm
   +2299 ms T        D/C/E/F  93  94   5  95  komut 1000/ 759  yon   +559 rota   +557 hata   +2  rota 12104 mm
   +2312 ms T        D/C/E/F  95  95  11  99  komut 1000/ 787  yon   +558 rota   +557 hata   +1  rota 12104 mm
   +2325 ms T        D/C/E/F 100  93  17 100  komut 1000/ 807  yon   +558 rota   +557 hata   +1  rota 12104 mm
   +2337 ms T        D/C/E/F 100  90  21  93  komut 1000/ 824  yon   +557 rota   +557 hata   +0  rota 12104 mm
   +2347 ms T        D/C/E/F  94  88  25  93  komut 1000/ 836  yon   +557 rota   +552 hata   +5  rota 12098 mm
   +2360 ms T        D/C/E/F  89  84  32  98  komut 1000/ 877  yon   +556 rota   +548 hata   +8  rota 12093 mm
   +2372 ms T        D/C/E/F  89  86  47 100  komut  989/ 930  yon   +556 rota   +545 hata  +11  rota 12083 mm
   +2384 ms T        D/C/E/F  92  88  53  98  komut  993/ 926  yon   +556 rota   +543 hata  +12  rota 12076 mm
   +2395 ms T        D/C/E/F  93  92  57  84  komut 1000/ 903  yon   +555 rota   +543 hata  +13  rota 12066 mm
   +2409 ms T        D/C/E/F  93  91  60  71  komut 1000/ 894  yon   +555 rota   +543 hata  +12  rota 12060 mm
   +2418 ms SAG_BAS  D/C/E/F  92  88  65  29  komut  880/-1000  yon   +555 rota   +543 hata  +12  rota 12054 mm
   +2430 ms SAG      D/C/E/F  91  86  79   0  komut  880/-1000  yon   +555 rota   +543 hata  +12  rota 12044 mm
   +2440 ms SAG      D/C/E/F  89  86  84   0  komut  880/-1000  yon   +555 rota   +543 hata  +12  rota 12040 mm
   +2450 ms SAG      D/C/E/F  89  89  87  35  komut  880/-1000  yon   +554 rota   +543 hata  +11  rota 12032 mm
   +2460 ms SAG      D/C/E/F  93  96  94  76  komut  880/-1000  yon   +554 rota   +544 hata  +11  rota 12028 mm
   +2470 ms SAG      D/C/E/F 100 100 100  88  komut  880/   0  yon   +554 rota   +543 hata  +11  rota 12026 mm
   +2480 ms SAG      D/C/E/F 100 100 100  91  komut  880/   0  yon   +554 rota   +544 hata  +10  rota 12023 mm
   +2491 ms SAG      D/C/E/F  95  98  96  83  komut  880/   0  yon   +554 rota   +544 hata  +10  rota 12020 mm
   +2502 ms SAG      D/C/E/F 100  97  98  87  komut  880/   0  yon   +553 rota   +544 hata   +9  rota 12016 mm
   +2513 ms SAG      D/C/E/F 100 100  98  97  komut  880/   0  yon   +552 rota   +544 hata   +9  rota 12014 mm
   +2524 ms SAG      D/C/E/F 100  96  98  90  komut  880/   0  yon   +552 rota   +543 hata   +8  rota 12012 mm
   +2536 ms SAG      D/C/E/F  90  91  91  86  komut  880/   0  yon   +551 rota   +544 hata   +7  rota 12006 mm
   +2546 ms SAG      D/C/E/F  95  97  96  90  komut  880/   0  yon   +550 rota   +544 hata   +6  rota 12002 mm
   +2558 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +549 rota   +544 hata   +6  rota 12000 mm
   +2568 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +548 rota   +544 hata   +5  rota 11997 mm
   +2578 ms SAG      D/C/E/F  97  96 100  91  komut  880/   0  yon   +547 rota   +544 hata   +4  rota 11994 mm
   +2588 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +546 rota   +544 hata   +2  rota 11983 mm
   +2598 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +545 rota   +544 hata   +1  rota 11965 mm
   +2610 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +543 rota   +544 hata   -1  rota 11929 mm
   +2624 ms SAG      D/C/E/F 100 100 100  95  komut  880/   0  yon   +541 rota   +543 hata   -2  rota 11890 mm
   +2635 ms SAG      D/C/E/F 100 100 100 100  komut  880/   0  yon   +539 rota   +543 hata   -4  rota 11850 mm
   +2645 ms SAG      D/C/E/F 100 100 100  99  komut  880/   0  yon   +538 rota   +542 hata   -5  rota 11838 mm
   +2655 ms SAG      D/C/E/F 100  99 100  95  komut  880/   0  yon   +536 rota   +541 hata   -5  rota 11835 mm
   +2665 ms SAG      D/C/E/F 100  98 100  94  komut  880/   0  yon   +534 rota   +540 hata   -6  rota 11832 mm
   +2676 ms SAG      D/C/E/F 100 100 100  98  komut  880/   0  yon   +532 rota   +538 hata   -6  rota 11829 mm
   +2687 ms SAG      D/C/E/F 100 100 100  97  komut  880/   0  yon   +530 rota   +536 hata   -6  rota 11826 mm
   +2698 ms SAG      D/C/E/F 100  97 100  93  komut  880/   0  yon   +528 rota   +533 hata   -5  rota 11823 mm
   +2709 ms SAG      D/C/E/F 100  98  98  91  komut  880/   0  yon   +526 rota   +529 hata   -4  rota 11820 mm
   +2719 ms SAG      D/C/E/F 100  98 100  93  komut  880/   0  yon   +524 rota   +526 hata   -3  rota 11818 mm
   +2729 ms SAG      D/C/E/F 100  95 100  96  komut  880/   0  yon   +521 rota   +521 hata   +0  rota 11814 mm
   +2740 ms SAG      D/C/E/F 100  95  97  94  komut  880/   0  yon   +519 rota   +515 hata   +4  rota 11810 mm
   +2751 ms SAG      D/C/E/F 100  97  96  95  komut  880/   0  yon   +516 rota   +511 hata   +5  rota 11808 mm
   +2761 ms SAG      D/C/E/F 100  96  95  95  komut  880/   0  yon   +514 rota   +511 hata   +3  rota 11808 mm
   +2772 ms SAG      D/C/E/F  99  94  95  93  komut  880/   0  yon   +512 rota   +511 hata   +0  rota 11808 mm
   +2783 ms SAG      D/C/E/F 100  92  91  92  komut  880/   0  yon   +509 rota   +511 hata   -2  rota 11808 mm
   +2794 ms SAG      D/C/E/F 100  92  91  93  komut  880/   0  yon   +506 rota   +511 hata   -5  rota 11808 mm
   +2804 ms SAG      D/C/E/F 100  94  91  94  komut  880/   0  yon   +504 rota   +508 hata   -4  rota 11806 mm
   +2815 ms SAG      D/C/E/F 100  94  87  91  komut  880/   0  yon   +502 rota   +503 hata   -1  rota 11803 mm
   +2826 ms SAG      D/C/E/F  99  94  87  88  komut  880/   0  yon   +499 rota   +497 hata   +2  rota 11800 mm
   +2838 ms SAG      D/C/E/F  98  96  90  88  komut  880/   0  yon   +496 rota   +496 hata   +0  rota 11800 mm
   +2850 ms SAG      D/C/E/F 100  94  90  88  komut  880/   0  yon   +493 rota   +497 hata   -4  rota 11800 mm
   +2860 ms SAG      D/C/E/F 100  92  91  86  komut  880/   0  yon   +491 rota   +495 hata   -4  rota 11799 mm
   +2872 ms SAG      D/C/E/F 100  90  91  85  komut  880/   0  yon   +488 rota   +489 hata   -1  rota 11796 mm
   +2884 ms SAG      D/C/E/F 100  90  93  85  komut  880/   0  yon   +486 rota   +484 hata   +1  rota 11793 mm
   +2894 ms SAG      D/C/E/F  99  88  93  86  komut  880/   0  yon   +483 rota   +483 hata   +0  rota 11792 mm
   +2904 ms SAG      D/C/E/F  98  88  91  87  komut  880/   0  yon   +481 rota   +483 hata   -2  rota 11792 mm
   +2914 ms SAG      D/C/E/F  97  90  88  91  komut  880/   0  yon   +478 rota   +480 hata   -1  rota 11790 mm
   +2926 ms SAG      D/C/E/F 100  91  88  93  komut  880/   0  yon   +476 rota   +475 hata   +1  rota 11787 mm
   +2937 ms SAG      D/C/E/F 100  96  87  96  komut  880/   0  yon   +473 rota   +470 hata   +3  rota 11784 mm
   +2947 ms SAG      D/C/E/F 100  97  88  97  komut  880/   0  yon   +471 rota   +471 hata   +0  rota 11784 mm
   +2958 ms SAG      D/C/E/F 100  99  89  96  komut  880/   0  yon   +468 rota   +470 hata   -2  rota 11784 mm
   +2969 ms SAG      D/C/E/F 100  98  90  89  komut  880/   0  yon   +466 rota   +467 hata   -1  rota 11780 mm
   +2981 ms SAG      D/C/E/F  97  94  93  52  komut  880/   0  yon   +463 rota   +463 hata   -0  rota 11777 mm
   +2993 ms SAG      D/C/E/F  94  91  93   0  komut  880/   0  yon   +460 rota   +461 hata   -0  rota 11774 mm
   +3005 ms SAG      D/C/E/F  93  92 100   1  komut  880/   0  yon   +458 rota   +459 hata   -1  rota 11770 mm
   +3016 ms SAG      D/C/E/F  92  91 100  29  komut  880/   0  yon   +455 rota   +456 hata   -2  rota 11767 mm
   +3028 ms SAG      D/C/E/F  94  90 100  71  komut  880/   0  yon   +452 rota   +455 hata   -3  rota 11764 mm
   +3051 ms SAG      D/C/E/F  96  94  97 100  komut  880/   0  yon   +450 rota   +455 hata   -4  rota 11761 mm
   +3061 ms SAG      D/C/E/F  97 100  12 100  komut  880/   0  yon   +444 rota   +453 hata   -9  rota 11754 mm
   +3063 ms SAG      D/C/E/F  97 100  12 100  komut  880/   0  yon   +444 rota   +453 hata   -9  rota 11754 mm
   +3073 ms SAG_BIT  D/C/E/F  91  97   0 100  komut    0/1000  yon   +442 rota   +453 hata  -11  rota 11751 mm
   +3083 ms T        D/C/E/F  90  97   2 100  komut    0/1000  yon   +440 rota   +452 hata  -13  rota 11749 mm
   +3093 ms T        D/C/E/F  90  95  42 100  komut    0/1000  yon   +437 rota   +453 hata  -16  rota 11745 mm
   +3103 ms T        D/C/E/F  92  78  84  99  komut    0/1000  yon   +435 rota   +452 hata  -17  rota 11744 mm
   +3113 ms T        D/C/E/F  96  37  99  98  komut    0/1000  yon   +434 rota   +452 hata  -19  rota 11744 mm
   +3125 ms T        D/C/E/F  98   7 100  99  komut  277/1000  yon   +432 rota   +453 hata  -20  rota 11744 mm
   +3138 ms T        D/C/E/F  95   0 100  98  komut  429/1000  yon   +431 rota   +452 hata  -21  rota 11744 mm
   +3150 ms T        D/C/E/F  97   2 100  96  komut  694/1000  yon   +431 rota   +452 hata  -21  rota 11744 mm
   +3163 ms T        D/C/E/F  95   4 100  93  komut  757/1000  yon   +431 rota   +452 hata  -21  rota 11744 mm
   +3176 ms T        D/C/E/F  96   6 100  98  komut  787/1000  yon   +432 rota   +452 hata  -20  rota 11744 mm
   +3188 ms T        D/C/E/F  97   9 100  91  komut  845/1000  yon   +433 rota   +453 hata  -20  rota 11744 mm
   +3200 ms T        D/C/E/F  89   4 100  87  komut  821/1000  yon   +434 rota   +452 hata  -18  rota 11744 mm
   +3212 ms T        D/C/E/F  96   4 100  93  komut  820/1000  yon   +435 rota   +453 hata  -18  rota 11744 mm
   +3225 ms T        D/C/E/F 100   4  97  85  komut  822/1000  yon   +436 rota   +453 hata  -17  rota 11744 mm
   +3238 ms T        D/C/E/F  85   1  93  82  komut  832/1000  yon   +437 rota   +453 hata  -16  rota 11744 mm
   +3248 ms T        D/C/E/F  88   1  94  81  komut  810/1000  yon   +438 rota   +453 hata  -15  rota 11740 mm
   +3260 ms T        D/C/E/F  94   1  98  90  komut  814/1000  yon   +439 rota   +453 hata  -14  rota 11732 mm
   +3273 ms T        D/C/E/F  96   1 100  91  komut  803/1000  yon   +440 rota   +453 hata  -13  rota 11725 mm
   +3285 ms T        D/C/E/F  92   0  99  89  komut  819/1000  yon   +441 rota   +453 hata  -12  rota 11718 mm
   +3295 ms T        D/C/E/F  93   0  99  87  komut  827/1000  yon   +441 rota   +453 hata  -12  rota 11710 mm
   +3306 ms T        D/C/E/F  95   0 100  89  komut  827/1000  yon   +442 rota   +453 hata  -11  rota 11705 mm
   +3319 ms T        D/C/E/F  98   0 100  89  komut  839/1000  yon   +443 rota   +453 hata  -10  rota 11697 mm
   +3329 ms T        D/C/E/F 100   0 100  87  komut  837/1000  yon   +444 rota   +454 hata   -9  rota 11690 mm
   +3341 ms T        D/C/E/F 100   0  98  88  komut  844/1000  yon   +445 rota   +454 hata   -8  rota 11682 mm
   +3353 ms T        D/C/E/F 100   0  98  89  komut  838/1000  yon   +446 rota   +454 hata   -7  rota 11675 mm
   +3366 ms T        D/C/E/F 100   0  97  89  komut  841/1000  yon   +448 rota   +454 hata   -6  rota 11665 mm
   +3378 ms T        D/C/E/F 100   0  96  87  komut  842/1000  yon   +449 rota   +454 hata   -5  rota 11659 mm
   +3390 ms T        D/C/E/F  97   8  96  88  komut  875/1000  yon   +450 rota   +454 hata   -4  rota 11649 mm
   +3402 ms T        D/C/E/F  97  18  95  89  komut  914/1000  yon   +451 rota   +454 hata   -3  rota 11642 mm
   +3414 ms T        D/C/E/F  93  41  94  92  komut 1000/ 912  yon   +452 rota   +454 hata   -2  rota 11634 mm
   +3426 ms K        D/C/E/F   3  48  93  30  komut  960/ 960  yon   +453 rota   +454 hata   -1  rota 11626 mm
   +3437 ms K        D/C/E/F   0  20  16   0  komut  960/ 960  yon   +453 rota   +454 hata   -0  rota 11619 mm
   +3447 ms K        D/C/E/F  19   0   0  12  komut  960/ 960  yon   +454 rota   +454 hata   +0  rota 11612 mm
   +3458 ms T        D/C/E/F  69   7  15  79  komut 1000/ 873  yon   +455 rota   +454 hata   +1  rota 11605 mm
   +3468 ms T        D/C/E/F  91  63  55  99  komut 1000/ 792  yon   +455 rota   +454 hata   +2  rota 11596 mm
   +3481 ms T        D/C/E/F  94  97  58 100  komut 1000/ 688  yon   +456 rota   +454 hata   +2  rota 11587 mm
   +3492 ms T        D/C/E/F  93 100  49  94  komut 1000/ 715  yon   +456 rota   +454 hata   +2  rota 11580 mm
   +3503 ms T        D/C/E/F  98 100  35  94  komut 1000/ 679  yon   +456 rota   +454 hata   +3  rota 11572 mm
   +3515 ms T        D/C/E/F  96 100  27  95  komut 1000/ 632  yon   +457 rota   +454 hata   +3  rota 11562 mm
   +3525 ms T        D/C/E/F  93  99  21  91  komut 1000/ 650  yon   +457 rota   +454 hata   +3  rota 11555 mm
   +3536 ms T        D/C/E/F  90  99  16  90  komut 1000/ 669  yon   +457 rota   +454 hata   +3  rota 11547 mm
   +3548 ms T        D/C/E/F  92  97  14  89  komut 1000/ 714  yon   +457 rota   +454 hata   +3  rota 11540 mm
   +3561 ms T        D/C/E/F  99  97  14  89  komut 1000/ 765  yon   +457 rota   +454 hata   +3  rota 11530 mm
   +3573 ms T        D/C/E/F  97  97  18  92  komut 1000/ 823  yon   +456 rota   +454 hata   +2  rota 11523 mm
   +3584 ms T        D/C/E/F  97  92  25  93  komut 1000/ 885  yon   +455 rota   +454 hata   +1  rota 11514 mm
   +3597 ms T        D/C/E/F  97  90  33  98  komut 1000/ 900  yon   +455 rota   +454 hata   +1  rota 11508 mm
   +3610 ms T        D/C/E/F  93  90  50 100  komut  947/ 972  yon   +454 rota   +454 hata   -0  rota 11499 mm
   +3624 ms T        D/C/E/F  91  89  60 100  komut  887/1000  yon   +453 rota   +454 hata   -1  rota 11493 mm
   +3637 ms T        D/C/E/F  95  86  80 100  komut  871/1000  yon   +453 rota   +454 hata   -1  rota 11483 mm
   +3649 ms T        D/C/E/F 100  81  88 100  komut  916/1000  yon   +452 rota   +454 hata   -2  rota 11472 mm
   +3662 ms T        D/C/E/F 100  77  90  97  komut  920/ 999  yon   +452 rota   +454 hata   -2  rota 11465 mm
   +3674 ms T        D/C/E/F 100  78  94 100  komut  926/ 993  yon   +452 rota   +454 hata   -1  rota 11455 mm
   +3685 ms T        D/C/E/F 100  79  89  98  komut  991/ 928  yon   +453 rota   +454 hata   -1  rota 11448 mm
   +3697 ms T        D/C/E/F 100  77  88 100  komut 1000/ 911  yon   +453 rota   +454 hata   -1  rota 11442 mm
   +3707 ms T        D/C/E/F 100  81  88  97  komut 1000/ 838  yon   +453 rota   +454 hata   -0  rota 11435 mm
   +3720 ms T        D/C/E/F 100  89  84  99  komut 1000/ 862  yon   +454 rota   +454 hata   +0  rota 11424 mm
   +3734 ms T        D/C/E/F  93  88  63  93  komut 1000/ 786  yon   +454 rota   +454 hata   +1  rota 11415 mm
   +3746 ms T        D/C/E/F  90  86  56  91  komut 1000/ 833  yon   +455 rota   +454 hata   +1  rota 11406 mm
   +3758 ms T        D/C/E/F  90  84  51  90  komut 1000/ 844  yon   +455 rota   +454 hata   +1  rota 11395 mm
   +3770 ms T        D/C/E/F  93  86  46  91  komut 1000/ 813  yon   +455 rota   +454 hata   +1  rota 11388 mm
   +3782 ms T        D/C/E/F  97  94  47  98  komut 1000/ 802  yon   +455 rota   +454 hata   +1  rota 11380 mm
   +3808 ms T        D/C/E/F  99 100  50 100  komut 1000/ 799  yon   +455 rota   +454 hata   +1  rota 11371 mm
   +3819 ms T        D/C/E/F  94  93  58  95  komut 1000/ 914  yon   +454 rota   +454 hata   +0  rota 11354 mm
   +3832 ms T        D/C/E/F  97  91  60  95  komut 1000/ 917  yon   +454 rota   +454 hata   +0  rota 11347 mm
   +3843 ms T        D/C/E/F  97  90  62  93  komut  999/ 920  yon   +453 rota   +454 hata   -0  rota 11339 mm
   +3856 ms T        D/C/E/F  94  89  65  92  komut 1000/ 910  yon   +453 rota   +454 hata   -0  rota 11330 mm
   +3868 ms T        D/C/E/F  85  88  70  92  komut  985/ 934  yon   +453 rota   +454 hata   -0  rota 11321 mm
   +3876 ms SOL_BAS  D/C/E/F  32  82  70  92  komut -1000/ 880  yon   +453 rota   +454 hata   -1  rota 11316 mm
   +3886 ms SOL      D/C/E/F   0  30  73  90  komut -1000/ 880  yon   +453 rota   +454 hata   -1  rota 11308 mm
   +3896 ms SOL      D/C/E/F   4   0  76  89  komut -1000/ 880  yon   +453 rota   +454 hata   -1  rota 11302 mm
   +3906 ms SOL      D/C/E/F  53   2  79  91  komut -1000/ 880  yon   +453 rota   +454 hata   -1  rota 11295 mm
   +3917 ms SOL      D/C/E/F  90  57  95 100  komut -1000/ 880  yon   +453 rota   +454 hata   -0  rota 11291 mm
   +3928 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 880  yon   +454 rota   +453 hata   +0  rota 11286 mm
   +3939 ms SOL      D/C/E/F  86  96  95  91  komut    0/ 880  yon   +454 rota   +454 hata   +0  rota 11283 mm
   +3951 ms SOL      D/C/E/F  90  97  94  87  komut    0/ 880  yon   +455 rota   +454 hata   +1  rota 11280 mm
   +3962 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 880  yon   +456 rota   +455 hata   +1  rota 11277 mm
   +3974 ms SOL      D/C/E/F  94  96  98  79  komut    0/ 880  yon   +457 rota   +456 hata   +0  rota 11271 mm
   +3986 ms SOL      D/C/E/F  86  91  97  79  komut    0/ 880  yon   +458 rota   +458 hata   -0  rota 11267 mm
   +3997 ms SOL      D/C/E/F 100  91 100  95  komut    0/ 880  yon   +459 rota   +460 hata   -1  rota 11264 mm
   +4008 ms SOL      D/C/E/F 100  94 100  95  komut    0/ 880  yon   +460 rota   +460 hata   -0  rota 11264 mm
   +4018 ms SOL      D/C/E/F 100  92  98  88  komut    0/ 880  yon   +462 rota   +460 hata   +2  rota 11264 mm
   +4028 ms SOL      D/C/E/F 100  92  98  93  komut    0/ 880  yon   +463 rota   +463 hata   +0  rota 11262 mm
   +4040 ms SOL      D/C/E/F 100  99 100  97  komut    0/ 880  yon   +465 rota   +468 hata   -3  rota 11256 mm
   +4052 ms SOL      D/C/E/F 100  97 100  85  komut    0/ 880  yon   +467 rota   +469 hata   -2  rota 11256 mm
   +4062 ms SOL      D/C/E/F 100  97 100  92  komut    0/ 880  yon   +469 rota   +469 hata   +0  rota 11256 mm
   +4073 ms SOL      D/C/E/F 100  99 100  98  komut    0/ 880  yon   +470 rota   +469 hata   +1  rota 11256 mm
   +4084 ms SOL      D/C/E/F 100 100 100  93  komut    0/ 880  yon   +472 rota   +469 hata   +4  rota 11256 mm
   +4094 ms SOL      D/C/E/F 100 100 100  85  komut    0/ 880  yon   +474 rota   +473 hata   +1  rota 11253 mm
   +4104 ms SOL      D/C/E/F 100 100 100  96  komut    0/ 880  yon   +476 rota   +479 hata   -3  rota 11249 mm
   +4114 ms SOL      D/C/E/F 100 100 100  97  komut    0/ 880  yon   +478 rota   +481 hata   -3  rota 11248 mm
   +4125 ms SOL      D/C/E/F 100 100  97  87  komut    0/ 880  yon   +480 rota   +481 hata   -1  rota 11248 mm
   +4135 ms SOL      D/C/E/F 100 100  96  89  komut    0/ 880  yon   +482 rota   +480 hata   +1  rota 11248 mm
   +4148 ms SOL      D/C/E/F 100  98  93  93  komut    0/ 880  yon   +484 rota   +481 hata   +3  rota 11248 mm
   +4158 ms SOL      D/C/E/F 100  95  92  91  komut    0/ 880  yon   +487 rota   +482 hata   +4  rota 11247 mm
   +4170 ms SOL      D/C/E/F 100  89  96  93  komut    0/ 880  yon   +489 rota   +491 hata   -2  rota 11242 mm
   +4181 ms SOL      D/C/E/F 100  91  96  96  komut    0/ 880  yon   +491 rota   +495 hata   -3  rota 11240 mm
   +4192 ms SOL      D/C/E/F 100  94  93  95  komut    0/ 880  yon   +494 rota   +495 hata   -1  rota 11240 mm
   +4203 ms SOL      D/C/E/F 100  98  88  93  komut    0/ 880  yon   +496 rota   +495 hata   +1  rota 11240 mm
   +4216 ms SOL      D/C/E/F 100  96  87  95  komut    0/ 880  yon   +499 rota   +495 hata   +4  rota 11240 mm
   +4228 ms SOL      D/C/E/F 100 100  88  93  komut    0/ 880  yon   +502 rota   +497 hata   +5  rota 11239 mm
   +4238 ms SOL      D/C/E/F  99  97  88  87  komut    0/ 880  yon   +504 rota   +504 hata   +0  rota 11235 mm
   +4249 ms SOL      D/C/E/F  97  95  88  84  komut    0/ 880  yon   +507 rota   +509 hata   -3  rota 11232 mm
   +4260 ms SOL      D/C/E/F  93  94  91  85  komut    0/ 880  yon   +509 rota   +509 hata   -0  rota 11232 mm
   +4270 ms SOL      D/C/E/F 100  93  93  88  komut    0/ 880  yon   +511 rota   +511 hata   +1  rota 11231 mm
   +4280 ms SOL      D/C/E/F 100  89  94  89  komut    0/ 880  yon   +514 rota   +516 hata   -2  rota 11228 mm
   +4292 ms SOL      D/C/E/F  97  88  93  94  komut    0/ 880  yon   +516 rota   +521 hata   -5  rota 11225 mm
   +4303 ms SOL      D/C/E/F 100  88  93  95  komut    0/ 880  yon   +519 rota   +523 hata   -5  rota 11224 mm
   +4314 ms SOL      D/C/E/F 100  90  91  92  komut    0/ 880  yon   +522 rota   +523 hata   -1  rota 11224 mm
   +4328 ms SOL      D/C/E/F  96  90  90  90  komut    0/ 880  yon   +525 rota   +527 hata   -3  rota 11221 mm
   +4339 ms SOL      D/C/E/F  97  93  92  93  komut    0/ 880  yon   +528 rota   +533 hata   -5  rota 11216 mm
   +4350 ms SOL      D/C/E/F  96  97  95  90  komut    0/ 880  yon   +530 rota   +535 hata   -5  rota 11213 mm
   +4362 ms SOL      D/C/E/F  91  97  95  85  komut    0/ 880  yon   +533 rota   +538 hata   -5  rota 11209 mm
   +4373 ms SOL      D/C/E/F  87  96  96  86  komut    0/ 880  yon   +537 rota   +541 hata   -4  rota 11205 mm
   +4383 ms SOL      D/C/E/F  75  96  98  88  komut    0/ 880  yon   +539 rota   +542 hata   -3  rota 11201 mm
   +4393 ms SOL      D/C/E/F  31  94  98  90  komut    0/ 880  yon   +542 rota   +543 hata   -2  rota 11198 mm
   +4405 ms SOL      D/C/E/F   1  91  93  91  komut    0/ 880  yon   +545 rota   +544 hata   +1  rota 11193 mm
   +4416 ms SOL      D/C/E/F  30  92  95  91  komut    0/ 880  yon   +548 rota   +545 hata   +3  rota 11190 mm
   +4428 ms SOL      D/C/E/F  80  96  95  91  komut    0/ 880  yon   +551 rota   +545 hata   +6  rota 11186 mm
   +4438 ms SOL      D/C/E/F  90  96  96  90  komut    0/ 880  yon   +554 rota   +545 hata   +9  rota 11183 mm
   +4449 ms SOL      D/C/E/F  95  89  98  89  komut    0/ 880  yon   +557 rota   +544 hata  +12  rota 11178 mm
   +4454 ms SOL      D/C/E/F  95  43 100  89  komut    0/ 880  yon   +557 rota   +545 hata  +12  rota 11178 mm
   +4464 ms SOL_BIT  D/C/E/F  96   3 100  87  komut 1000/   0  yon   +561 rota   +544 hata  +16  rota 11173 mm
   +4474 ms T        D/C/E/F  97   2 100  90  komut 1000/   0  yon   +563 rota   +544 hata  +19  rota 11170 mm
   +4484 ms T        D/C/E/F  96  33  98  92  komut 1000/   0  yon   +566 rota   +545 hata  +21  rota 11167 mm
   +4494 ms T        D/C/E/F  98  80  79  97  komut 1000/   0  yon   +568 rota   +544 hata  +24  rota 11163 mm
   +4504 ms T        D/C/E/F 100  96  23 100  komut 1000/   0  yon   +570 rota   +545 hata  +25  rota 11161 mm
   +4514 ms T        D/C/E/F 100  98   0  99  komut 1000/ 240  yon   +572 rota   +545 hata  +27  rota 11158 mm
   +4524 ms T        D/C/E/F 100  97   0  94  komut 1000/ 300  yon   +573 rota   +544 hata  +28  rota 11154 mm
   +4536 ms T        D/C/E/F 100  99  18  92  komut 1000/ 617  yon   +574 rota   +544 hata  +29  rota 11150 mm
   +4548 ms T        D/C/E/F 100  99  70  95  komut 1000/ 898  yon   +574 rota   +544 hata  +30  rota 11144 mm
   +4558 ms T        D/C/E/F 100 100  70  89  komut  996/ 923  yon   +574 rota   +544 hata  +30  rota 11140 mm
   +4570 ms T        D/C/E/F  98  98  96  82  komut  844/1000  yon   +574 rota   +544 hata  +30  rota 11135 mm
   +4582 ms T        D/C/E/F  87  92  94  67  komut  875/1000  yon   +574 rota   +544 hata  +30  rota 11129 mm
   +4594 ms T        D/C/E/F  93  93  91  60  komut  856/1000  yon   +573 rota   +544 hata  +30  rota 11124 mm
   +4621 ms SAG_BAS  D/C/E/F  87  84  87  32  komut  880/-1000  yon   +572 rota   +544 hata  +29  rota 11105 mm
   +4632 ms SAG      D/C/E/F  90  85  90  22  komut  880/-1000  yon   +572 rota   +544 hata  +29  rota 11100 mm
   +4642 ms SAG      D/C/E/F  88  84  94  13  komut  880/-1000  yon   +572 rota   +543 hata  +28  rota 11095 mm
   +4652 ms SAG      D/C/E/F  92  87  95   5  komut  880/-1000  yon   +572 rota   +543 hata  +28  rota 11091 mm
   +4662 ms SAG      D/C/E/F  92  87  96   1  komut  880/-1000  yon   +571 rota   +544 hata  +28  rota 11087 mm
   +4672 ms SAG      D/C/E/F  95  88  99   0  komut  880/   0  yon   +571 rota   +544 hata  +26  rota 11083 mm
   +4683 ms SAG      D/C/E/F  98  95 100   2  komut  880/   0  yon   +570 rota   +544 hata  +26  rota 11082 mm
   +4695 ms SAG      D/C/E/F  84  93  98   2  komut  880/   0  yon   +569 rota   +543 hata  +26  rota 11081 mm
   +4705 ms SAG      D/C/E/F  79  83  94   1  komut  880/   0  yon   +569 rota   +544 hata  +25  rota 11077 mm
   +4717 ms SAG      D/C/E/F  90  91  98   3  komut  880/   0  yon   +567 rota   +544 hata  +24  rota 11073 mm
   +4729 ms SAG      D/C/E/F  99  88 100   2  komut  880/   0  yon   +566 rota   +544 hata  +22  rota 11070 mm
   +4739 ms SAG      D/C/E/F  86  84  96   1  komut  880/   0  yon   +565 rota   +544 hata  +21  rota 11067 mm
   +4749 ms SAG      D/C/E/F  94  87 100   3  komut  880/   0  yon   +563 rota   +543 hata  +20  rota 11065 mm
   +4759 ms SAG      D/C/E/F  95  91 100  13  komut  880/   0  yon   +562 rota   +543 hata  +18  rota 11062 mm
   +4770 ms SAG      D/C/E/F  91  87  99  30  komut  880/   0  yon   +560 rota   +544 hata  +16  rota 11057 mm
   +4780 ms SAG      D/C/E/F  91  86  97  49  komut  880/   0  yon   +558 rota   +544 hata  +15  rota 11054 mm
   +4790 ms SAG      D/C/E/F  93  93  99  75  komut  880/   0  yon   +557 rota   +544 hata  +13  rota 11051 mm
   +4800 ms SAG      D/C/E/F  91  91  98  93  komut  880/   0  yon   +555 rota   +543 hata  +11  rota 11048 mm
   +4811 ms SAG      D/C/E/F  87  90  94  89  komut  880/   0  yon   +553 rota   +544 hata   +9  rota 11045 mm
   +4823 ms SAG      D/C/E/F  87  94  78  90  komut  880/   0  yon   +550 rota   +543 hata   +7  rota 11042 mm
   +4835 ms SAG      D/C/E/F  87  97  10  93  komut  880/   0  yon   +548 rota   +544 hata   +4  rota 11038 mm
   +4837 ms SAG      D/C/E/F  87  97  10  93  komut  880/   0  yon   +548 rota   +544 hata   +4  rota 11038 mm
   +4847 ms SAG_BIT  D/C/E/F  86  96   0  91  komut    0/1000  yon   +545 rota   +543 hata   +2  rota 11035 mm
   +4857 ms T        D/C/E/F  86  95   0  88  komut    0/1000  yon   +543 rota   +543 hata   -0  rota 11032 mm
   +4868 ms T        D/C/E/F  86  97  14  90  komut    0/1000  yon   +541 rota   +543 hata   -2  rota 11030 mm
   +4878 ms T        D/C/E/F  85  95  53  88  komut    0/1000  yon   +539 rota   +543 hata   -4  rota 11026 mm
   +4888 ms T        D/C/E/F  84  89  87  79  komut    0/1000  yon   +538 rota   +543 hata   -6  rota 11022 mm
   +4902 ms T        D/C/E/F  91  46  97  83  komut  494/1000  yon   +537 rota   +543 hata   -6  rota 11019 mm
   +4914 ms T        D/C/E/F  87  28 100  91  komut  653/1000  yon   +536 rota   +543 hata   -7  rota 11014 mm
   +4926 ms T        D/C/E/F  84  15  95  84  komut  716/1000  yon   +536 rota   +543 hata   -7  rota 11009 mm
   +4938 ms T        D/C/E/F  87  10  94  78  komut  718/1000  yon   +536 rota   +543 hata   -7  rota 11005 mm
   +4950 ms T        D/C/E/F  92  10 100  85  komut  797/1000  yon   +537 rota   +543 hata   -7  rota 10998 mm
   +4962 ms T        D/C/E/F  93  10  96  83  komut  823/1000  yon   +537 rota   +544 hata   -6  rota 10994 mm
   +4972 ms T        D/C/E/F  83  16  95  72  komut  838/1000  yon   +538 rota   +543 hata   -6  rota 10989 mm
   +4983 ms T        D/C/E/F  84  21  97  78  komut  872/1000  yon   +539 rota   +544 hata   -5  rota 10982 mm
   +4996 ms T        D/C/E/F  94  27  94  74  komut  868/1000  yon   +539 rota   +543 hata   -4  rota 10975 mm
   +5007 ms T        D/C/E/F  88  33  93  81  komut  900/1000  yon   +540 rota   +544 hata   -4  rota 10970 mm
   +5019 ms T        D/C/E/F 100  40  95  83  komut  840/1000  yon   +540 rota   +543 hata   -3  rota 10962 mm
   +5029 ms T        D/C/E/F  90  43  93  80  komut  898/1000  yon   +541 rota   +543 hata   -3  rota 10956 mm
   +5042 ms T        D/C/E/F  86  48  89  75  komut  954/ 965  yon   +541 rota   +543 hata   -2  rota 10948 mm
   +5054 ms T        D/C/E/F  83  55  90  81  komut  991/ 928  yon   +542 rota   +543 hata   -1  rota 10941 mm
   +5067 ms T        D/C/E/F  86  61  88  82  komut 1000/ 893  yon   +543 rota   +544 hata   -1  rota 10933 mm
   +5079 ms T        D/C/E/F  90  73  83  85  komut 1000/ 865  yon   +543 rota   +543 hata   -0  rota 10924 mm
   +5091 ms T        D/C/E/F  88  75  77  87  komut 1000/ 892  yon   +544 rota   +544 hata   +0  rota 10916 mm
   +5103 ms T        D/C/E/F  94  83  70 100  komut 1000/ 881  yon   +544 rota   +544 hata   +1  rota 10910 mm
   +5116 ms T        D/C/E/F 100  88  76 100  komut 1000/ 899  yon   +544 rota   +544 hata   +0  rota 10900 mm
   +5126 ms T        D/C/E/F  95  86  76 100  komut  885/1000  yon   +544 rota   +544 hata   +0  rota 10894 mm
   +5137 ms SAG_BAS  D/C/E/F  85  74  78  31  komut  880/-1000  yon   +544 rota   +544 hata   -0  rota 10888 mm
   +5147 ms SAG      D/C/E/F  92  68  73  15  komut  880/-1000  yon   +543 rota   +544 hata   -1  rota 10883 mm
   +5157 ms SAG      D/C/E/F  71  62  45   0  komut  880/-1000  yon   +543 rota   +544 hata   -1  rota 10879 mm
   +5167 ms SAG      D/C/E/F  81  51  13   0  komut  880/-1000  yon   +542 rota   +544 hata   -2  rota 10876 mm
   +5177 ms SAG      D/C/E/F  75  37   0   0  komut  880/-1000  yon   +540 rota   +544 hata   -3  rota 10873 mm
   +5187 ms SAG      D/C/E/F  70  25   0   0  komut  880/   0  yon   +540 rota   +544 hata   -4  rota 10870 mm
   +5198 ms SAG      D/C/E/F  73  18   0   0  komut  880/   0  yon   +539 rota   +543 hata   -4  rota 10868 mm
   +5209 ms SAG      D/C/E/F  68  11   0   0  komut  880/   0  yon   +539 rota   +543 hata   -5  rota 10864 mm
   +5221 ms SAG      D/C/E/F  69   5   6   0  komut  880/   0  yon   +538 rota   +542 hata   -4  rota 10861 mm
   +5233 ms SAG      D/C/E/F  70   4  11   0  komut  880/   0  yon   +538 rota   +542 hata   -4  rota 10860 mm
   +5245 ms SAG      D/C/E/F  70   6  18   3  komut  880/   0  yon   +538 rota   +541 hata   -4  rota 10857 mm
   +5256 ms SAG      D/C/E/F  74   6  27  10  komut  880/   0  yon   +538 rota   +541 hata   -3  rota 10855 mm
   +5266 ms SAG      D/C/E/F  75  10  38  18  komut  880/   0  yon   +538 rota   +540 hata   -2  rota 10852 mm
   +5278 ms SAG      D/C/E/F  74  15  78  45  komut  880/   0  yon   +537 rota   +538 hata   -1  rota 10850 mm
   +5288 ms SAG      D/C/E/F  81  23 100  85  komut  880/   0  yon   +536 rota   +537 hata   -1  rota 10848 mm
   +5299 ms SAG      D/C/E/F  80  38 100 100  komut  880/   0  yon   +534 rota   +537 hata   -3  rota 10848 mm
   +5309 ms SAG      D/C/E/F  74  57 100 100  komut  880/   0  yon   +532 rota   +535 hata   -3  rota 10846 mm
   +5319 ms SAG      D/C/E/F  56  52 100 100  komut  880/   0  yon   +530 rota   +531 hata   -1  rota 10843 mm
   +5331 ms SAG      D/C/E/F  13  27  28  70  komut  880/   0  yon   +528 rota   +528 hata   -0  rota 10840 mm
   +5342 ms SAG      D/C/E/F   0   0   0  11  komut  880/   0  yon   +526 rota   +527 hata   -2  rota 10840 mm
   +5353 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +524 rota   +527 hata   -3  rota 10840 mm
   +5363 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +522 rota   +528 hata   -6  rota 10840 mm
   +5373 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +520 rota   +524 hata   -4  rota 10838 mm
   +5385 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +519 rota   +519 hata   -0  rota 10834 mm
   +5405 ms SAG      D/C/E/F   0   0   0   0  komut  880/   0  yon   +518 rota   +517 hata   +1  rota 10833 mm
   +5411 ms SAG_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   +515 rota   +515 hata   +0  rota 10832 mm
```

## Kavsaklar
- eleman 27 X, 17.4 sn: K algisi yok, donus [('SOL', 4)], yon degisimi +13 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X, 20.2 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 25.7 sn: K algisi VAR, donus [('SOL', 100), ('SOL', 85), ('SAG', -247), ('SOL', 42), ('SAG', -63), ('SAG', -113)], yon degisimi -182 -> ZIKZAKLA gecti (6 donus)
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  709 |  0.8 /  0.2 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  714 |  0.3 /  0.1 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  677 |  8.0 /  2.2 |  3.7 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  678 | 12.3 /  4.0 |  5.6 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  537 | 36.7 / 11.4 |  2.1 | 3 |  70% | 1
33 L45S  -> 32 R90S  |  324 |  406 | 18.1 /  5.7 | 13.7 | 2 |  72% | 0
32 R90S  -> 31 L90S  |  316 |  531 |  5.9 /  2.0 |  7.7 | 2 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  485 | 17.9 /  4.4 |  7.5 | 1 |  76% | 1
30 R90S  -> 29 L45S  |  324 |  612 | 21.9 /  7.2 |  5.0 | 0 |  97% | 1
28 L90S  -> 27 X     |  344 |  422 | 35.0 / 13.4 |  4.6 | 3 |  42% | 2
24 L90C  -> 23 X     |  280 |  703 |  2.2 /  0.5 |  0.0 | 0 | 100% | 0
23 X     -> 22 R90C  |  452 |  679 |  1.8 /  0.5 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  704 |  1.4 /  0.3 |  0.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  420 | 27.6 /  7.9 |  5.6 | 0 |  28% | 1
17 X     -> 16 L90S  |  292 |  693 |  0.4 /  0.1 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.17 | SOL |  +71 |  355 | 10 L90C (-11) | kose | 11/63/92/88
  2.47 | SAG |  -70 |  411 | 9 R90C (-17) | kose | 87/93/94/17
  3.05 | SAG |  -83 |  477 | 8 R90C (-66) | kose | 84/84/65/12
  4.51 | SOL |  +79 |  408 | 7 L90C (-2) | kose | 15/59/88/89
  6.03 | SOL |  +78 |  394 | 5 L90C (+0) | kose | 12/32/88/100
  6.90 | SOL |  +61 |  346 | 4 L60S (-8) | kose | 2/14/82/91
  7.87 | SAG |  -75 |  490 | 3 R60S (-28) | kose | 100/89/90/0
  8.75 | SAG |  -96 |  564 | 2 R90S (-4) | kose | 89/86/65/8
  9.77 | SOL | +106 |  547 | 1 L90S (-33) | kose | 0/48/63/92
 10.48 | SAG |  -26 |  240 | 1 L90S (+167) | ters_kipirti | 86/88/91/26
 11.54 | SOL |  +98 |  500 | 34 L90S (-20) | kose | 6/58/79/81
 12.37 | SOL |  +28 |  208 | 33 L45S (+36) | kose | 26/94/97/85
 12.74 | SAG |  -93 |  521 | 32 R90S (-50) | kose | 80/82/0/29
 13.56 | SOL |  +98 |  512 | 31 L90S (-45) | kose | 2/49/63/90
 14.31 | SAG | -119 |  680 | 30 R90S (-74) | kose | 100/97/97/4
 15.40 | SOL |  +45 |  276 | 29 L45S (-62) | kose | 31/50/100/100
 16.23 | SOL | +100 |  509 | 28 L90S (-16) | kose | 28/86/100/92
 16.99 | SAG |  -25 |  249 | 28 L90S (+205) | ters_kipirti | 98/98/100/33
 17.38 | SOL |   +4 |   52 | 27 X (-75) | kavsakta | 27/0/95/89
 17.93 | SOL |  +76 |  387 | 26 L90C (+8) | kose | 9/61/100/87
 18.50 | SOL |  +66 |  335 | 25 L90C (+0) | kose | 15/35/100/98
 19.06 | SOL |  +71 |  342 | 24 L90C (-51) | kose | 16/56/93/94
 19.64 | SOL |   +3 |   28 | 24 L90C (+148) | kose | 16/0/99/91
 20.90 | SAG |  -67 |  384 | 22 R90C (-17) | kose | 96/100/94/8
 21.84 | SOL |  +87 |  440 | 21 L90C (-8) | kose | 5/76/100/93
 22.43 | SOL |  +49 |  259 | 20 L90C (+22) | kose | 26/23/100/98
 23.74 | SOL |  +98 |  506 | 19 L90S (-38) | kose | 18/82/74/89
 24.50 | SAG |  -26 |  289 | 19 L90S (+214) | ters_kipirti | 95/89/93/27
 24.91 | SAG |  -59 |  405 | 18 R90S (-9) | kose | 80/11/0/28
 25.63 | SAG |   -0 |    8 | 17 X (-127) | kavsakta | 62/90/2/2
 26.19 | SOL | +100 |  512 | 16 L90S (-39) | kose | 0/19/68/92
 27.01 | SOL |  +85 |  489 | 15 L90S (+24) | kose | 2/0/17/80
 27.70 | SAG | -247 | 1233 | 14 L90S (-124) | TERS | 84/83/85/15
 29.08 | SOL |  +42 |  245 | - | kopukken | 0/82/93/73
 29.37 | SAG |  -63 |  388 | 15 L90S (+118) | TERS | 81/71/85/30
 30.12 | SAG | -113 |  655 | 15 L90S (-26) | TERS | 92/88/65/29
 31.58 | SOL | +108 |  588 | 18 R90S (+120) | TERS | 32/82/70/92
 32.32 | SAG |  -27 |  226 | 18 R90S (-91) | kose | 87/84/87/32
 32.84 | SAG |  -28 |  274 | 19 L90S (+104) | ters_kipirti | 85/74/78/31

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 39 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.17 | Sol | 11 | 63 | Yay | S viraj sonu |
| 2 | 2.47 | Sağ | 17 | 94 | Yay | S viraj 2 |
| 3 | 3.05 | Sağ | 12 | 65 | Yay | S viraj 1 |
| 4 | 4.51 | Sol | 15 | 59 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.03 | Sol | 12 | 32 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.90 | Sol | 2 | 14 | Keskin | çapraz sonu |
| 7 | 7.87 | Sağ | 0 | 90 | Yay | çapraz başlangıcı |
| 8 | 8.75 | Sağ | 8 | 65 | Yay | iç basamak |
| 9 | 9.77 | Sol | 0 | 48 | Keskin | üst kenar sonu köşesi |
| 10 | 10.48 | Sağ | 26 | 91 | Yay | üst kenar sonu köşesi |
| 11 | 11.54 | Sol | 6 | 58 | Yay | sol üst köşe (bitişten önce) |
| 12 | 12.37 | Sol | 26 | 94 | Yay | zikzak çıkışı |
| 13 | 12.74 | Sağ | 29 | 0 | Keskin | zikzak 3. köşe |
| 14 | 13.56 | Sol | 2 | 49 | Keskin | zikzak 2. köşe |
| 15 | 14.31 | Sağ | 4 | 97 | Yay | zikzak 1. köşe |
| 16 | 15.40 | Sol | 31 | 50 | Yay | zikzak girişi |
| 17 | 16.23 | Sol | 28 | 86 | Yay | sol kenar köşesi |
| 18 | 16.99 | Sağ | 33 | 100 | Yay | sol kenar köşesi |
| 19 | 17.38 | Sol | 27 | 0 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 20 | 17.93 | Sol | 9 | 61 | Yay | yuvarlak kare 3. köşe |
| 21 | 18.50 | Sol | 15 | 35 | Keskin | yuvarlak kare 2. köşe |
| 22 | 19.06 | Sol | 16 | 56 | Yay | yuvarlak kare 1. köşe |
| 23 | 19.64 | Sol | 16 | 0 | Keskin | yuvarlak kare 1. köşe |
| 24 | 20.90 | Sağ | 8 | 94 | Yay | yuvarlak kare girişi |
| 25 | 21.84 | Sol | 5 | 76 | Yay | sol alt yuvarlak köşe 2 |
| 26 | 22.43 | Sol | 26 | 23 | Keskin | sol alt yuvarlak köşe |
| 27 | 23.74 | Sol | 18 | 82 | Yay | alt basamak |
| 28 | 24.50 | Sağ | 27 | 93 | Yay | alt basamak |
| 29 | 24.91 | Sağ | 28 | 0 | Keskin | kare çıkışı |
| 30 | 25.63 | Sağ | 2 | 2 | Keskin | sağ kare kavşağı (2. geçiş) |
| 31 | 26.19 | Sol | 0 | 19 | Keskin | sağ kare 3. köşe |
| 32 | 27.01 | Sol | 2 | 0 | Keskin | sağ kare 2. köşe |
| 33 | 27.70 | Sağ | 15 | 85 | Yay | sağ kare 1. köşe |
| 34 | 29.08 | Sol | 0 | 82 | Yay | Konum belirsiz |
| 35 | 29.37 | Sağ | 30 | 85 | Yay | sağ kare 2. köşe |
| 36 | 30.12 | Sağ | 29 | 65 | Yay | sağ kare 2. köşe |
| 37 | 31.58 | Sol | 32 | 82 | Yay | kare çıkışı |
| 38 | 32.32 | Sağ | 32 | 87 | Yay | kare çıkışı |
| 39 | 32.84 | Sağ | 31 | 78 | Yay | alt basamak |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.09 | 0.09 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.15 | 0.15 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.17 | 0.18 | Sağ | 70 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.16 | 1.17 | Sol | 11 | altı | S viraj sonu | 1.17 sn dönüş başladı (okuma 11), 71° / 355 ms |
| 1.21 | 1.22 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.43 | 1.43 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.48 | 1.49 | Sol | 31 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.46 | 2.47 | Sağ | 17 | altı | S viraj 2 | 2.47 sn dönüş başladı (okuma 17), 70° / 411 ms |
| 2.50 | 2.51 | Sağ | 16 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.77 | 2.79 | Sağ | 8 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.82 | 2.83 | Sağ | 27 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.04 | 3.05 | Sağ | 12 | altı | S viraj 1 | 3.05 sn dönüş başladı (okuma 12), 83° / 477 ms |
| 3.10 | 3.11 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 3.43 | 3.43 | Sağ | 69 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.47 | 3.48 | Sağ | 12 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.51 | 4.51 | Sol | 15 | altı | kesikli bölümün alt köşesi | 4.51 sn dönüş başladı (okuma 15), 79° / 408 ms |
| 4.55 | 4.56 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.66 | 4.67 | Sağ | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.84 | 4.85 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.87 | 4.88 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.92 | 4.92 | Sağ | 51 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.02 | 6.03 | Sol | 12 | altı | sağ üst yuvarlak köşe | 6.03 sn dönüş başladı (okuma 12), 78° / 394 ms |
| 6.06 | 6.07 | Sol | 18 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.33 | 6.34 | Sol | 18 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.37 | 6.38 | Sol | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.68 | 6.70 | Sol | 71 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.69 | 6.71 | Sağ | 74 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.83 | 6.88 | Sağ | 66 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.85 | 6.90 | Sol | 37 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.93 | 6.93 | Sol | 43 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.15 | 7.16 | Sol | 43 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.20 | 7.20 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.87 | 7.87 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.89 | 7.91 | Sağ | 31 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.26 | 8.26 | Sağ | 62 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.29 | 8.31 | Sağ | 15 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.75 | 8.75 | Sağ | 8 | altı | iç basamak | 8.75 sn dönüş başladı (okuma 8), 96° / 564 ms, keskin köşe |
| 8.77 | 8.77 | Sağ | 28 | altı | iç basamak | Yeni dönüş yok |
| 9.22 | 9.22 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.43 | 9.43 | Sağ | 71 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 9.47 | 9.48 | Sağ | 73 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 9.76 | 9.76 | Sol | 42 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.79 | 9.79 | Sol | 45 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.23 | 10.23 | Sol | 38 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.27 | 10.28 | Sol | 22 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.42 | 10.49 | Sağ | 17 | altı | üst kenar sonu köşesi | 10.48 sn dönüş başladı (okuma 26), 26° / 240 ms, keskin köşe |
| 10.63 | 10.65 | Sağ | 12 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.72 | 10.90 | Sağ | 59 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.74 | 10.76 | Sol | 70 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.82 | 10.82 | Sol | 72 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.84 | 10.89 | Sol | 66 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.20 | 11.21 | Sağ | 72 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.34 | 11.41 | Sol | 69 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.38 | 11.43 | Sağ | 66 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.53 | 11.53 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.56 | 11.56 | Sol | 21 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.61 | 11.61 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 11.78 | 11.84 | Sağ | 70 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 11.96 | 11.96 | Sol | 50 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.99 | 12.00 | Sol | 16 | altı | zikzak çıkışı | Yeni dönüş yok |
| 12.20 | 12.20 | Sağ | 74 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.34 | 12.38 | Sol | 12 | altı | zikzak çıkışı | 12.37 sn dönüş başladı (okuma 26), 28° / 208 ms, keskin köşe |
| 12.50 | 12.52 | Sol | 21 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.73 | 12.73 | Sol | 74 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.73 | 12.74 | Sağ | 29 | altı | zikzak 3. köşe | 12.74 sn dönüş başladı (okuma 29), 93° / 521 ms, keskin köşe |
| 12.77 | 12.78 | Sağ | 15 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 13.16 | 13.17 | Sağ | 35 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.20 | 13.21 | Sağ | 29 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.58 | 13.58 | Sol | 46 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.00 | 14.00 | Sol | 53 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.02 | 14.03 | Sol | 14 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 14.33 | 14.34 | Sağ | 19 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.90 | 14.91 | Sağ | 14 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.94 | 14.94 | Sağ | 37 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.19 | 15.20 | Sağ | 72 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.39 | 15.40 | Sol | 31 | altı | zikzak girişi | 15.40 sn dönüş başladı (okuma 31), 45° / 276 ms, keskin köşe |
| 15.45 | 15.48 | Sol | 14 | altı | zikzak girişi | Yeni dönüş yok |
| 15.55 | 15.57 | Sol | 14 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.61 | 15.61 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.83 | 15.83 | Sağ | 74 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.84 | 15.85 | Sol | 71 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 16.23 | 16.23 | Sol | 28 | altı | sol kenar köşesi | 16.23 sn dönüş başladı (okuma 28), 100° / 509 ms, keskin köşe |
| 16.26 | 16.26 | Sol | 51 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 16.66 | 16.66 | Sol | 24 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.69 | 16.69 | Sol | 51 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.98 | 17.00 | Sağ | 14 | altı | sol kenar köşesi | 16.99 sn dönüş başladı (okuma 33), 25° / 249 ms, keskin köşe |
| 17.18 | 17.18 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.38 | 17.39 | Sol | 13 | altı | yuvarlak kare kavşağı (2. geçiş) | 17.38 sn dönüş başladı (okuma 27), 4° / 52 ms |
| 17.43 | 17.44 | Sağ | 8 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.43 | 17.44 | Sol | 48 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.92 | 17.93 | Sol | 9 | altı | yuvarlak kare 3. köşe | 17.93 sn dönüş başladı (okuma 9), 76° / 387 ms |
| 17.96 | 17.98 | Sol | 9 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.24 | 18.24 | Sol | 43 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.27 | 18.28 | Sol | 29 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.49 | 18.50 | Sol | 15 | altı | yuvarlak kare 2. köşe | 18.50 sn dönüş başladı (okuma 15), 66° / 335 ms |
| 18.55 | 18.58 | Sol | 10 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.74 | 18.76 | Sol | 15 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.79 | 18.80 | Sol | 18 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 19.04 | 19.06 | Sol | 16 | altı | yuvarlak kare 1. köşe | 19.06 sn dönüş başladı (okuma 16), 71° / 342 ms |
| 19.11 | 19.11 | Sol | 25 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 19.30 | 19.31 | Sol | 42 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 19.36 | 19.37 | Sol | 24 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.64 | 19.64 | Sol | 16 | altı | yuvarlak kare 1. köşe | 19.64 sn dönüş başladı (okuma 16), 3° / 28 ms |
| 19.67 | 19.67 | Sağ | 32 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.67 | 19.68 | Sol | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.70 | 19.70 | Sağ | 53 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.53 | 20.54 | Sağ | 72 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 20.89 | 20.90 | Sağ | 8 | altı | yuvarlak kare girişi | 20.90 sn dönüş başladı (okuma 8), 67° / 384 ms |
| 20.93 | 20.94 | Sağ | 25 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.18 | 21.19 | Sağ | 43 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.23 | 21.24 | Sağ | 13 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.87 | 21.88 | Sol | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 22.18 | 22.20 | Sol | 15 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.25 | 22.26 | Sol | 29 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.41 | 22.43 | Sol | 26 | altı | sol alt yuvarlak köşe | 22.43 sn dönüş başladı (okuma 26), 49° / 259 ms |
| 22.49 | 22.59 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.64 | 22.66 | Sol | 28 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.74 | 23.74 | Sol | 18 | altı | alt basamak | 23.74 sn dönüş başladı (okuma 18), 98° / 506 ms, keskin köşe |
| 23.77 | 23.77 | Sol | 60 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 24.17 | 24.17 | Sol | 39 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.19 | 24.20 | Sol | 15 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.49 | 24.51 | Sağ | 12 | altı | alt basamak | 24.50 sn dönüş başladı (okuma 27), 26° / 289 ms, keskin köşe |
| 24.70 | 24.71 | Sağ | 29 | altı | kare çıkışı | Yeni dönüş yok |
| 24.91 | 24.91 | Sağ | 28 | altı | kare çıkışı | 24.91 sn dönüş başladı (okuma 28), 59° / 405 ms, keskin köşe |
| 24.95 | 24.97 | Sağ | 34 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.21 | 25.22 | Sağ | 10 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.27 | 25.27 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.62 | 25.62 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.63 | 25.63 | Sol | 62 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.65 | 25.66 | Sağ | 16 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 25.66 | 25.67 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.19 | 26.19 | Sol | 44 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 26.21 | 26.21 | Sol | 46 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 26.63 | 26.63 | Sol | 42 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 26.66 | 26.66 | Sol | 24 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 26.98 | 26.98 | Sağ | 65 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.00 | 27.00 | Sol | 43 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.03 | 27.04 | Sol | 24 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.39 | 27.41 | Sol | 23 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.44 | 27.45 | Sol | 23 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 27.61 | 27.61 | Sol | 73 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 27.66 | 27.66 | Sol | 73 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.68 | 27.70 | Sağ | 15 | altı | sağ kare 1. köşe | 27.70 sn dönüş başladı (okuma 15), 247° / 1233 ms, keskin köşe |
| 27.78 | 27.78 | Sağ | 42 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.81 | 27.81 | Sol | 45 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.84 | 27.85 | Sol | 11 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 28.84 | 28.85 | Sağ | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 28.87 | 28.87 | Sağ | 32 | altı | Konum belirsiz | Yeni dönüş yok |
| 28.99 | 29.00 | Sol | 29 | altı | Konum belirsiz | Yeni dönüş yok |
| 29.05 | 29.05 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 29.08 | 29.08 | Sağ | 73 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 29.11 | 29.21 | Sol | 10 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 29.27 | 29.28 | Sol | 25 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 29.36 | 29.37 | Sağ | 30 | altı | sağ kare 2. köşe | 29.37 sn dönüş başladı (okuma 30), 63° / 388 ms, keskin köşe |
| 29.41 | 29.43 | Sağ | 15 | altı | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 29.64 | 29.66 | Sağ | 26 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 29.70 | 29.72 | Sağ | 12 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 30.11 | 30.12 | Sağ | 29 | altı | sağ kare 2. köşe | 30.12 sn dönüş başladı (okuma 29), 113° / 655 ms, keskin köşe |
| 30.15 | 30.15 | Sağ | 35 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 30.68 | 30.68 | Sağ | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 30.72 | 30.73 | Sağ | 29 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 31.13 | 31.13 | Sağ | 30 | altı | sağ kare 3. köşe | Kavşak |
| 31.15 | 31.15 | Sağ | 12 | altı | sağ kare 3. köşe | Kavşak |
| 31.15 | 31.16 | Sol | 19 | altı | sağ kare 3. köşe | Kavşak |
| 31.58 | 31.58 | Sol | 32 | altı | kare çıkışı | 31.58 sn dönüş başladı (okuma 32), 108° / 588 ms, keskin köşe |
| 31.61 | 31.61 | Sol | 53 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 32.09 | 32.09 | Sol | 31 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 32.12 | 32.12 | Sol | 30 | altı | kare çıkışı | Yeni dönüş yok |
| 32.28 | 32.34 | Sağ | 13 | altı | kare çıkışı | 32.32 sn dönüş başladı (okuma 32), 27° / 226 ms, keskin köşe |
| 32.46 | 32.48 | Sağ | 13 | altı | kare çıkışı | Yeni dönüş yok |
| 32.67 | 32.67 | Sağ | 72 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 32.70 | 32.70 | Sağ | 74 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 32.84 | 32.85 | Sağ | 15 | altı | alt basamak | 32.84 sn dönüş başladı (okuma 31), 28° / 274 ms, keskin köşe |
| 32.86 | 32.86 | Sol | 71 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 32.89 | 32.96 | Sol | 68 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 32.96 | 32.98 | Sağ | 10 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 32.98 | 32.98 | Sol | 74 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 33.01 | 33.03 | Sol | 13 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 33.03 | 33.04 | Sağ | 11 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.5, 6 GAP 5.2, 5 L90C 5.9, 4 L60S 6.9, 3 R60S 8.0, 2 R90S 8.8, 1 L90S 9.8, 34 L90S 11.6, 33 L45S 12.0, 32 R90S 12.9, 31 L90S 13.7, 30 R90S 14.5, 29 L45S 15.5, 28 L90S 16.3, 27 X 17.5, 26 L90C 17.9, 25 L90C 18.5, 24 L90C 19.1, 23 X 20.3, 22 R90C 20.9, 21 L90C 21.9, 20 L90C 22.4, 19 L90S 23.8, 18 R90S 24.9, 17 X 25.8, 16 L90S 26.3, 15 L90S 26.7

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test14/2026-12-01-kuzeyking-yarisma-saha-gap-test14_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test14/2026-12-01-kuzeyking-yarisma-saha-gap-test14_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test14/2026-12-01-kuzeyking-yarisma-saha-gap-test14_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test14/2026-12-01-kuzeyking-yarisma-saha-gap-test14_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test14/2026-12-01-kuzeyking-yarisma-saha-gap-test14_olay1.png
