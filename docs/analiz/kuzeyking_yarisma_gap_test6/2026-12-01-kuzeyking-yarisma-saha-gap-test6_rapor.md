# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test6

Kaynak: YOGUN bellek kaydi (602 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 6.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 98, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 5.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1696 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 7 (kose 4, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 2), donuslerde toplam 3.6 sn. Ani teker komut degisimi 26 (4.0/sn).

## Kritik olaylar

### 1. TERS_DONUS + ROTADAN_KOPMA, TERS_DONUS  (2.58 - 5.03 sn)
Yer: rota 1145 mm: onceki eleman 2 L90S (101 mm geride), sonraki 3 L60S (115 mm ileride)
- KOK SEBEP ADAYI: 2.58 sn'de eleman 3 L60S'de robot 58 yerine 235 derece dondu (fazla donme)
- ROBOT ROTADAN KOPTU: robot rotanin 248 mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi
- kopus aninda robotun yonu rotadan -98 derece farkli
- geri girdigi yer: rota 1008 mm, eleman 1 R90S'den 352 mm sonra (robot arada 712 mm yol gitti)
- robot SAG dondu (-235 derece, 945 ms); burada beklenen eleman 3 L60S (+58 derece)
- donusu tetikleyen okuma D/C/E/F = 93/94/94/22
- olaydan once cizgi: -53 ms robotun SOLUNDA 5 mm, -42 ms robotun SOLUNDA 6 mm, -31 ms robotun SAGINDA 3 mm, -18 ms robotun SAGINDA 19 mm, -8 ms robotun SAGINDA 30 mm
- olaydan onceki 11 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -127 ms T        D/C/E/F  89  95  79  89  komut  959/1000  yon    +15 rota     +1 hata  +14  rota  1065 mm
    -115 ms T        D/C/E/F  84  82  81  88  komut  864/1000  yon    +14 rota     +1 hata  +13  rota  1072 mm
    -103 ms T        D/C/E/F  81  77  79  88  komut  861/1000  yon    +13 rota     +1 hata  +12  rota  1079 mm
     -75 ms T        D/C/E/F  76  75  75  86  komut  898/1000  yon    +12 rota     +0 hata  +12  rota  1086 mm
     -64 ms T        D/C/E/F  86  88  86  89  komut  986/1000  yon    +11 rota     -0 hata  +12  rota  1103 mm
     -53 ms T        D/C/E/F  89  89  97  89  komut 1000/ 997  yon    +12 rota     -0 hata  +12  rota  1111 mm
     -42 ms T        D/C/E/F  88  90  98  89  komut  997/1000  yon    +12 rota     -0 hata  +12  rota  1117 mm
     -31 ms T        D/C/E/F  90  89  99  84  komut 1000/ 996  yon    +12 rota     -0 hata  +13  rota  1125 mm
     -18 ms T        D/C/E/F  90  92  99  66  komut 1000/ 917  yon    +13 rota     -1 hata  +13  rota  1135 mm
      -8 ms T        D/C/E/F  93  94  96  43  komut 1000/ 821  yon    +13 rota     -1 hata  +14  rota  1141 mm
      +0 ms SAG_BAS  D/C/E/F  93  94  94  22  komut 1000/-1000  yon    +13 rota     -1 hata  +14  rota  1145 mm
     +10 ms SAG      D/C/E/F  91  91  89   3  komut 1000/-1000  yon    +14 rota     -1 hata  +14  rota  1153 mm
     +20 ms SAG      D/C/E/F  88  86  87   0  komut 1000/-1000  yon    +14 rota     -1 hata  +14  rota  1160 mm
     +30 ms SAG      D/C/E/F  93  96  94   0  komut 1000/-1000  yon    +14 rota     -1 hata  +14  rota  1167 mm
     +41 ms SAG      D/C/E/F 100 100 100   0  komut 1000/-1000  yon    +14 rota     -0 hata  +14  rota  1172 mm
     +52 ms SAG      D/C/E/F 100 100 100   0  komut 1000/   0  yon    +13 rota     -0 hata  +14  rota  1175 mm
     +62 ms SAG      D/C/E/F 100 100 100  19  komut 1000/   0  yon    +13 rota     -1 hata  +13  rota  1179 mm
     +72 ms SAG      D/C/E/F 100  99 100  63  komut 1000/   0  yon    +12 rota     -0 hata  +12  rota  1183 mm
     +83 ms SAG      D/C/E/F 100 100  86  91  komut 1000/   0  yon    +11 rota     -0 hata  +11  rota  1187 mm
     +93 ms SAG      D/C/E/F 100 100  31 100  komut 1000/   0  yon    +10 rota     -1 hata  +10  rota  1190 mm
    +103 ms SAG      D/C/E/F 100  99   1  95  komut 1000/   0  yon     +9 rota     -0 hata   +9  rota  1193 mm
    +113 ms SAG      D/C/E/F 100  91   1  94  komut 1000/   0  yon     +7 rota     -0 hata   +8  rota  1197 mm
    +124 ms SAG      D/C/E/F 100  55  25  98  komut 1000/   0  yon     +6 rota     -1 hata   +6  rota  1200 mm
    +134 ms SAG      D/C/E/F 100   6  78  99  komut 1000/   0  yon     +4 rota     +0 hata   +4  rota  1206 mm
    +144 ms SAG      D/C/E/F 100   0 100  97  komut 1000/   0  yon     +2 rota     -1 hata   +3  rota  1208 mm
    +154 ms SAG      D/C/E/F   2  23 100  93  komut 1000/   0  yon     +0 rota     -0 hata   +1  rota  1213 mm
    +164 ms SAG      D/C/E/F   2  80 100  92  komut 1000/   0  yon     -2 rota     -0 hata   -1  rota  1217 mm
    +174 ms SAG      D/C/E/F  67 100 100  94  komut 1000/   0  yon     -4 rota     -1 hata   -2  rota  1219 mm
    +184 ms SAG      D/C/E/F 100 100 100  95  komut 1000/   0  yon     -6 rota     -0 hata   -6  rota  1225 mm
    +195 ms SAG      D/C/E/F 100 100 100  96  komut 1000/   0  yon     -9 rota     -1 hata   -8  rota  1228 mm
    +205 ms SAG      D/C/E/F 100 100 100  99  komut 1000/   0  yon    -11 rota     -1 hata  -11  rota  1232 mm
    +216 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -14 rota     -0 hata  -13  rota  1236 mm
    +226 ms SAG      D/C/E/F 100  96 100 100  komut 1000/   0  yon    -16 rota     -1 hata  -15  rota  1239 mm
    +236 ms SAG      D/C/E/F 100  93 100  99  komut 1000/   0  yon    -19 rota     -0 hata  -19  rota  1243 mm
    +247 ms SAG      D/C/E/F  99  91 100  96  komut 1000/   0  yon    -21 rota     -1 hata  -21  rota  1246 mm
    +258 ms SAG      D/C/E/F  94  92  99  92  komut 1000/   0  yon    -24 rota     -0 hata  -24  rota  1250 mm
    +268 ms SAG      D/C/E/F  95  92 100  94  komut 1000/   0  yon    -27 rota     -0 hata  -27  rota  1253 mm
    +279 ms SAG      D/C/E/F  96  92 100  98  komut 1000/   0  yon    -30 rota     -1 hata  -29  rota  1255 mm
    +291 ms SAG      D/C/E/F  98  94 100  99  komut 1000/   0  yon    -33 rota     -4 hata  -29  rota  1254 mm
    +301 ms SAG      D/C/E/F 100  94 100  96  komut 1000/   0  yon    -36  (ROTADAN KOPUK)
    +311 ms SAG      D/C/E/F 100  95 100 100  komut 1000/   0  yon    -39  (ROTADAN KOPUK)
    +321 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -42  (ROTADAN KOPUK)
    +331 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -45  (ROTADAN KOPUK)
    +342 ms SAG      D/C/E/F 100  98 100 100  komut 1000/   0  yon    -48  (ROTADAN KOPUK)
    +352 ms SAG      D/C/E/F 100  99 100 100  komut 1000/   0  yon    -51  (ROTADAN KOPUK)
    +364 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -54  (ROTADAN KOPUK)
    +374 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -58  (ROTADAN KOPUK)
    +385 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -61  (ROTADAN KOPUK)
    +395 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -63  (ROTADAN KOPUK)
    +405 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -66  (ROTADAN KOPUK)
    +415 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -69  (ROTADAN KOPUK)
    +427 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -72  (ROTADAN KOPUK)
    +437 ms SAG      D/C/E/F 100  99 100 100  komut 1000/   0  yon    -76  (ROTADAN KOPUK)
    +447 ms SAG      D/C/E/F 100  99 100 100  komut 1000/   0  yon    -78  (ROTADAN KOPUK)
    +457 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -81  (ROTADAN KOPUK)
    +467 ms SAG      D/C/E/F  99 100 100 100  komut 1000/   0  yon    -84  (ROTADAN KOPUK)
    +478 ms SAG      D/C/E/F  98 100 100 100  komut 1000/   0  yon    -87  (ROTADAN KOPUK)
    +488 ms SAG      D/C/E/F  97 100 100  90  komut 1000/   0  yon    -90  (ROTADAN KOPUK)
    +498 ms SAG      D/C/E/F  94  99  96  87  komut 1000/   0  yon    -93  (ROTADAN KOPUK)
    +508 ms SAG      D/C/E/F  91  97  94  85  komut 1000/   0  yon    -96  (ROTADAN KOPUK)
    +518 ms SAG      D/C/E/F  85  92  92  81  komut 1000/   0  yon    -99  (ROTADAN KOPUK)
    +528 ms SAG      D/C/E/F  79  88  89  78  komut 1000/   0  yon   -102  (ROTADAN KOPUK)
    +538 ms SAG      D/C/E/F  76  86  87  78  komut 1000/   0  yon   -104  (ROTADAN KOPUK)
    +550 ms SAG      D/C/E/F  74  82  85  77  komut 1000/   0  yon   -108  (ROTADAN KOPUK)
    +562 ms SAG      D/C/E/F  75  80  86  78  komut 1000/   0  yon   -111  (ROTADAN KOPUK)
    +572 ms SAG      D/C/E/F  77  84  91  83  komut 1000/   0  yon   -114  (ROTADAN KOPUK)
    +585 ms SAG      D/C/E/F  82  84  96  91  komut 1000/   0  yon   -118  (ROTADAN KOPUK)
    +596 ms SAG      D/C/E/F  83  89 100  94  komut 1000/   0  yon   -121  (ROTADAN KOPUK)
    +606 ms SAG      D/C/E/F  80  92 100  94  komut 1000/   0  yon   -124  (ROTADAN KOPUK)
    +616 ms SAG      D/C/E/F  86  95 100  91  komut 1000/   0  yon   -126  (ROTADAN KOPUK)
    +626 ms SAG      D/C/E/F  87  96 100  87  komut 1000/   0  yon   -129  (ROTADAN KOPUK)
    +636 ms SAG      D/C/E/F  89  98 100  83  komut 1000/   0  yon   -132  (ROTADAN KOPUK)
    +647 ms SAG      D/C/E/F  89 100 100  80  komut 1000/   0  yon   -135  (ROTADAN KOPUK)
    +657 ms SAG      D/C/E/F  90 100 100  79  komut 1000/   0  yon   -138  (ROTADAN KOPUK)
    +668 ms SAG      D/C/E/F  93 100 100  81  komut 1000/   0  yon   -141  (ROTADAN KOPUK)
    +678 ms SAG      D/C/E/F  92 100 100  82  komut 1000/   0  yon   -144  (ROTADAN KOPUK)
    +688 ms SAG      D/C/E/F  95 100 100  86  komut 1000/   0  yon   -147  (ROTADAN KOPUK)
    +698 ms SAG      D/C/E/F 100 100 100  92  komut 1000/   0  yon   -150  (ROTADAN KOPUK)
    +708 ms SAG      D/C/E/F 100 100 100  97  komut 1000/   0  yon   -153  (ROTADAN KOPUK)
    +718 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon   -156  (ROTADAN KOPUK)
    +728 ms SAG      D/C/E/F 100 100  98  97  komut 1000/   0  yon   -158  (ROTADAN KOPUK)
    +738 ms SAG      D/C/E/F 100 100  97  97  komut 1000/   0  yon   -162  (ROTADAN KOPUK)
    +749 ms SAG      D/C/E/F 100 100  98  93  komut 1000/   0  yon   -165  (ROTADAN KOPUK)
    +760 ms SAG      D/C/E/F 100 100  97  91  komut 1000/   0  yon   -168  (ROTADAN KOPUK)
    +770 ms SAG      D/C/E/F 100 100  98  91  komut 1000/   0  yon   -171  (ROTADAN KOPUK)
    +781 ms SAG      D/C/E/F 100  99  96  91  komut 1000/   0  yon   -174  (ROTADAN KOPUK)
    +804 ms SAG      D/C/E/F 100  96  95  91  komut 1000/   0  yon   -176  (ROTADAN KOPUK)
    +814 ms SAG      D/C/E/F 100  97  95  97  komut 1000/   0  yon   -183  (ROTADAN KOPUK)
    +824 ms SAG      D/C/E/F 100  99  96 100  komut 1000/   0  yon   -186  (ROTADAN KOPUK)
    +834 ms SAG      D/C/E/F 100  97  97 100  komut 1000/   0  yon   -189  (ROTADAN KOPUK)
    +845 ms SAG      D/C/E/F 100  97 100 100  komut 1000/   0  yon   -192  (ROTADAN KOPUK)
    +855 ms SAG      D/C/E/F 100  96  99 100  komut 1000/   0  yon   -195  (ROTADAN KOPUK)
    +865 ms SAG      D/C/E/F 100  96 100  90  komut 1000/   0  yon   -198  (ROTADAN KOPUK)
    +875 ms SAG      D/C/E/F 100  93 100  16  komut 1000/   0  yon   -201  (ROTADAN KOPUK)
    +885 ms SAG      D/C/E/F 100  90 100   0  komut 1000/   0  yon   -204  (ROTADAN KOPUK)
    +895 ms SAG      D/C/E/F 100  89  99  15  komut 1000/   0  yon   -207  (ROTADAN KOPUK)
    +905 ms SAG      D/C/E/F 100  91  97  75  komut 1000/   0  yon   -210  (ROTADAN KOPUK)
    +916 ms SAG      D/C/E/F 100  92  98 100  komut 1000/   0  yon   -213  (ROTADAN KOPUK)
    +927 ms SAG      D/C/E/F 100  94  63 100  komut 1000/   0  yon   -216  (ROTADAN KOPUK)
    +935 ms SAG      D/C/E/F 100  93   2 100  komut 1000/   0  yon   -218  (ROTADAN KOPUK)
    +945 ms SAG_BIT  D/C/E/F 100  95   0 100  komut    0/1000  yon   -221  (ROTADAN KOPUK)
    +955 ms T        D/C/E/F 100  93  22 100  komut    0/1000  yon   -224  (ROTADAN KOPUK)
    +965 ms T        D/C/E/F 100  41  78 100  komut    0/1000  yon   -227  (ROTADAN KOPUK)
    +975 ms T        D/C/E/F 100   0  96 100  komut    0/1000  yon   -229  (ROTADAN KOPUK)
    +988 ms T        D/C/E/F  96   0 100 100  komut    0/1000  yon   -232  (ROTADAN KOPUK)
    +998 ms T        D/C/E/F  32  40 100 100  komut  406/1000  yon   -233  (ROTADAN KOPUK)
   +1008 ms T        D/C/E/F   0  81 100 100  komut  651/1000  yon   -234  (ROTADAN KOPUK)
   +1019 ms T        D/C/E/F   0  96 100 100  komut  853/1000  yon   -234  (ROTADAN KOPUK)
   +1029 ms T        D/C/E/F   5  98 100  90  komut  899/1000  yon   -234  (ROTADAN KOPUK)
   +1040 ms T        D/C/E/F  20  99 100  97  komut  960/1000  yon   -233  (ROTADAN KOPUK)
   +1052 ms T        D/C/E/F  48 100 100  92  komut 1000/ 942  yon   -232  (ROTADAN KOPUK)
   +1063 ms T        D/C/E/F  57  97 100  84  komut 1000/ 906  yon   -231  (ROTADAN KOPUK)
   +1074 ms T        D/C/E/F  65  97 100  89  komut 1000/ 911  yon   -230  (ROTADAN KOPUK)
   +1085 ms T        D/C/E/F  75  95 100  92  komut 1000/ 914  yon   -229  (ROTADAN KOPUK)
   +1097 ms T        D/C/E/F  85  92  97  84  komut 1000/ 922  yon   -228  (ROTADAN KOPUK)
   +1107 ms T        D/C/E/F  81  88  97  85  komut 1000/ 983  yon   -227  (ROTADAN KOPUK)
   +1118 ms T        D/C/E/F  95  92 100  90  komut 1000/ 996  yon   -227  (ROTADAN KOPUK)
   +1129 ms T        D/C/E/F 100  95 100 100  komut 1000/ 963  yon   -227  (ROTADAN KOPUK)
   +1141 ms T        D/C/E/F 100  94 100 100  komut 1000/ 981  yon   -226  (ROTADAN KOPUK)
   +1152 ms T        D/C/E/F 100  92 100  96  komut  971/1000  yon   -226  (ROTADAN KOPUK)
   +1163 ms T        D/C/E/F 100  94 100  98  komut  991/1000  yon   -226  (ROTADAN KOPUK)
   +1173 ms T        D/C/E/F 100  98 100 100  komut 1000/ 953  yon   -226  (ROTADAN KOPUK)
   +1185 ms T        D/C/E/F 100 100 100  97  komut 1000/ 959  yon   -226  (ROTADAN KOPUK)
   +1195 ms T        D/C/E/F  95  96 100  95  komut 1000/ 963  yon   -225  (ROTADAN KOPUK)
   +1207 ms T        D/C/E/F  92  98 100  93  komut 1000/ 972  yon   -225  (ROTADAN KOPUK)
   +1217 ms T        D/C/E/F  91  95 100  95  komut 1000/ 974  yon   -225  (ROTADAN KOPUK)
   +1227 ms T        D/C/E/F  76  94 100  93  komut  968/1000  yon   -225  (ROTADAN KOPUK)
   +1231 ms SOL_BAS  D/C/E/F  28  94  98  87  komut -1000/1000  yon   -225  (ROTADAN KOPUK)
   +1243 ms SOL      D/C/E/F   0  90  94  83  komut -1000/1000  yon   -224  (ROTADAN KOPUK)
   +1253 ms SOL      D/C/E/F   1  86  98  88  komut -1000/1000  yon   -224  (ROTADAN KOPUK)
   +1264 ms SOL      D/C/E/F  23  86 100  95  komut -1000/1000  yon   -224  (ROTADAN KOPUK)
   +1274 ms SOL      D/C/E/F  79  92 100 100  komut    0/1000  yon   -223  (ROTADAN KOPUK)
   +1285 ms SOL      D/C/E/F 100  59 100 100  komut    0/1000  yon   -222  (ROTADAN KOPUK)
   +1295 ms SOL      D/C/E/F 100   3 100 100  komut    0/1000  yon   -221  (ROTADAN KOPUK)
   +1305 ms SOL      D/C/E/F 100   0 100 100  komut    0/1000  yon   -220  (ROTADAN KOPUK)
   +1316 ms SOL      D/C/E/F 100  22  95 100  komut    0/1000  yon   -218  (ROTADAN KOPUK)
   +1326 ms SOL      D/C/E/F 100  78  36 100  komut    0/1000  yon   -217  (ROTADAN KOPUK)
   +1336 ms SOL      D/C/E/F 100  95   3  75  komut    0/1000  yon   -215  (ROTADAN KOPUK)
   +1347 ms SOL      D/C/E/F 100  92  64  11  komut    0/1000  yon   -213  (ROTADAN KOPUK)
   +1358 ms SOL      D/C/E/F 100  94 100   3  komut    0/1000  yon   -211  (ROTADAN KOPUK)
   +1368 ms SOL      D/C/E/F 100  95 100  55  komut    0/1000  yon   -209  (ROTADAN KOPUK)
   +1378 ms SOL      D/C/E/F 100  95 100 100  komut    0/1000  yon   -207  (ROTADAN KOPUK)
   +1388 ms SOL      D/C/E/F 100  91 100 100  komut    0/1000  yon   -205  (ROTADAN KOPUK)
   +1398 ms SOL      D/C/E/F 100  94 100 100  komut    0/1000  yon   -202  (ROTADAN KOPUK)
   +1408 ms SOL      D/C/E/F 100  97 100 100  komut    0/1000  yon   -200  (ROTADAN KOPUK)
   +1418 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -197  (ROTADAN KOPUK)
   +1428 ms SOL      D/C/E/F 100  98 100 100  komut    0/1000  yon   -195  (ROTADAN KOPUK)
   +1438 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -192  (ROTADAN KOPUK)
   +1449 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -189  (ROTADAN KOPUK)
   +1459 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -187  (ROTADAN KOPUK)
   +1470 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -184  (ROTADAN KOPUK)
   +1480 ms SOL      D/C/E/F 100 100 100  97  komut    0/1000  yon   -181  (ROTADAN KOPUK)
   +1490 ms SOL      D/C/E/F 100 100 100  99  komut    0/1000  yon   -177  (ROTADAN KOPUK)
   +1500 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -174  (ROTADAN KOPUK)
   +1511 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -171  (ROTADAN KOPUK)
   +1521 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -168  (ROTADAN KOPUK)
   +1531 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -165  (ROTADAN KOPUK)
   +1541 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -162  (ROTADAN KOPUK)
   +1551 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -159  (ROTADAN KOPUK)
   +1561 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -155  (ROTADAN KOPUK)
   +1572 ms SOL      D/C/E/F 100 100 100  96  komut    0/1000  yon   -152  (ROTADAN KOPUK)
   +1583 ms SOL      D/C/E/F 100 100 100  95  komut    0/1000  yon   -149  (ROTADAN KOPUK)
   +1593 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -145  (ROTADAN KOPUK)
   +1604 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -142  (ROTADAN KOPUK)
   +1615 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -138  (ROTADAN KOPUK)
   +1625 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -135  (ROTADAN KOPUK)
   +1636 ms SOL      D/C/E/F 100 100 100  98  komut    0/1000  yon   -132  (ROTADAN KOPUK)
   +1647 ms SOL      D/C/E/F 100 100 100  97  komut    0/1000  yon   -128  (ROTADAN KOPUK)
   +1667 ms SOL      D/C/E/F  98  99 100 100  komut    0/1000  yon   -122  (ROTADAN KOPUK)
   +1678 ms SOL      D/C/E/F 100  97 100 100  komut    0/1000  yon   -118  (ROTADAN KOPUK)
   +1688 ms SOL      D/C/E/F 100  95 100 100  komut    0/1000  yon   -115  (ROTADAN KOPUK)
   +1699 ms SOL      D/C/E/F 100  97 100 100  komut    0/1000  yon   -112  (ROTADAN KOPUK)
   +1709 ms SOL      D/C/E/F 100  97 100 100  komut    0/1000  yon   -108  (ROTADAN KOPUK)
   +1719 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -105  (ROTADAN KOPUK)
   +1729 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -102  (ROTADAN KOPUK)
   +1741 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -98  (ROTADAN KOPUK)
   +1752 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -95  (ROTADAN KOPUK)
   +1764 ms SOL      D/C/E/F 100  91 100 100  komut    0/1000  yon    -91  (ROTADAN KOPUK)
   +1775 ms SOL      D/C/E/F 100  93  97 100  komut    0/1000  yon    -87  (ROTADAN KOPUK)
   +1785 ms SOL      D/C/E/F 100  95  99 100  komut    0/1000  yon    -84  (ROTADAN KOPUK)
   +1795 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -80  (ROTADAN KOPUK)
   +1805 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -77  (ROTADAN KOPUK)
   +1815 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -74  (ROTADAN KOPUK)
   +1825 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -71  (ROTADAN KOPUK)
   +1835 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -67  (ROTADAN KOPUK)
   +1846 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -64  (ROTADAN KOPUK)
   +1857 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -61  (ROTADAN KOPUK)
   +1867 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -57  (ROTADAN KOPUK)
   +1877 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -54  (ROTADAN KOPUK)
   +1887 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -51  (ROTADAN KOPUK)
   +1898 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -47  (ROTADAN KOPUK)
   +1908 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -44  (ROTADAN KOPUK)
   +1918 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -41  (ROTADAN KOPUK)
   +1928 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon    -38  (ROTADAN KOPUK)
   +1940 ms SOL      D/C/E/F  93 100 100 100  komut    0/1000  yon    -34  (ROTADAN KOPUK)
   +1950 ms SOL      D/C/E/F  88 100 100 100  komut    0/1000  yon    -31  (ROTADAN KOPUK)
   +1960 ms SOL      D/C/E/F  83  98 100 100  komut    0/1000  yon    -28  (ROTADAN KOPUK)
   +1972 ms SOL      D/C/E/F  83  96 100 100  komut    0/1000  yon    -24 rota    -32 hata   +8  rota  1017 mm
   +1983 ms SOL      D/C/E/F  89  95 100 100  komut    0/1000  yon    -20 rota    -22 hata   +2  rota  1023 mm
   +1994 ms SOL      D/C/E/F  89  90 100 100  komut    0/1000  yon    -16 rota    -15 hata   -1  rota  1028 mm
   +2004 ms SOL      D/C/E/F  93  89 100 100  komut    0/1000  yon    -13 rota    -10 hata   -3  rota  1032 mm
   +2014 ms SOL      D/C/E/F 100  90 100  97  komut    0/1000  yon    -10 rota     -7 hata   -3  rota  1036 mm
   +2024 ms SOL      D/C/E/F  58  96 100  96  komut    0/1000  yon     -7 rota     -4 hata   -3  rota  1041 mm
   +2034 ms SOL      D/C/E/F   0  95 100  93  komut    0/1000  yon     -3 rota     -2 hata   -1  rota  1045 mm
   +2044 ms SOL      D/C/E/F   0  97  98  92  komut    0/1000  yon     -0 rota     -1 hata   +1  rota  1049 mm
   +2054 ms SOL      D/C/E/F  53  98  94  89  komut    0/1000  yon     +3 rota     -0 hata   +3  rota  1053 mm
   +2065 ms SOL      D/C/E/F 100 100  96  91  komut    0/1000  yon     +6 rota     +0 hata   +6  rota  1057 mm
   +2075 ms SOL      D/C/E/F 100  98 100  92  komut    0/1000  yon    +10 rota     +0 hata   +9  rota  1061 mm
   +2081 ms SOL      D/C/E/F 100  39 100  91  komut    0/1000  yon    +12 rota     +1 hata  +11  rota  1063 mm
   +2094 ms SOL_BIT  D/C/E/F 100   0 100  89  komut 1000/   0  yon    +16 rota     -0 hata  +16  rota  1064 mm
   +2105 ms T        D/C/E/F 100  12  93  84  komut 1000/   0  yon    +20 rota     +1 hata  +18  rota  1064 mm
   +2115 ms T        D/C/E/F 100  99  36  83  komut 1000/   0  yon    +22 rota     +1 hata  +21  rota  1064 mm
   +2127 ms T        D/C/E/F 100 100   0  86  komut 1000/   0  yon    +26 rota     +1 hata  +25  rota  1064 mm
   +2137 ms T        D/C/E/F 100 100   7  95  komut 1000/ 280  yon    +28 rota     +1 hata  +27  rota  1064 mm
   +2148 ms T        D/C/E/F 100 100  53  87  komut 1000/ 653  yon    +29 rota     +1 hata  +28  rota  1064 mm
   +2159 ms T        D/C/E/F 100 100  91  79  komut 1000/ 920  yon    +30 rota     +1 hata  +29  rota  1064 mm
   +2171 ms T        D/C/E/F 100 100  96  45  komut 1000/ 887  yon    +31 rota     +1 hata  +30  rota  1067 mm
   +2183 ms T        D/C/E/F 100 100 100   8  komut 1000/ 850  yon    +31 rota     +1 hata  +30  rota  1073 mm
   +2195 ms T        D/C/E/F 100  98 100   1  komut 1000/ 850  yon    +30 rota     +0 hata  +30  rota  1080 mm
   +2206 ms T        D/C/E/F 100  98 100   0  komut 1000/ 871  yon    +30 rota     +0 hata  +29  rota  1084 mm
   +2218 ms T        D/C/E/F 100  97  99   0  komut 1000/ 871  yon    +29 rota     +0 hata  +29  rota  1089 mm
   +2226 ms SAG_BAS  D/C/E/F 100  95  97   0  komut 1000/-1000  yon    +28 rota     -0 hata  +28  rota  1096 mm
   +2237 ms SAG      D/C/E/F  96  86  91   0  komut 1000/-1000  yon    +28 rota     -0 hata  +28  rota  1103 mm
   +2247 ms SAG      D/C/E/F  87  82  90   0  komut 1000/-1000  yon    +27 rota     -0 hata  +28  rota  1107 mm
   +2258 ms SAG      D/C/E/F  87  84  93   0  komut 1000/-1000  yon    +27 rota     -0 hata  +27  rota  1112 mm
   +2270 ms SAG      D/C/E/F  95  87  93  11  komut 1000/   0  yon    +26 rota     -0 hata  +26  rota  1119 mm
   +2280 ms SAG      D/C/E/F 100  88  94  15  komut 1000/   0  yon    +25 rota     -1 hata  +26  rota  1121 mm
   +2290 ms SAG      D/C/E/F  90  85  91  22  komut 1000/   0  yon    +24 rota     -1 hata  +25  rota  1123 mm
   +2300 ms SAG      D/C/E/F  79  74  86  23  komut 1000/   0  yon    +23 rota     -1 hata  +24  rota  1126 mm
   +2310 ms SAG      D/C/E/F  79  69  86  17  komut 1000/   0  yon    +22 rota     -0 hata  +22  rota  1131 mm
   +2320 ms SAG      D/C/E/F  99  76  98  10  komut 1000/   0  yon    +20 rota     -1 hata  +21  rota  1135 mm
   +2330 ms SAG      D/C/E/F 100  87 100   4  komut 1000/   0  yon    +19 rota     -1 hata  +20  rota  1138 mm
   +2341 ms SAG      D/C/E/F  88  86 100   0  komut 1000/   0  yon    +18 rota     -1 hata  +18  rota  1142 mm
   +2351 ms SAG      D/C/E/F  88  91 100   0  komut 1000/   0  yon    +16 rota     -1 hata  +16  rota  1146 mm
   +2361 ms SAG      D/C/E/F 100  96 100   0  komut 1000/   0  yon    +14 rota     -1 hata  +15  rota  1149 mm
   +2371 ms SAG      D/C/E/F 100  94 100   0  komut 1000/   0  yon    +12 rota     -0 hata  +13  rota  1154 mm
   +2381 ms SAG      D/C/E/F  94  91 100   7  komut 1000/   0  yon    +10 rota     -1 hata  +11  rota  1157 mm
   +2391 ms SAG      D/C/E/F  95  99 100  36  komut 1000/   0  yon     +8 rota     -1 hata   +9  rota  1161 mm
   +2401 ms SAG      D/C/E/F  92  98 100  67  komut 1000/   0  yon     +6 rota     -1 hata   +7  rota  1164 mm
   +2411 ms SAG      D/C/E/F  85  96  98  90  komut 1000/   0  yon     +4 rota     -1 hata   +5  rota  1168 mm
   +2421 ms SAG      D/C/E/F  84  95  89  85  komut 1000/   0  yon     +2 rota     -0 hata   +2  rota  1172 mm
   +2432 ms SAG      D/C/E/F  86  93  59  81  komut 1000/   0  yon     -0 rota     -1 hata   +0  rota  1175 mm
   +2443 ms SAG      D/C/E/F  87  90  24  82  komut 1000/   0  yon     -3 rota     -1 hata   -2  rota  1178 mm
   +2444 ms SAG      D/C/E/F  87  90  24  82  komut 1000/   0  yon     -3 rota     -1 hata   -2  rota  1178 mm
   +2454 ms SAG_BIT  D/C/E/F  88  89   0  83  komut    0/1000  yon     -6 rota     -1 hata   -5  rota  1184 mm
   +2467 ms T        D/C/E/F  90  90   0  84  komut    0/1000  yon     -9 rota     -1 hata   -7  rota  1187 mm
   +2477 ms T        D/C/E/F  95  90  14  91  komut    0/1000  yon    -11 rota     -1 hata  -10  rota  1191 mm
   +2487 ms T        D/C/E/F 100  74  60  94  komut    0/1000  yon    -13 rota     -1 hata  -12  rota  1194 mm
   +2499 ms T        D/C/E/F 100  37 100  95  komut  429/1000  yon    -15 rota     -1 hata  -13  rota  1197 mm
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  637 | 21.7 /  7.3 |  5.2 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.93 | SAG | -101 |  529 | 1 R90S (-53) | kose | 100/78/96/18
  1.92 | SOL |  +91 |  433 | 2 L90S (-45) | kose | 18/77/19/92
  2.58 | SAG | -235 |  945 | 3 L60S (-115) | TERS | 93/94/94/22
  3.81 | SOL | +241 |  863 | - | kopukken | 28/94/98/87
  4.80 | SAG |  -34 |  228 | 2 L90S (+124) | TERS | 100/95/97/0
  5.14 | SOL |  +37 |  159 | 3 L60S (-46) | kose | 2/0/100/96
  6.08 | SAG |   -8 |  406 | 4 R60S (-45) | kose | 100/92/20/22

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.93 | Sağ | 18 | 96 | Yay | üst kenar sonu köşesi |
| 2 | 1.92 | Sol | 18 | 77 | Yay | iç basamak |
| 3 | 2.58 | Sağ | 22 | 94 | Yay | çapraz başlangıcı |
| 4 | 3.81 | Sol | 28 | 94 | Yay | Konum belirsiz |
| 5 | 4.80 | Sağ | 0 | 97 | Yay | iç basamak |
| 6 | 5.14 | Sol | 2 | 0 | Keskin | çapraz başlangıcı |
| 7 | 6.08 | Sağ | 22 | 20 | Keskin | çapraz sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 45 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.08 | 0.14 | Sol | 52 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.93 | 0.93 | Sağ | 18 | altı | üst kenar sonu köşesi | 0.93 sn dönüş başladı (okuma 18), 101° / 529 ms, keskin köşe |
| 0.95 | 0.95 | Sağ | 15 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.38 | 1.38 | Sağ | 70 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.41 | 1.41 | Sağ | 55 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.92 | 1.92 | Sol | 18 | altı | iç basamak | 1.92 sn dönüş başladı (okuma 18), 91° / 433 ms, keskin köşe |
| 1.94 | 1.94 | Sol | 10 | altı | iç basamak | Yeni dönüş yok |
| 2.28 | 2.28 | Sol | 21 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.30 | 2.30 | Sol | 62 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.56 | 2.58 | Sağ | 22 | altı | çapraz başlangıcı | 2.58 sn dönüş başladı (okuma 22), 235° / 945 ms, keskin köşe |
| 2.64 | 2.65 | Sağ | 19 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 2.75 | 2.75 | Sol | 67 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 3.13 | 3.13 | Sol | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.45 | 3.45 | Sağ | 16 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.47 | 3.47 | Sağ | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.58 | 3.58 | Sol | 32 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.62 | 3.65 | Sol | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.81 | 3.81 | Sol | 28 | altı | Konum belirsiz | 3.81 sn dönüş başladı (okuma 28), 241° / 863 ms |
| 3.84 | 3.84 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.92 | 3.92 | Sağ | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.95 | 3.95 | Sağ | 55 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 4.60 | 4.60 | Sol | 58 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 4.63 | 4.63 | Sol | 53 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 4.75 | 4.76 | Sağ | 8 | altı | iç basamak sonrası | Yeni dönüş yok |
| 4.85 | 4.90 | Sağ | 10 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 4.97 | 4.98 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 5.11 | 5.11 | Sol | 63 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 5.26 | 5.28 | Sol | 11 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 6.07 | 6.08 | Sağ | 22 | altı | çapraz sonu | 6.08 sn dönüş başladı (okuma 22), 8° / 406 ms, keskin köşe |
| 6.12 | 6.14 | Sağ | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 6.29 | 6.34 | Sol | 16 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 6.29 | 6.35 | Sağ | 8 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 1.1, 2 L90S 2.0, 3 L60S 5.2, 4 R60S 6.2

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test6/2026-12-01-kuzeyking-yarisma-saha-gap-test6_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test6/2026-12-01-kuzeyking-yarisma-saha-gap-test6_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test6/2026-12-01-kuzeyking-yarisma-saha-gap-test6_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test6/2026-12-01-kuzeyking-yarisma-saha-gap-test6_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test6/2026-12-01-kuzeyking-yarisma-saha-gap-test6_olay1.png
