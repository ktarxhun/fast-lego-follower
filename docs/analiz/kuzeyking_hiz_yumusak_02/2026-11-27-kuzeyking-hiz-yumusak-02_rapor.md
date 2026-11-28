# Kosu analizi: 2026-11-27-kuzeyking-hiz-yumusak-02

Kaynak: YOGUN bellek kaydi (822 ornek, eksik parca 21). Yon: saat yonu tersi (CCW). Sure 10.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 92, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 5390 / 14096 mm ilerledi).
Son durum: DUR. Donus 12 (kose 8, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 2), donuslerde toplam 3.7 sn. Ani teker komut degisimi 55 (5.3/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (6.83 - 10.48 sn)
Yer: rota 4068 mm: onceki eleman 4 L60S (436 mm geride), sonraki 2 R90S (240 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -90 derece farkli
- geri girdigi yer: rota 5472 mm, eleman 34 L90S'den 12 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 16 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SOL dondu (+40 derece, 226 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 17/94/95/92
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -104 ms SAG      D/C/E/F  96  91  96  98  komut 1000/   0  yon   +138 rota   +142 hata   -4  rota  4043 mm
     -94 ms SAG      D/C/E/F 100  91  96  98  komut 1000/   0  yon   +136 rota   +139 hata   -3  rota  4047 mm
     -84 ms SAG      D/C/E/F  98  88  92  95  komut 1000/   0  yon   +134 rota   +136 hata   -2  rota  4050 mm
     -73 ms SAG      D/C/E/F  95  88  95 100  komut 1000/   0  yon   +132 rota   +131 hata   +1  rota  4055 mm
     -62 ms SAG      D/C/E/F 100  88  92  93  komut 1000/   0  yon   +130 rota   +129 hata   +1  rota  4056 mm
     -52 ms SAG      D/C/E/F  93  87  93  99  komut 1000/   0  yon   +128 rota   +130 hata   -2  rota  4056 mm
     -42 ms SAG      D/C/E/F 100  88  88  97  komut 1000/   0  yon   +125 rota   +126 hata   -1  rota  4059 mm
     -32 ms SAG      D/C/E/F  99  87  92  92  komut 1000/   0  yon   +123 rota   +121 hata   +2  rota  4063 mm
     -21 ms SAG      D/C/E/F  97  88  87  93  komut 1000/   0  yon   +120 rota   +121 hata   -1  rota  4064 mm
     -10 ms SAG      D/C/E/F  95  86  90  99  komut 1000/   0  yon   +117 rota   +120 hata   -3  rota  4064 mm
      +0 ms SAG      D/C/E/F  97  85  90  89  komut 1000/   0  yon   +114 rota   +116 hata   -1  rota  4068 mm
     +12 ms SAG      D/C/E/F  95  83  87  53  komut 1000/   0  yon   +111 rota   +110 hata   +2  rota  4073 mm
     +23 ms SAG      D/C/E/F  94  85  90  20  komut 1000/   0  yon   +108 rota   +105 hata   +3  rota  4077 mm
     +33 ms SAG      D/C/E/F  97  83  89   0  komut 1000/   0  yon   +106 rota   +103 hata   +3  rota  4080 mm
     +43 ms SAG      D/C/E/F  91  84  88   0  komut 1000/   0  yon   +103 rota   +103 hata   -0  rota  4080 mm
     +53 ms SAG      D/C/E/F  95  84  91  29  komut 1000/   0  yon   +101 rota   +103 hata   -2  rota  4080 mm
     +64 ms SAG      D/C/E/F  95  83  89  68  komut 1000/   0  yon    +98 rota   +103 hata   -5  rota  4080 mm
     +75 ms SAG      D/C/E/F  94  88  86  95  komut 1000/   0  yon    +95 rota   +103 hata   -8  rota  4080 mm
     +88 ms SAG      D/C/E/F  91  87  67  98  komut 1000/   0  yon    +91 rota   +103 hata  -11  rota  4080 mm
     +97 ms SAG      D/C/E/F  96  88  19  99  komut 1000/   0  yon    +89 rota   +103 hata  -14  rota  4080 mm
    +109 ms SAG_BIT  D/C/E/F  94  87   0  92  komut  250/1000  yon    +85 rota   +103 hata  -17  rota  4080 mm
    +119 ms T        D/C/E/F  90  88   7 100  komut  250/1000  yon    +82 rota   +103 hata  -20  rota  4080 mm
    +129 ms T        D/C/E/F  93  80  58  94  komut  250/1000  yon    +80 rota   +103 hata  -23  rota  4080 mm
    +141 ms T        D/C/E/F  90  35  92  93  komut  450/1000  yon    +77 rota   +102 hata  -25  rota  4080 mm
    +154 ms T        D/C/E/F  95   0  92  93  komut  400/1000  yon    +75 rota   +103 hata  -28  rota  4080 mm
    +166 ms T        D/C/E/F  96   0  94  94  komut  456/1000  yon    +74 rota   +102 hata  -29  rota  4080 mm
    +236 ms T        D/C/E/F 100  92  98  90  komut 1000/ 951  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +247 ms T        D/C/E/F  91  92  96  93  komut 1000/ 988  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +259 ms T        D/C/E/F  88  90  93  89  komut 1000/ 987  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +290 ms T        D/C/E/F  88  92  93  86  komut 1000/ 998  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +302 ms T        D/C/E/F  65  96  99  96  komut  796/1000  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +313 ms T        D/C/E/F  45  96 100  92  komut  556/1000  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +324 ms SOL_BAS  D/C/E/F  12  95 100  98  komut -650/1000  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +334 ms SOL      D/C/E/F   1  95  97  95  komut -650/1000  yon    +74 rota   +103 hata  -29  rota  4080 mm
    +344 ms SOL      D/C/E/F   0  90  98  91  komut -650/1000  yon    +74 rota   +103 hata  -28  rota  4080 mm
    +354 ms SOL      D/C/E/F   0  89  95  93  komut -650/1000  yon    +75 rota   +103 hata  -28  rota  4080 mm
    +364 ms SOL      D/C/E/F   0  89  95  95  komut -650/1000  yon    +75 rota   +103 hata  -28  rota  4080 mm
    +374 ms SOL      D/C/E/F   0  86  93  92  komut -650/1000  yon    +76 rota   +103 hata  -27  rota  4080 mm
    +384 ms SOL      D/C/E/F   0  88  93  98  komut    0/1000  yon    +77 rota   +103 hata  -26  rota  4080 mm
    +395 ms SOL      D/C/E/F   0  89  94  95  komut    0/1000  yon    +78 rota   +103 hata  -24  rota  4080 mm
    +405 ms SOL      D/C/E/F   0  86  91  93  komut    0/1000  yon    +80 rota   +103 hata  -23  rota  4080 mm
    +415 ms SOL      D/C/E/F   0  85  92  95  komut    0/1000  yon    +82 rota   +103 hata  -21  rota  4080 mm
    +425 ms SOL      D/C/E/F   9  85  88  96  komut    0/1000  yon    +84 rota   +103 hata  -19  rota  4080 mm
    +435 ms SOL      D/C/E/F  32  90  91  94  komut    0/1000  yon    +85 rota   +103 hata  -18  rota  4080 mm
    +446 ms SOL      D/C/E/F  66  86  90  96  komut    0/1000  yon    +88 rota   +103 hata  -15  rota  4080 mm
    +456 ms SOL      D/C/E/F  90  83  88  94  komut    0/1000  yon    +90 rota   +103 hata  -13  rota  4080 mm
    +466 ms SOL      D/C/E/F 100  83  87  92  komut    0/1000  yon    +92 rota   +103 hata  -11  rota  4080 mm
    +476 ms SOL      D/C/E/F  96  82  89  93  komut    0/1000  yon    +95 rota   +103 hata   -8  rota  4080 mm
    +488 ms SOL      D/C/E/F  93  51  85  81  komut    0/1000  yon    +97 rota   +103 hata   -5  rota  4080 mm
    +493 ms SOL      D/C/E/F  93  16  85  40  komut    0/1000  yon    +99 rota   +103 hata   -4  rota  4080 mm
    +503 ms SOL_BIT  D/C/E/F 100   0  86   5  komut 1000/   0  yon   +101 rota   +103 hata   -2  rota  4080 mm
    +513 ms T        D/C/E/F  91   0  77   0  komut 1000/   0  yon   +104 rota   +103 hata   +1  rota  4080 mm
    +526 ms T        D/C/E/F 100  31  32  19  komut 1000/   0  yon   +106 rota   +104 hata   +2  rota  4080 mm
    +536 ms T        D/C/E/F  99  71   9  48  komut 1000/ 239  yon   +108 rota   +103 hata   +5  rota  4080 mm
    +547 ms T        D/C/E/F  93  86   0  89  komut 1000/ 448  yon   +110 rota   +103 hata   +6  rota  4080 mm
    +559 ms T        D/C/E/F  94  86   0  92  komut 1000/ 594  yon   +110 rota   +103 hata   +7  rota  4080 mm
    +630 ms T        D/C/E/F  95  63  85  86  komut  850/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +642 ms T        D/C/E/F  85  57  83  84  komut  833/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +654 ms T        D/C/E/F  93  61  87  85  komut  872/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +666 ms T        D/C/E/F  94  80  95  95  komut  961/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +677 ms T        D/C/E/F  95  96  94  89  komut 1000/ 949  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +690 ms T        D/C/E/F 100  99  97  94  komut 1000/ 972  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +701 ms T        D/C/E/F  97  97  97  92  komut  999/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +713 ms T        D/C/E/F  96  96  95  89  komut  995/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +724 ms T        D/C/E/F  97  98 100  95  komut  997/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +736 ms T        D/C/E/F  96  99 100  90  komut  993/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +746 ms T        D/C/E/F  97  99 100  93  komut  989/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +756 ms T        D/C/E/F 100  97  99  90  komut  989/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +766 ms T        D/C/E/F  97  96  99  91  komut 1000/ 990  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +778 ms T        D/C/E/F  96  96  98  92  komut 1000/ 996  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +790 ms T        D/C/E/F  97  97 100  92  komut  999/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +860 ms T        D/C/E/F  96  90  96  91  komut  982/1000  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +871 ms T        D/C/E/F  96  88  93  91  komut 1000/ 978  yon   +106 rota   +103 hata   +3  rota  4080 mm
    +884 ms T        D/C/E/F  96  88  94  92  komut  973/1000  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +894 ms T        D/C/E/F  98  88  91  92  komut 1000/ 984  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +907 ms T        D/C/E/F  95  88  91  94  komut 1000/ 995  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +919 ms T        D/C/E/F  98  88  88  95  komut  999/1000  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +929 ms T        D/C/E/F  99  89  88  94  komut  999/1000  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +942 ms T        D/C/E/F  97  88  87  95  komut  996/1000  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +954 ms T        D/C/E/F  97  89  87  95  komut  994/1000  yon   +107 rota   +103 hata   +3  rota  4080 mm
    +966 ms T        D/C/E/F  98  89  87  96  komut  992/1000  yon   +107 rota    +99 hata   +8  rota  4086 mm
   +1033 ms T        D/C/E/F  98  86  85  93  komut 1000/ 998  yon   +106 rota    +92 hata  +14  rota  4140 mm
   +1044 ms T        D/C/E/F  98  88  86  92  komut 1000/ 991  yon   +106 rota    +92 hata  +14  rota  4150 mm
   +1057 ms T        D/C/E/F  97  88  84  91  komut 1000/ 997  yon   +106 rota    +92 hata  +14  rota  4160 mm
   +1069 ms T        D/C/E/F  95  89  85  90  komut 1000/ 991  yon   +106 rota    +92 hata  +14  rota  4172 mm
   +1081 ms T        D/C/E/F  95  89  86  91  komut 1000/ 999  yon   +106 rota    +92 hata  +14  rota  4180 mm
   +1092 ms T        D/C/E/F  96  91  87  88  komut  998/1000  yon   +107 rota    +92 hata  +14  rota  4190 mm
   +1102 ms T        D/C/E/F  97  91  88  90  komut  996/1000  yon   +106 rota    +92 hata  +14  rota  4199 mm
   +1114 ms T        D/C/E/F  95  92  91  90  komut 1000/ 998  yon   +106 rota    +92 hata  +14  rota  4207 mm
   +1125 ms T        D/C/E/F  96  92  91  54  komut 1000/ 663  yon   +106 rota    +92 hata  +14  rota  4217 mm
   +1138 ms SAG_BAS  D/C/E/F  96  94  92  18  komut 1000/-650  yon   +106 rota    +92 hata  +14  rota  4228 mm
   +1148 ms SAG      D/C/E/F  93  94  94   0  komut 1000/-650  yon   +106 rota    +92 hata  +14  rota  4235 mm
   +1170 ms SAG      D/C/E/F  95  94  91   5  komut 1000/-650  yon   +106 rota    +93 hata  +14  rota  4241 mm
   +1182 ms SAG      D/C/E/F 100  96  94  80  komut 1000/-650  yon   +106 rota    +93 hata  +13  rota  4256 mm
   +1192 ms SAG      D/C/E/F  93  95  93  88  komut 1000/   0  yon   +105 rota    +93 hata  +12  rota  4260 mm
   +1203 ms SAG      D/C/E/F  96  95  75  91  komut 1000/   0  yon   +104 rota    +93 hata  +11  rota  4265 mm
   +1213 ms SAG      D/C/E/F 100 100  32  95  komut 1000/   0  yon   +103 rota    +94 hata   +9  rota  4269 mm
   +1223 ms SAG      D/C/E/F  96  97   0  96  komut 1000/   0  yon   +102 rota    +93 hata   +9  rota  4271 mm
   +1233 ms SAG      D/C/E/F  93  96   7  97  komut 1000/   0  yon   +101 rota    +94 hata   +7  rota  4279 mm
   +1243 ms SAG      D/C/E/F  94  87  56  96  komut 1000/   0  yon    +99 rota    +94 hata   +5  rota  4284 mm
   +1254 ms SAG      D/C/E/F 100  37  93  93  komut 1000/   0  yon    +98 rota    +94 hata   +4  rota  4287 mm
   +1264 ms SAG      D/C/E/F  97   1  94  92  komut 1000/   0  yon    +96 rota    +93 hata   +3  rota  4291 mm
   +1274 ms SAG      D/C/E/F  88  24  96  89  komut 1000/   0  yon    +95 rota    +93 hata   +1  rota  4296 mm
   +1285 ms SAG      D/C/E/F  60  92  97  96  komut 1000/   0  yon    +93 rota    +93 hata   +0  rota  4300 mm
   +1295 ms SAG      D/C/E/F  19  93  97  90  komut 1000/   0  yon    +91 rota    +92 hata   -1  rota  4304 mm
   +1306 ms SAG      D/C/E/F  85  94 100  97  komut 1000/   0  yon    +89 rota    +90 hata   -1  rota  4308 mm
   +1366 ms SAG      D/C/E/F  98  91  95 100  komut 1000/   0  yon    +75 rota    +77 hata   -1  rota  4325 mm
   +1377 ms SAG      D/C/E/F 100  91  94  92  komut 1000/   0  yon    +73 rota    +72 hata   +0  rota  4328 mm
   +1389 ms SAG      D/C/E/F  97  87  93  93  komut 1000/   0  yon    +70 rota    +73 hata   -3  rota  4328 mm
   +1400 ms SAG      D/C/E/F  96  86  93  99  komut 1000/   0  yon    +67 rota    +65 hata   +2  rota  4333 mm
   +1410 ms SAG      D/C/E/F 100  88  88  93  komut 1000/   0  yon    +64 rota    +59 hata   +5  rota  4336 mm
   +1422 ms SAG      D/C/E/F  91  84  89  93  komut 1000/   0  yon    +61 rota    +59 hata   +2  rota  4336 mm
   +1432 ms SAG      D/C/E/F 100  85  88 100  komut 1000/   0  yon    +59 rota    +59 hata   -0  rota  4336 mm
   +1444 ms SAG      D/C/E/F  96  83  85  97  komut 1000/   0  yon    +55 rota    +59 hata   -4  rota  4336 mm
   +1454 ms SAG      D/C/E/F  96  84  87  94  komut 1000/   0  yon    +53 rota    +54 hata   -1  rota  4339 mm
   +1466 ms SAG      D/C/E/F  96  83  88  90  komut 1000/   0  yon    +50 rota    +47 hata   +3  rota  4343 mm
   +1476 ms SAG      D/C/E/F  95  83  89  99  komut 1000/   0  yon    +47 rota    +44 hata   +3  rota  4344 mm
   +1489 ms SAG      D/C/E/F  95  84  87  94  komut 1000/   0  yon    +44 rota    +45 hata   -1  rota  4344 mm
   +1499 ms SAG      D/C/E/F  93  84  88  94  komut 1000/   0  yon    +41 rota    +45 hata   -4  rota  4344 mm
   +1510 ms SAG      D/C/E/F  96  84  87  90  komut 1000/   0  yon    +38 rota    +45 hata   -7  rota  4344 mm
   +1522 ms SAG      D/C/E/F  96  85  87  73  komut 1000/   0  yon    +34 rota    +37 hata   -3  rota  4348 mm
   +1584 ms SAG      D/C/E/F  97  91  42  90  komut 1000/1000  yon    +17 rota     +8 hata   +9  rota  4370 mm
   +1585 ms SAG      D/C/E/F  97  91  42  90  komut 1000/1000  yon    +17 rota     +8 hata   +9  rota  4370 mm
   +1597 ms SAG_BIT  D/C/E/F  98  92   0  91  komut 1000/ 866  yon    +15 rota     +4 hata  +10  rota  4378 mm
   +1607 ms T        D/C/E/F  95  93   4  92  komut 1000/ 759  yon    +13 rota     +3 hata  +10  rota  4385 mm
   +1619 ms T        D/C/E/F  95  34  90  92  komut  474/1000  yon    +11 rota     +2 hata   +9  rota  4394 mm
   +1631 ms T        D/C/E/F 100   0  92  91  komut  400/1000  yon    +10 rota     +2 hata   +8  rota  4402 mm
   +1643 ms T        D/C/E/F  91  18  93  92  komut  511/1000  yon     +9 rota     +2 hata   +7  rota  4410 mm
   +1655 ms T        D/C/E/F  68  69  94  92  komut  858/1000  yon     +9 rota     +2 hata   +7  rota  4417 mm
   +1660 ms SOL_BAS  D/C/E/F  17  94  95  92  komut -650/1000  yon     +9 rota     +2 hata   +7  rota  4420 mm
   +1670 ms SOL      D/C/E/F   0  94  94  90  komut -650/1000  yon     +8 rota     +2 hata   +6  rota  4456 mm
   +1680 ms SOL      D/C/E/F  10  97  95  92  komut -650/1000  yon     +8 rota     +3 hata   +6  rota  4552 mm
   +1692 ms SOL      D/C/E/F  44  97  97  94  komut -650/1000  yon     +9 rota     +2 hata   +7  rota  4671 mm
   +1702 ms SOL      D/C/E/F  77 100  98  93  komut -650/1000  yon    +10 rota     +2 hata   +7  rota  4691 mm
   +1712 ms SOL      D/C/E/F  91  98  97  93  komut -650/1000  yon    +11 rota     +3 hata   +8  rota  4694 mm
   +1722 ms SOL      D/C/E/F  97  97  97  96  komut    0/1000  yon    +12 rota     +4 hata   +8  rota  4698 mm
   +1732 ms SOL      D/C/E/F  95 100 100  94  komut    0/1000  yon    +14 rota     +6 hata   +8  rota  4701 mm
   +1742 ms SOL      D/C/E/F 100  99  98  93  komut    0/1000  yon    +16 rota     +8 hata   +8  rota  4705 mm
   +1752 ms SOL      D/C/E/F  96  99  98  93  komut    0/1000  yon    +17 rota    +11 hata   +7  rota  4709 mm
   +1763 ms SOL      D/C/E/F  84 100 100  95  komut    0/1000  yon    +20 rota    +15 hata   +4  rota  4714 mm
   +1773 ms SOL      D/C/E/F  72  95  98  93  komut    0/1000  yon    +22 rota    +20 hata   +2  rota  4718 mm
   +1784 ms SOL      D/C/E/F  51  97 100  93  komut    0/1000  yon    +24 rota    +23 hata   +1  rota  4720 mm
   +1795 ms SOL      D/C/E/F  24  91  98  92  komut    0/1000  yon    +27 rota    +23 hata   +3  rota  4720 mm
   +1806 ms SOL      D/C/E/F   2  90  97  94  komut    0/1000  yon    +29 rota    +29 hata   -0  rota  4724 mm
   +1817 ms SOL      D/C/E/F   0  92  98  90  komut    0/1000  yon    +32 rota    +37 hata   -5  rota  4728 mm
   +1827 ms SOL      D/C/E/F   8  88  96  95  komut    0/1000  yon    +34 rota    +37 hata   -2  rota  4728 mm
   +1837 ms SOL      D/C/E/F  38  88  95  93  komut    0/1000  yon    +37 rota    +37 hata   -0  rota  4728 mm
   +1847 ms SOL      D/C/E/F  81  88  95  94  komut    0/1000  yon    +39 rota    +37 hata   +2  rota  4728 mm
   +1857 ms SOL      D/C/E/F  96  86  94  91  komut    0/1000  yon    +41 rota    +37 hata   +5  rota  4728 mm
   +1867 ms SOL      D/C/E/F 100  78  91  90  komut    0/1000  yon    +44 rota    +45 hata   -1  rota  4733 mm
   +1875 ms SOL      D/C/E/F 100  47  90  90  komut    0/1000  yon    +46 rota    +49 hata   -4  rota  4735 mm
   +1886 ms SOL_BIT  D/C/E/F  95   6  88  91  komut 1000/ 250  yon    +49 rota    +51 hata   -2  rota  4736 mm
   +1898 ms T        D/C/E/F 100   0  86  91  komut 1000/ 250  yon    +52 rota    +51 hata   +1  rota  4736 mm
   +1909 ms T        D/C/E/F  92  17  85  91  komut 1000/ 250  yon    +54 rota    +52 hata   +3  rota  4736 mm
   +1921 ms T        D/C/E/F  95  79  82  89  komut 1000/ 762  yon    +57 rota    +51 hata   +6  rota  4736 mm
   +1934 ms T        D/C/E/F  89  81  71  92  komut 1000/ 729  yon    +58 rota    +51 hata   +7  rota  4736 mm
   +1946 ms T        D/C/E/F  94  85  45  92  komut 1000/ 654  yon    +59 rota    +51 hata   +8  rota  4736 mm
   +1958 ms T        D/C/E/F  85  85  12  96  komut 1000/ 587  yon    +60 rota    +51 hata   +9  rota  4736 mm
   +1968 ms T        D/C/E/F  94  84   4  88  komut 1000/ 616  yon    +60 rota    +51 hata   +9  rota  4736 mm
   +1981 ms T        D/C/E/F  94  84   0  94  komut 1000/ 652  yon    +60 rota    +51 hata   +9  rota  4736 mm
   +1994 ms T        D/C/E/F  96  86   0  93  komut 1000/ 710  yon    +60 rota    +51 hata   +9  rota  4736 mm
   +2005 ms T        D/C/E/F  92  85   5  93  komut 1000/ 756  yon    +59 rota    +51 hata   +8  rota  4736 mm
   +2016 ms T        D/C/E/F  96  85  13  90  komut 1000/ 820  yon    +58 rota    +51 hata   +7  rota  4736 mm
   +2028 ms T        D/C/E/F  93  86  23  94  komut 1000/ 877  yon    +57 rota    +51 hata   +6  rota  4736 mm
   +2039 ms T        D/C/E/F  95  88  36  90  komut 1000/ 962  yon    +56 rota    +51 hata   +5  rota  4736 mm
   +2050 ms T        D/C/E/F  95  88  55  91  komut  990/1000  yon    +55 rota    +51 hata   +4  rota  4736 mm
   +2061 ms T        D/C/E/F  93  86  80  92  komut  920/1000  yon    +54 rota    +51 hata   +3  rota  4736 mm
   +2092 ms T        D/C/E/F  96  85  84  91  komut  911/1000  yon    +54 rota    +51 hata   +2  rota  4736 mm
   +2105 ms T        D/C/E/F  75  79  87  94  komut  852/1000  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2116 ms T        D/C/E/F  94  76  88  92  komut  936/1000  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2128 ms T        D/C/E/F  95  71  89  74  komut 1000/ 991  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2140 ms T        D/C/E/F  94  71  90  71  komut 1000/ 955  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2152 ms T        D/C/E/F  96  67  85  77  komut  978/1000  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2163 ms T        D/C/E/F  93  70  59  87  komut 1000/ 883  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2173 ms T        D/C/E/F  91  85  11  91  komut 1000/ 543  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2185 ms T        D/C/E/F  91  88   0  76  komut 1000/ 512  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2198 ms T        D/C/E/F  93  90  79  39  komut 1000/ 485  yon    +53 rota    +51 hata   +2  rota  4736 mm
   +2206 ms SAG_BAS  D/C/E/F  89  91  95   3  komut 1000/-650  yon    +53 rota    +51 hata   +1  rota  4736 mm
   +2217 ms SAG      D/C/E/F  89  88  94   1  komut 1000/-650  yon    +53 rota    +51 hata   +1  rota  4736 mm
   +2227 ms SAG      D/C/E/F  88  93  96  33  komut 1000/-650  yon    +52 rota    +51 hata   +1  rota  4736 mm
   +2237 ms SAG      D/C/E/F  94  94  96  65  komut 1000/-650  yon    +52 rota    +52 hata   -0  rota  4736 mm
   +2298 ms SAG      D/C/E/F  96  93 100  96  komut 1000/   0  yon    +44 rota    +51 hata   -7  rota  4736 mm
   +2309 ms SAG      D/C/E/F  93  90  98  94  komut 1000/   0  yon    +42 rota    +51 hata   -9  rota  4736 mm
   +2319 ms SAG      D/C/E/F  94  91  97  95  komut 1000/   0  yon    +40 rota    +51 hata  -11  rota  4736 mm
   +2329 ms SAG      D/C/E/F  99  91  95  89  komut 1000/   0  yon    +39 rota    +51 hata  -13  rota  4736 mm
   +2339 ms SAG      D/C/E/F  94  89  94 100  komut 1000/   0  yon    +36 rota    +51 hata  -15  rota  4736 mm
   +2349 ms SAG      D/C/E/F  97  91  91  96  komut 1000/   0  yon    +34 rota    +52 hata  -17  rota  4736 mm
   +2359 ms SAG      D/C/E/F  98  89  90  93  komut 1000/   0  yon    +32 rota    +51 hata  -20  rota  4736 mm
   +2369 ms SAG      D/C/E/F  93  86  93 100  komut 1000/   0  yon    +29 rota    +52 hata  -22  rota  4736 mm
   +2381 ms SAG      D/C/E/F 100  89  92  97  komut 1000/   0  yon    +27 rota    +51 hata  -24  rota  4736 mm
   +2393 ms SAG      D/C/E/F  96  86  88  94  komut 1000/   0  yon    +24 rota    +51 hata  -28  rota  4736 mm
   +2404 ms SAG      D/C/E/F  95  88  89  98  komut 1000/   0  yon    +21 rota    +45 hata  -25  rota  4810 mm
   +2415 ms SAG      D/C/E/F 100  86  89  95  komut 1000/   0  yon    +18  (ROTADAN KOPUK)
   +2426 ms SAG      D/C/E/F  93  84  89  98  komut 1000/   0  yon    +15  (ROTADAN KOPUK)
   +2436 ms SAG      D/C/E/F  97  88  86  96  komut 1000/   0  yon    +13  (ROTADAN KOPUK)
   +2446 ms SAG      D/C/E/F 100  85  87  93  komut 1000/   0  yon    +10  (ROTADAN KOPUK)
   +2457 ms SAG      D/C/E/F  94  85  89 100  komut 1000/   0  yon     +8  (ROTADAN KOPUK)
   +2467 ms SAG      D/C/E/F  99  86  88  94  komut 1000/   0  yon     +5  (ROTADAN KOPUK)
   +2478 ms SAG      D/C/E/F  95  83  88  95  komut 1000/   0  yon     +2  (ROTADAN KOPUK)
   +2490 ms SAG      D/C/E/F  98  83  89  98  komut 1000/   0  yon     -1  (ROTADAN KOPUK)
   +2500 ms SAG      D/C/E/F  93  85  88  95  komut 1000/   0  yon     -4  (ROTADAN KOPUK)
   +2510 ms SAG      D/C/E/F  93  85  90 100  komut 1000/   0  yon     -6  (ROTADAN KOPUK)
   +2520 ms SAG      D/C/E/F  94  85  86  93  komut 1000/   0  yon     -9 rota    -10 hata   +1  rota  5446 mm
   +2530 ms SAG      D/C/E/F  96  87  89 100  komut 1000/   0  yon    -12 rota    -16 hata   +4  rota  5442 mm
   +2541 ms SAG      D/C/E/F  95  88  89  98  komut 1000/   0  yon    -16 rota    -18 hata   +2  rota  5440 mm
   +2552 ms SAG      D/C/E/F  97  89  89  95  komut 1000/   0  yon    -19 rota    -18 hata   -1  rota  5440 mm
   +2563 ms SAG      D/C/E/F  94  89  91  95  komut 1000/   0  yon    -22 rota    -25 hata   +3  rota  5436 mm
   +2573 ms SAG      D/C/E/F  96  90  92  96  komut 1000/   0  yon    -25 rota    -31 hata   +6  rota  5432 mm
   +2584 ms SAG      D/C/E/F  91  91  94  97  komut 1000/   0  yon    -29 rota    -31 hata   +2  rota  5432 mm
   +2595 ms SAG      D/C/E/F  95  92  95  97  komut 1000/   0  yon    -32 rota    -31 hata   -1  rota  5432 mm
   +2605 ms SAG      D/C/E/F  92  93  96  96  komut 1000/   0  yon    -35 rota    -39 hata   +4  rota  5427 mm
   +2615 ms SAG      D/C/E/F  93  95  97  98  komut 1000/   0  yon    -38 rota    -45 hata   +7  rota  5424 mm
   +2626 ms SAG      D/C/E/F  93  95  98  98  komut 1000/   0  yon    -42 rota    -45 hata   +3  rota  5424 mm
   +2637 ms SAG      D/C/E/F  94  97  99  98  komut 1000/   0  yon    -46 rota    -46 hata   +0  rota  5424 mm
   +2649 ms SAG      D/C/E/F  96  97 100  96  komut 1000/   0  yon    -49 rota    -46 hata   -4  rota  5424 mm
   +2659 ms SAG      D/C/E/F  94  97 100  96  komut 1000/   0  yon    -52 rota    -49 hata   -4  rota  5422 mm
   +2669 ms SAG      D/C/E/F  94  97 100  95  komut 1000/   0  yon    -56 rota    -56 hata   -0  rota  5418 mm
   +2681 ms SAG      D/C/E/F  97  97 100  94  komut 1000/   0  yon    -59 rota    -59 hata   -0  rota  5416 mm
   +2692 ms SAG      D/C/E/F  97  99 100  93  komut 1000/   0  yon    -63 rota    -60 hata   -3  rota  5415 mm
   +2704 ms SAG      D/C/E/F  97  99 100  69  komut 1000/   0  yon    -67 rota    -67 hata   +0  rota  5411 mm
   +2714 ms SAG      D/C/E/F  97  98  97   0  komut 1000/1000  yon    -70 rota    -71 hata   +1  rota  5408 mm
   +2724 ms SAG      D/C/E/F  94  97  97  29  komut 1000/1000  yon    -73 rota    -71 hata   -2  rota  5408 mm
   +2734 ms SAG      D/C/E/F  94  96  98  81  komut 1000/1000  yon    -76 rota    -74 hata   -2  rota  5406 mm
   +2744 ms SAG      D/C/E/F  94  96  97  91  komut 1000/1000  yon    -79 rota    -79 hata   -0  rota  5400 mm
   +2755 ms SAG      D/C/E/F  96  94  90  93  komut 1000/1000  yon    -82 rota    -83 hata   +1  rota  5393 mm
   +2763 ms SAG      D/C/E/F  96  94  49  93  komut 1000/1000  yon    -83 rota    -84 hata   +1  rota  5388 mm
   +2773 ms SAG_BIT  D/C/E/F 100  95  12  95  komut 1000/ 938  yon    -86 rota    -86 hata   +1  rota  5382 mm
   +2784 ms T        D/C/E/F 100  91   1  93  komut 1000/ 764  yon    -88 rota    -87 hata   -1  rota  5374 mm
   +2796 ms T        D/C/E/F 100  92   1  93  komut 1000/ 778  yon    -90 rota    -87 hata   -3  rota  5368 mm
   +2809 ms T        D/C/E/F  99  89  20  94  komut 1000/ 882  yon    -91 rota    -87 hata   -4  rota  5368 mm
   +2820 ms T        D/C/E/F  95  88  64  92  komut  939/1000  yon    -92 rota    -87 hata   -5  rota  5368 mm
   +2831 ms T        D/C/E/F  97  85  77  92  komut  861/1000  yon    -93 rota    -87 hata   -6  rota  5368 mm
   +2842 ms T        D/C/E/F  96  78  87  93  komut  824/1000  yon    -94 rota    -87 hata   -7  rota  5368 mm
   +2854 ms T        D/C/E/F  96  66  89  92  komut  817/1000  yon    -95 rota    -87 hata   -7  rota  5368 mm
   +2865 ms T        D/C/E/F  95  53  88  91  komut  776/1000  yon    -95 rota    -87 hata   -8  rota  5368 mm
   +2879 ms T        D/C/E/F  95  37  88  93  komut  729/1000  yon    -95 rota    -87 hata   -9  rota  5360 mm
   +2890 ms T        D/C/E/F  95  26  87  93  komut  671/1000  yon    -95 rota    -86 hata   -9  rota  5351 mm
   +2903 ms T        D/C/E/F  96  12  87  94  komut  668/1000  yon    -95 rota    -86 hata   -9  rota  5341 mm
   +2914 ms T        D/C/E/F  95   5  87  91  komut  649/1000  yon    -95 rota    -86 hata  -10  rota  5333 mm
   +2925 ms T        D/C/E/F  97   2  87  92  komut  651/1000  yon    -95 rota    -86 hata   -9  rota  5322 mm
   +2937 ms T        D/C/E/F  96   0  87  93  komut  676/1000  yon    -95 rota    -86 hata   -9  rota  5314 mm
   +2949 ms T        D/C/E/F  98   0  88  95  komut  703/1000  yon    -94 rota    -86 hata   -8  rota  5308 mm
   +2959 ms T        D/C/E/F  95   0  88  93  komut  728/1000  yon    -93 rota    -87 hata   -7  rota  5299 mm
   +2989 ms T        D/C/E/F  97   9  89  94  komut  781/1000  yon    -93 rota    -87 hata   -6  rota  5291 mm
   +2999 ms T        D/C/E/F  96  26  87  93  komut  902/1000  yon    -90 rota    -87 hata   -3  rota  5274 mm
   +3012 ms T        D/C/E/F  97  53  85  91  komut 1000/ 989  yon    -89 rota    -87 hata   -2  rota  5265 mm
   +3024 ms T        D/C/E/F  95  66  83  90  komut 1000/ 893  yon    -88 rota    -87 hata   -1  rota  5259 mm
   +3034 ms T        D/C/E/F  96  79  83  91  komut 1000/ 880  yon    -87 rota    -87 hata   -0  rota  5250 mm
   +3045 ms T        D/C/E/F  94  86  83  92  komut 1000/ 954  yon    -87 rota    -87 hata   +0  rota  5240 mm
   +3057 ms T        D/C/E/F  93  88  80  93  komut 1000/ 921  yon    -87 rota    -87 hata   +0  rota  5233 mm
   +3068 ms T        D/C/E/F  96  89  78  93  komut 1000/ 945  yon    -86 rota    -87 hata   +1  rota  5226 mm
   +3135 ms T        D/C/E/F  94  91  84  89  komut  997/1000  yon    -87 rota    -87 hata   -0  rota  5171 mm
   +3147 ms T        D/C/E/F  95  90  89  91  komut  956/1000  yon    -88 rota    -87 hata   -1  rota  5161 mm
   +3158 ms T        D/C/E/F  95  89  91  92  komut  981/1000  yon    -88 rota    -87 hata   -1  rota  5153 mm
   +3169 ms T        D/C/E/F  95  88  91  89  komut  981/1000  yon    -88 rota    -87 hata   -1  rota  5143 mm
   +3182 ms T        D/C/E/F  96  86  91  90  komut  983/1000  yon    -88 rota    -87 hata   -1  rota  5135 mm
   +3194 ms T        D/C/E/F  95  84  91  90  komut  946/1000  yon    -88 rota    -87 hata   -1  rota  5126 mm
   +3206 ms T        D/C/E/F  96  83  92  88  komut  957/1000  yon    -88 rota    -87 hata   -1  rota  5115 mm
   +3217 ms T        D/C/E/F  96  82  92  89  komut  966/1000  yon    -88 rota    -87 hata   -1  rota  5107 mm
   +3229 ms T        D/C/E/F  96  83  92  87  komut  985/1000  yon    -88 rota    -87 hata   -1  rota  5099 mm
   +3241 ms T        D/C/E/F  93  84  91  90  komut  998/1000  yon    -88 rota    -87 hata   -1  rota  5087 mm
   +3253 ms T        D/C/E/F  95  84  90  91  komut 1000/ 998  yon    -88 rota    -87 hata   -1  rota  5079 mm
   +3265 ms T        D/C/E/F  94  84  88  90  komut 1000/ 957  yon    -87 rota    -87 hata   -1  rota  5067 mm
   +3277 ms T        D/C/E/F  93  84  86  90  komut 1000/ 983  yon    -87 rota    -87 hata   -0  rota  5058 mm
   +3290 ms T        D/C/E/F  94  84  82  91  komut 1000/ 995  yon    -87 rota    -87 hata   -0  rota  5049 mm
   +3302 ms T        D/C/E/F  94  85  76  93  komut 1000/ 937  yon    -87 rota    -87 hata   -0  rota  5037 mm
   +3313 ms T        D/C/E/F  93  85  73  93  komut 1000/ 937  yon    -87 rota    -87 hata   -0  rota  5029 mm
   +3325 ms T        D/C/E/F  92  84  68  94  komut 1000/ 926  yon    -87 rota    -87 hata   -0  rota  5017 mm
   +3335 ms T        D/C/E/F  91  83  66  94  komut 1000/ 937  yon    -87 rota    -87 hata   -0  rota  5009 mm
   +3347 ms T        D/C/E/F  92  83  62  96  komut 1000/ 926  yon    -87 rota    -87 hata   -0  rota  5001 mm
   +3358 ms T        D/C/E/F  93  82  71  93  komut  993/1000  yon    -87 rota    -87 hata   -1  rota  4993 mm
   +3370 ms T        D/C/E/F  93  83  72  90  komut 1000/ 995  yon    -88 rota    -87 hata   -1  rota  4981 mm
   +3382 ms T        D/C/E/F  91  80  73  90  komut  980/1000  yon    -88 rota    -87 hata   -1  rota  4974 mm
   +3393 ms T        D/C/E/F  93  80  76  88  komut  943/1000  yon    -88 rota    -87 hata   -2  rota  4966 mm
   +3404 ms T        D/C/E/F  95  81  78  90  komut  966/1000  yon    -89 rota    -87 hata   -2  rota  4953 mm
   +3417 ms T        D/C/E/F  97  79  82  89  komut  988/1000  yon    -89 rota    -87 hata   -2  rota  4945 mm
   +3428 ms T        D/C/E/F  97  78  82  88  komut 1000/ 998  yon    -89 rota    -87 hata   -2  rota  4937 mm
   +3440 ms T        D/C/E/F  98  78  82  91  komut 1000/ 979  yon    -89 rota    -87 hata   -2  rota  4925 mm
   +3451 ms T        D/C/E/F  97  78  82  84  komut 1000/ 956  yon    -89 rota    -87 hata   -2  rota  4916 mm
   +3463 ms T        D/C/E/F  94  79  81  74  komut 1000/ 904  yon    -88 rota    -87 hata   -2  rota  4909 mm
   +3476 ms T        D/C/E/F  90  76  68  64  komut 1000/ 732  yon    -88 rota    -87 hata   -1  rota  4898 mm
   +3489 ms T        D/C/E/F  69  69  53  64  komut 1000/ 853  yon    -87 rota    -87 hata   -1  rota  4891 mm
   +3502 ms T        D/C/E/F  55  48  38  44  komut 1000/ 814  yon    -87 rota    -87 hata   -0  rota  4881 mm
   +3507 ms SAG_BAS  D/C/E/F  43  48  26  10  komut 1000/-650  yon    -87 rota    -87 hata   -0  rota  4878 mm
   +3511 ms SAG_BIT  D/C/E/F  43  37   8  10  komut 1000/1000  yon    -87 rota    -87 hata   -0  rota  4874 mm
   +3523 ms T        D/C/E/F  34  28   0   0  komut 1000/ 818  yon    -87 rota    -87 hata   +0  rota  4868 mm
   +3535 ms K        D/C/E/F  20  22   0   1  komut 1000/1000  yon    -86 rota    -87 hata   +1  rota  4857 mm
   +3546 ms K        D/C/E/F  15  18   0   5  komut 1000/1000  yon    -86 rota    -87 hata   +1  rota  4850 mm
   +3556 ms K        D/C/E/F  10  15   0  10  komut 1000/1000  yon    -85 rota    -87 hata   +2  rota  4842 mm
   +3567 ms K        D/C/E/F   5  11   3  10  komut 1000/1000  yon    -84 rota    -87 hata   +2  rota  4835 mm
   +3577 ms K        D/C/E/F   1   8   7   8  komut 1000/1000  yon    -84 rota    -87 hata   +3  rota  4827 mm
   +3589 ms K        D/C/E/F   0   6   7   7  komut 1000/1000  yon    -84 rota    -87 hata   +3  rota  4817 mm
   +3599 ms K        D/C/E/F   0   2   5   5  komut 1000/1000  yon    -84 rota    -87 hata   +3  rota  4807 mm
   +3611 ms T        D/C/E/F   0   0   1   0  komut 1000/1000  yon    -84 rota    -87 hata   +2  rota  4799 mm
   +3623 ms T        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -85 rota    -87 hata   +2  rota  4789 mm
   +3635 ms T        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -86 rota    -87 hata   +1  rota  4778 mm
   +3647 ms T        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -87 rota    -89 hata   +1  rota  4769 mm
   +3651 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    -88 rota    -91 hata   +3  rota  4765 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  804 |  4.3 /  1.3 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  794 |  2.4 /  0.7 |  0.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  704 | 16.6 /  5.5 |  4.3 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.25 | SOL |  +61 |  297 | 10 L90C (-3) | kose | 18/78/79/85
  2.41 | SAG |  -77 |  354 | 9 R90C (-11) | kose | 91/88/44/11
  3.05 | SAG |  -72 |  323 | 8 R90C (+21) | kose | 93/91/40/1
  4.11 | SOL |  +70 |  330 | 7 L90C (-22) | kose | 15/77/96/90
  5.17 | SOL |  +71 |  357 | 5 L90C (-14) | kose | 13/93/97/92
  5.82 | SOL |  +58 |  299 | 4 L60S (-33) | kose | 0/41/64/93
  6.62 | SAG |  -62 |  320 | 3 R60S (-34) | kose | 91/78/66/13
  7.15 | SOL |  +27 |  179 | 3 R60S (+52) | ters_kipirti | 12/95/100/98
  7.97 | SAG |  -92 |  459 | 2 R90S (-80) | kose | 96/94/92/18
  8.49 | SOL |  +40 |  226 | 2 R90S (+112) | TERS | 17/94/95/92
  9.04 | SAG | -138 |  567 | 1 L90S (+40) | TERS | 89/91/95/3
 10.34 | SAG |   +0 |    4 | 1 L90S (+182) | ters_kipirti | 43/48/26/10

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 12 tetik, 4 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.25 | Sol | 18 | 78 | Yay | S viraj sonu |
| 2 | 2.41 | Sağ | 11 | 44 | Keskin | S viraj 2 |
| 3 | 3.05 | Sağ | 1 | 40 | Keskin | S viraj 1 |
| 4 | 4.11 | Sol | 15 | 77 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.17 | Sol | 13 | 93 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.82 | Sol | 0 | 41 | Keskin | çapraz sonu |
| 7 | 6.62 | Sağ | 13 | 66 | Yay | çapraz başlangıcı |
| 8 | 7.15 | Sol | 12 | 95 | Yay | çapraz başlangıcı |
| 9 | 7.97 | Sağ | 18 | 92 | Yay | iç basamak |
| 10 | 8.49 | Sol | 17 | 94 | Yay | iç basamak |
| 11 | 9.04 | Sağ | 3 | 95 | Yay | üst kenar sonu köşesi |
| 12 | 10.34 | Sağ | 10 | 26 | Keskin | üst kenar sonu köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 46 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sol | 47 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.18 | 1.18 | Sol | 65 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.23 | 1.25 | Sol | 18 | altı | S viraj sonu | 1.25 sn dönüş başladı (okuma 18), 61° / 297 ms |
| 1.28 | 1.32 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.46 | 1.48 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.58 | 1.60 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.64 | 1.64 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.67 | 1.67 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.33 | 2.37 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.40 | 2.41 | Sağ | 11 | altı | S viraj 2 | 2.41 sn dönüş başladı (okuma 11), 77° / 354 ms |
| 2.43 | 2.43 | Sağ | 30 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 68 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.69 | 2.69 | Sağ | 46 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.97 | 3.00 | Sağ | 58 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.04 | 3.05 | Sağ | 22 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.07 | 3.08 | Sağ | 35 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.29 | 3.29 | Sağ | 36 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.32 | 3.32 | Sağ | 8 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.11 | 4.11 | Sol | 15 | altı | kesikli bölümün alt köşesi | 4.11 sn dönüş başladı (okuma 15), 70° / 330 ms |
| 4.12 | 4.13 | Sol | 30 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.35 | 4.35 | Sol | 27 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.38 | 4.38 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.86 | 4.89 | Sol | 48 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.96 | 5.05 | Sol | 23 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.16 | 5.17 | Sol | 13 | altı | sağ üst yuvarlak köşe | 5.17 sn dönüş başladı (okuma 13), 71° / 357 ms |
| 5.20 | 5.20 | Sol | 30 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.50 | 5.50 | Sol | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.82 | 5.82 | Sol | 40 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.84 | 5.84 | Sol | 44 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.02 | 6.03 | Sol | 32 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.07 | 6.07 | Sol | 12 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.62 | 6.62 | Sağ | 13 | altı | çapraz başlangıcı | 6.62 sn dönüş başladı (okuma 13), 62° / 320 ms, keskin köşe |
| 6.64 | 6.65 | Sağ | 14 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.84 | 6.85 | Sağ | 20 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.88 | 6.89 | Sağ | 29 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.13 | 7.15 | Sol | 12 | altı | çapraz başlangıcı | 7.15 sn dönüş başladı (okuma 12), 27° / 179 ms, keskin köşe |
| 7.25 | 7.28 | Sol | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.32 | 7.32 | Sağ | 40 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.36 | 7.37 | Sağ | 19 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.96 | 7.97 | Sağ | 18 | altı | iç basamak | 7.97 sn dönüş başladı (okuma 18), 92° / 459 ms, keskin köşe |
| 8.12 | 8.12 | Sol | 19 | altı | iç basamak | Yeni dönüş yok |
| 8.35 | 8.35 | Sağ | 73 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.48 | 8.49 | Sol | 17 | altı | iç basamak | 8.49 sn dönüş başladı (okuma 17), 40° / 226 ms, keskin köşe |
| 8.51 | 8.52 | Sol | 10 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.60 | 8.62 | Sol | 24 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.66 | 8.67 | Sol | 8 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.96 | 8.97 | Sağ | 71 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.03 | 9.03 | Sağ | 39 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.06 | 9.07 | Sağ | 33 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.53 | 9.53 | Sağ | 69 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 9.55 | 9.55 | Sağ | 29 | altı | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 10.29 | 10.34 | Sağ | 10 | altı | üst kenar sonu köşesi | 10.34 sn dönüş başladı (okuma 10), 0° / 4 ms, keskin köşe |
| 10.32 | 10.39 | Sol | 10 | altı | üst kenar sonu köşesi sonrası | Kavşak |
| 10.39 | 10.41 | Sağ | 8 | altı | üst kenar sonu köşesi sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.1, 6 GAP 4.7, 5 L90C 5.2, 4 L60S 5.9, 3 R60S 6.7, 2 R90S 8.1, 1 L90S 8.6, 34 L90S 9.3

Gorseller:
- docs/analiz/kuzeyking_hiz_yumusak_02/2026-11-27-kuzeyking-hiz-yumusak-02_kart.png
- docs/analiz/kuzeyking_hiz_yumusak_02/2026-11-27-kuzeyking-hiz-yumusak-02_donusler.png
- docs/analiz/kuzeyking_hiz_yumusak_02/2026-11-27-kuzeyking-hiz-yumusak-02_genel.png
- docs/analiz/kuzeyking_hiz_yumusak_02/2026-11-27-kuzeyking-hiz-yumusak-02_yon.png
- docs/analiz/kuzeyking_hiz_yumusak_02/2026-11-27-kuzeyking-hiz-yumusak-02_olay1.png
