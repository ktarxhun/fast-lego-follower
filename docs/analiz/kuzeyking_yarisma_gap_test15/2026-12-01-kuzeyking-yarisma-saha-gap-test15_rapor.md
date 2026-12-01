# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test15

Kaynak: YOGUN bellek kaydi (2419 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 94, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 26.70 sn.
Son durum: DUR. Donus 30 (kose 27, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.8 sn. Ani teker komut degisimi 117 (4.3/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTADAN_KOPMA, ROTA_ATLAMA  (23.46 - 24.61 sn)
Yer: rota 11240 mm: onceki eleman 19 L90S (384 mm geride), sonraki 17 X (228 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1416 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -84 derece farkli
- geri girdigi yer: rota 12832 mm, eleman 13 X'den 72 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 1672 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -118 ms SAG      D/C/E/F  97 100 100  89  komut  880/   0  yon   +700 rota   +700 hata   +0  rota 11224 mm
     -99 ms SAG      D/C/E/F  95 100 100  94  komut  880/   0  yon   +699 rota   +700 hata   -1  rota 11224 mm
     -86 ms SAG      D/C/E/F  97  99 100  91  komut  880/   0  yon   +693 rota   +688 hata   +5  rota 11231 mm
     -74 ms SAG      D/C/E/F  97  99 100  91  komut  880/   0  yon   +690 rota   +687 hata   +3  rota 11232 mm
     -63 ms SAG      D/C/E/F  97  96 100  91  komut  880/   0  yon   +688 rota   +687 hata   +1  rota 11232 mm
     -53 ms SAG      D/C/E/F  98  95 100  90  komut  880/   0  yon   +685 rota   +686 hata   -1  rota 11232 mm
     -43 ms SAG      D/C/E/F  98  95 100  90  komut  880/   0  yon   +683 rota   +687 hata   -4  rota 11232 mm
     -32 ms SAG      D/C/E/F  98  96 100  90  komut  880/   0  yon   +680 rota   +686 hata   -6  rota 11232 mm
     -22 ms SAG      D/C/E/F  98  94 100  89  komut  880/   0  yon   +678 rota   +683 hata   -5  rota 11234 mm
     -11 ms SAG      D/C/E/F  97  94 100  89  komut  880/   0  yon   +675 rota   +676 hata   -0  rota 11238 mm
      +0 ms SAG      D/C/E/F  99  95 100  90  komut  880/   0  yon   +673 rota   +672 hata   +1  rota 11240 mm
     +11 ms SAG      D/C/E/F  99  94  97  90  komut  880/   0  yon   +670 rota   +672 hata   -2  rota 11240 mm
     +22 ms SAG      D/C/E/F  99  93  98  90  komut  880/   0  yon   +667 rota   +670 hata   -3  rota 11241 mm
     +32 ms SAG      D/C/E/F  99  94  97  90  komut  880/   0  yon   +665 rota   +665 hata   +0  rota 11244 mm
     +42 ms SAG      D/C/E/F  99  95  97  90  komut  880/   0  yon   +663 rota   +660 hata   +3  rota 11247 mm
     +52 ms SAG      D/C/E/F 100  94  97  90  komut  880/   0  yon   +660 rota   +658 hata   +3  rota 11248 mm
     +63 ms SAG      D/C/E/F 100  94  99  91  komut  880/   0  yon   +658 rota   +658 hata   +0  rota 11248 mm
     +74 ms SAG      D/C/E/F 100  95  98  91  komut  880/   0  yon   +656 rota   +658 hata   -2  rota 11248 mm
     +87 ms SAG      D/C/E/F  99  95  99  91  komut  880/   0  yon   +652 rota   +652 hata   +1  rota 11252 mm
     +99 ms SAG      D/C/E/F 100  95  98  90  komut  880/   0  yon   +650 rota   +647 hata   +3  rota 11255 mm
    +109 ms SAG      D/C/E/F  99  97  99  66  komut  880/   0  yon   +647 rota   +643 hata   +4  rota 11259 mm
    +119 ms SAG      D/C/E/F 100  97  98  28  komut  880/   0  yon   +645 rota   +640 hata   +5  rota 11262 mm
    +129 ms SAG      D/C/E/F  99  96  99   1  komut  880/   0  yon   +642 rota   +637 hata   +5  rota 11265 mm
    +139 ms SAG      D/C/E/F  97  97  99   2  komut  880/   0  yon   +640 rota   +635 hata   +4  rota 11268 mm
    +150 ms SAG      D/C/E/F  97  99 100  20  komut  880/   0  yon   +637 rota   +634 hata   +3  rota 11271 mm
    +161 ms SAG      D/C/E/F  97 100 100  61  komut  880/   0  yon   +635 rota   +633 hata   +2  rota 11273 mm
    +171 ms SAG      D/C/E/F  97 100 100  91  komut  880/   0  yon   +632 rota   +632 hata   +0  rota 11276 mm
    +182 ms SAG      D/C/E/F  97 100 100  91  komut  880/   0  yon   +630 rota   +632 hata   -2  rota 11279 mm
    +193 ms SAG      D/C/E/F  97 100  22  91  komut  880/   0  yon   +627 rota   +631 hata   -4  rota 11282 mm
    +195 ms SAG      D/C/E/F  97 100  22  91  komut  880/   0  yon   +627 rota   +631 hata   -4  rota 11282 mm
    +205 ms SAG_BIT  D/C/E/F  97 100   2  90  komut    0/1000  yon   +624 rota   +631 hata   -6  rota 11286 mm
    +218 ms T        D/C/E/F  93 100   2  89  komut    0/1000  yon   +621 rota   +631 hata   -9  rota 11290 mm
    +228 ms T        D/C/E/F  90 100  30  88  komut    0/1000  yon   +619 rota   +630 hata  -11  rota 11292 mm
    +238 ms T        D/C/E/F  80  94  77  90  komut    0/1000  yon   +617 rota   +631 hata  -13  rota 11296 mm
    +248 ms T        D/C/E/F  56  62 100  89  komut    0/1000  yon   +616 rota   +631 hata  -15  rota 11301 mm
    +258 ms T        D/C/E/F  36  28 100  91  komut  220/1000  yon   +615 rota   +631 hata  -16  rota 11303 mm
    +269 ms T        D/C/E/F  13   2 100  91  komut  280/1000  yon   +614 rota   +631 hata  -17  rota 11307 mm
    +282 ms T        D/C/E/F   2   2 100  89  komut  340/1000  yon   +614 rota   +631 hata  -17  rota 11312 mm
    +293 ms T        D/C/E/F   1   3 100  90  komut  357/1000  yon   +614 rota   +631 hata  -17  rota 11316 mm
    +306 ms T        D/C/E/F   2   3 100  91  komut  423/1000  yon   +614 rota   +631 hata  -16  rota 11322 mm
    +318 ms T        D/C/E/F   7   3 100  87  komut  446/1000  yon   +615 rota   +631 hata  -16  rota 11327 mm
    +330 ms T        D/C/E/F  33   1 100  88  komut  535/1000  yon   +616 rota   +631 hata  -14  rota 11334 mm
    +343 ms T        D/C/E/F  47   1  97  83  komut  605/1000  yon   +617 rota   +631 hata  -13  rota 11338 mm
    +355 ms T        D/C/E/F  63   0  71  52  komut  898/ 981  yon   +619 rota   +631 hata  -12  rota 11344 mm
    +365 ms SAG_BAS  D/C/E/F  78   0  39  18  komut  880/-1000  yon   +620 rota   +631 hata  -11  rota 11346 mm
    +375 ms SAG      D/C/E/F  93   1   2   1  komut  880/-1000  yon   +622 rota   +631 hata   -9  rota 11352 mm
    +386 ms SAG      D/C/E/F  91   2   3   0  komut  880/-1000  yon   +623 rota   +631 hata   -8  rota 11357 mm
    +396 ms SAG      D/C/E/F  92  29  25  24  komut  880/-1000  yon   +624 rota   +631 hata   -7  rota 11361 mm
    +406 ms SAG      D/C/E/F  94  50  59  60  komut  880/   0  yon   +625 rota   +631 hata   -6  rota 11365 mm
    +416 ms SAG      D/C/E/F 100  58  94  82  komut  880/   0  yon   +625 rota   +631 hata   -6  rota 11367 mm
    +426 ms SAG      D/C/E/F  98  59 100  90  komut  880/   0  yon   +625 rota   +631 hata   -6  rota 11367 mm
    +436 ms SAG      D/C/E/F  94  54 100  91  komut  880/   0  yon   +625 rota   +631 hata   -6  rota 11370 mm
    +447 ms SAG      D/C/E/F  94  44 100  92  komut  880/   0  yon   +624 rota   +631 hata   -7  rota 11373 mm
    +457 ms SAG      D/C/E/F  95  29 100  92  komut  880/   0  yon   +623 rota   +631 hata   -8  rota 11377 mm
    +468 ms SAG      D/C/E/F  97  16 100  89  komut  880/   0  yon   +622 rota   +631 hata   -9  rota 11380 mm
    +478 ms SAG      D/C/E/F  92   2 100  94  komut  880/   0  yon   +621 rota   +631 hata  -10  rota 11383 mm
    +489 ms SAG      D/C/E/F  98   0 100  93  komut  880/   0  yon   +620 rota   +631 hata  -11  rota 11385 mm
    +501 ms SAG      D/C/E/F  91   0 100  92  komut  880/   0  yon   +618 rota   +631 hata  -13  rota 11388 mm
    +511 ms SAG      D/C/E/F  93  12 100  91  komut  880/   0  yon   +616 rota   +631 hata  -14  rota 11391 mm
    +521 ms SAG      D/C/E/F  92  38 100  95  komut  880/   0  yon   +615 rota   +631 hata  -16  rota 11394 mm
    +532 ms SAG      D/C/E/F  92  73 100  87  komut  880/   0  yon   +613 rota   +630 hata  -17  rota 11396 mm
    +543 ms SAG      D/C/E/F  69  89 100  97  komut  880/   0  yon   +611 rota   +631 hata  -21  rota 11401 mm
    +554 ms SAG      D/C/E/F  27  89  98  90  komut  880/   0  yon   +608 rota   +631 hata  -22  rota 11403 mm
    +565 ms SAG      D/C/E/F   1  90  98  91  komut  880/   0  yon   +606 rota   +631 hata  -25  rota 11407 mm
    +575 ms SAG      D/C/E/F   2  90  99  93  komut  880/   0  yon   +604 rota   +631 hata  -26  rota 11409 mm
    +586 ms SAG      D/C/E/F  40  90  98  90  komut  880/   0  yon   +602 rota   +631 hata  -29  rota 11412 mm
    +599 ms SAG      D/C/E/F  92  90 100  89  komut  880/   0  yon   +599 rota   +631 hata  -32  rota 11416 mm
    +609 ms SAG      D/C/E/F  92  91  99  89  komut  880/   0  yon   +596 rota   +624 hata  -28  rota 11536 mm
    +620 ms SAG      D/C/E/F  93  94  99  89  komut  880/   0  yon   +594 rota   +618 hata  -24  rota 11626 mm
    +631 ms SAG      D/C/E/F  92  95 100  89  komut  880/   0  yon   +592  (ROTADAN KOPUK)
    +642 ms SAG      D/C/E/F  92  98 100  89  komut  880/   0  yon   +589  (ROTADAN KOPUK)
    +653 ms SAG      D/C/E/F  92 100 100  88  komut  880/   0  yon   +587  (ROTADAN KOPUK)
    +664 ms SAG      D/C/E/F  92 100 100  84  komut  880/   0  yon   +584  (ROTADAN KOPUK)
    +675 ms SAG      D/C/E/F  93 100 100  62  komut  880/   0  yon   +581  (ROTADAN KOPUK)
    +686 ms SAG      D/C/E/F  92 100 100  37  komut  880/   0  yon   +579  (ROTADAN KOPUK)
    +697 ms SAG      D/C/E/F  92 100 100  11  komut  880/   0  yon   +576  (ROTADAN KOPUK)
    +707 ms SAG      D/C/E/F  92 100 100   2  komut  880/   0  yon   +574  (ROTADAN KOPUK)
    +717 ms SAG      D/C/E/F  93 100 100   2  komut  880/   0  yon   +572  (ROTADAN KOPUK)
    +729 ms SAG      D/C/E/F  94 100 100  17  komut  880/   0  yon   +569  (ROTADAN KOPUK)
    +739 ms SAG      D/C/E/F  95 100 100  77  komut  880/   0  yon   +567  (ROTADAN KOPUK)
    +749 ms SAG      D/C/E/F  96 100 100  89  komut  880/   0  yon   +565  (ROTADAN KOPUK)
    +760 ms SAG      D/C/E/F  96 100  77  90  komut  880/   0  yon   +562  (ROTADAN KOPUK)
    +769 ms SAG      D/C/E/F  96 100  40  90  komut  880/   0  yon   +560 rota   +541 hata  +19  rota 12857 mm
    +779 ms SAG_BIT  D/C/E/F  94 100   9  88  komut  150/1000  yon   +558 rota   +541 hata  +17  rota 12860 mm
    +799 ms T        D/C/E/F  94 100   9  88  komut  150/1000  yon   +556 rota   +540 hata  +16  rota 12861 mm
    +811 ms T        D/C/E/F  94  98  32  88  komut  150/1000  yon   +551 rota   +540 hata  +11  rota 12869 mm
    +821 ms T        D/C/E/F  95  97  64  88  komut  150/1000  yon   +549 rota   +541 hata   +9  rota 12873 mm
    +831 ms T        D/C/E/F  98  92  90  90  komut  663/ 976  yon   +548 rota   +541 hata   +8  rota 12877 mm
    +843 ms T        D/C/E/F  93  75 100  89  komut  632/1000  yon   +547 rota   +541 hata   +7  rota 12881 mm
    +854 ms T        D/C/E/F 100  64 100  89  komut  683/1000  yon   +547 rota   +541 hata   +6  rota 12887 mm
    +864 ms T        D/C/E/F 100  58 100  88  komut  749/1000  yon   +547 rota   +541 hata   +6  rota 12890 mm
    +876 ms T        D/C/E/F  97  54 100  87  komut  752/1000  yon   +547 rota   +541 hata   +6  rota 12897 mm
    +888 ms T        D/C/E/F  97  60 100  87  komut  846/1000  yon   +547 rota   +541 hata   +7  rota 12902 mm
    +901 ms T        D/C/E/F  90  67 100  89  komut  906/ 973  yon   +548 rota   +541 hata   +7  rota 12908 mm
    +911 ms T        D/C/E/F  97  77  95  86  komut  983/ 896  yon   +548 rota   +541 hata   +8  rota 12914 mm
    +922 ms T        D/C/E/F  91  82  69  89  komut 1000/ 748  yon   +549 rota   +541 hata   +8  rota 12920 mm
    +934 ms T        D/C/E/F  92  85  54  88  komut 1000/ 692  yon   +550 rota   +541 hata   +9  rota 12927 mm
    +944 ms T        D/C/E/F  91  87  38  90  komut 1000/ 637  yon   +550 rota   +541 hata   +9  rota 12934 mm
    +955 ms T        D/C/E/F  91  88  24  89  komut 1000/ 599  yon   +551 rota   +541 hata  +10  rota 12940 mm
    +969 ms T        D/C/E/F  92  88  13  91  komut 1000/ 594  yon   +551 rota   +541 hata  +10  rota 12947 mm
    +981 ms T        D/C/E/F  90  89   2  91  komut 1000/ 556  yon   +551 rota   +541 hata  +10  rota 12955 mm
    +993 ms T        D/C/E/F  90  89   2  91  komut 1000/ 590  yon   +550 rota   +541 hata   +9  rota 12962 mm
   +1005 ms T        D/C/E/F  92  89   2  91  komut 1000/ 605  yon   +550 rota   +541 hata   +9  rota 12969 mm
   +1016 ms T        D/C/E/F  93  90   2  90  komut 1000/ 613  yon   +550 rota   +541 hata   +9  rota 12974 mm
   +1028 ms T        D/C/E/F  94  91   1  89  komut 1000/ 613  yon   +549 rota   +541 hata   +8  rota 12982 mm
   +1040 ms T        D/C/E/F  94  92   1  89  komut 1000/ 621  yon   +549 rota   +541 hata   +7  rota 12989 mm
   +1051 ms T        D/C/E/F  94  94   1  90  komut 1000/ 628  yon   +548 rota   +541 hata   +7  rota 12994 mm
   +1062 ms T        D/C/E/F  95  95   3  89  komut 1000/ 653  yon   +547 rota   +541 hata   +6  rota 13000 mm
   +1075 ms T        D/C/E/F  95  97   7  90  komut 1000/ 678  yon   +546 rota   +541 hata   +5  rota 13009 mm
   +1087 ms T        D/C/E/F  97 100  25  90  komut 1000/ 773  yon   +545 rota   +541 hata   +4  rota 13017 mm
   +1098 ms T        D/C/E/F  96  98  38  89  komut 1000/ 843  yon   +544 rota   +541 hata   +3  rota 13022 mm
   +1110 ms T        D/C/E/F  97  98  53  89  komut  972/ 907  yon   +543 rota   +541 hata   +2  rota 13031 mm
   +1121 ms T        D/C/E/F  97  97  68  88  komut  900/ 979  yon   +542 rota   +541 hata   +1  rota 13037 mm
   +1133 ms T        D/C/E/F  97  88  85  88  komut  759/1000  yon   +541 rota   +541 hata   -0  rota 13044 mm
   +1145 ms T        D/C/E/F  98  75 100  87  komut  704/1000  yon   +540 rota   +541 hata   -1  rota 13053 mm
   +1156 ms T        D/C/E/F  98  59 100  87  komut  664/1000  yon   +539 rota   +541 hata   -1  rota 13059 mm
   +1169 ms T        D/C/E/F  96  46 100  88  komut  639/1000  yon   +539 rota   +541 hata   -2  rota 13070 mm
   +1181 ms T        D/C/E/F 100  30 100  86  komut  594/1000  yon   +539 rota   +541 hata   -2  rota 13077 mm
   +1191 ms T        D/C/E/F  96  29 100  88  komut  652/1000  yon   +539 rota   +541 hata   -2  rota 13084 mm
   +1203 ms T        D/C/E/F 100  30 100  88  komut  701/1000  yon   +539 rota   +540 hata   -1  rota 13093 mm
```

## Kavsaklar
- eleman 27 X, 16.2 sn: K algisi yok, donus -, yon degisimi -8 -> duz gecti
- eleman 23 X, 18.8 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 24.0 sn: K algisi yok, donus -, yon degisimi -28 -> duz gecti
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  614 | 16.1 /  4.6 |  9.9 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  653 |  7.8 /  2.3 | 10.5 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  608 | 18.9 /  5.7 |  4.3 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  554 |  8.9 /  3.1 | 11.5 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  616 | 10.5 /  3.0 | 10.4 | 5 |  94% | 1
33 L45S  -> 32 R90S  |  324 |  584 |  9.3 /  2.5 |  6.5 | 0 |  75% | 1
32 R90S  -> 31 L90S  |  316 |  575 | 12.9 /  4.0 | 14.1 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  500 | 11.7 /  2.4 |  5.5 | 0 |  48% | 1
30 R90S  -> 29 L45S  |  324 |  593 | 13.7 /  3.8 | 10.0 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  571 | 12.1 /  4.0 |  9.6 | 4 |  91% | 1
24 L90C  -> 23 X     |  280 |  582 |  8.9 /  2.7 | 13.8 | 2 |  83% | 1
23 X     -> 22 R90C  |  452 |  616 | 11.4 /  3.7 |  9.8 | 4 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  614 | 17.1 /  4.5 | 10.7 | 3 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  610 | 14.9 /  4.6 |  6.7 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.71 | SOL |  +76 |  390 | 10 L90C (-8) | kose | 30/27/100/90
  2.90 | SAG |  -71 |  404 | 9 R90C (-19) | kose | 94/100/100/21
  3.54 | SAG |  -73 |  386 | 8 R90C (-27) | kose | 91/96/95/25
  4.72 | SOL |  +76 |  364 | 7 L90C (-22) | kose | 26/75/99/87
  6.12 | SOL |  +78 |  423 | 5 L90C (+0) | kose | 19/39/98/91
  6.95 | SOL |  +54 |  309 | 4 L60S (-12) | kose | 5/78/98/88
  7.85 | SAG |  -49 |  321 | 3 R60S (-22) | kose | 98/94/63/8
  8.43 | SAG |  -90 |  475 | 2 R90S (-42) | kose | 95/93/1/4
  9.31 | SOL |  +85 |  413 | 1 L90S (-38) | kose | 19/27/98/86
 10.64 | SOL |  +85 |  404 | 34 L90S (-85) | kose | 5/23/100/88
 11.29 | SOL |  +34 |  246 | 33 L45S (+9) | kose | 27/92/96/90
 11.87 | SAG |  -95 |  550 | 32 R90S (-135) | kose | 92/95/59/30
 12.81 | SOL | +100 |  504 | 31 L90S (-50) | kose | 4/68/100/89
 13.63 | SAG | -112 |  663 | 30 R90S (-136) | kose | 96/89/98/22
 14.91 | SOL |  +32 |  231 | 29 L45S (+28) | kose | 28/92/100/91
 15.21 | SOL |  +48 |  278 | 28 L90S (-18) | kose | 24/49/69/92
 15.94 | SOL |   -1 |   18 | 28 L90S (+208) | kose | 5/58/99/90
 16.52 | SOL |  +78 |  391 | 26 L90C (+3) | kose | 15/33/99/87
 17.23 | SOL |  +76 |  383 | 25 L90C (-21) | kose | 23/60/100/87
 17.87 | SOL |  +75 |  363 | 24 L90C (-24) | kose | 9/53/98/90
 18.65 | SAG |   -0 |    5 | 23 X (-142) | kavsakta | 35/86/1/14
 19.53 | SAG |  -80 |  449 | 22 R90C (-37) | kose | 96/100/100/3
 20.39 | SOL |  +74 |  373 | 21 L90C (-8) | kose | 28/77/100/86
 20.96 | SOL |  +71 |  359 | 20 L90C (-19) | kose | 7/52/100/89
 22.21 | SOL |  +93 |  456 | 19 L90S (-32) | kose | 2/27/99/85
 23.10 | SAG |  -92 |  560 | 18 R90S (-47) | kose | 97/49/74/16
 23.82 | SAG |  -62 |  414 | 17 X (-122) | kavsakta | 78/0/39/18
 24.72 | SOL |  +72 |  349 | 12 L90S (-19) | kose | 30/94/80/88
 25.93 | SOL |  +76 |  363 | 11 L90C (-19) | kose | 3/94/95/88
 27.15 | SAG |   +0 |    4 | - | duzeltme | 38/38/18/26

## Numaralı dış sensör dönüşleri
İlk tur: 29 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.71 | Sol | 30 | 27 | Keskin | S viraj sonu |
| 2 | 2.90 | Sağ | 21 | 100 | Yay | S viraj 2 |
| 3 | 3.54 | Sağ | 25 | 95 | Yay | S viraj 1 |
| 4 | 4.72 | Sol | 26 | 75 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.12 | Sol | 19 | 39 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.95 | Sol | 5 | 78 | Yay | çapraz sonu |
| 7 | 7.85 | Sağ | 8 | 63 | Yay | çapraz başlangıcı |
| 8 | 8.43 | Sağ | 4 | 1 | Keskin | iç basamak |
| 9 | 9.31 | Sol | 19 | 27 | Keskin | üst kenar sonu köşesi |
| 10 | 10.64 | Sol | 5 | 23 | Keskin | sol üst köşe (bitişten önce) |
| 11 | 11.29 | Sol | 27 | 92 | Yay | zikzak çıkışı |
| 12 | 11.87 | Sağ | 30 | 59 | Yay | zikzak 3. köşe |
| 13 | 12.81 | Sol | 4 | 68 | Yay | zikzak 2. köşe |
| 14 | 13.63 | Sağ | 22 | 98 | Yay | zikzak 1. köşe |
| 15 | 14.91 | Sol | 28 | 92 | Yay | zikzak girişi |
| 16 | 15.21 | Sol | 24 | 49 | Keskin | sol kenar köşesi |
| 17 | 15.94 | Sol | 5 | 58 | Yay | sol kenar köşesi |
| 18 | 16.52 | Sol | 15 | 33 | Keskin | yuvarlak kare 3. köşe |
| 19 | 17.23 | Sol | 23 | 60 | Yay | yuvarlak kare 2. köşe |
| 20 | 17.87 | Sol | 9 | 53 | Yay | yuvarlak kare 1. köşe |
| 21 | 18.65 | Sağ | 14 | 1 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 19.53 | Sağ | 3 | 100 | Yay | yuvarlak kare girişi |
| 23 | 20.39 | Sol | 28 | 77 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 20.96 | Sol | 7 | 52 | Yay | sol alt yuvarlak köşe |
| 25 | 22.21 | Sol | 2 | 27 | Keskin | alt basamak |
| 26 | 23.10 | Sağ | 16 | 74 | Yay | kare çıkışı |
| 27 | 23.82 | Sağ | 18 | 39 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 24.72 | Sol | 30 | 94 | Yay | sağ kare girişi |
| 29 | 25.93 | Sol | 3 | 94 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.71 | 1.71 | Sol | 30 | altı | S viraj sonu | 1.71 sn dönüş başladı (okuma 30), 76° / 390 ms |
| 1.74 | 1.75 | Sol | 15 | altı | S viraj sonu | Yeni dönüş yok |
| 2.00 | 2.02 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.04 | 2.05 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.89 | 2.90 | Sağ | 21 | altı | S viraj 2 | 2.90 sn dönüş başladı (okuma 21), 71° / 404 ms |
| 2.95 | 2.96 | Sağ | 19 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.21 | 3.22 | Sağ | 27 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.26 | 3.26 | Sağ | 28 | altı | S viraj 1 | Yeni dönüş yok |
| 3.54 | 3.54 | Sağ | 25 | altı | S viraj 1 | 3.54 sn dönüş başladı (okuma 25), 73° / 386 ms |
| 3.58 | 3.61 | Sağ | 10 | altı | S viraj 1 | Yeni dönüş yok |
| 3.81 | 3.83 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.87 | 3.88 | Sağ | 37 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.72 | 4.72 | Sol | 26 | altı | kesikli bölümün alt köşesi | 4.72 sn dönüş başladı (okuma 26), 76° / 364 ms |
| 4.76 | 4.79 | Sol | 18 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.01 | 5.02 | Sol | 26 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.04 | 5.05 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.10 | 6.12 | Sol | 19 | altı | sağ üst yuvarlak köşe | 6.12 sn dönüş başladı (okuma 19), 78° / 423 ms |
| 6.15 | 6.16 | Sol | 34 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.45 | 6.46 | Sol | 25 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.49 | 6.50 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.93 | 6.94 | Sol | 35 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.98 | 6.99 | Sol | 34 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.15 | 7.16 | Sol | 39 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.19 | 7.20 | Sol | 21 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.85 | 7.85 | Sağ | 8 | altı | çapraz başlangıcı | 7.85 sn dönüş başladı (okuma 8), 49° / 321 ms, keskin köşe |
| 7.87 | 7.88 | Sağ | 10 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.06 | 8.07 | Sağ | 36 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.11 | 8.11 | Sağ | 36 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.42 | 8.42 | Sağ | 37 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.45 | 8.46 | Sağ | 28 | altı | iç basamak | Yeni dönüş yok |
| 8.81 | 8.81 | Sağ | 56 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.84 | 8.85 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.31 | 9.31 | Sol | 19 | altı | üst kenar sonu köşesi | 9.31 sn dönüş başladı (okuma 19), 85° / 413 ms, keskin köşe |
| 9.34 | 9.35 | Sol | 11 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.65 | 9.66 | Sol | 15 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.69 | 9.69 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.66 | 10.67 | Sol | 17 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.95 | 10.96 | Sol | 29 | altı | zikzak çıkışı | Yeni dönüş yok |
| 10.99 | 11.01 | Sol | 17 | altı | zikzak çıkışı | Yeni dönüş yok |
| 11.26 | 11.30 | Sol | 12 | altı | zikzak çıkışı | 11.29 sn dönüş başladı (okuma 27), 34° / 246 ms, keskin köşe |
| 11.37 | 11.39 | Sol | 9 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.45 | 11.46 | Sol | 11 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.87 | 11.87 | Sağ | 30 | altı | zikzak 3. köşe | 11.87 sn dönüş başladı (okuma 30), 95° / 550 ms, keskin köşe |
| 11.90 | 11.90 | Sağ | 45 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.32 | 12.33 | Sağ | 35 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.35 | 12.36 | Sağ | 10 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.80 | 12.80 | Sol | 44 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.83 | 12.84 | Sol | 29 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 13.23 | 13.23 | Sol | 60 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.26 | 13.27 | Sol | 12 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.60 | 13.63 | Sağ | 22 | altı | zikzak 1. köşe | 13.63 sn dönüş başladı (okuma 22), 112° / 663 ms, keskin köşe |
| 13.69 | 13.69 | Sağ | 53 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.19 | 14.20 | Sağ | 19 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.23 | 14.24 | Sağ | 25 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.87 | 14.92 | Sol | 12 | altı | zikzak girişi | 14.91 sn dönüş başladı (okuma 28), 32° / 231 ms, keskin köşe |
| 15.00 | 15.00 | Sol | 8 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.07 | 15.08 | Sol | 15 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.18 | 15.21 | Sol | 24 | altı | sol kenar köşesi | 15.21 sn dönüş başladı (okuma 24), 48° / 278 ms, keskin köşe |
| 15.26 | 15.29 | Sol | 19 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 15.37 | 15.41 | Sol | 8 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 15.45 | 15.46 | Sol | 27 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.93 | 15.93 | Sol | 50 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.95 | 15.96 | Sağ | 32 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.96 | 15.97 | Sol | 15 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.99 | 16.00 | Sağ | 26 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.50 | 16.52 | Sol | 15 | altı | yuvarlak kare 3. köşe | 16.52 sn dönüş başladı (okuma 15), 78° / 391 ms |
| 16.55 | 16.55 | Sol | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.83 | 16.83 | Sol | 39 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.86 | 16.86 | Sol | 63 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.22 | 17.23 | Sol | 23 | altı | yuvarlak kare 2. köşe | 17.23 sn dönüş başladı (okuma 23), 76° / 383 ms |
| 17.26 | 17.28 | Sol | 10 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 17.52 | 17.52 | Sol | 27 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.55 | 17.56 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.87 | 17.87 | Sol | 9 | altı | yuvarlak kare 1. köşe | 17.87 sn dönüş başladı (okuma 9), 75° / 363 ms |
| 17.90 | 17.93 | Sol | 11 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.14 | 18.16 | Sol | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.19 | 18.20 | Sol | 26 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.65 | 18.65 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) | 18.65 sn dönüş başladı (okuma 14), 0° / 5 ms |
| 18.65 | 18.65 | Sol | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.67 | 18.68 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.68 | 18.68 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.52 | 19.52 | Sağ | 34 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 19.55 | 19.56 | Sağ | 20 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 19.89 | 19.89 | Sağ | 23 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.91 | 19.94 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.39 | 20.39 | Sol | 28 | altı | sol alt yuvarlak köşe 2 | 20.39 sn dönüş başladı (okuma 28), 74° / 373 ms |
| 20.42 | 20.44 | Sol | 12 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 20.68 | 20.69 | Sol | 28 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.71 | 20.72 | Sol | 8 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.95 | 20.96 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.99 | 21.00 | Sol | 28 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.23 | 21.25 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.28 | 21.29 | Sol | 22 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.24 | 22.25 | Sol | 19 | altı | alt basamak | Yeni dönüş yok |
| 22.58 | 22.59 | Sol | 33 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.62 | 22.63 | Sol | 17 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.10 | 23.10 | Sağ | 16 | altı | kare çıkışı | 23.10 sn dönüş başladı (okuma 16), 92° / 560 ms, keskin köşe |
| 23.12 | 23.13 | Sağ | 21 | altı | kare çıkışı | Yeni dönüş yok |
| 23.57 | 23.57 | Sağ | 28 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.61 | 23.62 | Sağ | 20 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 23.70 | 23.73 | Sol | 13 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 23.79 | 23.81 | Sol | 33 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.81 | 23.82 | Sağ | 18 | altı | sağ kare kavşağı (2. geçiş) | 23.82 sn dönüş başladı (okuma 18), 62° / 414 ms |
| 23.85 | 23.86 | Sağ | 24 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.00 | 24.01 | Sol | 27 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.04 | 24.04 | Sol | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.13 | 24.15 | Sağ | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 24.18 | 24.18 | Sağ | 17 | altı | Konum belirsiz | Yeni dönüş yok |
| 24.72 | 24.72 | Sol | 30 | altı | sağ kare girişi | 24.72 sn dönüş başladı (okuma 30), 72° / 349 ms, keskin köşe |
| 24.75 | 24.76 | Sol | 15 | altı | sağ kare girişi | Yeni dönüş yok |
| 24.98 | 24.99 | Sol | 27 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.02 | 25.03 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.90 | 25.92 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.94 | 25.95 | Sol | 30 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.21 | 26.22 | Sol | 14 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.25 | 26.25 | Sol | 60 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.13 | 27.17 | Sağ | 13 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 27.15 sn dönüş başladı (okuma 26), 0° / 4 ms |
| 27.13 | 27.17 | Sol | 19 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 2.9, 8 R90C 3.6, 7 L90C 4.8, 6 GAP 5.3, 5 L90C 6.0, 4 L60S 7.0, 3 R60S 7.9, 2 R90S 8.6, 1 L90S 9.4, 34 L90S 10.7, 33 L45S 11.3, 32 R90S 12.0, 31 L90S 12.9, 30 R90S 13.9, 29 L45S 14.9, 28 L90S 15.3, 27 X 16.2, 26 L90C 16.5, 25 L90C 17.3, 24 L90C 17.9, 23 X 18.9, 22 R90C 19.6, 21 L90C 20.4, 20 L90C 21.0, 19 L90S 22.3, 18 R90S 23.2, 17 X 24.1, 16 L90S 24.2, 15 L90S 24.2, 14 L90S 24.2, 13 X 24.2, 12 L90S 24.8, 11 L90C 26.0

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test15/2026-12-01-kuzeyking-yarisma-saha-gap-test15_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test15/2026-12-01-kuzeyking-yarisma-saha-gap-test15_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test15/2026-12-01-kuzeyking-yarisma-saha-gap-test15_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test15/2026-12-01-kuzeyking-yarisma-saha-gap-test15_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test15/2026-12-01-kuzeyking-yarisma-saha-gap-test15_olay1.png
