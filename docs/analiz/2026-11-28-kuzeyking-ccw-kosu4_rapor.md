# Kosu analizi: 2026-11-28-kuzeyking-ccw-kosu4

Kaynak: YOGUN bellek kaydi (1114 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 12.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 91, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 5.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 5397 / 14096 mm ilerledi).
Son durum: DUR. Donus 16 (kose 8, duzlukte duzeltme 2, kavsakta 0, ters taraf kipirtisi 1, TERS 5), donuslerde toplam 5.2 sn. Ani teker komut degisimi 97 (7.8/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (7.57 - 12.45 sn)
Yer: rota 4288 mm: onceki eleman 3 R60S (196 mm geride), sonraki 2 R90S (20 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -83 derece farkli
- geri girdigi yer: rota 5480 mm, eleman 34 L90S'den 20 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SOL dondu (+43 derece, 216 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 7/80/83/87
- olaydan once cizgi: -82 ms robotun SOLUNDA 1 mm, -69 ms robotun SAGINDA 2 mm, -58 ms robotun SOLUNDA 7 mm, -48 ms robotun SAGINDA 19 mm, -36 ms robotun SAGINDA 10 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SAG tarafindaydi ama robot SOL dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -116 ms T        D/C/E/F  95  77  85  86  komut 1000/ 939  yon   +106 rota    +93 hata  +13  rota  4288 mm
    -106 ms T        D/C/E/F  92  68  82  82  komut  922/1000  yon   +106 rota    +92 hata  +14  rota  4288 mm
     -94 ms T        D/C/E/F  93  56  82  86  komut  830/1000  yon   +106 rota    +92 hata  +14  rota  4288 mm
     -82 ms T        D/C/E/F  91  50  83  83  komut  793/1000  yon   +106 rota    +92 hata  +14  rota  4288 mm
     -69 ms T        D/C/E/F  91  61  83  83  komut  864/1000  yon   +105 rota    +92 hata  +13  rota  4288 mm
     -58 ms T        D/C/E/F  96  76  85  93  komut 1000/ 994  yon   +105 rota    +92 hata  +13  rota  4288 mm
     -48 ms T        D/C/E/F  98  83  84  83  komut 1000/ 969  yon   +105 rota    +92 hata  +13  rota  4288 mm
     -36 ms T        D/C/E/F  96  84  84  88  komut 1000/ 975  yon   +105 rota    +92 hata  +13  rota  4288 mm
     -24 ms T        D/C/E/F 100  86  83  88  komut 1000/ 984  yon   +105 rota    +92 hata  +13  rota  4288 mm
     -11 ms T        D/C/E/F  95  89  84  89  komut  999/1000  yon   +106 rota    +92 hata  +13  rota  4288 mm
      +0 ms T        D/C/E/F  95  91  85  92  komut 1000/ 964  yon   +106 rota    +92 hata  +13  rota  4288 mm
     +11 ms T        D/C/E/F 100  92  84  91  komut 1000/ 962  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +22 ms T        D/C/E/F 100  94  87  91  komut 1000/ 980  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +34 ms T        D/C/E/F 100  94  87  90  komut 1000/ 978  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +45 ms T        D/C/E/F 100  96  89  90  komut 1000/ 980  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +57 ms T        D/C/E/F 100  97  90  90  komut 1000/ 980  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +67 ms T        D/C/E/F 100  97  91  90  komut 1000/ 988  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +79 ms T        D/C/E/F 100  98  93  91  komut  963/1000  yon   +105 rota    +92 hata  +13  rota  4288 mm
     +91 ms T        D/C/E/F 100 100  94  89  komut 1000/ 985  yon   +105 rota    +92 hata  +13  rota  4288 mm
    +103 ms T        D/C/E/F  98  99  93  88  komut 1000/ 992  yon   +105 rota    +92 hata  +12  rota  4288 mm
    +114 ms T        D/C/E/F 100  98  94  89  komut  976/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +125 ms T        D/C/E/F 100  97  97  89  komut  988/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +137 ms T        D/C/E/F 100  98  97  89  komut  991/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +149 ms T        D/C/E/F 100  97  96  89  komut 1000/ 995  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +161 ms T        D/C/E/F  99  96  96  89  komut 1000/ 997  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +172 ms T        D/C/E/F  98  96  97  89  komut 1000/ 998  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +183 ms T        D/C/E/F  96  97  98  90  komut  996/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +197 ms T        D/C/E/F  97  97  97  90  komut  997/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +208 ms T        D/C/E/F  95  97  97  92  komut  996/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +218 ms T        D/C/E/F  98  97  97  90  komut  997/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +230 ms T        D/C/E/F  97  96  96  89  komut 1000/ 998  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +242 ms T        D/C/E/F  97  93  98  90  komut 1000/ 994  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +253 ms T        D/C/E/F  97  93  95  89  komut 1000/ 999  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +265 ms T        D/C/E/F  98  92  96  90  komut 1000/ 995  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +276 ms T        D/C/E/F  97  91  94  91  komut 1000/ 997  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +288 ms T        D/C/E/F  97  91  94  89  komut 1000/ 996  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +301 ms T        D/C/E/F  98  90  93  92  komut 1000/ 996  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +312 ms T        D/C/E/F  97  88  90  90  komut 1000/ 998  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +323 ms T        D/C/E/F  98  87  91  86  komut 1000/ 997  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +335 ms T        D/C/E/F  98  87  89  87  komut 1000/ 998  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +346 ms T        D/C/E/F  97  87  88  90  komut  999/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +359 ms T        D/C/E/F 100  86  87  91  komut  998/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +370 ms T        D/C/E/F  99  88  85  87  komut  998/1000  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +383 ms T        D/C/E/F  99  89  85  80  komut 1000/ 976  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +395 ms T        D/C/E/F  99  87  85  48  komut 1000/ 592  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +404 ms SAG_BAS  D/C/E/F  98  89  85  11  komut 1000/-800  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +414 ms SAG      D/C/E/F  97  88  83   0  komut 1000/-800  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +424 ms SAG      D/C/E/F  97  87  83  10  komut 1000/-800  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +434 ms SAG      D/C/E/F  95  85  83  46  komut 1000/-800  yon   +104 rota    +92 hata  +12  rota  4288 mm
    +444 ms SAG      D/C/E/F 100  85  83  81  komut 1000/-800  yon   +104 rota    +93 hata  +11  rota  4288 mm
    +455 ms SAG      D/C/E/F 100  87  81  86  komut 1000/   0  yon   +103 rota    +93 hata  +10  rota  4288 mm
    +467 ms SAG      D/C/E/F 100  87  66  86  komut 1000/   0  yon   +102 rota    +93 hata   +9  rota  4288 mm
    +495 ms SAG      D/C/E/F 100  90  24  92  komut 1000/   0  yon   +101 rota    +92 hata   +8  rota  4288 mm
    +506 ms SAG      D/C/E/F  98  87  52  92  komut 1000/   0  yon    +97 rota    +92 hata   +5  rota  4288 mm
    +516 ms SAG      D/C/E/F 100   4  87  91  komut 1000/   0  yon    +96 rota    +93 hata   +3  rota  4291 mm
    +526 ms SAG      D/C/E/F  93   6  87  89  komut 1000/   0  yon    +94 rota    +92 hata   +2  rota  4295 mm
    +537 ms SAG      D/C/E/F  91  56  88  91  komut 1000/   0  yon    +93 rota    +91 hata   +1  rota  4301 mm
    +548 ms SAG      D/C/E/F  60  91  90  93  komut 1000/   0  yon    +91 rota    +90 hata   +1  rota  4305 mm
    +558 ms SAG      D/C/E/F   0  92  91  87  komut 1000/   0  yon    +89 rota    +88 hata   +0  rota  4310 mm
    +569 ms SAG      D/C/E/F  17  93  98 100  komut 1000/   0  yon    +87 rota    +86 hata   +1  rota  4314 mm
    +580 ms SAG      D/C/E/F  89  94  93  88  komut 1000/   0  yon    +84 rota    +83 hata   +1  rota  4317 mm
    +590 ms SAG      D/C/E/F  91  96  97  94  komut 1000/   0  yon    +82 rota    +82 hata   -0  rota  4320 mm
    +601 ms SAG      D/C/E/F 100  97  98  94  komut 1000/   0  yon    +79 rota    +81 hata   -2  rota  4320 mm
    +611 ms SAG      D/C/E/F  93  97  97  88  komut 1000/   0  yon    +77 rota    +78 hata   -1  rota  4323 mm
    +621 ms SAG      D/C/E/F  94  97 100  98  komut 1000/   0  yon    +75 rota    +72 hata   +3  rota  4328 mm
    +632 ms SAG      D/C/E/F  99 100  98  90  komut 1000/   0  yon    +72 rota    +72 hata   +0  rota  4328 mm
    +644 ms SAG      D/C/E/F  93  99 100 100  komut 1000/   0  yon    +69 rota    +68 hata   +0  rota  4330 mm
    +655 ms SAG      D/C/E/F  97  98  96  84  komut 1000/   0  yon    +65 rota    +62 hata   +3  rota  4333 mm
    +666 ms SAG      D/C/E/F  96 100 100 100  komut 1000/   0  yon    +62 rota    +58 hata   +4  rota  4336 mm
    +677 ms SAG      D/C/E/F  96  98  95  89  komut 1000/   0  yon    +59 rota    +58 hata   +1  rota  4336 mm
    +688 ms SAG      D/C/E/F  93  98 100  94  komut 1000/   0  yon    +56 rota    +57 hata   -1  rota  4336 mm
    +699 ms SAG      D/C/E/F 100  98 100  90  komut 1000/   0  yon    +53 rota    +56 hata   -4  rota  4337 mm
    +709 ms SAG      D/C/E/F  95  97  98  98  komut 1000/   0  yon    +50 rota    +51 hata   -1  rota  4340 mm
    +719 ms SAG      D/C/E/F  97  97  99  92  komut 1000/   0  yon    +47 rota    +43 hata   +3  rota  4344 mm
    +731 ms SAG      D/C/E/F  96  95 100  95  komut 1000/   0  yon    +44 rota    +43 hata   +1  rota  4344 mm
    +742 ms SAG      D/C/E/F  96  94  98  91  komut 1000/   0  yon    +40 rota    +40 hata   -0  rota  4346 mm
    +754 ms SAG      D/C/E/F  97  92  96  90  komut 1000/   0  yon    +36 rota    +33 hata   +4  rota  4350 mm
    +764 ms SAG      D/C/E/F  98  91  95  45  komut 1000/   0  yon    +33 rota    +29 hata   +4  rota  4352 mm
    +774 ms SAG      D/C/E/F  99  92  95   0  komut 1000/ 600  yon    +30 rota    +29 hata   +1  rota  4352 mm
    +786 ms SAG      D/C/E/F  97  89  92  69  komut 1000/ 600  yon    +26 rota    +22 hata   +4  rota  4357 mm
    +796 ms SAG      D/C/E/F  97  85  90  89  komut 1000/ 600  yon    +23 rota    +17 hata   +6  rota  4360 mm
    +806 ms SAG      D/C/E/F  97  85  88  90  komut 1000/ 600  yon    +20 rota    +16 hata   +4  rota  4360 mm
    +816 ms SAG      D/C/E/F  97  84  13  90  komut 1000/ 600  yon    +17 rota    +13 hata   +4  rota  4364 mm
    +818 ms SAG      D/C/E/F  97  84  13  90  komut 1000/ 600  yon    +17 rota    +13 hata   +4  rota  4364 mm
    +829 ms SAG_BIT  D/C/E/F  96  85   0  90  komut 1000/ 969  yon    +13 rota     +7 hata   +7  rota  4370 mm
    +840 ms T        D/C/E/F 100  67  41  88  komut  864/1000  yon    +11 rota     +3 hata   +8  rota  4377 mm
    +852 ms T        D/C/E/F 100  11  84  88  komut  400/1000  yon     +9 rota     +2 hata   +7  rota  4384 mm
    +862 ms T        D/C/E/F  98   0  86  89  komut  400/1000  yon     +7 rota     +1 hata   +6  rota  4390 mm
    +875 ms T        D/C/E/F  92  38  84  88  komut  636/1000  yon     +6 rota     +1 hata   +5  rota  4396 mm
    +888 ms T        D/C/E/F   7  79  83  88  komut  268/1000  yon     +5 rota     +1 hata   +4  rota  4406 mm
    +893 ms SOL_BAS  D/C/E/F   7  80  83  87  komut -800/1000  yon     +5 rota     +1 hata   +4  rota  4425 mm
    +903 ms SOL      D/C/E/F   0  84  85  91  komut -800/1000  yon     +4 rota     +1 hata   +3  rota  4544 mm
    +913 ms SOL      D/C/E/F  68  83  84  88  komut -800/1000  yon     +4 rota     +0 hata   +4  rota  4646 mm
    +923 ms SOL      D/C/E/F  92  84  85  89  komut -800/1000  yon     +5 rota     -0 hata   +5  rota  4682 mm
    +933 ms SOL      D/C/E/F  93  85  85  88  komut -800/1000  yon     +6 rota     +0 hata   +6  rota  4686 mm
    +944 ms SOL      D/C/E/F  92  85  86  91  komut    0/1000  yon     +7 rota     +1 hata   +6  rota  4690 mm
    +956 ms SOL      D/C/E/F  98  88  86  88  komut    0/1000  yon     +9 rota     +2 hata   +7  rota  4696 mm
    +966 ms SOL      D/C/E/F  90  88  87  93  komut    0/1000  yon    +12 rota     +4 hata   +8  rota  4700 mm
    +977 ms SOL      D/C/E/F 100  95  88  89  komut    0/1000  yon    +14 rota     +6 hata   +8  rota  4704 mm
    +988 ms SOL      D/C/E/F  98  92  88  89  komut    0/1000  yon    +16 rota     +9 hata   +7  rota  4708 mm
    +998 ms SOL      D/C/E/F  87  93  87  93  komut    0/1000  yon    +18 rota    +13 hata   +5  rota  4713 mm
   +1008 ms SOL      D/C/E/F  45  97  93  89  komut    0/1000  yon    +21 rota    +17 hata   +3  rota  4716 mm
   +1019 ms SOL      D/C/E/F  14  97  92  90  komut    0/1000  yon    +23 rota    +22 hata   +1  rota  4720 mm
   +1030 ms SOL      D/C/E/F   0  98  93  87  komut    0/1000  yon    +26 rota    +22 hata   +4  rota  4720 mm
   +1041 ms SOL      D/C/E/F   2 100  94  89  komut    0/1000  yon    +29 rota    +26 hata   +2  rota  4723 mm
   +1052 ms SOL      D/C/E/F  27  96  94  90  komut    0/1000  yon    +32 rota    +32 hata   -1  rota  4726 mm
   +1063 ms SOL      D/C/E/F  78 100  97  89  komut    0/1000  yon    +34 rota    +36 hata   -1  rota  4728 mm
   +1075 ms SOL      D/C/E/F 100  97  96  88  komut    0/1000  yon    +37 rota    +35 hata   +2  rota  4728 mm
   +1085 ms SOL      D/C/E/F 100  69  96  90  komut    0/1000  yon    +40 rota    +42 hata   -2  rota  4732 mm
   +1095 ms SOL      D/C/E/F  98  17  97  88  komut    0/1000  yon    +43 rota    +50 hata   -7  rota  4736 mm
   +1097 ms SOL      D/C/E/F  98  17  97  88  komut    0/1000  yon    +43 rota    +50 hata   -7  rota  4736 mm
   +1109 ms SOL_BIT  D/C/E/F 100   1  96  87  komut 1000/ 180  yon    +48 rota    +50 hata   -2  rota  4736 mm
   +1119 ms T        D/C/E/F  94  32  92  88  komut 1000/ 180  yon    +51 rota    +50 hata   +1  rota  4736 mm
   +1129 ms T        D/C/E/F 100  83  90  87  komut 1000/ 180  yon    +54 rota    +50 hata   +3  rota  4736 mm
   +1140 ms T        D/C/E/F  96  91  67  88  komut 1000/ 565  yon    +56 rota    +50 hata   +6  rota  4736 mm
   +1152 ms T        D/C/E/F  95  93  19  91  komut 1000/ 400  yon    +58 rota    +50 hata   +8  rota  4736 mm
   +1163 ms T        D/C/E/F 100  96   1  92  komut 1000/ 467  yon    +59 rota    +51 hata   +9  rota  4736 mm
   +1175 ms T        D/C/E/F  94  92  13  90  komut 1000/ 630  yon    +60 rota    +50 hata  +10  rota  4736 mm
   +1186 ms T        D/C/E/F  95  92  23  95  komut 1000/ 722  yon    +60 rota    +50 hata  +10  rota  4736 mm
   +1198 ms T        D/C/E/F 100  91  31  85  komut 1000/ 793  yon    +60 rota    +50 hata  +10  rota  4736 mm
   +1210 ms T        D/C/E/F  94  90  40  91  komut 1000/ 879  yon    +59 rota    +50 hata   +9  rota  4736 mm
   +1221 ms T        D/C/E/F  93  90  32  93  komut 1000/ 860  yon    +58 rota    +50 hata   +8  rota  4736 mm
   +1231 ms T        D/C/E/F  92  89  24  95  komut 1000/ 819  yon    +58 rota    +50 hata   +8  rota  4736 mm
   +1242 ms T        D/C/E/F  96  88  13  88  komut 1000/ 752  yon    +57 rota    +50 hata   +7  rota  4736 mm
   +1255 ms T        D/C/E/F  92  88   6  93  komut 1000/ 679  yon    +56 rota    +50 hata   +6  rota  4736 mm
   +1267 ms T        D/C/E/F  92  86   2  89  komut 1000/ 710  yon    +56 rota    +50 hata   +6  rota  4736 mm
   +1278 ms T        D/C/E/F  93  86   0  92  komut 1000/ 720  yon    +55 rota    +50 hata   +5  rota  4736 mm
   +1290 ms T        D/C/E/F  93  86   0  96  komut 1000/ 716  yon    +54 rota    +50 hata   +4  rota  4736 mm
   +1300 ms T        D/C/E/F  94  85   0  93  komut 1000/ 735  yon    +53 rota    +50 hata   +3  rota  4736 mm
   +1313 ms T        D/C/E/F  94  84   0  95  komut 1000/ 745  yon    +52 rota    +50 hata   +3  rota  4736 mm
   +1324 ms T        D/C/E/F  94  84   0  92  komut 1000/ 764  yon    +52 rota    +50 hata   +2  rota  4736 mm
   +1335 ms T        D/C/E/F  93  80  14  92  komut 1000/ 854  yon    +50 rota    +50 hata   +1  rota  4736 mm
   +1348 ms T        D/C/E/F  91  69  25  90  komut 1000/ 976  yon    +49 rota    +50 hata   -0  rota  4736 mm
   +1360 ms T        D/C/E/F  92  83  37  91  komut 1000/ 966  yon    +48 rota    +50 hata   -2  rota  4736 mm
   +1370 ms T        D/C/E/F  92  84  53  91  komut 1000/ 981  yon    +48 rota    +50 hata   -2  rota  4736 mm
   +1383 ms T        D/C/E/F  97  81  72  90  komut  914/1000  yon    +47 rota    +50 hata   -3  rota  4736 mm
   +1405 ms T        D/C/E/F  95  78  81  80  komut 1000/ 994  yon    +46 rota    +50 hata   -4  rota  4736 mm
   +1418 ms T        D/C/E/F  97  80  51  80  komut 1000/ 880  yon    +46 rota    +50 hata   -4  rota  4736 mm
   +1428 ms T        D/C/E/F  96  84   6  82  komut 1000/ 491  yon    +45 rota    +50 hata   -5  rota  4736 mm
   +1440 ms T        D/C/E/F  94  87   0  85  komut 1000/ 625  yon    +45 rota    +50 hata   -5  rota  4736 mm
   +1451 ms T        D/C/E/F  96  87  60  57  komut 1000/ 613  yon    +45 rota    +50 hata   -5  rota  4736 mm
   +1460 ms SAG_BAS  D/C/E/F  93  86  85  21  komut 1000/-800  yon    +45 rota    +50 hata   -5  rota  4736 mm
   +1470 ms SAG      D/C/E/F  92  88  83   0  komut 1000/-800  yon    +44 rota    +50 hata   -6  rota  4736 mm
   +1480 ms SAG      D/C/E/F  93  92  87   2  komut 1000/-800  yon    +44 rota    +50 hata   -6  rota  4736 mm
   +1490 ms SAG      D/C/E/F 100  95  90  24  komut 1000/-800  yon    +43 rota    +50 hata   -7  rota  4736 mm
   +1500 ms SAG      D/C/E/F  99  93  90  54  komut 1000/-800  yon    +43 rota    +50 hata   -7  rota  4736 mm
   +1510 ms SAG      D/C/E/F  97  93  90  76  komut 1000/   0  yon    +42 rota    +50 hata   -9  rota  4736 mm
   +1520 ms SAG      D/C/E/F 100  99  96  88  komut 1000/   0  yon    +41 rota    +51 hata  -11  rota  4736 mm
   +1530 ms SAG      D/C/E/F 100  98  96  91  komut 1000/   0  yon    +39 rota    +50 hata  -11  rota  4736 mm
   +1540 ms SAG      D/C/E/F  95  97  97  95  komut 1000/   0  yon    +38 rota    +50 hata  -13  rota  4736 mm
   +1552 ms SAG      D/C/E/F  97  97  99  94  komut 1000/   0  yon    +36 rota    +50 hata  -14  rota  4736 mm
   +1562 ms SAG      D/C/E/F 100  98  99  92  komut 1000/   0  yon    +35 rota    +50 hata  -16  rota  4736 mm
   +1574 ms SAG      D/C/E/F  94  97  98  90  komut 1000/   0  yon    +33 rota    +50 hata  -17  rota  4736 mm
   +1586 ms SAG      D/C/E/F 100  97  99  94  komut 1000/   0  yon    +30 rota    +50 hata  -20  rota  4736 mm
   +1598 ms SAG      D/C/E/F  96  95  98  94  komut 1000/   0  yon    +28 rota    +50 hata  -23  rota  4736 mm
   +1609 ms SAG      D/C/E/F 100  96 100  99  komut 1000/   0  yon    +25 rota    +50 hata  -25  rota  4736 mm
   +1620 ms SAG      D/C/E/F 100  98 100  91  komut 1000/   0  yon    +23 rota    +49 hata  -27  rota  4751 mm
   +1632 ms SAG      D/C/E/F  93  96 100  90  komut 1000/   0  yon    +20 rota    +45 hata  -25  rota  4796 mm
   +1642 ms SAG      D/C/E/F  98  96 100  99  komut 1000/   0  yon    +17  (ROTADAN KOPUK)
   +1652 ms SAG      D/C/E/F 100  97 100  88  komut 1000/   0  yon    +15  (ROTADAN KOPUK)
   +1664 ms SAG      D/C/E/F  90  95 100  95  komut 1000/   0  yon    +12  (ROTADAN KOPUK)
   +1675 ms SAG      D/C/E/F  95  95  98  86  komut 1000/   0  yon     +9  (ROTADAN KOPUK)
   +1687 ms SAG      D/C/E/F  98  94 100  98  komut 1000/   0  yon     +6  (ROTADAN KOPUK)
   +1697 ms SAG      D/C/E/F  98  95  99  93  komut 1000/   0  yon     +4  (ROTADAN KOPUK)
   +1707 ms SAG      D/C/E/F  96  91  96  89  komut 1000/   0  yon     +1  (ROTADAN KOPUK)
   +1717 ms SAG      D/C/E/F 100  93  98  95  komut 1000/   0  yon     -1  (ROTADAN KOPUK)
   +1728 ms SAG      D/C/E/F  97  90  95  86  komut 1000/   0  yon     -4  (ROTADAN KOPUK)
   +1739 ms SAG      D/C/E/F  98  92  92  87  komut 1000/   0  yon     -7 rota     -5 hata   -3  rota  5453 mm
   +1751 ms SAG      D/C/E/F 100  88  90  90  komut 1000/   0  yon    -10 rota     -9 hata   -1  rota  5448 mm
   +1762 ms SAG      D/C/E/F 100  87  92  95  komut 1000/   0  yon    -13 rota    -14 hata   +1  rota  5443 mm
   +1773 ms SAG      D/C/E/F  99  86  88  90  komut 1000/   0  yon    -16 rota    -19 hata   +3  rota  5440 mm
   +1783 ms SAG      D/C/E/F 100  89  89  96  komut 1000/   0  yon    -19 rota    -19 hata   +0  rota  5440 mm
   +1793 ms SAG      D/C/E/F 100  87  88  90  komut 1000/   0  yon    -22 rota    -19 hata   -3  rota  5440 mm
   +1803 ms SAG      D/C/E/F 100  87  85  92  komut 1000/   0  yon    -25 rota    -26 hata   +1  rota  5436 mm
   +1814 ms SAG      D/C/E/F 100  87  88  92  komut 1000/   0  yon    -28 rota    -32 hata   +4  rota  5432 mm
   +1825 ms SAG      D/C/E/F 100  87  87  89  komut 1000/   0  yon    -32 rota    -32 hata   +0  rota  5432 mm
   +1836 ms SAG      D/C/E/F 100  88  88  90  komut 1000/   0  yon    -35 rota    -33 hata   -2  rota  5432 mm
   +1846 ms SAG      D/C/E/F  98  86  88  94  komut 1000/   0  yon    -38 rota    -32 hata   -6  rota  5432 mm
   +1858 ms SAG      D/C/E/F 100  85  87  91  komut 1000/   0  yon    -42 rota    -38 hata   -4  rota  5429 mm
   +1869 ms SAG      D/C/E/F  99  84  88  92  komut 1000/   0  yon    -45 rota    -45 hata   -0  rota  5425 mm
   +1880 ms SAG      D/C/E/F  97  84  89  91  komut 1000/   0  yon    -49 rota    -46 hata   -3  rota  5424 mm
   +1891 ms SAG      D/C/E/F  97  85  87  92  komut 1000/   0  yon    -52 rota    -48 hata   -4  rota  5423 mm
   +1903 ms SAG      D/C/E/F  99  88  87  91  komut 1000/   0  yon    -56 rota    -56 hata   -0  rota  5419 mm
   +1915 ms SAG      D/C/E/F  96  88  87  89  komut 1000/   0  yon    -60 rota    -60 hata   -1  rota  5416 mm
   +1925 ms SAG      D/C/E/F  96  88  88  90  komut 1000/   0  yon    -64 rota    -60 hata   -3  rota  5416 mm
   +1935 ms SAG      D/C/E/F  96  89  89  91  komut 1000/   0  yon    -67 rota    -67 hata   +0  rota  5411 mm
   +1946 ms SAG      D/C/E/F  96  90  90  91  komut 1000/   0  yon    -70 rota    -73 hata   +3  rota  5407 mm
   +1957 ms SAG      D/C/E/F  97  91  91  86  komut 1000/   0  yon    -74 rota    -77 hata   +3  rota  5403 mm
   +1967 ms SAG      D/C/E/F  95  91  92  35  komut 1000/ 600  yon    -77 rota    -81 hata   +3  rota  5399 mm
   +1977 ms SAG      D/C/E/F  93  92  92   0  komut 1000/ 600  yon    -80 rota    -83 hata   +2  rota  5395 mm
   +1988 ms SAG      D/C/E/F  95  94  95  10  komut 1000/ 600  yon    -84 rota    -85 hata   +1  rota  5391 mm
   +1998 ms SAG      D/C/E/F  93  96  95  62  komut 1000/ 600  yon    -87 rota    -87 hata   -0  rota  5386 mm
   +2008 ms SAG      D/C/E/F  95  97  94  89  komut 1000/ 600  yon    -90 rota    -88 hata   -3  rota  5380 mm
   +2018 ms SAG      D/C/E/F  95  97  71  90  komut 1000/ 600  yon    -93 rota    -88 hata   -4  rota  5375 mm
   +2028 ms SAG      D/C/E/F 100  96  20  90  komut 1000/   0  yon    -95 rota    -88 hata   -7  rota  5369 mm
   +2030 ms SAG      D/C/E/F 100  96  20  90  komut 1000/   0  yon    -95 rota    -88 hata   -7  rota  5369 mm
   +2042 ms SAG_BIT  D/C/E/F  98  97   1  88  komut    0/1000  yon    -99 rota    -88 hata  -10  rota  5361 mm
   +2054 ms T        D/C/E/F  97  94   8  89  komut    0/1000  yon   -101 rota    -88 hata  -13  rota  5352 mm
   +2067 ms T        D/C/E/F  94  90  82  85  komut    0/1000  yon   -103 rota    -88 hata  -15  rota  5346 mm
   +2077 ms T        D/C/E/F  96  77  91  86  komut  887/1000  yon   -104 rota    -88 hata  -16  rota  5342 mm
   +2088 ms T        D/C/E/F  97  55  92  84  komut  789/1000  yon   -104 rota    -87 hata  -17  rota  5336 mm
   +2099 ms T        D/C/E/F  96  38  93  86  komut  743/1000  yon   -104 rota    -87 hata  -17  rota  5331 mm
   +2112 ms T        D/C/E/F 100  31  92  85  komut  740/1000  yon   -104 rota    -87 hata  -17  rota  5323 mm
   +2123 ms T        D/C/E/F  96  27  91  88  komut  781/1000  yon   -103 rota    -87 hata  -16  rota  5318 mm
   +2134 ms T        D/C/E/F  97  23  92  83  komut  798/1000  yon   -103 rota    -88 hata  -15  rota  5309 mm
   +2146 ms T        D/C/E/F  99  26  94  83  komut  829/1000  yon   -102 rota    -88 hata  -14  rota  5303 mm
   +2159 ms T        D/C/E/F 100  32  94  84  komut  846/1000  yon   -101 rota    -88 hata  -13  rota  5295 mm
   +2171 ms T        D/C/E/F  97  40  92  84  komut  899/1000  yon   -100 rota    -88 hata  -12  rota  5287 mm
   +2184 ms T        D/C/E/F  95  54  90  88  komut  929/1000  yon    -99 rota    -88 hata  -11  rota  5279 mm
   +2197 ms T        D/C/E/F  96  55  90  87  komut  923/1000  yon    -99 rota    -88 hata  -10  rota  5270 mm
   +2209 ms T        D/C/E/F  95  53  90  88  komut  880/1000  yon    -98 rota    -88 hata  -10  rota  5262 mm
   +2220 ms T        D/C/E/F  95  52  88  86  komut  875/1000  yon    -98 rota    -88 hata   -9  rota  5253 mm
   +2231 ms T        D/C/E/F  98  47  87  86  komut  866/1000  yon    -97 rota    -88 hata   -9  rota  5245 mm
   +2243 ms T        D/C/E/F  97  44  88  87  komut  843/1000  yon    -97 rota    -88 hata   -9  rota  5237 mm
   +2253 ms T        D/C/E/F  97  42  87  87  komut  830/1000  yon    -97 rota    -88 hata   -9  rota  5231 mm
   +2265 ms T        D/C/E/F  95  41  86  85  komut  840/1000  yon    -97 rota    -88 hata   -8  rota  5219 mm
   +2276 ms T        D/C/E/F  96  43  85  87  komut  866/1000  yon    -96 rota    -88 hata   -8  rota  5212 mm
   +2288 ms T        D/C/E/F  94  43  83  88  komut  869/1000  yon    -96 rota    -88 hata   -8  rota  5204 mm
   +2298 ms T        D/C/E/F  95  42  83  86  komut  865/1000  yon    -96 rota    -88 hata   -7  rota  5195 mm
   +2318 ms T        D/C/E/F  95  42  83  86  komut  862/1000  yon    -95 rota    -88 hata   -7  rota  5191 mm
   +2328 ms T        D/C/E/F  94  51  85  87  komut  910/1000  yon    -95 rota    -88 hata   -6  rota  5169 mm
   +2341 ms T        D/C/E/F  96  55  83  85  komut  950/1000  yon    -94 rota    -88 hata   -6  rota  5160 mm
   +2353 ms T        D/C/E/F  95  61  83  86  komut  974/1000  yon    -94 rota    -88 hata   -5  rota  5152 mm
   +2365 ms T        D/C/E/F  94  63  81  88  komut  956/1000  yon    -93 rota    -88 hata   -5  rota  5141 mm
   +2378 ms T        D/C/E/F  92  66  81  87  komut  973/1000  yon    -93 rota    -88 hata   -5  rota  5133 mm
   +2391 ms T        D/C/E/F  95  71  82  86  komut  982/1000  yon    -93 rota    -88 hata   -4  rota  5121 mm
   +2403 ms T        D/C/E/F  95  74  80  85  komut 1000/ 992  yon    -93 rota    -88 hata   -4  rota  5113 mm
   +2414 ms T        D/C/E/F  96  76  82  85  komut 1000/ 990  yon    -92 rota    -88 hata   -4  rota  5102 mm
   +2427 ms T        D/C/E/F  96  78  83  84  komut 1000/ 966  yon    -92 rota    -88 hata   -4  rota  5094 mm
   +2439 ms T        D/C/E/F  96  83  84  85  komut 1000/ 988  yon    -92 rota    -88 hata   -4  rota  5081 mm
   +2449 ms T        D/C/E/F  95  85  85  85  komut 1000/ 999  yon    -92 rota    -88 hata   -4  rota  5077 mm
   +2460 ms T        D/C/E/F  96  86  85  85  komut  996/1000  yon    -92 rota    -88 hata   -4  rota  5064 mm
   +2473 ms T        D/C/E/F  96  87  85  84  komut  990/1000  yon    -92 rota    -88 hata   -4  rota  5055 mm
   +2483 ms T        D/C/E/F  97  88  86  85  komut  993/1000  yon    -92 rota    -88 hata   -4  rota  5047 mm
   +2494 ms T        D/C/E/F  97  88  87  85  komut 1000/ 999  yon    -92 rota    -88 hata   -4  rota  5038 mm
   +2506 ms T        D/C/E/F  97  88  89  86  komut  997/1000  yon    -92 rota    -88 hata   -4  rota  5026 mm
   +2518 ms T        D/C/E/F  97  88  90  86  komut 1000/ 998  yon    -92 rota    -88 hata   -4  rota  5018 mm
   +2529 ms T        D/C/E/F  96  87  89  86  komut  996/1000  yon    -92 rota    -88 hata   -4  rota  5005 mm
   +2542 ms T        D/C/E/F  94  86  90  86  komut  988/1000  yon    -92 rota    -88 hata   -4  rota  4997 mm
   +2554 ms T        D/C/E/F  95  85  91  86  komut  945/1000  yon    -92 rota    -88 hata   -4  rota  4985 mm
   +2564 ms T        D/C/E/F  96  84  90  87  komut  972/1000  yon    -92 rota    -88 hata   -4  rota  4977 mm
   +2577 ms T        D/C/E/F  94  83  90  86  komut  972/1000  yon    -92 rota    -88 hata   -4  rota  4969 mm
   +2589 ms T        D/C/E/F  97  84  89  87  komut 1000/ 976  yon    -92 rota    -88 hata   -4  rota  4960 mm
   +2601 ms T        D/C/E/F  95  84  89  86  komut 1000/ 986  yon    -92 rota    -88 hata   -4  rota  4947 mm
   +2613 ms T        D/C/E/F  94  84  86  85  komut 1000/ 995  yon    -92 rota    -88 hata   -4  rota  4939 mm
   +2623 ms T        D/C/E/F  94  82  89  87  komut  958/1000  yon    -92 rota    -88 hata   -4  rota  4931 mm
   +2635 ms T        D/C/E/F  94  82  88  85  komut  972/1000  yon    -92 rota    -88 hata   -4  rota  4917 mm
   +2648 ms T        D/C/E/F  93  82  85  85  komut 1000/ 991  yon    -92 rota    -88 hata   -4  rota  4908 mm
   +2658 ms T        D/C/E/F  92  81  83  84  komut 1000/ 996  yon    -92 rota    -88 hata   -4  rota  4899 mm
   +2670 ms T        D/C/E/F  95  82  87  88  komut  995/1000  yon    -92 rota    -88 hata   -4  rota  4887 mm
   +2683 ms T        D/C/E/F  94  81  84  85  komut  993/1000  yon    -92 rota    -88 hata   -4  rota  4879 mm
   +2695 ms T        D/C/E/F  95  82  84  86  komut  984/1000  yon    -92 rota    -88 hata   -4  rota  4866 mm
   +2708 ms T        D/C/E/F  94  79  84  84  komut  989/1000  yon    -92 rota    -88 hata   -4  rota  4858 mm
   +2720 ms T        D/C/E/F  96  78  83  72  komut 1000/ 880  yon    -92 rota    -88 hata   -4  rota  4846 mm
   +2733 ms T        D/C/E/F  94  75  82  76  komut 1000/ 972  yon    -92 rota    -88 hata   -4  rota  4838 mm
   +2745 ms T        D/C/E/F  96  72  82  84  komut  933/1000  yon    -93 rota    -88 hata   -4  rota  4825 mm
   +2755 ms T        D/C/E/F  97  72  80  54  komut 1000/ 705  yon    -93 rota    -88 hata   -5  rota  4818 mm
   +2763 ms SAG_BAS  D/C/E/F  98  70  70   2  komut 1000/-800  yon    -93 rota    -88 hata   -5  rota  4813 mm
   +2773 ms SAG      D/C/E/F  95  67  11   2  komut 1000/-800  yon    -93 rota    -88 hata   -5  rota  4804 mm
   +2784 ms SAG      D/C/E/F  95  70  42  60  komut 1000/-800  yon    -93 rota    -88 hata   -5  rota  4792 mm
   +2796 ms SAG      D/C/E/F  96  83  81  84  komut 1000/-800  yon    -93 rota    -88 hata   -5  rota  4784 mm
   +2806 ms SAG      D/C/E/F  95  85  79  85  komut 1000/-800  yon    -94 rota    -88 hata   -6  rota  4779 mm
   +2816 ms SAG      D/C/E/F  96  84  79  81  komut 1000/-300  yon    -94 rota    -89 hata   -6  rota  4775 mm
   +2827 ms SAG      D/C/E/F  95  85  80  86  komut 1000/-300  yon    -95 rota    -89 hata   -6  rota  4771 mm
   +2837 ms SAG      D/C/E/F 100  86  87  95  komut 1000/-300  yon    -97 rota    -90 hata   -6  rota  4768 mm
   +2847 ms SAG      D/C/E/F  95  91  86  89  komut 1000/-300  yon    -98 rota    -92 hata   -6  rota  4764 mm
   +2859 ms SAG      D/C/E/F  98  91  83  91  komut 1000/-300  yon   -100 rota    -96 hata   -4  rota  4759 mm
   +2870 ms SAG      D/C/E/F 100  94  88  96  komut 1000/-105  yon   -102 rota    -99 hata   -3  rota  4756 mm
   +2882 ms SAG      D/C/E/F 100  93  85  90  komut 1000/-105  yon   -104 rota   -103 hata   -1  rota  4752 mm
   +2892 ms SAG      D/C/E/F  98  91  88  86  komut 1000/   0  yon   -106 rota   -103 hata   -3  rota  4752 mm
   +2904 ms SAG      D/C/E/F 100  91  90  99  komut 1000/   0  yon   -108 rota   -109 hata   +2  rota  4748 mm
   +2914 ms SAG      D/C/E/F  94  94  86  91  komut 1000/   0  yon   -110 rota   -115 hata   +5  rota  4744 mm
   +2924 ms SAG      D/C/E/F  95  92  90  96  komut 1000/   0  yon   -112 rota   -115 hata   +3  rota  4744 mm
   +2935 ms SAG      D/C/E/F 100  96  93  90  komut 1000/   0  yon   -115 rota   -116 hata   +1  rota  4744 mm
   +2947 ms SAG      D/C/E/F  94  93  91  88  komut 1000/-105  yon   -117 rota   -115 hata   -2  rota  4744 mm
   +2957 ms SAG      D/C/E/F  95  97  97  96  komut 1000/   0  yon   -120 rota   -116 hata   -4  rota  4744 mm
   +2969 ms SAG      D/C/E/F 100  95  93  87  komut 1000/-300  yon   -122 rota   -115 hata   -7  rota  4744 mm
   +2980 ms SAG      D/C/E/F  92  93  96  91  komut 1000/-300  yon   -125 rota   -126 hata   +0  rota  4738 mm
   +2991 ms SAG      D/C/E/F  95  97  94  94  komut 1000/-300  yon   -128 rota   -129 hata   +1  rota  4736 mm
   +3001 ms SAG      D/C/E/F  89  94  97 100  komut 1000/-300  yon   -131 rota   -130 hata   -1  rota  4736 mm
   +3011 ms SAG      D/C/E/F  99  96  98  87  komut 1000/-300  yon   -133 rota   -133 hata   -1  rota  4734 mm
   +3021 ms SAG      D/C/E/F  90  95  96  97  komut 1000/-300  yon   -136 rota   -137 hata   +1  rota  4732 mm
   +3031 ms SAG      D/C/E/F  94  95 100  95  komut 1000/   0  yon   -139 rota   -144 hata   +5  rota  4728 mm
   +3041 ms SAG      D/C/E/F  93  95  96  90  komut 1000/   0  yon   -141 rota   -144 hata   +3  rota  4728 mm
   +3052 ms SAG      D/C/E/F  89  94  98  99  komut 1000/   0  yon   -144 rota   -144 hata   -0  rota  4728 mm
   +3063 ms SAG      D/C/E/F  95  96  94  86  komut 1000/   0  yon   -147 rota   -144 hata   -4  rota  4728 mm
   +3075 ms SAG      D/C/E/F  90  97  98  93  komut 1000/   0  yon   -150 rota   -149 hata   -2  rota  4725 mm
   +3085 ms SAG      D/C/E/F  95  96  97  94  komut 1000/   0  yon   -153 rota   -154 hata   +1  rota  4722 mm
   +3095 ms SAG      D/C/E/F  93  95  98  90  komut 1000/   0  yon   -156 rota   -157 hata   +1  rota  4720 mm
   +3106 ms SAG      D/C/E/F  96  95 100  97  komut 1000/-300  yon   -159 rota   -157 hata   -2  rota  4720 mm
   +3116 ms SAG      D/C/E/F  94  92  97  94  komut 1000/-300  yon   -162 rota   -162 hata   -0  rota  4717 mm
   +3126 ms SAG      D/C/E/F  96  93  98  91  komut 1000/-300  yon   -165 rota   -168 hata   +3  rota  4712 mm
   +3136 ms SAG      D/C/E/F  95  92  95  88  komut 1000/-300  yon   -168 rota   -171 hata   +3  rota  4709 mm
   +3147 ms SAG      D/C/E/F  98  91  94  39  komut 1000/ 600  yon   -171 rota   -174 hata   +3  rota  4704 mm
   +3158 ms SAG      D/C/E/F  98  91  95   0  komut 1000/ 600  yon   -175 rota   -176 hata   +2  rota  4669 mm
   +3168 ms SAG      D/C/E/F  95  88  92  15  komut 1000/ 600  yon   -178 rota   -179 hata   +1  rota  4641 mm
   +3179 ms SAG      D/C/E/F  95  88  91  73  komut 1000/ 600  yon   -181 rota   -178 hata   -4  rota  4606 mm
   +3190 ms SAG      D/C/E/F  95  88  91  91  komut 1000/ 600  yon   -184 rota   -178 hata   -6  rota  4591 mm
   +3200 ms SAG      D/C/E/F  96  88  81  93  komut 1000/ 600  yon   -188 rota   -178 hata   -9  rota  4585 mm
   +3219 ms SAG      D/C/E/F  96  87  81  91  komut 1000/ 600  yon   -189 rota   -178 hata  -11  rota  4582 mm
   +3225 ms SAG      D/C/E/F  99  89   0  88  komut 1000/-105  yon   -193 rota   -178 hata  -15  rota  4571 mm
   +3235 ms SAG_BIT  D/C/E/F 100  88  50  87  komut    0/1000  yon   -196 rota   -178 hata  -18  rota  4566 mm
   +3246 ms T        D/C/E/F  98  86  79  88  komut    0/1000  yon   -198 rota   -178 hata  -20  rota  4560 mm
   +3256 ms T        D/C/E/F  95  72  81  84  komut    0/1000  yon   -199 rota   -178 hata  -21  rota  4554 mm
   +3269 ms T        D/C/E/F  97  35  86  90  komut  679/1000  yon   -201 rota   -178 hata  -22  rota  4546 mm
   +3282 ms T        D/C/E/F  98   0  84  92  komut  592/1000  yon   -201 rota   -178 hata  -23  rota  4542 mm
   +3292 ms T        D/C/E/F  96   0  85  89  komut  687/1000  yon   -201 rota   -178 hata  -23  rota  4538 mm
   +3303 ms T        D/C/E/F 100   0  86  90  komut  723/1000  yon   -200 rota   -178 hata  -22  rota  4532 mm
   +3315 ms T        D/C/E/F  94   0  84  86  komut  741/1000  yon   -199 rota   -178 hata  -21  rota  4523 mm
   +3327 ms T        D/C/E/F  96   0  83  89  komut  753/1000  yon   -198 rota   -178 hata  -21  rota  4517 mm
   +3339 ms T        D/C/E/F 100   0  84  89  komut  759/1000  yon   -197 rota   -178 hata  -19  rota  4508 mm
   +3351 ms T        D/C/E/F  93   0  86  87  komut  772/1000  yon   -196 rota   -178 hata  -18  rota  4502 mm
   +3362 ms T        D/C/E/F  92   0  85  89  komut  768/1000  yon   -195 rota   -178 hata  -17  rota  4497 mm
   +3374 ms T        D/C/E/F  97   0  86  90  komut  750/1000  yon   -194 rota   -179 hata  -15  rota  4487 mm
   +3386 ms T        D/C/E/F  92   0  87  91  komut  728/1000  yon   -193 rota   -179 hata  -14  rota  4481 mm
   +3397 ms T        D/C/E/F  96   3  88  90  komut  727/1000  yon   -192 rota   -180 hata  -13  rota  4473 mm
   +3409 ms T        D/C/E/F  93   5  87  89  komut  739/1000  yon   -191 rota   -180 hata  -11  rota  4462 mm
   +3421 ms T        D/C/E/F  93   7  88  88  komut  750/1000  yon   -191 rota   -180 hata  -10  rota  4455 mm
   +3434 ms T        D/C/E/F  95   8  92  89  komut  729/1000  yon   -190 rota   -180 hata  -10  rota  4445 mm
   +3446 ms T        D/C/E/F  98  15  93  89  komut  770/1000  yon   -189 rota   -180 hata   -9  rota  4439 mm
   +3458 ms T        D/C/E/F  81  20  92  87  komut  679/1000  yon   -188 rota   -179 hata   -9  rota  4430 mm
   +3467 ms SOL_BAS  D/C/E/F  26  24  92  88  komut -800/1000  yon   -187 rota   -179 hata   -9  rota  4424 mm
   +3477 ms SOL      D/C/E/F   0  18  92  87  komut -800/1000  yon   -186 rota   -178 hata   -8  rota  4416 mm
   +3488 ms SOL      D/C/E/F  17   0  92  87  komut -800/1000  yon   -186 rota   -178 hata   -7  rota  4407 mm
   +3500 ms SOL      D/C/E/F  69   1  91  87  komut -800/1000  yon   -184 rota   -178 hata   -6  rota  4401 mm
   +3510 ms SOL      D/C/E/F  91  49  91  89  komut -800/1000  yon   -183 rota   -178 hata   -5  rota  4397 mm
   +3520 ms SOL      D/C/E/F  95  93  89  91  komut -300/1000  yon   -182 rota   -178 hata   -4  rota  4393 mm
   +3532 ms SOL      D/C/E/F 100  98  90  89  komut -300/1000  yon   -180 rota   -178 hata   -2  rota  4389 mm
   +3542 ms SOL      D/C/E/F 100  99  95  87  komut -300/1000  yon   -178 rota   -177 hata   -1  rota  4386 mm
   +3554 ms SOL      D/C/E/F 100 100  95  84  komut -300/1000  yon   -176 rota   -177 hata   +1  rota  4381 mm
   +3565 ms SOL      D/C/E/F 100  99  99  92  komut -300/1000  yon   -173 rota   -176 hata   +3  rota  4378 mm
   +3575 ms SOL      D/C/E/F 100  96  96  87  komut -300/1000  yon   -171 rota   -175 hata   +4  rota  4374 mm
   +3586 ms SOL      D/C/E/F  96  94  97  94  komut -300/1000  yon   -168 rota   -173 hata   +4  rota  4370 mm
   +3597 ms SOL      D/C/E/F 100  97  97  89  komut    0/1000  yon   -166 rota   -170 hata   +4  rota  4367 mm
   +3608 ms SOL      D/C/E/F 100  91  97  87  komut    0/1000  yon   -163 rota   -162 hata   -0  rota  4360 mm
   +3618 ms SOL      D/C/E/F  97  90  94  89  komut    0/1000  yon   -160 rota   -162 hata   +2  rota  4360 mm
   +3628 ms SOL      D/C/E/F  98  92  95  91  komut    0/1000  yon   -157 rota   -162 hata   +5  rota  4360 mm
   +3638 ms SOL      D/C/E/F  97  88  93  88  komut    0/1000  yon   -155 rota   -157 hata   +1  rota  4356 mm
   +3650 ms SOL      D/C/E/F 100  87  91  89  komut    0/1000  yon   -152 rota   -150 hata   -2  rota  4352 mm
   +3660 ms SOL      D/C/E/F  98  88  90  90  komut    0/1000  yon   -150 rota   -150 hata   +0  rota  4352 mm
   +3670 ms SOL      D/C/E/F  95  84  91  91  komut    0/1000  yon   -147 rota   -148 hata   +1  rota  4351 mm
   +3681 ms SOL      D/C/E/F 100  85  88  90  komut -300/1000  yon   -144 rota   -141 hata   -3  rota  4347 mm
   +3692 ms SOL      D/C/E/F  92  84  87  90  komut -300/1000  yon   -142 rota   -136 hata   -6  rota  4344 mm
   +3704 ms SOL      D/C/E/F 100  84  86  88  komut -300/1000  yon   -139 rota   -136 hata   -2  rota  4344 mm
   +3714 ms SOL      D/C/E/F  85  83  86  89  komut -300/1000  yon   -135 rota   -135 hata   +0  rota  4344 mm
   +3725 ms SOL      D/C/E/F  38  85  85  88  komut -300/1000  yon   -131 rota   -135 hata   +3  rota  4344 mm
   +3735 ms SOL      D/C/E/F   0  83  86  90  komut  600/1000  yon   -128 rota   -134 hata   +5  rota  4343 mm
   +3745 ms SOL      D/C/E/F   0  83  87  88  komut  600/1000  yon   -125 rota   -126 hata   +1  rota  4339 mm
   +3756 ms SOL      D/C/E/F  20  84  84  88  komut  600/1000  yon   -122 rota   -121 hata   -0  rota  4336 mm
   +3766 ms SOL      D/C/E/F  71  83  86  90  komut  600/1000  yon   -118 rota   -121 hata   +3  rota  4336 mm
   +3777 ms SOL      D/C/E/F  97  82  86  88  komut  600/1000  yon   -115 rota   -116 hata   +1  rota  4333 mm
   +3782 ms SOL      D/C/E/F  97  53  86  91  komut  600/1000  yon   -114 rota   -112 hata   -2  rota  4331 mm
   +3792 ms SOL_BIT  D/C/E/F  96  16  85  89  komut 1000/ 997  yon   -112 rota   -107 hata   -4  rota  4328 mm
   +3802 ms T        D/C/E/F  87   0  77  80  komut  613/1000  yon   -110 rota   -108 hata   -2  rota  4328 mm
   +3813 ms T        D/C/E/F  85   0  78  82  komut  868/1000  yon   -108 rota   -108 hata   -0  rota  4328 mm
   +3827 ms T        D/C/E/F  92   0  81  87  komut  847/1000  yon   -106 rota   -107 hata   +2  rota  4328 mm
   +3840 ms T        D/C/E/F  93   0  81  86  komut  797/1000  yon   -104 rota   -108 hata   +3  rota  4328 mm
   +3851 ms T        D/C/E/F  94   2  84  87  komut  767/1000  yon   -103 rota   -108 hata   +5  rota  4328 mm
   +3862 ms T        D/C/E/F  93   5  86  87  komut  790/1000  yon   -102 rota    -98 hata   -4  rota  4320 mm
   +3874 ms T        D/C/E/F  96  11  88  87  komut  825/1000  yon   -101 rota    -98 hata   -3  rota  4320 mm
   +3886 ms T        D/C/E/F  97  21  87  85  komut  866/1000  yon   -100 rota    -98 hata   -2  rota  4320 mm
   +3896 ms T        D/C/E/F  97  28  89  85  komut  878/1000  yon    -99 rota    -98 hata   -1  rota  4320 mm
   +3908 ms T        D/C/E/F  98  50  88  85  komut  979/1000  yon    -98 rota    -96 hata   -1  rota  4318 mm
   +3920 ms T        D/C/E/F  96  65  90  90  komut 1000/ 956  yon    -97 rota    -91 hata   -5  rota  4311 mm
   +3932 ms T        D/C/E/F  98  73  89  87  komut 1000/ 968  yon    -96 rota    -88 hata   -8  rota  4303 mm
   +3943 ms T        D/C/E/F  96  80  90  90  komut 1000/ 975  yon    -95 rota    -87 hata   -9  rota  4294 mm
   +3955 ms T        D/C/E/F  95  83  90  91  komut 1000/ 983  yon    -95 rota    -87 hata   -8  rota  4284 mm
   +3965 ms T        D/C/E/F  96  84  88  89  komut 1000/ 961  yon    -95 rota    -87 hata   -8  rota  4276 mm
   +3977 ms T        D/C/E/F  94  84  88  91  komut 1000/ 965  yon    -94 rota    -87 hata   -8  rota  4269 mm
   +3987 ms T        D/C/E/F  95  85  86  90  komut 1000/ 985  yon    -94 rota    -87 hata   -7  rota  4260 mm
   +3997 ms T        D/C/E/F  94  86  87  91  komut 1000/ 988  yon    -94 rota    -87 hata   -7  rota  4254 mm
   +4009 ms T        D/C/E/F  93  85  85  89  komut 1000/ 990  yon    -94 rota    -88 hata   -7  rota  4242 mm
   +4020 ms T        D/C/E/F  93  85  85  90  komut  998/1000  yon    -94 rota    -88 hata   -6  rota  4234 mm
   +4032 ms T        D/C/E/F  92  85  85  91  komut  984/1000  yon    -94 rota    -88 hata   -6  rota  4226 mm
   +4044 ms T        D/C/E/F  92  81  88  91  komut  962/1000  yon    -94 rota    -88 hata   -6  rota  4214 mm
   +4056 ms T        D/C/E/F  93  78  91  90  komut  916/1000  yon    -94 rota    -88 hata   -6  rota  4206 mm
   +4067 ms T        D/C/E/F  93  76  92  90  komut  917/1000  yon    -94 rota    -88 hata   -6  rota  4196 mm
   +4080 ms T        D/C/E/F  94  70  91  88  komut  908/1000  yon    -94 rota    -88 hata   -6  rota  4185 mm
   +4091 ms T        D/C/E/F  93  62  90  89  komut  883/1000  yon    -94 rota    -88 hata   -6  rota  4174 mm
   +4118 ms T        D/C/E/F  94  32  91  87  komut  744/1000  yon    -94 rota    -88 hata   -6  rota  4163 mm
   +4128 ms T        D/C/E/F  86   0  88  81  komut  526/1000  yon    -93 rota    -88 hata   -6  rota  4145 mm
   +4139 ms T        D/C/E/F  41  22  89  91  komut  259/1000  yon    -93 rota    -88 hata   -5  rota  4135 mm
   +4143 ms SOL_BAS  D/C/E/F   0  67  89  91  komut -800/1000  yon    -93 rota    -88 hata   -5  rota  4131 mm
   +4153 ms SOL      D/C/E/F   0  81  87  90  komut -800/1000  yon    -93 rota    -88 hata   -5  rota  4123 mm
   +4165 ms SOL      D/C/E/F  25  81  83  85  komut -800/1000  yon    -92 rota    -88 hata   -4  rota  4117 mm
   +4175 ms SOL      D/C/E/F  65  87  88  90  komut -800/1000  yon    -91 rota    -88 hata   -3  rota  4111 mm
   +4185 ms SOL      D/C/E/F  93  86  87  91  komut -800/1000  yon    -90 rota    -88 hata   -2  rota  4107 mm
   +4195 ms SOL      D/C/E/F  98  86  88  91  komut    0/1000  yon    -89 rota    -88 hata   -1  rota  4102 mm
   +4205 ms SOL      D/C/E/F 100  89  88  91  komut    0/1000  yon    -87 rota    -87 hata   -0  rota  4099 mm
   +4215 ms SOL      D/C/E/F  98  88  87  90  komut    0/1000  yon    -86 rota    -86 hata   +0  rota  4094 mm
   +4225 ms SOL      D/C/E/F 100  88  90  93  komut    0/1000  yon    -83 rota    -84 hata   +1  rota  4092 mm
   +4237 ms SOL      D/C/E/F  99  87  87  90  komut    0/1000  yon    -81 rota    -82 hata   +1  rota  4087 mm
   +4247 ms SOL      D/C/E/F  96  85  87  92  komut    0/1000  yon    -78 rota    -78 hata   -1  rota  4081 mm
   +4260 ms SOL      D/C/E/F 100  88  89  92  komut    0/1000  yon    -75 rota    -73 hata   -2  rota  4076 mm
   +4271 ms SOL      D/C/E/F  95  85  88  91  komut    0/1000  yon    -72 rota    -69 hata   -4  rota  4072 mm
   +4282 ms SOL      D/C/E/F 100  89  87  90  komut    0/1000  yon    -70 rota    -69 hata   -1  rota  4072 mm
   +4294 ms SOL      D/C/E/F  89  88  87  92  komut    0/1000  yon    -67 rota    -65 hata   -2  rota  4068 mm
   +4304 ms SOL      D/C/E/F  54  88  87  90  komut    0/1000  yon    -64 rota    -61 hata   -3  rota  4066 mm
   +4314 ms SOL      D/C/E/F   0  92  89  92  komut    0/1000  yon    -61 rota    -60 hata   -2  rota  4064 mm
   +4324 ms SOL      D/C/E/F   0  89  88  90  komut    0/1000  yon    -59 rota    -59 hata   +1  rota  4064 mm
   +4336 ms SOL      D/C/E/F  10  89  91  92  komut    0/1000  yon    -56 rota    -54 hata   -2  rota  4060 mm
   +4346 ms SOL      D/C/E/F  46  95  91  93  komut    0/1000  yon    -53 rota    -50 hata   -4  rota  4056 mm
   +4358 ms SOL      D/C/E/F  86  94  91  92  komut    0/1000  yon    -50 rota    -50 hata   -0  rota  4056 mm
   +4369 ms SOL      D/C/E/F 100  92  93  90  komut    0/1000  yon    -47 rota    -47 hata   -0  rota  4054 mm
   +4381 ms SOL      D/C/E/F 100  62  94  90  komut    0/1000  yon    -44 rota    -43 hata   -1  rota  4050 mm
   +4390 ms SOL      D/C/E/F 100  19  95  90  komut    0/1000  yon    -42 rota    -40 hata   -2  rota  4046 mm
   +4403 ms SOL_BIT  D/C/E/F  97   0  95  90  komut 1000/ 180  yon    -37 rota    -35 hata   -2  rota  4040 mm
   +4414 ms T        D/C/E/F  98  18  92  85  komut 1000/ 180  yon    -34 rota    -33 hata   -1  rota  4037 mm
   +4424 ms T        D/C/E/F  92  68  90  89  komut 1000/ 180  yon    -32 rota    -32 hata   +0  rota  4033 mm
   +4434 ms T        D/C/E/F  98  91  68  85  komut 1000/ 596  yon    -29 rota    -30 hata   +1  rota  4029 mm
   +4446 ms T        D/C/E/F  91  95   0  88  komut 1000/ 400  yon    -27 rota    -29 hata   +2  rota  4025 mm
   +4458 ms T        D/C/E/F  98  97   0  94  komut 1000/ 474  yon    -26 rota    -28 hata   +2  rota  4017 mm
   +4470 ms T        D/C/E/F  92  97   7  94  komut 1000/ 654  yon    -26 rota    -28 hata   +2  rota  4012 mm
   +4483 ms T        D/C/E/F  98  98  16  91  komut 1000/ 740  yon    -27 rota    -28 hata   +1  rota  4005 mm
   +4494 ms T        D/C/E/F  92  97  17  95  komut 1000/ 762  yon    -27 rota    -28 hata   +1  rota  3999 mm
   +4505 ms T        D/C/E/F  94  96  11  96  komut 1000/ 762  yon    -28 rota    -28 hata   -0  rota  3993 mm
   +4516 ms T        D/C/E/F  95  97   4  92  komut 1000/ 708  yon    -29 rota    -28 hata   -1  rota  3986 mm
   +4527 ms T        D/C/E/F  95  95   0  94  komut 1000/ 744  yon    -30 rota    -29 hata   -2  rota  3980 mm
   +4538 ms T        D/C/E/F  95  95   0  89  komut 1000/ 721  yon    -32 rota    -29 hata   -3  rota  3974 mm
   +4551 ms T        D/C/E/F  96  94   0  91  komut 1000/ 685  yon    -33 rota    -29 hata   -4  rota  3967 mm
   +4563 ms T        D/C/E/F  96  90   5  85  komut 1000/ 724  yon    -33 rota    -29 hata   -4  rota  3958 mm
   +4575 ms T        D/C/E/F  96  90  13  85  komut 1000/ 769  yon    -34 rota    -29 hata   -5  rota  3952 mm
   +4586 ms T        D/C/E/F  97  89  20  88  komut 1000/ 829  yon    -35 rota    -29 hata   -6  rota  3944 mm
   +4598 ms T        D/C/E/F  95  88  29  87  komut 1000/ 858  yon    -36 rota    -29 hata   -7  rota  3937 mm
   +4609 ms T        D/C/E/F  95  85  56  88  komut 1000/ 997  yon    -36 rota    -29 hata   -7  rota  3931 mm
   +4621 ms T        D/C/E/F  98  83  68  86  komut  957/1000  yon    -37 rota    -29 hata   -8  rota  3924 mm
   +4632 ms T        D/C/E/F  96  80  76  85  komut  947/1000  yon    -38 rota    -29 hata   -9  rota  3916 mm
   +4645 ms T        D/C/E/F  90  71  75  79  komut 1000/ 992  yon    -38 rota    -28 hata   -9  rota  3910 mm
   +4655 ms T        D/C/E/F  78  59  64  67  komut 1000/ 854  yon    -38 rota    -28 hata   -9  rota  3905 mm
   +4667 ms T        D/C/E/F  64  47  42  56  komut 1000/ 906  yon    -37 rota    -28 hata   -9  rota  3898 mm
   +4679 ms T        D/C/E/F  46  36  33  40  komut  976/1000  yon    -37 rota    -28 hata   -9  rota  3890 mm
   +4690 ms T        D/C/E/F  38  24  26  35  komut 1000/ 988  yon    -37 rota    -28 hata   -8  rota  3882 mm
   +4703 ms T        D/C/E/F  33  20  19  32  komut 1000/1000  yon    -36 rota    -28 hata   -7  rota  3871 mm
   +4707 ms K        D/C/E/F  27  20  10  29  komut 1000/1000  yon    -35 rota    -29 hata   -7  rota  3867 mm
   +4717 ms K        D/C/E/F  25  17   2  27  komut 1000/1000  yon    -35 rota    -29 hata   -6  rota  3859 mm
   +4728 ms K        D/C/E/F  21  11   0  24  komut 1000/1000  yon    -33 rota    -29 hata   -4  rota  3851 mm
   +4738 ms K        D/C/E/F  19   8   0  21  komut 1000/1000  yon    -32 rota    -29 hata   -3  rota  3843 mm
   +4748 ms K        D/C/E/F  16   7   0  18  komut 1000/1000  yon    -31 rota    -29 hata   -2  rota  3835 mm
   +4759 ms K        D/C/E/F  15   7   0  16  komut 1000/1000  yon    -30 rota    -29 hata   -0  rota  3826 mm
   +4770 ms K        D/C/E/F  15   7   0  14  komut 1000/1000  yon    -28 rota    -29 hata   +1  rota  3817 mm
   +4780 ms K        D/C/E/F  14   7   0  12  komut 1000/1000  yon    -27 rota    -29 hata   +2  rota  3807 mm
   +4790 ms K        D/C/E/F  11   7   0   8  komut 1000/1000  yon    -26 rota    -29 hata   +3  rota  3797 mm
   +4800 ms K        D/C/E/F   8   7   0   5  komut 1000/1000  yon    -25 rota    -29 hata   +4  rota  3789 mm
   +4810 ms K        D/C/E/F   7   7   1   3  komut 1000/1000  yon    -24 rota    -28 hata   +4  rota  3780 mm
   +4820 ms K        D/C/E/F   5   7   0   0  komut 1000/1000  yon    -24 rota    -28 hata   +4  rota  3771 mm
   +4830 ms K        D/C/E/F   4   6   0   0  komut 1000/1000  yon    -24 rota    -28 hata   +4  rota  3762 mm
   +4840 ms K        D/C/E/F   3   6   0   0  komut 1000/1000  yon    -24 rota    -28 hata   +4  rota  3752 mm
   +4851 ms T        D/C/E/F   2   5   0   0  komut 1000/1000  yon    -24 rota    -28 hata   +4  rota  3742 mm
   +4864 ms T        D/C/E/F   1   5   0   0  komut 1000/1000  yon    -25 rota    -28 hata   +3  rota  3730 mm
   +4876 ms T        D/C/E/F   1   1   0   0  komut 1000/1000  yon    -26 rota    -29 hata   +3  rota  3720 mm
   +4886 ms T        D/C/E/F   0   0   0   0  komut 1000/1000  yon    -27 rota    -29 hata   +2  rota  3712 mm
   +4898 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    -28 rota    -29 hata   +1  rota  3700 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  812 |  3.5 /  1.0 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  821 |  3.8 /  1.3 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  742 |  8.3 /  2.0 |  3.7 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.17 | SOL |  +75 |  386 | 10 L90C (-10) | kose | 25/69/77/85
  2.32 | SAG |  -81 |  342 | 9 R90C (-8) | kose | 92/90/49/2
  2.97 | SAG |  -75 |  325 | 8 R90C (+15) | kose | 99/96/78/1
  4.03 | SOL |  +78 |  360 | 7 L90C (-23) | kose | 7/80/93/86
  4.63 | SOL |  +28 |  179 | 6 GAP (-29) | duzeltme | 24/84/87/89
  5.07 | SAG |  -29 |  205 | 6 GAP (+248) | duzeltme | 99/86/84/3
  5.31 | SOL |  +76 |  355 | 5 L90C (-75) | kose | 0/10/94/89
  5.89 | SOL |  +62 |  295 | 5 L90C (+157) | kose | 14/38/100/92
  6.71 | SAG |  -59 |  287 | 3 R60S (-21) | kose | 87/85/67/3
  7.25 | SOL |  +23 |  163 | 2 R90S (-114) | ters_kipirti | 25/100/99/90
  7.97 | SAG |  -91 |  425 | 2 R90S (-20) | kose | 98/89/85/11
  8.46 | SOL |  +43 |  216 | 2 R90S (+117) | TERS | 7/80/83/87
  9.03 | SAG | -144 |  582 | 1 L90S (+40) | TERS | 93/86/85/21
 10.33 | SAG | -103 |  472 | 1 L90S (+117) | TERS | 98/70/70/2
 11.04 | SOL |  +76 |  325 | 2 R90S (+116) | TERS | 26/24/92/88
 11.71 | SOL |  +56 |  260 | 3 R60S (+103) | TERS | 0/67/89/91

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 16 tetik, 4 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.17 | Sol | 25 | 69 | Yay | S viraj sonu |
| 2 | 2.32 | Sağ | 2 | 49 | Keskin | S viraj 2 |
| 3 | 2.97 | Sağ | 1 | 78 | Yay | S viraj 1 |
| 4 | 4.03 | Sol | 7 | 80 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.63 | Sol | 24 | 84 | Yay | kesikli bölüm |
| 6 | 5.07 | Sağ | 3 | 84 | Yay | kesikli bölüm |
| 7 | 5.31 | Sol | 0 | 10 | Keskin | sağ üst yuvarlak köşe |
| 8 | 5.89 | Sol | 14 | 38 | Keskin | sağ üst yuvarlak köşe |
| 9 | 6.71 | Sağ | 3 | 67 | Yay | çapraz başlangıcı |
| 10 | 7.25 | Sol | 25 | 100 | Yay | iç basamak |
| 11 | 7.97 | Sağ | 11 | 85 | Yay | iç basamak |
| 12 | 8.46 | Sol | 7 | 80 | Yay | iç basamak |
| 13 | 9.03 | Sağ | 21 | 85 | Yay | üst kenar sonu köşesi |
| 14 | 10.33 | Sağ | 2 | 70 | Yay | üst kenar sonu köşesi |
| 15 | 11.04 | Sol | 26 | 24 | Keskin | iç basamak |
| 16 | 11.71 | Sol | 0 | 67 | Yay | çapraz başlangıcı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.16 | Sağ | 42 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.07 | 0.16 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.10 | 1.10 | Sol | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.12 | 1.13 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.16 | 1.17 | Sol | 25 | altı | S viraj sonu | 1.17 sn dönüş başladı (okuma 25), 75° / 386 ms |
| 1.19 | 1.22 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.20 | 1.23 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.46 | 1.47 | Sol | 26 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.65 | 1.67 | Sol | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.25 | 2.29 | Sağ | 60 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.31 | 2.31 | Sağ | 44 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.34 | 2.34 | Sağ | 43 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.37 | 2.38 | Sol | 64 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.58 | 2.58 | Sağ | 47 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.61 | 2.61 | Sağ | 28 | altı | S viraj 1 | Yeni dönüş yok |
| 2.90 | 2.91 | Sağ | 60 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 2.96 | 2.96 | Sağ | 40 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 2.99 | 2.99 | Sağ | 42 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.22 | 3.22 | Sağ | 16 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.24 | 3.25 | Sağ | 12 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.03 | 4.03 | Sol | 53 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.06 | 4.06 | Sol | 38 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.31 | 4.32 | Sol | 28 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.35 | 4.35 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.60 | 4.66 | Sol | 10 | altı | kesikli bölüm | 4.63 sn dönüş başladı (okuma 24), 28° / 179 ms |
| 5.06 | 5.06 | Sağ | 50 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.10 | 5.18 | Sağ | 9 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.21 | 5.22 | Sağ | 17 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.31 | 5.31 | Sol | 35 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.33 | 5.33 | Sol | 9 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.59 | 5.60 | Sol | 35 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.62 | 5.64 | Sol | 15 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.88 | 5.89 | Sol | 14 | altı | sağ üst yuvarlak köşe | 5.89 sn dönüş başladı (okuma 14), 62° / 295 ms |
| 5.92 | 5.92 | Sol | 45 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.10 | 6.12 | Sol | 12 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.73 | 6.74 | Sağ | 17 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.90 | 6.91 | Sağ | 36 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.95 | 6.96 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.24 | 7.25 | Sol | 10 | altı | iç basamak | 7.25 sn dönüş başladı (okuma 25), 23° / 163 ms, keskin köşe |
| 7.34 | 7.35 | Sol | 18 | altı | iç basamak | Yeni dönüş yok |
| 7.36 | 7.36 | Sağ | 22 | altı | iç basamak | Yeni dönüş yok |
| 7.38 | 7.38 | Sağ | 32 | altı | iç basamak | Yeni dönüş yok |
| 7.96 | 7.97 | Sağ | 11 | altı | iç basamak | 7.97 sn dönüş başladı (okuma 11), 91° / 425 ms, keskin köşe |
| 7.99 | 8.00 | Sağ | 10 | altı | iç basamak | Yeni dönüş yok |
| 8.12 | 8.12 | Sol | 60 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.14 | 8.14 | Sol | 17 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.33 | 8.33 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.36 | 8.36 | Sağ | 69 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.48 | 8.48 | Sol | 68 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.58 | 8.59 | Sol | 14 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.62 | 8.62 | Sol | 27 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.02 | 9.03 | Sağ | 21 | altı | üst kenar sonu köşesi | 9.03 sn dönüş başladı (okuma 21), 144° / 582 ms, keskin köşe |
| 9.06 | 9.07 | Sağ | 24 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.54 | 9.54 | Sağ | 35 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 9.56 | 9.57 | Sağ | 10 | altı | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 10.29 | 10.29 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.32 | 10.32 | Sağ | 54 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.35 | 10.35 | Sağ | 60 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.72 | 10.72 | Sağ | 39 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.74 | 10.75 | Sağ | 15 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 11.04 | 11.04 | Sol | 26 | altı | iç basamak | 11.04 sn dönüş başladı (okuma 26), 76° / 325 ms, keskin köşe |
| 11.06 | 11.07 | Sol | 17 | altı | iç basamak sonrası | Yeni dönüş yok |
| 11.29 | 11.29 | Sol | 38 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 11.32 | 11.34 | Sol | 20 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 11.71 | 11.71 | Sol | 41 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 11.73 | 11.74 | Sol | 25 | altı | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 11.87 | 11.87 | Sol | 54 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 11.90 | 11.91 | Sol | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 12.22 | 12.36 | Sağ | 8 | altı | çapraz sonu sonrası | Kavşak |
| 12.24 | 12.37 | Sol | 8 | altı | çapraz sonu sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.3, 8 R90C 2.9, 7 L90C 4.1, 6 GAP 4.7, 5 L90C 5.5, 4 L60S 6.0, 3 R60S 6.7, 2 R90S 8.1, 1 L90S 8.5, 34 L90S 9.3

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu4_kart.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu4_donusler.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu4_genel.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu4_yon.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu4_olay1.png
