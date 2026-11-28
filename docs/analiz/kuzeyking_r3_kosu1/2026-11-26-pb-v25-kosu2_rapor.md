# Kosu analizi: 2026-11-26-pb-v25-kosu2

Kaynak: YOGUN bellek kaydi (2508 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 27.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 87, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 5.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3649 / 14096 mm ilerledi).
Son durum: DUR. Donus 34 (kose 9, duzlukte duzeltme 8, kavsakta 0, ters taraf kipirtisi 1, TERS 13), donuslerde toplam 10.5 sn. Ani teker komut degisimi 119 (4.4/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (1.04 - 27.21 sn)
Yer: rota 544 mm: onceki eleman 34 R90S (576 mm geride), sonraki 1 R90S (40 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan +90 derece farkli
- geri girdigi yer: rota 2744 mm, eleman 6 GAP'den 140 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 32 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SOL dondu (+89 derece, 412 ms); burada beklenen eleman 1 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 25/42/81/77
- olaydan once cizgi: -56 ms robotun SAGINDA 6 mm, -44 ms robotun SAGINDA 6 mm, -34 ms robotun SAGINDA 5 mm, -23 ms robotun SAGINDA 7 mm, -12 ms robotun SAGINDA 5 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SAG tarafindaydi ama robot SOL dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -115 ms T        D/C/E/F  92  82  88  86  komut  988/ 971  yon     +2 rota     +1 hata   +0  rota   536 mm
    -104 ms T        D/C/E/F  94  82  86  86  komut  993/ 966  yon     +2 rota     +1 hata   +0  rota   536 mm
     -93 ms T        D/C/E/F  94  83  85  87  komut  985/ 974  yon     +2 rota     +1 hata   +0  rota   536 mm
     -81 ms T        D/C/E/F  93  81  80  87  komut  980/ 979  yon     +2 rota     +1 hata   +0  rota   536 mm
     -69 ms T        D/C/E/F  88  79  78  86  komut  987/ 972  yon     +2 rota     +1 hata   +0  rota   542 mm
     -56 ms T        D/C/E/F  91  81  77  86  komut  982/ 977  yon     +2 rota     +1 hata   +0  rota   544 mm
     -44 ms T        D/C/E/F  92  79  72  86  komut 1000/ 943  yon     +2 rota     +1 hata   +0  rota   544 mm
     -34 ms T        D/C/E/F  93  80  74  87  komut 1000/ 952  yon     +2 rota     +1 hata   +0  rota   544 mm
     -23 ms T        D/C/E/F  92  80  73  86  komut  996/ 963  yon     +2 rota     +1 hata   +0  rota   544 mm
     -12 ms T        D/C/E/F  93  80  73  87  komut 1000/ 956  yon     +2 rota     +1 hata   +0  rota   544 mm
      +0 ms T        D/C/E/F  93  83  72  87  komut 1000/ 939  yon     +2 rota     +1 hata   +0  rota   544 mm
     +10 ms T        D/C/E/F  93  81  71  86  komut 1000/ 940  yon     +2 rota     +1 hata   +0  rota   544 mm
     +20 ms T        D/C/E/F  94  81  72  87  komut  996/ 963  yon     +2 rota     +1 hata   +0  rota   548 mm
     +30 ms T        D/C/E/F  95  85  73  86  komut 1000/ 948  yon     +1 rota     +1 hata   -0  rota   556 mm
     +40 ms T        D/C/E/F  94  83  75  86  komut 1000/ 958  yon     +1 rota     +1 hata   -0  rota   564 mm
     +52 ms T        D/C/E/F  96  84  74  88  komut 1000/ 954  yon     +1 rota     +1 hata   +0  rota   572 mm
     +64 ms T        D/C/E/F  94  83  75  86  komut 1000/ 956  yon     +1 rota     +1 hata   +0  rota   576 mm
     +74 ms T        D/C/E/F  96  85  76  89  komut 1000/ 956  yon     +1 rota     +1 hata   +0  rota   576 mm
     +85 ms T        D/C/E/F  95  86  77  84  komut 1000/ 953  yon     +1 rota     +1 hata   -0  rota   576 mm
     +97 ms T        D/C/E/F  95  87  78  88  komut 1000/ 956  yon     +1 rota     +1 hata   -0  rota   576 mm
    +107 ms T        D/C/E/F  96  89  80  84  komut 1000/ 957  yon     +1 rota     +1 hata   -0  rota   576 mm
    +117 ms T        D/C/E/F  96  87  80  87  komut  994/ 965  yon     +1 rota     +1 hata   -0  rota   576 mm
    +128 ms T        D/C/E/F  95  88  84  85  komut  956/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +138 ms T        D/C/E/F  95  88  84  88  komut  950/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +150 ms T        D/C/E/F  96  89  86  87  komut  966/ 993  yon     +0 rota     +1 hata   -1  rota   576 mm
    +160 ms T        D/C/E/F  96  87  88  86  komut  972/ 987  yon     +0 rota     +1 hata   -1  rota   576 mm
    +170 ms T        D/C/E/F  95  89  87  85  komut  977/ 982  yon     +0 rota     +1 hata   -1  rota   576 mm
    +183 ms T        D/C/E/F  95  87  88  86  komut  980/ 979  yon     +0 rota     +1 hata   -1  rota   576 mm
    +196 ms T        D/C/E/F  94  84  88  87  komut  986/ 973  yon     +0 rota     +1 hata   -1  rota   576 mm
    +208 ms T        D/C/E/F  93  85  89  87  komut  980/ 979  yon     +0 rota     +1 hata   -1  rota   576 mm
    +218 ms T        D/C/E/F  93  86  90  87  komut  980/ 979  yon     +0 rota     +1 hata   -1  rota   576 mm
    +228 ms T        D/C/E/F  92  86  89  87  komut  979/ 980  yon     +0 rota     +1 hata   -1  rota   576 mm
    +239 ms T        D/C/E/F  90  83  89  87  komut  943/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +251 ms T        D/C/E/F  93  84  90  87  komut  958/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +261 ms T        D/C/E/F  90  84  91  87  komut  945/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +272 ms T        D/C/E/F  92  84  90  87  komut  963/ 996  yon     +0 rota     +1 hata   -1  rota   576 mm
    +283 ms T        D/C/E/F  92  83  92  85  komut  944/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +293 ms T        D/C/E/F  91  82  92  85  komut  945/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +303 ms T        D/C/E/F  93  82  91  87  komut  953/1000  yon     +0 rota     +1 hata   -1  rota   576 mm
    +314 ms T        D/C/E/F  92  81  91  84  komut  946/1000  yon     +1 rota     +1 hata   -1  rota   576 mm
    +324 ms T        D/C/E/F  93  83  91  88  komut  966/ 993  yon     +1 rota     +1 hata   -0  rota   576 mm
    +334 ms T        D/C/E/F  92  83  91  88  komut  972/ 987  yon     +1 rota     +1 hata   -0  rota   576 mm
    +344 ms T        D/C/E/F  93  82  89  86  komut  977/ 982  yon     +1 rota     +1 hata   -0  rota   576 mm
    +356 ms T        D/C/E/F  94  82  88  87  komut  979/ 980  yon     +1 rota     +1 hata   +0  rota   576 mm
    +367 ms T        D/C/E/F  94  82  84  86  komut 1000/ 954  yon     +1 rota     +1 hata   +0  rota   576 mm
    +378 ms T        D/C/E/F  93  83  85  88  komut  987/ 972  yon     +1 rota     +1 hata   +0  rota   576 mm
    +391 ms T        D/C/E/F  73  87  85  91  komut  940/1000  yon     +1 rota     +1 hata   +0  rota   576 mm
    +401 ms T        D/C/E/F  63  83  86  91  komut  914/1000  yon     +1 rota     +1 hata   +0  rota   576 mm
    +413 ms T        D/C/E/F  89  77  88  89  komut  909/1000  yon     +1 rota     +1 hata   +0  rota   576 mm
    +423 ms T        D/C/E/F  59  53  86  81  komut  747/1000  yon     +1 rota     +1 hata   +0  rota   576 mm
    +433 ms T        D/C/E/F  59  21  86  45  komut  675/1000  yon     +1 rota     +1 hata   +0  rota   576 mm
    +444 ms T        D/C/E/F 100   3  47  69  komut  920/1000  yon     +2 rota     +1 hata   +0  rota   576 mm
    +455 ms T        D/C/E/F  95   0  66  82  komut  681/1000  yon     +2 rota     +1 hata   +1  rota   576 mm
    +466 ms T        D/C/E/F  74  16  81  78  komut  729/1000  yon     +2 rota     +1 hata   +1  rota   576 mm
    +470 ms SOL_BAS  D/C/E/F  25  42  81  77  komut -1000/1000  yon     +2 rota     +1 hata   +1  rota   576 mm
    +482 ms SOL      D/C/E/F   1  62  78  73  komut -1000/1000  yon     +2 rota     +1 hata   +1  rota   576 mm
    +492 ms SOL      D/C/E/F  21  63  74  70  komut -1000/1000  yon     +3 rota     +1 hata   +2  rota   576 mm
    +502 ms SOL      D/C/E/F  57  71  74  76  komut -1000/1000  yon     +3 rota     +1 hata   +2  rota   576 mm
    +514 ms SOL      D/C/E/F  78  71  73  72  komut    0/1000  yon     +4 rota     +1 hata   +3  rota   576 mm
    +524 ms SOL      D/C/E/F  78  70  76  78  komut    0/1000  yon     +5 rota     +1 hata   +4  rota   576 mm
    +534 ms SOL      D/C/E/F  83  76  77  74  komut    0/1000  yon     +6 rota     +1 hata   +5  rota   576 mm
    +544 ms SOL      D/C/E/F  89  78  79  78  komut    0/1000  yon     +7 rota     +1 hata   +6  rota   576 mm
    +554 ms SOL      D/C/E/F  89  77  79  79  komut    0/1000  yon     +8 rota     +1 hata   +7  rota   576 mm
    +564 ms SOL      D/C/E/F  92  82  82  79  komut    0/1000  yon    +10 rota     +1 hata   +9  rota   576 mm
    +574 ms SOL      D/C/E/F  88  83  82  81  komut    0/1000  yon    +11 rota     +1 hata  +10  rota   576 mm
    +585 ms SOL      D/C/E/F  94  85  84  83  komut    0/1000  yon    +13 rota     +1 hata  +12  rota   576 mm
    +595 ms SOL      D/C/E/F  89  87  85  83  komut    0/1000  yon    +15 rota     +1 hata  +14  rota   576 mm
    +605 ms SOL      D/C/E/F  92  87  85  81  komut    0/1000  yon    +17 rota     +1 hata  +15  rota   576 mm
    +617 ms SOL      D/C/E/F  94  92  88  82  komut    0/1000  yon    +19 rota     +1 hata  +18  rota   576 mm
    +627 ms SOL      D/C/E/F  97  93  89  82  komut    0/1000  yon    +21 rota     +1 hata  +20  rota   576 mm
    +637 ms SOL      D/C/E/F  95  93  91  84  komut    0/1000  yon    +24 rota     +0 hata  +24  rota   579 mm
    +647 ms SOL      D/C/E/F  94  95  94  82  komut    0/1000  yon    +26 rota     -0 hata  +26  rota   582 mm
    +658 ms SOL      D/C/E/F  96  96  94  82  komut    0/1000  yon    +29 rota     +1 hata  +28  rota   617 mm
    +678 ms SOL      D/C/E/F  97  97  97  84  komut    0/1000  yon    +33  (ROTADAN KOPUK)
    +689 ms SOL      D/C/E/F  93  94  95  83  komut    0/1000  yon    +36  (ROTADAN KOPUK)
    +699 ms SOL      D/C/E/F 100  96  95  84  komut    0/1000  yon    +39  (ROTADAN KOPUK)
    +709 ms SOL      D/C/E/F  94  97  98  85  komut    0/1000  yon    +42  (ROTADAN KOPUK)
    +719 ms SOL      D/C/E/F  94  96  95  82  komut    0/1000  yon    +44  (ROTADAN KOPUK)
    +729 ms SOL      D/C/E/F 100  99  97  88  komut    0/1000  yon    +47  (ROTADAN KOPUK)
    +739 ms SOL      D/C/E/F  93  92  95  85  komut    0/1000  yon    +50  (ROTADAN KOPUK)
    +749 ms SOL      D/C/E/F  99  94  93  83  komut    0/1000  yon    +53  (ROTADAN KOPUK)
    +759 ms SOL      D/C/E/F  97  92  98  87  komut    0/1000  yon    +55  (ROTADAN KOPUK)
    +770 ms SOL      D/C/E/F  95  92  96  83  komut    0/1000  yon    +58  (ROTADAN KOPUK)
    +781 ms SOL      D/C/E/F  97  90  96  85  komut    0/1000  yon    +61  (ROTADAN KOPUK)
    +792 ms SOL      D/C/E/F  98  90  97  84  komut    0/1000  yon    +64  (ROTADAN KOPUK)
    +802 ms SOL      D/C/E/F  89  91  96  85  komut    0/1000  yon    +67  (ROTADAN KOPUK)
    +812 ms SOL      D/C/E/F  49  87  94  85  komut    0/1000  yon    +71  (ROTADAN KOPUK)
    +822 ms SOL      D/C/E/F   3  86  92  84  komut    0/1000  yon    +73  (ROTADAN KOPUK)
    +833 ms SOL      D/C/E/F   4  83  93  86  komut    0/1000  yon    +77  (ROTADAN KOPUK)
    +844 ms SOL      D/C/E/F  49  84  92  85  komut    0/1000  yon    +80  (ROTADAN KOPUK)
    +854 ms SOL      D/C/E/F  92  81  91  85  komut    0/1000  yon    +83  (ROTADAN KOPUK)
    +864 ms SOL      D/C/E/F  87  76  90  86  komut    0/1000  yon    +86  (ROTADAN KOPUK)
    +872 ms SOL      D/C/E/F  80  42  90  86  komut    0/1000  yon    +88  (ROTADAN KOPUK)
    +882 ms SOL_BIT  D/C/E/F  80   0  86  83  komut 1000/ 150  yon    +91  (ROTADAN KOPUK)
    +895 ms T        D/C/E/F  64   2  85  84  komut 1000/ 150  yon    +95  (ROTADAN KOPUK)
    +905 ms T        D/C/E/F  56  45  83  82  komut 1000/ 150  yon    +98  (ROTADAN KOPUK)
    +915 ms T        D/C/E/F  80  76  63  82  komut 1000/ 150  yon   +100  (ROTADAN KOPUK)
    +925 ms T        D/C/E/F  86  78  21  84  komut 1000/ 150  yon   +102  (ROTADAN KOPUK)
    +938 ms T        D/C/E/F  88  79   0  84  komut 1000/ 355  yon   +104  (ROTADAN KOPUK)
    +949 ms T        D/C/E/F  88  79   0  86  komut 1000/ 525  yon   +105  (ROTADAN KOPUK)
    +960 ms T        D/C/E/F  87  79   4  91  komut 1000/ 640  yon   +105  (ROTADAN KOPUK)
    +972 ms T        D/C/E/F  87  74  18  81  komut 1000/ 797  yon   +105  (ROTADAN KOPUK)
    +983 ms T        D/C/E/F  87  71  22  91  komut 1000/ 864  yon   +105  (ROTADAN KOPUK)
    +995 ms T        D/C/E/F  88  71  21  83  komut 1000/ 864  yon   +104  (ROTADAN KOPUK)
   +1005 ms T        D/C/E/F  84  70  20  85  komut 1000/ 866  yon   +103  (ROTADAN KOPUK)
   +1018 ms T        D/C/E/F  89  79  14  79  komut 1000/ 735  yon   +102  (ROTADAN KOPUK)
   +1030 ms T        D/C/E/F  88  84  10  88  komut 1000/ 719  yon   +102  (ROTADAN KOPUK)
   +1040 ms T        D/C/E/F  93  85   5  82  komut 1000/ 685  yon   +101  (ROTADAN KOPUK)
   +1052 ms T        D/C/E/F  91  86   3  89  komut 1000/ 694  yon   +100  (ROTADAN KOPUK)
   +1062 ms T        D/C/E/F  95  88   1  85  komut 1000/ 697  yon   +100  (ROTADAN KOPUK)
   +1074 ms T        D/C/E/F  90  89   1  85  komut 1000/ 701  yon    +99  (ROTADAN KOPUK)
   +1087 ms T        D/C/E/F  92  92   0  86  komut 1000/ 674  yon    +98 rota    +92 hata   +6  rota  2715 mm
   +1099 ms T        D/C/E/F  93  94   0  87  komut 1000/ 680  yon    +97 rota    +92 hata   +5  rota  2708 mm
   +1109 ms T        D/C/E/F  92  95   0  85  komut 1000/ 681  yon    +96 rota    +92 hata   +4  rota  2702 mm
   +1120 ms T        D/C/E/F  91  95   2  87  komut 1000/ 705  yon    +95 rota    +92 hata   +4  rota  2696 mm
   +1130 ms T        D/C/E/F  92  95  11  85  komut 1000/ 756  yon    +94 rota    +92 hata   +2  rota  2689 mm
   +1141 ms T        D/C/E/F  92  93  22  82  komut 1000/ 827  yon    +93 rota    +92 hata   +1  rota  2682 mm
   +1152 ms T        D/C/E/F  94  93  35  84  komut 1000/ 885  yon    +92 rota    +93 hata   -1  rota  2675 mm
   +1163 ms T        D/C/E/F  92  90  52  82  komut  979/ 980  yon    +91 rota    +94 hata   -3  rota  2666 mm
   +1174 ms T        D/C/E/F  94  90  83  83  komut  865/1000  yon    +90 rota    +96 hata   -6  rota  2658 mm
   +1187 ms T        D/C/E/F  96  86  88  83  komut  866/1000  yon    +90 rota    +99 hata   -9  rota  2649 mm
   +1197 ms T        D/C/E/F  96  81  89  83  komut  874/1000  yon    +89 rota   +101 hata  -12  rota  2640 mm
   +1209 ms T        D/C/E/F  95  73  89  83  komut  866/1000  yon    +89 rota   +102 hata  -14  rota  2632 mm
   +1220 ms T        D/C/E/F  97  65  91  82  komut  812/1000  yon    +89 rota   +101 hata  -12  rota  2625 mm
   +1231 ms T        D/C/E/F  92  54  90  80  komut  825/1000  yon    +88 rota    +98 hata   -9  rota  2617 mm
   +1243 ms T        D/C/E/F  92  43  91  83  komut  768/1000  yon    +89 rota    +93 hata   -4  rota  2607 mm
   +1256 ms T        D/C/E/F  91  41  90  82  komut  795/1000  yon    +89 rota    +89 hata   -1  rota  2600 mm
   +1267 ms T        D/C/E/F  92  43  88  80  komut  867/1000  yon    +89 rota    +85 hata   +4  rota  2590 mm
   +1277 ms T        D/C/E/F  94  45  87  81  komut  897/1000  yon    +89 rota    +84 hata   +6  rota  2583 mm
   +1290 ms T        D/C/E/F  95  53  87  82  komut  904/1000  yon    +90 rota    +84 hata   +6  rota  2575 mm
   +1300 ms T        D/C/E/F  95  59  87  81  komut  994/ 965  yon    +91 rota    +84 hata   +7  rota  2569 mm
   +1312 ms T        D/C/E/F  95  69  86  82  komut  995/ 964  yon    +91 rota    +84 hata   +7  rota  2560 mm
   +1323 ms T        D/C/E/F  94  74  84  84  komut 1000/ 943  yon    +92 rota    +86 hata   +6  rota  2551 mm
   +1334 ms T        D/C/E/F  95  78  84  83  komut 1000/ 939  yon    +92 rota    +87 hata   +5  rota  2543 mm
   +1346 ms T        D/C/E/F  95  79  81  85  komut 1000/ 930  yon    +93 rota    +89 hata   +4  rota  2536 mm
   +1356 ms T        D/C/E/F  94  80  77  84  komut  993/ 966  yon    +93 rota    +90 hata   +2  rota  2526 mm
   +1368 ms T        D/C/E/F  92  82  75  85  komut 1000/ 949  yon    +93 rota    +92 hata   +1  rota  2516 mm
   +1378 ms T        D/C/E/F  95  81  74  84  komut 1000/ 938  yon    +93 rota    +92 hata   +1  rota  2508 mm
   +1390 ms T        D/C/E/F  94  81  74  84  komut 1000/ 949  yon    +93 rota    +92 hata   +1  rota  2500 mm
   +1401 ms T        D/C/E/F  95  81  74  85  komut  997/ 962  yon    +93 rota    +92 hata   +1  rota  2490 mm
   +1412 ms T        D/C/E/F  95  83  72  86  komut 1000/ 945  yon    +93 rota    +92 hata   +1  rota  2480 mm
   +1422 ms T        D/C/E/F  94  82  72  85  komut 1000/ 947  yon    +92 rota    +92 hata   +1  rota  2474 mm
   +1433 ms T        D/C/E/F  94  81  75  86  komut  977/ 982  yon    +92 rota    +92 hata   +1  rota  2467 mm
   +1446 ms T        D/C/E/F  97  82  77  84  komut  946/1000  yon    +92 rota    +92 hata   +0  rota  2459 mm
   +1457 ms T        D/C/E/F  95  83  78  85  komut  967/ 992  yon    +92 rota    +92 hata   +0  rota  2448 mm
   +1467 ms T        D/C/E/F  94  81  78  87  komut  964/ 995  yon    +92 rota    +92 hata   +0  rota  2440 mm
   +1477 ms T        D/C/E/F  95  82  79  84  komut  979/ 980  yon    +92 rota    +92 hata   +0  rota  2433 mm
   +1490 ms T        D/C/E/F  96  83  78  86  komut  973/ 986  yon    +92 rota    +92 hata   +0  rota  2426 mm
   +1500 ms T        D/C/E/F  97  83  79  85  komut  988/ 971  yon    +92 rota    +92 hata   +0  rota  2418 mm
   +1511 ms T        D/C/E/F  96  85  81  86  komut  995/ 964  yon    +92 rota    +92 hata   +0  rota  2408 mm
   +1523 ms T        D/C/E/F  98  87  81  86  komut 1000/ 949  yon    +92 rota    +92 hata   +0  rota  2399 mm
   +1534 ms T        D/C/E/F  96  88  81  86  komut 1000/ 937  yon    +92 rota    +92 hata   +0  rota  2391 mm
   +1558 ms T        D/C/E/F  96  88  81  88  komut  999/ 960  yon    +92 rota    +92 hata   +0  rota  2371 mm
   +1571 ms T        D/C/E/F  96  89  82  87  komut  994/ 965  yon    +92 rota    +92 hata   -0  rota  2362 mm
   +1583 ms T        D/C/E/F  95  87  85  88  komut  946/1000  yon    +92 rota    +92 hata   -1  rota  2350 mm
   +1595 ms T        D/C/E/F  95  88  86  87  komut  962/ 997  yon    +92 rota    +93 hata   -2  rota  2342 mm
   +1607 ms T        D/C/E/F  95  86  89  87  komut  971/ 988  yon    +91 rota    +94 hata   -3  rota  2331 mm
   +1618 ms T        D/C/E/F  95  85  90  89  komut  971/ 988  yon    +91 rota    +96 hata   -4  rota  2323 mm
   +1628 ms T        D/C/E/F  94  84  88  86  komut  980/ 979  yon    +91 rota    +97 hata   -5  rota  2316 mm
   +1640 ms T        D/C/E/F  95  84  88  85  komut  984/ 975  yon    +91 rota    +97 hata   -6  rota  2308 mm
   +1653 ms T        D/C/E/F  95  86  87  85  komut  984/ 975  yon    +91 rota    +96 hata   -4  rota  2297 mm
   +1664 ms T        D/C/E/F  93  86  78  70  komut 1000/ 868  yon    +91 rota    +94 hata   -3  rota  2290 mm
   +1674 ms T        D/C/E/F  94  90  65  64  komut 1000/ 764  yon    +92 rota    +92 hata   -0  rota  2282 mm
   +1686 ms T        D/C/E/F  93  90  41  65  komut 1000/ 658  yon    +92 rota    +91 hata   +0  rota  2280 mm
   +1697 ms T        D/C/E/F  94  90  18  65  komut 1000/ 573  yon    +91 rota    +91 hata   +0  rota  2280 mm
   +1710 ms T        D/C/E/F  94  90   0  86  komut 1000/ 579  yon    +91 rota    +91 hata   -0  rota  2280 mm
   +1720 ms T        D/C/E/F  92  90   0  85  komut 1000/ 622  yon    +91 rota    +91 hata   -0  rota  2280 mm
   +1730 ms T        D/C/E/F  92  91  12  71  komut 1000/ 651  yon    +91 rota    +91 hata   -1  rota  2280 mm
   +1738 ms SAG_BAS  D/C/E/F  90  90  41  18  komut 1000/-1000  yon    +91 rota    +91 hata   -1  rota  2280 mm
   +1749 ms SAG      D/C/E/F  88  89  75   0  komut 1000/-1000  yon    +90 rota    +89 hata   +1  rota  2273 mm
   +1759 ms SAG      D/C/E/F  93  87  91  15  komut 1000/-1000  yon    +90 rota    +88 hata   +1  rota  2267 mm
   +1770 ms SAG      D/C/E/F  93  89  90  61  komut 1000/-1000  yon    +89 rota    +87 hata   +1  rota  2262 mm
   +1780 ms SAG      D/C/E/F  87  87  90  85  komut 1000/   0  yon    +87 rota    +87 hata   +0  rota  2258 mm
   +1791 ms SAG      D/C/E/F  74  87  92  86  komut 1000/   0  yon    +86 rota    +87 hata   -1  rota  2253 mm
   +1801 ms SAG      D/C/E/F  72  87  90  86  komut 1000/   0  yon    +84 rota    +87 hata   -3  rota  2250 mm
   +1813 ms SAG      D/C/E/F  88  87  90  89  komut 1000/   0  yon    +82 rota    +87 hata   -5  rota  2245 mm
   +1823 ms SAG      D/C/E/F  94  85  89  90  komut 1000/   0  yon    +80 rota    +88 hata   -7  rota  2241 mm
   +1833 ms SAG      D/C/E/F  95  84  88  88  komut 1000/   0  yon    +78 rota    +88 hata  -10  rota  2237 mm
   +1843 ms SAG      D/C/E/F  94  85  89  94  komut 1000/   0  yon    +76 rota    +89 hata  -13  rota  2232 mm
   +1854 ms SAG      D/C/E/F  95  84  87  82  komut 1000/   0  yon    +73 rota    +88 hata  -14  rota  2230 mm
   +1864 ms SAG      D/C/E/F  91  84  82  93  komut 1000/   0  yon    +71 rota    +89 hata  -19  rota  2225 mm
   +1874 ms SAG      D/C/E/F  94  84  83  87  komut 1000/   0  yon    +68 rota    +90 hata  -22  rota  2221 mm
   +1884 ms SAG      D/C/E/F  95  81  85  84  komut 1000/   0  yon    +66 rota    +90 hata  -25  rota  2217 mm
   +1895 ms SAG      D/C/E/F  92  83  87  93  komut 1000/   0  yon    +63 rota    +92 hata  -29  rota  2211 mm
   +1905 ms SAG      D/C/E/F  95  82  84  84  komut 1000/   0  yon    +60 rota    +91 hata  -31  rota  2209 mm
   +1915 ms SAG      D/C/E/F  92  81  86  92  komut 1000/   0  yon    +57 rota    +87 hata  -30  rota  2170 mm
   +1926 ms SAG      D/C/E/F  93  81  83  86  komut 1000/   0  yon    +54  (ROTADAN KOPUK)
   +1936 ms SAG      D/C/E/F  90  81  86  87  komut 1000/   0  yon    +51  (ROTADAN KOPUK)
   +1946 ms SAG      D/C/E/F  92  83  87  93  komut 1000/   0  yon    +49  (ROTADAN KOPUK)
   +1956 ms SAG      D/C/E/F  91  82  82  84  komut 1000/   0  yon    +46  (ROTADAN KOPUK)
   +1966 ms SAG      D/C/E/F  89  83  85  89  komut 1000/   0  yon    +43  (ROTADAN KOPUK)
   +1977 ms SAG      D/C/E/F  91  85  83  41  komut 1000/   0  yon    +40  (ROTADAN KOPUK)
   +1988 ms SAG      D/C/E/F  88  86  86   5  komut 1000/   0  yon    +37  (ROTADAN KOPUK)
   +1999 ms SAG      D/C/E/F  90  87  87   0  komut 1000/   0  yon    +34  (ROTADAN KOPUK)
   +2009 ms SAG      D/C/E/F  89  87  89  17  komut 1000/   0  yon    +31  (ROTADAN KOPUK)
   +2020 ms SAG      D/C/E/F  91  90  88  56  komut 1000/   0  yon    +27  (ROTADAN KOPUK)
   +2031 ms SAG      D/C/E/F  88  91  88  88  komut 1000/   0  yon    +24 rota    +29 hata   -5  rota  1753 mm
   +2041 ms SAG      D/C/E/F  89  92  70  85  komut 1000/   0  yon    +21 rota    +25 hata   -3  rota  1757 mm
   +2050 ms SAG      D/C/E/F  89  91  29  88  komut 1000/   0  yon    +19 rota    +22 hata   -3  rota  1759 mm
   +2062 ms SAG_BIT  D/C/E/F  87  92   0  81  komut  150/1000  yon    +15 rota    +15 hata   -1  rota  1766 mm
   +2072 ms T        D/C/E/F  87  89   1  85  komut  150/1000  yon    +12 rota    +12 hata   +0  rota  1769 mm
   +2083 ms T        D/C/E/F  87  88  36  84  komut  150/1000  yon     +9 rota     +9 hata   +1  rota  1774 mm
   +2096 ms T        D/C/E/F  89  75  89  85  komut  150/1000  yon     +6 rota     +5 hata   +1  rota  1781 mm
   +2106 ms T        D/C/E/F  95  42  91  83  komut  445/1000  yon     +5 rota     +4 hata   +1  rota  1784 mm
   +2117 ms T        D/C/E/F  97  22  94  85  komut  421/1000  yon     +4 rota     +3 hata   +1  rota  1789 mm
   +2127 ms T        D/C/E/F  92   8  92  86  komut  482/1000  yon     +3 rota     +2 hata   +1  rota  1792 mm
   +2137 ms T        D/C/E/F  99   2  92  82  komut  572/1000  yon     +3 rota     +2 hata   +1  rota  1799 mm
   +2149 ms T        D/C/E/F  91   2  94  89  komut  615/1000  yon     +3 rota     +1 hata   +1  rota  1802 mm
   +2162 ms T        D/C/E/F  97   2  92  85  komut  660/1000  yon     +3 rota     +1 hata   +2  rota  1810 mm
   +2174 ms T        D/C/E/F  92   8  93  86  komut  713/1000  yon     +4 rota     +1 hata   +3  rota  1815 mm
   +2185 ms T        D/C/E/F  96  14  92  83  komut  771/1000  yon     +5 rota     +1 hata   +4  rota  1822 mm
   +2197 ms T        D/C/E/F  97  27  92  85  komut  831/1000  yon     +6 rota     +1 hata   +4  rota  1827 mm
   +2208 ms T        D/C/E/F  92  42  92  85  komut  906/1000  yon     +6 rota     +1 hata   +5  rota  1832 mm
   +2219 ms T        D/C/E/F  95  60  87  83  komut 1000/ 941  yon     +7 rota     +1 hata   +6  rota  1839 mm
   +2230 ms T        D/C/E/F  92  72  84  83  komut 1000/ 901  yon     +8 rota     +2 hata   +6  rota  1844 mm
   +2240 ms T        D/C/E/F  99  82  78  88  komut 1000/ 888  yon     +9 rota     +2 hata   +7  rota  1853 mm
   +2250 ms T        D/C/E/F  93  85  66  85  komut 1000/ 819  yon     +9 rota     +2 hata   +7  rota  1859 mm
   +2262 ms T        D/C/E/F  95  84  49  86  komut 1000/ 775  yon     +9 rota     +2 hata   +8  rota  1865 mm
   +2273 ms T        D/C/E/F  94  82  34  86  komut 1000/ 744  yon     +9 rota     +2 hata   +8  rota  1872 mm
   +2284 ms T        D/C/E/F  94  83  26  86  komut 1000/ 731  yon     +9 rota     +2 hata   +7  rota  1879 mm
   +2295 ms T        D/C/E/F  93  82  20  86  komut 1000/ 729  yon     +9 rota     +2 hata   +7  rota  1889 mm
   +2305 ms T        D/C/E/F  91  81  10  90  komut 1000/ 704  yon     +9 rota     +2 hata   +7  rota  1896 mm
   +2317 ms T        D/C/E/F  92  81   0  87  komut 1000/ 667  yon     +8 rota     +2 hata   +6  rota  1903 mm
   +2327 ms T        D/C/E/F  93  80   0  88  komut 1000/ 705  yon     +8 rota     +2 hata   +6  rota  1910 mm
   +2337 ms T        D/C/E/F  92  82   0  85  komut 1000/ 700  yon     +7 rota     +2 hata   +5  rota  1918 mm
   +2347 ms T        D/C/E/F  92  82   0  79  komut 1000/ 685  yon     +7 rota     +2 hata   +5  rota  1925 mm
   +2359 ms T        D/C/E/F  94  81   0  62  komut 1000/ 655  yon     +6 rota     +2 hata   +4  rota  1932 mm
   +2369 ms T        D/C/E/F  89  77   0  59  komut 1000/ 690  yon     +5 rota     +2 hata   +4  rota  1938 mm
   +2379 ms T        D/C/E/F  88  79   0  59  komut 1000/ 682  yon     +5 rota     +2 hata   +3  rota  1945 mm
   +2389 ms T        D/C/E/F  93  81   5  72  komut 1000/ 717  yon     +4 rota     +2 hata   +2  rota  1952 mm
   +2401 ms T        D/C/E/F  90  81  15  85  komut 1000/ 831  yon     +3 rota     +2 hata   +1  rota  1961 mm
   +2411 ms T        D/C/E/F  87  79  27  60  komut 1000/ 843  yon     +2 rota     +2 hata   +0  rota  1968 mm
   +2422 ms SAG_BAS  D/C/E/F  91  82  66  31  komut 1000/-1000  yon     +1 rota     +2 hata   -1  rota  1974 mm
   +2442 ms SAG      D/C/E/F  89  85  81   0  komut 1000/-1000  yon     +1 rota     +2 hata   -1  rota  1978 mm
   +2455 ms SAG      D/C/E/F  93  87  83  24  komut 1000/-1000  yon     -2 rota     -1 hata   -1  rota  1996 mm
   +2465 ms SAG      D/C/E/F  94  90  86  62  komut 1000/   0  yon     -3 rota     -2 hata   -1  rota  2001 mm
   +2475 ms SAG      D/C/E/F  96  90  88  82  komut 1000/   0  yon     -4 rota     -3 hata   -1  rota  2004 mm
   +2486 ms SAG      D/C/E/F  97  94  90  89  komut 1000/   0  yon     -5 rota     -4 hata   -1  rota  2009 mm
   +2496 ms SAG      D/C/E/F 100  97  90  92  komut 1000/   0  yon     -7 rota     -6 hata   -1  rota  2012 mm
   +2506 ms SAG      D/C/E/F  93  96  93  89  komut 1000/   0  yon     -9 rota     -8 hata   -1  rota  2017 mm
   +2518 ms SAG      D/C/E/F  97  99  96  90  komut 1000/   0  yon    -11 rota    -10 hata   -1  rota  2020 mm
   +2528 ms SAG      D/C/E/F  96  97  94  88  komut 1000/   0  yon    -13 rota    -12 hata   -1  rota  2025 mm
   +2538 ms SAG      D/C/E/F  92  96  95  91  komut 1000/   0  yon    -15 rota    -14 hata   -1  rota  2029 mm
   +2548 ms SAG      D/C/E/F  98  97  98  89  komut 1000/   0  yon    -17 rota    -16 hata   -1  rota  2033 mm
   +2559 ms SAG      D/C/E/F  91  95  97  87  komut 1000/   0  yon    -20 rota    -19 hata   -1  rota  2036 mm
   +2570 ms SAG      D/C/E/F  91  96 100  94  komut 1000/   0  yon    -22 rota    -21 hata   -1  rota  2043 mm
   +2580 ms SAG      D/C/E/F  95  95  97  87  komut 1000/   0  yon    -25 rota    -24 hata   -1  rota  2047 mm
   +2592 ms SAG      D/C/E/F  95  94  97  89  komut 1000/   0  yon    -27 rota    -27 hata   -1  rota  2050 mm
   +2602 ms SAG      D/C/E/F  94  95 100  92  komut 1000/   0  yon    -30 rota    -29 hata   -1  rota  2054 mm
   +2612 ms SAG      D/C/E/F  90  91  98  93  komut 1000/   0  yon    -33 rota    -31 hata   -2  rota  2058 mm
   +2622 ms SAG      D/C/E/F  95  93  96  86  komut 1000/   0  yon    -35 rota    -33 hata   -2  rota  2062 mm
   +2632 ms SAG      D/C/E/F  89  92  99  94  komut 1000/   0  yon    -38 rota    -36 hata   -2  rota  2067 mm
   +2642 ms SAG      D/C/E/F  92  91  98  90  komut 1000/   0  yon    -40 rota    -38 hata   -3  rota  2070 mm
   +2653 ms SAG      D/C/E/F  92  90  97  88  komut 1000/   0  yon    -44 rota    -42 hata   -2  rota  2076 mm
   +2663 ms SAG      D/C/E/F  89  90  99  92  komut 1000/   0  yon    -46 rota    -46 hata   -1  rota  2084 mm
   +2673 ms SAG      D/C/E/F  92  90  96  80  komut 1000/   0  yon    -49 rota    -49 hata   +0  rota  2089 mm
   +2683 ms SAG      D/C/E/F  90  88  98  54  komut 1000/   0  yon    -52 rota    -51 hata   -1  rota  2093 mm
   +2693 ms SAG      D/C/E/F  92  86  94  15  komut 1000/   0  yon    -55 rota    -53 hata   -1  rota  2097 mm
   +2703 ms SAG      D/C/E/F  92  85  94   0  komut 1000/   0  yon    -58 rota    -56 hata   -2  rota  2101 mm
   +2713 ms SAG      D/C/E/F  91  84  92   4  komut 1000/   0  yon    -61 rota    -59 hata   -2  rota  2106 mm
   +2723 ms SAG      D/C/E/F  92  84  90  43  komut 1000/   0  yon    -64 rota    -64 hata   -0  rota  2114 mm
   +2733 ms SAG      D/C/E/F  91  83  90  86  komut 1000/   0  yon    -67 rota    -67 hata   +1  rota  2121 mm
   +2743 ms SAG      D/C/E/F  91  82  84  87  komut 1000/   0  yon    -70 rota    -70 hata   +0  rota  2125 mm
   +2748 ms SAG      D/C/E/F  92  82  47  89  komut 1000/   0  yon    -71 rota    -71 hata   -0  rota  2127 mm
   +2760 ms SAG_BIT  D/C/E/F  93  80   5  88  komut  150/1000  yon    -75 rota    -73 hata   -2  rota  2133 mm
   +2770 ms T        D/C/E/F  90  80   0  84  komut  150/1000  yon    -78 rota    -75 hata   -3  rota  2136 mm
   +2780 ms T        D/C/E/F  86  81  13  86  komut  150/1000  yon    -81 rota    -77 hata   -4  rota  2139 mm
   +2791 ms T        D/C/E/F  88  81  55  87  komut  150/1000  yon    -83 rota    -78 hata   -5  rota  2144 mm
   +2802 ms T        D/C/E/F  90  69  81  86  komut  631/1000  yon    -85 rota    -80 hata   -5  rota  2149 mm
   +2812 ms T        D/C/E/F  95  49  82  84  komut  593/1000  yon    -86 rota    -82 hata   -4  rota  2153 mm
   +2822 ms T        D/C/E/F  89  33  84  86  komut  641/1000  yon    -87 rota    -83 hata   -4  rota  2157 mm
   +2832 ms T        D/C/E/F  95  25  84  85  komut  701/1000  yon    -87 rota    -83 hata   -3  rota  2160 mm
   +2843 ms T        D/C/E/F  95  24  83  82  komut  769/1000  yon    -87 rota    -83 hata   -3  rota  2160 mm
   +2855 ms T        D/C/E/F  90  25  81  82  komut  811/1000  yon    -86 rota    -83 hata   -3  rota  2160 mm
   +2867 ms T        D/C/E/F  98  27  86  87  komut  801/1000  yon    -86 rota    -83 hata   -2  rota  2160 mm
   +2877 ms T        D/C/E/F  95  39  82  85  komut  927/1000  yon    -85 rota    -83 hata   -2  rota  2160 mm
   +2888 ms T        D/C/E/F  92  65  81  83  komut 1000/ 893  yon    -84 rota    -83 hata   -1  rota  2160 mm
   +2900 ms T        D/C/E/F  91  76  79  85  komut 1000/ 852  yon    -83 rota    -83 hata   -0  rota  2160 mm
   +2910 ms T        D/C/E/F  96  83  76  88  komut 1000/ 874  yon    -83 rota    -83 hata   +0  rota  2160 mm
   +2920 ms T        D/C/E/F  92  85  67  86  komut 1000/ 841  yon    -83 rota    -83 hata   +1  rota  2160 mm
   +2930 ms T        D/C/E/F  93  85  57  88  komut 1000/ 832  yon    -82 rota    -83 hata   +1  rota  2160 mm
   +2941 ms T        D/C/E/F  94  85  49  87  komut 1000/ 808  yon    -82 rota    -83 hata   +1  rota  2160 mm
   +2952 ms T        D/C/E/F  91  85  41  87  komut 1000/ 784  yon    -82 rota    -83 hata   +1  rota  2160 mm
   +2963 ms T        D/C/E/F  92  86  37  87  komut 1000/ 786  yon    -83 rota    -83 hata   +1  rota  2160 mm
   +2973 ms T        D/C/E/F  90  86  33  87  komut 1000/ 783  yon    -83 rota    -83 hata   +0  rota  2160 mm
   +2984 ms T        D/C/E/F  91  87  31  87  komut 1000/ 785  yon    -83 rota    -83 hata   +0  rota  2160 mm
   +2996 ms T        D/C/E/F  90  88  31  87  komut 1000/ 793  yon    -84 rota    -83 hata   -0  rota  2160 mm
   +3009 ms T        D/C/E/F  90  89  35  86  komut 1000/ 823  yon    -84 rota    -85 hata   +0  rota  2165 mm
   +3020 ms T        D/C/E/F  91  88  39  86  komut 1000/ 861  yon    -85 rota    -85 hata   +0  rota  2168 mm
   +3031 ms T        D/C/E/F  92  87  45  85  komut 1000/ 888  yon    -86 rota    -85 hata   -0  rota  2168 mm
   +3043 ms T        D/C/E/F  91  89  52  88  komut 1000/ 908  yon    -86 rota    -86 hata   -0  rota  2173 mm
   +3054 ms T        D/C/E/F  90  88  60  86  komut 1000/ 949  yon    -87 rota    -86 hata   -0  rota  2176 mm
   +3064 ms T        D/C/E/F  93  90  73  87  komut  980/ 979  yon    -87 rota    -87 hata   -0  rota  2182 mm
   +3074 ms T        D/C/E/F  92  90  80  86  komut  953/1000  yon    -88 rota    -88 hata   -0  rota  2189 mm
   +3084 ms T        D/C/E/F  92  89  83  86  komut  946/1000  yon    -88 rota    -88 hata   -0  rota  2197 mm
   +3096 ms T        D/C/E/F  91  88  86  87  komut  935/1000  yon    -88 rota    -88 hata   +0  rota  2206 mm
   +3106 ms T        D/C/E/F  95  88  90  87  komut  945/1000  yon    -89 rota    -89 hata   +1  rota  2215 mm
   +3119 ms T        D/C/E/F  92  87  90  86  komut  967/ 992  yon    -89 rota    -90 hata   +2  rota  2225 mm
   +3131 ms T        D/C/E/F  95  87  89  85  komut  972/ 987  yon    -89 rota    -91 hata   +3  rota  2234 mm
   +3142 ms T        D/C/E/F  95  85  90  86  komut  978/ 981  yon    -89 rota    -92 hata   +3  rota  2241 mm
   +3152 ms T        D/C/E/F  96  83  90  85  komut  941/1000  yon    -89 rota    -93 hata   +4  rota  2249 mm
   +3164 ms T        D/C/E/F  95  81  89  85  komut  943/1000  yon    -89 rota    -93 hata   +4  rota  2258 mm
   +3175 ms T        D/C/E/F  95  81  86  84  komut  980/ 979  yon    -89 rota    -92 hata   +3  rota  2268 mm
   +3186 ms T        D/C/E/F  96  80  88  88  komut  953/1000  yon    -89 rota    -90 hata   +1  rota  2275 mm
   +3196 ms T        D/C/E/F  95  80  86  84  komut  959/1000  yon    -89 rota    -88 hata   -1  rota  2282 mm
   +3206 ms T        D/C/E/F  97  80  86  86  komut  952/1000  yon    -89 rota    -86 hata   -3  rota  2290 mm
   +3219 ms T        D/C/E/F  97  79  84  86  komut  991/ 968  yon    -89 rota    -84 hata   -5  rota  2300 mm
   +3230 ms T        D/C/E/F  95  82  83  85  komut 1000/ 953  yon    -89 rota    -83 hata   -6  rota  2309 mm
   +3241 ms T        D/C/E/F  94  80  82  85  komut  989/ 970  yon    -89 rota    -83 hata   -5  rota  2317 mm
   +3252 ms T        D/C/E/F  94  80  80  86  komut  981/ 978  yon    -88 rota    -84 hata   -4  rota  2325 mm
   +3264 ms T        D/C/E/F  95  79  80  86  komut  983/ 976  yon    -88 rota    -86 hata   -3  rota  2335 mm
   +3274 ms T        D/C/E/F  93  78  78  86  komut  978/ 981  yon    -88 rota    -87 hata   -2  rota  2343 mm
   +3285 ms T        D/C/E/F  95  77  77  85  komut  972/ 987  yon    -88 rota    -88 hata   -1  rota  2354 mm
   +3305 ms T        D/C/E/F  92  79  78  84  komut  974/ 985  yon    -89 rota    -88 hata   -1  rota  2367 mm
   +3317 ms T        D/C/E/F  92  76  78  86  komut  972/ 987  yon    -89 rota    -88 hata   -1  rota  2377 mm
   +3327 ms T        D/C/E/F  95  78  78  85  komut  966/ 993  yon    -89 rota    -88 hata   -1  rota  2384 mm
   +3337 ms T        D/C/E/F  89  76  77  86  komut  967/ 992  yon    -89 rota    -88 hata   -1  rota  2392 mm
   +3349 ms T        D/C/E/F  92  78  79  85  komut  967/ 992  yon    -89 rota    -88 hata   -1  rota  2401 mm
   +3361 ms T        D/C/E/F  91  78  79  84  komut  966/ 993  yon    -89 rota    -88 hata   -1  rota  2410 mm
   +3372 ms T        D/C/E/F  93  82  80  85  komut  962/ 997  yon    -89 rota    -88 hata   -1  rota  2418 mm
   +3383 ms T        D/C/E/F  90  80  78  84  komut  972/ 987  yon    -89 rota    -88 hata   -1  rota  2427 mm
   +3394 ms T        D/C/E/F  93  81  80  84  komut  976/ 983  yon    -89 rota    -88 hata   -1  rota  2437 mm
   +3404 ms T        D/C/E/F  91  81  79  84  komut  971/ 988  yon    -89 rota    -88 hata   -1  rota  2444 mm
   +3415 ms T        D/C/E/F  93  83  79  85  komut  970/ 989  yon    -89 rota    -88 hata   -1  rota  2452 mm
   +3427 ms T        D/C/E/F  93  85  79  85  komut 1000/ 941  yon    -89 rota    -88 hata   -1  rota  2460 mm
   +3438 ms T        D/C/E/F  93  87  77  85  komut 1000/ 931  yon    -89 rota    -88 hata   -1  rota  2470 mm
   +3450 ms T        D/C/E/F  91  89  77  85  komut 1000/ 933  yon    -89 rota    -88 hata   -1  rota  2480 mm
   +3461 ms T        D/C/E/F  94  91  77  83  komut 1000/ 929  yon    -89 rota    -88 hata   -1  rota  2488 mm
   +3472 ms T        D/C/E/F  90  87  76  82  komut  999/ 960  yon    -89 rota    -88 hata   -1  rota  2499 mm
   +3483 ms T        D/C/E/F  92  88  78  82  komut  993/ 966  yon    -90 rota    -88 hata   -2  rota  2506 mm
   +3495 ms T        D/C/E/F  92  90  78  84  komut 1000/ 942  yon    -90 rota    -88 hata   -2  rota  2516 mm
   +3506 ms T        D/C/E/F  95  90  85  84  komut  946/1000  yon    -90 rota    -89 hata   -1  rota  2523 mm
   +3517 ms T        D/C/E/F  94  88  88  84  komut  966/ 993  yon    -90 rota    -91 hata   +0  rota  2533 mm
   +3530 ms T        D/C/E/F  94  82  88  82  komut  933/1000  yon    -90 rota    -92 hata   +2  rota  2542 mm
   +3542 ms T        D/C/E/F  92  69  91  84  komut  862/1000  yon    -90 rota    -94 hata   +3  rota  2550 mm
   +3554 ms T        D/C/E/F  95  23  91  81  komut  634/1000  yon    -90 rota    -95 hata   +5  rota  2559 mm
   +3566 ms T        D/C/E/F  93   5  92  80  komut  612/1000  yon    -90 rota    -96 hata   +6  rota  2569 mm
   +3577 ms T        D/C/E/F  95   2  94  84  komut  606/1000  yon    -90 rota    -96 hata   +6  rota  2578 mm
   +3589 ms T        D/C/E/F  91  16  93  81  komut  747/1000  yon    -89 rota    -95 hata   +6  rota  2587 mm
   +3600 ms T        D/C/E/F  68  44  94  84  komut  840/1000  yon    -89 rota    -93 hata   +4  rota  2595 mm
   +3604 ms SOL_BAS  D/C/E/F  25  73  93  80  komut -1000/1000  yon    -89 rota    -91 hata   +2  rota  2599 mm
   +3614 ms SOL      D/C/E/F   0  85  91  81  komut -1000/1000  yon    -88 rota    -87 hata   -1  rota  2606 mm
   +3625 ms SOL      D/C/E/F  15  87  92  83  komut -1000/1000  yon    -88 rota    -86 hata   -1  rota  2608 mm
   +3638 ms SOL      D/C/E/F  54  83  92  84  komut -1000/1000  yon    -87 rota    -86 hata   -0  rota  2608 mm
   +3648 ms SOL      D/C/E/F  90  84  92  82  komut    0/1000  yon    -86 rota    -86 hata   +1  rota  2608 mm
   +3658 ms SOL      D/C/E/F  94  84  91  83  komut    0/1000  yon    -84 rota    -85 hata   +1  rota  2611 mm
   +3668 ms SOL      D/C/E/F  92  84  90  85  komut    0/1000  yon    -83 rota    -84 hata   +0  rota  2614 mm
   +3678 ms SOL      D/C/E/F  94  83  90  85  komut    0/1000  yon    -81 rota    -81 hata   +0  rota  2618 mm
   +3689 ms SOL      D/C/E/F  93  85  88  85  komut    0/1000  yon    -79 rota    -79 hata   -0  rota  2625 mm
   +3699 ms SOL      D/C/E/F  94  83  89  85  komut    0/1000  yon    -78 rota    -78 hata   +1  rota  2629 mm
   +3709 ms SOL      D/C/E/F  94  83  87  84  komut    0/1000  yon    -76 rota    -77 hata   +2  rota  2632 mm
   +3719 ms SOL      D/C/E/F  93  80  86  84  komut    0/1000  yon    -74 rota    -78 hata   +4  rota  2632 mm
   +3729 ms SOL      D/C/E/F  94  81  86  84  komut    0/1000  yon    -71 rota    -77 hata   +6  rota  2632 mm
   +3740 ms SOL      D/C/E/F  94  83  85  85  komut    0/1000  yon    -69 rota    -77 hata   +8  rota  2632 mm
   +3750 ms SOL      D/C/E/F  95  80  86  83  komut    0/1000  yon    -66 rota    -78 hata  +12  rota  2633 mm
   +3760 ms SOL      D/C/E/F  97  82  84  84  komut    0/1000  yon    -64 rota    -78 hata  +14  rota  2636 mm
   +3770 ms SOL      D/C/E/F  96  81  86  85  komut    0/1000  yon    -61 rota    -78 hata  +17  rota  2640 mm
   +3780 ms SOL      D/C/E/F  95  81  85  86  komut    0/1000  yon    -58 rota    -80 hata  +21  rota  2644 mm
   +3791 ms SOL      D/C/E/F  96  80  85  84  komut    0/1000  yon    -56 rota    -81 hata  +25  rota  2648 mm
   +3801 ms SOL      D/C/E/F 100  85  82  81  komut    0/1000  yon    -53 rota    -82 hata  +29  rota  2652 mm
   +3811 ms SOL      D/C/E/F  90  82  85  86  komut    0/1000  yon    -50 rota    -83 hata  +33  rota  2656 mm
   +3821 ms SOL      D/C/E/F 100  87  83  81  komut    0/1000  yon    -47 rota    -79 hata  +31  rota  2676 mm
   +3831 ms SOL      D/C/E/F  96  87  82  86  komut    0/1000  yon    -45  (ROTADAN KOPUK)
   +3841 ms SOL      D/C/E/F  97  88  83  83  komut    0/1000  yon    -42  (ROTADAN KOPUK)
   +3851 ms SOL      D/C/E/F  98  93  85  81  komut    0/1000  yon    -39  (ROTADAN KOPUK)
   +3861 ms SOL      D/C/E/F  83  90  85  85  komut    0/1000  yon    -36  (ROTADAN KOPUK)
   +3872 ms SOL      D/C/E/F  52  92  86  81  komut    0/1000  yon    -33  (ROTADAN KOPUK)
   +3883 ms SOL      D/C/E/F  12  88  86  80  komut    0/1000  yon    -30  (ROTADAN KOPUK)
   +3893 ms SOL      D/C/E/F   0  88  88  82  komut    0/1000  yon    -27  (ROTADAN KOPUK)
   +3904 ms SOL      D/C/E/F  23  90  88  83  komut    0/1000  yon    -24  (ROTADAN KOPUK)
   +3914 ms SOL      D/C/E/F  65  89  87  83  komut    0/1000  yon    -21  (ROTADAN KOPUK)
   +3925 ms SOL      D/C/E/F  96  63  90  81  komut    0/1000  yon    -17  (ROTADAN KOPUK)
   +3935 ms SOL      D/C/E/F  99  21  91  82  komut    0/1000  yon    -15  (ROTADAN KOPUK)
   +3937 ms SOL      D/C/E/F  99  21  91  82  komut    0/1000  yon    -15  (ROTADAN KOPUK)
   +3950 ms SOL_BIT  D/C/E/F  97   1  86  78  komut 1000/ 150  yon    -10  (ROTADAN KOPUK)
   +3962 ms T        D/C/E/F  93  16  88  79  komut 1000/ 150  yon     -6  (ROTADAN KOPUK)
   +3973 ms T        D/C/E/F  94  56  87  78  komut 1000/ 150  yon     -4  (ROTADAN KOPUK)
   +3983 ms T        D/C/E/F  93  84  81  80  komut 1000/ 150  yon     -1  (ROTADAN KOPUK)
   +3994 ms T        D/C/E/F  93  91  20  81  komut 1000/ 300  yon     +0  (ROTADAN KOPUK)
   +4004 ms T        D/C/E/F  96  93  30  84  komut 1000/ 430  yon     +2  (ROTADAN KOPUK)
   +4014 ms T        D/C/E/F  92  91  59  80  komut 1000/ 740  yon     +2  (ROTADAN KOPUK)
   +4026 ms T        D/C/E/F  92  92  87  89  komut  905/1000  yon     +2  (ROTADAN KOPUK)
   +4036 ms T        D/C/E/F  95  90  89  77  komut  930/1000  yon     +2  (ROTADAN KOPUK)
   +4048 ms T        D/C/E/F  85  90  93  85  komut  933/1000  yon     +2  (ROTADAN KOPUK)
   +4059 ms T        D/C/E/F  88  92  90  81  komut  914/1000  yon     +2  (ROTADAN KOPUK)
   +4070 ms T        D/C/E/F  88  88  94  91  komut  883/1000  yon     +1  (ROTADAN KOPUK)
   +4081 ms T        D/C/E/F  98  90  92  79  komut  973/ 986  yon     +1  (ROTADAN KOPUK)
   +4092 ms T        D/C/E/F  89  90  93  88  komut  940/1000  yon     +1  (ROTADAN KOPUK)
   +4102 ms T        D/C/E/F  92  89  90  83  komut  957/1000  yon     +0  (ROTADAN KOPUK)
   +4112 ms T        D/C/E/F  91  85  89  86  komut  965/ 994  yon     +0  (ROTADAN KOPUK)
   +4122 ms T        D/C/E/F  90  85  62  84  komut 1000/ 830  yon     +0 rota    +12 hata  -12  rota  3375 mm
   +4133 ms T        D/C/E/F  94  85  19  84  komut 1000/ 608  yon     +0 rota     +9 hata   -9  rota  3369 mm
   +4143 ms T        D/C/E/F  94  86   6  84  komut 1000/ 617  yon     +0 rota     +7 hata   -7  rota  3362 mm
   +4156 ms T        D/C/E/F  94  87   6  86  komut 1000/ 646  yon     +0 rota     +5 hata   -5  rota  3354 mm
   +4166 ms T        D/C/E/F  94  86  12  85  komut 1000/ 695  yon     -0 rota     +3 hata   -3  rota  3346 mm
   +4177 ms T        D/C/E/F  95  85  18  88  komut 1000/ 737  yon     -0 rota     +2 hata   -3  rota  3339 mm
   +4199 ms T        D/C/E/F  96  86  34  87  komut 1000/ 861  yon     -1 rota     +2 hata   -3  rota  3325 mm
   +4210 ms T        D/C/E/F  95  84  43  85  komut 1000/ 893  yon     -2 rota     +2 hata   -4  rota  3320 mm
   +4223 ms T        D/C/E/F  92  81  56  84  komut  971/ 988  yon     -2 rota     +2 hata   -4  rota  3320 mm
   +4234 ms T        D/C/E/F  91  80  72  85  komut  894/1000  yon     -3 rota     +2 hata   -5  rota  3320 mm
   +4244 ms T        D/C/E/F  92  78  80  84  komut  871/1000  yon     -4 rota     +2 hata   -6  rota  3320 mm
   +4255 ms T        D/C/E/F  93  70  82  85  komut  811/1000  yon     -4 rota     +2 hata   -6  rota  3315 mm
   +4266 ms T        D/C/E/F  94  58  82  85  komut  773/1000  yon     -5 rota     +2 hata   -7  rota  3308 mm
   +4277 ms T        D/C/E/F  98  65  81  84  komut  907/1000  yon     -5 rota     +2 hata   -7  rota  3299 mm
   +4287 ms T        D/C/E/F  98  81  81  83  komut 1000/ 938  yon     -5 rota     +2 hata   -7  rota  3292 mm
   +4298 ms T        D/C/E/F  97  85  81  81  komut 1000/ 929  yon     -5 rota     +2 hata   -7  rota  3285 mm
   +4309 ms T        D/C/E/F  99  83  79  78  komut 1000/ 905  yon     -5 rota     +2 hata   -7  rota  3276 mm
   +4320 ms T        D/C/E/F  97  84  81  82  komut  976/ 983  yon     -5 rota     +2 hata   -7  rota  3269 mm
   +4330 ms T        D/C/E/F  95  86  83  80  komut 1000/ 932  yon     -5 rota     +2 hata   -7  rota  3262 mm
   +4341 ms T        D/C/E/F  95  86  86  85  komut  990/ 969  yon     -5 rota     +2 hata   -7  rota  3253 mm
   +4353 ms T        D/C/E/F  95  64  86  85  komut  832/1000  yon     -5 rota     +2 hata   -7  rota  3244 mm
   +4365 ms T        D/C/E/F  95  14  89  85  komut  535/1000  yon     -5 rota     +2 hata   -7  rota  3236 mm
   +4377 ms T        D/C/E/F  95   1  90  85  komut  566/1000  yon     -5 rota     +2 hata   -7  rota  3227 mm
   +4389 ms T        D/C/E/F  95   3  89  82  komut  618/1000  yon     -5 rota     +2 hata   -7  rota  3217 mm
   +4400 ms T        D/C/E/F  94   5  91  84  komut  636/1000  yon     -5 rota     +2 hata   -7  rota  3208 mm
   +4411 ms T        D/C/E/F  95   7  92  84  komut  665/1000  yon     -4 rota     +2 hata   -7  rota  3200 mm
   +4421 ms T        D/C/E/F  93   8  94  84  komut  693/1000  yon     -4 rota     +2 hata   -6  rota  3193 mm
   +4431 ms T        D/C/E/F  97   7  94  84  komut  706/1000  yon     -3 rota     +2 hata   -5  rota  3185 mm
   +4441 ms T        D/C/E/F  94   5  93  86  komut  713/1000  yon     -3 rota     +2 hata   -5  rota  3180 mm
   +4451 ms T        D/C/E/F  95   2  94  84  komut  705/1000  yon     -2 rota     +2 hata   -4  rota  3173 mm
   +4463 ms T        D/C/E/F  95   1  93  85  komut  710/1000  yon     -1 rota     +2 hata   -3  rota  3166 mm
   +4473 ms T        D/C/E/F  97   3  92  84  komut  730/1000  yon     +0 rota     +2 hata   -2  rota  3159 mm
   +4484 ms T        D/C/E/F  95  11  93  85  komut  766/1000  yon     +1 rota     +2 hata   -1  rota  3150 mm
   +4494 ms T        D/C/E/F  94  39  93  82  komut  896/1000  yon     +2 rota     +2 hata   +0  rota  3143 mm
   +4505 ms T        D/C/E/F  93  76  91  83  komut 1000/ 851  yon     +3 rota     +2 hata   +1  rota  3137 mm
   +4515 ms T        D/C/E/F  95  91  91  80  komut 1000/ 727  yon     +4 rota     +2 hata   +2  rota  3130 mm
   +4526 ms T        D/C/E/F  93  89  93  81  komut 1000/ 784  yon     +5 rota     +2 hata   +3  rota  3123 mm
   +4537 ms T        D/C/E/F  95  91  92  81  komut 1000/ 852  yon     +6 rota     +2 hata   +4  rota  3117 mm
   +4549 ms T        D/C/E/F  93  90  93  84  komut 1000/ 926  yon     +7 rota     +2 hata   +5  rota  3109 mm
   +4561 ms T        D/C/E/F  93  89  92  84  komut 1000/ 955  yon     +7 rota     +2 hata   +5  rota  3099 mm
   +4572 ms T        D/C/E/F  94  90  91  88  komut  983/ 976  yon     +7 rota     +2 hata   +5  rota  3092 mm
   +4584 ms T        D/C/E/F  94  89  82  84  komut 1000/ 951  yon     +7 rota     +2 hata   +5  rota  3082 mm
   +4594 ms T        D/C/E/F  96  89  47  86  komut 1000/ 719  yon     +7 rota     +2 hata   +5  rota  3075 mm
   +4605 ms T        D/C/E/F  96  88  31  89  komut 1000/ 715  yon     +7 rota     +2 hata   +5  rota  3065 mm
   +4617 ms T        D/C/E/F  95  86  26  87  komut 1000/ 735  yon     +7 rota     +2 hata   +5  rota  3058 mm
   +4627 ms T        D/C/E/F  95  86  24  87  komut 1000/ 741  yon     +7 rota     +2 hata   +5  rota  3050 mm
   +4639 ms T        D/C/E/F  94  86  23  85  komut 1000/ 740  yon     +6 rota     +2 hata   +4  rota  3041 mm
   +4650 ms T        D/C/E/F  92  81  21  81  komut 1000/ 746  yon     +6 rota     +2 hata   +4  rota  3032 mm
   +4662 ms T        D/C/E/F  95  81  24  84  komut 1000/ 791  yon     +6 rota     +2 hata   +4  rota  3025 mm
   +4673 ms T        D/C/E/F  91  79  27  86  komut 1000/ 834  yon     +5 rota     +2 hata   +3  rota  3018 mm
   +4684 ms T        D/C/E/F  92  79  33  83  komut 1000/ 866  yon     +5 rota     +2 hata   +3  rota  3008 mm
   +4694 ms T        D/C/E/F  92  78  46  85  komut 1000/ 922  yon     +4 rota     +2 hata   +2  rota  3002 mm
   +4704 ms T        D/C/E/F  88  78  63  82  komut  952/1000  yon     +4 rota     +2 hata   +2  rota  2994 mm
   +4715 ms T        D/C/E/F  70  77  74  84  komut  835/1000  yon     +3 rota     +2 hata   +1  rota  2986 mm
   +4726 ms T        D/C/E/F  78  74  78  83  komut  881/1000  yon     +3 rota     +2 hata   +1  rota  2979 mm
   +4736 ms T        D/C/E/F  78  53  77  84  komut  758/1000  yon     +2 rota     +2 hata   +0  rota  2972 mm
   +4747 ms T        D/C/E/F  81  21  80  82  komut  625/1000  yon     +2 rota     +2 hata   -0  rota  2965 mm
   +4758 ms T        D/C/E/F  86   2  81  84  komut  591/1000  yon     +2 rota     +2 hata   -0  rota  2956 mm
   +4770 ms T        D/C/E/F  68  30  82  86  komut  749/1000  yon     +2 rota     +2 hata   -0  rota  2947 mm
   +4774 ms SOL_BAS  D/C/E/F  24  30  83  86  komut -1000/1000  yon     +2 rota     +2 hata   -0  rota  2945 mm
   +4785 ms SOL      D/C/E/F   0  61  79  84  komut -1000/1000  yon     +2 rota     +3 hata   -1  rota  2935 mm
   +4795 ms SOL      D/C/E/F  22  69  81  83  komut -1000/1000  yon     +3 rota     +3 hata   -1  rota  2929 mm
   +4805 ms SOL      D/C/E/F  66  80  83  84  komut -1000/1000  yon     +3 rota     +4 hata   -1  rota  2924 mm
   +4815 ms SOL      D/C/E/F  89  86  84  87  komut -1000/1000  yon     +4 rota     +5 hata   -1  rota  2919 mm
   +4825 ms SOL      D/C/E/F  93  87  83  89  komut    0/1000  yon     +5 rota     +6 hata   -1  rota  2917 mm
   +4836 ms SOL      D/C/E/F  95  91  89  87  komut    0/1000  yon     +6 rota     +7 hata   -0  rota  2913 mm
   +4846 ms SOL      D/C/E/F  95  95  88  88  komut    0/1000  yon     +8 rota     +8 hata   -0  rota  2909 mm
   +4856 ms SOL      D/C/E/F  98  95  90  88  komut    0/1000  yon    +10 rota    +10 hata   -0  rota  2905 mm
   +4866 ms SOL      D/C/E/F  99  95  90  86  komut    0/1000  yon    +12 rota    +12 hata   -0  rota  2900 mm
   +4876 ms SOL      D/C/E/F  99  96  93  87  komut    0/1000  yon    +14 rota    +14 hata   -0  rota  2896 mm
   +4886 ms SOL      D/C/E/F 100  99  94  85  komut    0/1000  yon    +16 rota    +16 hata   +0  rota  2892 mm
   +4897 ms SOL      D/C/E/F  98  97  94  87  komut    0/1000  yon    +18 rota    +18 hata   +1  rota  2888 mm
   +4907 ms SOL      D/C/E/F 100 100  96  87  komut    0/1000  yon    +21 rota    +20 hata   +1  rota  2884 mm
   +4917 ms SOL      D/C/E/F  91  95  95  87  komut    0/1000  yon    +23 rota    +22 hata   +2  rota  2881 mm
   +4927 ms SOL      D/C/E/F 100  97  95  81  komut    0/1000  yon    +26 rota    +25 hata   +1  rota  2874 mm
   +4937 ms SOL      D/C/E/F 100  97  98  88  komut    0/1000  yon    +28 rota    +30 hata   -1  rota  2866 mm
   +4947 ms SOL      D/C/E/F  97  96  94  85  komut    0/1000  yon    +31 rota    +32 hata   -2  rota  2862 mm
   +4958 ms SOL      D/C/E/F 100  97  97  84  komut    0/1000  yon    +34 rota    +36 hata   -2  rota  2855 mm
   +4969 ms SOL      D/C/E/F  91  95  95  87  komut    0/1000  yon    +37 rota    +38 hata   -1  rota  2852 mm
   +4979 ms SOL      D/C/E/F 100  98  95  82  komut    0/1000  yon    +39 rota    +40 hata   -1  rota  2847 mm
   +4990 ms SOL      D/C/E/F  96  95  95  85  komut    0/1000  yon    +42 rota    +42 hata   +0  rota  2843 mm
   +5000 ms SOL      D/C/E/F  97  95  94  87  komut    0/1000  yon    +45 rota    +45 hata   +1  rota  2839 mm
   +5010 ms SOL      D/C/E/F  98  94  96  86  komut    0/1000  yon    +48 rota    +47 hata   +1  rota  2835 mm
   +5020 ms SOL      D/C/E/F  93  93  95  88  komut    0/1000  yon    +51 rota    +50 hata   +1  rota  2830 mm
   +5032 ms SOL      D/C/E/F  77  88  96  85  komut    0/1000  yon    +55 rota    +55 hata   -0  rota  2822 mm
   +5042 ms SOL      D/C/E/F  42  88  93  88  komut    0/1000  yon    +58 rota    +59 hata   -1  rota  2815 mm
   +5070 ms SOL      D/C/E/F   7  86  93  85  komut    0/1000  yon    +61 rota    +61 hata   -1  rota  2810 mm
   +5081 ms SOL      D/C/E/F  75  80  90  85  komut    0/1000  yon    +69 rota    +68 hata   +2  rota  2800 mm
   +5093 ms SOL      D/C/E/F  94  65  90  85  komut    0/1000  yon    +73 rota    +73 hata   -0  rota  2788 mm
   +5100 ms SOL      D/C/E/F  94  25  88  85  komut    0/1000  yon    +75 rota    +76 hata   -1  rota  2784 mm
   +5110 ms SOL_BIT  D/C/E/F  94   0  86  85  komut 1000/ 150  yon    +78 rota    +78 hata   +0  rota  2780 mm
   +5120 ms T        D/C/E/F  89   3  83  81  komut 1000/ 150  yon    +81 rota    +80 hata   +1  rota  2776 mm
   +5130 ms T        D/C/E/F  89  35  81  84  komut 1000/ 150  yon    +84 rota    +83 hata   +1  rota  2770 mm
   +5142 ms T        D/C/E/F  91  73  81  81  komut 1000/ 150  yon    +87 rota    +85 hata   +1  rota  2760 mm
   +5152 ms T        D/C/E/F  90  80  69  85  komut 1000/ 150  yon    +89 rota    +88 hata   +1  rota  2752 mm
   +5162 ms T        D/C/E/F  89  80  40  85  komut 1000/ 486  yon    +90 rota    +89 hata   +1  rota  2742 mm
   +5173 ms T        D/C/E/F  94  82  20  86  komut 1000/ 438  yon    +91 rota    +91 hata   +0  rota  2734 mm
   +5183 ms T        D/C/E/F  92  81   6  90  komut 1000/ 540  yon    +92 rota    +91 hata   +0  rota  2718 mm
   +5193 ms T        D/C/E/F  98  81   0  86  komut 1000/ 638  yon    +92 rota    +92 hata   -1  rota  2688 mm
   +5204 ms T        D/C/E/F  92  81   0  87  komut 1000/ 671  yon    +92 rota    +99 hata   -8  rota  2652 mm
   +5215 ms T        D/C/E/F  89  83   0  93  komut 1000/ 680  yon    +91 rota   +102 hata  -11  rota  2636 mm
   +5225 ms T        D/C/E/F  92  84   1  85  komut 1000/ 705  yon    +91 rota   +102 hata  -12  rota  2631 mm
   +5237 ms T        D/C/E/F  86  83   4  96  komut 1000/ 764  yon    +90 rota   +101 hata  -11  rota  2626 mm
   +5248 ms T        D/C/E/F  91  84  13  87  komut 1000/ 832  yon    +89 rota    +99 hata  -10  rota  2621 mm
   +5260 ms T        D/C/E/F  92  85  25  88  komut 1000/ 874  yon    +88 rota    +96 hata   -8  rota  2612 mm
   +5270 ms T        D/C/E/F  93  84  59  84  komut  928/1000  yon    +87 rota    +93 hata   -6  rota  2606 mm
   +5282 ms T        D/C/E/F  91  84  73  88  komut  885/1000  yon    +86 rota    +90 hata   -4  rota  2600 mm
   +5293 ms T        D/C/E/F  92  80  81  84  komut  874/1000  yon    +85 rota    +86 hata   -1  rota  2593 mm
   +5305 ms T        D/C/E/F  89  76  85  90  komut  891/1000  yon    +85 rota    +84 hata   +1  rota  2584 mm
   +5317 ms T        D/C/E/F  94  52  88  87  komut  763/1000  yon    +85 rota    +84 hata   +1  rota  2578 mm
   +5328 ms T        D/C/E/F  93  42  88  84  komut  756/1000  yon    +85 rota    +84 hata   +1  rota  2570 mm
   +5340 ms T        D/C/E/F  94  38  89  86  komut  763/1000  yon    +85 rota    +85 hata   +0  rota  2562 mm
   +5352 ms T        D/C/E/F  94  32  90  85  komut  752/1000  yon    +85 rota    +86 hata   -1  rota  2555 mm
   +5364 ms T        D/C/E/F  94  29  92  87  komut  727/1000  yon    +85 rota    +87 hata   -2  rota  2546 mm
   +5375 ms T        D/C/E/F  92  27  93  86  komut  745/1000  yon    +86 rota    +89 hata   -3  rota  2537 mm
   +5386 ms T        D/C/E/F  92  17  93  85  komut  719/1000  yon    +86 rota    +90 hata   -4  rota  2529 mm
   +5396 ms T        D/C/E/F  92   1  93  85  komut  644/1000  yon    +87 rota    +92 hata   -5  rota  2522 mm
   +5406 ms T        D/C/E/F  85   0  93  86  komut  638/1000  yon    +87 rota    +92 hata   -5  rota  2515 mm
   +5418 ms T        D/C/E/F  50  12  91  85  komut  667/1000  yon    +88 rota    +92 hata   -4  rota  2507 mm
   +5422 ms SOL_BAS  D/C/E/F  13  12  91  85  komut -1000/1000  yon    +88 rota    +92 hata   -4  rota  2504 mm
   +5432 ms SOL      D/C/E/F   0  44  86  80  komut -1000/1000  yon    +89 rota    +92 hata   -3  rota  2497 mm
   +5442 ms SOL      D/C/E/F   0  75  70  83  komut -1000/1000  yon    +90 rota    +92 hata   -2  rota  2491 mm
   +5452 ms SOL      D/C/E/F  13  89  73  81  komut -1000/1000  yon    +91 rota    +93 hata   -2  rota  2431 mm
   +5463 ms SOL      D/C/E/F  38  88  85  85  komut    0/1000  yon    +92 rota    +94 hata   -2  rota  2316 mm
   +5473 ms SOL      D/C/E/F  67  89  94  82  komut    0/1000  yon    +93 rota    +94 hata   -1  rota  2276 mm
   +5483 ms SOL      D/C/E/F  85  93  98  89  komut    0/1000  yon    +95 rota    +94 hata   +1  rota  2196 mm
   +5493 ms SOL      D/C/E/F  94  91  96  88  komut    0/1000  yon    +97 rota    +95 hata   +2  rota  2168 mm
   +5503 ms SOL      D/C/E/F  93  90  96  85  komut    0/1000  yon    +98 rota    +97 hata   +2  rota  2160 mm
   +5514 ms SOL      D/C/E/F  92  89  96  88  komut    0/1000  yon   +100 rota    +99 hata   +1  rota  2154 mm
   +5524 ms SOL      D/C/E/F  93  87  92  84  komut    0/1000  yon   +103 rota   +102 hata   +1  rota  2144 mm
   +5534 ms SOL      D/C/E/F  93  89  94  86  komut    0/1000  yon   +105 rota   +103 hata   +1  rota  2141 mm
   +5545 ms SOL      D/C/E/F  80  85  92  87  komut    0/1000  yon   +107 rota   +105 hata   +2  rota  2137 mm
   +5555 ms SOL      D/C/E/F  75  86  90  84  komut    0/1000  yon   +110 rota   +108 hata   +1  rota  2130 mm
   +5565 ms SOL      D/C/E/F  55  87  90  83  komut    0/1000  yon   +112 rota   +112 hata   -1  rota  2122 mm
   +5575 ms SOL      D/C/E/F  29  82  90  86  komut    0/1000  yon   +114 rota   +115 hata   -1  rota  2117 mm
   +5586 ms SOL      D/C/E/F   5  86  89  87  komut    0/1000  yon   +117 rota   +117 hata   -0  rota  2113 mm
   +5596 ms SOL      D/C/E/F   0  86  86  88  komut    0/1000  yon   +119 rota   +119 hata   -0  rota  2108 mm
   +5607 ms SOL      D/C/E/F   0  82  84  84  komut    0/1000  yon   +122 rota   +122 hata   -0  rota  2105 mm
   +5617 ms SOL      D/C/E/F  24  83  85  90  komut    0/1000  yon   +125 rota   +125 hata   -0  rota  2101 mm
   +5628 ms SOL      D/C/E/F  55  81  81  83  komut    0/1000  yon   +127 rota   +127 hata   -0  rota  2096 mm
   +5640 ms SOL      D/C/E/F  97  73  86  87  komut    0/1000  yon   +131 rota   +131 hata   -0  rota  2090 mm
   +5651 ms SOL      D/C/E/F  96  41  83  87  komut    0/1000  yon   +133 rota   +133 hata   +0  rota  2086 mm
   +5653 ms SOL      D/C/E/F  96  41  83  87  komut    0/1000  yon   +133 rota   +133 hata   +0  rota  2086 mm
   +5666 ms SOL_BIT  D/C/E/F 100   4  81  84  komut 1000/ 150  yon   +138 rota   +136 hata   +2  rota  2081 mm
   +5678 ms T        D/C/E/F  92   7  80  80  komut 1000/ 150  yon   +141 rota   +139 hata   +2  rota  2076 mm
   +5688 ms T        D/C/E/F  94  43  80  82  komut 1000/ 150  yon   +143 rota   +141 hata   +3  rota  2073 mm
   +5700 ms T        D/C/E/F  93  75  78  83  komut 1000/ 150  yon   +145 rota   +143 hata   +2  rota  2069 mm
   +5710 ms T        D/C/E/F  90  82  74  85  komut 1000/ 614  yon   +147 rota   +145 hata   +2  rota  2065 mm
   +5720 ms T        D/C/E/F  93  84  32  86  komut 1000/ 507  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +5730 ms T        D/C/E/F  91  84  19  91  komut 1000/ 574  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +5740 ms T        D/C/E/F  87  85  15  83  komut 1000/ 659  yon   +148 rota   +146 hata   +3  rota  2064 mm
   +5751 ms T        D/C/E/F  96  87  14  92  komut 1000/ 690  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +5762 ms T        D/C/E/F  93  85  17  88  komut 1000/ 766  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +5773 ms T        D/C/E/F  88  87  23  85  komut 1000/ 798  yon   +147 rota   +146 hata   +2  rota  2064 mm
   +5785 ms T        D/C/E/F  88  85  31  91  komut 1000/ 858  yon   +147 rota   +146 hata   +1  rota  2064 mm
   +5795 ms T        D/C/E/F  93  85  43  82  komut 1000/ 918  yon   +146 rota   +146 hata   +0  rota  2064 mm
   +5807 ms T        D/C/E/F  88  85  58  89  komut  977/ 982  yon   +145 rota   +146 hata   -0  rota  2064 mm
   +5818 ms T        D/C/E/F  93  83  81  85  komut  861/1000  yon   +145 rota   +146 hata   -1  rota  2064 mm
   +5829 ms T        D/C/E/F  93  77  89  85  komut  840/1000  yon   +144 rota   +146 hata   -2  rota  2064 mm
   +5840 ms T        D/C/E/F  93  67  90  83  komut  785/1000  yon   +144 rota   +146 hata   -2  rota  2064 mm
   +5851 ms T        D/C/E/F  92  55  93  85  komut  756/1000  yon   +143 rota   +146 hata   -3  rota  2064 mm
   +5864 ms T        D/C/E/F  94  43  92  85  komut  759/1000  yon   +143 rota   +146 hata   -3  rota  2064 mm
   +5874 ms T        D/C/E/F  94  31  93  85  komut  729/1000  yon   +143 rota   +146 hata   -3  rota  2064 mm
   +5886 ms T        D/C/E/F  95  30  93  84  komut  743/1000  yon   +144 rota   +146 hata   -2  rota  2064 mm
   +5897 ms T        D/C/E/F  95  31  92  84  komut  773/1000  yon   +144 rota   +146 hata   -2  rota  2064 mm
   +5909 ms T        D/C/E/F  94  33  92  85  komut  803/1000  yon   +145 rota   +146 hata   -1  rota  2064 mm
   +5921 ms T        D/C/E/F  94  38  92  85  komut  830/1000  yon   +145 rota   +146 hata   -1  rota  2064 mm
   +5932 ms T        D/C/E/F  94  43  91  84  komut  870/1000  yon   +146 rota   +146 hata   -0  rota  2064 mm
   +5943 ms T        D/C/E/F  95  63  90  84  komut  975/ 984  yon   +146 rota   +146 hata   +1  rota  2064 mm
   +5969 ms T        D/C/E/F  94  78  90  85  komut 1000/ 931  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +5981 ms T        D/C/E/F  95  83  84  87  komut 1000/ 898  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +5993 ms T        D/C/E/F  96  85  79  88  komut 1000/ 905  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6004 ms T        D/C/E/F  95  85  75  86  komut 1000/ 904  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6015 ms T        D/C/E/F  94  85  72  88  komut 1000/ 909  yon   +149 rota   +146 hata   +4  rota  2064 mm
   +6027 ms T        D/C/E/F  95  84  70  87  komut 1000/ 922  yon   +149 rota   +146 hata   +4  rota  2064 mm
   +6037 ms T        D/C/E/F  95  81  66  87  komut 1000/ 921  yon   +149 rota   +146 hata   +4  rota  2064 mm
   +6049 ms T        D/C/E/F  93  80  65  86  komut 1000/ 930  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6059 ms T        D/C/E/F  95  80  65  86  komut 1000/ 940  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6070 ms T        D/C/E/F  92  78  64  88  komut 1000/ 946  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6083 ms T        D/C/E/F  92  77  65  86  komut 1000/ 948  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6093 ms T        D/C/E/F  90  78  67  85  komut 1000/ 955  yon   +149 rota   +146 hata   +3  rota  2064 mm
   +6105 ms T        D/C/E/F  89  76  66  88  komut  996/ 963  yon   +148 rota   +146 hata   +3  rota  2064 mm
   +6116 ms T        D/C/E/F  90  77  66  88  komut 1000/ 953  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +6127 ms T        D/C/E/F  92  77  66  84  komut 1000/ 950  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +6138 ms T        D/C/E/F  91  79  66  85  komut 1000/ 936  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +6151 ms T        D/C/E/F  92  79  63  84  komut 1000/ 919  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +6161 ms T        D/C/E/F  94  79  35  85  komut 1000/ 739  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +6172 ms T        D/C/E/F  92  80   0  85  komut 1000/ 569  yon   +148 rota   +146 hata   +2  rota  2064 mm
   +6183 ms T        D/C/E/F  92  82   0  83  komut 1000/ 634  yon   +147 rota   +146 hata   +2  rota  2064 mm
   +6196 ms T        D/C/E/F  93  72  15  59  komut 1000/ 734  yon   +147 rota   +146 hata   +2  rota  2064 mm
   +6202 ms SAG_BAS  D/C/E/F  89  67  54  14  komut 1000/-1000  yon   +147 rota   +146 hata   +1  rota  2064 mm
   +6215 ms SAG      D/C/E/F  86  78  78   0  komut 1000/-1000  yon   +147 rota   +146 hata   +1  rota  2064 mm
   +6225 ms SAG      D/C/E/F  88  82  81   2  komut 1000/-1000  yon   +147 rota   +146 hata   +1  rota  2064 mm
   +6235 ms SAG      D/C/E/F  91  86  86  37  komut 1000/-1000  yon   +146 rota   +146 hata   -0  rota  2064 mm
   +6246 ms SAG      D/C/E/F  96  90  88  70  komut 1000/   0  yon   +145 rota   +146 hata   -0  rota  2064 mm
   +6256 ms SAG      D/C/E/F  92  94  87  83  komut 1000/   0  yon   +144 rota   +146 hata   -2  rota  2064 mm
   +6266 ms SAG      D/C/E/F  93  94  91  86  komut 1000/   0  yon   +143 rota   +146 hata   -3  rota  2064 mm
   +6276 ms SAG      D/C/E/F  94  95  93  87  komut 1000/   0  yon   +142 rota   +146 hata   -4  rota  2064 mm
   +6287 ms SAG      D/C/E/F  95  99  96  88  komut 1000/   0  yon   +140 rota   +146 hata   -5  rota  2064 mm
   +6298 ms SAG      D/C/E/F  93  96  96  88  komut 1000/   0  yon   +138 rota   +146 hata   -7  rota  2064 mm
   +6308 ms SAG      D/C/E/F  96  97  98  90  komut 1000/   0  yon   +136 rota   +146 hata   -9  rota  2064 mm
   +6318 ms SAG      D/C/E/F  94  96  96  84  komut 1000/   0  yon   +134 rota   +146 hata  -11  rota  2064 mm
   +6328 ms SAG      D/C/E/F  94  95  98  93  komut 1000/   0  yon   +132 rota   +146 hata  -14  rota  2064 mm
   +6339 ms SAG      D/C/E/F  96  97  97  85  komut 1000/   0  yon   +130 rota   +145 hata  -16  rota  2064 mm
   +6349 ms SAG      D/C/E/F  94  95  95  85  komut 1000/   0  yon   +127 rota   +146 hata  -19  rota  2064 mm
   +6359 ms SAG      D/C/E/F  92  97 100  91  komut 1000/   0  yon   +125 rota   +147 hata  -22  rota  2064 mm
   +6369 ms SAG      D/C/E/F  98  95  96  74  komut 1000/   0  yon   +123 rota   +146 hata  -23  rota  2064 mm
   +6379 ms SAG      D/C/E/F  93  95  98  57  komut 1000/   0  yon   +120 rota   +150 hata  -30  rota  2058 mm
   +6389 ms SAG      D/C/E/F  94  97  98  23  komut 1000/   0  yon   +118 rota   +151 hata  -33  rota  2056 mm
   +6399 ms SAG      D/C/E/F  94  92  95   0  komut 1000/   0  yon   +115 rota   +148 hata  -34  rota  2141 mm
   +6409 ms SAG      D/C/E/F  94  92  98   0  komut 1000/   0  yon   +112  (ROTADAN KOPUK)
   +6419 ms SAG      D/C/E/F  91  91  95  15  komut 1000/   0  yon   +109  (ROTADAN KOPUK)
   +6429 ms SAG      D/C/E/F  90  90  98  62  komut 1000/   0  yon   +107  (ROTADAN KOPUK)
   +6441 ms SAG      D/C/E/F  90  89  92  80  komut 1000/   0  yon   +103  (ROTADAN KOPUK)
   +6452 ms SAG      D/C/E/F  89  85  66  85  komut 1000/   0  yon   +100  (ROTADAN KOPUK)
   +6460 ms SAG      D/C/E/F  92  85  16  85  komut 1000/   0  yon    +98  (ROTADAN KOPUK)
   +6470 ms SAG_BIT  D/C/E/F  89  85   0  86  komut  150/1000  yon    +95  (ROTADAN KOPUK)
   +6480 ms T        D/C/E/F  89  83  11  82  komut  150/1000  yon    +92  (ROTADAN KOPUK)
   +6490 ms T        D/C/E/F  86  76  56  83  komut  150/1000  yon    +89  (ROTADAN KOPUK)
   +6502 ms T        D/C/E/F  88  56  83  82  komut  150/1000  yon    +86  (ROTADAN KOPUK)
   +6513 ms T        D/C/E/F  89  17  85  81  komut  150/1000  yon    +85  (ROTADAN KOPUK)
   +6523 ms T        D/C/E/F  92   0  84  80  komut  383/1000  yon    +83  (ROTADAN KOPUK)
   +6535 ms T        D/C/E/F  87   0  84  85  komut  449/1000  yon    +83  (ROTADAN KOPUK)
   +6546 ms T        D/C/E/F 100   0  84  80  komut  646/1000  yon    +83  (ROTADAN KOPUK)
   +6557 ms T        D/C/E/F  94   0  83  86  komut  699/1000  yon    +83  (ROTADAN KOPUK)
   +6568 ms T        D/C/E/F  98   0  81  81  komut  760/1000  yon    +84  (ROTADAN KOPUK)
   +6579 ms T        D/C/E/F  93   0  84  87  komut  738/1000  yon    +85  (ROTADAN KOPUK)
   +6589 ms T        D/C/E/F  95   0  84  80  komut  767/1000  yon    +86  (ROTADAN KOPUK)
   +6599 ms T        D/C/E/F 100   0  85  89  komut  731/1000  yon    +86  (ROTADAN KOPUK)
   +6610 ms T        D/C/E/F  96   0  84  81  komut  757/1000  yon    +87  (ROTADAN KOPUK)
   +6623 ms T        D/C/E/F  88   0  79  79  komut  768/1000  yon    +88 rota   +127 hata  -39  rota  3689 mm
   +6634 ms T        D/C/E/F  92   2  80  79  komut  781/1000  yon    +89 rota   +123 hata  -34  rota  3682 mm
   +6644 ms T        D/C/E/F  99   6  82  82  komut  760/1000  yon    +90 rota   +120 hata  -30  rota  3676 mm
   +6656 ms T        D/C/E/F  91  16  77  79  komut  866/1000  yon    +91 rota   +116 hata  -25  rota  3669 mm
   +6666 ms T        D/C/E/F  92  38  78  82  komut  943/1000  yon    +91 rota   +112 hata  -21  rota  3662 mm
   +6676 ms T        D/C/E/F  92  38  78  80  komut  963/ 996  yon    +92 rota   +109 hata  -17  rota  3657 mm
   +6686 ms T        D/C/E/F  95  66  78  82  komut 1000/ 907  yon    +93 rota   +105 hata  -13  rota  3649 mm
   +6696 ms T        D/C/E/F  93  75  78  82  komut 1000/ 876  yon    +93 rota   +102 hata   -9  rota  3642 mm
   +6708 ms T        D/C/E/F  88  81  71  77  komut 1000/ 834  yon    +94 rota    +98 hata   -5  rota  3633 mm
   +6719 ms T        D/C/E/F  91  84  68  81  komut 1000/ 839  yon    +94 rota    +96 hata   -2  rota  3626 mm
   +6731 ms T        D/C/E/F  91  85  63  81  komut 1000/ 825  yon    +94 rota    +95 hata   -0  rota  3620 mm
   +6741 ms T        D/C/E/F  89  85  60  82  komut 1000/ 861  yon    +95 rota    +94 hata   +1  rota  3616 mm
   +6752 ms T        D/C/E/F  87  85  56  82  komut 1000/ 855  yon    +95 rota    +94 hata   +1  rota  3616 mm
   +6765 ms T        D/C/E/F  92  86  55  85  komut 1000/ 863  yon    +94 rota    +94 hata   +0  rota  3616 mm
   +6775 ms T        D/C/E/F  92  87  57  85  komut 1000/ 883  yon    +94 rota    +94 hata   +0  rota  3616 mm
   +6787 ms T        D/C/E/F  90  87  65  85  komut 1000/ 937  yon    +94 rota    +94 hata   -0  rota  3616 mm
   +6799 ms T        D/C/E/F  92  87  68  84  komut  993/ 966  yon    +93 rota    +93 hata   +0  rota  3611 mm
   +6809 ms T        D/C/E/F  92  85  72  85  komut  976/ 983  yon    +93 rota    +93 hata   +0  rota  3603 mm
   +6821 ms T        D/C/E/F  92  87  77  85  komut  968/ 991  yon    +93 rota    +92 hata   +0  rota  3594 mm
   +6848 ms T        D/C/E/F  92  88  81  85  komut  968/ 991  yon    +92 rota    +92 hata   +0  rota  3584 mm
   +6861 ms T        D/C/E/F  93  86  85  58  komut 1000/ 921  yon    +92 rota    +92 hata   -0  rota  3562 mm
   +6866 ms SAG_BAS  D/C/E/F  93  87  68   6  komut 1000/-1000  yon    +92 rota    +92 hata   -0  rota  3559 mm
   +6876 ms SAG      D/C/E/F  91  84  10   0  komut 1000/-1000  yon    +92 rota    +92 hata   -0  rota  3550 mm
   +6886 ms SAG      D/C/E/F  92  85   0  52  komut 1000/-1000  yon    +92 rota    +92 hata   -0  rota  3543 mm
   +6898 ms SAG      D/C/E/F  90  85  42  80  komut 1000/-1000  yon    +92 rota    +91 hata   +0  rota  3535 mm
   +6908 ms SAG      D/C/E/F  92  78  89  82  komut 1000/   0  yon    +92 rota    +91 hata   +1  rota  3531 mm
   +6918 ms SAG      D/C/E/F  94  73  90  80  komut 1000/   0  yon    +91 rota    +90 hata   +1  rota  3527 mm
   +6928 ms SAG      D/C/E/F  85  71  88  78  komut 1000/   0  yon    +91 rota    +90 hata   +1  rota  3524 mm
   +6938 ms SAG      D/C/E/F  87  79  88  80  komut 1000/   0  yon    +90 rota    +89 hata   +1  rota  3519 mm
   +6948 ms SAG      D/C/E/F  95  87  90  79  komut 1000/   0  yon    +89 rota    +88 hata   +1  rota  3515 mm
   +6958 ms SAG      D/C/E/F  95  89  89  85  komut 1000/   0  yon    +88 rota    +86 hata   +1  rota  3512 mm
   +6968 ms SAG      D/C/E/F  91  86  88  81  komut 1000/   0  yon    +87 rota    +84 hata   +2  rota  3506 mm
   +6978 ms SAG      D/C/E/F  93  85  88  87  komut 1000/   0  yon    +85 rota    +83 hata   +3  rota  3502 mm
   +6989 ms SAG      D/C/E/F  98  85  85  85  komut 1000/   0  yon    +83 rota    +81 hata   +3  rota  3499 mm
   +6999 ms SAG      D/C/E/F  89  83  87  85  komut 1000/   0  yon    +82 rota    +79 hata   +3  rota  3494 mm
   +7009 ms SAG      D/C/E/F  96  85  86  85  komut 1000/   0  yon    +80 rota    +77 hata   +3  rota  3491 mm
   +7019 ms SAG      D/C/E/F  89  83  83  88  komut 1000/   0  yon    +78 rota    +75 hata   +3  rota  3485 mm
   +7029 ms SAG      D/C/E/F  99  87  82  87  komut 1000/   0  yon    +76 rota    +72 hata   +3  rota  3482 mm
   +7039 ms SAG      D/C/E/F  92  84  85  87  komut 1000/   0  yon    +73 rota    +70 hata   +3  rota  3478 mm
   +7049 ms SAG      D/C/E/F  95  84  81  84  komut 1000/   0  yon    +71 rota    +67 hata   +3  rota  3474 mm
   +7060 ms SAG      D/C/E/F  96  84  85  89  komut 1000/   0  yon    +68 rota    +65 hata   +3  rota  3467 mm
   +7070 ms SAG      D/C/E/F  92  82  84  82  komut 1000/   0  yon    +65 rota    +62 hata   +3  rota  3464 mm
   +7080 ms SAG      D/C/E/F  93  83  84  90  komut 1000/   0  yon    +63 rota    +60 hata   +3  rota  3459 mm
   +7091 ms SAG      D/C/E/F  95  83  85  83  komut 1000/   0  yon    +60 rota    +57 hata   +3  rota  3456 mm
   +7101 ms SAG      D/C/E/F  93  80  82  83  komut 1000/   0  yon    +57 rota    +55 hata   +2  rota  3452 mm
   +7111 ms SAG      D/C/E/F  91  82  84  89  komut 1000/   0  yon    +54 rota    +52 hata   +2  rota  3448 mm
   +7122 ms SAG      D/C/E/F  93  81  82  85  komut 1000/   0  yon    +51 rota    +50 hata   +1  rota  3444 mm
   +7132 ms SAG      D/C/E/F  91  83  86  88  komut 1000/   0  yon    +48 rota    +48 hata   +1  rota  3440 mm
   +7142 ms SAG      D/C/E/F  90  84  81  88  komut 1000/   0  yon    +45 rota    +45 hata   -0  rota  3437 mm
   +7152 ms SAG      D/C/E/F  89  84  84  85  komut 1000/   0  yon    +42 rota    +44 hata   -1  rota  3433 mm
   +7162 ms SAG      D/C/E/F  90  86  85  87  komut 1000/   0  yon    +40 rota    +40 hata   -0  rota  3426 mm
   +7172 ms SAG      D/C/E/F  89  86  84  84  komut 1000/   0  yon    +37 rota    +35 hata   +1  rota  3418 mm
   +7183 ms SAG      D/C/E/F  90  88  86  85  komut 1000/   0  yon    +33 rota    +33 hata   +1  rota  3413 mm
   +7193 ms SAG      D/C/E/F  90  88  88  86  komut 1000/   0  yon    +30 rota    +30 hata   -0  rota  3409 mm
   +7203 ms SAG      D/C/E/F  91  90  89  84  komut 1000/   0  yon    +27 rota    +28 hata   -1  rota  3405 mm
   +7213 ms SAG      D/C/E/F  90  89  87  85  komut 1000/   0  yon    +24 rota    +25 hata   -1  rota  3400 mm
   +7224 ms SAG      D/C/E/F  90  90  91  82  komut 1000/   0  yon    +21 rota    +22 hata   -2  rota  3397 mm
   +7235 ms SAG      D/C/E/F  91  93  91  39  komut 1000/   0  yon    +17 rota    +19 hata   -2  rota  3388 mm
   +7248 ms SAG      D/C/E/F  89  94  93   0  komut 1000/   0  yon    +13 rota    +15 hata   -2  rota  3382 mm
   +7259 ms SAG      D/C/E/F  91  93  94   6  komut 1000/   0  yon    +10 rota    +11 hata   -1  rota  3372 mm
   +7269 ms SAG      D/C/E/F  89  94  93  56  komut 1000/   0  yon     +7 rota     +8 hata   -1  rota  3366 mm
   +7279 ms SAG      D/C/E/F  91  95  95  83  komut 1000/   0  yon     +4 rota     +6 hata   -2  rota  3354 mm
   +7289 ms SAG      D/C/E/F  91  94  86  84  komut 1000/   0  yon     +1 rota     +4 hata   -4  rota  3346 mm
   +7294 ms SAG      D/C/E/F  91  95  30  84  komut 1000/   0  yon     -0 rota     +3 hata   -4  rota  3346 mm
   +7304 ms SAG_BIT  D/C/E/F  89  91   0  84  komut  150/1000  yon     -4 rota     +3 hata   -7  rota  3339 mm
   +7314 ms T        D/C/E/F  89  91  23  84  komut  150/1000  yon     -7 rota     +2 hata  -10  rota  3336 mm
   +7324 ms T        D/C/E/F  89  88  76  83  komut  150/1000  yon    -10 rota     +2 hata  -12  rota  3332 mm
   +7334 ms T        D/C/E/F  89  49  88  83  komut  150/1000  yon    -13 rota     +2 hata  -15  rota  3328 mm
   +7344 ms T        D/C/E/F  89   4  90  83  komut  150/1000  yon    -15 rota     +2 hata  -17  rota  3324 mm
   +7356 ms T        D/C/E/F  95   0  90  81  komut  302/1000  yon    -16 rota     +2 hata  -18  rota  3320 mm
   +7366 ms T        D/C/E/F  92  18  94  87  komut  478/1000  yon    -17 rota     +2 hata  -19  rota  3315 mm
   +7377 ms T        D/C/E/F  93  45  93  81  komut  772/1000  yon    -18 rota     +2 hata  -19  rota  3310 mm
   +7389 ms T        D/C/E/F  98  61  91  88  komut  995/ 964  yon    -17 rota     +2 hata  -19  rota  3305 mm
   +7400 ms T        D/C/E/F  99  68  87  80  komut 1000/ 959  yon    -17 rota     +2 hata  -19  rota  3299 mm
   +7412 ms T        D/C/E/F  88  76  90  83  komut 1000/ 925  yon    -17 rota     +2 hata  -19  rota  3292 mm
   +7422 ms T        D/C/E/F  96  78  88  84  komut 1000/ 935  yon    -16 rota     +2 hata  -18  rota  3286 mm
   +7433 ms T        D/C/E/F  95  77  87  79  komut 1000/ 906  yon    -15 rota     +2 hata  -17  rota  3281 mm
   +7443 ms T        D/C/E/F  87  76  89  80  komut  996/ 963  yon    -15 rota     +2 hata  -17  rota  3273 mm
   +7454 ms T        D/C/E/F  95  79  85  86  komut  998/ 961  yon    -14 rota     +2 hata  -17  rota  3267 mm
   +7466 ms T        D/C/E/F  92  77  85  85  komut  988/ 971  yon    -14 rota     +2 hata  -16  rota  3258 mm
   +7478 ms T        D/C/E/F  89  80  85  82  komut 1000/ 940  yon    -14 rota     +2 hata  -16  rota  3252 mm
   +7489 ms T        D/C/E/F  86  78  83  87  komut  976/ 983  yon    -14 rota     +2 hata  -16  rota  3243 mm
   +7501 ms T        D/C/E/F  83  79  83  88  komut  986/ 973  yon    -14 rota     +2 hata  -16  rota  3237 mm
   +7511 ms T        D/C/E/F  66  80  83  83  komut  930/1000  yon    -14 rota     +2 hata  -16  rota  3228 mm
   +7521 ms T        D/C/E/F  48  82  82  87  komut  888/1000  yon    -14 rota     +2 hata  -16  rota  3221 mm
   +7526 ms SOL_BAS  D/C/E/F  31  82  84  87  komut -1000/1000  yon    -14 rota     +2 hata  -16  rota  3219 mm
   +7536 ms SOL      D/C/E/F  15  81  81  83  komut -1000/1000  yon    -14 rota     +2 hata  -16  rota  3210 mm
   +7546 ms SOL      D/C/E/F   4  80  82  84  komut -1000/1000  yon    -14 rota     +2 hata  -16  rota  3203 mm
   +7556 ms SOL      D/C/E/F   0  79  82  82  komut -1000/1000  yon    -13 rota     +2 hata  -16  rota  3197 mm
   +7566 ms SOL      D/C/E/F   0  80  82  84  komut -1000/1000  yon    -13 rota     +2 hata  -16  rota  3192 mm
   +7576 ms SOL      D/C/E/F   0  79  83  87  komut    0/1000  yon    -13 rota     +2 hata  -15  rota  3189 mm
   +7586 ms SOL      D/C/E/F   0  84  84  85  komut    0/1000  yon    -12 rota     +2 hata  -14  rota  3185 mm
   +7596 ms SOL      D/C/E/F   0  84  84  87  komut    0/1000  yon    -11 rota     +2 hata  -13  rota  3181 mm
   +7606 ms SOL      D/C/E/F  23  86  84  90  komut    0/1000  yon    -10 rota     +2 hata  -12  rota  3177 mm
   +7616 ms SOL      D/C/E/F  65  82  83  87  komut    0/1000  yon     -8 rota     +3 hata  -11  rota  3173 mm
   +7626 ms SOL      D/C/E/F  93  92  86  87  komut    0/1000  yon     -7 rota     +2 hata   -9  rota  3168 mm
   +7636 ms SOL      D/C/E/F  98  92  85  85  komut    0/1000  yon     -5 rota     +2 hata   -7  rota  3164 mm
   +7647 ms SOL      D/C/E/F  96  92  85  87  komut    0/1000  yon     -3 rota     +2 hata   -5  rota  3161 mm
   +7657 ms SOL      D/C/E/F  98  95  89  87  komut    0/1000  yon     -1 rota     +2 hata   -3  rota  3115 mm
   +7669 ms SOL      D/C/E/F  94  93  90  85  komut    0/1000  yon     +2 rota     +2 hata   +0  rota  3055 mm
   +7679 ms SOL      D/C/E/F 100  96  92  85  komut    0/1000  yon     +5 rota     +4 hata   +0  rota  2992 mm
   +7690 ms SOL      D/C/E/F  93  95  90  87  komut    0/1000  yon     +8 rota     +7 hata   +0  rota  2912 mm
   +7701 ms SOL      D/C/E/F  98  96  92  83  komut    0/1000  yon    +10 rota     +9 hata   +1  rota  2906 mm
   +7711 ms SOL      D/C/E/F  96  98  92  88  komut    0/1000  yon    +13 rota    +12 hata   +1  rota  2902 mm
   +7721 ms SOL      D/C/E/F  94  96  92  83  komut    0/1000  yon    +15 rota    +16 hata   -1  rota  2892 mm
   +7731 ms SOL      D/C/E/F  98  97  94  86  komut    0/1000  yon    +18 rota    +19 hata   -1  rota  2886 mm
   +7758 ms SOL      D/C/E/F  94  96  93  83  komut    0/1000  yon    +21 rota    +21 hata   -0  rota  2882 mm
   +7770 ms SOL      D/C/E/F 100  97  94  85  komut    0/1000  yon    +29 rota    +27 hata   +2  rota  2872 mm
   +7780 ms SOL      D/C/E/F  95  95  94  85  komut    0/1000  yon    +32 rota    +31 hata   +0  rota  2864 mm
   +7791 ms SOL      D/C/E/F  99  95  95  85  komut    0/1000  yon    +35 rota    +36 hata   -1  rota  2854 mm
   +7802 ms SOL      D/C/E/F  97  95  94  85  komut    0/1000  yon    +38 rota    +39 hata   -0  rota  2851 mm
   +7812 ms SOL      D/C/E/F  93  92  96  84  komut    0/1000  yon    +41 rota    +40 hata   +1  rota  2847 mm
   +7822 ms SOL      D/C/E/F  94  91  94  84  komut    0/1000  yon    +44 rota    +43 hata   +1  rota  2843 mm
   +7832 ms SOL      D/C/E/F  89  89  95  84  komut    0/1000  yon    +47 rota    +45 hata   +2  rota  2838 mm
   +7842 ms SOL      D/C/E/F  74  90  94  84  komut    0/1000  yon    +50 rota    +50 hata   +0  rota  2830 mm
   +7853 ms SOL      D/C/E/F  34  89  94  84  komut    0/1000  yon    +54 rota    +54 hata   -1  rota  2823 mm
   +7863 ms SOL      D/C/E/F   0  87  93  84  komut    0/1000  yon    +56 rota    +56 hata   -0  rota  2819 mm
   +7873 ms SOL      D/C/E/F   0  86  93  84  komut    0/1000  yon    +60 rota    +59 hata   +1  rota  2815 mm
   +7883 ms SOL      D/C/E/F  21  83  91  84  komut    0/1000  yon    +63 rota    +61 hata   +1  rota  2811 mm
   +7893 ms SOL      D/C/E/F  68  77  92  85  komut    0/1000  yon    +66 rota    +64 hata   +2  rota  2807 mm
   +7901 ms SOL      D/C/E/F  94  51  89  84  komut    0/1000  yon    +68 rota    +66 hata   +2  rota  2805 mm
   +7913 ms SOL_BIT  D/C/E/F  89  10  87  85  komut 1000/ 150  yon    +72 rota    +69 hata   +4  rota  2799 mm
   +7923 ms T        D/C/E/F  92   0  83  80  komut 1000/ 150  yon    +75 rota    +71 hata   +5  rota  2796 mm
   +7933 ms T        D/C/E/F  91   4  82  81  komut 1000/ 150  yon    +78 rota    +73 hata   +6  rota  2792 mm
   +7943 ms T        D/C/E/F  93  34  80  82  komut 1000/ 150  yon    +81 rota    +75 hata   +5  rota  2787 mm
   +7954 ms T        D/C/E/F  92  70  79  86  komut 1000/ 150  yon    +82 rota    +78 hata   +5  rota  2782 mm
   +7966 ms T        D/C/E/F  92  80  62  85  komut 1000/ 632  yon    +84 rota    +80 hata   +4  rota  2778 mm
   +7977 ms T        D/C/E/F  92  83  50  84  komut 1000/ 728  yon    +84 rota    +82 hata   +3  rota  2773 mm
   +7989 ms T        D/C/E/F  88  83  45  89  komut 1000/ 790  yon    +85 rota    +84 hata   +0  rota  2766 mm
   +8000 ms T        D/C/E/F  91  82  43  85  komut 1000/ 825  yon    +85 rota    +85 hata   -1  rota  2762 mm
   +8010 ms T        D/C/E/F  88  82  43  88  komut 1000/ 854  yon    +84 rota    +87 hata   -3  rota  2756 mm
   +8020 ms T        D/C/E/F  95  81  50  85  komut 1000/ 956  yon    +84 rota    +88 hata   -4  rota  2751 mm
   +8031 ms T        D/C/E/F  88  78  60  85  komut  916/1000  yon    +83 rota    +89 hata   -6  rota  2746 mm
   +8041 ms T        D/C/E/F  91  77  72  83  komut  856/1000  yon    +83 rota    +90 hata   -8  rota  2739 mm
   +8053 ms T        D/C/E/F  95  68  77  84  komut  844/1000  yon    +82 rota    +91 hata  -10  rota  2730 mm
   +8066 ms T        D/C/E/F  91  49  80  85  komut  772/1000  yon    +81 rota    +92 hata  -11  rota  2723 mm
   +8076 ms T        D/C/E/F  96  34  83  84  komut  722/1000  yon    +81 rota    +92 hata  -11  rota  2717 mm
   +8087 ms T        D/C/E/F  95  12  81  84  komut  634/1000  yon    +81 rota    +92 hata  -11  rota  2708 mm
   +8098 ms T        D/C/E/F  96   4  82  83  komut  652/1000  yon    +81 rota    +92 hata  -11  rota  2700 mm
   +8109 ms T        D/C/E/F  94   2  85  85  komut  659/1000  yon    +82 rota    +93 hata  -11  rota  2694 mm
   +8121 ms T        D/C/E/F  95   1  86  84  komut  673/1000  yon    +82 rota    +93 hata  -11  rota  2685 mm
   +8133 ms T        D/C/E/F  95   0  87  84  komut  680/1000  yon    +83 rota    +94 hata  -11  rota  2677 mm
   +8143 ms T        D/C/E/F  94   0  87  84  komut  697/1000  yon    +83 rota    +94 hata  -11  rota  2670 mm
   +8155 ms T        D/C/E/F  94   2  90  85  komut  704/1000  yon    +84 rota    +96 hata  -11  rota  2664 mm
   +8166 ms T        D/C/E/F  94   7  90  85  komut  755/1000  yon    +85 rota    +98 hata  -13  rota  2655 mm
   +8177 ms T        D/C/E/F  94  13  91  85  komut  774/1000  yon    +86 rota    +99 hata  -13  rota  2650 mm
   +8190 ms T        D/C/E/F  93  22  92  86  komut  818/1000  yon    +87 rota   +102 hata  -15  rota  2642 mm
   +8200 ms T        D/C/E/F  92  30  92  86  komut  854/1000  yon    +88 rota   +103 hata  -15  rota  2635 mm
   +8211 ms T        D/C/E/F  92  40  91  85  komut  913/1000  yon    +89 rota   +102 hata  -13  rota  2627 mm
   +8223 ms T        D/C/E/F  92  56  89  85  komut  998/ 961  yon    +90 rota    +99 hata   -9  rota  2618 mm
   +8236 ms T        D/C/E/F  92  78  88  85  komut 1000/ 885  yon    +91 rota    +95 hata   -4  rota  2609 mm
   +8246 ms T        D/C/E/F  91  85  85  85  komut 1000/ 871  yon    +92 rota    +91 hata   +0  rota  2602 mm
   +8257 ms T        D/C/E/F  92  87  83  86  komut 1000/ 939  yon    +92 rota    +87 hata   +5  rota  2593 mm
   +8270 ms T        D/C/E/F  89  87  78  86  komut 1000/ 899  yon    +93 rota    +85 hata   +7  rota  2586 mm
   +8281 ms T        D/C/E/F  88  89  76  87  komut 1000/ 907  yon    +93 rota    +85 hata   +8  rota  2576 mm
   +8293 ms T        D/C/E/F  90  88  76  86  komut 1000/ 935  yon    +93 rota    +85 hata   +8  rota  2567 mm
   +8304 ms T        D/C/E/F  88  88  76  87  komut 1000/ 948  yon    +93 rota    +85 hata   +7  rota  2559 mm
   +8315 ms T        D/C/E/F  90  87  75  87  komut 1000/ 947  yon    +92 rota    +87 hata   +6  rota  2552 mm
   +8326 ms T        D/C/E/F  89  87  77  88  komut 1000/ 958  yon    +92 rota    +88 hata   +4  rota  2543 mm
   +8338 ms T        D/C/E/F  89  86  80  88  komut  970/ 989  yon    +92 rota    +90 hata   +2  rota  2534 mm
   +8348 ms T        D/C/E/F  92  85  84  87  komut  945/1000  yon    +92 rota    +91 hata   +1  rota  2527 mm
   +8361 ms T        D/C/E/F  92  82  86  88  komut  979/ 980  yon    +92 rota    +92 hata   -1  rota  2518 mm
   +8371 ms T        D/C/E/F  90  80  85  87  komut  980/ 979  yon    +92 rota    +93 hata   -1  rota  2510 mm
   +8382 ms T        D/C/E/F  91  80  85  87  komut  973/ 986  yon    +92 rota    +93 hata   -1  rota  2503 mm
   +8392 ms T        D/C/E/F  91  80  85  87  komut  977/ 982  yon    +92 rota    +93 hata   -1  rota  2493 mm
   +8403 ms T        D/C/E/F  92  77  85  87  komut  938/1000  yon    +92 rota    +93 hata   -1  rota  2486 mm
   +8413 ms T        D/C/E/F  94  79  84  87  komut 1000/ 949  yon    +92 rota    +93 hata   -1  rota  2478 mm
   +8424 ms T        D/C/E/F  92  78  82  84  komut  995/ 964  yon    +92 rota    +93 hata   -1  rota  2470 mm
   +8436 ms T        D/C/E/F  94  78  81  84  komut  992/ 967  yon    +92 rota    +93 hata   -1  rota  2460 mm
   +8446 ms T        D/C/E/F  92  79  80  86  komut  991/ 968  yon    +92 rota    +93 hata   -1  rota  2452 mm
   +8457 ms T        D/C/E/F  94  78  81  84  komut  987/ 972  yon    +92 rota    +93 hata   -0  rota  2442 mm
   +8468 ms T        D/C/E/F  93  79  82  86  komut  979/ 980  yon    +92 rota    +93 hata   -0  rota  2435 mm
   +8479 ms T        D/C/E/F  92  78  81  85  komut  974/ 985  yon    +92 rota    +93 hata   -1  rota  2426 mm
   +8490 ms T        D/C/E/F  91  77  83  87  komut  949/1000  yon    +92 rota    +93 hata   -1  rota  2416 mm
   +8501 ms T        D/C/E/F  91  76  81  85  komut  982/ 977  yon    +92 rota    +93 hata   -1  rota  2409 mm
   +8511 ms T        D/C/E/F  93  77  82  87  komut  979/ 980  yon    +92 rota    +93 hata   -1  rota  2401 mm
   +8521 ms T        D/C/E/F  92  77  81  86  komut  981/ 978  yon    +92 rota    +93 hata   -1  rota  2394 mm
   +8532 ms T        D/C/E/F  94  77  81  85  komut  985/ 974  yon    +92 rota    +93 hata   -1  rota  2385 mm
   +8543 ms T        D/C/E/F  93  77  81  85  komut  980/ 979  yon    +92 rota    +93 hata   -1  rota  2377 mm
   +8554 ms T        D/C/E/F  92  79  82  85  komut  980/ 979  yon    +92 rota    +93 hata   -1  rota  2369 mm
   +8565 ms T        D/C/E/F  92  77  82  85  komut  984/ 975  yon    +92 rota    +93 hata   -1  rota  2360 mm
   +8576 ms T        D/C/E/F  91  77  83  85  komut  953/1000  yon    +92 rota    +93 hata   -1  rota  2351 mm
   +8586 ms T        D/C/E/F  92  80  84  85  komut  963/ 996  yon    +92 rota    +94 hata   -2  rota  2344 mm
   +8596 ms T        D/C/E/F  93  79  85  85  komut  970/ 989  yon    +92 rota    +95 hata   -3  rota  2336 mm
   +8621 ms T        D/C/E/F  92  81  86  83  komut 1000/ 958  yon    +92 rota    +96 hata   -4  rota  2326 mm
   +8633 ms T        D/C/E/F  92  81  86  85  komut  997/ 962  yon    +92 rota    +98 hata   -6  rota  2306 mm
   +8644 ms T        D/C/E/F  92  82  87  85  komut  995/ 964  yon    +93 rota    +97 hata   -4  rota  2299 mm
   +8655 ms T        D/C/E/F  93  85  88  84  komut  982/ 977  yon    +93 rota    +95 hata   -2  rota  2290 mm
   +8666 ms T        D/C/E/F  94  86  89  86  komut  979/ 980  yon    +93 rota    +93 hata   +0  rota  2281 mm
   +8678 ms T        D/C/E/F  93  87  89  87  komut  984/ 975  yon    +93 rota    +90 hata   +3  rota  2272 mm
   +8690 ms T        D/C/E/F  92  87  89  86  komut  970/ 989  yon    +93 rota    +88 hata   +4  rota  2263 mm
   +8701 ms T        D/C/E/F  91  86  90  87  komut  969/ 990  yon    +93 rota    +88 hata   +5  rota  2253 mm
   +8712 ms T        D/C/E/F  77  84  88  86  komut  953/1000  yon    +93 rota    +88 hata   +4  rota  2246 mm
   +8723 ms T        D/C/E/F  64  81  90  85  komut  879/1000  yon    +93 rota    +89 hata   +3  rota  2238 mm
   +8735 ms T        D/C/E/F  67  79  89  85  komut  894/1000  yon    +93 rota    +90 hata   +3  rota  2230 mm
   +8745 ms T        D/C/E/F  87  79  88  85  komut  949/1000  yon    +93 rota    +91 hata   +2  rota  2221 mm
   +8756 ms T        D/C/E/F  92  82  88  85  komut  970/ 989  yon    +93 rota    +92 hata   +1  rota  2212 mm
   +8767 ms T        D/C/E/F  84  81  88  84  komut  967/ 992  yon    +93 rota    +93 hata   -0  rota  2203 mm
   +8772 ms SOL_BAS  D/C/E/F  24  81  86  81  komut -1000/1000  yon    +93 rota    +93 hata   -0  rota  2200 mm
   +8783 ms SOL      D/C/E/F   0  28  84  81  komut -1000/1000  yon    +93 rota    +93 hata   -0  rota  2192 mm
   +8796 ms SOL      D/C/E/F  28   0  81  80  komut -1000/1000  yon    +93 rota    +94 hata   -1  rota  2180 mm
   +8808 ms SOL      D/C/E/F  81  28  84  84  komut -1000/1000  yon    +93 rota    +95 hata   -1  rota  2175 mm
   +8818 ms SOL      D/C/E/F  92  75  90  85  komut    0/1000  yon    +94 rota    +95 hata   -2  rota  2170 mm
   +8830 ms SOL      D/C/E/F  95  85  89  84  komut    0/1000  yon    +95 rota    +97 hata   -2  rota  2164 mm
   +8840 ms SOL      D/C/E/F  91  83  87  84  komut    0/1000  yon    +96 rota    +98 hata   -2  rota  2160 mm
   +8850 ms SOL      D/C/E/F  96  81  86  84  komut    0/1000  yon    +97 rota    +99 hata   -1  rota  2155 mm
   +8860 ms SOL      D/C/E/F  94  81  87  85  komut    0/1000  yon    +99 rota   +100 hata   -1  rota  2152 mm
   +8870 ms SOL      D/C/E/F  97  85  87  83  komut    0/1000  yon   +101 rota   +101 hata   -0  rota  2147 mm
   +8881 ms SOL      D/C/E/F  96  81  88  87  komut    0/1000  yon   +103 rota   +103 hata   +0  rota  2143 mm
   +8891 ms SOL      D/C/E/F  91  83  86  81  komut    0/1000  yon   +105 rota   +105 hata   +1  rota  2139 mm
   +8901 ms SOL      D/C/E/F 100  83  88  87  komut    0/1000  yon   +108 rota   +107 hata   +1  rota  2135 mm
   +8911 ms SOL      D/C/E/F  92  79  85  85  komut    0/1000  yon   +110 rota   +109 hata   +2  rota  2131 mm
   +8922 ms SOL      D/C/E/F  92  83  83  79  komut    0/1000  yon   +113 rota   +112 hata   +1  rota  2124 mm
   +8933 ms SOL      D/C/E/F  92  82  84  86  komut    0/1000  yon   +116 rota   +116 hata   -0  rota  2118 mm
   +8943 ms SOL      D/C/E/F  98  80  83  84  komut    0/1000  yon   +118 rota   +119 hata   -1  rota  2111 mm
   +8954 ms SOL      D/C/E/F  98  83  85  88  komut    0/1000  yon   +121 rota   +122 hata   -1  rota  2108 mm
   +8964 ms SOL      D/C/E/F  95  81  84  82  komut    0/1000  yon   +123 rota   +124 hata   -0  rota  2104 mm
   +8974 ms SOL      D/C/E/F  99  83  86  85  komut    0/1000  yon   +126 rota   +126 hata   -0  rota  2100 mm
   +8985 ms SOL      D/C/E/F  94  81  84  83  komut    0/1000  yon   +129 rota   +129 hata   +0  rota  2094 mm
   +8995 ms SOL      D/C/E/F  98  84  85  83  komut    0/1000  yon   +132 rota   +131 hata   +1  rota  2091 mm
   +9005 ms SOL      D/C/E/F  96  86  84  82  komut    0/1000  yon   +135 rota   +134 hata   +1  rota  2086 mm
   +9015 ms SOL      D/C/E/F  95  86  84  83  komut    0/1000  yon   +138 rota   +136 hata   +2  rota  2082 mm
   +9025 ms SOL      D/C/E/F  97  89  85  82  komut    0/1000  yon   +141 rota   +140 hata   +2  rota  2076 mm
   +9036 ms SOL      D/C/E/F  96  90  84  83  komut    0/1000  yon   +144 rota   +144 hata   +1  rota  2070 mm
   +9046 ms SOL      D/C/E/F  96  90  84  82  komut    0/1000  yon   +147 rota   +147 hata   -0  rota  2063 mm
   +9056 ms SOL      D/C/E/F  88  92  86  83  komut    0/1000  yon   +150 rota   +150 hata   +1  rota  2059 mm
   +9066 ms SOL      D/C/E/F  74  93  87  82  komut    0/1000  yon   +153 rota   +152 hata   +1  rota  2055 mm
   +9076 ms SOL      D/C/E/F  80  94  88  83  komut    0/1000  yon   +156 rota   +154 hata   +2  rota  2051 mm
   +9087 ms SOL      D/C/E/F  89  95  91  85  komut    0/1000  yon   +160 rota   +157 hata   +2  rota  2046 mm
   +9098 ms SOL      D/C/E/F  93  97  92  83  komut    0/1000  yon   +163 rota   +162 hata   +1  rota  2038 mm
   +9108 ms SOL      D/C/E/F  95  95  92  83  komut    0/1000  yon   +166 rota   +166 hata   +0  rota  2031 mm
   +9119 ms SOL      D/C/E/F  96  87  94  84  komut    0/1000  yon   +169 rota   +168 hata   +1  rota  2027 mm
   +9130 ms SOL      D/C/E/F  98  81  93  83  komut    0/1000  yon   +173 rota   +172 hata   +1  rota  2020 mm
   +9140 ms SOL      D/C/E/F  96  89  96  83  komut    0/1000  yon   +176 rota   +176 hata   -0  rota  2010 mm
   +9150 ms SOL      D/C/E/F  94  95  95  84  komut    0/1000  yon   +179 rota   +179 hata   -1  rota  1963 mm
   +9160 ms SOL      D/C/E/F  95  94  93  83  komut    0/1000  yon   +182 rota   +183 hata   -1  rota  1903 mm
   +9170 ms SOL      D/C/E/F  92  91  94  81  komut    0/1000  yon   +185 rota   +185 hata   -0  rota  1846 mm
   +9180 ms SOL      D/C/E/F  95  94  93  81  komut    0/1000  yon   +188 rota   +188 hata   +0  rota  1790 mm
   +9192 ms SOL      D/C/E/F  94  92  93  79  komut    0/1000  yon   +192 rota   +191 hata   +1  rota  1772 mm
   +9202 ms SOL      D/C/E/F  92  89  94  81  komut    0/1000  yon   +195 rota   +194 hata   +1  rota  1768 mm
   +9212 ms SOL      D/C/E/F  90  91  95  82  komut    0/1000  yon   +198 rota   +198 hata   +0  rota  1764 mm
   +9223 ms SOL      D/C/E/F  63  87  94  80  komut    0/1000  yon   +201 rota   +202 hata   -1  rota  1760 mm
   +9233 ms SOL      D/C/E/F  16  89  94  81  komut    0/1000  yon   +205 rota   +207 hata   -2  rota  1756 mm
   +9243 ms SOL      D/C/E/F   0  87  93  82  komut    0/1000  yon   +208 rota   +211 hata   -4  rota  1752 mm
   +9253 ms SOL      D/C/E/F  17  83  94  81  komut    0/1000  yon   +211 rota   +212 hata   -2  rota  1752 mm
   +9263 ms SOL      D/C/E/F  71  80  89  80  komut    0/1000  yon   +214 rota   +211 hata   +2  rota  1752 mm
   +9273 ms SOL      D/C/E/F  93  72  91  83  komut    0/1000  yon   +217 rota   +215 hata   +1  rota  1749 mm
   +9284 ms SOL      D/C/E/F  94  29  91  82  komut    0/1000  yon   +220 rota   +220 hata   -0  rota  1745 mm
   +9285 ms SOL      D/C/E/F  94  29  91  82  komut    0/1000  yon   +220 rota   +220 hata   -0  rota  1745 mm
   +9297 ms SOL_BIT  D/C/E/F  90   0  86  79  komut 1000/ 150  yon   +225 rota   +227 hata   -2  rota  1738 mm
   +9307 ms T        D/C/E/F  91   5  86  78  komut 1000/ 150  yon   +228 rota   +231 hata   -3  rota  1735 mm
   +9317 ms T        D/C/E/F  90  49  81  78  komut 1000/ 150  yon   +230 rota   +234 hata   -3  rota  1731 mm
   +9327 ms T        D/C/E/F  90  79  56  79  komut 1000/ 150  yon   +233 rota   +237 hata   -4  rota  1727 mm
   +9338 ms T        D/C/E/F  89  80  19  81  komut 1000/ 150  yon   +235 rota   +239 hata   -5  rota  1723 mm
   +9349 ms T        D/C/E/F  93  82   0  86  komut 1000/ 350  yon   +236 rota   +241 hata   -5  rota  1706 mm
   +9360 ms T        D/C/E/F  95  83   0  85  komut 1000/ 443  yon   +237 rota   +242 hata   -5  rota  1685 mm
   +9371 ms T        D/C/E/F  94  84   0  89  komut 1000/ 583  yon   +237 rota   +242 hata   -6  rota  1624 mm
   +9383 ms T        D/C/E/F  95  84   0  80  komut 1000/ 642  yon   +236 rota   +243 hata   -6  rota  1599 mm
   +9394 ms T        D/C/E/F  90  84   0  89  komut 1000/ 718  yon   +236 rota   +243 hata   -7  rota  1593 mm
   +9406 ms T        D/C/E/F  96  85   0  81  komut 1000/ 689  yon   +235 rota   +243 hata   -8  rota  1586 mm
   +9416 ms T        D/C/E/F  90  84   0  85  komut 1000/ 755  yon   +234 rota   +243 hata   -8  rota  1580 mm
   +9427 ms T        D/C/E/F  95  84   0  82  komut 1000/ 767  yon   +233 rota   +242 hata   -9  rota  1575 mm
   +9440 ms T        D/C/E/F  93  83  11  88  komut 1000/ 820  yon   +232 rota   +242 hata  -10  rota  1566 mm
   +9452 ms T        D/C/E/F  97  83  50  77  komut  963/ 996  yon   +231 rota   +242 hata  -11  rota  1560 mm
   +9462 ms T        D/C/E/F  90  82  67  86  komut  897/1000  yon   +230 rota   +242 hata  -12  rota  1554 mm
   +9472 ms T        D/C/E/F  96  83  76  79  komut  934/1000  yon   +229 rota   +242 hata  -13  rota  1548 mm
   +9484 ms T        D/C/E/F  93  80  78  85  komut  891/1000  yon   +229 rota   +242 hata  -13  rota  1542 mm
   +9496 ms T        D/C/E/F  95  62  81  85  komut  832/1000  yon   +228 rota   +242 hata  -14  rota  1531 mm
   +9508 ms T        D/C/E/F  92  47  82  82  komut  781/1000  yon   +228 rota   +242 hata  -14  rota  1525 mm
   +9533 ms T        D/C/E/F  93  36  83  82  komut  711/1000  yon   +228 rota   +242 hata  -14  rota  1518 mm
   +9547 ms T        D/C/E/F  93  21  84  82  komut  723/1000  yon   +228 rota   +242 hata  -14  rota  1497 mm
   +9560 ms T        D/C/E/F  93  20  89  80  komut  753/1000  yon   +228 rota   +242 hata  -14  rota  1487 mm
   +9570 ms T        D/C/E/F  92  19  89  81  komut  750/1000  yon   +229 rota   +243 hata  -14  rota  1480 mm
   +9583 ms T        D/C/E/F  90  20  88  83  komut  762/1000  yon   +229 rota   +243 hata  -13  rota  1473 mm
   +9594 ms T        D/C/E/F  90  21  90  81  komut  794/1000  yon   +230 rota   +243 hata  -13  rota  1466 mm
   +9606 ms T        D/C/E/F  89  31  90  84  komut  829/1000  yon   +231 rota   +243 hata  -12  rota  1456 mm
   +9618 ms T        D/C/E/F  90  36  90  80  komut  879/1000  yon   +232 rota   +243 hata  -11  rota  1449 mm
   +9628 ms T        D/C/E/F  91  47  91  84  komut  906/1000  yon   +232 rota   +243 hata  -10  rota  1441 mm
   +9638 ms T        D/C/E/F  93  59  90  82  komut  966/ 993  yon   +233 rota   +242 hata   -9  rota  1434 mm
   +9650 ms T        D/C/E/F  94  69  89  82  komut 1000/ 951  yon   +234 rota   +242 hata   -8  rota  1424 mm
   +9663 ms T        D/C/E/F  93  78  88  70  komut 1000/ 850  yon   +235 rota   +242 hata   -7  rota  1416 mm
   +9673 ms T        D/C/E/F  94  83  85  58  komut 1000/ 816  yon   +235 rota   +242 hata   -7  rota  1410 mm
   +9684 ms T        D/C/E/F  94  89  82  57  komut 1000/ 831  yon   +236 rota   +242 hata   -6  rota  1403 mm
   +9694 ms T        D/C/E/F  93  89  78  58  komut 1000/ 811  yon   +236 rota   +242 hata   -6  rota  1392 mm
   +9705 ms T        D/C/E/F  91  89  73  72  komut 1000/ 848  yon   +236 rota   +242 hata   -6  rota  1385 mm
   +9717 ms T        D/C/E/F  89  87  71  80  komut 1000/ 895  yon   +236 rota   +242 hata   -6  rota  1378 mm
   +9728 ms T        D/C/E/F  91  86  71  81  komut 1000/ 918  yon   +236 rota   +243 hata   -7  rota  1370 mm
   +9739 ms T        D/C/E/F  91  85  69  73  komut 1000/ 895  yon   +236 rota   +243 hata   -7  rota  1358 mm
   +9744 ms SAG_BAS  D/C/E/F  92  86  69  28  komut 1000/-1000  yon   +236 rota   +243 hata   -7  rota  1358 mm
   +9757 ms SAG      D/C/E/F  90  83  47   0  komut 1000/-1000  yon   +235 rota   +243 hata   -8  rota  1347 mm
   +9767 ms SAG      D/C/E/F  89  81   8  15  komut 1000/-1000  yon   +235 rota   +243 hata   -8  rota  1340 mm
   +9777 ms SAG      D/C/E/F  88  83   3  66  komut 1000/-1000  yon   +235 rota   +243 hata   -8  rota  1334 mm
   +9788 ms SAG      D/C/E/F  93  83  82  82  komut 1000/   0  yon   +234 rota   +242 hata   -8  rota  1330 mm
   +9799 ms SAG      D/C/E/F  92  82  87  86  komut 1000/   0  yon   +233 rota   +241 hata   -8  rota  1323 mm
   +9809 ms SAG      D/C/E/F  89  81  82  83  komut 1000/   0  yon   +232 rota   +240 hata   -8  rota  1320 mm
   +9819 ms SAG      D/C/E/F  90  81  83  82  komut 1000/   0  yon   +231 rota   +238 hata   -7  rota  1316 mm
   +9829 ms SAG      D/C/E/F  89  76  80  84  komut 1000/   0  yon   +229 rota   +236 hata   -6  rota  1312 mm
   +9839 ms SAG      D/C/E/F  93  78  80  80  komut 1000/   0  yon   +228 rota   +233 hata   -5  rota  1308 mm
   +9849 ms SAG      D/C/E/F  93  80  82  83  komut 1000/   0  yon   +226 rota   +229 hata   -3  rota  1303 mm
   +9859 ms SAG      D/C/E/F  93  81  83  85  komut 1000/   0  yon   +224 rota   +225 hata   -1  rota  1299 mm
   +9869 ms SAG      D/C/E/F  93  79  83  84  komut 1000/   0  yon   +222 rota   +222 hata   +0  rota  1296 mm
   +9881 ms SAG      D/C/E/F  92  81  83  87  komut 1000/   0  yon   +219 rota   +221 hata   -2  rota  1296 mm
   +9893 ms SAG      D/C/E/F  95  80  83  82  komut 1000/   0  yon   +217 rota   +220 hata   -3  rota  1295 mm
   +9903 ms SAG      D/C/E/F  87  79  82  86  komut 1000/   0  yon   +215 rota   +216 hata   -1  rota  1291 mm
   +9913 ms SAG      D/C/E/F  87  79  82  79  komut 1000/   0  yon   +212 rota   +212 hata   +0  rota  1288 mm
   +9923 ms SAG      D/C/E/F  94  79  83  91  komut 1000/   0  yon   +210 rota   +212 hata   -2  rota  1288 mm
   +9933 ms SAG      D/C/E/F  87  82  82  78  komut 1000/   0  yon   +208 rota   +210 hata   -3  rota  1287 mm
   +9943 ms SAG      D/C/E/F  90  79  86  91  komut 1000/   0  yon   +205 rota   +205 hata   +0  rota  1282 mm
   +9954 ms SAG      D/C/E/F  92  80  82  82  komut 1000/   0  yon   +202 rota   +200 hata   +2  rota  1278 mm
   +9965 ms SAG      D/C/E/F  87  81  87  89  komut 1000/   0  yon   +200 rota   +196 hata   +4  rota  1273 mm
   +9975 ms SAG      D/C/E/F  89  83  84  82  komut 1000/   0  yon   +197 rota   +193 hata   +4  rota  1270 mm
   +9986 ms SAG      D/C/E/F  88  86  85  91  komut 1000/   0  yon   +194 rota   +190 hata   +4  rota  1267 mm
   +9996 ms SAG      D/C/E/F  90  88  86  83  komut 1000/   0  yon   +191 rota   +188 hata   +3  rota  1251 mm
  +10007 ms SAG      D/C/E/F  92  91  85  88  komut 1000/   0  yon   +188 rota   +185 hata   +3  rota  1199 mm
  +10017 ms SAG      D/C/E/F  89  92  88  83  komut 1000/   0  yon   +185 rota   +183 hata   +2  rota  1146 mm
  +10027 ms SAG      D/C/E/F  89  92  90  85  komut 1000/   0  yon   +182 rota   +183 hata   -1  rota  1104 mm
  +10037 ms SAG      D/C/E/F  91  94  91  85  komut 1000/   0  yon   +179 rota   +183 hata   -4  rota  1047 mm
  +10049 ms SAG      D/C/E/F  91  95  91  85  komut 1000/   0  yon   +175 rota   +180 hata   -5  rota  1042 mm
  +10059 ms SAG      D/C/E/F  92  97  93  85  komut 1000/   0  yon   +173 rota   +178 hata   -6  rota  1038 mm
  +10070 ms SAG      D/C/E/F  93  96  94  66  komut 1000/   0  yon   +169 rota   +175 hata   -6  rota  1034 mm
  +10080 ms SAG      D/C/E/F  93  96  94   0  komut 1000/   0  yon   +166 rota   +171 hata   -5  rota  1030 mm
  +10090 ms SAG      D/C/E/F  94  97  94  15  komut 1000/   0  yon   +163 rota   +165 hata   -2  rota  1025 mm
  +10100 ms SAG      D/C/E/F  93  96  94  59  komut 1000/   0  yon   +160 rota   +159 hata   +1  rota  1021 mm
  +10111 ms SAG      D/C/E/F  95  95  93  82  komut 1000/   0  yon   +157 rota   +152 hata   +5  rota  1017 mm
  +10121 ms SAG      D/C/E/F  95  95  93  80  komut 1000/   0  yon   +153 rota   +150 hata   +3  rota  1016 mm
  +10131 ms SAG      D/C/E/F  94  95  81  82  komut 1000/   0  yon   +151 rota   +150 hata   +0  rota  1016 mm
  +10136 ms SAG      D/C/E/F  94  96  32  82  komut 1000/   0  yon   +149 rota   +150 hata   -1  rota  1016 mm
  +10148 ms SAG_BIT  D/C/E/F  95  94   0  82  komut  150/1000  yon   +145 rota   +150 hata   -5  rota  1016 mm
  +10158 ms T        D/C/E/F  91  90  20  83  komut  150/1000  yon   +142 rota   +145 hata   -3  rota  1013 mm
  +10168 ms T        D/C/E/F  90  86  68  81  komut  150/1000  yon   +139 rota   +139 hata   +0  rota  1010 mm
  +10179 ms T        D/C/E/F  90  75  85  84  komut  150/1000  yon   +137 rota   +135 hata   +1  rota  1008 mm
  +10189 ms T        D/C/E/F  92  29  88  80  komut  150/1000  yon   +135 rota   +136 hata   -1  rota  1008 mm
  +10199 ms T        D/C/E/F  92   1  86  82  komut  266/1000  yon   +134 rota   +135 hata   -2  rota  1008 mm
  +10211 ms T        D/C/E/F  91   9  88  86  komut  477/1000  yon   +133 rota   +136 hata   -3  rota  1008 mm
  +10221 ms T        D/C/E/F  99  19  88  81  komut  703/1000  yon   +133 rota   +136 hata   -3  rota  1008 mm
  +10231 ms T        D/C/E/F  94  22  87  84  komut  769/1000  yon   +133 rota   +136 hata   -3  rota  1008 mm
  +10242 ms T        D/C/E/F  92  24  84  82  komut  804/1000  yon   +133 rota   +136 hata   -3  rota  1008 mm
  +10253 ms T        D/C/E/F  97  17  85  84  komut  800/1000  yon   +134 rota   +136 hata   -2  rota  1008 mm
  +10264 ms T        D/C/E/F  89  12  83  78  komut  829/1000  yon   +135 rota   +136 hata   -1  rota  1008 mm
  +10275 ms T        D/C/E/F  92   5  82  84  komut  776/1000  yon   +136 rota   +136 hata   -0  rota  1008 mm
  +10286 ms T        D/C/E/F  92   0  80  84  komut  746/1000  yon   +137 rota   +136 hata   +1  rota  1008 mm
  +10297 ms T        D/C/E/F  94   0  83  81  komut  755/1000  yon   +138 rota   +136 hata   +2  rota  1008 mm
  +10307 ms T        D/C/E/F  91   0  82  86  komut  718/1000  yon   +138 rota   +136 hata   +3  rota  1008 mm
  +10318 ms T        D/C/E/F  93   1  83  83  komut  726/1000  yon   +139 rota   +136 hata   +3  rota  1008 mm
  +10328 ms T        D/C/E/F  94  19  85  86  komut  809/1000  yon   +140 rota   +136 hata   +4  rota  1008 mm
  +10339 ms T        D/C/E/F  93  27  81  82  komut  865/1000  yon   +141 rota   +136 hata   +5  rota  1008 mm
  +10350 ms T        D/C/E/F  91  39  82  81  komut  939/1000  yon   +141 rota   +136 hata   +6  rota  1008 mm
  +10361 ms T        D/C/E/F  91  57  80  82  komut 1000/ 948  yon   +142 rota   +136 hata   +6  rota  1008 mm
  +10371 ms T        D/C/E/F  93  68  80  80  komut 1000/ 873  yon   +143 rota   +136 hata   +7  rota  1008 mm
  +10383 ms T        D/C/E/F  94  77  79  81  komut 1000/ 854  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10394 ms T        D/C/E/F  93  80  78  81  komut 1000/ 886  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10419 ms T        D/C/E/F  93  82  74  81  komut 1000/ 895  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10429 ms T        D/C/E/F  95  85  70  82  komut 1000/ 892  yon   +144 rota   +136 hata   +9  rota  1008 mm
  +10440 ms T        D/C/E/F  94  87  66  80  komut 1000/ 867  yon   +144 rota   +136 hata   +9  rota  1008 mm
  +10451 ms T        D/C/E/F  95  88  65  82  komut 1000/ 900  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10462 ms T        D/C/E/F  92  89  66  82  komut 1000/ 906  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10473 ms T        D/C/E/F  94  90  69  83  komut 1000/ 926  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10484 ms T        D/C/E/F  93  88  71  82  komut 1000/ 957  yon   +143 rota   +136 hata   +8  rota  1008 mm
  +10494 ms T        D/C/E/F  94  88  73  82  komut 1000/ 954  yon   +143 rota   +136 hata   +7  rota  1008 mm
  +10504 ms T        D/C/E/F  95  89  78  83  komut  984/ 975  yon   +143 rota   +136 hata   +7  rota  1008 mm
  +10515 ms T        D/C/E/F  94  90  81  83  komut  972/ 987  yon   +143 rota   +136 hata   +7  rota  1008 mm
  +10527 ms T        D/C/E/F  91  90  85  84  komut  948/1000  yon   +142 rota   +136 hata   +7  rota  1008 mm
  +10538 ms T        D/C/E/F  41  87  85  81  komut  866/1000  yon   +142 rota   +136 hata   +6  rota  1008 mm
  +10543 ms SOL_BAS  D/C/E/F   0  87  85  81  komut -1000/1000  yon   +142 rota   +136 hata   +6  rota  1008 mm
  +10553 ms SOL      D/C/E/F  21  46  86  79  komut -1000/1000  yon   +142 rota   +136 hata   +6  rota  1008 mm
  +10563 ms SOL      D/C/E/F  79   0  82  78  komut -1000/1000  yon   +142 rota   +136 hata   +6  rota  1008 mm
  +10573 ms SOL      D/C/E/F  89  72  87  82  komut -1000/1000  yon   +142 rota   +136 hata   +7  rota  1008 mm
  +10583 ms SOL      D/C/E/F  88  88  91  84  komut -1000/1000  yon   +143 rota   +136 hata   +7  rota  1008 mm
  +10593 ms SOL      D/C/E/F  89  92  94  85  komut    0/1000  yon   +143 rota   +136 hata   +7  rota  1008 mm
  +10603 ms SOL      D/C/E/F  91  90  93  82  komut    0/1000  yon   +144 rota   +136 hata   +8  rota  1008 mm
  +10613 ms SOL      D/C/E/F  88  92  92  86  komut    0/1000  yon   +145 rota   +136 hata   +9  rota  1008 mm
  +10624 ms SOL      D/C/E/F  92  92  94  82  komut    0/1000  yon   +146 rota   +136 hata  +11  rota  1008 mm
  +10634 ms SOL      D/C/E/F  89  92  95  87  komut    0/1000  yon   +148 rota   +135 hata  +13  rota  1008 mm
  +10644 ms SOL      D/C/E/F  93  93  94  84  komut    0/1000  yon   +150 rota   +136 hata  +14  rota  1008 mm
  +10654 ms SOL      D/C/E/F  94  91  95  85  komut    0/1000  yon   +152 rota   +136 hata  +16  rota  1008 mm
  +10664 ms SOL      D/C/E/F  92  87  92  86  komut    0/1000  yon   +154 rota   +136 hata  +18  rota  1008 mm
  +10674 ms SOL      D/C/E/F  95  89  94  84  komut    0/1000  yon   +156 rota   +136 hata  +21  rota  1008 mm
  +10685 ms SOL      D/C/E/F  95  88  96  87  komut    0/1000  yon   +159 rota   +136 hata  +23  rota  1008 mm
  +10695 ms SOL      D/C/E/F  91  89  92  84  komut    0/1000  yon   +161 rota   +136 hata  +25  rota  1008 mm
  +10706 ms SOL      D/C/E/F  92  86  90  83  komut    0/1000  yon   +164 rota   +136 hata  +28  rota  1010 mm
  +10716 ms SOL      D/C/E/F 100  88  90  88  komut    0/1000  yon   +166 rota   +139 hata  +28  rota  1017 mm
  +10726 ms SOL      D/C/E/F  89  82  90  85  komut    0/1000  yon   +169  (ROTADAN KOPUK)
  +10736 ms SOL      D/C/E/F 100  83  88  84  komut    0/1000  yon   +172  (ROTADAN KOPUK)
  +10746 ms SOL      D/C/E/F  95  84  87  87  komut    0/1000  yon   +174  (ROTADAN KOPUK)
  +10756 ms SOL      D/C/E/F  92  82  85  80  komut    0/1000  yon   +177  (ROTADAN KOPUK)
  +10766 ms SOL      D/C/E/F 100  86  85  85  komut    0/1000  yon   +180  (ROTADAN KOPUK)
  +10776 ms SOL      D/C/E/F  94  82  82  83  komut    0/1000  yon   +183  (ROTADAN KOPUK)
  +10786 ms SOL      D/C/E/F 100  85  83  83  komut    0/1000  yon   +186  (ROTADAN KOPUK)
  +10796 ms SOL      D/C/E/F  96  85  82  83  komut    0/1000  yon   +188  (ROTADAN KOPUK)
  +10806 ms SOL      D/C/E/F  97  85  81  80  komut    0/1000  yon   +191  (ROTADAN KOPUK)
  +10816 ms SOL      D/C/E/F 100  84  82  85  komut    0/1000  yon   +194  (ROTADAN KOPUK)
  +10827 ms SOL      D/C/E/F  96  83  82  83  komut    0/1000  yon   +197  (ROTADAN KOPUK)
  +10840 ms SOL      D/C/E/F  96  85  83  84  komut    0/1000  yon   +201  (ROTADAN KOPUK)
  +10852 ms SOL      D/C/E/F  96  84  82  84  komut    0/1000  yon   +205  (ROTADAN KOPUK)
  +10862 ms SOL      D/C/E/F  97  83  82  83  komut    0/1000  yon   +208  (ROTADAN KOPUK)
  +10872 ms SOL      D/C/E/F  86  84  83  84  komut    0/1000  yon   +211  (ROTADAN KOPUK)
  +10883 ms SOL      D/C/E/F  37  84  83  85  komut    0/1000  yon   +214  (ROTADAN KOPUK)
  +10893 ms SOL      D/C/E/F   0  85  84  84  komut    0/1000  yon   +218  (ROTADAN KOPUK)
  +10903 ms SOL      D/C/E/F  15  85  83  84  komut    0/1000  yon   +221  (ROTADAN KOPUK)
  +10913 ms SOL      D/C/E/F  93  85  83  84  komut    0/1000  yon   +224  (ROTADAN KOPUK)
  +10924 ms SOL      D/C/E/F  95  85  85  83  komut    0/1000  yon   +227  (ROTADAN KOPUK)
  +10934 ms SOL      D/C/E/F  95  60  87  85  komut    0/1000  yon   +230  (ROTADAN KOPUK)
  +10939 ms SOL      D/C/E/F  95  10  86  84  komut    0/1000  yon   +231  (ROTADAN KOPUK)
  +10952 ms SOL_BIT  D/C/E/F  90   0  85  82  komut 1000/ 150  yon   +236  (ROTADAN KOPUK)
  +10965 ms T        D/C/E/F  88  84  85  81  komut 1000/ 150  yon   +240  (ROTADAN KOPUK)
  +10975 ms T        D/C/E/F  89  88  76  82  komut 1000/ 150  yon   +242  (ROTADAN KOPUK)
  +10986 ms T        D/C/E/F  89  89   0  83  komut 1000/ 150  yon   +245  (ROTADAN KOPUK)
  +10998 ms T        D/C/E/F  89  91   7  88  komut 1000/ 251  yon   +247  (ROTADAN KOPUK)
  +11009 ms T        D/C/E/F  93  93  40  85  komut 1000/ 557  yon   +248  (ROTADAN KOPUK)
  +11021 ms T        D/C/E/F  87  90  70  88  komut 1000/ 852  yon   +249  (ROTADAN KOPUK)
  +11031 ms T        D/C/E/F  95  91  86  84  komut  859/1000  yon   +249  (ROTADAN KOPUK)
  +11043 ms T        D/C/E/F  86  89  92  92  komut  979/ 980  yon   +249  (ROTADAN KOPUK)
  +11053 ms T        D/C/E/F  89  90  91  80  komut  936/1000  yon   +249  (ROTADAN KOPUK)
  +11064 ms T        D/C/E/F  89  92  96  92  komut  906/1000  yon   +248  (ROTADAN KOPUK)
  +11075 ms T        D/C/E/F  93  93  94  86  komut  920/1000  yon   +248  (ROTADAN KOPUK)
  +11086 ms T        D/C/E/F  91  93  94  86  komut  959/1000  yon   +248  (ROTADAN KOPUK)
  +11097 ms T        D/C/E/F  96  95  95  87  komut  989/ 970  yon   +248  (ROTADAN KOPUK)
  +11108 ms T        D/C/E/F  95  95  95  85  komut  989/ 970  yon   +248  (ROTADAN KOPUK)
  +11118 ms T        D/C/E/F  95  94  96  86  komut  993/ 966  yon   +248  (ROTADAN KOPUK)
  +11129 ms T        D/C/E/F  97  95  95  82  komut  984/ 975  yon   +248  (ROTADAN KOPUK)
  +11140 ms T        D/C/E/F  95  93  95  59  komut 1000/ 897  yon   +248  (ROTADAN KOPUK)
  +11151 ms T        D/C/E/F  96  90  96  48  komut 1000/ 898  yon   +248  (ROTADAN KOPUK)
  +11160 ms SAG_BAS  D/C/E/F  96  90  94  33  komut 1000/-1000  yon   +248  (ROTADAN KOPUK)
  +11170 ms SAG      D/C/E/F  94  89  91  17  komut 1000/-1000  yon   +248  (ROTADAN KOPUK)
  +11180 ms SAG      D/C/E/F  92  85  92   7  komut 1000/-1000  yon   +247  (ROTADAN KOPUK)
  +11190 ms SAG      D/C/E/F  91  83  90   1  komut 1000/-1000  yon   +247  (ROTADAN KOPUK)
  +11202 ms SAG      D/C/E/F  92  83  89   0  komut 1000/   0  yon   +247  (ROTADAN KOPUK)
  +11212 ms SAG      D/C/E/F  97  83  88   0  komut 1000/   0  yon   +246  (ROTADAN KOPUK)
  +11222 ms SAG      D/C/E/F  91  80  89   0  komut 1000/   0  yon   +246  (ROTADAN KOPUK)
  +11232 ms SAG      D/C/E/F  95  82  86   0  komut 1000/   0  yon   +245  (ROTADAN KOPUK)
  +11242 ms SAG      D/C/E/F 100  83  88   0  komut 1000/   0  yon   +244  (ROTADAN KOPUK)
  +11252 ms SAG      D/C/E/F  90  79  87   0  komut 1000/   0  yon   +242  (ROTADAN KOPUK)
  +11262 ms SAG      D/C/E/F  92  81  84   0  komut 1000/   0  yon   +241  (ROTADAN KOPUK)
  +11272 ms SAG      D/C/E/F  96  81  87   0  komut 1000/   0  yon   +240  (ROTADAN KOPUK)
  +11283 ms SAG      D/C/E/F  90  79  86  26  komut 1000/   0  yon   +238  (ROTADAN KOPUK)
  +11293 ms SAG      D/C/E/F  92  80  88  87  komut 1000/   0  yon   +236  (ROTADAN KOPUK)
  +11303 ms SAG      D/C/E/F  95  82  85  89  komut 1000/   0  yon   +234  (ROTADAN KOPUK)
  +11313 ms SAG      D/C/E/F  88  78  84  89  komut 1000/   0  yon   +232  (ROTADAN KOPUK)
  +11332 ms SAG      D/C/E/F  88  80  84  89  komut 1000/   0  yon   +231  (ROTADAN KOPUK)
  +11344 ms SAG      D/C/E/F  87  78  86  90  komut 1000/   0  yon   +226  (ROTADAN KOPUK)
  +11355 ms SAG      D/C/E/F  95  82  86  88  komut 1000/   0  yon   +223  (ROTADAN KOPUK)
  +11365 ms SAG      D/C/E/F  90  83  83  87  komut 1000/   0  yon   +221  (ROTADAN KOPUK)
  +11375 ms SAG      D/C/E/F  86  82  86  94  komut 1000/   0  yon   +219  (ROTADAN KOPUK)
  +11386 ms SAG      D/C/E/F  92  85  83  83  komut 1000/   0  yon   +216  (ROTADAN KOPUK)
  +11396 ms SAG      D/C/E/F  87  87  89  93  komut 1000/   0  yon   +214  (ROTADAN KOPUK)
  +11407 ms SAG      D/C/E/F  91  90  87  87  komut 1000/   0  yon   +211  (ROTADAN KOPUK)
  +11417 ms SAG      D/C/E/F  94  91  92  83  komut 1000/   0  yon   +209  (ROTADAN KOPUK)
  +11427 ms SAG      D/C/E/F  94  92  91  94  komut 1000/   0  yon   +206  (ROTADAN KOPUK)
  +11437 ms SAG      D/C/E/F  92  93  91  84  komut 1000/   0  yon   +204  (ROTADAN KOPUK)
  +11448 ms SAG      D/C/E/F  89  93  94  93  komut 1000/   0  yon   +201  (ROTADAN KOPUK)
  +11459 ms SAG      D/C/E/F  96  95  91  83  komut 1000/   0  yon   +198  (ROTADAN KOPUK)
  +11470 ms SAG      D/C/E/F  89  93  96  91  komut 1000/   0  yon   +195  (ROTADAN KOPUK)
  +11483 ms SAG      D/C/E/F  94  94  96  88  komut 1000/   0  yon   +192  (ROTADAN KOPUK)
  +11494 ms SAG      D/C/E/F  92  94  95  86  komut 1000/   0  yon   +189  (ROTADAN KOPUK)
  +11504 ms SAG      D/C/E/F  94  96  97  91  komut 1000/   0  yon   +186  (ROTADAN KOPUK)
  +11515 ms SAG      D/C/E/F  94  93  96  87  komut 1000/   0  yon   +183  (ROTADAN KOPUK)
  +11525 ms SAG      D/C/E/F  91  93  97  90  komut 1000/   0  yon   +180  (ROTADAN KOPUK)
  +11535 ms SAG      D/C/E/F  93  96  96  84  komut 1000/   0  yon   +178  (ROTADAN KOPUK)
  +11545 ms SAG      D/C/E/F  92  96  97  90  komut 1000/   0  yon   +175  (ROTADAN KOPUK)
  +11555 ms SAG      D/C/E/F  92  96  98  88  komut 1000/   0  yon   +172  (ROTADAN KOPUK)
  +11565 ms SAG      D/C/E/F  93  95  97  87  komut 1000/   0  yon   +169  (ROTADAN KOPUK)
  +11575 ms SAG      D/C/E/F  91  94  97  86  komut 1000/   0  yon   +166  (ROTADAN KOPUK)
  +11586 ms SAG      D/C/E/F  92  92  97  74  komut 1000/   0  yon   +163  (ROTADAN KOPUK)
  +11596 ms SAG      D/C/E/F  90  91  97  40  komut 1000/   0  yon   +160  (ROTADAN KOPUK)
  +11606 ms SAG      D/C/E/F  90  90  97   4  komut 1000/   0  yon   +157  (ROTADAN KOPUK)
  +11616 ms SAG      D/C/E/F  90  88  97   0  komut 1000/   0  yon   +154  (ROTADAN KOPUK)
  +11626 ms SAG      D/C/E/F  90  89  96  22  komut 1000/   0  yon   +151  (ROTADAN KOPUK)
  +11636 ms SAG_BIT  D/C/E/F  93  87  95  65  komut  520/ 520  yon   +148  (ROTADAN KOPUK)
  +11647 ms T        D/C/E/F  91  85  93  86  komut  520/ 520  yon   +145  (ROTADAN KOPUK)
  +11657 ms T        D/C/E/F  91  83  54  88  komut  520/ 520  yon   +142  (ROTADAN KOPUK)
  +11667 ms T        D/C/E/F  89  84  12  87  komut  520/ 520  yon   +139  (ROTADAN KOPUK)
  +11679 ms T        D/C/E/F  89  81   0  85  komut  835/ 844  yon   +137  (ROTADAN KOPUK)
  +11690 ms T        D/C/E/F  87  77   8  83  komut  893/ 886  yon   +134  (ROTADAN KOPUK)
  +11701 ms T        D/C/E/F  86  79  42  81  komut  839/1000  yon   +132  (ROTADAN KOPUK)
  +11712 ms T        D/C/E/F  91  77  75  80  komut  687/1000  yon   +130  (ROTADAN KOPUK)
  +11722 ms T        D/C/E/F  92  69  81  81  komut  821/1000  yon   +129  (ROTADAN KOPUK)
  +11732 ms T        D/C/E/F  97  57  81  80  komut  785/1000  yon   +128  (ROTADAN KOPUK)
  +11744 ms T        D/C/E/F  87  42  84  83  komut  703/1000  yon   +128  (ROTADAN KOPUK)
  +11754 ms T        D/C/E/F  96  33  81  81  komut  781/1000  yon   +127  (ROTADAN KOPUK)
  +11764 ms T        D/C/E/F  93  30  84  84  komut  767/1000  yon   +127  (ROTADAN KOPUK)
  +11775 ms T        D/C/E/F  92  32  83  81  komut  817/1000  yon   +128  (ROTADAN KOPUK)
  +11787 ms T        D/C/E/F  93  38  83  85  komut  835/1000  yon   +128  (ROTADAN KOPUK)
  +11799 ms T        D/C/E/F  92  52  83  82  komut  904/1000  yon   +128  (ROTADAN KOPUK)
  +11810 ms T        D/C/E/F  89  61  83  83  komut  949/1000  yon   +129  (ROTADAN KOPUK)
  +11820 ms T        D/C/E/F  93  66  82  82  komut  977/ 982  yon   +129  (ROTADAN KOPUK)
  +11831 ms T        D/C/E/F  91  71  83  85  komut  989/ 970  yon   +129  (ROTADAN KOPUK)
  +11843 ms T        D/C/E/F  78  75  80  85  komut 1000/ 945  yon   +130  (ROTADAN KOPUK)
  +11853 ms T        D/C/E/F  71  81  79  84  komut 1000/ 957  yon   +130  (ROTADAN KOPUK)
  +11864 ms T        D/C/E/F  84  84  81  84  komut  994/ 965  yon   +130  (ROTADAN KOPUK)
  +11875 ms T        D/C/E/F 100  85  81  84  komut  983/ 976  yon   +130  (ROTADAN KOPUK)
  +11887 ms T        D/C/E/F 100  86  80  84  komut 1000/ 952  yon   +130  (ROTADAN KOPUK)
  +11898 ms T        D/C/E/F 100  87  77  83  komut 1000/ 923  yon   +130  (ROTADAN KOPUK)
  +11909 ms T        D/C/E/F 100  89  78  84  komut 1000/ 934  yon   +130  (ROTADAN KOPUK)
  +11920 ms T        D/C/E/F 100  79  77  84  komut  981/ 978  yon   +130  (ROTADAN KOPUK)
  +11931 ms T        D/C/E/F 100  68  77  84  komut  887/1000  yon   +130  (ROTADAN KOPUK)
  +11943 ms T        D/C/E/F 100  82  76  84  komut 1000/ 929  yon   +130  (ROTADAN KOPUK)
  +11954 ms T        D/C/E/F 100 100  79  84  komut 1000/ 857  yon   +130  (ROTADAN KOPUK)
  +11964 ms T        D/C/E/F 100 100  80  85  komut 1000/ 906  yon   +130  (ROTADAN KOPUK)
  +11976 ms T        D/C/E/F 100 100  70  87  komut 1000/ 872  yon   +130  (ROTADAN KOPUK)
  +11987 ms T        D/C/E/F 100 100  72  84  komut 1000/ 862  yon   +130  (ROTADAN KOPUK)
  +11998 ms T        D/C/E/F 100  97  93  83  komut  895/1000  yon   +129  (ROTADAN KOPUK)
  +12009 ms T        D/C/E/F  67  72  87  60  komut  829/1000  yon   +129  (ROTADAN KOPUK)
  +12021 ms T        D/C/E/F  54  51  79  58  komut  724/1000  yon   +128  (ROTADAN KOPUK)
  +12031 ms T        D/C/E/F  62  39  77  52  komut  797/1000  yon   +128  (ROTADAN KOPUK)
  +12043 ms T        D/C/E/F  58  30  87  52  komut  729/1000  yon   +128  (ROTADAN KOPUK)
  +12054 ms T        D/C/E/F  67  30  93  53  komut  725/1000  yon   +128 rota    +97 hata  +31  rota  2166 mm
  +12065 ms T        D/C/E/F  58  30  94  62  komut  713/1000  yon   +128 rota    +99 hata  +29  rota  2158 mm
  +12075 ms T        D/C/E/F  64  28  93  73  komut  713/1000  yon   +128 rota   +101 hata  +27  rota  2151 mm
  +12086 ms T        D/C/E/F  72  30  93  90  komut  715/1000  yon   +129 rota   +104 hata  +25  rota  2143 mm
  +12097 ms T        D/C/E/F  81  33  91  88  komut  777/1000  yon   +129 rota   +108 hata  +21  rota  2134 mm
  +12108 ms T        D/C/E/F  80  35  83  91  komut  836/1000  yon   +129 rota   +112 hata  +18  rota  2126 mm
  +12120 ms T        D/C/E/F  80  23  87  89  komut  751/1000  yon   +130 rota   +117 hata  +13  rota  2117 mm
  +12132 ms T        D/C/E/F  78   0  90  89  komut  613/1000  yon   +131 rota   +122 hata   +9  rota  2108 mm
  +12143 ms T        D/C/E/F  66  15  88  89  komut  708/1000  yon   +132 rota   +126 hata   +6  rota  2101 mm
  +12156 ms T        D/C/E/F  45  37  88  87  komut  818/1000  yon   +133 rota   +131 hata   +2  rota  2093 mm
  +12163 ms SOL_BAS  D/C/E/F  21  59  83  85  komut -1000/1000  yon   +133 rota   +134 hata   -0  rota  2088 mm
  +12174 ms SOL      D/C/E/F   5  71  83  85  komut -1000/1000  yon   +134 rota   +134 hata   +1  rota  2088 mm
  +12185 ms SOL      D/C/E/F   0  72  79  82  komut -1000/1000  yon   +135 rota   +134 hata   +1  rota  2088 mm
  +12195 ms SOL      D/C/E/F   0  73  81  85  komut -1000/1000  yon   +136 rota   +135 hata   +1  rota  2085 mm
  +12213 ms SOL      D/C/E/F  10  78  81  90  komut    0/1000  yon   +137 rota   +136 hata   +0  rota  2083 mm
  +12223 ms SOL      D/C/E/F  14  78  85  89  komut    0/1000  yon   +140 rota   +142 hata   -1  rota  2074 mm
  +12233 ms SOL      D/C/E/F  11  81  84  90  komut    0/1000  yon   +142 rota   +143 hata   -1  rota  2072 mm
  +12243 ms SOL      D/C/E/F   7  82  83  89  komut    0/1000  yon   +144 rota   +143 hata   +1  rota  2072 mm
  +12253 ms SOL      D/C/E/F   2  86  86  79  komut    0/1000  yon   +146 rota   +144 hata   +2  rota  2070 mm
  +12263 ms SOL      D/C/E/F   0  90  86  84  komut    0/1000  yon   +148 rota   +147 hata   +1  rota  2065 mm
  +12273 ms SOL      D/C/E/F   0  91  85  78  komut    0/1000  yon   +151 rota   +149 hata   +1  rota  2061 mm
  +12283 ms SOL      D/C/E/F   0  89  85  84  komut    0/1000  yon   +153 rota   +152 hata   +1  rota  2057 mm
  +12293 ms SOL      D/C/E/F  13  83  83  82  komut    0/1000  yon   +155 rota   +154 hata   +1  rota  2052 mm
  +12305 ms SOL      D/C/E/F  82  83  83  81  komut    0/1000  yon   +158 rota   +157 hata   +1  rota  2049 mm
  +12315 ms SOL      D/C/E/F  96  86  85  83  komut    0/1000  yon   +160 rota   +159 hata   +1  rota  2045 mm
  +12325 ms SOL      D/C/E/F  91  80  84  82  komut    0/1000  yon   +163 rota   +161 hata   +1  rota  2041 mm
  +12330 ms SOL      D/C/E/F  91  55  84  82  komut    0/1000  yon   +164 rota   +162 hata   +1  rota  2039 mm
  +12341 ms SOL_BIT  D/C/E/F  93  21  83  82  komut 1000/ 150  yon   +167 rota   +165 hata   +2  rota  2035 mm
  +12351 ms T        D/C/E/F  87   0  79  73  komut 1000/ 150  yon   +169 rota   +167 hata   +2  rota  2031 mm
  +12361 ms T        D/C/E/F  94   0  82  79  komut 1000/ 150  yon   +172 rota   +169 hata   +3  rota  2027 mm
  +12371 ms T        D/C/E/F  95   7  85  76  komut 1000/ 150  yon   +174 rota   +170 hata   +3  rota  2025 mm
  +12383 ms T        D/C/E/F  90  33  83  76  komut 1000/ 150  yon   +176 rota   +173 hata   +2  rota  2019 mm
  +12393 ms T        D/C/E/F  86  62  81  80  komut  950/ 729  yon   +177 rota   +175 hata   +2  rota  2016 mm
  +12404 ms T        D/C/E/F  96  85  76  78  komut 1000/ 762  yon   +177 rota   +175 hata   +2  rota  2016 mm
  +12414 ms T        D/C/E/F  89  86  71  84  komut 1000/ 866  yon   +177 rota   +175 hata   +2  rota  2016 mm
  +12424 ms T        D/C/E/F  87  85  69  79  komut 1000/ 929  yon   +177 rota   +175 hata   +2  rota  2016 mm
  +12435 ms T        D/C/E/F  88  85  74  82  komut  990/ 969  yon   +177 rota   +175 hata   +2  rota  2016 mm
  +12447 ms T        D/C/E/F  92  85  75  85  komut  951/1000  yon   +176 rota   +175 hata   +2  rota  2016 mm
  +12459 ms T        D/C/E/F  87  82  81  84  komut  945/1000  yon   +176 rota   +175 hata   +1  rota  2016 mm
  +12469 ms T        D/C/E/F  95  77  85  76  komut  897/1000  yon   +176 rota   +175 hata   +1  rota  2016 mm
  +12481 ms T        D/C/E/F  92  69  84  84  komut  872/1000  yon   +175 rota   +175 hata   +1  rota  2016 mm
  +12493 ms T        D/C/E/F  94  48  87  80  komut  791/1000  yon   +175 rota   +176 hata   -1  rota  2013 mm
  +12506 ms T        D/C/E/F  94  40  91  81  komut  757/1000  yon   +175 rota   +179 hata   -4  rota  2005 mm
  +12518 ms T        D/C/E/F  96  33  89  79  komut  776/1000  yon   +175 rota   +182 hata   -7  rota  1995 mm
  +12528 ms T        D/C/E/F  95  30  91  81  komut  768/1000  yon   +175 rota   +183 hata   -8  rota  1989 mm
  +12540 ms T        D/C/E/F  98  27  90  79  komut  797/1000  yon   +176 rota   +183 hata   -8  rota  1982 mm
  +12551 ms T        D/C/E/F  97  27  89  82  komut  764/1000  yon   +176 rota   +184 hata   -8  rota  1976 mm
  +12563 ms T        D/C/E/F  96  30  89  83  komut  801/1000  yon   +176 rota   +184 hata   -7  rota  1966 mm
  +12575 ms T        D/C/E/F  97  33  87  79  komut  867/1000  yon   +177 rota   +184 hata   -7  rota  1959 mm
  +12586 ms T        D/C/E/F  98  38  88  82  komut  855/1000  yon   +178 rota   +184 hata   -6  rota  1953 mm
  +12597 ms T        D/C/E/F  97  45  85  81  komut  949/1000  yon   +178 rota   +184 hata   -6  rota  1944 mm
  +12607 ms T        D/C/E/F  97  54  84  83  komut  959/1000  yon   +179 rota   +184 hata   -5  rota  1938 mm
  +12617 ms T        D/C/E/F  96  61  82  81  komut 1000/ 944  yon   +180 rota   +184 hata   -4  rota  1931 mm
  +12629 ms T        D/C/E/F  95  73  81  83  komut 1000/ 930  yon   +180 rota   +184 hata   -4  rota  1921 mm
  +12639 ms T        D/C/E/F  94  74  78  81  komut 1000/ 893  yon   +181 rota   +184 hata   -4  rota  1914 mm
  +12649 ms T        D/C/E/F  93  76  75  83  komut 1000/ 931  yon   +181 rota   +184 hata   -4  rota  1907 mm
  +12659 ms T        D/C/E/F  93  76  73  84  komut 1000/ 951  yon   +181 rota   +184 hata   -3  rota  1899 mm
  +12671 ms T        D/C/E/F  92  76  70  82  komut 1000/ 939  yon   +181 rota   +184 hata   -3  rota  1892 mm
  +12682 ms T        D/C/E/F  87  73  69  80  komut 1000/ 941  yon   +181 rota   +184 hata   -3  rota  1884 mm
  +12693 ms T        D/C/E/F  71  76  72  82  komut  943/1000  yon   +181 rota   +184 hata   -3  rota  1873 mm
  +12705 ms T        D/C/E/F  71  78  73  84  komut  957/1000  yon   +181 rota   +184 hata   -2  rota  1865 mm
  +12716 ms T        D/C/E/F  79  77  73  84  komut  970/ 989  yon   +181 rota   +184 hata   -2  rota  1858 mm
  +12727 ms T        D/C/E/F  86  75  73  85  komut  984/ 975  yon   +181 rota   +184 hata   -2  rota  1847 mm
  +12739 ms T        D/C/E/F  56  73  76  85  komut  916/1000  yon   +181 rota   +183 hata   -2  rota  1838 mm
  +12743 ms SOL_BAS  D/C/E/F   5  73  78  85  komut -1000/1000  yon   +181 rota   +183 hata   -2  rota  1834 mm
  +12755 ms SOL      D/C/E/F  11  23  77  85  komut -1000/1000  yon   +181 rota   +183 hata   -2  rota  1827 mm
  +12765 ms SOL      D/C/E/F  65   0  77  83  komut -1000/1000  yon   +181 rota   +183 hata   -2  rota  1820 mm
  +12775 ms SOL      D/C/E/F  88  27  79  82  komut -1000/1000  yon   +182 rota   +183 hata   -2  rota  1812 mm
  +12786 ms SOL      D/C/E/F  92  85  80  82  komut    0/1000  yon   +182 rota   +183 hata   -1  rota  1808 mm
  +12796 ms SOL      D/C/E/F  91  88  82  83  komut    0/1000  yon   +183 rota   +183 hata   -1  rota  1804 mm
  +12806 ms SOL      D/C/E/F  94  88  81  79  komut    0/1000  yon   +184 rota   +184 hata   +0  rota  1800 mm
  +12817 ms SOL      D/C/E/F  93  90  83  81  komut    0/1000  yon   +185 rota   +184 hata   +1  rota  1796 mm
  +12827 ms SOL      D/C/E/F  96  92  83  80  komut    0/1000  yon   +186 rota   +185 hata   +2  rota  1790 mm
  +12837 ms SOL      D/C/E/F 100  96  88  85  komut    0/1000  yon   +188 rota   +186 hata   +2  rota  1785 mm
  +12849 ms SOL      D/C/E/F  96  96  89  84  komut    0/1000  yon   +190 rota   +188 hata   +3  rota  1781 mm
  +12859 ms SOL      D/C/E/F 100  97  93  83  komut    0/1000  yon   +192 rota   +190 hata   +3  rota  1776 mm
  +12869 ms SOL      D/C/E/F  96  97  91  86  komut    0/1000  yon   +195 rota   +192 hata   +3  rota  1772 mm
  +12879 ms SOL      D/C/E/F 100 100  93  81  komut    0/1000  yon   +197 rota   +194 hata   +2  rota  1769 mm
  +12889 ms SOL      D/C/E/F 100  99  96  84  komut    0/1000  yon   +199 rota   +199 hata   +0  rota  1764 mm
  +12899 ms SOL      D/C/E/F  95  96  93  84  komut    0/1000  yon   +201 rota   +203 hata   -1  rota  1760 mm
  +12909 ms SOL      D/C/E/F 100  99  97  80  komut    0/1000  yon   +204 rota   +203 hata   +1  rota  1760 mm
  +12919 ms SOL      D/C/E/F  97  96  95  86  komut    0/1000  yon   +206 rota   +204 hata   +3  rota  1759 mm
  +12929 ms SOL      D/C/E/F  96  97  93  81  komut    0/1000  yon   +209 rota   +208 hata   +0  rota  1755 mm
  +12939 ms SOL      D/C/E/F 100 100  96  84  komut    0/1000  yon   +211 rota   +212 hata   -1  rota  1752 mm
  +12950 ms SOL      D/C/E/F  96  95  95  80  komut    0/1000  yon   +214 rota   +212 hata   +2  rota  1752 mm
  +12960 ms SOL      D/C/E/F 100  97  94  85  komut    0/1000  yon   +217 rota   +212 hata   +4  rota  1752 mm
  +12970 ms SOL      D/C/E/F  98  95  96  83  komut    0/1000  yon   +219 rota   +217 hata   +2  rota  1748 mm
  +12981 ms SOL      D/C/E/F  98  95  94  82  komut    0/1000  yon   +222 rota   +222 hata   +0  rota  1744 mm
  +12992 ms SOL      D/C/E/F  95  90  94  83  komut    0/1000  yon   +225 rota   +227 hata   -2  rota  1739 mm
  +13002 ms SOL      D/C/E/F  96  93  93  82  komut    0/1000  yon   +228 rota   +231 hata   -3  rota  1735 mm
  +13013 ms SOL      D/C/E/F  97  91  94  82  komut    0/1000  yon   +232 rota   +235 hata   -3  rota  1730 mm
  +13023 ms SOL      D/C/E/F  95  90  93  82  komut    0/1000  yon   +234 rota   +238 hata   -3  rota  1727 mm
  +13033 ms SOL      D/C/E/F  95  88  93  83  komut    0/1000  yon   +238 rota   +240 hata   -2  rota  1723 mm
  +13043 ms SOL      D/C/E/F  96  85  91  82  komut    0/1000  yon   +241 rota   +241 hata   -1  rota  1719 mm
  +13053 ms SOL      D/C/E/F  93  85  91  84  komut    0/1000  yon   +244 rota   +243 hata   +1  rota  1716 mm
  +13063 ms SOL      D/C/E/F  93  86  91  83  komut    0/1000  yon   +247 rota   +243 hata   +4  rota  1712 mm
  +13073 ms SOL      D/C/E/F  79  84  88  83  komut    0/1000  yon   +249 rota   +242 hata   +7  rota  1707 mm
  +13083 ms SOL      D/C/E/F  30  83  88  83  komut    0/1000  yon   +253 rota   +243 hata  +10  rota  1703 mm
  +13093 ms SOL      D/C/E/F  20  81  88  85  komut    0/1000  yon   +256 rota   +242 hata  +13  rota  1699 mm
  +13116 ms SOL      D/C/E/F  20  81  88  85  komut    0/1000  yon   +258 rota   +243 hata  +14  rota  1698 mm
  +13127 ms SOL      D/C/E/F  95  76  83  84  komut    0/1000  yon   +266 rota   +242 hata  +24  rota  1686 mm
  +13132 ms SOL      D/C/E/F  95  35  83  83  komut    0/1000  yon   +268 rota   +242 hata  +25  rota  1684 mm
  +13145 ms SOL_BIT  D/C/E/F  91   0  81  81  komut 1000/ 150  yon   +272 rota   +243 hata  +29  rota  1680 mm
  +13155 ms T        D/C/E/F  95  14  78  81  komut 1000/ 150  yon   +275 rota   +243 hata  +32  rota  1676 mm
  +13165 ms T        D/C/E/F  92  63  76  80  komut 1000/ 150  yon   +277 rota   +242 hata  +35  rota  1672 mm
  +13178 ms T        D/C/E/F  94  83  52  80  komut 1000/ 150  yon   +280 rota   +243 hata  +38  rota  1666 mm
  +13191 ms T        D/C/E/F  92  84  13  85  komut 1000/ 355  yon   +282 rota   +243 hata  +39  rota  1661 mm
  +13201 ms T        D/C/E/F  97  85   1  85  komut 1000/ 412  yon   +283 rota   +243 hata  +41  rota  1656 mm
  +13213 ms T        D/C/E/F  96  84  11  87  komut 1000/ 591  yon   +284 rota   +243 hata  +41  rota  1650 mm
  +13223 ms T        D/C/E/F  97  86  21  87  komut 1000/ 756  yon   +284 rota   +243 hata  +41  rota  1646 mm
  +13233 ms T        D/C/E/F  97  85  27  83  komut 1000/ 815  yon   +284 rota   +243 hata  +41  rota  1639 mm
  +13243 ms T        D/C/E/F  90  85  31  94  komut 1000/ 835  yon   +283 rota   +243 hata  +40  rota  1634 mm
  +13253 ms T        D/C/E/F  97  87  26  82  komut 1000/ 800  yon   +283 rota   +243 hata  +39  rota  1629 mm
  +13263 ms T        D/C/E/F  92  86  24  90  komut 1000/ 826  yon   +282 rota   +243 hata  +39  rota  1623 mm
  +13273 ms T        D/C/E/F  94  90  16  88  komut 1000/ 758  yon   +281 rota   +243 hata  +38  rota  1618 mm
  +13285 ms T        D/C/E/F  95  90  10  89  komut 1000/ 727  yon   +280 rota   +243 hata  +37  rota  1612 mm
  +13297 ms T        D/C/E/F 100  90   4  85  komut 1000/ 689  yon   +279 rota   +243 hata  +36  rota  1602 mm
  +13308 ms T        D/C/E/F  95  90   0  89  komut 1000/ 681  yon   +278 rota   +244 hata  +35  rota  1596 mm
  +13319 ms T        D/C/E/F  95  92   0  85  komut 1000/ 665  yon   +278 rota   +244 hata  +34  rota  1590 mm
  +13329 ms T        D/C/E/F  95  91   0  90  komut 1000/ 691  yon   +277 rota   +243 hata  +33  rota  1585 mm
  +13340 ms T        D/C/E/F  93  91   3  87  komut 1000/ 714  yon   +276 rota   +243 hata  +33  rota  1578 mm
  +13351 ms T        D/C/E/F  92  91   8  91  komut 1000/ 741  yon   +275 rota   +243 hata  +32  rota  1569 mm
  +13363 ms T        D/C/E/F  94  81  17  90  komut 1000/ 856  yon   +274 rota   +243 hata  +31  rota  1563 mm
  +13374 ms T        D/C/E/F  89  62  40  86  komut  900/1000  yon   +273 rota   +243 hata  +30  rota  1557 mm
  +13385 ms T        D/C/E/F  88  64  56  86  komut  869/1000  yon   +272 rota   +243 hata  +30  rota  1550 mm
  +13396 ms T        D/C/E/F  56  76  72  84  komut  789/1000  yon   +272 rota   +243 hata  +29  rota  1540 mm
  +13401 ms SOL_BAS  D/C/E/F   4  76  72  84  komut -1000/1000  yon   +271 rota   +242 hata  +29  rota  1540 mm
  +13411 ms SOL_BIT  D/C/E/F   4  52  71   9  komut  960/ 960  yon   +271 rota   +243 hata  +28  rota  1529 mm
  +13421 ms T        D/C/E/F  54   6  23   0  komut  974/ 985  yon   +271 rota   +243 hata  +28  rota  1526 mm
  +13431 ms T        D/C/E/F  89   5   0  43  komut 1000/ 847  yon   +271 rota   +243 hata  +28  rota  1519 mm
  +13442 ms T        D/C/E/F  93  47  82  81  komut  911/1000  yon   +271 rota   +243 hata  +28  rota  1509 mm
  +13455 ms T        D/C/E/F  89  82  88  85  komut  933/1000  yon   +271 rota   +243 hata  +28  rota  1502 mm
  +13467 ms T        D/C/E/F  88  81  88  85  komut  966/ 993  yon   +271 rota   +243 hata  +28  rota  1492 mm
  +13478 ms T        D/C/E/F  88  78  87  83  komut  974/ 985  yon   +271 rota   +243 hata  +28  rota  1484 mm
  +13490 ms T        D/C/E/F  89  81  87  81  komut 1000/ 926  yon   +272 rota   +243 hata  +28  rota  1477 mm
  +13500 ms T        D/C/E/F  93  81  90  88  komut  977/ 982  yon   +272 rota   +243 hata  +29  rota  1470 mm
  +13511 ms T        D/C/E/F  95  83  88  85  komut 1000/ 955  yon   +272 rota   +244 hata  +29  rota  1459 mm
  +13523 ms T        D/C/E/F  94  85  88  89  komut  984/ 975  yon   +272 rota   +244 hata  +29  rota  1452 mm
  +13534 ms T        D/C/E/F  91  81  87  87  komut  941/1000  yon   +272 rota   +243 hata  +29  rota  1445 mm
  +13545 ms T        D/C/E/F  93  82  87  88  komut  986/ 973  yon   +272 rota   +243 hata  +29  rota  1438 mm
  +13557 ms T        D/C/E/F  92  80  85  87  komut  976/ 983  yon   +272 rota   +243 hata  +29  rota  1426 mm
  +13569 ms T        D/C/E/F  93  81  85  87  komut  972/ 987  yon   +272 rota   +243 hata  +30  rota  1419 mm
  +13579 ms T        D/C/E/F  93  78  84  86  komut  936/1000  yon   +272 rota   +243 hata  +30  rota  1412 mm
  +13591 ms T        D/C/E/F  96  76  84  87  komut  946/1000  yon   +272 rota   +243 hata  +30  rota  1401 mm
  +13602 ms T        D/C/E/F  96  78  82  89  komut  990/ 969  yon   +272 rota   +243 hata  +30  rota  1393 mm
  +13613 ms T        D/C/E/F  97  78  84  85  komut  967/ 992  yon   +273 rota   +243 hata  +30  rota  1386 mm
  +13624 ms T        D/C/E/F  95  80  82  90  komut 1000/ 954  yon   +273 rota   +243 hata  +30  rota  1378 mm
  +13635 ms T        D/C/E/F  96  79  83  86  komut  987/ 972  yon   +273 rota   +243 hata  +29  rota  1370 mm
  +13646 ms T        D/C/E/F  95  78  83  89  komut  974/ 985  yon   +273 rota   +244 hata  +29  rota  1362 mm
  +13658 ms T        D/C/E/F  95  77  82  85  komut  975/ 984  yon   +273 rota   +244 hata  +29  rota  1352 mm
  +13668 ms T        D/C/E/F  95  76  83  88  komut  932/1000  yon   +273 rota   +244 hata  +29  rota  1349 mm
  +13680 ms T        D/C/E/F  95  76  83  87  komut  950/1000  yon   +273 rota   +244 hata  +29  rota  1341 mm
  +13690 ms T        D/C/E/F  94  78  83  86  komut 1000/ 953  yon   +273 rota   +243 hata  +30  rota  1331 mm
  +13702 ms T        D/C/E/F  96  78  81  86  komut 1000/ 957  yon   +273 rota   +241 hata  +32  rota  1322 mm
  +13713 ms T        D/C/E/F  93  79  82  86  komut  986/ 973  yon   +273 rota   +245 hata  +28  rota  1252 mm
  +13725 ms T        D/C/E/F  91  79  81  87  komut  974/ 985  yon   +273  (ROTADAN KOPUK)
  +13736 ms T        D/C/E/F  91  80  81  88  komut  977/ 982  yon   +273  (ROTADAN KOPUK)
  +13747 ms T        D/C/E/F  92  80  83  88  komut  981/ 978  yon   +273  (ROTADAN KOPUK)
  +13757 ms T        D/C/E/F  93  79  83  87  komut  971/ 988  yon   +273  (ROTADAN KOPUK)
  +13770 ms T        D/C/E/F  89  80  85  88  komut  963/ 996  yon   +273 rota   +274 hata   -1  rota   776 mm
  +13780 ms T        D/C/E/F  90  79  85  87  komut  972/ 987  yon   +273 rota   +274 hata   -1  rota   785 mm
  +13791 ms T        D/C/E/F  91  81  87  86  komut  951/1000  yon   +273 rota   +274 hata   -1  rota   794 mm
  +13802 ms T        D/C/E/F  91  80  88  87  komut  944/1000  yon   +273 rota   +274 hata   -1  rota   803 mm
  +13812 ms T        D/C/E/F  89  78  86  85  komut  955/1000  yon   +273 rota   +274 hata   -1  rota   810 mm
  +13822 ms T        D/C/E/F  89  77  86  86  komut  959/1000  yon   +273 rota   +274 hata   -1  rota   818 mm
  +13834 ms T        D/C/E/F  93  72  89  85  komut  908/1000  yon   +273 rota   +274 hata   -1  rota   826 mm
  +13846 ms T        D/C/E/F  94  82  92  87  komut  964/ 995  yon   +274 rota   +274 hata   -1  rota   836 mm
  +13857 ms T        D/C/E/F  94  84  93  87  komut  983/ 976  yon   +274 rota   +274 hata   -0  rota   852 mm
  +13867 ms T        D/C/E/F  96  83  93  86  komut  959/1000  yon   +274 rota   +273 hata   +1  rota   874 mm
  +13878 ms T        D/C/E/F  96  83  93  87  komut  953/1000  yon   +274 rota   +272 hata   +2  rota   885 mm
  +13891 ms T        D/C/E/F  94  78  93  88  komut  931/1000  yon   +274 rota   +272 hata   +3  rota   895 mm
  +13902 ms T        D/C/E/F  96  65  94  89  komut  846/1000  yon   +275 rota   +272 hata   +3  rota   905 mm
  +13914 ms T        D/C/E/F  96  23  93  87  komut  648/1000  yon   +275 rota   +272 hata   +2  rota   912 mm
  +13924 ms T        D/C/E/F  95   3  88  88  komut  588/1000  yon   +275 rota   +273 hata   +2  rota   920 mm
  +13935 ms T        D/C/E/F  95   4  89  86  komut  612/1000  yon   +275 rota   +273 hata   +2  rota   929 mm
  +13946 ms T        D/C/E/F  62  32  90  85  komut  718/1000  yon   +275 rota   +274 hata   +2  rota   938 mm
  +13968 ms SOL_BAS  D/C/E/F   9  32  92  85  komut -1000/1000  yon   +275 rota   +274 hata   +2  rota   940 mm
  +13980 ms SOL      D/C/E/F  92  89  96  89  komut -1000/1000  yon   +277 rota   +274 hata   +3  rota   961 mm
  +13990 ms SOL      D/C/E/F  94  86  92  86  komut -1000/1000  yon   +278 rota   +274 hata   +4  rota   964 mm
  +14000 ms SOL      D/C/E/F  95  89  91  87  komut    0/1000  yon   +279 rota   +275 hata   +4  rota   967 mm
  +14010 ms SOL      D/C/E/F 100  87  94  88  komut    0/1000  yon   +280 rota   +275 hata   +5  rota   971 mm
  +14020 ms SOL      D/C/E/F 100  87  92  88  komut    0/1000  yon   +282 rota   +277 hata   +5  rota   976 mm
  +14031 ms SOL      D/C/E/F 100  85  93  88  komut    0/1000  yon   +284 rota   +280 hata   +4  rota   982 mm
  +14041 ms SOL      D/C/E/F 100  79  90  86  komut    0/1000  yon   +286 rota   +283 hata   +3  rota   986 mm
  +14051 ms SOL      D/C/E/F  92  80  88  89  komut    0/1000  yon   +289 rota   +287 hata   +1  rota   989 mm
  +14061 ms SOL      D/C/E/F 100  84  87  83  komut    0/1000  yon   +291 rota   +290 hata   +1  rota   992 mm
  +14071 ms SOL      D/C/E/F 100  82  88  89  komut    0/1000  yon   +293 rota   +290 hata   +3  rota   992 mm
  +14081 ms SOL      D/C/E/F  91  80  83  85  komut    0/1000  yon   +296 rota   +293 hata   +3  rota   994 mm
  +14093 ms SOL      D/C/E/F  99  84  83  82  komut    0/1000  yon   +299 rota   +300 hata   -2  rota   999 mm
  +14103 ms SOL      D/C/E/F  92  82  84  82  komut    0/1000  yon   +301 rota   +302 hata   -1  rota  1000 mm
  +14113 ms SOL      D/C/E/F 100  84  84  83  komut    0/1000  yon   +304 rota   +302 hata   +2  rota  1000 mm
  +14123 ms SOL      D/C/E/F  91  83  85  88  komut    0/1000  yon   +306 rota   +304 hata   +2  rota  1001 mm
  +14134 ms SOL      D/C/E/F  97  79  83  81  komut    0/1000  yon   +309 rota   +311 hata   -2  rota  1005 mm
  +14144 ms SOL      D/C/E/F  98  83  87  87  komut    0/1000  yon   +312 rota   +316 hata   -5  rota  1008 mm
  +14154 ms SOL      D/C/E/F  93  82  85  85  komut    0/1000  yon   +314 rota   +316 hata   -2  rota  1008 mm
  +14164 ms SOL      D/C/E/F  98  84  85  85  komut    0/1000  yon   +317 rota   +316 hata   +0  rota  1008 mm
  +14174 ms SOL      D/C/E/F  94  84  86  85  komut    0/1000  yon   +320 rota   +317 hata   +3  rota  1008 mm
  +14186 ms SOL      D/C/E/F  93  87  85  84  komut    0/1000  yon   +323 rota   +321 hata   +2  rota  1011 mm
  +14197 ms SOL      D/C/E/F  71  86  84  85  komut    0/1000  yon   +326 rota   +329 hata   -2  rota  1015 mm
  +14208 ms SOL      D/C/E/F   3  88  85  84  komut    0/1000  yon   +330 rota   +332 hata   -2  rota  1016 mm
  +14218 ms SOL      D/C/E/F  38  89  86  85  komut    0/1000  yon   +333 rota   +331 hata   +2  rota  1016 mm
  +14229 ms SOL      D/C/E/F  84  89  88  85  komut    0/1000  yon   +336 rota   +334 hata   +2  rota  1018 mm
  +14240 ms SOL      D/C/E/F  92  90  87  84  komut    0/1000  yon   +340 rota   +341 hata   -2  rota  1022 mm
  +14250 ms SOL      D/C/E/F  94  79  88  84  komut    0/1000  yon   +342 rota   +345 hata   -2  rota  1024 mm
  +14257 ms SOL      D/C/E/F  95  38  89  82  komut    0/1000  yon   +345 rota   +344 hata   +1  rota  1024 mm
  +14267 ms SOL_BIT  D/C/E/F  92   6  88  82  komut 1000/ 150  yon   +348 rota   +346 hata   +2  rota  1025 mm
  +14277 ms T        D/C/E/F  92  30  88  82  komut 1000/ 150  yon   +351 rota   +351 hata   -0  rota  1029 mm
  +14288 ms T        D/C/E/F  91  72  89  82  komut 1000/ 150  yon   +354 rota   +355 hata   -2  rota  1033 mm
  +14299 ms T        D/C/E/F  95  91  87  82  komut 1000/ 150  yon   +356 rota   +359 hata   -2  rota  1037 mm
  +14311 ms T        D/C/E/F  95  93  65  85  komut 1000/ 518  yon   +358 rota   +361 hata   -2  rota  1040 mm
  +14322 ms T        D/C/E/F  94  93  32  86  komut 1000/ 402  yon   +360 rota   +361 hata   -1  rota  1040 mm
  +14334 ms T        D/C/E/F  95  92   3  85  komut 1000/ 443  yon   +361 rota   +361 hata   -0  rota  1040 mm
  +14345 ms T        D/C/E/F  93  92   1  90  komut 1000/ 549  yon   +361 rota   +362 hata   -1  rota  1043 mm
  +14356 ms T        D/C/E/F  96  94   1  83  komut 1000/ 625  yon   +361 rota   +364 hata   -3  rota  1048 mm
  +14367 ms T        D/C/E/F  94  90   0  92  komut 1000/ 658  yon   +360 rota   +365 hata   -4  rota  1054 mm
  +14379 ms T        D/C/E/F  94  91   1  88  komut 1000/ 688  yon   +360 rota   +365 hata   -6  rota  1060 mm
  +14391 ms T        D/C/E/F  87  90  19  85  komut 1000/ 835  yon   +359 rota   +366 hata   -7  rota  1066 mm
  +14403 ms T        D/C/E/F  92  87  36  81  komut 1000/ 911  yon   +357 rota   +365 hata   -8  rota  1072 mm
  +14414 ms T        D/C/E/F  90  86  57  91  komut  941/1000  yon   +356 rota   +365 hata   -9  rota  1080 mm
  +14426 ms T        D/C/E/F  93  85  80  84  komut  813/1000  yon   +356 rota   +365 hata   -9  rota  1088 mm
  +14436 ms T        D/C/E/F  91  81  88  85  komut  838/1000  yon   +355 rota   +365 hata  -10  rota  1094 mm
  +14447 ms T        D/C/E/F  96  71  92  86  komut  802/1000  yon   +354 rota   +365 hata  -10  rota  1101 mm
  +14458 ms T        D/C/E/F  94  56  92  86  komut  765/1000  yon   +354 rota   +364 hata  -11  rota  1107 mm
  +14469 ms T        D/C/E/F  94  39  91  85  komut  714/1000  yon   +354 rota   +364 hata  -11  rota  1113 mm
  +14479 ms T        D/C/E/F  96  26  91  85  komut  687/1000  yon   +354 rota   +364 hata  -11  rota  1119 mm
  +14490 ms T        D/C/E/F  94   7  90  83  komut  616/1000  yon   +354 rota   +364 hata  -10  rota  1128 mm
  +14501 ms T        D/C/E/F  97   4  89  83  komut  654/1000  yon   +354 rota   +364 hata  -10  rota  1135 mm
  +14511 ms T        D/C/E/F  95   3  87  84  komut  680/1000  yon   +355 rota   +364 hata  -10  rota  1142 mm
  +14523 ms T        D/C/E/F  94   4  87  85  komut  699/1000  yon   +355 rota   +364 hata   -9  rota  1148 mm
  +14535 ms T        D/C/E/F  92   5  85  84  komut  722/1000  yon   +356 rota   +364 hata   -8  rota  1158 mm
  +14546 ms T        D/C/E/F  97   8  85  84  komut  742/1000  yon   +357 rota   +364 hata   -8  rota  1164 mm
  +14558 ms T        D/C/E/F  92  12  85  85  komut  774/1000  yon   +357 rota   +364 hata   -7  rota  1171 mm
  +14569 ms T        D/C/E/F  92  18  85  85  komut  809/1000  yon   +358 rota   +364 hata   -6  rota  1177 mm
  +14579 ms T        D/C/E/F  88  17  84  85  komut  799/1000  yon   +359 rota   +364 hata   -5  rota  1185 mm
  +14590 ms T        D/C/E/F  94  14  85  86  komut  774/1000  yon   +360 rota   +364 hata   -4  rota  1194 mm
  +14600 ms T        D/C/E/F  95   9  83  85  komut  768/1000  yon   +360 rota   +364 hata   -4  rota  1201 mm
  +14610 ms T        D/C/E/F  96   2  84  85  komut  726/1000  yon   +361 rota   +364 hata   -3  rota  1208 mm
  +14621 ms T        D/C/E/F  96   0  83  84  komut  739/1000  yon   +362 rota   +364 hata   -2  rota  1216 mm
  +14633 ms T        D/C/E/F  95   0  84  84  komut  736/1000  yon   +363 rota   +364 hata   -1  rota  1224 mm
  +14643 ms T        D/C/E/F  93   1  84  85  komut  734/1000  yon   +364 rota   +364 hata   -0  rota  1229 mm
  +14654 ms T        D/C/E/F  56  16  83  83  komut  766/1000  yon   +365 rota   +364 hata   +1  rota  1237 mm
  +14659 ms SOL_BAS  D/C/E/F  18  39  83  83  komut -1000/1000  yon   +365 rota   +364 hata   +1  rota  1240 mm
  +14669 ms SOL      D/C/E/F   0  66  81  84  komut -1000/1000  yon   +366 rota   +364 hata   +2  rota  1247 mm
  +14679 ms SOL      D/C/E/F  11  82  79  80  komut -1000/1000  yon   +367 rota   +365 hata   +2  rota  1254 mm
  +14689 ms SOL      D/C/E/F  50  84  81  79  komut -1000/1000  yon   +367 rota   +367 hata   +1  rota  1259 mm
  +14699 ms SOL      D/C/E/F  84  86  84  81  komut -1000/1000  yon   +368 rota   +369 hata   -0  rota  1263 mm
  +14709 ms SOL      D/C/E/F  93  89  84  75  komut    0/1000  yon   +370 rota   +369 hata   +0  rota  1264 mm
  +14719 ms SOL      D/C/E/F  95  90  86  59  komut    0/1000  yon   +371 rota   +369 hata   +2  rota  1264 mm
  +14729 ms SOL      D/C/E/F  94  93  83  76  komut    0/1000  yon   +372 rota   +372 hata   +1  rota  1267 mm
  +14740 ms SOL      D/C/E/F  92  89  63  81  komut    0/1000  yon   +374 rota   +375 hata   -1  rota  1272 mm
  +14750 ms SOL      D/C/E/F  70  70  70  84  komut    0/1000  yon   +376 rota   +375 hata   +1  rota  1272 mm
  +14760 ms SOL      D/C/E/F  67  68  89  81  komut    0/1000  yon   +378 rota   +376 hata   +2  rota  1273 mm
  +14770 ms SOL      D/C/E/F  66  76  90  84  komut    0/1000  yon   +380 rota   +379 hata   +1  rota  1276 mm
  +14780 ms SOL      D/C/E/F  82  90  90  78  komut    0/1000  yon   +382 rota   +383 hata   -1  rota  1280 mm
  +14790 ms SOL      D/C/E/F  81  94  94  84  komut    0/1000  yon   +384 rota   +383 hata   +1  rota  1280 mm
  +14800 ms SOL      D/C/E/F  82  91  93  79  komut    0/1000  yon   +387 rota   +385 hata   +2  rota  1281 mm
  +14810 ms SOL      D/C/E/F  87  95  93  80  komut    0/1000  yon   +389 rota   +389 hata   -0  rota  1285 mm
  +14820 ms SOL      D/C/E/F  77  93  94  83  komut    0/1000  yon   +391 rota   +392 hata   -1  rota  1288 mm
  +14830 ms SOL      D/C/E/F  79  91  92  77  komut    0/1000  yon   +394 rota   +393 hata   +1  rota  1288 mm
  +14840 ms SOL      D/C/E/F  72  94  93  82  komut    0/1000  yon   +396 rota   +395 hata   +1  rota  1290 mm
  +14850 ms SOL      D/C/E/F  63  92  93  82  komut    0/1000  yon   +399 rota   +400 hata   -1  rota  1294 mm
  +14860 ms SOL      D/C/E/F  70  92  91  76  komut    0/1000  yon   +401 rota   +402 hata   -1  rota  1296 mm
  +14870 ms SOL      D/C/E/F  74  94  93  83  komut    0/1000  yon   +404 rota   +402 hata   +2  rota  1296 mm
  +14890 ms SOL      D/C/E/F  76  92  93  78  komut    0/1000  yon   +405 rota   +402 hata   +2  rota  1296 mm
  +14900 ms SOL      D/C/E/F  90  89  92  80  komut    0/1000  yon   +411 rota   +412 hata   -1  rota  1306 mm
  +14910 ms SOL      D/C/E/F  96  90  92  75  komut    0/1000  yon   +414 rota   +415 hata   -1  rota  1309 mm
  +14920 ms SOL      D/C/E/F  95  91  90  79  komut    0/1000  yon   +416 rota   +417 hata   -1  rota  1313 mm
  +14930 ms SOL      D/C/E/F  73  62  86  75  komut    0/1000  yon   +419 rota   +419 hata   +0  rota  1317 mm
  +14940 ms SOL      D/C/E/F  36  60  86  73  komut    0/1000  yon   +422 rota   +421 hata   +1  rota  1321 mm
  +14950 ms SOL      D/C/E/F   0  69  84  72  komut    0/1000  yon   +425 rota   +422 hata   +3  rota  1324 mm
  +14960 ms SOL      D/C/E/F  36  82  84  75  komut    0/1000  yon   +428 rota   +423 hata   +5  rota  1329 mm
  +14970 ms SOL      D/C/E/F  79  79  83  75  komut    0/1000  yon   +430 rota   +422 hata   +8  rota  1333 mm
  +14981 ms SOL      D/C/E/F  94  78  84  78  komut    0/1000  yon   +434 rota   +424 hata  +10  rota  1336 mm
  +14991 ms SOL      D/C/E/F  95  43  80  80  komut    0/1000  yon   +437 rota   +424 hata  +13  rota  1340 mm
  +14992 ms SOL      D/C/E/F  95  43  80  80  komut    0/1000  yon   +437 rota   +424 hata  +13  rota  1340 mm
  +15002 ms SOL_BIT  D/C/E/F  92   3  58  81  komut 1000/ 150  yon   +440 rota   +424 hata  +16  rota  1344 mm
  +15013 ms T        D/C/E/F  93   0  62  76  komut 1000/ 150  yon   +443 rota   +424 hata  +19  rota  1348 mm
  +15024 ms T        D/C/E/F  89  30  78  80  komut 1000/ 150  yon   +447 rota   +424 hata  +23  rota  1353 mm
  +15035 ms T        D/C/E/F  92  71  75  78  komut 1000/ 150  yon   +449 rota   +424 hata  +25  rota  1357 mm
  +15045 ms T        D/C/E/F  88  79  48  81  komut 1000/ 150  yon   +451 rota   +424 hata  +27  rota  1360 mm
  +15055 ms T        D/C/E/F  93  78  21  84  komut 1000/ 417  yon   +452 rota   +424 hata  +29  rota  1365 mm
  +15065 ms T        D/C/E/F  92  80   4  86  komut 1000/ 422  yon   +453 rota   +423 hata  +30  rota  1368 mm
  +15075 ms T        D/C/E/F  89  79   0  90  komut 1000/ 531  yon   +454 rota   +424 hata  +30  rota  1373 mm
  +15086 ms T        D/C/E/F  96  80   0  81  komut 1000/ 638  yon   +454 rota   +423 hata  +30  rota  1378 mm
  +15097 ms T        D/C/E/F  88  78   0  90  komut 1000/ 700  yon   +453 rota   +423 hata  +30  rota  1383 mm
  +15107 ms T        D/C/E/F  89  80   0  85  komut 1000/ 742  yon   +453 rota   +423 hata  +30  rota  1388 mm
  +15119 ms T        D/C/E/F  91  79   0  85  komut 1000/ 735  yon   +452 rota   +423 hata  +29  rota  1395 mm
  +15130 ms T        D/C/E/F  85  82  15  90  komut 1000/ 807  yon   +451 rota   +423 hata  +28  rota  1400 mm
  +15142 ms T        D/C/E/F  87  81  28  89  komut 1000/ 868  yon   +450 rota   +423 hata  +27  rota  1409 mm
  +15153 ms T        D/C/E/F  92  83  44  79  komut 1000/ 907  yon   +449 rota   +423 hata  +26  rota  1414 mm
  +15164 ms T        D/C/E/F  88  80  58  79  komut  959/1000  yon   +448 rota   +423 hata  +25  rota  1421 mm
  +15174 ms T        D/C/E/F  83  78  69  79  komut  888/1000  yon   +448 rota   +423 hata  +25  rota  1428 mm
  +15187 ms T        D/C/E/F  92  79  81  83  komut  901/1000  yon   +447 rota   +423 hata  +24  rota  1436 mm
  +15197 ms T        D/C/E/F  92  71  86  85  komut  863/1000  yon   +447 rota   +424 hata  +23  rota  1444 mm
  +15209 ms T        D/C/E/F  94  64  89  81  komut  867/1000  yon   +447 rota   +424 hata  +23  rota  1451 mm
  +15220 ms T        D/C/E/F  93  51  88  82  komut  798/1000  yon   +447 rota   +424 hata  +23  rota  1461 mm
  +15231 ms T        D/C/E/F  94  40  89  86  komut  729/1000  yon   +447 rota   +424 hata  +23  rota  1468 mm
  +15242 ms T        D/C/E/F  95  31  90  82  komut  725/1000  yon   +447 rota   +424 hata  +23  rota  1474 mm
  +15253 ms T        D/C/E/F  94  22  90  86  komut  702/1000  yon   +447 rota   +423 hata  +23  rota  1483 mm
  +15264 ms T        D/C/E/F  94   4  91  82  komut  625/1000  yon   +447 rota   +423 hata  +24  rota  1491 mm
  +15275 ms T        D/C/E/F  96   1  92  85  komut  640/1000  yon   +448 rota   +423 hata  +24  rota  1498 mm
  +15286 ms T        D/C/E/F  95   0  93  83  komut  636/1000  yon   +448 rota   +423 hata  +25  rota  1505 mm
  +15296 ms T        D/C/E/F  93   3  93  83  komut  658/1000  yon   +449 rota   +423 hata  +26  rota  1512 mm
  +15308 ms T        D/C/E/F  92  12  92  83  komut  732/1000  yon   +449 rota   +423 hata  +26  rota  1520 mm
  +15318 ms T        D/C/E/F  91  25  92  84  komut  846/1000  yon   +450 rota   +423 hata  +27  rota  1526 mm
  +15328 ms T        D/C/E/F  92  41  93  83  komut  909/1000  yon   +451 rota   +423 hata  +28  rota  1533 mm
  +15338 ms T        D/C/E/F  91  57  94  83  komut  977/ 982  yon   +452 rota   +423 hata  +29  rota  1539 mm
  +15351 ms T        D/C/E/F  49  72  93  83  komut  969/ 990  yon   +453 rota   +423 hata  +30  rota  1548 mm
  +15360 ms SOL_BAS  D/C/E/F  15  87  93  85  komut -1000/1000  yon   +454 rota   +423 hata  +31  rota  1555 mm
  +15370 ms SOL      D/C/E/F   0  89  93  83  komut -1000/1000  yon   +455 rota   +423 hata  +31  rota  1562 mm
  +15380 ms SOL      D/C/E/F   0  87  94  84  komut -1000/1000  yon   +455 rota   +423 hata  +32  rota  1568 mm
  +15390 ms SOL      D/C/E/F  23  87  93  81  komut -1000/1000  yon   +456 rota   +423 hata  +33  rota  1575 mm
  +15400 ms SOL      D/C/E/F  55  88  92  81  komut -1000/1000  yon   +457 rota   +423 hata  +34  rota  1581 mm
  +15411 ms SOL      D/C/E/F  81  87  94  80  komut    0/1000  yon   +458 rota   +424 hata  +34  rota  1564 mm
  +15421 ms SOL      D/C/E/F  93  86  95  86  komut    0/1000  yon   +459 rota   +428 hata  +31  rota  1485 mm
  +15432 ms SOL      D/C/E/F  94  83  92  66  komut    0/1000  yon   +461  (ROTADAN KOPUK)
  +15442 ms SOL      D/C/E/F  93  83  92  61  komut    0/1000  yon   +463  (ROTADAN KOPUK)
  +15452 ms SOL      D/C/E/F  97  84  90  76  komut    0/1000  yon   +465  (ROTADAN KOPUK)
  +15462 ms SOL      D/C/E/F  93  83  90  88  komut    0/1000  yon   +467  (ROTADAN KOPUK)
  +15472 ms SOL      D/C/E/F  91  80  86  83  komut    0/1000  yon   +469  (ROTADAN KOPUK)
  +15483 ms SOL      D/C/E/F  97  81  86  89  komut    0/1000  yon   +472  (ROTADAN KOPUK)
  +15495 ms SOL      D/C/E/F  93  80  83  84  komut    0/1000  yon   +475  (ROTADAN KOPUK)
  +15506 ms SOL      D/C/E/F 100  82  84  83  komut    0/1000  yon   +478  (ROTADAN KOPUK)
  +15516 ms SOL      D/C/E/F  90  79  82  89  komut    0/1000  yon   +480  (ROTADAN KOPUK)
  +15526 ms SOL      D/C/E/F  95  78  81  82  komut    0/1000  yon   +483  (ROTADAN KOPUK)
  +15536 ms SOL      D/C/E/F  94  82  84  86  komut    0/1000  yon   +485 rota   +478 hata   +7  rota   630 mm
  +15547 ms SOL      D/C/E/F  92  81  81  83  komut    0/1000  yon   +489 rota   +485 hata   +4  rota   626 mm
  +15558 ms SOL      D/C/E/F  93  82  83  83  komut    0/1000  yon   +492 rota   +492 hata   -0  rota   622 mm
  +15568 ms SOL      D/C/E/F  89  84  83  84  komut    0/1000  yon   +495 rota   +499 hata   -4  rota   618 mm
  +15578 ms SOL      D/C/E/F  70  84  83  84  komut    0/1000  yon   +498 rota   +503 hata   -5  rota   616 mm
  +15589 ms SOL      D/C/E/F   7  85  82  81  komut    0/1000  yon   +501 rota   +503 hata   -2  rota   616 mm
  +15599 ms SOL      D/C/E/F   0  88  84  84  komut    0/1000  yon   +504 rota   +502 hata   +2  rota   616 mm
  +15609 ms SOL      D/C/E/F  14  85  81  83  komut    0/1000  yon   +507 rota   +503 hata   +4  rota   616 mm
  +15620 ms SOL      D/C/E/F  54  84  81  81  komut    0/1000  yon   +510 rota   +510 hata   +0  rota   612 mm
  +15632 ms SOL      D/C/E/F  91  84  82  84  komut    0/1000  yon   +513 rota   +517 hata   -4  rota   608 mm
  +15642 ms SOL      D/C/E/F  96  59  84  82  komut    0/1000  yon   +517 rota   +517 hata   -1  rota   608 mm
  +15647 ms SOL      D/C/E/F  95  23  84  81  komut    0/1000  yon   +518 rota   +517 hata   +1  rota   608 mm
  +15657 ms SOL_BIT  D/C/E/F  92   1  82  83  komut 1000/ 150  yon   +521 rota   +520 hata   +1  rota   606 mm
  +15667 ms T        D/C/E/F  95   4  84  81  komut 1000/ 150  yon   +524 rota   +525 hata   -1  rota   603 mm
  +15677 ms T        D/C/E/F  93  36  83  82  komut 1000/ 150  yon   +527 rota   +529 hata   -2  rota   600 mm
  +15690 ms T        D/C/E/F  93  72  80  80  komut 1000/ 150  yon   +530 rota   +529 hata   +1  rota   600 mm
  +15700 ms T        D/C/E/F  93  88  65  80  komut 1000/ 150  yon   +532 rota   +529 hata   +3  rota   600 mm
  +15713 ms T        D/C/E/F  98  91  42  83  komut 1000/ 524  yon   +533 rota   +529 hata   +4  rota   600 mm
  +15724 ms T        D/C/E/F  93  88  23  85  komut 1000/ 620  yon   +534 rota   +529 hata   +4  rota   600 mm
  +15734 ms T        D/C/E/F  95  90  27  85  komut 1000/ 754  yon   +534 rota   +529 hata   +5  rota   600 mm
  +15745 ms T        D/C/E/F  95  89  32  82  komut 1000/ 802  yon   +533 rota   +529 hata   +4  rota   600 mm
  +15757 ms T        D/C/E/F  89  88  43  90  komut 1000/ 891  yon   +533 rota   +529 hata   +4  rota   600 mm
  +15768 ms T        D/C/E/F  96  88  57  79  komut 1000/ 941  yon   +532 rota   +529 hata   +3  rota   600 mm
  +15778 ms T        D/C/E/F  89  86  75  88  komut  868/1000  yon   +531 rota   +529 hata   +2  rota   600 mm
  +15800 ms T        D/C/E/F  89  62  88  85  komut  711/1000  yon   +530 rota   +529 hata   +1  rota   600 mm
  +15811 ms T        D/C/E/F  96  18  90  81  komut  554/1000  yon   +529 rota   +529 hata   +0  rota   600 mm
  +15823 ms T        D/C/E/F  90   4  91  86  komut  555/1000  yon   +529 rota   +529 hata   -0  rota   600 mm
  +15833 ms T        D/C/E/F  95   0  91  80  komut  610/1000  yon   +529 rota   +529 hata   -0  rota   600 mm
  +15844 ms T        D/C/E/F  94   1  92  84  komut  596/1000  yon   +529 rota   +529 hata   -0  rota   600 mm
  +15855 ms T        D/C/E/F  95   1  91  84  komut  626/1000  yon   +529 rota   +529 hata   +0  rota   600 mm
  +15868 ms T        D/C/E/F  93   5  91  83  komut  674/1000  yon   +529 rota   +529 hata   +0  rota   600 mm
  +15879 ms T        D/C/E/F  92   9  91  84  komut  718/1000  yon   +530 rota   +529 hata   +1  rota   600 mm
  +15890 ms T        D/C/E/F  97  12  92  85  komut  747/1000  yon   +531 rota   +529 hata   +2  rota   600 mm
  +15902 ms T        D/C/E/F  93  11  89  84  komut  769/1000  yon   +532 rota   +529 hata   +3  rota   600 mm
  +15912 ms T        D/C/E/F  94   9  89  82  komut  754/1000  yon   +533 rota   +529 hata   +4  rota   600 mm
  +15922 ms T        D/C/E/F  94   5  88  85  komut  745/1000  yon   +533 rota   +533 hata   +0  rota   596 mm
  +15933 ms T        D/C/E/F  96   2  88  84  komut  746/1000  yon   +534 rota   +538 hata   -3  rota   592 mm
  +15945 ms T        D/C/E/F  95   0  85  84  komut  761/1000  yon   +536 rota   +538 hata   -2  rota   592 mm
  +15955 ms T        D/C/E/F  97   0  83  83  komut  759/1000  yon   +537 rota   +538 hata   -1  rota   592 mm
  +15966 ms T        D/C/E/F  96   0  83  84  komut  755/1000  yon   +538 rota   +539 hata   -1  rota   590 mm
  +15976 ms T        D/C/E/F  94   0  82  84  komut  752/1000  yon   +539 rota   +542 hata   -3  rota   583 mm
  +15988 ms T        D/C/E/F  96  10  83  84  komut  794/1000  yon   +540 rota   +544 hata   -4  rota   576 mm
  +15999 ms T        D/C/E/F  95  20  80  84  komut  866/1000  yon   +541 rota   +544 hata   -4  rota   569 mm
  +16012 ms T        D/C/E/F  95  29  80  84  komut  889/1000  yon   +542 rota   +544 hata   -2  rota   559 mm
  +16023 ms T        D/C/E/F  96  38  62  84  komut 1000/ 956  yon   +543 rota   +544 hata   -2  rota   552 mm
  +16033 ms T        D/C/E/F  95  48  62  84  komut 1000/ 895  yon   +543 rota   +544 hata   -1  rota   545 mm
  +16043 ms T        D/C/E/F  93  58  62  83  komut 1000/ 871  yon   +544 rota   +544 hata   -0  rota   538 mm
  +16055 ms T        D/C/E/F  80  64  64  81  komut 1000/ 928  yon   +544 rota   +544 hata   +0  rota   529 mm
  +16059 ms SOL_BAS  D/C/E/F  27  66  64  53  komut -1000/1000  yon   +544 rota   +544 hata   +0  rota   526 mm
  +16067 ms SOL_BIT  D/C/E/F   0  30  70   5  komut  960/ 960  yon   +545 rota   +544 hata   +0  rota   521 mm
  +16079 ms T        D/C/E/F  34   0   0  10  komut 1000/ 930  yon   +545 rota   +544 hata   +1  rota   512 mm
  +16091 ms T        D/C/E/F  85  23  31  64  komut 1000/ 826  yon   +545 rota   +544 hata   +1  rota   504 mm
  +16101 ms T        D/C/E/F  94  70  78  84  komut  923/1000  yon   +546 rota   +544 hata   +1  rota   496 mm
  +16112 ms T        D/C/E/F  91  80  79  84  komut 1000/ 934  yon   +546 rota   +544 hata   +2  rota   489 mm
  +16124 ms T        D/C/E/F  87  79  79  83  komut 1000/ 951  yon   +546 rota   +544 hata   +2  rota   483 mm
  +16134 ms T        D/C/E/F  90  83  77  84  komut 1000/ 936  yon   +546 rota   +544 hata   +2  rota   473 mm
  +16146 ms T        D/C/E/F  88  85  76  84  komut 1000/ 929  yon   +546 rota   +544 hata   +2  rota   464 mm
  +16156 ms T        D/C/E/F  92  88  81  89  komut  999/ 960  yon   +546 rota   +544 hata   +2  rota   456 mm
  +16168 ms T        D/C/E/F  94  87  80  86  komut  997/ 962  yon   +546 rota   +544 hata   +2  rota   448 mm
  +16179 ms T        D/C/E/F  95  88  83  88  komut  952/1000  yon   +546 rota   +544 hata   +2  rota   438 mm
  +16190 ms T        D/C/E/F  92  88  84  86  komut  968/ 991  yon   +546 rota   +544 hata   +2  rota   429 mm
  +16200 ms T        D/C/E/F  94  87  85  87  komut  973/ 986  yon   +546 rota   +544 hata   +2  rota   421 mm
  +16210 ms T        D/C/E/F  92  87  88  85  komut  977/ 982  yon   +546 rota   +544 hata   +2  rota   414 mm
  +16220 ms T        D/C/E/F  91  87  89  86  komut  976/ 983  yon   +546 rota   +544 hata   +2  rota   407 mm
  +16232 ms T        D/C/E/F  94  87  88  84  komut  980/ 979  yon   +546 rota   +544 hata   +2  rota   400 mm
  +16242 ms T        D/C/E/F  91  86  88  88  komut  982/ 977  yon   +546 rota   +544 hata   +2  rota   392 mm
  +16253 ms T        D/C/E/F  93  87  89  85  komut  984/ 975  yon   +546 rota   +544 hata   +2  rota   385 mm
  +16264 ms T        D/C/E/F  94  88  89  90  komut  983/ 976  yon   +546 rota   +544 hata   +2  rota   375 mm
  +16274 ms T        D/C/E/F  95  88  89  86  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   367 mm
  +16286 ms T        D/C/E/F  93  90  88  90  komut  991/ 968  yon   +546 rota   +544 hata   +2  rota   358 mm
  +16296 ms T        D/C/E/F  95  89  87  85  komut  989/ 970  yon   +546 rota   +544 hata   +2  rota   350 mm
  +16306 ms T        D/C/E/F  94  88  91  88  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   342 mm
  +16316 ms T        D/C/E/F  93  87  89  88  komut  977/ 982  yon   +546 rota   +544 hata   +2  rota   334 mm
  +16327 ms T        D/C/E/F  95  85  88  87  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   326 mm
  +16337 ms T        D/C/E/F  96  84  89  87  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   318 mm
  +16349 ms T        D/C/E/F  96  86  88  86  komut  979/ 980  yon   +546 rota   +544 hata   +2  rota   308 mm
  +16360 ms T        D/C/E/F  92  83  86  86  komut  980/ 979  yon   +546 rota   +544 hata   +2  rota   298 mm
  +16371 ms T        D/C/E/F  94  82  86  86  komut  984/ 975  yon   +546 rota   +544 hata   +2  rota   290 mm
  +16383 ms T        D/C/E/F  96  81  84  86  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   282 mm
  +16394 ms T        D/C/E/F  97  81  83  87  komut  979/ 980  yon   +546 rota   +544 hata   +2  rota   273 mm
  +16404 ms T        D/C/E/F  97  82  83  87  komut  980/ 979  yon   +546 rota   +544 hata   +2  rota   266 mm
  +16415 ms T        D/C/E/F  96  80  81  86  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   256 mm
  +16426 ms T        D/C/E/F  94  80  79  87  komut  983/ 976  yon   +546 rota   +544 hata   +2  rota   249 mm
  +16438 ms T        D/C/E/F  95  80  77  85  komut  976/ 983  yon   +546 rota   +544 hata   +2  rota   239 mm
  +16449 ms T        D/C/E/F  95  80  75  87  komut  981/ 978  yon   +546 rota   +544 hata   +2  rota   232 mm
  +16459 ms T        D/C/E/F  93  79  72  86  komut 1000/ 930  yon   +546 rota   +544 hata   +2  rota   224 mm
  +16470 ms T        D/C/E/F  93  79  67  85  komut 1000/ 912  yon   +546 rota   +544 hata   +2  rota   215 mm
  +16481 ms T        D/C/E/F  92  79  56  78  komut 1000/ 828  yon   +546 rota   +544 hata   +2  rota   207 mm
  +16492 ms T        D/C/E/F  94  79  23  60  komut 1000/ 640  yon   +546 rota   +544 hata   +2  rota   200 mm
  +16502 ms T        D/C/E/F  91  80   4  58  komut 1000/ 554  yon   +546 rota   +544 hata   +2  rota   191 mm
  +16512 ms T        D/C/E/F  92  79   0  63  komut 1000/ 551  yon   +546 rota   +544 hata   +2  rota   184 mm
  +16523 ms T        D/C/E/F  91  80   0  82  komut 1000/ 646  yon   +546 rota   +544 hata   +2  rota   174 mm
  +16536 ms T        D/C/E/F  91  83   8  84  komut 1000/ 702  yon   +545 rota   +544 hata   +1  rota   164 mm
  +16546 ms T        D/C/E/F  92  81  35  82  komut 1000/ 885  yon   +545 rota   +544 hata   +1  rota   157 mm
  +16550 ms SAG_BAS  D/C/E/F  91  81  63  29  komut 1000/-1000  yon   +545 rota   +544 hata   +1  rota   153 mm
  +16560 ms SAG      D/C/E/F  95  83  76   0  komut 1000/-1000  yon   +544 rota   +544 hata   +0  rota   146 mm
  +16571 ms SAG      D/C/E/F  91  84  83   0  komut 1000/-1000  yon   +544 rota   +544 hata   -1  rota   140 mm
  +16584 ms SAG      D/C/E/F  92  85  84  34  komut 1000/-1000  yon   +543 rota   +544 hata   -1  rota   135 mm
  +16594 ms SAG      D/C/E/F  93  87  86  68  komut 1000/   0  yon   +542 rota   +544 hata   -3  rota   129 mm
  +16604 ms SAG      D/C/E/F  90  93  86  85  komut 1000/   0  yon   +540 rota   +544 hata   -3  rota   126 mm
  +16615 ms SAG      D/C/E/F  95  94  91  87  komut 1000/   0  yon   +539 rota   +544 hata   -5  rota   122 mm
  +16638 ms SAG      D/C/E/F  93  94  93  91  komut 1000/   0  yon   +538 rota   +544 hata   -6  rota   119 mm
  +16648 ms SAG      D/C/E/F  92  97  96  90  komut 1000/   0  yon   +534 rota   +544 hata  -10  rota   110 mm
  +16659 ms SAG      D/C/E/F  99  98  97  90  komut 1000/   0  yon   +532 rota   +544 hata  -13  rota   103 mm
  +16669 ms SAG      D/C/E/F  97  96  97  90  komut 1000/   0  yon   +530 rota   +544 hata  -14  rota    99 mm
  +16679 ms SAG      D/C/E/F  97  97  96  85  komut 1000/   0  yon   +528 rota   +544 hata  -17  rota    95 mm
  +16690 ms SAG      D/C/E/F  96  97 100  93  komut 1000/   0  yon   +525 rota   +544 hata  -19  rota    90 mm
  +16701 ms SAG      D/C/E/F  96  97  95  84  komut 1000/   0  yon   +523 rota   +544 hata  -21  rota    87 mm
  +16711 ms SAG      D/C/E/F  90  95 100  89  komut 1000/   0  yon   +520 rota   +544 hata  -24  rota    82 mm
  +16721 ms SAG      D/C/E/F  92  97  98  84  komut 1000/   0  yon   +518 rota   +544 hata  -26  rota    78 mm
  +16731 ms SAG      D/C/E/F  90  96 100  96  komut 1000/   0  yon   +516 rota   +544 hata  -28  rota    75 mm
  +16742 ms SAG      D/C/E/F  96  95  97  88  komut 1000/   0  yon   +513 rota   +541 hata  -28  rota   106 mm
  +16753 ms SAG      D/C/E/F  92  92  98  85  komut 1000/   0  yon   +510 rota   +534 hata  -24  rota   156 mm
  +16763 ms SAG      D/C/E/F  90  93 100  96  komut 1000/   0  yon   +508  (ROTADAN KOPUK)
  +16774 ms SAG      D/C/E/F  94  91  94  83  komut 1000/   0  yon   +505  (ROTADAN KOPUK)
  +16784 ms SAG      D/C/E/F  87  90  98  95  komut 1000/   0  yon   +502  (ROTADAN KOPUK)
  +16794 ms SAG      D/C/E/F  94  90  96  85  komut 1000/   0  yon   +500  (ROTADAN KOPUK)
  +16804 ms SAG      D/C/E/F  89  87  94  86  komut 1000/   0  yon   +497  (ROTADAN KOPUK)
  +16814 ms SAG      D/C/E/F  91  85  95  91  komut 1000/   0  yon   +495  (ROTADAN KOPUK)
  +16825 ms SAG      D/C/E/F  91  84  93  87  komut 1000/   0  yon   +492  (ROTADAN KOPUK)
  +16836 ms SAG      D/C/E/F  90  82  94  87  komut 1000/   0  yon   +489  (ROTADAN KOPUK)
  +16846 ms SAG      D/C/E/F  90  83  91  43  komut 1000/   0  yon   +486  (ROTADAN KOPUK)
  +16856 ms SAG      D/C/E/F  88  79  88   4  komut 1000/   0  yon   +483  (ROTADAN KOPUK)
  +16866 ms SAG      D/C/E/F  89  78  90   0  komut 1000/   0  yon   +480 rota   +453 hata  +28  rota   878 mm
  +16876 ms SAG      D/C/E/F  88  78  88  12  komut 1000/   0  yon   +477 rota   +453 hata  +25  rota   874 mm
  +16887 ms SAG      D/C/E/F  91  77  86  59  komut 1000/   0  yon   +474 rota   +453 hata  +21  rota   870 mm
  +16897 ms SAG      D/C/E/F  90  79  84  87  komut 1000/   0  yon   +471 rota   +453 hata  +18  rota   866 mm
  +16907 ms SAG      D/C/E/F  89  78  78  87  komut 1000/   0  yon   +468 rota   +453 hata  +15  rota   862 mm
  +16916 ms SAG      D/C/E/F  89  79  38  86  komut 1000/   0  yon   +466 rota   +454 hata  +12  rota   858 mm
  +16928 ms SAG_BIT  D/C/E/F  87  80   0  87  komut  150/1000  yon   +462 rota   +454 hata   +7  rota   852 mm
  +16938 ms T        D/C/E/F  87  77   0  85  komut  150/1000  yon   +459 rota   +454 hata   +5  rota   849 mm
  +16948 ms T        D/C/E/F  84  78  22  83  komut  150/1000  yon   +456 rota   +453 hata   +3  rota   846 mm
  +16958 ms T        D/C/E/F  86  74  66  83  komut  150/1000  yon   +454 rota   +454 hata   +0  rota   841 mm
  +16968 ms T        D/C/E/F  91  46  82  84  komut  150/1000  yon   +452 rota   +454 hata   -1  rota   837 mm
  +16978 ms T        D/C/E/F  92  22  82  83  komut  448/1000  yon   +451 rota   +454 hata   -3  rota   833 mm
  +16990 ms T        D/C/E/F  90   9  82  84  komut  489/1000  yon   +450 rota   +454 hata   -3  rota   829 mm
  +17000 ms T        D/C/E/F  97   3  84  83  komut  558/1000  yon   +450 rota   +454 hata   -4  rota   824 mm
  +17012 ms T        D/C/E/F  92   1  84  88  komut  648/1000  yon   +450 rota   +454 hata   -4  rota   819 mm
  +17025 ms T        D/C/E/F  94   0  82  83  komut  680/1000  yon   +451 rota   +454 hata   -3  rota   812 mm
  +17037 ms T        D/C/E/F  91   3  85  89  komut  701/1000  yon   +452 rota   +454 hata   -2  rota   808 mm
  +17048 ms T        D/C/E/F  98   9  85  85  komut  785/1000  yon   +452 rota   +454 hata   -2  rota   799 mm
  +17058 ms T        D/C/E/F  96  23  84  85  komut  854/1000  yon   +453 rota   +454 hata   -1  rota   794 mm
  +17070 ms T        D/C/E/F  92  37  85  85  komut  923/1000  yon   +454 rota   +454 hata   +0  rota   786 mm
  +17081 ms T        D/C/E/F  95  52  84  84  komut 1000/ 956  yon   +455 rota   +454 hata   +1  rota   775 mm
  +17093 ms T        D/C/E/F  94  67  84  85  komut 1000/ 942  yon   +456 rota   +454 hata   +2  rota   765 mm
  +17103 ms T        D/C/E/F  91  77  85  84  komut 1000/ 941  yon   +457 rota   +454 hata   +3  rota   759 mm
  +17115 ms T        D/C/E/F  87  85  83  85  komut 1000/ 933  yon   +457 rota   +454 hata   +3  rota   752 mm
  +17127 ms T        D/C/E/F  76  87  85  87  komut  974/ 985  yon   +457 rota   +454 hata   +3  rota   745 mm
  +17138 ms T        D/C/E/F  69  85  85  86  komut  950/1000  yon   +457 rota   +454 hata   +4  rota   734 mm
  +17150 ms T        D/C/E/F  63  83  90  87  komut  903/1000  yon   +457 rota   +454 hata   +4  rota   727 mm
  +17162 ms T        D/C/E/F  67  74  91  87  komut  841/1000  yon   +457 rota   +454 hata   +4  rota   719 mm
  +17172 ms T        D/C/E/F  92  29  94  87  komut  675/1000  yon   +458 rota   +453 hata   +4  rota   710 mm
  +17184 ms T        D/C/E/F  94   6  93  87  komut  586/1000  yon   +458 rota   +453 hata   +5  rota   702 mm
  +17195 ms T        D/C/E/F  93   2  96  87  komut  577/1000  yon   +458 rota   +453 hata   +5  rota   695 mm
  +17205 ms T        D/C/E/F  93  15  94  85  komut  667/1000  yon   +459 rota   +453 hata   +6  rota   688 mm
  +17216 ms T        D/C/E/F  67  46  95  85  komut  807/1000  yon   +459 rota   +453 hata   +6  rota   680 mm
  +17220 ms SOL_BAS  D/C/E/F  23  46  95  85  komut -1000/1000  yon   +459 rota   +453 hata   +6  rota   677 mm
  +17230 ms SOL      D/C/E/F   0  81  94  85  komut -1000/1000  yon   +460 rota   +453 hata   +7  rota   670 mm
  +17240 ms SOL      D/C/E/F  14  88  93  84  komut -1000/1000  yon   +460 rota   +453 hata   +7  rota   665 mm
  +17250 ms SOL      D/C/E/F  52  89  96  84  komut -1000/1000  yon   +461 rota   +454 hata   +7  rota   659 mm
  +17260 ms SOL      D/C/E/F  89  88  95  85  komut -1000/1000  yon   +462 rota   +455 hata   +7  rota   655 mm
  +17270 ms SOL      D/C/E/F  92  90  96  90  komut    0/1000  yon   +463 rota   +456 hata   +7  rota   652 mm
  +17280 ms SOL      D/C/E/F  97  90  95  86  komut    0/1000  yon   +465 rota   +458 hata   +6  rota   648 mm
  +17290 ms SOL      D/C/E/F  98  90  94  88  komut    0/1000  yon   +466 rota   +461 hata   +5  rota   644 mm
  +17300 ms SOL      D/C/E/F  97  91  94  88  komut    0/1000  yon   +468 rota   +464 hata   +4  rota   640 mm
  +17310 ms SOL      D/C/E/F  98  88  93  85  komut    0/1000  yon   +470 rota   +468 hata   +2  rota   637 mm
  +17321 ms SOL      D/C/E/F  98  88  92  87  komut    0/1000  yon   +472 rota   +474 hata   -2  rota   632 mm
  +17331 ms SOL      D/C/E/F  88  84  90  87  komut    0/1000  yon   +475 rota   +474 hata   +0  rota   632 mm
  +17341 ms SOL      D/C/E/F  94  85  86  82  komut    0/1000  yon   +477 rota   +474 hata   +3  rota   632 mm
  +17351 ms SOL      D/C/E/F  99  87  87  85  komut    0/1000  yon   +479 rota   +481 hata   -2  rota   628 mm
  +17361 ms SOL      D/C/E/F  90  82  87  86  komut    0/1000  yon   +482 rota   +488 hata   -6  rota   624 mm
  +17371 ms SOL      D/C/E/F 100  84  83  83  komut    0/1000  yon   +484 rota   +488 hata   -4  rota   624 mm
  +17381 ms SOL      D/C/E/F  96  83  87  87  komut    0/1000  yon   +487 rota   +488 hata   -1  rota   624 mm
  +17392 ms SOL      D/C/E/F  96  83  84  83  komut    0/1000  yon   +490 rota   +488 hata   +2  rota   624 mm
  +17402 ms SOL      D/C/E/F 100  85  82  82  komut    0/1000  yon   +492 rota   +492 hata   +0  rota   622 mm
  +17413 ms SOL      D/C/E/F  92  82  82  87  komut    0/1000  yon   +495 rota   +499 hata   -4  rota   618 mm
  +17423 ms SOL      D/C/E/F  97  83  85  84  komut    0/1000  yon   +497 rota   +501 hata   -4  rota   616 mm
  +17434 ms SOL      D/C/E/F  96  84  84  84  komut    0/1000  yon   +500 rota   +503 hata   -2  rota   616 mm
  +17446 ms SOL      D/C/E/F  50  82  84  84  komut    0/1000  yon   +503 rota   +502 hata   +1  rota   616 mm
  +17457 ms SOL      D/C/E/F  12  81  85  84  komut    0/1000  yon   +507 rota   +502 hata   +5  rota   616 mm
  +17467 ms SOL      D/C/E/F   0  84  83  83  komut    0/1000  yon   +510 rota   +508 hata   +2  rota   613 mm
  +17477 ms SOL      D/C/E/F   5  84  84  83  komut    0/1000  yon   +513 rota   +515 hata   -2  rota   609 mm
  +17488 ms SOL      D/C/E/F  44  82  83  81  komut    0/1000  yon   +516 rota   +516 hata   -0  rota   608 mm
  +17500 ms SOL      D/C/E/F  92  79  83  85  komut    0/1000  yon   +520 rota   +517 hata   +3  rota   608 mm
  +17508 ms SOL      D/C/E/F  93  47  83  84  komut    0/1000  yon   +522 rota   +521 hata   +1  rota   604 mm
  +17518 ms SOL_BIT  D/C/E/F  93   9  80  82  komut 1000/ 150  yon   +525 rota   +527 hata   -2  rota   601 mm
  +17528 ms T        D/C/E/F  88   0  81  79  komut 1000/ 150  yon   +528 rota   +529 hata   -0  rota   600 mm
  +17551 ms T        D/C/E/F  93   3  81  78  komut 1000/ 150  yon   +530 rota   +529 hata   +1  rota   600 mm
  +17561 ms T        D/C/E/F  90  74  81  84  komut 1000/ 150  yon   +536 rota   +537 hata   -2  rota   592 mm
  +17571 ms T        D/C/E/F  92  84  66  85  komut 1000/ 606  yon   +537 rota   +538 hata   -1  rota   592 mm
  +17581 ms T        D/C/E/F  95  87  44  81  komut 1000/ 545  yon   +538 rota   +537 hata   +0  rota   592 mm
  +17594 ms T        D/C/E/F  89  91  31  90  komut 1000/ 630  yon   +538 rota   +537 hata   +1  rota   592 mm
  +17606 ms T        D/C/E/F  96  90  27  81  komut 1000/ 689  yon   +538 rota   +537 hata   +1  rota   592 mm
  +17617 ms T        D/C/E/F  90  88  30  89  komut 1000/ 773  yon   +538 rota   +537 hata   +0  rota   592 mm
  +17629 ms T        D/C/E/F  96  89  40  81  komut 1000/ 827  yon   +537 rota   +537 hata   -0  rota   592 mm
  +17639 ms T        D/C/E/F  86  88  53  87  komut  976/ 983  yon   +536 rota   +537 hata   -1  rota   592 mm
  +17651 ms T        D/C/E/F  91  86  72  82  komut  869/1000  yon   +535 rota   +537 hata   -2  rota   592 mm
  +17661 ms T        D/C/E/F  93  80  86  85  komut  790/1000  yon   +535 rota   +537 hata   -3  rota   592 mm
  +17671 ms T        D/C/E/F  94  56  91  86  komut  690/1000  yon   +534 rota   +537 hata   -3  rota   592 mm
  +17683 ms T        D/C/E/F  97   4  93  84  komut  494/1000  yon   +533 rota   +537 hata   -4  rota   592 mm
  +17694 ms T        D/C/E/F  97   0  91  80  komut  572/1000  yon   +533 rota   +537 hata   -4  rota   592 mm
  +17704 ms T        D/C/E/F  95   3  93  85  komut  607/1000  yon   +533 rota   +537 hata   -4  rota   592 mm
  +17714 ms T        D/C/E/F  94  15  93  81  komut  714/1000  yon   +533 rota   +537 hata   -4  rota   592 mm
  +17725 ms T        D/C/E/F  89  35  93  84  komut  818/1000  yon   +534 rota   +537 hata   -3  rota   592 mm
  +17736 ms T        D/C/E/F  62  57  92  80  komut  920/1000  yon   +534 rota   +537 hata   -3  rota   592 mm
  +17741 ms SOL_BAS  D/C/E/F  32  79  91  80  komut -1000/1000  yon   +535 rota   +537 hata   -2  rota   592 mm
  +17751 ms SOL      D/C/E/F   6  85  92  81  komut -1000/1000  yon   +535 rota   +537 hata   -2  rota   592 mm
  +17761 ms SOL      D/C/E/F   0  85  90  80  komut -1000/1000  yon   +536 rota   +538 hata   -2  rota   590 mm
  +17773 ms SOL      D/C/E/F   0  86  91  85  komut -1000/1000  yon   +537 rota   +541 hata   -4  rota   582 mm
  +17785 ms SOL      D/C/E/F  14  84  89  83  komut    0/1000  yon   +539 rota   +542 hata   -4  rota   579 mm
  +17795 ms SOL      D/C/E/F  32  84  85  86  komut    0/1000  yon   +541 rota   +543 hata   -3  rota   575 mm
  +17805 ms SOL      D/C/E/F  51  84  87  85  komut    0/1000  yon   +542 rota   +543 hata   -1  rota   571 mm
  +17815 ms SOL      D/C/E/F  66  84  87  86  komut    0/1000  yon   +544 rota   +544 hata   +1  rota   567 mm
  +17825 ms SOL      D/C/E/F  74  84  82  87  komut    0/1000  yon   +547 rota   +544 hata   +3  rota   563 mm
  +17835 ms SOL      D/C/E/F  81  81  80  83  komut    0/1000  yon   +549 rota   +543 hata   +6  rota   558 mm
  +17847 ms SOL      D/C/E/F  74  85  81  86  komut    0/1000  yon   +552 rota   +544 hata   +8  rota   554 mm
  +17857 ms SOL      D/C/E/F  69  80  82  81  komut    0/1000  yon   +554 rota   +543 hata  +11  rota   549 mm
  +17867 ms SOL      D/C/E/F  60  81  83  84  komut    0/1000  yon   +557 rota   +544 hata  +13  rota   546 mm
  +17877 ms SOL      D/C/E/F  49  79  84  83  komut    0/1000  yon   +560 rota   +544 hata  +16  rota   542 mm
  +17887 ms SOL      D/C/E/F  41  80  82  80  komut    0/1000  yon   +562 rota   +544 hata  +18  rota   537 mm
  +17897 ms SOL      D/C/E/F  29  78  83  86  komut    0/1000  yon   +565 rota   +544 hata  +21  rota   533 mm
  +17907 ms SOL      D/C/E/F  24  77  79  74  komut    0/1000  yon   +567 rota   +544 hata  +23  rota   530 mm
  +17917 ms SOL      D/C/E/F   9  79  80  84  komut    0/1000  yon   +570 rota   +543 hata  +27  rota   525 mm
  +17927 ms SOL      D/C/E/F   1  77  80  79  komut    0/1000  yon   +573 rota   +544 hata  +29  rota   522 mm
  +17937 ms SOL      D/C/E/F   0  73  79  79  komut    0/1000  yon   +575 rota   +546 hata  +29  rota   522 mm
  +17948 ms SOL      D/C/E/F   0  66  80  82  komut    0/1000  yon   +578 rota   +550 hata  +28  rota   523 mm
  +17959 ms SOL      D/C/E/F  10  58  81  80  komut    0/1000  yon   +581  (ROTADAN KOPUK)
  +17969 ms SOL      D/C/E/F  33  44  80  81  komut    0/1000  yon   +584  (ROTADAN KOPUK)
  +17979 ms SOL      D/C/E/F  63  31  81  79  komut    0/1000  yon   +587  (ROTADAN KOPUK)
  +17981 ms SOL      D/C/E/F  63  31  81  79  komut    0/1000  yon   +587  (ROTADAN KOPUK)
  +17991 ms SOL_BIT  D/C/E/F  83  15  79  75  komut 1000/ 150  yon   +591  (ROTADAN KOPUK)
  +18003 ms T        D/C/E/F  87   0  78  78  komut 1000/ 150  yon   +594  (ROTADAN KOPUK)
  +18013 ms T        D/C/E/F  91   0  82  80  komut 1000/ 150  yon   +597  (ROTADAN KOPUK)
  +18023 ms T        D/C/E/F  94   2  86  80  komut 1000/ 150  yon   +599  (ROTADAN KOPUK)
  +18033 ms T        D/C/E/F  95  11  85  82  komut 1000/ 150  yon   +601  (ROTADAN KOPUK)
  +18044 ms T        D/C/E/F  93  14  86  83  komut  693/ 986  yon   +602  (ROTADAN KOPUK)
  +18055 ms T        D/C/E/F  95  14  86  81  komut  699/1000  yon   +604  (ROTADAN KOPUK)
  +18066 ms T        D/C/E/F  92  10  89  84  komut  670/1000  yon   +604  (ROTADAN KOPUK)
  +18076 ms T        D/C/E/F  96   5  90  85  komut  627/1000  yon   +605  (ROTADAN KOPUK)
  +18088 ms T        D/C/E/F  90   1  91  85  komut  608/1000  yon   +605  (ROTADAN KOPUK)
  +18099 ms T        D/C/E/F  93   0  91  84  komut  584/1000  yon   +605  (ROTADAN KOPUK)
  +18109 ms T        D/C/E/F  94   0  92  84  komut  640/1000  yon   +605  (ROTADAN KOPUK)
  +18119 ms T        D/C/E/F  93   0  90  81  komut  709/1000  yon   +606  (ROTADAN KOPUK)
  +18131 ms T        D/C/E/F  96   9  92  85  komut  738/1000  yon   +607  (ROTADAN KOPUK)
  +18144 ms T        D/C/E/F  97  16  91  81  komut  819/1000  yon   +608  (ROTADAN KOPUK)
  +18156 ms T        D/C/E/F  94  21  91  81  komut  839/1000  yon   +609  (ROTADAN KOPUK)
  +18167 ms T        D/C/E/F  96  28  91  83  komut  832/1000  yon   +610  (ROTADAN KOPUK)
  +18177 ms T        D/C/E/F  93  34  90  82  komut  867/1000  yon   +610  (ROTADAN KOPUK)
  +18188 ms T        D/C/E/F  94  43  92  81  komut  901/1000  yon   +611  (ROTADAN KOPUK)
  +18200 ms T        D/C/E/F  92  52  91  84  komut  916/1000  yon   +612  (ROTADAN KOPUK)
  +18212 ms T        D/C/E/F  93  69  93  86  komut  979/ 980  yon   +613  (ROTADAN KOPUK)
  +18223 ms T        D/C/E/F  89  76  91  84  komut  996/ 963  yon   +613  (ROTADAN KOPUK)
  +18235 ms T        D/C/E/F  91  83  89  87  komut 1000/ 930  yon   +614  (ROTADAN KOPUK)
  +18247 ms T        D/C/E/F  87  83  89  86  komut 1000/ 947  yon   +614  (ROTADAN KOPUK)
  +18260 ms T        D/C/E/F  84  83  89  86  komut  999/ 960  yon   +615  (ROTADAN KOPUK)
  +18270 ms T        D/C/E/F  69  81  89  85  komut  915/1000  yon   +615  (ROTADAN KOPUK)
  +18280 ms T        D/C/E/F  51  81  87  86  komut  886/1000  yon   +615  (ROTADAN KOPUK)
  +18285 ms SOL_BAS  D/C/E/F  33  81  87  86  komut -1000/1000  yon   +615  (ROTADAN KOPUK)
  +18295 ms SOL      D/C/E/F  15  80  84  83  komut -1000/1000  yon   +615  (ROTADAN KOPUK)
  +18305 ms SOL      D/C/E/F   2  79  82  82  komut -1000/1000  yon   +615  (ROTADAN KOPUK)
  +18315 ms SOL      D/C/E/F   0  77  83  81  komut -1000/1000  yon   +615  (ROTADAN KOPUK)
  +18325 ms SOL      D/C/E/F   0  78  81  82  komut -1000/1000  yon   +616 rota   +643 hata  -28  rota   641 mm
  +18335 ms SOL      D/C/E/F   0  80  81  85  komut    0/1000  yon   +616 rota   +640 hata  -24  rota   645 mm
  +18345 ms SOL      D/C/E/F   0  85  82  83  komut    0/1000  yon   +617 rota   +638 hata  -21  rota   648 mm
  +18355 ms SOL      D/C/E/F   0  83  85  86  komut    0/1000  yon   +618 rota   +636 hata  -18  rota   652 mm
  +18365 ms SOL      D/C/E/F   0  84  81  83  komut    0/1000  yon   +619 rota   +634 hata  -15  rota   657 mm
  +18375 ms SOL      D/C/E/F   0  84  83  83  komut    0/1000  yon   +621 rota   +634 hata  -13  rota   660 mm
  +18387 ms SOL      D/C/E/F   0  85  83  85  komut    0/1000  yon   +622 rota   +632 hata  -10  rota   667 mm
  +18398 ms SOL      D/C/E/F  12  82  82  82  komut    0/1000  yon   +624 rota   +633 hata   -8  rota   670 mm
  +18408 ms SOL      D/C/E/F  34  86  82  83  komut    0/1000  yon   +626 rota   +631 hata   -5  rota   676 mm
  +18418 ms SOL      D/C/E/F  65  87  84  85  komut    0/1000  yon   +628 rota   +632 hata   -4  rota   678 mm
  +18429 ms SOL      D/C/E/F  89  86  82  84  komut    0/1000  yon   +631 rota   +632 hata   -1  rota   683 mm
  +18440 ms SOL      D/C/E/F 100  88  84  85  komut    0/1000  yon   +633 rota   +632 hata   +0  rota   686 mm
  +18460 ms SOL      D/C/E/F 100  88  84  86  komut    0/1000  yon   +634 rota   +632 hata   +1  rota   688 mm
  +18468 ms SOL      D/C/E/F  99  31  86  86  komut    0/1000  yon   +639 rota   +633 hata   +6  rota   698 mm
  +18480 ms SOL_BIT  D/C/E/F  93   1  83  82  komut 1000/ 150  yon   +643 rota   +633 hata  +10  rota   704 mm
  +18491 ms T        D/C/E/F  97   0  85  78  komut 1000/ 150  yon   +645 rota   +633 hata  +12  rota   708 mm
  +18501 ms T        D/C/E/F  91  26  82  84  komut 1000/ 150  yon   +647 rota   +633 hata  +14  rota   713 mm
  +18514 ms T        D/C/E/F  97  87  82  81  komut 1000/ 150  yon   +650 rota   +634 hata  +16  rota   717 mm
  +18526 ms T        D/C/E/F  92  89  25  84  komut 1000/ 434  yon   +652 rota   +634 hata  +18  rota   723 mm
  +18537 ms T        D/C/E/F  91  89   4  84  komut 1000/ 386  yon   +652 rota   +634 hata  +19  rota   727 mm
  +18549 ms T        D/C/E/F  91  88   0  83  komut 1000/ 544  yon   +652 rota   +634 hata  +19  rota   731 mm
  +18560 ms T        D/C/E/F  91  87   0  83  komut 1000/ 682  yon   +652 rota   +634 hata  +18  rota   738 mm
  +18571 ms T        D/C/E/F  88  89   0  86  komut 1000/ 687  yon   +651 rota   +633 hata  +18  rota   743 mm
  +18584 ms T        D/C/E/F  86  87   0  90  komut 1000/ 730  yon   +651 rota   +634 hata  +17  rota   748 mm
  +18594 ms T        D/C/E/F  90  86   0  81  komut 1000/ 716  yon   +650 rota   +634 hata  +16  rota   753 mm
  +18604 ms T        D/C/E/F  86  87   0  92  komut 1000/ 741  yon   +649 rota   +633 hata  +15  rota   758 mm
  +18615 ms T        D/C/E/F  91  89   0  82  komut 1000/ 704  yon   +648 rota   +633 hata  +14  rota   764 mm
  +18626 ms T        D/C/E/F  89  86   0  82  komut 1000/ 735  yon   +647 rota   +634 hata  +13  rota   773 mm
  +18636 ms T        D/C/E/F  89  87   1  85  komut 1000/ 733  yon   +646 rota   +634 hata  +12  rota   779 mm
  +18647 ms T        D/C/E/F  89  88   5  84  komut 1000/ 741  yon   +645 rota   +634 hata  +11  rota   784 mm
  +18659 ms T        D/C/E/F  92  87  11  84  komut 1000/ 781  yon   +644 rota   +633 hata  +11  rota   789 mm
  +18669 ms T        D/C/E/F  91  88  22  85  komut 1000/ 815  yon   +643 rota   +633 hata  +10  rota   796 mm
  +18681 ms T        D/C/E/F  91  87  28  83  komut 1000/ 836  yon   +642 rota   +634 hata   +9  rota   805 mm
  +18693 ms T        D/C/E/F  92  86  33  85  komut 1000/ 867  yon   +641 rota   +633 hata   +8  rota   812 mm
  +18704 ms T        D/C/E/F  93  86  39  84  komut 1000/ 888  yon   +641 rota   +633 hata   +7  rota   818 mm
  +18714 ms T        D/C/E/F  93  86  48  82  komut 1000/ 920  yon   +640 rota   +633 hata   +7  rota   824 mm
  +18725 ms T        D/C/E/F  94  85  56  84  komut 1000/ 953  yon   +639 rota   +633 hata   +6  rota   834 mm
  +18736 ms T        D/C/E/F  95  84  67  83  komut  966/ 993  yon   +639 rota   +633 hata   +5  rota   843 mm
  +18748 ms T        D/C/E/F  94  82  71  84  komut  962/ 997  yon   +638 rota   +633 hata   +5  rota   850 mm
  +18758 ms T        D/C/E/F  95  82  73  85  komut  959/1000  yon   +638 rota   +633 hata   +5  rota   858 mm
  +18771 ms T        D/C/E/F  96  82  75  85  komut  983/ 976  yon   +638 rota   +632 hata   +5  rota   870 mm
  +18781 ms T        D/C/E/F  96  83  74  85  komut 1000/ 955  yon   +637 rota   +632 hata   +6  rota   878 mm
  +18791 ms T        D/C/E/F  96  83  74  85  komut 1000/ 958  yon   +637 rota   +631 hata   +6  rota   885 mm
  +18803 ms T        D/C/E/F  95  83  74  85  komut 1000/ 957  yon   +637 rota   +631 hata   +6  rota   893 mm
  +18813 ms T        D/C/E/F  96  82  73  85  komut 1000/ 954  yon   +637 rota   +631 hata   +6  rota   900 mm
  +18825 ms T        D/C/E/F  96  82  71  84  komut 1000/ 941  yon   +637 rota   +631 hata   +6  rota   907 mm
  +18835 ms T        D/C/E/F  95  80  73  86  komut  984/ 975  yon   +637 rota   +632 hata   +5  rota   916 mm
  +18848 ms T        D/C/E/F  95  79  72  84  komut  994/ 965  yon   +637 rota   +632 hata   +4  rota   925 mm
  +18860 ms T        D/C/E/F  95  78  75  84  komut  955/1000  yon   +637 rota   +633 hata   +4  rota   935 mm
  +18872 ms T        D/C/E/F  93  76  79  84  komut  973/ 986  yon   +637 rota   +633 hata   +3  rota   944 mm
  +18884 ms SOL_BAS  D/C/E/F  26  75  77  84  komut -1000/1000  yon   +636 rota   +633 hata   +3  rota   951 mm
  +18894 ms SOL      D/C/E/F   0  49  76  84  komut -1000/1000  yon   +636 rota   +633 hata   +3  rota   959 mm
  +18904 ms SOL      D/C/E/F  21   2  76  83  komut -1000/1000  yon   +637 rota   +634 hata   +3  rota   968 mm
  +18914 ms SOL      D/C/E/F  78   0  74  82  komut -1000/1000  yon   +637 rota   +635 hata   +2  rota   973 mm
  +18924 ms SOL      D/C/E/F  87  42  76  80  komut -1000/1000  yon   +637 rota   +636 hata   +1  rota   976 mm
  +18934 ms SOL      D/C/E/F  88  78  80  84  komut    0/1000  yon   +638 rota   +636 hata   +2  rota   976 mm
  +18944 ms SOL      D/C/E/F  88  56  82  82  komut    0/1000  yon   +639 rota   +638 hata   +1  rota   980 mm
  +18954 ms SOL      D/C/E/F  88  57  82  83  komut    0/1000  yon   +640 rota   +640 hata   -1  rota   984 mm
  +18964 ms SOL      D/C/E/F  93  58  84  84  komut    0/1000  yon   +641 rota   +640 hata   +1  rota   984 mm
  +18974 ms SOL      D/C/E/F  89  69  85  86  komut    0/1000  yon   +643 rota   +640 hata   +2  rota   984 mm
  +18985 ms SOL      D/C/E/F  90  85  88  85  komut    0/1000  yon   +644 rota   +644 hata   -0  rota   988 mm
  +18995 ms SOL      D/C/E/F  98  92  92  87  komut    0/1000  yon   +646 rota   +649 hata   -3  rota   992 mm
  +19005 ms SOL      D/C/E/F  92  92  92  84  komut    0/1000  yon   +648 rota   +649 hata   -1  rota   992 mm
  +19016 ms SOL      D/C/E/F  93  94  91  82  komut    0/1000  yon   +651 rota   +649 hata   +2  rota   992 mm
  +19026 ms SOL      D/C/E/F  89  95  94  87  komut    0/1000  yon   +653 rota   +649 hata   +4  rota   992 mm
  +19036 ms SOL      D/C/E/F  85  92  94  84  komut    0/1000  yon   +655 rota   +654 hata   +1  rota   995 mm
  +19046 ms SOL      D/C/E/F  96  95  94  83  komut    0/1000  yon   +657 rota   +659 hata   -1  rota   998 mm
  +19056 ms SOL      D/C/E/F  91  95  96  88  komut    0/1000  yon   +659 rota   +661 hata   -1  rota  1000 mm
  +19066 ms SOL      D/C/E/F  97  93  94  83  komut    0/1000  yon   +662 rota   +661 hata   +1  rota  1000 mm
  +19078 ms SOL      D/C/E/F  96  96  96  85  komut    0/1000  yon   +665 rota   +665 hata   -0  rota  1002 mm
  +19088 ms SOL      D/C/E/F  98  96  95  84  komut    0/1000  yon   +667 rota   +671 hata   -3  rota  1005 mm
  +19098 ms SOL      D/C/E/F  98  96  96  90  komut    0/1000  yon   +670 rota   +675 hata   -5  rota  1008 mm
  +19108 ms SOL      D/C/E/F  90  94  94  84  komut    0/1000  yon   +672 rota   +675 hata   -3  rota  1008 mm
  +19119 ms SOL      D/C/E/F 100  97  95  88  komut    0/1000  yon   +675 rota   +676 hata   -0  rota  1008 mm
  +19129 ms SOL      D/C/E/F  95  94  93  85  komut    0/1000  yon   +678 rota   +675 hata   +3  rota  1008 mm
  +19139 ms SOL      D/C/E/F  95  92  94  86  komut    0/1000  yon   +681 rota   +678 hata   +3  rota  1009 mm
  +19149 ms SOL      D/C/E/F  95  94  93  85  komut    0/1000  yon   +684 rota   +686 hata   -2  rota  1014 mm
  +19159 ms SOL      D/C/E/F  97  90  93  84  komut    0/1000  yon   +687 rota   +690 hata   -4  rota  1016 mm
  +19169 ms SOL      D/C/E/F  97  90  92  83  komut    0/1000  yon   +690 rota   +690 hata   -1  rota  1016 mm
  +19179 ms SOL      D/C/E/F  96  87  91  84  komut    0/1000  yon   +692 rota   +692 hata   +1  rota  1017 mm
  +19190 ms SOL      D/C/E/F  85  85  90  84  komut    0/1000  yon   +696 rota   +699 hata   -3  rota  1021 mm
  +19200 ms SOL      D/C/E/F  36  84  89  85  komut    0/1000  yon   +699 rota   +704 hata   -5  rota  1024 mm
  +19211 ms SOL      D/C/E/F   0  82  90  85  komut    0/1000  yon   +702 rota   +703 hata   -1  rota  1024 mm
  +19221 ms SOL      D/C/E/F   3  83  87  85  komut    0/1000  yon   +705 rota   +707 hata   -2  rota  1026 mm
  +19231 ms SOL      D/C/E/F  51  82  86  85  komut    0/1000  yon   +708 rota   +712 hata   -4  rota  1031 mm
  +19241 ms SOL      D/C/E/F  93  79  85  86  komut    0/1000  yon   +711 rota   +715 hata   -4  rota  1035 mm
  +19248 ms SOL      D/C/E/F  93  57  84  85  komut    0/1000  yon   +713 rota   +717 hata   -4  rota  1036 mm
  +19260 ms SOL_BIT  D/C/E/F  94   9  84  85  komut 1000/ 150  yon   +717 rota   +720 hata   -3  rota  1040 mm
  +19270 ms T        D/C/E/F  91   0  83  82  komut 1000/ 150  yon   +720 rota   +721 hata   -2  rota  1044 mm
  +19280 ms T        D/C/E/F  91  18  81  80  komut 1000/ 150  yon   +723 rota   +723 hata   -0  rota  1049 mm
  +19291 ms T        D/C/E/F  89  61  80  82  komut 1000/ 150  yon   +726 rota   +724 hata   +2  rota  1054 mm
  +19303 ms T        D/C/E/F  88  76  54  83  komut 1000/ 481  yon   +728 rota   +725 hata   +3  rota  1058 mm
  +19313 ms T        D/C/E/F  89  76  25  83  komut 1000/ 487  yon   +729 rota   +725 hata   +4  rota  1062 mm
  +19323 ms T        D/C/E/F  89  79   8  83  komut 1000/ 567  yon   +730 rota   +725 hata   +5  rota  1066 mm
  +19333 ms T        D/C/E/F  88  78   1  89  komut 1000/ 650  yon   +730 rota   +725 hata   +5  rota  1073 mm
  +19344 ms T        D/C/E/F  94  80   0  85  komut 1000/ 673  yon   +730 rota   +725 hata   +5  rota  1078 mm
  +19372 ms T        D/C/E/F  89  82   5  86  komut 1000/ 766  yon   +728 rota   +724 hata   +4  rota  1091 mm
  +19385 ms T        D/C/E/F  87  85  14  91  komut 1000/ 807  yon   +727 rota   +724 hata   +3  rota  1098 mm
  +19396 ms T        D/C/E/F  89  85  24  82  komut 1000/ 864  yon   +726 rota   +724 hata   +3  rota  1106 mm
  +19407 ms T        D/C/E/F  93  86  57  81  komut  944/1000  yon   +725 rota   +724 hata   +2  rota  1112 mm
  +19419 ms T        D/C/E/F  91  86  71  86  komut  910/1000  yon   +724 rota   +723 hata   +1  rota  1119 mm
  +19430 ms T        D/C/E/F  95  86  80  80  komut  948/1000  yon   +724 rota   +723 hata   +0  rota  1127 mm
  +19442 ms T        D/C/E/F  95  85  82  85  komut  919/1000  yon   +723 rota   +723 hata   -0  rota  1133 mm
  +19455 ms T        D/C/E/F  95  76  85  85  komut  917/1000  yon   +723 rota   +723 hata   -0  rota  1141 mm
  +19466 ms T        D/C/E/F  93  73  87  85  komut  885/1000  yon   +723 rota   +723 hata   -1  rota  1150 mm
  +19477 ms T        D/C/E/F  96  70  88  85  komut  892/1000  yon   +723 rota   +723 hata   -1  rota  1157 mm
  +19488 ms T        D/C/E/F  95  68  90  86  komut  890/1000  yon   +723 rota   +723 hata   -1  rota  1166 mm
  +19499 ms T        D/C/E/F  96  68  91  86  komut  895/1000  yon   +723 rota   +723 hata   -1  rota  1173 mm
  +19509 ms T        D/C/E/F  96  66  92  87  komut  879/1000  yon   +723 rota   +723 hata   -0  rota  1180 mm
  +19521 ms T        D/C/E/F  95  65  92  86  komut  880/1000  yon   +723 rota   +723 hata   -0  rota  1189 mm
  +19531 ms T        D/C/E/F  94  65  91  85  komut  903/1000  yon   +723 rota   +723 hata   +0  rota  1197 mm
  +19542 ms T        D/C/E/F  94  64  89  84  komut  908/1000  yon   +724 rota   +723 hata   +0  rota  1205 mm
  +19553 ms T        D/C/E/F  93  66  90  84  komut  920/1000  yon   +724 rota   +723 hata   +1  rota  1214 mm
  +19564 ms T        D/C/E/F  94  66  91  85  komut  918/1000  yon   +724 rota   +723 hata   +1  rota  1222 mm
  +19575 ms T        D/C/E/F  93  70  91  84  komut  946/1000  yon   +724 rota   +723 hata   +1  rota  1231 mm
  +19588 ms T        D/C/E/F  94  71  92  86  komut  928/1000  yon   +725 rota   +723 hata   +2  rota  1238 mm
  +19599 ms T        D/C/E/F  94  69  91  86  komut  918/1000  yon   +725 rota   +723 hata   +2  rota  1248 mm
  +19611 ms T        D/C/E/F  94  77  89  83  komut  986/ 973  yon   +725 rota   +725 hata   +1  rota  1256 mm
  +19621 ms T        D/C/E/F  94  79  90  86  komut  980/ 979  yon   +726 rota   +725 hata   +1  rota  1256 mm
  +19631 ms T        D/C/E/F  92  80  88  82  komut  985/ 974  yon   +726 rota   +725 hata   +2  rota  1256 mm
  +19641 ms T        D/C/E/F  87  79  84  83  komut 1000/ 928  yon   +726 rota   +725 hata   +2  rota  1256 mm
  +19653 ms T        D/C/E/F  87  82  83  84  komut 1000/ 952  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19663 ms T        D/C/E/F  87  82  80  85  komut  997/ 962  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19673 ms T        D/C/E/F  91  81  78  78  komut 1000/ 944  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19684 ms T        D/C/E/F  89  81  77  51  komut 1000/ 893  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19688 ms SAG_BAS  D/C/E/F  89  82  38   2  komut 1000/-1000  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19699 ms SAG      D/C/E/F  93  79   1   8  komut 1000/-1000  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19709 ms SAG      D/C/E/F  88  78  21  65  komut 1000/-1000  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19719 ms SAG      D/C/E/F  88  80  74  83  komut 1000/-1000  yon   +727 rota   +725 hata   +2  rota  1256 mm
  +19729 ms SAG      D/C/E/F  88  79  82  83  komut 1000/-1000  yon   +726 rota   +725 hata   +2  rota  1256 mm
  +19739 ms SAG      D/C/E/F  90  79  81  83  komut 1000/   0  yon   +726 rota   +725 hata   +1  rota  1256 mm
  +19749 ms SAG      D/C/E/F  88  78  82  86  komut 1000/   0  yon   +725 rota   +725 hata   +0  rota  1256 mm
  +19759 ms SAG      D/C/E/F  95  82  81  84  komut 1000/   0  yon   +724 rota   +725 hata   -0  rota  1256 mm
  +19769 ms SAG      D/C/E/F  95  85  84  88  komut 1000/   0  yon   +723 rota   +724 hata   -1  rota  1256 mm
  +19779 ms SAG      D/C/E/F  94  85  87  93  komut 1000/   0  yon   +722 rota   +725 hata   -3  rota  1256 mm
  +19790 ms SAG      D/C/E/F  99  87  88  89  komut 1000/   0  yon   +720 rota   +725 hata   -4  rota  1256 mm
  +19800 ms SAG      D/C/E/F  91  83  87  88  komut 1000/   0  yon   +718 rota   +724 hata   -6  rota  1256 mm
  +19810 ms SAG      D/C/E/F  96  85  86  85  komut 1000/   0  yon   +717 rota   +725 hata   -8  rota  1256 mm
  +19820 ms SAG      D/C/E/F  98  83  85  85  komut 1000/   0  yon   +715 rota   +724 hata  -10  rota  1256 mm
  +19830 ms SAG      D/C/E/F  90  83  89  92  komut 1000/   0  yon   +712 rota   +725 hata  -12  rota  1256 mm
  +19841 ms SAG      D/C/E/F  98  88  86  84  komut 1000/   0  yon   +710 rota   +724 hata  -14  rota  1256 mm
  +19852 ms SAG      D/C/E/F  92  87  87  92  komut 1000/   0  yon   +707 rota   +725 hata  -18  rota  1256 mm
  +19864 ms SAG      D/C/E/F  96  88  86  84  komut 1000/   0  yon   +705 rota   +724 hata  -19  rota  1256 mm
  +19874 ms SAG      D/C/E/F  90  90  86  86  komut 1000/   0  yon   +702 rota   +726 hata  -24  rota  1258 mm
  +19885 ms SAG      D/C/E/F  97  90  90  92  komut 1000/   0  yon   +700 rota   +728 hata  -28  rota  1262 mm
  +19896 ms SAG      D/C/E/F  93  90  87  82  komut 1000/   0  yon   +697 rota   +727 hata  -30  rota  1276 mm
  +19908 ms SAG      D/C/E/F  94  91  89  86  komut 1000/   0  yon   +694  (ROTADAN KOPUK)
  +19919 ms SAG      D/C/E/F  94  90  91  90  komut 1000/   0  yon   +691  (ROTADAN KOPUK)
  +19929 ms SAG      D/C/E/F  89  91  92  91  komut 1000/   0  yon   +688  (ROTADAN KOPUK)
  +19939 ms SAG      D/C/E/F  92  92  91  87  komut 1000/   0  yon   +685  (ROTADAN KOPUK)
  +19950 ms SAG      D/C/E/F  90  91  93  91  komut 1000/   0  yon   +682  (ROTADAN KOPUK)
  +19960 ms SAG      D/C/E/F  91  91  93  85  komut 1000/   0  yon   +679  (ROTADAN KOPUK)
  +19970 ms SAG      D/C/E/F  89  91  95  89  komut 1000/   0  yon   +676  (ROTADAN KOPUK)
  +19980 ms SAG      D/C/E/F  90  91  96  85  komut 1000/   0  yon   +673  (ROTADAN KOPUK)
  +19991 ms SAG      D/C/E/F  89  92  97  87  komut 1000/   0  yon   +670  (ROTADAN KOPUK)
  +20001 ms SAG      D/C/E/F  92  91  97  86  komut 1000/   0  yon   +666  (ROTADAN KOPUK)
  +20011 ms SAG      D/C/E/F  91  91  95  88  komut 1000/   0  yon   +664  (ROTADAN KOPUK)
  +20021 ms SAG      D/C/E/F  91  91  95  87  komut 1000/   0  yon   +660  (ROTADAN KOPUK)
  +20031 ms SAG      D/C/E/F  90  92  94  41  komut 1000/   0  yon   +658  (ROTADAN KOPUK)
  +20041 ms SAG      D/C/E/F  89  92  95   2  komut 1000/   0  yon   +654  (ROTADAN KOPUK)
  +20051 ms SAG      D/C/E/F  89  94  95   7  komut 1000/   0  yon   +651  (ROTADAN KOPUK)
  +20062 ms SAG      D/C/E/F  89  93  96  53  komut 1000/   0  yon   +648  (ROTADAN KOPUK)
  +20072 ms SAG      D/C/E/F  90  92  95  86  komut 1000/   0  yon   +645  (ROTADAN KOPUK)
  +20082 ms SAG      D/C/E/F  89  92  96  85  komut 1000/   0  yon   +642 rota   +640 hata   +3  rota  2155 mm
  +20092 ms SAG      D/C/E/F  89  89  67  86  komut 1000/   0  yon   +639 rota   +638 hata   +0  rota  2159 mm
  +20100 ms SAG      D/C/E/F  89  89  16  86  komut 1000/   0  yon   +637 rota   +637 hata   -1  rota  2161 mm
  +20110 ms SAG_BIT  D/C/E/F  89  85   1  83  komut  150/1000  yon   +633 rota   +637 hata   -3  rota  2165 mm
  +20122 ms T        D/C/E/F  88  82  40  84  komut  150/1000  yon   +630 rota   +636 hata   -6  rota  2170 mm
  +20132 ms T        D/C/E/F  87  71  84  81  komut  150/1000  yon   +627 rota   +635 hata   -8  rota  2174 mm
  +20142 ms T        D/C/E/F  90  26  87  85  komut  150/1000  yon   +624 rota   +634 hata  -10  rota  2178 mm
  +20152 ms T        D/C/E/F  90   0  87  84  komut  150/1000  yon   +623 rota   +634 hata  -11  rota  2181 mm
  +20162 ms T        D/C/E/F  94   7  86  82  komut  372/1000  yon   +622 rota   +634 hata  -12  rota  2185 mm
  +20173 ms T        D/C/E/F  94  28  88  87  komut  605/1000  yon   +621 rota   +633 hata  -13  rota  2190 mm
  +20186 ms T        D/C/E/F  93  47  85  84  komut  848/1000  yon   +621 rota   +633 hata  -12  rota  2196 mm
  +20196 ms T        D/C/E/F  97  59  84  84  komut  997/ 962  yon   +621 rota   +633 hata  -12  rota  2201 mm
  +20207 ms T        D/C/E/F  98  62  81  78  komut 1000/ 950  yon   +621 rota   +633 hata  -11  rota  2206 mm
  +20218 ms T        D/C/E/F  95  67  83  86  komut 1000/ 927  yon   +622 rota   +632 hata  -10  rota  2212 mm
  +20230 ms T        D/C/E/F  95  66  83  81  komut 1000/ 933  yon   +623 rota   +631 hata   -9  rota  2219 mm
  +20260 ms T        D/C/E/F  92  58  81  84  komut  957/1000  yon   +624 rota   +631 hata   -7  rota  2225 mm
  +20270 ms T        D/C/E/F  91  61  83  88  komut  902/1000  yon   +625 rota   +629 hata   -4  rota  2245 mm
  +20282 ms T        D/C/E/F  38  66  84  89  komut  827/1000  yon   +625 rota   +628 hata   -3  rota  2248 mm
  +20292 ms SOL_BAS  D/C/E/F   0  69  84  86  komut -1000/1000  yon   +625 rota   +628 hata   -3  rota  2248 mm
  +20305 ms SOL      D/C/E/F   3  43  82  85  komut -1000/1000  yon   +625 rota   +628 hata   -3  rota  2248 mm
  +20315 ms SOL      D/C/E/F  53   1  80  82  komut -1000/1000  yon   +626 rota   +628 hata   -2  rota  2248 mm
  +20322 ms SOL_BIT  D/C/E/F  89   1  40  46  komut  960/ 960  yon   +626 rota   +628 hata   -2  rota  2248 mm
  +20332 ms T        D/C/E/F  91   0   0   1  komut 1000/ 778  yon   +627 rota   +628 hata   -2  rota  2248 mm
  +20344 ms T        D/C/E/F  92  40   5   3  komut 1000/ 380  yon   +627 rota   +628 hata   -1  rota  2249 mm
  +20357 ms T        D/C/E/F  94  81  83  55  komut 1000/ 803  yon   +628 rota   +628 hata   +0  rota  2258 mm
  +20368 ms T        D/C/E/F  92  79  85  79  komut 1000/ 938  yon   +629 rota   +629 hata   +1  rota  2264 mm
  +20380 ms T        D/C/E/F  89  72  84  80  komut 1000/ 943  yon   +630 rota   +630 hata   -0  rota  2271 mm
  +20390 ms T        D/C/E/F  92  68  86  80  komut  975/ 984  yon   +631 rota   +632 hata   -1  rota  2277 mm
  +20400 ms T        D/C/E/F  92  65  74  81  komut 1000/ 937  yon   +631 rota   +634 hata   -3  rota  2284 mm
  +20411 ms T        D/C/E/F  92  67  60  85  komut 1000/ 911  yon   +631 rota   +636 hata   -4  rota  2291 mm
  +20423 ms T        D/C/E/F  92  69  59  85  komut 1000/ 917  yon   +631 rota   +637 hata   -6  rota  2298 mm
  +20435 ms T        D/C/E/F  94  72  65  83  komut 1000/ 956  yon   +631 rota   +638 hata   -7  rota  2306 mm
  +20446 ms T        D/C/E/F  93  76  83  85  komut  939/1000  yon   +631 rota   +638 hata   -7  rota  2315 mm
  +20458 ms T        D/C/E/F  94  83  94  86  komut  867/1000  yon   +631 rota   +637 hata   -6  rota  2322 mm
  +20469 ms T        D/C/E/F  96  90  95  85  komut  992/ 967  yon   +631 rota   +636 hata   -5  rota  2331 mm
  +20482 ms T        D/C/E/F  94  95  95  84  komut  979/ 980  yon   +631 rota   +635 hata   -4  rota  2340 mm
  +20493 ms T        D/C/E/F  95  94  94  84  komut  980/ 979  yon   +631 rota   +634 hata   -3  rota  2348 mm
  +20504 ms T        D/C/E/F  96  93  96  84  komut  989/ 970  yon   +631 rota   +633 hata   -3  rota  2355 mm
  +20514 ms T        D/C/E/F  96  93  95  84  komut  995/ 964  yon   +631 rota   +633 hata   -2  rota  2364 mm
  +20526 ms T        D/C/E/F  96  94  94  83  komut  984/ 975  yon   +631 rota   +633 hata   -2  rota  2373 mm
  +20537 ms T        D/C/E/F  96  94  94  84  komut  984/ 975  yon   +631 rota   +633 hata   -2  rota  2382 mm
  +20547 ms T        D/C/E/F  96  92  93  83  komut  983/ 976  yon   +631 rota   +633 hata   -2  rota  2390 mm
  +20558 ms T        D/C/E/F  94  90  95  85  komut  990/ 969  yon   +631 rota   +633 hata   -2  rota  2397 mm
  +20569 ms T        D/C/E/F  94  89  96  84  komut  933/1000  yon   +631 rota   +633 hata   -2  rota  2405 mm
  +20582 ms T        D/C/E/F  95  87  92  84  komut  997/ 962  yon   +631 rota   +633 hata   -2  rota  2417 mm
  +20593 ms T        D/C/E/F  93  86  93  87  komut  946/1000  yon   +631 rota   +633 hata   -2  rota  2424 mm
  +20605 ms T        D/C/E/F  92  84  92  83  komut  954/1000  yon   +631 rota   +633 hata   -2  rota  2433 mm
  +20616 ms T        D/C/E/F  93  84  89  83  komut 1000/ 957  yon   +631 rota   +633 hata   -2  rota  2440 mm
  +20628 ms T        D/C/E/F  91  83  86  82  komut  991/ 968  yon   +631 rota   +633 hata   -2  rota  2450 mm
  +20638 ms T        D/C/E/F  90  80  86  82  komut  958/1000  yon   +632 rota   +633 hata   -2  rota  2458 mm
  +20649 ms T        D/C/E/F  87  79  85  83  komut  964/ 995  yon   +632 rota   +633 hata   -1  rota  2467 mm
  +20661 ms T        D/C/E/F  88  80  84  83  komut  996/ 963  yon   +632 rota   +633 hata   -1  rota  2477 mm
  +20673 ms T        D/C/E/F  86  80  83  83  komut  987/ 972  yon   +632 rota   +633 hata   -1  rota  2484 mm
  +20686 ms T        D/C/E/F  84  82  81  84  komut  983/ 976  yon   +632 rota   +633 hata   -1  rota  2494 mm
  +20696 ms T        D/C/E/F  82  81  82  83  komut  975/ 984  yon   +632 rota   +633 hata   -1  rota  2502 mm
  +20707 ms T        D/C/E/F  80  80  83  83  komut  976/ 983  yon   +632 rota   +633 hata   -1  rota  2512 mm
  +20719 ms T        D/C/E/F  76  81  82  84  komut  967/ 992  yon   +632 rota   +633 hata   -1  rota  2520 mm
  +20731 ms T        D/C/E/F  63  81  82  84  komut  935/1000  yon   +632 rota   +631 hata   +1  rota  2533 mm
  +20743 ms T        D/C/E/F  59  81  82  84  komut  928/1000  yon   +632 rota   +629 hata   +3  rota  2540 mm
  +20755 ms T        D/C/E/F  56  81  82  83  komut  929/1000  yon   +632 rota   +627 hata   +5  rota  2551 mm
  +20767 ms T        D/C/E/F  53  83  83  83  komut  932/1000  yon   +632 rota   +626 hata   +6  rota  2560 mm
  +20778 ms T        D/C/E/F  48  86  81  83  komut  924/1000  yon   +632 rota   +625 hata   +7  rota  2567 mm
  +20790 ms SOL_BAS  D/C/E/F  33  85  83  83  komut -1000/1000  yon   +632 rota   +625 hata   +7  rota  2577 mm
  +20800 ms SOL      D/C/E/F   2  85  80  82  komut -1000/1000  yon   +633 rota   +626 hata   +7  rota  2587 mm
  +20810 ms SOL      D/C/E/F   2  86  82  80  komut -1000/1000  yon   +633 rota   +628 hata   +5  rota  2594 mm
  +20820 ms SOL      D/C/E/F  55  87  82  81  komut -1000/1000  yon   +633 rota   +631 hata   +2  rota  2600 mm
  +20830 ms SOL      D/C/E/F  92  87  84  83  komut -1000/1000  yon   +633 rota   +633 hata   +0  rota  2605 mm
  +20840 ms SOL      D/C/E/F  87  88  84  82  komut    0/1000  yon   +634 rota   +635 hata   -1  rota  2608 mm
  +20851 ms SOL      D/C/E/F  72  92  87  85  komut    0/1000  yon   +635 rota   +635 hata   +0  rota  2608 mm
  +20861 ms SOL      D/C/E/F  66  93  89  84  komut    0/1000  yon   +636 rota   +635 hata   +1  rota  2608 mm
  +20871 ms SOL      D/C/E/F  70  95  88  81  komut    0/1000  yon   +638 rota   +637 hata   +1  rota  2613 mm
  +20881 ms SOL      D/C/E/F  71  95  90  85  komut    0/1000  yon   +639 rota   +639 hata   +0  rota  2617 mm
  +20892 ms SOL      D/C/E/F  91  95  92  81  komut    0/1000  yon   +641 rota   +641 hata   +1  rota  2621 mm
  +20902 ms SOL      D/C/E/F 100  94  92  80  komut    0/1000  yon   +643 rota   +642 hata   +1  rota  2625 mm
  +20913 ms SOL      D/C/E/F  95  92  93  87  komut    0/1000  yon   +645 rota   +642 hata   +3  rota  2629 mm
  +20923 ms SOL      D/C/E/F  98  95  92  80  komut    0/1000  yon   +647 rota   +644 hata   +4  rota  2632 mm
  +20934 ms SOL      D/C/E/F 100  96  94  82  komut    0/1000  yon   +650 rota   +644 hata   +6  rota  2632 mm
  +20944 ms SOL      D/C/E/F  95  92  92  84  komut    0/1000  yon   +652 rota   +644 hata   +8  rota  2632 mm
  +20954 ms SOL      D/C/E/F  95  95  93  80  komut    0/1000  yon   +655 rota   +644 hata  +11  rota  2632 mm
  +20964 ms SOL      D/C/E/F 100  97  95  81  komut    0/1000  yon   +657 rota   +643 hata  +14  rota  2636 mm
  +20974 ms SOL      D/C/E/F  91  90  91  83  komut    0/1000  yon   +659 rota   +643 hata  +17  rota  2640 mm
  +20985 ms SOL      D/C/E/F  95  92  93  83  komut    0/1000  yon   +662 rota   +642 hata  +21  rota  2644 mm
  +20995 ms SOL      D/C/E/F  91  90  93  80  komut    0/1000  yon   +665 rota   +640 hata  +24  rota  2648 mm
  +21005 ms SOL      D/C/E/F  88  91  92  80  komut    0/1000  yon   +667 rota   +639 hata  +28  rota  2652 mm
  +21015 ms SOL      D/C/E/F  92  91  94  85  komut    0/1000  yon   +670 rota   +638 hata  +31  rota  2655 mm
  +21025 ms SOL      D/C/E/F  97  88  92  80  komut    0/1000  yon   +672 rota   +643 hata  +29  rota  2688 mm
  +21035 ms SOL      D/C/E/F  93  88  93  84  komut    0/1000  yon   +675 rota   +650 hata  +25  rota  2731 mm
  +21045 ms SOL      D/C/E/F  93  86  93  81  komut    0/1000  yon   +678  (ROTADAN KOPUK)
  +21056 ms SOL      D/C/E/F  95  88  92  83  komut    0/1000  yon   +681  (ROTADAN KOPUK)
  +21078 ms SOL      D/C/E/F  92  85  91  83  komut    0/1000  yon   +683  (ROTADAN KOPUK)
  +21089 ms SOL      D/C/E/F  93  85  88  82  komut    0/1000  yon   +690  (ROTADAN KOPUK)
  +21099 ms SOL      D/C/E/F  92  84  87  83  komut    0/1000  yon   +694  (ROTADAN KOPUK)
  +21109 ms SOL      D/C/E/F  91  83  86  82  komut    0/1000  yon   +696  (ROTADAN KOPUK)
  +21119 ms SOL      D/C/E/F  90  81  84  82  komut    0/1000  yon   +700  (ROTADAN KOPUK)
  +21129 ms SOL      D/C/E/F  52  82  84  83  komut    0/1000  yon   +703  (ROTADAN KOPUK)
  +21139 ms SOL      D/C/E/F   0  84  83  82  komut    0/1000  yon   +706 rota   +723 hata  -17  rota  3168 mm
  +21149 ms SOL      D/C/E/F  45  84  83  82  komut    0/1000  yon   +709 rota   +723 hata  -14  rota  3164 mm
  +21160 ms SOL      D/C/E/F  92  82  82  83  komut    0/1000  yon   +712 rota   +723 hata  -11  rota  3160 mm
  +21170 ms SOL      D/C/E/F  95  81  82  81  komut    0/1000  yon   +715 rota   +723 hata   -8  rota  3156 mm
  +21178 ms SOL      D/C/E/F  96  47  81  83  komut    0/1000  yon   +717 rota   +724 hata   -6  rota  3154 mm
  +21188 ms SOL_BIT  D/C/E/F  94   1  81  80  komut 1000/ 150  yon   +721 rota   +722 hata   -2  rota  3148 mm
  +21198 ms T        D/C/E/F  94   1  80  80  komut 1000/ 150  yon   +724 rota   +723 hata   +1  rota  3145 mm
  +21209 ms T        D/C/E/F  92  42  79  78  komut 1000/ 150  yon   +727 rota   +723 hata   +3  rota  3141 mm
  +21219 ms T        D/C/E/F  95  80  78  79  komut 1000/ 150  yon   +729 rota   +723 hata   +6  rota  3137 mm
  +21229 ms T        D/C/E/F  94  83  31  80  komut 1000/ 150  yon   +731 rota   +723 hata   +8  rota  3132 mm
  +21241 ms T        D/C/E/F  92  83   7  84  komut 1000/ 330  yon   +733 rota   +723 hata  +10  rota  3128 mm
  +21253 ms T        D/C/E/F  94  85   0  82  komut 1000/ 492  yon   +734 rota   +723 hata  +11  rota  3124 mm
  +21264 ms T        D/C/E/F  95  86   0  88  komut 1000/ 571  yon   +734 rota   +723 hata  +11  rota  3116 mm
  +21275 ms T        D/C/E/F  97  86   0  83  komut 1000/ 644  yon   +734 rota   +723 hata  +11  rota  3112 mm
  +21287 ms T        D/C/E/F  90  85   3  89  komut 1000/ 667  yon   +734 rota   +723 hata  +11  rota  3105 mm
  +21298 ms T        D/C/E/F  93  87   2  86  komut 1000/ 728  yon   +734 rota   +723 hata  +10  rota  3100 mm
  +21310 ms T        D/C/E/F  91  85   0  84  komut 1000/ 755  yon   +733 rota   +723 hata   +9  rota  3093 mm
  +21320 ms T        D/C/E/F  93  87   0  89  komut 1000/ 763  yon   +731 rota   +723 hata   +8  rota  3088 mm
  +21331 ms T        D/C/E/F  88  88   0  89  komut 1000/ 754  yon   +730 rota   +723 hata   +7  rota  3082 mm
  +21344 ms T        D/C/E/F  94  90   4  81  komut 1000/ 717  yon   +729 rota   +723 hata   +6  rota  3074 mm
  +21357 ms T        D/C/E/F  92  88  32  83  komut 1000/ 923  yon   +728 rota   +723 hata   +5  rota  3066 mm
  +21369 ms T        D/C/E/F  91  87  50  80  komut 1000/ 947  yon   +727 rota   +723 hata   +4  rota  3059 mm
  +21382 ms T        D/C/E/F  86  86  65  84  komut  939/1000  yon   +726 rota   +723 hata   +3  rota  3051 mm
  +21393 ms T        D/C/E/F  89  84  85  83  komut  858/1000  yon   +725 rota   +723 hata   +2  rota  3044 mm
  +21405 ms T        D/C/E/F  90  80  86  84  komut  889/1000  yon   +724 rota   +723 hata   +1  rota  3035 mm
  +21415 ms T        D/C/E/F  90  76  86  81  komut  918/1000  yon   +724 rota   +723 hata   +1  rota  3028 mm
  +21425 ms T        D/C/E/F  89  70  85  83  komut  886/1000  yon   +724 rota   +723 hata   +1  rota  3022 mm
  +21437 ms T        D/C/E/F  91  66  87  80  komut  898/1000  yon   +724 rota   +723 hata   +1  rota  3015 mm
  +21448 ms T        D/C/E/F  91  63  90  82  komut  859/1000  yon   +724 rota   +723 hata   +1  rota  3008 mm
  +21460 ms T        D/C/E/F  91  61  89  85  komut  880/1000  yon   +724 rota   +723 hata   +1  rota  2997 mm
  +21472 ms T        D/C/E/F  91  62  89  82  komut  895/1000  yon   +724 rota   +723 hata   +2  rota  2989 mm
  +21484 ms T        D/C/E/F  93  64  90  84  komut  902/1000  yon   +725 rota   +723 hata   +2  rota  2980 mm
  +21497 ms T        D/C/E/F  94  65  90  83  komut  911/1000  yon   +725 rota   +723 hata   +2  rota  2971 mm
  +21508 ms T        D/C/E/F  93  68  90  76  komut  971/ 988  yon   +725 rota   +723 hata   +2  rota  2963 mm
  +21521 ms T        D/C/E/F  65  73  89  76  komut  941/1000  yon   +726 rota   +723 hata   +3  rota  2951 mm
  +21532 ms SOL_BAS  D/C/E/F  11  69  88  74  komut -1000/1000  yon   +726 rota   +723 hata   +3  rota  2944 mm
  +21542 ms SOL      D/C/E/F   0  23  84  72  komut -1000/1000  yon   +726 rota   +723 hata   +3  rota  2936 mm
  +21552 ms SOL      D/C/E/F  43   1  85  79  komut -1000/1000  yon   +726 rota   +724 hata   +2  rota  2929 mm
  +21562 ms SOL      D/C/E/F  89  26  85  83  komut -1000/1000  yon   +727 rota   +725 hata   +1  rota  2922 mm
  +21572 ms SOL      D/C/E/F  93  75  85  81  komut -1000/1000  yon   +727 rota   +727 hata   +1  rota  2917 mm
  +21584 ms SOL      D/C/E/F  91  81  85  85  komut    0/1000  yon   +728 rota   +728 hata   -0  rota  2912 mm
  +21595 ms SOL      D/C/E/F  95  83  82  78  komut    0/1000  yon   +729 rota   +730 hata   -1  rota  2908 mm
  +21605 ms SOL      D/C/E/F  94  81  83  82  komut    0/1000  yon   +730 rota   +731 hata   -1  rota  2903 mm
  +21615 ms SOL      D/C/E/F  94  82  81  80  komut    0/1000  yon   +731 rota   +733 hata   -2  rota  2899 mm
  +21625 ms SOL      D/C/E/F 100  81  84  82  komut    0/1000  yon   +733 rota   +735 hata   -2  rota  2895 mm
  +21635 ms SOL      D/C/E/F  96  84  83  88  komut    0/1000  yon   +734 rota   +737 hata   -3  rota  2891 mm
  +21647 ms SOL      D/C/E/F 100  86  82  83  komut    0/1000  yon   +736 rota   +739 hata   -3  rota  2887 mm
  +21658 ms SOL      D/C/E/F  98  84  84  85  komut    0/1000  yon   +739 rota   +742 hata   -3  rota  2882 mm
  +21668 ms SOL      D/C/E/F  91  79  82  83  komut    0/1000  yon   +741 rota   +744 hata   -3  rota  2878 mm
  +21678 ms SOL      D/C/E/F  99  85  82  84  komut    0/1000  yon   +743 rota   +746 hata   -4  rota  2874 mm
  +21689 ms SOL      D/C/E/F 100  83  85  87  komut    0/1000  yon   +745 rota   +749 hata   -4  rota  2869 mm
  +21700 ms SOL      D/C/E/F  91  81  81  80  komut    0/1000  yon   +748 rota   +751 hata   -3  rota  2866 mm
  +21710 ms SOL      D/C/E/F 100  83  83  87  komut    0/1000  yon   +750 rota   +753 hata   -3  rota  2861 mm
  +21721 ms SOL      D/C/E/F  95  80  80  83  komut    0/1000  yon   +753 rota   +755 hata   -3  rota  2858 mm
  +21731 ms SOL      D/C/E/F  97  85  82  82  komut    0/1000  yon   +755 rota   +757 hata   -3  rota  2854 mm
  +21741 ms SOL      D/C/E/F  89  85  82  88  komut    0/1000  yon   +757 rota   +760 hata   -3  rota  2849 mm
  +21751 ms SOL      D/C/E/F  99  85  81  80  komut    0/1000  yon   +760 rota   +762 hata   -2  rota  2846 mm
  +21761 ms SOL      D/C/E/F  95  88  85  86  komut    0/1000  yon   +762 rota   +764 hata   -2  rota  2842 mm
  +21771 ms SOL      D/C/E/F  92  86  83  85  komut    0/1000  yon   +764 rota   +766 hata   -2  rota  2837 mm
  +21781 ms SOL      D/C/E/F  97  90  85  82  komut    0/1000  yon   +767 rota   +769 hata   -2  rota  2833 mm
  +21793 ms SOL      D/C/E/F  89  91  87  82  komut    0/1000  yon   +770 rota   +772 hata   -1  rota  2827 mm
  +21803 ms SOL      D/C/E/F  95  94  88  85  komut    0/1000  yon   +773 rota   +774 hata   -1  rota  2824 mm
  +21813 ms SOL      D/C/E/F  95  93  90  84  komut    0/1000  yon   +776 rota   +777 hata   -1  rota  2820 mm
  +21823 ms SOL      D/C/E/F  93  95  90  84  komut    0/1000  yon   +779 rota   +779 hata   -0  rota  2816 mm
  +21834 ms SOL      D/C/E/F  95  96  91  84  komut    0/1000  yon   +782 rota   +782 hata   +1  rota  2813 mm
  +21845 ms SOL      D/C/E/F  95  95  94  85  komut    0/1000  yon   +785 rota   +784 hata   +2  rota  2809 mm
  +21855 ms SOL      D/C/E/F  95  95  93  86  komut    0/1000  yon   +788 rota   +787 hata   +1  rota  2802 mm
  +21865 ms SOL      D/C/E/F  92  94  93  84  komut    0/1000  yon   +791 rota   +792 hata   -1  rota  2794 mm
  +21875 ms SOL      D/C/E/F  58  95  95  85  komut    0/1000  yon   +794 rota   +795 hata   -1  rota  2789 mm
  +21885 ms SOL      D/C/E/F   7  95  94  84  komut    0/1000  yon   +797 rota   +797 hata   +0  rota  2784 mm
  +21912 ms SOL      D/C/E/F  95  94  95  85  komut    0/1000  yon   +801 rota   +800 hata   +1  rota  2780 mm
  +21923 ms SOL      D/C/E/F  98  92  94  83  komut    0/1000  yon   +809 rota   +810 hata   -1  rota  2744 mm
  +21931 ms SOL      D/C/E/F  96  56  93  84  komut    0/1000  yon   +811 rota   +811 hata   -0  rota  2736 mm
  +21943 ms SOL_BIT  D/C/E/F  94   5  90  82  komut 1000/ 150  yon   +815 rota   +813 hata   +2  rota  2716 mm
  +21953 ms T        D/C/E/F  93   7  89  81  komut 1000/ 150  yon   +818 rota   +813 hata   +5  rota  2703 mm
  +21966 ms T        D/C/E/F  92  54  88  81  komut 1000/ 150  yon   +821 rota   +813 hata   +8  rota  2691 mm
  +21976 ms T        D/C/E/F  94  87  87  83  komut 1000/ 150  yon   +824 rota   +814 hata  +10  rota  2685 mm
  +21986 ms T        D/C/E/F  94  87  50  83  komut 1000/ 454  yon   +825 rota   +814 hata  +11  rota  2682 mm
  +21996 ms T        D/C/E/F  95  86  13  84  komut 1000/ 350  yon   +827 rota   +814 hata  +13  rota  2677 mm
  +22007 ms T        D/C/E/F  92  87   1  86  komut 1000/ 475  yon   +828 rota   +815 hata  +13  rota  2674 mm
  +22018 ms T        D/C/E/F  95  86   9  90  komut 1000/ 656  yon   +828 rota   +816 hata  +12  rota  2666 mm
  +22028 ms T        D/C/E/F  96  83  15  83  komut 1000/ 745  yon   +828 rota   +817 hata  +11  rota  2662 mm
  +22038 ms T        D/C/E/F  89  83  20  90  komut 1000/ 778  yon   +828 rota   +818 hata  +10  rota  2658 mm
  +22050 ms T        D/C/E/F  93  81  19  88  komut 1000/ 813  yon   +827 rota   +819 hata   +8  rota  2652 mm
  +22062 ms T        D/C/E/F  91  80  16  84  komut 1000/ 813  yon   +826 rota   +821 hata   +5  rota  2646 mm
  +22074 ms T        D/C/E/F  94  81   5  85  komut 1000/ 786  yon   +825 rota   +823 hata   +2  rota  2638 mm
  +22086 ms T        D/C/E/F  89  80   0  91  komut 1000/ 764  yon   +824 rota   +824 hata   +0  rota  2632 mm
  +22097 ms T        D/C/E/F  95  79   0  85  komut 1000/ 750  yon   +823 rota   +822 hata   +1  rota  2626 mm
  +22107 ms T        D/C/E/F  94  79   0  89  komut 1000/ 744  yon   +822 rota   +819 hata   +4  rota  2616 mm
  +22117 ms T        D/C/E/F  94  81   0  86  komut 1000/ 723  yon   +821 rota   +816 hata   +5  rota  2611 mm
  +22127 ms T        D/C/E/F  95  84   0  87  komut 1000/ 710  yon   +821 rota   +812 hata   +8  rota  2603 mm
  +22139 ms T        D/C/E/F  93  83   5  88  komut 1000/ 742  yon   +820 rota   +809 hata  +11  rota  2596 mm
  +22151 ms T        D/C/E/F  90  82  20  88  komut 1000/ 814  yon   +819 rota   +806 hata  +13  rota  2590 mm
  +22162 ms T        D/C/E/F  90  81  27  87  komut 1000/ 846  yon   +818 rota   +805 hata  +13  rota  2581 mm
  +22173 ms T        D/C/E/F  92  82  35  88  komut 1000/ 880  yon   +818 rota   +805 hata  +13  rota  2573 mm
  +22186 ms T        D/C/E/F  89  84  46  87  komut 1000/ 927  yon   +817 rota   +805 hata  +12  rota  2567 mm
  +22198 ms T        D/C/E/F  91  84  69  85  komut  915/1000  yon   +816 rota   +806 hata  +10  rota  2557 mm
  +22209 ms T        D/C/E/F  92  83  77  86  komut  911/1000  yon   +816 rota   +807 hata   +8  rota  2550 mm
  +22220 ms T        D/C/E/F  90  82  81  84  komut  907/1000  yon   +815 rota   +809 hata   +6  rota  2542 mm
  +22231 ms T        D/C/E/F  42  79  83  85  komut  842/1000  yon   +815 rota   +810 hata   +5  rota  2535 mm
  +22236 ms SOL_BAS  D/C/E/F   0  57  83  85  komut -1000/1000  yon   +815 rota   +811 hata   +4  rota  2532 mm
  +22246 ms SOL      D/C/E/F  15   9  84  86  komut -1000/1000  yon   +814 rota   +812 hata   +2  rota  2465 mm
  +22256 ms SOL      D/C/E/F  72   0  84  83  komut -1000/1000  yon   +814 rota   +813 hata   +1  rota  2316 mm
  +22266 ms SOL      D/C/E/F  90  40  86  85  komut -1000/1000  yon   +815 rota   +814 hata   +1  rota  2182 mm
  +22276 ms SOL      D/C/E/F  91  86  88  84  komut -1000/1000  yon   +815 rota   +814 hata   +0  rota  2177 mm
  +22288 ms SOL      D/C/E/F  93  91  89  85  komut    0/1000  yon   +815 rota   +815 hata   +0  rota  2171 mm
  +22299 ms SOL      D/C/E/F  94  80  88  82  komut    0/1000  yon   +816 rota   +816 hata   +0  rota  2168 mm
  +22309 ms SOL      D/C/E/F  90  68  91  85  komut    0/1000  yon   +817 rota   +817 hata   +0  rota  2164 mm
  +22319 ms SOL      D/C/E/F  97  66  90  79  komut    0/1000  yon   +818 rota   +818 hata   +1  rota  2160 mm
  +22329 ms SOL      D/C/E/F  98  66  94  85  komut    0/1000  yon   +820 rota   +819 hata   +1  rota  2156 mm
  +22339 ms SOL      D/C/E/F 100  79  96  89  komut    0/1000  yon   +821 rota   +820 hata   +1  rota  2152 mm
  +22349 ms SOL      D/C/E/F  95  90  95  84  komut    0/1000  yon   +823 rota   +821 hata   +1  rota  2148 mm
  +22360 ms SOL      D/C/E/F  95  94  97  91  komut    0/1000  yon   +825 rota   +823 hata   +2  rota  2143 mm
  +22371 ms SOL      D/C/E/F  96  93  94  84  komut    0/1000  yon   +826 rota   +825 hata   +2  rota  2140 mm
  +22381 ms SOL      D/C/E/F  92  94  95  89  komut    0/1000  yon   +828 rota   +827 hata   +2  rota  2135 mm
  +22391 ms SOL      D/C/E/F  96  93  93  80  komut    0/1000  yon   +831 rota   +829 hata   +2  rota  2131 mm
  +22402 ms SOL      D/C/E/F  97  92  96  91  komut    0/1000  yon   +833 rota   +831 hata   +2  rota  2125 mm
  +22412 ms SOL      D/C/E/F  89  90  94  85  komut    0/1000  yon   +835 rota   +834 hata   +1  rota  2120 mm
  +22422 ms SOL      D/C/E/F  96  93  94  84  komut    0/1000  yon   +837 rota   +836 hata   +1  rota  2116 mm
  +22433 ms SOL      D/C/E/F 100  93  95  89  komut    0/1000  yon   +840 rota   +838 hata   +2  rota  2113 mm
  +22443 ms SOL      D/C/E/F  92  87  94  85  komut    0/1000  yon   +842 rota   +841 hata   +2  rota  2109 mm
  +22453 ms SOL      D/C/E/F 100  90  95  84  komut    0/1000  yon   +845 rota   +843 hata   +2  rota  2105 mm
  +22463 ms SOL      D/C/E/F  94  89  96  91  komut    0/1000  yon   +847 rota   +845 hata   +2  rota  2101 mm
  +22474 ms SOL      D/C/E/F  99  89  92  81  komut    0/1000  yon   +850 rota   +847 hata   +3  rota  2098 mm
  +22485 ms SOL      D/C/E/F  91  85  92  88  komut    0/1000  yon   +852 rota   +851 hata   +2  rota  2092 mm
  +22495 ms SOL      D/C/E/F  98  85  91  84  komut    0/1000  yon   +855 rota   +855 hata   -0  rota  2084 mm
  +22505 ms SOL      D/C/E/F  95  86  88  86  komut    0/1000  yon   +857 rota   +859 hata   -1  rota  2077 mm
  +22515 ms SOL      D/C/E/F  95  83  88  82  komut    0/1000  yon   +860 rota   +861 hata   -1  rota  2074 mm
  +22527 ms SOL      D/C/E/F 100  86  87  86  komut    0/1000  yon   +863 rota   +864 hata   -1  rota  2068 mm
  +22537 ms SOL      D/C/E/F  95  84  86  83  komut    0/1000  yon   +866 rota   +867 hata   -1  rota  2064 mm
  +22547 ms SOL      D/C/E/F 100  84  85  85  komut    0/1000  yon   +869 rota   +869 hata   -0  rota  2060 mm
  +22557 ms SOL      D/C/E/F  96  85  84  84  komut    0/1000  yon   +872 rota   +871 hata   +0  rota  2056 mm
  +22569 ms SOL      D/C/E/F  96  86  85  86  komut    0/1000  yon   +875 rota   +874 hata   +1  rota  2052 mm
  +22579 ms SOL      D/C/E/F  94  85  82  85  komut    0/1000  yon   +878 rota   +876 hata   +2  rota  2049 mm
  +22590 ms SOL      D/C/E/F  97  84  84  85  komut    0/1000  yon   +881 rota   +880 hata   +1  rota  2040 mm
  +22600 ms SOL      D/C/E/F  96  83  84  85  komut    0/1000  yon   +884 rota   +884 hata   +0  rota  2034 mm
  +22611 ms SOL      D/C/E/F  96  84  84  86  komut    0/1000  yon   +888 rota   +887 hata   +0  rota  2029 mm
  +22623 ms SOL      D/C/E/F  87  85  84  85  komut    0/1000  yon   +891 rota   +890 hata   +1  rota  2023 mm
  +22634 ms SOL      D/C/E/F   0  85  85  85  komut    0/1000  yon   +894 rota   +892 hata   +2  rota  2020 mm
  +22644 ms SOL      D/C/E/F  17  83  85  84  komut    0/1000  yon   +898 rota   +894 hata   +3  rota  2015 mm
  +22654 ms SOL      D/C/E/F  75  83  85  84  komut    0/1000  yon   +900 rota   +896 hata   +5  rota  2011 mm
  +22664 ms SOL      D/C/E/F  94  84  83  85  komut    0/1000  yon   +904 rota   +897 hata   +6  rota  2007 mm
  +22674 ms SOL      D/C/E/F  95  85  84  85  komut    0/1000  yon   +906 rota   +899 hata   +8  rota  2003 mm
  +22685 ms SOL      D/C/E/F  95  14  83  85  komut    0/1000  yon   +910 rota   +900 hata  +10  rota  1999 mm
  +22687 ms SOL      D/C/E/F  95  14  83  85  komut    0/1000  yon   +910 rota   +900 hata  +10  rota  1999 mm
  +22700 ms SOL_BIT  D/C/E/F  96   0  85  81  komut 1000/ 150  yon   +914 rota   +901 hata  +13  rota  1993 mm
  +22710 ms T        D/C/E/F  93  31  85  84  komut 1000/ 150  yon   +917 rota   +902 hata  +15  rota  1989 mm
  +22722 ms T        D/C/E/F  91  78  77  82  komut 1000/ 150  yon   +921 rota   +903 hata  +18  rota  1983 mm
  +22748 ms T        D/C/E/F  94  85  29  85  komut 1000/ 150  yon   +923 rota   +903 hata  +20  rota  1979 mm
  +22761 ms T        D/C/E/F  95  91  32  82  komut 1000/ 511  yon   +927 rota   +903 hata  +24  rota  1968 mm
  +22773 ms T        D/C/E/F  89  90  59  86  komut  955/ 924  yon   +927 rota   +903 hata  +24  rota  1960 mm
  +22785 ms T        D/C/E/F  95  89  83  82  komut  936/1000  yon   +927 rota   +903 hata  +24  rota  1955 mm
  +22796 ms T        D/C/E/F  89  89  92  89  komut  922/1000  yon   +926 rota   +903 hata  +23  rota  1949 mm
  +22808 ms T        D/C/E/F  92  90  91  80  komut  899/1000  yon   +926 rota   +903 hata  +23  rota  1944 mm
  +22820 ms T        D/C/E/F  86  90  93  88  komut  886/1000  yon   +925 rota   +903 hata  +22  rota  1937 mm
  +22832 ms T        D/C/E/F  96  95  93  82  komut  891/1000  yon   +925 rota   +903 hata  +21  rota  1929 mm
  +22843 ms T        D/C/E/F  93  93  94  86  komut  924/1000  yon   +924 rota   +903 hata  +21  rota  1922 mm
  +22854 ms T        D/C/E/F  95  93  92  83  komut  963/ 996  yon   +924 rota   +903 hata  +20  rota  1916 mm
  +22866 ms T        D/C/E/F  95  95  95  87  komut  966/ 993  yon   +924 rota   +903 hata  +20  rota  1912 mm
  +22876 ms T        D/C/E/F  97  95  95  83  komut  989/ 970  yon   +924 rota   +903 hata  +20  rota  1912 mm
  +22889 ms T        D/C/E/F  97  96  96  84  komut  994/ 965  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22900 ms T        D/C/E/F  96  96  96  69  komut 1000/ 906  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22911 ms T        D/C/E/F  96  94  97  53  komut 1000/ 879  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22923 ms T        D/C/E/F  98  92  96  39  komut 1000/ 858  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22931 ms SAG_BAS  D/C/E/F  97  91  96  23  komut 1000/-1000  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22942 ms SAG      D/C/E/F  94  87  93   9  komut 1000/-1000  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22952 ms SAG      D/C/E/F  94  86  92   0  komut 1000/-1000  yon   +924 rota   +904 hata  +20  rota  1912 mm
  +22963 ms SAG      D/C/E/F  91  85  91   0  komut 1000/-1000  yon   +923 rota   +904 hata  +20  rota  1912 mm
  +22973 ms SAG      D/C/E/F  94  84  84   0  komut 1000/   0  yon   +923 rota   +904 hata  +19  rota  1912 mm
  +22984 ms SAG      D/C/E/F  94  72  35   0  komut 1000/   0  yon   +923 rota   +904 hata  +19  rota  1912 mm
  +22994 ms SAG      D/C/E/F  39  18  18   0  komut 1000/   0  yon   +922 rota   +904 hata  +18  rota  1912 mm
  +23004 ms SAG      D/C/E/F   0   1  60   0  komut 1000/   0  yon   +921 rota   +904 hata  +17  rota  1912 mm
  +23015 ms SAG      D/C/E/F  85  38  85   0  komut 1000/   0  yon   +920 rota   +903 hata  +17  rota  1911 mm
  +23025 ms SAG      D/C/E/F  89  79  86   2  komut 1000/   0  yon   +919 rota   +904 hata  +15  rota  1904 mm
  +23035 ms SAG      D/C/E/F  93  79  85  14  komut 1000/   0  yon   +917 rota   +903 hata  +14  rota  1901 mm
  +23046 ms SAG      D/C/E/F  92  63  84  33  komut 1000/   0  yon   +916 rota   +904 hata  +12  rota  1896 mm
  +23056 ms SAG      D/C/E/F  91  63  84  47  komut 1000/   0  yon   +914 rota   +903 hata  +11  rota  1893 mm
  +23066 ms SAG      D/C/E/F  88  50  82  69  komut 1000/   0  yon   +912 rota   +904 hata   +9  rota  1888 mm
  +23078 ms SAG      D/C/E/F  93  57  85  85  komut 1000/   0  yon   +911 rota   +904 hata   +7  rota  1883 mm
  +23089 ms SAG      D/C/E/F  95  69  84  84  komut 1000/   0  yon   +909 rota   +903 hata   +6  rota  1881 mm
  +23100 ms SAG      D/C/E/F  85  76  82  85  komut 1000/   0  yon   +907 rota   +903 hata   +3  rota  1874 mm
  +23111 ms SAG      D/C/E/F  93  81  71  85  komut 1000/   0  yon   +904 rota   +903 hata   +1  rota  1869 mm
  +23122 ms SAG      D/C/E/F  88  78  43  85  komut 1000/   0  yon   +902 rota   +903 hata   -1  rota  1865 mm
  +23123 ms SAG      D/C/E/F  88  78  43  85  komut 1000/   0  yon   +902 rota   +903 hata   -1  rota  1865 mm
  +23134 ms SAG_BIT  D/C/E/F  92  80   9  87  komut  150/1000  yon   +899 rota   +903 hata   -3  rota  1861 mm
  +23144 ms T        D/C/E/F  92  78   0  81  komut  150/1000  yon   +897 rota   +902 hata   -5  rota  1858 mm
  +23155 ms T        D/C/E/F  83  80   0  93  komut  150/1000  yon   +895 rota   +904 hata   -9  rota  1850 mm
  +23165 ms T        D/C/E/F  89  81  28  82  komut  150/1000  yon   +893 rota   +903 hata  -10  rota  1848 mm
  +23175 ms T        D/C/E/F  87  78  62  91  komut  150/1000  yon   +892 rota   +902 hata  -11  rota  1844 mm
  +23185 ms T        D/C/E/F  88  52  84  83  komut  599/1000  yon   +891 rota   +903 hata  -12  rota  1840 mm
  +23196 ms T        D/C/E/F  88  36  86  76  komut  636/1000  yon   +891 rota   +902 hata  -12  rota  1833 mm
  +23208 ms T        D/C/E/F  93  23  85  78  komut  696/1000  yon   +891 rota   +902 hata  -12  rota  1829 mm
  +23219 ms T        D/C/E/F  92  13  87  82  komut  699/1000  yon   +891 rota   +902 hata  -11  rota  1823 mm
  +23231 ms T        D/C/E/F  92   8  88  79  komut  717/1000  yon   +892 rota   +902 hata  -11  rota  1818 mm
  +23244 ms T        D/C/E/F  92   7  89  79  komut  773/1000  yon   +893 rota   +902 hata  -10  rota  1816 mm
  +23256 ms T        D/C/E/F  93   9  88  79  komut  799/1000  yon   +894 rota   +902 hata   -9  rota  1816 mm
  +23266 ms T        D/C/E/F  92  17  90  81  komut  814/1000  yon   +895 rota   +902 hata   -8  rota  1816 mm
  +23278 ms T        D/C/E/F  94  23  91  81  komut  828/1000  yon   +895 rota   +902 hata   -7  rota  1816 mm
  +23291 ms T        D/C/E/F  96  26  91  82  komut  804/1000  yon   +896 rota   +902 hata   -6  rota  1816 mm
  +23303 ms T        D/C/E/F  94  27  91  81  komut  818/1000  yon   +897 rota   +902 hata   -5  rota  1816 mm
  +23313 ms T        D/C/E/F  91  27  91  82  komut  789/1000  yon   +898 rota   +902 hata   -5  rota  1816 mm
  +23323 ms T        D/C/E/F  91  27  91  81  komut  800/1000  yon   +898 rota   +902 hata   -4  rota  1816 mm
  +23333 ms T        D/C/E/F  95  27  92  80  komut  816/1000  yon   +899 rota   +902 hata   -4  rota  1816 mm
  +23345 ms T        D/C/E/F  94  27  91  81  komut  819/1000  yon   +900 rota   +902 hata   -3  rota  1816 mm
  +23357 ms T        D/C/E/F  95  29  92  81  komut  827/1000  yon   +900 rota   +902 hata   -2  rota  1816 mm
  +23368 ms T        D/C/E/F  94  30  91  80  komut  840/1000  yon   +901 rota   +902 hata   -2  rota  1816 mm
  +23378 ms T        D/C/E/F  95  33  92  81  komut  845/1000  yon   +902 rota   +902 hata   -1  rota  1814 mm
  +23388 ms T        D/C/E/F  92  36  90  80  komut  869/1000  yon   +902 rota   +903 hata   -0  rota  1808 mm
  +23400 ms T        D/C/E/F  93  44  90  82  komut  878/1000  yon   +903 rota   +903 hata   +0  rota  1800 mm
  +23412 ms T        D/C/E/F  92  51  90  82  komut  912/1000  yon   +904 rota   +904 hata   +0  rota  1792 mm
  +23424 ms T        D/C/E/F  94  58  89  81  komut  968/ 991  yon   +904 rota   +904 hata   +0  rota  1790 mm
  +23435 ms T        D/C/E/F  92  60  87  81  komut  960/ 999  yon   +905 rota   +906 hata   -1  rota  1784 mm
  +23447 ms T        D/C/E/F  93  64  86  82  komut  952/1000  yon   +905 rota   +906 hata   -0  rota  1784 mm
  +23459 ms T        D/C/E/F  91  69  85  83  komut  971/ 988  yon   +906 rota   +906 hata   +0  rota  1784 mm
  +23471 ms T        D/C/E/F  92  70  84  82  komut  971/ 988  yon   +906 rota   +906 hata   +1  rota  1784 mm
  +23481 ms T        D/C/E/F  89  71  82  82  komut  975/ 984  yon   +907 rota   +906 hata   +1  rota  1784 mm
  +23494 ms T        D/C/E/F  90  73  82  82  komut  972/ 987  yon   +907 rota   +906 hata   +1  rota  1784 mm
  +23506 ms T        D/C/E/F  91  73  80  81  komut 1000/ 957  yon   +907 rota   +906 hata   +1  rota  1784 mm
  +23517 ms T        D/C/E/F  92  73  80  84  komut  968/ 991  yon   +907 rota   +909 hata   -2  rota  1776 mm
  +23528 ms T        D/C/E/F  91  74  80  83  komut  971/ 988  yon   +907 rota   +909 hata   -1  rota  1776 mm
  +23538 ms T        D/C/E/F  90  76  81  84  komut 1000/ 952  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23560 ms T        D/C/E/F  92  76  81  84  komut 1000/ 956  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23573 ms T        D/C/E/F  92  75  79  81  komut 1000/ 938  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23585 ms T        D/C/E/F  92  77  81  83  komut  976/ 983  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23595 ms T        D/C/E/F  91  76  80  84  komut  969/ 990  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23605 ms T        D/C/E/F  93  76  80  82  komut  969/ 990  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23617 ms T        D/C/E/F  92  76  80  83  komut  979/ 980  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23628 ms T        D/C/E/F  95  75  81  83  komut  954/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23640 ms T        D/C/E/F  84  76  81  82  komut  971/ 988  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23653 ms T        D/C/E/F  75  73  82  82  komut  925/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23666 ms T        D/C/E/F  73  73  85  85  komut  905/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23676 ms T        D/C/E/F  76  70  84  84  komut  911/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23689 ms T        D/C/E/F  87  68  84  84  komut  921/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23702 ms SOL_BAS  D/C/E/F  16  64  84  82  komut -1000/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23712 ms SOL      D/C/E/F   1   0  87  79  komut -1000/1000  yon   +908 rota   +909 hata   -1  rota  1776 mm
  +23722 ms SOL      D/C/E/F  49   8  85  79  komut -1000/1000  yon   +909 rota   +909 hata   -0  rota  1776 mm
  +23732 ms SOL      D/C/E/F  88  63  86  79  komut -1000/1000  yon   +909 rota   +909 hata   +0  rota  1776 mm
  +23742 ms SOL      D/C/E/F  89  89  90  82  komut -1000/1000  yon   +909 rota   +909 hata   +1  rota  1776 mm
  +23752 ms SOL      D/C/E/F  93  90  90  82  komut    0/1000  yon   +910 rota   +909 hata   +1  rota  1776 mm
  +23763 ms SOL      D/C/E/F  88  88  89  78  komut    0/1000  yon   +911 rota   +911 hata   +0  rota  1773 mm
  +23773 ms SOL      D/C/E/F  89  91  92  84  komut    0/1000  yon   +912 rota   +914 hata   -2  rota  1768 mm
  +23785 ms SOL      D/C/E/F  94  92  93  77  komut    0/1000  yon   +914 rota   +914 hata   -1  rota  1768 mm
  +23795 ms SOL      D/C/E/F  93  94  96  85  komut    0/1000  yon   +915 rota   +915 hata   +0  rota  1767 mm
  +23805 ms SOL      D/C/E/F  97  95  94  84  komut    0/1000  yon   +917 rota   +919 hata   -2  rota  1763 mm
  +23815 ms SOL      D/C/E/F  88  94  95  88  komut    0/1000  yon   +919 rota   +922 hata   -3  rota  1760 mm
  +23826 ms SOL      D/C/E/F  94  92  92  80  komut    0/1000  yon   +921 rota   +922 hata   -1  rota  1760 mm
  +23836 ms SOL      D/C/E/F  97  95  96  85  komut    0/1000  yon   +923 rota   +922 hata   +1  rota  1760 mm
  +23846 ms SOL      D/C/E/F  89  90  96  83  komut    0/1000  yon   +926 rota   +922 hata   +4  rota  1760 mm
  +23858 ms SOL      D/C/E/F  93  88  93  78  komut    0/1000  yon   +928 rota   +925 hata   +3  rota  1758 mm
  +23868 ms SOL      D/C/E/F  97  89  95  84  komut    0/1000  yon   +931 rota   +930 hata   +0  rota  1753 mm
  +23878 ms SOL      D/C/E/F  89  88  90  83  komut    0/1000  yon   +933 rota   +932 hata   +1  rota  1752 mm
  +23888 ms SOL      D/C/E/F  98  88  91  78  komut    0/1000  yon   +936 rota   +932 hata   +4  rota  1752 mm
  +23898 ms SOL      D/C/E/F  93  85  90  86  komut    0/1000  yon   +938 rota   +936 hata   +2  rota  1749 mm
  +23908 ms SOL      D/C/E/F  88  87  87  80  komut    0/1000  yon   +940 rota   +940 hata   +0  rota  1745 mm
  +23919 ms SOL      D/C/E/F  98  87  90  81  komut    0/1000  yon   +943 rota   +945 hata   -2  rota  1741 mm
  +23933 ms SOL      D/C/E/F  94  85  87  79  komut    0/1000  yon   +947 rota   +951 hata   -4  rota  1734 mm
  +23944 ms SOL      D/C/E/F  97  85  86  85  komut    0/1000  yon   +950 rota   +955 hata   -5  rota  1731 mm
  +23954 ms SOL      D/C/E/F  94  85  83  82  komut    0/1000  yon   +952 rota   +957 hata   -5  rota  1726 mm
  +23964 ms SOL      D/C/E/F  99  85  84  82  komut    0/1000  yon   +955 rota   +959 hata   -4  rota  1723 mm
  +23974 ms SOL      D/C/E/F  93  82  81  81  komut    0/1000  yon   +958 rota   +961 hata   -3  rota  1720 mm
  +23985 ms SOL      D/C/E/F  95  83  81  81  komut    0/1000  yon   +961 rota   +962 hata   -1  rota  1716 mm
  +23996 ms SOL      D/C/E/F  96  84  81  84  komut    0/1000  yon   +964 rota   +962 hata   +2  rota  1710 mm
  +24006 ms SOL      D/C/E/F  96  83  81  81  komut    0/1000  yon   +967 rota   +962 hata   +5  rota  1706 mm
  +24018 ms SOL      D/C/E/F  91  83  82  80  komut    0/1000  yon   +971 rota   +962 hata   +8  rota  1702 mm
  +24028 ms SOL      D/C/E/F  56  84  82  82  komut    0/1000  yon   +974 rota   +962 hata  +12  rota  1698 mm
  +24039 ms SOL      D/C/E/F   6  81  81  81  komut    0/1000  yon   +977 rota   +963 hata  +15  rota  1694 mm
  +24050 ms SOL      D/C/E/F   3  81  81  83  komut    0/1000  yon   +981 rota   +962 hata  +19  rota  1688 mm
  +24060 ms SOL      D/C/E/F  50  82  81  81  komut    0/1000  yon   +984 rota   +962 hata  +22  rota  1684 mm
  +24070 ms SOL      D/C/E/F  92  81  80  82  komut    0/1000  yon   +987 rota   +962 hata  +25  rota  1680 mm
  +24080 ms SOL      D/C/E/F  96  76  82  83  komut    0/1000  yon   +990 rota   +961 hata  +29  rota  1675 mm
  +24085 ms SOL      D/C/E/F  96  32  82  83  komut    0/1000  yon   +991 rota   +962 hata  +29  rota  1675 mm
  +24096 ms SOL_BIT  D/C/E/F  94   0  81  81  komut 1000/ 150  yon   +995 rota   +964 hata  +31  rota  1682 mm
  +24106 ms T        D/C/E/F  92  20  80  81  komut 1000/ 150  yon   +998 rota   +969 hata  +29  rota  1701 mm
  +24119 ms T        D/C/E/F  89  68  77  78  komut 1000/ 150  yon  +1002  (ROTADAN KOPUK)
  +24130 ms T        D/C/E/F  91  83  54  80  komut 1000/ 150  yon  +1004  (ROTADAN KOPUK)
  +24140 ms T        D/C/E/F  90  85  11  79  komut 1000/ 265  yon  +1006  (ROTADAN KOPUK)
  +24152 ms T        D/C/E/F  93  87   0  83  komut 1000/ 330  yon  +1008  (ROTADAN KOPUK)
  +24162 ms T        D/C/E/F  94  89   7  82  komut 1000/ 529  yon  +1008  (ROTADAN KOPUK)
  +24173 ms T        D/C/E/F  89  91  24  88  komut 1000/ 705  yon  +1009  (ROTADAN KOPUK)
  +24185 ms T        D/C/E/F  94  89  51  80  komut 1000/ 888  yon  +1009  (ROTADAN KOPUK)
  +24196 ms T        D/C/E/F  91  88  59  88  komut 1000/ 941  yon  +1008  (ROTADAN KOPUK)
  +24206 ms T        D/C/E/F  95  92  57  85  komut 1000/ 933  yon  +1008  (ROTADAN KOPUK)
  +24218 ms T        D/C/E/F  89  89  55  89  komut  980/ 979  yon  +1007  (ROTADAN KOPUK)
  +24231 ms T        D/C/E/F  94  91  45  79  komut 1000/ 835  yon  +1005  (ROTADAN KOPUK)
  +24242 ms T        D/C/E/F  91  94  23  87  komut 1000/ 712  yon  +1005  (ROTADAN KOPUK)
  +24253 ms T        D/C/E/F  92  93  17  83  komut 1000/ 713  yon  +1004  (ROTADAN KOPUK)
  +24263 ms T        D/C/E/F  94  93  16  86  komut 1000/ 718  yon  +1003  (ROTADAN KOPUK)
  +24274 ms T        D/C/E/F  95  93  13  85  komut 1000/ 707  yon  +1003  (ROTADAN KOPUK)
  +24285 ms T        D/C/E/F  93  93  11  85  komut 1000/ 708  yon  +1002 rota  +1005 hata   -3  rota  2139 mm
  +24298 ms T        D/C/E/F  95  93   8  85  komut 1000/ 696  yon  +1001 rota  +1002 hata   -0  rota  2148 mm
  +24309 ms T        D/C/E/F  95  93   2  86  komut 1000/ 660  yon  +1001 rota  +1000 hata   +0  rota  2152 mm
  +24321 ms T        D/C/E/F  95  90   1  87  komut 1000/ 695  yon  +1000 rota   +999 hata   +0  rota  2155 mm
  +24333 ms T        D/C/E/F  95  90   0  88  komut 1000/ 695  yon   +999 rota   +998 hata   +1  rota  2160 mm
  +24344 ms T        D/C/E/F  95  89   0  87  komut 1000/ 713  yon   +998 rota   +998 hata   +1  rota  2163 mm
  +24356 ms T        D/C/E/F  93  86   3  87  komut 1000/ 747  yon   +997 rota   +996 hata   +1  rota  2171 mm
  +24377 ms T        D/C/E/F  95  87  13  87  komut 1000/ 792  yon   +997 rota   +995 hata   +1  rota  2174 mm
  +24389 ms T        D/C/E/F  91  82  56  84  komut  889/1000  yon   +994 rota   +994 hata   +1  rota  2195 mm
  +24400 ms T        D/C/E/F  90  82  72  84  komut  861/1000  yon   +993 rota   +993 hata   -0  rota  2202 mm
  +24410 ms T        D/C/E/F  90  79  81  83  komut  829/1000  yon   +993 rota   +993 hata   -0  rota  2209 mm
  +24423 ms T        D/C/E/F  91  73  83  83  komut  881/1000  yon   +992 rota   +992 hata   -0  rota  2216 mm
  +24434 ms T        D/C/E/F  93  63  84  83  komut  813/1000  yon   +992 rota   +991 hata   +0  rota  2226 mm
  +24444 ms T        D/C/E/F  93  55  83  85  komut  822/1000  yon   +991 rota   +990 hata   +1  rota  2232 mm
  +24456 ms T        D/C/E/F  95  44  82  83  komut  794/1000  yon   +991 rota   +989 hata   +2  rota  2241 mm
  +24468 ms T        D/C/E/F  95  32  81  84  komut  777/1000  yon   +991 rota   +989 hata   +3  rota  2249 mm
  +24480 ms T        D/C/E/F  93  30  81  84  komut  789/1000  yon   +991 rota   +989 hata   +3  rota  2257 mm
  +24490 ms T        D/C/E/F  92  29  81  83  komut  795/1000  yon   +992 rota   +990 hata   +2  rota  2266 mm
  +24503 ms T        D/C/E/F  90  31  81  85  komut  825/1000  yon   +992 rota   +992 hata   +1  rota  2275 mm
  +24514 ms T        D/C/E/F  92  35  80  83  komut  865/1000  yon   +993 rota   +994 hata   -1  rota  2283 mm
  +24526 ms T        D/C/E/F  92  47  80  84  komut  924/1000  yon   +993 rota   +996 hata   -3  rota  2292 mm
  +24538 ms T        D/C/E/F  92  55  78  84  komut  983/ 976  yon   +994 rota   +998 hata   -4  rota  2300 mm
  +24550 ms T        D/C/E/F  93  64  80  85  komut 1000/ 934  yon   +995 rota   +999 hata   -4  rota  2309 mm
  +24561 ms T        D/C/E/F  95  73  81  85  komut 1000/ 904  yon   +996 rota   +998 hata   -3  rota  2316 mm
  +24573 ms T        D/C/E/F  92  78  81  86  komut 1000/ 930  yon   +996 rota   +998 hata   -1  rota  2323 mm
  +24585 ms T        D/C/E/F  91  84  81  86  komut  996/ 963  yon   +996 rota   +996 hata   +0  rota  2333 mm
  +24596 ms T        D/C/E/F  90  82  79  87  komut  988/ 971  yon   +996 rota   +995 hata   +1  rota  2342 mm
  +24607 ms T        D/C/E/F  89  85  78  86  komut 1000/ 945  yon   +996 rota   +994 hata   +2  rota  2352 mm
  +24619 ms T        D/C/E/F  91  87  78  85  komut 1000/ 920  yon   +996 rota   +994 hata   +3  rota  2359 mm
  +24631 ms T        D/C/E/F  91  89  78  86  komut 1000/ 927  yon   +996 rota   +994 hata   +3  rota  2369 mm
  +24642 ms T        D/C/E/F  92  88  77  85  komut 1000/ 940  yon   +996 rota   +994 hata   +3  rota  2377 mm
  +24654 ms T        D/C/E/F  93  90  77  86  komut 1000/ 936  yon   +996 rota   +994 hata   +3  rota  2386 mm
  +24665 ms T        D/C/E/F  93  91  76  86  komut 1000/ 922  yon   +996 rota   +994 hata   +3  rota  2395 mm
  +24676 ms T        D/C/E/F  92  91  77  87  komut 1000/ 935  yon   +996 rota   +994 hata   +2  rota  2403 mm
  +24689 ms T        D/C/E/F  91  90  78  86  komut 1000/ 949  yon   +996 rota   +994 hata   +2  rota  2413 mm
  +24700 ms T        D/C/E/F  91  89  81  86  komut  990/ 969  yon   +996 rota   +994 hata   +2  rota  2422 mm
  +24714 ms T        D/C/E/F  91  89  85  87  komut  959/1000  yon   +996 rota   +994 hata   +2  rota  2432 mm
  +24725 ms T        D/C/E/F  93  87  87  85  komut  948/1000  yon   +996 rota   +994 hata   +2  rota  2441 mm
  +24737 ms T        D/C/E/F  93  83  88  86  komut  970/ 989  yon   +995 rota   +994 hata   +2  rota  2449 mm
  +24749 ms T        D/C/E/F  93  83  89  85  komut  937/1000  yon   +995 rota   +994 hata   +2  rota  2462 mm
  +24761 ms T        D/C/E/F  89  75  90  84  komut  908/1000  yon   +995 rota   +994 hata   +2  rota  2470 mm
  +24772 ms T        D/C/E/F  92  71  89  85  komut  889/1000  yon   +995 rota   +994 hata   +2  rota  2479 mm
  +24784 ms T        D/C/E/F  92  68  90  85  komut  892/1000  yon   +995 rota   +994 hata   +2  rota  2487 mm
  +24795 ms T        D/C/E/F  93  61  91  87  komut  858/1000  yon   +995 rota   +994 hata   +2  rota  2497 mm
  +24806 ms T        D/C/E/F  94  57  90  85  komut  836/1000  yon   +996 rota   +994 hata   +2  rota  2504 mm
  +24818 ms T        D/C/E/F  95  45  89  86  komut  795/1000  yon   +996 rota   +994 hata   +2  rota  2514 mm
  +24829 ms T        D/C/E/F  94  37  89  85  komut  778/1000  yon   +996 rota   +993 hata   +3  rota  2523 mm
  +24839 ms T        D/C/E/F  94  30  89  85  komut  744/1000  yon   +996 rota   +992 hata   +5  rota  2530 mm
  +24850 ms T        D/C/E/F  94  22  90  85  komut  720/1000  yon   +997 rota   +990 hata   +7  rota  2539 mm
  +24862 ms T        D/C/E/F  82  13  88  85  komut  698/1000  yon   +997 rota   +989 hata   +8  rota  2546 mm
  +24874 ms T        D/C/E/F  66   3  88  85  komut  624/1000  yon   +998 rota   +987 hata  +11  rota  2558 mm
  +24886 ms T        D/C/E/F  72   0  87  85  komut  614/1000  yon   +998 rota   +986 hata  +12  rota  2564 mm
  +24896 ms T        D/C/E/F  82   0  87  86  komut  688/1000  yon   +999 rota   +985 hata  +13  rota  2573 mm
  +24906 ms T        D/C/E/F  90  16  86  86  komut  793/1000  yon   +999 rota   +986 hata  +14  rota  2578 mm
  +24918 ms T        D/C/E/F  85  34  85  87  komut  920/1000  yon  +1000 rota   +986 hata  +14  rota  2587 mm
  +24929 ms T        D/C/E/F  56  55  84  87  komut  962/ 997  yon  +1001 rota   +988 hata  +13  rota  2593 mm
  +24933 ms SOL_BAS  D/C/E/F  25  55  85  87  komut -1000/1000  yon  +1002 rota   +990 hata  +12  rota  2597 mm
  +24944 ms SOL      D/C/E/F   1  72  81  85  komut -1000/1000  yon  +1003 rota   +994 hata   +8  rota  2606 mm
  +24954 ms SOL      D/C/E/F   0  79  81  84  komut -1000/1000  yon  +1004 rota   +998 hata   +6  rota  2613 mm
  +24964 ms SOL      D/C/E/F  14  81  83  85  komut -1000/1000  yon  +1005 rota  +1000 hata   +4  rota  2619 mm
  +24974 ms SOL      D/C/E/F  44  82  83  87  komut -1000/1000  yon  +1006 rota  +1002 hata   +3  rota  2624 mm
  +24985 ms SOL      D/C/E/F  74  83  84  85  komut    0/1000  yon  +1007 rota  +1003 hata   +4  rota  2628 mm
  +24995 ms SOL      D/C/E/F  97  85  86  87  komut    0/1000  yon  +1009 rota  +1004 hata   +5  rota  2632 mm
  +25005 ms SOL      D/C/E/F 100  85  87  88  komut    0/1000  yon  +1011 rota  +1004 hata   +7  rota  2632 mm
  +25017 ms SOL      D/C/E/F  97  86  85  87  komut    0/1000  yon  +1014 rota  +1005 hata   +9  rota  2632 mm
  +25029 ms SOL      D/C/E/F 100  91  86  85  komut    0/1000  yon  +1017 rota  +1004 hata  +13  rota  2637 mm
  +25039 ms SOL      D/C/E/F  99  91  87  86  komut    0/1000  yon  +1019 rota  +1002 hata  +17  rota  2642 mm
  +25050 ms SOL      D/C/E/F  94  90  85  87  komut    0/1000  yon  +1022 rota  +1002 hata  +20  rota  2645 mm
  +25061 ms SOL      D/C/E/F  97  91  87  86  komut    0/1000  yon  +1025 rota  +1000 hata  +24  rota  2650 mm
  +25071 ms SOL      D/C/E/F  82  93  88  91  komut    0/1000  yon  +1027 rota  +1000 hata  +27  rota  2653 mm
  +25081 ms SOL      D/C/E/F  69  90  86  83  komut    0/1000  yon  +1030 rota  +1000 hata  +30  rota  2656 mm
  +25091 ms SOL      D/C/E/F  43  92  91  89  komut    0/1000  yon  +1033 rota  +1002 hata  +30  rota  2656 mm
  +25101 ms SOL      D/C/E/F  25  91  89  85  komut    0/1000  yon  +1036  (ROTADAN KOPUK)
  +25113 ms SOL      D/C/E/F   5  93  92  84  komut    0/1000  yon  +1039  (ROTADAN KOPUK)
  +25123 ms SOL      D/C/E/F   0  94  91  84  komut    0/1000  yon  +1041  (ROTADAN KOPUK)
  +25136 ms SOL      D/C/E/F   8  92  92  85  komut    0/1000  yon  +1046  (ROTADAN KOPUK)
  +25147 ms SOL      D/C/E/F  38  84  91  81  komut    0/1000  yon  +1049  (ROTADAN KOPUK)
  +25169 ms SOL      D/C/E/F  90  39  92  81  komut    0/1000  yon  +1051  (ROTADAN KOPUK)
  +25171 ms SOL      D/C/E/F  90  39  92  81  komut    0/1000  yon  +1051  (ROTADAN KOPUK)
  +25184 ms SOL_BIT  D/C/E/F  91   0  91  80  komut 1000/ 150  yon  +1060  (ROTADAN KOPUK)
  +25194 ms T        D/C/E/F  88   5  90  80  komut 1000/ 150  yon  +1063  (ROTADAN KOPUK)
  +25204 ms T        D/C/E/F  90  32  88  80  komut 1000/ 150  yon  +1066  (ROTADAN KOPUK)
  +25216 ms T        D/C/E/F  96  69  90  85  komut 1000/ 150  yon  +1068  (ROTADAN KOPUK)
  +25229 ms T        D/C/E/F  93  88  79  90  komut 1000/ 631  yon  +1070  (ROTADAN KOPUK)
  +25239 ms T        D/C/E/F  92  91  53  87  komut 1000/ 624  yon  +1071  (ROTADAN KOPUK)
  +25250 ms T        D/C/E/F  94  91  51  89  komut 1000/ 726  yon  +1072  (ROTADAN KOPUK)
  +25261 ms T        D/C/E/F  92  90  55  90  komut 1000/ 867  yon  +1072  (ROTADAN KOPUK)
  +25271 ms T        D/C/E/F  95  88  66  86  komut  997/ 962  yon  +1071  (ROTADAN KOPUK)
  +25284 ms T        D/C/E/F  92  87  78  94  komut  908/1000  yon  +1071  (ROTADAN KOPUK)
  +25295 ms T        D/C/E/F  92  83  85  82  komut  858/1000  yon  +1070  (ROTADAN KOPUK)
  +25306 ms T        D/C/E/F  90  73  89  84  komut  816/1000  yon  +1070  (ROTADAN KOPUK)
  +25318 ms T        D/C/E/F  95  48  90  83  komut  734/1000  yon  +1069  (ROTADAN KOPUK)
  +25329 ms T        D/C/E/F  98  12  92  86  komut  580/1000  yon  +1069  (ROTADAN KOPUK)
  +25340 ms T        D/C/E/F  99   1  88  83  komut  571/1000  yon  +1069  (ROTADAN KOPUK)
  +25351 ms T        D/C/E/F  98   0  90  86  komut  613/1000  yon  +1069  (ROTADAN KOPUK)
  +25361 ms T        D/C/E/F  94   0  87  84  komut  666/1000  yon  +1070  (ROTADAN KOPUK)
  +25372 ms T        D/C/E/F 100   0  88  86  komut  674/1000  yon  +1070  (ROTADAN KOPUK)
  +25384 ms T        D/C/E/F  94   1  87  86  komut  709/1000  yon  +1071  (ROTADAN KOPUK)
  +25396 ms T        D/C/E/F  97   1  87  85  komut  713/1000  yon  +1072  (ROTADAN KOPUK)
  +25408 ms T        D/C/E/F  95   1  83  86  komut  745/1000  yon  +1073  (ROTADAN KOPUK)
  +25418 ms T        D/C/E/F  97   1  85  84  komut  730/1000  yon  +1074  (ROTADAN KOPUK)
  +25428 ms T        D/C/E/F  95   0  86  86  komut  733/1000  yon  +1074  (ROTADAN KOPUK)
  +25440 ms T        D/C/E/F  98   0  83  86  komut  747/1000  yon  +1076  (ROTADAN KOPUK)
  +25450 ms T        D/C/E/F  97   0  85  84  komut  747/1000  yon  +1076  (ROTADAN KOPUK)
  +25460 ms T        D/C/E/F  96   0  82  84  komut  766/1000  yon  +1077  (ROTADAN KOPUK)
  +25471 ms T        D/C/E/F  96   0  83  85  komut  757/1000  yon  +1078  (ROTADAN KOPUK)
  +25482 ms T        D/C/E/F  96   0  83  84  komut  741/1000  yon  +1079  (ROTADAN KOPUK)
  +25494 ms T        D/C/E/F  93   0  86  87  komut  723/1000  yon  +1080  (ROTADAN KOPUK)
  +25505 ms T        D/C/E/F  93   3  83  85  komut  750/1000  yon  +1081  (ROTADAN KOPUK)
  +25516 ms T        D/C/E/F  95   9  84  87  komut  771/1000  yon  +1082  (ROTADAN KOPUK)
  +25526 ms T        D/C/E/F  91  16  84  86  komut  800/1000  yon  +1083  (ROTADAN KOPUK)
  +25536 ms T        D/C/E/F  93  23  86  84  komut  815/1000  yon  +1084  (ROTADAN KOPUK)
  +25546 ms T        D/C/E/F  93  28  87  85  komut  845/1000  yon  +1084  (ROTADAN KOPUK)
  +25557 ms T        D/C/E/F  94  37  87  83  komut  874/1000  yon  +1085  (ROTADAN KOPUK)
  +25567 ms T        D/C/E/F  94  47  88  85  komut  919/1000  yon  +1086  (ROTADAN KOPUK)
  +25577 ms T        D/C/E/F  94  60  89  84  komut  967/ 992  yon  +1086  (ROTADAN KOPUK)
  +25588 ms T        D/C/E/F  92  69  89  85  komut 1000/ 953  yon  +1087  (ROTADAN KOPUK)
  +25600 ms T        D/C/E/F  93  78  89  84  komut 1000/ 926  yon  +1088  (ROTADAN KOPUK)
  +25610 ms T        D/C/E/F  92  84  90  86  komut 1000/ 946  yon  +1088  (ROTADAN KOPUK)
  +25620 ms T        D/C/E/F  93  87  88  87  komut 1000/ 931  yon  +1089  (ROTADAN KOPUK)
  +25631 ms T        D/C/E/F  93  89  86  86  komut 1000/ 954  yon  +1089  (ROTADAN KOPUK)
  +25642 ms T        D/C/E/F  94  91  81  88  komut 1000/ 911  yon  +1089  (ROTADAN KOPUK)
  +25652 ms T        D/C/E/F  95  92  79  88  komut 1000/ 905  yon  +1089  (ROTADAN KOPUK)
  +25663 ms T        D/C/E/F  96  92  77  86  komut 1000/ 901  yon  +1089  (ROTADAN KOPUK)
  +25674 ms T        D/C/E/F  97  92  74  86  komut 1000/ 899  yon  +1089  (ROTADAN KOPUK)
  +25687 ms T        D/C/E/F  95  94  74  85  komut 1000/ 902  yon  +1089  (ROTADAN KOPUK)
  +25697 ms T        D/C/E/F  96  92  71  86  komut 1000/ 900  yon  +1089  (ROTADAN KOPUK)
  +25709 ms T        D/C/E/F  96  93  74  86  komut 1000/ 923  yon  +1089  (ROTADAN KOPUK)
  +25719 ms T        D/C/E/F  95  92  76  85  komut 1000/ 949  yon  +1089  (ROTADAN KOPUK)
  +25730 ms T        D/C/E/F  96  92  78  85  komut 1000/ 958  yon  +1088  (ROTADAN KOPUK)
  +25741 ms T        D/C/E/F  96  90  79  86  komut  987/ 972  yon  +1088  (ROTADAN KOPUK)
  +25752 ms T        D/C/E/F  96  89  80  85  komut  982/ 977  yon  +1088  (ROTADAN KOPUK)
  +25763 ms T        D/C/E/F  95  89  83  87  komut  967/ 992  yon  +1088  (ROTADAN KOPUK)
  +25775 ms T        D/C/E/F  95  87  84  84  komut  957/1000  yon  +1087  (ROTADAN KOPUK)
  +25786 ms T        D/C/E/F  96  85  86  86  komut  979/ 980  yon  +1087  (ROTADAN KOPUK)
  +25798 ms T        D/C/E/F  95  84  84  86  komut  981/ 978  yon  +1087  (ROTADAN KOPUK)
  +25809 ms T        D/C/E/F  95  83  83  85  komut  986/ 973  yon  +1087  (ROTADAN KOPUK)
  +25820 ms T        D/C/E/F  95  80  82  87  komut  986/ 973  yon  +1087  (ROTADAN KOPUK)
  +25830 ms T        D/C/E/F  93  79  81  85  komut  980/ 979  yon  +1087  (ROTADAN KOPUK)
  +25843 ms T        D/C/E/F  93  80  80  85  komut  975/ 984  yon  +1087  (ROTADAN KOPUK)
  +25853 ms T        D/C/E/F  93  80  79  84  komut  984/ 975  yon  +1087  (ROTADAN KOPUK)
  +25864 ms T        D/C/E/F  93  79  81  84  komut  988/ 971  yon  +1087  (ROTADAN KOPUK)
  +25875 ms T        D/C/E/F  92  79  79  84  komut  981/ 978  yon  +1087  (ROTADAN KOPUK)
  +25886 ms T        D/C/E/F  92  76  80  84  komut  975/ 984  yon  +1087  (ROTADAN KOPUK)
  +25898 ms T        D/C/E/F  94  79  82  84  komut  975/ 984  yon  +1087  (ROTADAN KOPUK)
  +25909 ms T        D/C/E/F  91  80  81  86  komut  958/1000  yon  +1087  (ROTADAN KOPUK)
  +25919 ms T        D/C/E/F  94  80  82  84  komut  942/1000  yon  +1087  (ROTADAN KOPUK)
  +25931 ms T        D/C/E/F  94  77  84  86  komut  908/1000  yon  +1087  (ROTADAN KOPUK)
  +25942 ms T        D/C/E/F  91  78  83  86  komut  936/1000  yon  +1087  (ROTADAN KOPUK)
  +25953 ms T        D/C/E/F  93  77  85  87  komut  929/1000  yon  +1086  (ROTADAN KOPUK)
  +25963 ms T        D/C/E/F  97  79  86  90  komut  951/1000  yon  +1086  (ROTADAN KOPUK)
  +25973 ms T        D/C/E/F 100  81  94  97  komut  971/ 988  yon  +1086  (ROTADAN KOPUK)
  +26002 ms T        D/C/E/F 100 100 100 100  komut 1000/ 944  yon  +1087  (ROTADAN KOPUK)
  +26014 ms T        D/C/E/F 100 100 100 100  komut 1000/ 872  yon  +1088  (ROTADAN KOPUK)
  +26025 ms T        D/C/E/F 100 100 100 100  komut 1000/ 883  yon  +1088  (ROTADAN KOPUK)
  +26036 ms T        D/C/E/F 100 100 100 100  komut 1000/ 889  yon  +1089  (ROTADAN KOPUK)
  +26047 ms T        D/C/E/F 100 100  94 100  komut 1000/ 870  yon  +1090  (ROTADAN KOPUK)
  +26057 ms T        D/C/E/F 100  82  68  54  komut 1000/ 735  yon  +1090  (ROTADAN KOPUK)
  +26068 ms T        D/C/E/F  85  57  47  36  komut 1000/ 759  yon  +1091  (ROTADAN KOPUK)
  +26075 ms SAG_BAS  D/C/E/F  54  39  31  22  komut 1000/-1000  yon  +1091  (ROTADAN KOPUK)
  +26083 ms SAG_BIT  D/C/E/F  35  26  18  22  komut  960/ 960  yon  +1091  (ROTADAN KOPUK)
  +26093 ms K        D/C/E/F  23  18  13  10  komut  960/ 960  yon  +1092  (ROTADAN KOPUK)
  +26103 ms K        D/C/E/F  15  12   8   3  komut  960/ 960  yon  +1092  (ROTADAN KOPUK)
  +26113 ms K        D/C/E/F  11   7   4   0  komut  960/ 960  yon  +1092  (ROTADAN KOPUK)
  +26123 ms K        D/C/E/F   6   2   1   0  komut  960/ 960  yon  +1092  (ROTADAN KOPUK)
  +26133 ms T        D/C/E/F   3   0   0   0  komut  962/ 997  yon  +1092  (ROTADAN KOPUK)
  +26146 ms T        D/C/E/F   0   0   0   0  komut  960/ 999  yon  +1092  (ROTADAN KOPUK)
  +26157 ms T        D/C/E/F   0   0   0   0  komut  967/ 992  yon  +1092  (ROTADAN KOPUK)
  +26169 ms T        D/C/E/F   0   0   0   0  komut  982/ 977  yon  +1092  (ROTADAN KOPUK)
  +26179 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon  +1092  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.51 | SOL |  +89 |  412 | 1 R90S (-8) | TERS | 25/42/81/77
  2.77 | SAG |  -76 |  324 | 6 GAP (+48) | duzeltme | 90/90/41/18
  3.46 | SAG |  -76 |  338 | 5 R90C (-18) | kose | 91/82/66/31
  4.64 | SOL |  +79 |  346 | 7 R90C (-141) | TERS | 25/73/93/80
  5.81 | SOL |  +76 |  336 | 7 R90C (+205) | TERS | 24/30/83/86
  6.46 | SOL |  +49 |  244 | 6 GAP (+272) | duzeltme | 13/12/91/85
  7.24 | SAG |  -52 |  268 | 5 R90C (+72) | kose | 89/67/54/14
  7.90 | SAG |  -96 |  438 | 9 L90C (-57) | TERS | 93/87/68/6
  8.56 | SOL |  +86 |  387 | 8 L90C (-129) | kose | 31/82/84/87
  9.81 | SOL | +132 |  525 | 6 GAP (-32) | duzeltme | 24/81/86/81
 10.78 | SAG |  -91 |  404 | 3 L60S (+98) | TERS | 92/86/69/28
 11.58 | SOL |  +94 |  409 | 2 L90S (+36) | kose | 0/87/85/81
 12.20 | SAG | -100 |  476 | - | kopukken | 96/90/94/33
 13.20 | SOL |  +33 |  178 | 5 R90C (+96) | TERS | 21/59/83/85
 13.78 | SOL |  +90 |  402 | 4 R60S (+114) | TERS | 5/73/78/85
 14.44 | SOL |   -0 |   10 | - | duzeltme | 4/76/72/84
 15.00 | SOL |  +72 |  299 | 2 L90S (-32) | kose | 9/32/92/85
 15.70 | SOL |  +75 |  343 | 3 L60S (-20) | kose | 18/39/83/83
 16.40 | SOL |  +68 |  297 | - | duzeltme | 15/87/93/85
 17.09 | SOL |   +0 |    8 | 1 R90S (-58) | ters_kipirti | 27/66/64/53
 17.59 | SAG |  -83 |  378 | 34 R90S (+261) | kose | 91/81/63/29
 18.26 | SOL |  +66 |  298 | 1 R90S (+93) | TERS | 23/46/95/85
 18.78 | SOL |  +56 |  250 | 1 R90S (+8) | TERS | 32/79/91/80
 19.32 | SOL |  +28 |  195 | - | kopukken | 33/81/87/86
 19.92 | SOL |  +81 |  376 | 2 L90S (-21) | kose | 26/75/77/84
 20.72 | SAG |  -93 |  422 | 3 L60S (-4) | TERS | 89/82/38/2
 21.33 | SOL |   +1 |   30 | 6 GAP (+16) | duzeltme | 0/69/84/86
 21.83 | SOL |  +89 |  398 | 6 GAP (+345) | duzeltme | 33/85/83/83
 22.57 | SOL |  +90 |  411 | 7 R90C (+204) | TERS | 11/69/88/74
 23.27 | SOL | +100 |  464 | 6 GAP (+300) | duzeltme | 0/57/83/85
 23.97 | SAG |  -24 |  203 | 5 R90C (-80) | kose | 97/91/96/23
 24.74 | SOL |  +87 |  394 | 4 R60S (+56) | TERS | 16/64/84/82
 25.97 | SOL |  +58 |  251 | 7 R90C (-143) | TERS | 25/55/85/87
 27.11 | SAG |   +0 |    8 | - | kopukken | 54/39/31/22

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.51 | Sol | 25 | 42 | Keskin | üst kenar sonu köşesi |
| 2 | 2.77 | Sağ | 18 | 41 | Keskin | kesikli bölüm |
| 3 | 3.46 | Sağ | 31 | 66 | Yay | sağ üst yuvarlak köşe |
| 4 | 4.64 | Sol | 25 | 73 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.81 | Sol | 24 | 30 | Keskin | kesikli bölümün alt köşesi |
| 6 | 6.46 | Sol | 13 | 12 | Keskin | kesikli bölüm |
| 7 | 7.24 | Sağ | 14 | 54 | Yay | sağ üst yuvarlak köşe |
| 8 | 7.90 | Sağ | 6 | 68 | Yay | S viraj 2 |
| 9 | 8.56 | Sol | 31 | 82 | Yay | S viraj 1 |
| 10 | 9.81 | Sol | 24 | 81 | Yay | kesikli bölüm |
| 11 | 10.78 | Sağ | 28 | 69 | Yay | çapraz başlangıcı |
| 12 | 11.58 | Sol | 0 | 87 | Yay | iç basamak |
| 13 | 12.20 | Sağ | 33 | 94 | Yay | Konum belirsiz |
| 14 | 13.20 | Sol | 21 | 59 | Yay | sağ üst yuvarlak köşe |
| 15 | 13.78 | Sol | 5 | 73 | Yay | çapraz sonu |
| 16 | 14.44 | Sol | 4 | 76 | Yay | çapraz başlangıcı ile çapraz sonu arası |
| 17 | 15.00 | Sol | 9 | 32 | Keskin | iç basamak |
| 18 | 15.70 | Sol | 18 | 39 | Keskin | çapraz başlangıcı |
| 19 | 16.40 | Sol | 15 | 87 | Yay | çapraz başlangıcı ile çapraz sonu arası |
| 20 | 17.09 | Sol | 27 | 66 | Yay | üst kenar sonu köşesi |
| 21 | 17.59 | Sağ | 29 | 63 | Yay | sol üst köşe (bitişten önce) |
| 22 | 18.26 | Sol | 23 | 46 | Keskin | üst kenar sonu köşesi |
| 23 | 18.78 | Sol | 32 | 79 | Yay | üst kenar sonu köşesi |
| 24 | 19.32 | Sol | 33 | 81 | Yay | Konum belirsiz |
| 25 | 19.92 | Sol | 26 | 75 | Yay | iç basamak |
| 26 | 20.72 | Sağ | 2 | 38 | Keskin | çapraz başlangıcı |
| 27 | 21.33 | Sol | 0 | 69 | Yay | kesikli bölüm |
| 28 | 21.83 | Sol | 33 | 85 | Yay | kesikli bölüm |
| 29 | 22.57 | Sol | 11 | 69 | Yay | kesikli bölümün alt köşesi |
| 30 | 23.27 | Sol | 0 | 57 | Yay | kesikli bölüm |
| 31 | 23.97 | Sağ | 23 | 96 | Yay | sağ üst yuvarlak köşe |
| 32 | 24.74 | Sol | 16 | 64 | Yay | çapraz sonu |
| 33 | 25.97 | Sol | 25 | 55 | Yay | kesikli bölümün alt köşesi |
| 34 | 27.11 | Sağ | 22 | 31 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.06 | Sağ | 73 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.09 | 0.09 | Sağ | 73 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 1.43 | 1.44 | Sol | 63 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.46 | 1.47 | Sol | 59 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.47 | 1.48 | Sağ | 45 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 25 | altı | üst kenar sonu köşesi | 1.51 sn dönüş başladı (okuma 25), 89° / 412 ms, keskin köşe |
| 1.52 | 1.53 | Sağ | 70 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.53 | 1.54 | Sol | 21 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.55 | 1.55 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.57 | 1.57 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.85 | 1.85 | Sol | 49 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 1.88 | 1.88 | Sol | 49 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 1.93 | 1.94 | Sol | 56 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 2.70 | 2.73 | Sağ | 64 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 2.77 | 2.77 | Sağ | 18 | altı | kesikli bölüm | 2.77 sn dönüş başladı (okuma 18), 76° / 324 ms |
| 2.79 | 2.81 | Sağ | 15 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 2.83 | 2.84 | Sol | 72 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 3.01 | 3.01 | Sağ | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.04 | 3.06 | Sağ | 17 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.40 | 3.42 | Sağ | 59 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 3.45 | 3.46 | Sağ | 31 | altı | sağ üst yuvarlak köşe | 3.46 sn dönüş başladı (okuma 31), 76° / 338 ms |
| 3.49 | 3.50 | Sağ | 24 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 3.72 | 3.73 | Sağ | 15 | altı | kesikli bölüm | Yeni dönüş yok |
| 3.76 | 3.76 | Sağ | 43 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 4.64 | 4.64 | Sol | 25 | altı | kesikli bölümün alt köşesi | 4.64 sn dönüş başladı (okuma 25), 79° / 346 ms |
| 4.66 | 4.67 | Sol | 15 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.91 | 4.92 | Sol | 12 | altı | Konum belirsiz | Yeni dönüş yok |
| 4.94 | 4.95 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 5.75 | 5.75 | Sol | 70 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.81 | 5.81 | Sol | 24 | altı | kesikli bölümün alt köşesi | 5.81 sn dönüş başladı (okuma 24), 76° / 336 ms |
| 5.83 | 5.84 | Sol | 22 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.08 | 6.08 | Sol | 42 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 6.45 | 6.46 | Sol | 13 | altı | kesikli bölüm | 6.46 sn dönüş başladı (okuma 13), 49° / 244 ms |
| 6.49 | 6.51 | Sol | 13 | altı | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.60 | 6.61 | Sol | 29 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.65 | 6.66 | Sol | 24 | altı | kesikli bölüm | Yeni dönüş yok |
| 7.23 | 7.24 | Sağ | 14 | altı | sağ üst yuvarlak köşe | 7.24 sn dönüş başladı (okuma 14), 52° / 268 ms |
| 7.27 | 7.28 | Sağ | 37 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 7.41 | 7.42 | Sağ | 23 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 7.46 | 7.46 | Sağ | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 7.90 | 7.90 | Sağ | 58 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 7.92 | 7.92 | Sağ | 52 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 8.27 | 8.27 | Sağ | 39 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 8.30 | 8.30 | Sağ | 56 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 8.55 | 8.57 | Sol | 15 | altı | S viraj 1 | 8.56 sn dönüş başladı (okuma 31), 86° / 387 ms |
| 8.64 | 8.65 | Sol | 23 | altı | kesikli bölümün alt köşesi ile S viraj 1 arası | Yeni dönüş yok |
| 8.88 | 8.89 | Sol | 34 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 8.92 | 8.93 | Sol | 21 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 9.76 | 9.77 | Sol | 64 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.81 | 9.81 | Sol | 24 | altı | kesikli bölüm | 9.81 sn dönüş başladı (okuma 24), 132° / 525 ms |
| 9.83 | 9.83 | Sol | 28 | altı | kesikli bölüm | Yeni dönüş yok |
| 10.10 | 10.10 | Sol | 74 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 10.26 | 10.27 | Sol | 16 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 10.29 | 10.30 | Sol | 17 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 10.70 | 10.74 | Sağ | 57 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 10.78 | 10.78 | Sağ | 28 | altı | çapraz başlangıcı | 10.78 sn dönüş başladı (okuma 28), 91° / 404 ms, keskin köşe |
| 10.80 | 10.81 | Sağ | 15 | altı | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 11.11 | 11.11 | Sağ | 66 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 11.13 | 11.14 | Sağ | 15 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 11.57 | 11.57 | Sol | 41 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 11.59 | 11.59 | Sol | 21 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 11.92 | 11.92 | Sol | 37 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 11.94 | 11.94 | Sol | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 12.18 | 12.21 | Sağ | 17 | altı | Konum belirsiz | 12.20 sn dönüş başladı (okuma 33), 100° / 476 ms |
| 12.32 | 12.32 | Sağ | 26 | altı | Konum belirsiz | Yeni dönüş yok |
| 12.62 | 12.63 | Sağ | 40 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.66 | 12.67 | Sağ | 22 | altı | Konum belirsiz | Yeni dönüş yok |
| 12.89 | 12.89 | Sol | 71 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.04 | 13.11 | Sağ | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.04 | 13.12 | Sol | 54 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.18 | 13.20 | Sol | 21 | altı | sağ üst yuvarlak köşe | 13.20 sn dönüş başladı (okuma 21), 33° / 178 ms |
| 13.25 | 13.27 | Sol | 10 | altı | kesikli bölüm | Yeni dönüş yok |
| 13.33 | 13.33 | Sol | 13 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 13.39 | 13.39 | Sağ | 73 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 13.73 | 13.74 | Sol | 71 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 13.78 | 13.78 | Sol | 56 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 13.79 | 13.80 | Sol | 11 | altı | çapraz sonu sonrası | Yeni dönüş yok |
| 14.12 | 14.15 | Sol | 20 | altı | çapraz sonu | Yeni dönüş yok |
| 14.43 | 14.43 | Sol | 56 | üstü veya eşit | çapraz başlangıcı ile çapraz sonu arası | Yeni dönüş yok |
| 14.45 | 14.45 | Sağ | 9 | altı | çapraz başlangıcı ile çapraz sonu arası | Yeni dönüş yok |
| 14.46 | 14.46 | Sol | 54 | üstü veya eşit | çapraz başlangıcı ile çapraz sonu arası | Yeni dönüş yok |
| 14.47 | 14.47 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 14.98 | 15.00 | Sol | 9 | altı | iç basamak | 15.00 sn dönüş başladı (okuma 9), 72° / 299 ms, keskin köşe |
| 15.23 | 15.23 | Sol | 71 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.25 | 15.25 | Sol | 38 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.69 | 15.70 | Sol | 18 | altı | çapraz başlangıcı | 15.70 sn dönüş başladı (okuma 18), 75° / 343 ms, keskin köşe |
| 15.71 | 15.72 | Sol | 11 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 15.76 | 15.76 | Sağ | 59 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 15.79 | 15.81 | Sol | 66 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 15.88 | 15.91 | Sol | 63 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 15.97 | 15.98 | Sol | 36 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 15.98 | 15.99 | Sağ | 72 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 16.00 | 16.00 | Sol | 36 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 16.39 | 16.40 | Sol | 15 | altı | çapraz başlangıcı ile çapraz sonu arası | 16.40 sn dönüş başladı (okuma 15), 68° / 297 ms |
| 16.43 | 16.44 | Sol | 23 | altı | çapraz sonu | Yeni dönüş yok |
| 16.47 | 16.48 | Sağ | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 16.61 | 16.61 | Sol | 70 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 16.64 | 16.66 | Sol | 14 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.09 | 17.09 | Sağ | 53 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.09 | 17.09 | Sol | 27 | altı | üst kenar sonu köşesi | 17.09 sn dönüş başladı (okuma 27), 0° / 8 ms, keskin köşe |
| 17.11 | 17.11 | Sol | 34 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.11 | 17.13 | Sağ | 10 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.53 | 17.55 | Sağ | 58 | üstü veya eşit | sol üst köşe (bitişten önce) ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 17.59 | 17.59 | Sağ | 29 | altı | sol üst köşe (bitişten önce) | 17.59 sn dönüş başladı (okuma 29), 83° / 378 ms, keskin köşe |
| 17.62 | 17.63 | Sağ | 34 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 17.88 | 17.88 | Sağ | 43 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.91 | 17.92 | Sağ | 12 | altı | iç basamak | Yeni dönüş yok |
| 18.17 | 18.20 | Sol | 63 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 18.25 | 18.26 | Sol | 23 | altı | üst kenar sonu köşesi | 18.26 sn dönüş başladı (okuma 23), 66° / 298 ms, keskin köşe |
| 18.28 | 18.29 | Sol | 14 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 18.48 | 18.49 | Sol | 12 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.52 | 18.52 | Sol | 44 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.77 | 18.78 | Sol | 32 | altı | üst kenar sonu köşesi | 18.78 sn dönüş başladı (okuma 32), 56° / 250 ms, keskin köşe |
| 18.82 | 18.86 | Sol | 14 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.88 | 18.95 | Sol | 9 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.94 | 18.94 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 19.00 | 19.02 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |
| 19.31 | 19.33 | Sol | 15 | altı | Konum belirsiz | 19.32 sn dönüş başladı (okuma 33), 28° / 195 ms |
| 19.43 | 19.45 | Sol | 12 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 19.92 | 19.92 | Sol | 26 | altı | iç basamak | 19.92 sn dönüş başladı (okuma 26), 81° / 376 ms, keskin köşe |
| 19.94 | 19.94 | Sol | 21 | altı | iç basamak | Yeni dönüş yok |
| 20.24 | 20.24 | Sol | 36 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 20.27 | 20.27 | Sol | 51 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 20.72 | 20.72 | Sağ | 51 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 20.73 | 20.75 | Sağ | 8 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 21.07 | 21.07 | Sağ | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.10 | 21.10 | Sağ | 53 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.32 | 21.32 | Sol | 38 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.35 | 21.35 | Sol | 53 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.36 | 21.36 | Sağ | 46 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.39 | 21.39 | Sağ | 55 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.77 | 21.83 | Sol | 33 | altı | kesikli bölüm | 21.83 sn dönüş başladı (okuma 33), 89° / 398 ms |
| 21.86 | 21.86 | Sol | 55 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 21.89 | 21.92 | Sol | 66 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 22.16 | 22.16 | Sol | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 22.18 | 22.18 | Sol | 45 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 1 arası | Yeni dönüş yok |
| 22.56 | 22.57 | Sol | 11 | altı | kesikli bölümün alt köşesi | 22.57 sn dönüş başladı (okuma 11), 90° / 411 ms |
| 22.57 | 22.58 | Sağ | 72 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 22.59 | 22.59 | Sol | 43 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 22.91 | 22.91 | Sol | 58 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 23.27 | 23.27 | Sol | 42 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 23.28 | 23.29 | Sol | 15 | altı | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 23.68 | 23.68 | Sol | 17 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 23.94 | 23.98 | Sağ | 9 | altı | sağ üst yuvarlak köşe | 23.97 sn dönüş başladı (okuma 23), 24° / 203 ms |
| 24.03 | 24.03 | Sol | 39 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 24.07 | 24.10 | Sağ | 14 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 24.70 | 24.70 | Sol | 73 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 24.74 | 24.74 | Sol | 16 | altı | çapraz sonu | 24.74 sn dönüş başladı (okuma 16), 87° / 394 ms, keskin köşe |
| 24.76 | 24.76 | Sol | 49 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 25.06 | 25.06 | Sol | 56 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 25.10 | 25.10 | Sol | 50 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 25.91 | 25.92 | Sol | 66 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 25.96 | 25.97 | Sol | 25 | altı | kesikli bölümün alt köşesi | 25.97 sn dönüş başladı (okuma 25), 58° / 251 ms |
| 26.00 | 26.02 | Sol | 14 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 26.12 | 26.14 | Sol | 25 | altı | Konum belirsiz | Yeni dönüş yok |
| 26.17 | 26.18 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 27.09 | 27.13 | Sağ | 10 | altı | Konum belirsiz | 27.11 sn dönüş başladı (okuma 22), 0° / 8 ms |
| 27.11 | 27.15 | Sol | 11 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 1.7, 2 L90S 2.1, 3 L60S 2.1, 4 R60S 2.1, 5 R90C 2.1, 6 GAP 2.1, 7 R90C 5.2, 8 L90C 5.2, 9 L90C 7.7

Gorseller:
- docs/analiz/kuzeyking_r3_kosu1/2026-11-26-pb-v25-kosu2_kart.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-26-pb-v25-kosu2_donusler.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-26-pb-v25-kosu2_genel.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-26-pb-v25-kosu2_yon.png
- docs/analiz/kuzeyking_r3_kosu1/2026-11-26-pb-v25-kosu2_olay1.png
