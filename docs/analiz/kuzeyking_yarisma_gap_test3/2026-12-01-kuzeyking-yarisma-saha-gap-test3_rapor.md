# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test3

Kaynak: YOGUN bellek kaydi (586 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 6.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 94, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 10.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1207 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 2, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 2), donuslerde toplam 2.5 sn. Ani teker komut degisimi 27 (4.3/sn).

## Kritik olaylar

### 1. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (2.45 - 6.34 sn)
Yer: rota 1147 mm: onceki eleman 2 L90S (103 mm geride), sonraki 3 L60S (113 mm ileride)
- KOK SEBEP ADAYI: 2.45 sn'de eleman 3 L60S'de robot 58 yerine 236 derece dondu (fazla donme)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -95 derece farkli
- geri girdigi yer: rota 688 mm, eleman 1 R90S'den 32 mm sonra (robot arada 256 mm yol gitti)
- robot SAG dondu (-236 derece, 984 ms); burada beklenen eleman 3 L60S (+58 derece)
- donusu tetikleyen okuma D/C/E/F = 88/82/88/20
- olaydan once cizgi: -51 ms robotun SOLUNDA 10 mm, -40 ms robotun SAGINDA 4 mm, -28 ms robotun SAGINDA 8 mm, -17 ms robotun SAGINDA 14 mm, -5 ms robotun SAGINDA 20 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -106 ms T        D/C/E/F  74  88  65  84  komut 1000/ 993  yon    +12 rota     +1 hata  +11  rota  1072 mm
     -94 ms T        D/C/E/F  73  85  67  82  komut 1000/ 985  yon    +11 rota     +1 hata  +11  rota  1079 mm
     -83 ms T        D/C/E/F  79  89  74  85  komut 1000/ 967  yon    +11 rota     +0 hata  +11  rota  1088 mm
     -71 ms T        D/C/E/F  84  93  84  88  komut 1000/ 958  yon    +11 rota     +0 hata  +11  rota  1094 mm
     -61 ms T        D/C/E/F  87  95  95  91  komut  987/1000  yon    +11 rota     -0 hata  +11  rota  1103 mm
     -51 ms T        D/C/E/F  85  90  96  88  komut  984/1000  yon    +11 rota     -0 hata  +11  rota  1109 mm
     -40 ms T        D/C/E/F  81  85  90  75  komut 1000/ 941  yon    +11 rota     -0 hata  +12  rota  1118 mm
     -28 ms T        D/C/E/F  80  84  85  68  komut 1000/ 932  yon    +12 rota     -0 hata  +12  rota  1125 mm
     -17 ms T        D/C/E/F  81  82  85  55  komut 1000/ 897  yon    +12 rota     -0 hata  +12  rota  1135 mm
      -5 ms T        D/C/E/F  83  82  86  38  komut 1000/ 858  yon    +12 rota     -0 hata  +13  rota  1143 mm
      +0 ms SAG_BAS  D/C/E/F  88  82  88  20  komut 1000/-1000  yon    +13 rota     -0 hata  +13  rota  1147 mm
     +13 ms SAG      D/C/E/F  89  82  91   4  komut 1000/-1000  yon    +13 rota     -0 hata  +13  rota  1155 mm
     +23 ms SAG      D/C/E/F  94  83  96   0  komut 1000/-1000  yon    +13 rota     -0 hata  +13  rota  1161 mm
     +33 ms SAG      D/C/E/F  95  86  95  29  komut 1000/-1000  yon    +13 rota     -0 hata  +13  rota  1168 mm
     +43 ms SAG      D/C/E/F 100  91 100  72  komut 1000/   0  yon    +13 rota     -0 hata  +13  rota  1171 mm
     +53 ms SAG      D/C/E/F 100  90  95  94  komut 1000/   0  yon    +13 rota     -0 hata  +13  rota  1173 mm
     +75 ms SAG      D/C/E/F 100  90  44  90  komut 1000/   0  yon    +13 rota     -0 hata  +13  rota  1175 mm
     +87 ms SAG      D/C/E/F 100  90   3  93  komut 1000/   0  yon    +10 rota     -0 hata  +11  rota  1186 mm
     +97 ms SAG      D/C/E/F 100  65  45  89  komut 1000/   0  yon    +10 rota     -1 hata  +10  rota  1189 mm
    +107 ms SAG      D/C/E/F  99  16  83  83  komut 1000/   0  yon     +9 rota     -0 hata   +9  rota  1194 mm
    +117 ms SAG      D/C/E/F 100   0  94  89  komut 1000/   0  yon     +7 rota     -0 hata   +7  rota  1198 mm
    +127 ms SAG      D/C/E/F  91   2  98  96  komut 1000/   0  yon     +6 rota     -0 hata   +6  rota  1201 mm
    +137 ms SAG      D/C/E/F  22  45  94  91  komut 1000/   0  yon     +5 rota     -0 hata   +5  rota  1205 mm
    +148 ms SAG      D/C/E/F   0  85  93  87  komut 1000/   0  yon     +3 rota     -0 hata   +3  rota  1209 mm
    +158 ms SAG      D/C/E/F  17  93  94  90  komut 1000/   0  yon     +1 rota     -1 hata   +2  rota  1212 mm
    +169 ms SAG      D/C/E/F  82 100  95  95  komut 1000/   0  yon     -1 rota     -0 hata   -0  rota  1217 mm
    +180 ms SAG      D/C/E/F  97  97  94  96  komut 1000/   0  yon     -3 rota     +0 hata   -3  rota  1221 mm
    +191 ms SAG      D/C/E/F  95  94  91  97  komut 1000/   0  yon     -5 rota     -0 hata   -4  rota  1224 mm
    +202 ms SAG      D/C/E/F  94  95  93 100  komut 1000/   0  yon     -7 rota     -0 hata   -7  rota  1228 mm
    +212 ms SAG      D/C/E/F  94  96  96 100  komut 1000/   0  yon     -9 rota     -0 hata   -9  rota  1231 mm
    +223 ms SAG      D/C/E/F  90  93  97 100  komut 1000/   0  yon    -12 rota     -1 hata  -11  rota  1235 mm
    +234 ms SAG      D/C/E/F  92  94 100 100  komut 1000/   0  yon    -14 rota     -0 hata  -14  rota  1240 mm
    +244 ms SAG      D/C/E/F  95  98 100 100  komut 1000/   0  yon    -17 rota     +0 hata  -17  rota  1244 mm
    +254 ms SAG      D/C/E/F  96  98 100 100  komut 1000/   0  yon    -19 rota     -0 hata  -19  rota  1247 mm
    +264 ms SAG      D/C/E/F  97  97 100  98  komut 1000/   0  yon    -22 rota     +1 hata  -22  rota  1251 mm
    +276 ms SAG      D/C/E/F  99  97 100  98  komut 1000/   0  yon    -25 rota     +1 hata  -26  rota  1255 mm
    +286 ms SAG      D/C/E/F  99 100 100 100  komut 1000/   0  yon    -28 rota     -2 hata  -26  rota  1249 mm
    +296 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -30 rota     -5 hata  -25  rota  1240 mm
    +306 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -33  (ROTADAN KOPUK)
    +316 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -36  (ROTADAN KOPUK)
    +327 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -39  (ROTADAN KOPUK)
    +337 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -42  (ROTADAN KOPUK)
    +347 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -44  (ROTADAN KOPUK)
    +357 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -47  (ROTADAN KOPUK)
    +368 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -50  (ROTADAN KOPUK)
    +379 ms SAG      D/C/E/F 100  98 100 100  komut 1000/   0  yon    -53  (ROTADAN KOPUK)
    +389 ms SAG      D/C/E/F 100  98 100 100  komut 1000/   0  yon    -56  (ROTADAN KOPUK)
    +399 ms SAG      D/C/E/F 100  99 100 100  komut 1000/   0  yon    -59  (ROTADAN KOPUK)
    +409 ms SAG      D/C/E/F 100  97 100 100  komut 1000/   0  yon    -62  (ROTADAN KOPUK)
    +419 ms SAG      D/C/E/F 100  98 100 100  komut 1000/   0  yon    -64  (ROTADAN KOPUK)
    +429 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -67  (ROTADAN KOPUK)
    +439 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon    -70  (ROTADAN KOPUK)
    +449 ms SAG      D/C/E/F  99  98 100 100  komut 1000/   0  yon    -73  (ROTADAN KOPUK)
    +460 ms SAG      D/C/E/F  93  93 100 100  komut 1000/   0  yon    -76  (ROTADAN KOPUK)
    +471 ms SAG      D/C/E/F  92  91  99 100  komut 1000/   0  yon    -79  (ROTADAN KOPUK)
    +481 ms SAG      D/C/E/F  91  88  95  96  komut 1000/   0  yon    -82  (ROTADAN KOPUK)
    +491 ms SAG      D/C/E/F  90  84  96  94  komut 1000/   0  yon    -85  (ROTADAN KOPUK)
    +501 ms SAG      D/C/E/F  90  83  98  94  komut 1000/   0  yon    -88  (ROTADAN KOPUK)
    +511 ms SAG      D/C/E/F  90  88  96  92  komut 1000/   0  yon    -90  (ROTADAN KOPUK)
    +521 ms SAG      D/C/E/F  90  87  95  90  komut 1000/   0  yon    -93  (ROTADAN KOPUK)
    +531 ms SAG      D/C/E/F  88  87  93  89  komut 1000/   0  yon    -96  (ROTADAN KOPUK)
    +541 ms SAG      D/C/E/F  87  86  91  86  komut 1000/   0  yon    -99  (ROTADAN KOPUK)
    +552 ms SAG      D/C/E/F  79  84  88  85  komut 1000/   0  yon   -102  (ROTADAN KOPUK)
    +563 ms SAG      D/C/E/F  76  82  88  84  komut 1000/   0  yon   -105  (ROTADAN KOPUK)
    +574 ms SAG      D/C/E/F  73  80  86  83  komut 1000/   0  yon   -108  (ROTADAN KOPUK)
    +584 ms SAG      D/C/E/F  71  75  82  81  komut 1000/   0  yon   -111  (ROTADAN KOPUK)
    +595 ms SAG      D/C/E/F  72  74  79  83  komut 1000/   0  yon   -114  (ROTADAN KOPUK)
    +606 ms SAG      D/C/E/F  72  73  77  84  komut 1000/   0  yon   -117  (ROTADAN KOPUK)
    +616 ms SAG      D/C/E/F  71  72  75  83  komut 1000/   0  yon   -120  (ROTADAN KOPUK)
    +626 ms SAG      D/C/E/F  70  72  75  83  komut 1000/   0  yon   -123  (ROTADAN KOPUK)
    +636 ms SAG      D/C/E/F  71  72  78  87  komut 1000/   0  yon   -126  (ROTADAN KOPUK)
    +647 ms SAG      D/C/E/F  75  75  83  88  komut 1000/   0  yon   -129  (ROTADAN KOPUK)
    +657 ms SAG      D/C/E/F  76  75  85  89  komut 1000/   0  yon   -132  (ROTADAN KOPUK)
    +667 ms SAG      D/C/E/F  77  78  89  88  komut 1000/   0  yon   -134  (ROTADAN KOPUK)
    +679 ms SAG      D/C/E/F  81  84  92  84  komut 1000/   0  yon   -138  (ROTADAN KOPUK)
    +690 ms SAG      D/C/E/F  85  89 100  84  komut 1000/   0  yon   -141  (ROTADAN KOPUK)
    +700 ms SAG      D/C/E/F  84  92  98  82  komut 1000/   0  yon   -144  (ROTADAN KOPUK)
    +711 ms SAG      D/C/E/F  82  94  97  78  komut 1000/   0  yon   -147  (ROTADAN KOPUK)
    +721 ms SAG      D/C/E/F  80  94  95  77  komut 1000/   0  yon   -149  (ROTADAN KOPUK)
    +731 ms SAG      D/C/E/F  78  95  96  79  komut 1000/   0  yon   -152  (ROTADAN KOPUK)
    +742 ms SAG      D/C/E/F  78  98  94  81  komut 1000/   0  yon   -155  (ROTADAN KOPUK)
    +753 ms SAG      D/C/E/F  83 100  93  84  komut 1000/   0  yon   -158  (ROTADAN KOPUK)
    +764 ms SAG      D/C/E/F  89 100  92  88  komut 1000/   0  yon   -161  (ROTADAN KOPUK)
    +775 ms SAG      D/C/E/F  95 100  95  94  komut 1000/   0  yon   -165  (ROTADAN KOPUK)
    +785 ms SAG      D/C/E/F  98 100  95  98  komut 1000/   0  yon   -167  (ROTADAN KOPUK)
    +796 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon   -170  (ROTADAN KOPUK)
    +806 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon   -173  (ROTADAN KOPUK)
    +816 ms SAG      D/C/E/F 100  97 100  97  komut 1000/   0  yon   -176  (ROTADAN KOPUK)
    +828 ms SAG      D/C/E/F 100  97 100  94  komut 1000/   0  yon   -179  (ROTADAN KOPUK)
    +840 ms SAG      D/C/E/F 100  95  98  98  komut 1000/   0  yon   -183  (ROTADAN KOPUK)
    +850 ms SAG      D/C/E/F 100  98 100 100  komut 1000/   0  yon   -186  (ROTADAN KOPUK)
    +861 ms SAG      D/C/E/F 100 100 100 100  komut 1000/   0  yon   -189  (ROTADAN KOPUK)
    +873 ms SAG      D/C/E/F 100  97 100 100  komut 1000/   0  yon   -192  (ROTADAN KOPUK)
    +884 ms SAG      D/C/E/F  96  91 100 100  komut 1000/   0  yon   -195  (ROTADAN KOPUK)
    +894 ms SAG      D/C/E/F  92  89 100 100  komut 1000/   0  yon   -198  (ROTADAN KOPUK)
    +905 ms SAG      D/C/E/F  89  90 100  79  komut 1000/   0  yon   -201  (ROTADAN KOPUK)
    +916 ms SAG      D/C/E/F  87  87 100  13  komut 1000/   0  yon   -204  (ROTADAN KOPUK)
    +927 ms SAG      D/C/E/F  83  85 100   1  komut 1000/   0  yon   -207  (ROTADAN KOPUK)
    +953 ms SAG      D/C/E/F  86  85 100  12  komut 1000/   0  yon   -210  (ROTADAN KOPUK)
    +963 ms SAG      D/C/E/F  80  87  93  98  komut 1000/   0  yon   -217  (ROTADAN KOPUK)
    +972 ms SAG      D/C/E/F  78  87  40 100  komut 1000/   0  yon   -219  (ROTADAN KOPUK)
    +984 ms SAG_BIT  D/C/E/F  78  82   0 100  komut    0/1000  yon   -223  (ROTADAN KOPUK)
    +995 ms T        D/C/E/F  79  78   0 100  komut    0/1000  yon   -226  (ROTADAN KOPUK)
   +1006 ms T        D/C/E/F  79  37  78 100  komut    0/1000  yon   -229  (ROTADAN KOPUK)
   +1016 ms T        D/C/E/F  79   0  93  99  komut    0/1000  yon   -231 rota   -271 hata  +39  rota   661 mm
   +1026 ms T        D/C/E/F  84   0 100  95  komut    0/1000  yon   -233 rota   -270 hata  +37  rota   657 mm
   +1038 ms T        D/C/E/F  29  20 100  92  komut  358/1000  yon   -234 rota   -269 hata  +35  rota   654 mm
   +1050 ms T        D/C/E/F   1  54 100  94  komut  644/1000  yon   -235 rota   -267 hata  +32  rota   650 mm
   +1062 ms T        D/C/E/F   0  81 100  83  komut  834/1000  yon   -235 rota   -264 hata  +29  rota   645 mm
   +1072 ms T        D/C/E/F   0  83  95  81  komut  911/1000  yon   -235 rota   -261 hata  +27  rota   642 mm
   +1084 ms T        D/C/E/F   0  86  97  89  komut  901/1000  yon   -234 rota   -254 hata  +20  rota   635 mm
   +1095 ms T        D/C/E/F   7  86  93  81  komut  982/1000  yon   -232 rota   -246 hata  +14  rota   630 mm
   +1106 ms T        D/C/E/F   9  86  94  83  komut  996/1000  yon   -231 rota   -236 hata   +5  rota   624 mm
   +1117 ms T        D/C/E/F  15  84  89  74  komut 1000/ 973  yon   -230 rota   -236 hata   +6  rota   624 mm
   +1128 ms SOL_BAS  D/C/E/F  20  75  82  68  komut -1000/1000  yon   -229 rota   -225 hata   -3  rota   618 mm
   +1140 ms SOL      D/C/E/F  27  75  79  66  komut    0/1000  yon   -228 rota   -222 hata   -6  rota   616 mm
   +1150 ms SOL      D/C/E/F  39  83  86  68  komut    0/1000  yon   -227 rota   -222 hata   -5  rota   616 mm
   +1161 ms SOL      D/C/E/F  80  94  96  78  komut    0/1000  yon   -226 rota   -222 hata   -4  rota   616 mm
   +1171 ms SOL      D/C/E/F  94  97 100  93  komut    0/1000  yon   -225 rota   -222 hata   -3  rota   616 mm
   +1181 ms SOL      D/C/E/F  92  97 100  98  komut    0/1000  yon   -223 rota   -222 hata   -1  rota   616 mm
   +1191 ms SOL      D/C/E/F  92  97 100 100  komut    0/1000  yon   -222 rota   -222 hata   -0  rota   616 mm
   +1201 ms SOL      D/C/E/F  95  97 100  99  komut    0/1000  yon   -220 rota   -222 hata   +1  rota   616 mm
   +1211 ms SOL      D/C/E/F  94  96 100 100  komut    0/1000  yon   -219 rota   -222 hata   +3  rota   616 mm
   +1222 ms SOL      D/C/E/F  97  98 100 100  komut    0/1000  yon   -216 rota   -222 hata   +5  rota   616 mm
   +1232 ms SOL      D/C/E/F  95  97 100  97  komut    0/1000  yon   -215 rota   -220 hata   +5  rota   615 mm
   +1242 ms SOL      D/C/E/F  83  96  98  91  komut    0/1000  yon   -212 rota   -214 hata   +2  rota   612 mm
   +1252 ms SOL      D/C/E/F  62  97  99  90  komut    0/1000  yon   -210 rota   -208 hata   -3  rota   608 mm
   +1263 ms SOL      D/C/E/F  35 100  99  93  komut    0/1000  yon   -208 rota   -208 hata   +0  rota   608 mm
   +1274 ms SOL      D/C/E/F   0 100 100  90  komut    0/1000  yon   -205 rota   -208 hata   +3  rota   608 mm
   +1284 ms SOL      D/C/E/F   0 100 100  90  komut    0/1000  yon   -202 rota   -202 hata   -1  rota   604 mm
   +1294 ms SOL      D/C/E/F  10 100 100  93  komut    0/1000  yon   -200 rota   -195 hata   -4  rota   600 mm
   +1304 ms SOL      D/C/E/F  46 100 100  95  komut    0/1000  yon   -197 rota   -196 hata   -2  rota   600 mm
   +1315 ms SOL      D/C/E/F  83  98 100  95  komut    0/1000  yon   -194 rota   -195 hata   +1  rota   600 mm
   +1325 ms SOL      D/C/E/F  93  96 100  90  komut    0/1000  yon   -191 rota   -190 hata   -1  rota   595 mm
   +1335 ms SOL      D/C/E/F  93  67 100  89  komut    0/1000  yon   -189 rota   -186 hata   -3  rota   591 mm
   +1345 ms SOL      D/C/E/F  92  24  97  84  komut    0/1000  yon   -186 rota   -184 hata   -2  rota   587 mm
   +1346 ms SOL      D/C/E/F  92  24  97  84  komut    0/1000  yon   -186 rota   -184 hata   -2  rota   587 mm
   +1356 ms SOL_BIT  D/C/E/F  92   0  95  78  komut 1000/ 150  yon   -183 rota   -182 hata   -0  rota   580 mm
   +1366 ms T        D/C/E/F  88   0  91  71  komut 1000/ 150  yon   -180 rota   -181 hata   +1  rota   577 mm
   +1376 ms T        D/C/E/F  87  30  86  28  komut 1000/ 150  yon   -177 rota   -180 hata   +3  rota   573 mm
   +1386 ms T        D/C/E/F  87  76  75   0  komut 1000/ 150  yon   -174 rota   -180 hata   +6  rota   568 mm
   +1396 ms T        D/C/E/F  86  88  36   0  komut 1000/ 150  yon   -172 rota   -179 hata   +7  rota   565 mm
   +1406 ms T        D/C/E/F  89  88   3  16  komut 1000/ 280  yon   -171 rota   -180 hata   +9  rota   561 mm
   +1418 ms T        D/C/E/F  88  88   0  54  komut 1000/ 350  yon   -169 rota   -180 hata  +11  rota   556 mm
   +1430 ms T        D/C/E/F  90  87   0  78  komut 1000/ 553  yon   -169 rota   -180 hata  +12  rota   552 mm
   +1441 ms T        D/C/E/F  93  89   9  86  komut 1000/ 666  yon   -168 rota   -180 hata  +12  rota   545 mm
   +1453 ms T        D/C/E/F  99  86  38  87  komut 1000/ 869  yon   -169 rota   -180 hata  +11  rota   541 mm
   +1466 ms T        D/C/E/F  91  82  63  84  komut  878/1000  yon   -169 rota   -180 hata  +11  rota   534 mm
   +1479 ms T        D/C/E/F  92  79  81  81  komut  849/1000  yon   -170 rota   -180 hata  +10  rota   529 mm
   +1490 ms T        D/C/E/F  91  80  81  89  komut  875/1000  yon   -171 rota   -180 hata   +9  rota   520 mm
   +1503 ms T        D/C/E/F  90  77  82  87  komut  927/1000  yon   -172 rota   -180 hata   +8  rota   514 mm
   +1515 ms T        D/C/E/F  88  78  83  86  komut  965/1000  yon   -173 rota   -180 hata   +8  rota   508 mm
   +1525 ms T        D/C/E/F  91  80  83  91  komut  992/1000  yon   -173 rota   -180 hata   +7  rota   501 mm
   +1536 ms T        D/C/E/F  92  82  81  91  komut 1000/ 994  yon   -173 rota   -180 hata   +7  rota   492 mm
   +1546 ms T        D/C/E/F  93  81  82  92  komut 1000/ 977  yon   -173 rota   -180 hata   +7  rota   485 mm
   +1556 ms T        D/C/E/F  92  83  84  94  komut 1000/ 967  yon   -173 rota   -180 hata   +8  rota   478 mm
   +1569 ms T        D/C/E/F  95  87  87  95  komut 1000/ 965  yon   -172 rota   -180 hata   +8  rota   471 mm
   +1580 ms T        D/C/E/F 100  96  89  97  komut 1000/ 938  yon   -172 rota   -180 hata   +8  rota   466 mm
   +1591 ms T        D/C/E/F 100 100  91  97  komut 1000/ 911  yon   -172 rota   -180 hata   +8  rota   455 mm
   +1601 ms T        D/C/E/F 100  99  93  97  komut 1000/ 942  yon   -172 rota   -180 hata   +8  rota   448 mm
   +1614 ms T        D/C/E/F 100 100  95  95  komut 1000/ 991  yon   -171 rota   -180 hata   +9  rota   441 mm
   +1624 ms T        D/C/E/F 100 100  95  91  komut  997/1000  yon   -171 rota   -180 hata   +9  rota   433 mm
   +1636 ms T        D/C/E/F 100 100  95  91  komut 1000/ 987  yon   -171 rota   -180 hata   +9  rota   424 mm
   +1649 ms T        D/C/E/F 100 100  98  92  komut 1000/ 983  yon   -171 rota   -180 hata   +9  rota   414 mm
   +1659 ms T        D/C/E/F 100 100  98  91  komut 1000/ 979  yon   -171 rota   -180 hata   +9  rota   407 mm
   +1672 ms T        D/C/E/F 100 100  98  91  komut 1000/ 980  yon   -171 rota   -180 hata   +9  rota   395 mm
   +1684 ms T        D/C/E/F 100 100  99  91  komut 1000/ 981  yon   -171 rota   -180 hata   +9  rota   388 mm
   +1695 ms T        D/C/E/F 100  99 100  91  komut 1000/ 981  yon   -171 rota   -180 hata  +10  rota   380 mm
   +1707 ms T        D/C/E/F  99  96 100  89  komut 1000/ 977  yon   -170 rota   -180 hata  +10  rota   369 mm
   +1719 ms T        D/C/E/F  95  93  99  86  komut 1000/ 998  yon   -170 rota   -180 hata  +10  rota   361 mm
   +1729 ms T        D/C/E/F  92  95  97  85  komut 1000/ 975  yon   -170 rota   -180 hata  +10  rota   353 mm
   +1739 ms T        D/C/E/F  94  99  95  83  komut 1000/ 950  yon   -170 rota   -180 hata  +10  rota   346 mm
   +1750 ms T        D/C/E/F  90  98  95  85  komut 1000/ 966  yon   -169 rota   -180 hata  +11  rota   335 mm
   +1761 ms T        D/C/E/F  91  98  95  89  komut 1000/ 964  yon   -169 rota   -180 hata  +11  rota   327 mm
   +1773 ms T        D/C/E/F  96  98  97  92  komut 1000/ 962  yon   -169 rota   -180 hata  +11  rota   320 mm
   +1797 ms T        D/C/E/F  97 100  98  92  komut 1000/ 957  yon   -169 rota   -180 hata  +11  rota   312 mm
   +1807 ms T        D/C/E/F  96  99  95  98  komut 1000/ 962  yon   -168 rota   -180 hata  +12  rota   292 mm
   +1819 ms T        D/C/E/F  98 100  95 100  komut 1000/ 972  yon   -168 rota   -180 hata  +12  rota   285 mm
   +1830 ms T        D/C/E/F  98  95  94 100  komut 1000/ 969  yon   -168 rota   -180 hata  +13  rota   276 mm
   +1840 ms T        D/C/E/F 100  92  96 100  komut 1000/ 971  yon   -167 rota   -180 hata  +13  rota   269 mm
   +1850 ms T        D/C/E/F 100  95  98 100  komut 1000/ 968  yon   -167 rota   -180 hata  +13  rota   257 mm
   +1863 ms T        D/C/E/F 100  99  98 100  komut 1000/ 969  yon   -167 rota   -180 hata  +13  rota   249 mm
   +1874 ms T        D/C/E/F 100  96  95 100  komut 1000/ 973  yon   -167 rota   -180 hata  +13  rota   242 mm
   +1886 ms T        D/C/E/F 100  91  95 100  komut 1000/ 973  yon   -166 rota   -180 hata  +14  rota   230 mm
   +1896 ms T        D/C/E/F 100  93  95 100  komut 1000/ 969  yon   -166 rota   -180 hata  +14  rota   222 mm
   +1909 ms T        D/C/E/F 100  96  96 100  komut 1000/ 979  yon   -166 rota   -180 hata  +14  rota   215 mm
   +1920 ms T        D/C/E/F 100  94  95  94  komut 1000/ 976  yon   -166 rota   -180 hata  +14  rota   208 mm
   +1930 ms T        D/C/E/F 100  93  98  89  komut 1000/ 962  yon   -166 rota   -180 hata  +14  rota   196 mm
   +1941 ms T        D/C/E/F 100  97  98  87  komut 1000/ 958  yon   -165 rota   -180 hata  +15  rota   189 mm
   +1952 ms T        D/C/E/F 100 100  97  89  komut 1000/ 968  yon   -165 rota   -180 hata  +15  rota   182 mm
   +1963 ms T        D/C/E/F 100 100  95  91  komut 1000/ 971  yon   -165 rota   -180 hata  +15  rota   174 mm
   +1974 ms T        D/C/E/F 100 100  94  91  komut 1000/ 937  yon   -165 rota   -180 hata  +15  rota   167 mm
   +1985 ms T        D/C/E/F 100 100  89  91  komut 1000/ 915  yon   -165 rota   -180 hata  +16  rota   155 mm
   +1995 ms T        D/C/E/F 100  98  88  93  komut 1000/ 923  yon   -164 rota   -180 hata  +16  rota   147 mm
   +2008 ms T        D/C/E/F 100  91  88  96  komut 1000/ 978  yon   -164 rota   -180 hata  +16  rota   139 mm
   +2020 ms T        D/C/E/F 100  92  91  96  komut 1000/ 981  yon   -164 rota   -180 hata  +16  rota   128 mm
   +2032 ms T        D/C/E/F 100  96  92 100  komut 1000/ 979  yon   -164 rota   -180 hata  +16  rota   120 mm
   +2044 ms T        D/C/E/F 100  97  90 100  komut 1000/ 942  yon   -163 rota   -180 hata  +17  rota   112 mm
   +2054 ms T        D/C/E/F 100  96  90 100  komut 1000/ 927  yon   -163 rota   -180 hata  +17  rota   104 mm
   +2067 ms T        D/C/E/F  94  95  92 100  komut 1000/ 986  yon   -163 rota   -180 hata  +17  rota    92 mm
   +2079 ms T        D/C/E/F  93  95  93 100  komut 1000/ 986  yon   -163 rota   -180 hata  +17  rota    84 mm
   +2089 ms T        D/C/E/F  93  94  93 100  komut 1000/ 979  yon   -163 rota   -180 hata  +17  rota    75 mm
   +2101 ms T        D/C/E/F  90  94  91  99  komut 1000/ 960  yon   -162 rota   -180 hata  +17  rota    65 mm
   +2113 ms T        D/C/E/F  93  94  91  92  komut 1000/ 963  yon   -162 rota   -180 hata  +17  rota    58 mm
   +2124 ms T        D/C/E/F  96  98  95  88  komut 1000/ 967  yon   -162 rota   -179 hata  +18  rota    49 mm
   +2134 ms T        D/C/E/F  96 100  97  87  komut 1000/ 965  yon   -162 rota   -179 hata  +17  rota    41 mm
   +2145 ms T        D/C/E/F  94  98 100  87  komut 1000/ 964  yon   -161 rota   -179 hata  +17  rota    34 mm
   +2156 ms T        D/C/E/F  98 100 100  87  komut 1000/ 966  yon   -161 rota   -179 hata  +18  rota    24 mm
   +2169 ms T        D/C/E/F 100 100 100  94  komut 1000/ 968  yon   -161 rota   -179 hata  +18  rota    24 mm
   +2179 ms T        D/C/E/F 100 100 100 100  komut 1000/ 974  yon   -161 rota   -179 hata  +18  rota    24 mm
   +2191 ms T        D/C/E/F 100  99 100 100  komut 1000/ 969  yon   -160 rota   -179 hata  +18  rota    24 mm
   +2202 ms T        D/C/E/F 100  99 100 100  komut 1000/ 957  yon   -160 rota   -179 hata  +19  rota    24 mm
   +2214 ms T        D/C/E/F 100  96 100 100  komut 1000/ 963  yon   -160 rota   -179 hata  +19  rota    24 mm
   +2225 ms T        D/C/E/F 100 100 100 100  komut 1000/ 963  yon   -160 rota   -179 hata  +19  rota    24 mm
   +2237 ms T        D/C/E/F 100 100  99 100  komut 1000/ 961  yon   -159 rota   -179 hata  +19  rota    24 mm
   +2249 ms T        D/C/E/F 100  98 100 100  komut 1000/ 969  yon   -159 rota   -179 hata  +20  rota    24 mm
   +2260 ms T        D/C/E/F 100 100 100 100  komut 1000/ 972  yon   -159 rota   -179 hata  +20  rota    24 mm
   +2273 ms T        D/C/E/F 100 100 100 100  komut 1000/ 966  yon   -159 rota   -179 hata  +20  rota    24 mm
   +2283 ms T        D/C/E/F  92  99  99 100  komut 1000/ 967  yon   -158 rota   -179 hata  +20  rota    24 mm
   +2294 ms T        D/C/E/F  89  99  95 100  komut 1000/ 968  yon   -158 rota   -179 hata  +21  rota    24 mm
   +2306 ms T        D/C/E/F  91 100  91 100  komut 1000/ 918  yon   -158 rota   -179 hata  +21  rota    24 mm
   +2316 ms T        D/C/E/F  91 100  91 100  komut 1000/ 935  yon   -158 rota   -179 hata  +21  rota    24 mm
   +2329 ms T        D/C/E/F  92 100  92 100  komut 1000/ 950  yon   -158 rota   -179 hata  +21  rota    24 mm
   +2341 ms T        D/C/E/F  90  97  90 100  komut 1000/ 969  yon   -157 rota   -179 hata  +21  rota    24 mm
   +2352 ms T        D/C/E/F  92  87  86 100  komut 1000/ 979  yon   -157 rota   -179 hata  +21  rota    24 mm
   +2362 ms T        D/C/E/F  97  85  88 100  komut 1000/ 981  yon   -157 rota   -179 hata  +22  rota    24 mm
   +2374 ms T        D/C/E/F  93  85  90 100  komut 1000/ 976  yon   -157 rota   -179 hata  +22  rota    24 mm
   +2387 ms T        D/C/E/F  92  86  94 100  komut  967/1000  yon   -157 rota   -179 hata  +22  rota    24 mm
   +2398 ms T        D/C/E/F  92  88  96 100  komut  984/1000  yon   -157 rota   -179 hata  +22  rota    24 mm
   +2409 ms T        D/C/E/F  93  94  93 100  komut 1000/ 955  yon   -156 rota   -179 hata  +22  rota    24 mm
   +2419 ms T        D/C/E/F  94  93  93 100  komut 1000/ 963  yon   -156 rota   -179 hata  +22  rota    24 mm
   +2430 ms T        D/C/E/F  95  95  93 100  komut 1000/ 961  yon   -156 rota   -179 hata  +23  rota    24 mm
   +2442 ms T        D/C/E/F  95  95  90 100  komut 1000/ 971  yon   -156 rota   -179 hata  +23  rota    24 mm
   +2454 ms T        D/C/E/F  94  91  90 100  komut 1000/ 972  yon   -155 rota   -179 hata  +23  rota    24 mm
   +2464 ms T        D/C/E/F  98  90  88 100  komut 1000/ 968  yon   -155 rota   -179 hata  +23  rota    24 mm
   +2476 ms T        D/C/E/F 100  89  89 100  komut 1000/ 950  yon   -155 rota   -179 hata  +24  rota    24 mm
   +2486 ms T        D/C/E/F 100  88  88 100  komut 1000/ 948  yon   -155 rota   -179 hata  +24  rota    24 mm
   +2496 ms T        D/C/E/F 100  90  87 100  komut 1000/ 954  yon   -154 rota   -179 hata  +24  rota    24 mm
   +2508 ms T        D/C/E/F 100  88  88 100  komut 1000/ 964  yon   -154 rota   -179 hata  +25  rota    24 mm
   +2518 ms T        D/C/E/F 100  95  88 100  komut 1000/ 942  yon   -154 rota   -179 hata  +25  rota    24 mm
   +2529 ms T        D/C/E/F 100  97  89 100  komut 1000/ 921  yon   -154 rota   -179 hata  +25  rota    24 mm
   +2540 ms T        D/C/E/F  94  97  88 100  komut 1000/ 927  yon   -153 rota   -179 hata  +25  rota    24 mm
   +2551 ms T        D/C/E/F  68  99  88 100  komut 1000/ 997  yon   -153 rota   -179 hata  +25  rota    24 mm
   +2560 ms SOL_BAS  D/C/E/F  15 100  88 100  komut -1000/1000  yon   -153 rota   -179 hata  +26  rota    24 mm
   +2570 ms SOL      D/C/E/F   3  98  91 100  komut -1000/1000  yon   -153 rota   -179 hata  +26  rota    24 mm
   +2580 ms SOL      D/C/E/F  22  69  90 100  komut -1000/1000  yon   -153 rota   -179 hata  +26  rota    24 mm
   +2601 ms SOL      D/C/E/F  89   1  10  74  komut    0/1000  yon   -152 rota   -179 hata  +27  rota    12 mm
   +2605 ms SOL_BIT  D/C/E/F  89   1  10  11  komut 1000/1000  yon   -152 rota   -179 hata  +27  rota    10 mm
   +2617 ms T        D/C/E/F  94  88  32   2  komut 1000/ 400  yon   -151 rota   -179 hata  +28  rota     6 mm
   +2628 ms T        D/C/E/F  92  94  90  58  komut 1000/ 714  yon   -150 rota   -179 hata  +29  rota     1 mm
   +2639 ms T        D/C/E/F  96  97 100 100  komut 1000/ 953  yon   -149 rota   -178 hata  +29  rota     0 mm
   +2650 ms T        D/C/E/F 100 100 100 100  komut 1000/ 856  yon   -148  (ROTADAN KOPUK)
   +2662 ms T        D/C/E/F 100 100 100 100  komut 1000/ 851  yon   -146  (ROTADAN KOPUK)
   +2674 ms T        D/C/E/F 100 100 100 100  komut 1000/ 890  yon   -145  (ROTADAN KOPUK)
   +2685 ms T        D/C/E/F 100 100 100 100  komut 1000/ 902  yon   -145  (ROTADAN KOPUK)
   +2696 ms T        D/C/E/F 100 100 100 100  komut 1000/ 956  yon   -144  (ROTADAN KOPUK)
   +2708 ms T        D/C/E/F 100 100 100 100  komut 1000/ 979  yon   -144  (ROTADAN KOPUK)
   +2720 ms T        D/C/E/F 100 100 100 100  komut 1000/ 996  yon   -144  (ROTADAN KOPUK)
   +2730 ms T        D/C/E/F 100 100 100 100  komut  975/1000  yon   -144  (ROTADAN KOPUK)
   +2740 ms T        D/C/E/F 100 100 100 100  komut  981/1000  yon   -144  (ROTADAN KOPUK)
   +2752 ms T        D/C/E/F 100 100 100 100  komut 1000/ 993  yon   -144  (ROTADAN KOPUK)
   +2763 ms T        D/C/E/F 100 100 100 100  komut 1000/ 976  yon   -144  (ROTADAN KOPUK)
   +2775 ms T        D/C/E/F  92  94 100 100  komut 1000/ 995  yon   -144  (ROTADAN KOPUK)
   +2785 ms T        D/C/E/F  79  92 100 100  komut  939/1000  yon   -143  (ROTADAN KOPUK)
   +2795 ms T        D/C/E/F  78  86 100 100  komut  927/1000  yon   -143  (ROTADAN KOPUK)
   +2807 ms T        D/C/E/F  81  87 100 100  komut  956/1000  yon   -143  (ROTADAN KOPUK)
   +2819 ms T        D/C/E/F  71  83 100 100  komut  949/1000  yon   -142  (ROTADAN KOPUK)
   +2830 ms T        D/C/E/F  66  73 100 100  komut  862/1000  yon   -141  (ROTADAN KOPUK)
   +2841 ms T        D/C/E/F  66  65 100 100  komut  836/1000  yon   -141  (ROTADAN KOPUK)
   +2851 ms T        D/C/E/F  63  63 100 100  komut  832/1000  yon   -140  (ROTADAN KOPUK)
   +2862 ms T        D/C/E/F  61  64 100 100  komut  848/1000  yon   -140  (ROTADAN KOPUK)
   +2875 ms T        D/C/E/F  64  67 100 100  komut  880/1000  yon   -139  (ROTADAN KOPUK)
   +2886 ms T        D/C/E/F  68  68 100 100  komut  895/1000  yon   -138  (ROTADAN KOPUK)
   +2896 ms T        D/C/E/F  73  70 100 100  komut  917/1000  yon   -137  (ROTADAN KOPUK)
   +2907 ms T        D/C/E/F  84  72 100 100  komut  992/1000  yon   -137  (ROTADAN KOPUK)
   +2919 ms T        D/C/E/F  96  77 100 100  komut 1000/ 986  yon   -136  (ROTADAN KOPUK)
   +2929 ms T        D/C/E/F 100  89 100 100  komut 1000/ 953  yon   -135  (ROTADAN KOPUK)
   +2940 ms T        D/C/E/F 100  92 100 100  komut 1000/ 952  yon   -135  (ROTADAN KOPUK)
   +2951 ms T        D/C/E/F 100  94 100 100  komut 1000/ 957  yon   -134  (ROTADAN KOPUK)
   +2963 ms T        D/C/E/F 100  98 100 100  komut 1000/ 924  yon   -134  (ROTADAN KOPUK)
   +2973 ms T        D/C/E/F 100 100 100  89  komut 1000/ 902  yon   -133  (ROTADAN KOPUK)
   +2984 ms T        D/C/E/F 100 100 100  79  komut 1000/ 870  yon   -132  (ROTADAN KOPUK)
   +2995 ms T        D/C/E/F 100 100 100  74  komut 1000/ 880  yon   -132  (ROTADAN KOPUK)
   +3007 ms T        D/C/E/F 100 100 100  74  komut 1000/ 896  yon   -131  (ROTADAN KOPUK)
   +3018 ms T        D/C/E/F 100 100 100  77  komut 1000/ 893  yon   -131  (ROTADAN KOPUK)
   +3030 ms T        D/C/E/F 100  97 100  84  komut 1000/ 946  yon   -131  (ROTADAN KOPUK)
   +3040 ms T        D/C/E/F 100  94 100 100  komut 1000/ 981  yon   -130  (ROTADAN KOPUK)
   +3050 ms T        D/C/E/F  96  96 100 100  komut 1000/ 977  yon   -130  (ROTADAN KOPUK)
   +3061 ms T        D/C/E/F  90  93 100 100  komut  971/1000  yon   -130  (ROTADAN KOPUK)
   +3073 ms T        D/C/E/F  86  92 100 100  komut  917/1000  yon   -130  (ROTADAN KOPUK)
   +3084 ms T        D/C/E/F  82  92 100  89  komut  927/1000  yon   -130  (ROTADAN KOPUK)
   +3096 ms SAG_BAS  D/C/E/F  82  94 100  15  komut 1000/-1000  yon   -130  (ROTADAN KOPUK)
   +3106 ms SAG      D/C/E/F  82  97 100   1  komut 1000/-1000  yon   -131  (ROTADAN KOPUK)
   +3116 ms SAG      D/C/E/F  84 100 100   0  komut 1000/-1000  yon   -131  (ROTADAN KOPUK)
   +3127 ms SAG      D/C/E/F  84 100 100   0  komut 1000/-1000  yon   -131  (ROTADAN KOPUK)
   +3137 ms SAG      D/C/E/F  89 100 100   0  komut 1000/   0  yon   -130  (ROTADAN KOPUK)
   +3147 ms SAG      D/C/E/F 100 100  97   0  komut 1000/   0  yon   -131  (ROTADAN KOPUK)
   +3157 ms SAG      D/C/E/F 100 100  56   0  komut 1000/   0  yon   -131  (ROTADAN KOPUK)
   +3168 ms SAG      D/C/E/F 100 100  27   0  komut 1000/   0  yon   -132  (ROTADAN KOPUK)
   +3179 ms SAG      D/C/E/F 100 100  15   0  komut 1000/   0  yon   -133  (ROTADAN KOPUK)
   +3189 ms SAG      D/C/E/F 100  61  38   0  komut 1000/   0  yon   -134  (ROTADAN KOPUK)
   +3199 ms SAG      D/C/E/F 100  25  11   0  komut 1000/   0  yon   -135  (ROTADAN KOPUK)
   +3209 ms SAG      D/C/E/F  84  29   0   0  komut 1000/   0  yon   -136  (ROTADAN KOPUK)
   +3219 ms SAG      D/C/E/F  36  18   0   0  komut 1000/   0  yon   -138  (ROTADAN KOPUK)
   +3230 ms SAG      D/C/E/F  22  19   0   0  komut 1000/   0  yon   -140  (ROTADAN KOPUK)
   +3240 ms SAG      D/C/E/F  20   2   0   0  komut 1000/   0  yon   -141  (ROTADAN KOPUK)
   +3250 ms SAG      D/C/E/F   8   0   0   0  komut 1000/   0  yon   -143  (ROTADAN KOPUK)
   +3260 ms SAG      D/C/E/F   4   0   0   0  komut 1000/   0  yon   -145  (ROTADAN KOPUK)
   +3271 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -147  (ROTADAN KOPUK)
   +3281 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -150  (ROTADAN KOPUK)
   +3291 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -152  (ROTADAN KOPUK)
   +3301 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -154  (ROTADAN KOPUK)
   +3311 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -156  (ROTADAN KOPUK)
   +3321 ms SAG      D/C/E/F   0   1   0   0  komut 1000/   0  yon   -159  (ROTADAN KOPUK)
   +3331 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -161  (ROTADAN KOPUK)
   +3341 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -164  (ROTADAN KOPUK)
   +3351 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -166  (ROTADAN KOPUK)
   +3361 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -169  (ROTADAN KOPUK)
   +3372 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -171  (ROTADAN KOPUK)
   +3382 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -174  (ROTADAN KOPUK)
   +3392 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -177  (ROTADAN KOPUK)
   +3414 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -179  (ROTADAN KOPUK)
   +3425 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -186  (ROTADAN KOPUK)
   +3430 ms SAG      D/C/E/F   0   0   0   0  komut 1000/   0  yon   -187  (ROTADAN KOPUK)
   +3435 ms SAG_BIT  D/C/E/F   0   0   0   0  komut 1000/1000  yon   -189  (ROTADAN KOPUK)
   +3445 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -192  (ROTADAN KOPUK)
   +3455 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -195  (ROTADAN KOPUK)
   +3465 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -197  (ROTADAN KOPUK)
   +3475 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -199  (ROTADAN KOPUK)
   +3485 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -201  (ROTADAN KOPUK)
   +3495 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -203  (ROTADAN KOPUK)
   +3505 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -204  (ROTADAN KOPUK)
   +3517 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -205  (ROTADAN KOPUK)
   +3527 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -206  (ROTADAN KOPUK)
   +3537 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -206  (ROTADAN KOPUK)
   +3548 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -206  (ROTADAN KOPUK)
   +3558 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -207  (ROTADAN KOPUK)
   +3568 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -208  (ROTADAN KOPUK)
   +3578 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -210  (ROTADAN KOPUK)
   +3588 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -213  (ROTADAN KOPUK)
   +3598 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -215  (ROTADAN KOPUK)
   +3608 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -217  (ROTADAN KOPUK)
   +3618 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -218  (ROTADAN KOPUK)
   +3630 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -217  (ROTADAN KOPUK)
   +3640 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -216  (ROTADAN KOPUK)
   +3650 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -216  (ROTADAN KOPUK)
   +3660 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -215  (ROTADAN KOPUK)
   +3670 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -214  (ROTADAN KOPUK)
   +3682 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -214  (ROTADAN KOPUK)
   +3692 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -213  (ROTADAN KOPUK)
   +3702 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -213  (ROTADAN KOPUK)
   +3712 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -213  (ROTADAN KOPUK)
   +3722 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -212  (ROTADAN KOPUK)
   +3732 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -212  (ROTADAN KOPUK)
   +3743 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -211  (ROTADAN KOPUK)
   +3753 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -210  (ROTADAN KOPUK)
   +3764 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon   -209  (ROTADAN KOPUK)
   +3775 ms K        D/C/E/F   7   1   0   0  komut 1000/1000  yon   -207  (ROTADAN KOPUK)
   +3785 ms K        D/C/E/F   9   2   0   0  komut 1000/1000  yon   -204  (ROTADAN KOPUK)
   +3795 ms K        D/C/E/F   7   0   0   0  komut 1000/1000  yon   -202  (ROTADAN KOPUK)
   +3805 ms K        D/C/E/F   8   0   0   0  komut 1000/1000  yon   -199  (ROTADAN KOPUK)
   +3815 ms K        D/C/E/F  13   0   0   0  komut 1000/1000  yon   -197  (ROTADAN KOPUK)
   +3825 ms K        D/C/E/F   1   0   0   0  komut 1000/1000  yon   -194  (ROTADAN KOPUK)
   +3835 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -191  (ROTADAN KOPUK)
   +3845 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -188  (ROTADAN KOPUK)
   +3855 ms K        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -185  (ROTADAN KOPUK)
   +3867 ms T        D/C/E/F   0   0   0   0  komut 1000/ 433  yon   -181  (ROTADAN KOPUK)
   +3878 ms T        D/C/E/F   0   0   0   0  komut 1000/ 500  yon   -176  (ROTADAN KOPUK)
   +3889 ms T        D/C/E/F   0   0   0   0  komut 1000/ 538  yon   -173  (ROTADAN KOPUK)
   +3897 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   -170  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  650 | 27.4 /  8.0 |  5.2 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.80 | SAG | -105 |  535 | 1 R90S (-56) | kose | 91/92/44/0
  1.79 | SOL |  +86 |  405 | 2 L90S (-21) | kose | 20/67/0/91
  2.45 | SAG | -236 |  984 | 3 L60S (-113) | TERS | 88/82/88/20
  3.57 | SOL |  +46 |  228 | 1 R90S (+34) | TERS | 20/75/82/68
  5.01 | SOL |   +1 |   45 | 34 R90S (+132) | ters_kipirti | 15/100/88/100
  5.54 | SAG |  -59 |  339 | - | kopukken | 82/94/100/15

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.80 | Sağ | 0 | 44 | Keskin | üst kenar sonu köşesi |
| 2 | 1.79 | Sol | 20 | 67 | Yay | iç basamak |
| 3 | 2.45 | Sağ | 20 | 88 | Yay | çapraz başlangıcı |
| 4 | 3.57 | Sol | 20 | 75 | Yay | üst kenar sonu köşesi |
| 5 | 5.01 | Sol | 15 | 100 | Yay | sol üst köşe (bitişten önce) |
| 6 | 5.54 | Sağ | 15 | 100 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.09 | 0.11 | Sol | 72 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.80 | 0.80 | Sağ | 34 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.82 | 0.82 | Sağ | 58 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.25 | 1.26 | Sağ | 22 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.30 | 1.30 | Sağ | 50 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.79 | 1.79 | Sol | 20 | altı | iç basamak | 1.79 sn dönüş başladı (okuma 20), 86° / 405 ms, keskin köşe |
| 1.81 | 1.82 | Sol | 9 | altı | iç basamak | Yeni dönüş yok |
| 2.12 | 2.12 | Sol | 53 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.15 | 2.15 | Sol | 24 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.34 | 2.35 | Sol | 73 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 2.42 | 2.45 | Sağ | 20 | altı | çapraz başlangıcı | 2.45 sn dönüş başladı (okuma 20), 236° / 984 ms, keskin köşe |
| 2.48 | 2.49 | Sağ | 29 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 2.58 | 2.58 | Sol | 22 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 2.60 | 2.60 | Sol | 17 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 3.02 | 3.08 | Sol | 70 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.36 | 3.36 | Sağ | 13 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.40 | 3.40 | Sağ | 12 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.48 | 3.48 | Sol | 29 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 3.55 | 3.60 | Sol | 9 | altı | üst kenar sonu köşesi | 3.57 sn dönüş başladı (okuma 20), 46° / 228 ms, keskin köşe |
| 3.56 | 3.60 | Sağ | 66 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 3.70 | 3.71 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 3.74 | 3.75 | Sol | 10 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 3.81 | 3.82 | Sağ | 28 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 3.85 | 3.86 | Sağ | 16 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 5.00 | 5.01 | Sol | 15 | altı | sol üst köşe (bitişten önce) | 5.01 sn dönüş başladı (okuma 15), 1° / 45 ms, keskin köşe |
| 5.03 | 5.03 | Sol | 22 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 5.05 | 5.05 | Sağ | 11 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 5.07 | 5.07 | Sağ | 58 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 5.26 | 5.34 | Sol | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.44 | 5.45 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.54 | 5.54 | Sağ | 15 | altı | Konum belirsiz | 5.54 sn dönüş başladı (okuma 15), 59° / 339 ms |
| 5.67 | 5.70 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 6.23 | 6.23 | Sol | 9 | altı | Konum belirsiz | Kavşak |
| 6.25 | 6.26 | Sol | 8 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.9, 2 L90S 1.8

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test3/2026-12-01-kuzeyking-yarisma-saha-gap-test3_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test3/2026-12-01-kuzeyking-yarisma-saha-gap-test3_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test3/2026-12-01-kuzeyking-yarisma-saha-gap-test3_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test3/2026-12-01-kuzeyking-yarisma-saha-gap-test3_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test3/2026-12-01-kuzeyking-yarisma-saha-gap-test3_olay1.png
