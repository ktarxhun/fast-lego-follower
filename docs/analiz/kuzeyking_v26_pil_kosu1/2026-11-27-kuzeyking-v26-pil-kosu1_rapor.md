# Kosu analizi: 2026-11-27-kuzeyking-v26-pil-kosu1

Kaynak: YOGUN bellek kaydi (1535 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 16.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 4.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 7592 / 14096 mm ilerledi).
Son durum: DUR. Donus 21 (kose 15, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 1, TERS 2), donuslerde toplam 7.2 sn. Ani teker komut degisimi 84 (5.0/sn).

## Kritik olaylar

### 1. TERS_DONUS  (8.69 - 9.14 sn)
Yer: rota 4478 mm: onceki eleman 2 R90S (98 mm geride), sonraki 1 L90S (218 mm ileride)
- robot SOL dondu (+90 derece, 448 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 6/84/97/89
- olaydan once cizgi: -50 ms robotun SOLUNDA 48 mm, -39 ms robotun SOLUNDA 47 mm, -27 ms robotun SOLUNDA 49 mm, -17 ms robotun SOLUNDA 43 mm, -4 ms robotun SOLUNDA 45 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms T        D/C/E/F  91   9  95  85  komut    0/1000  yon    -28 rota     -2 hata  -26  rota  4428 mm
     -95 ms T        D/C/E/F  95  41  96  85  komut  552/1000  yon    -29 rota     -2 hata  -27  rota  4431 mm
     -84 ms T        D/C/E/F  87  69  96  87  komut  820/ 999  yon    -30 rota     -3 hata  -27  rota  4435 mm
     -74 ms T        D/C/E/F  95  88  94  83  komut  990/ 929  yon    -29 rota     -2 hata  -27  rota  4439 mm
     -61 ms T        D/C/E/F  85  89  96  85  komut 1000/ 957  yon    -29 rota     -3 hata  -26  rota  4445 mm
     -50 ms T        D/C/E/F  62  88  95  85  komut  963/ 996  yon    -29 rota     -3 hata  -26  rota  4450 mm
     -39 ms T        D/C/E/F  53  87  96  84  komut  937/1000  yon    -28 rota     -3 hata  -25  rota  4455 mm
     -27 ms T        D/C/E/F  45  85  96  85  komut  875/1000  yon    -28 rota     -3 hata  -25  rota  4460 mm
     -17 ms T        D/C/E/F  31  81  91  81  komut  859/1000  yon    -28 rota     -3 hata  -25  rota  4468 mm
      -4 ms T        D/C/E/F  17  82  92  81  komut  829/1000  yon    -27 rota     -2 hata  -25  rota  4475 mm
      +0 ms SOL_BAS  D/C/E/F   6  84  97  89  komut -1000/1000  yon    -27 rota     -2 hata  -25  rota  4478 mm
     +10 ms SOL      D/C/E/F   0  81  92  84  komut -1000/1000  yon    -27 rota     -2 hata  -25  rota  4484 mm
     +22 ms SOL      D/C/E/F   0  82  91  85  komut -1000/1000  yon    -26 rota     -1 hata  -25  rota  4490 mm
     +33 ms SOL      D/C/E/F   0  79  90  84  komut -1000/1000  yon    -26 rota     -1 hata  -25  rota  4498 mm
     +44 ms SOL      D/C/E/F   0  82  89  86  komut    0/1000  yon    -25 rota     -1 hata  -24  rota  4501 mm
     +54 ms SOL      D/C/E/F   6  83  90  88  komut    0/1000  yon    -24 rota     -1 hata  -24  rota  4503 mm
     +64 ms SOL      D/C/E/F   7  84  90  89  komut    0/1000  yon    -23 rota     -1 hata  -23  rota  4506 mm
     +74 ms SOL      D/C/E/F   7  85  91  91  komut    0/1000  yon    -22 rota     -1 hata  -22  rota  4510 mm
     +85 ms SOL      D/C/E/F   5  85  87  85  komut    0/1000  yon    -21 rota     -1 hata  -20  rota  4514 mm
    +107 ms SOL      D/C/E/F   1  79  87  85  komut    0/1000  yon    -20 rota     -1 hata  -19  rota  4517 mm
    +117 ms SOL      D/C/E/F   0  79  88  87  komut    0/1000  yon    -16 rota     -0 hata  -16  rota  4525 mm
    +127 ms SOL      D/C/E/F   2  81  88  87  komut    0/1000  yon    -14 rota     -1 hata  -13  rota  4530 mm
    +138 ms SOL      D/C/E/F  13  81  89  89  komut    0/1000  yon    -12 rota     -1 hata  -11  rota  4534 mm
    +150 ms SOL      D/C/E/F  30  80  87  86  komut    0/1000  yon    -10 rota     -1 hata   -9  rota  4538 mm
    +161 ms SOL      D/C/E/F  18  82  89  89  komut    0/1000  yon     -7 rota     -1 hata   -7  rota  4543 mm
    +171 ms SOL      D/C/E/F   2  80  87  86  komut    0/1000  yon     -5 rota     -0 hata   -5  rota  4562 mm
    +182 ms SOL      D/C/E/F   0  82  89  88  komut    0/1000  yon     -3 rota     -1 hata   -2  rota  4616 mm
    +192 ms SOL      D/C/E/F   0  69  88  89  komut    0/1000  yon     -0 rota     +0 hata   -1  rota  4636 mm
    +202 ms SOL      D/C/E/F   0  41  86  86  komut    0/1000  yon     +2 rota     +0 hata   +2  rota  4676 mm
    +212 ms SOL      D/C/E/F   0  11  87  88  komut    0/1000  yon     +4 rota     +2 hata   +3  rota  4698 mm
    +223 ms SOL      D/C/E/F   6   0  88  85  komut    0/1000  yon     +7 rota     +4 hata   +2  rota  4705 mm
    +234 ms SOL      D/C/E/F   9   2  88  86  komut    0/1000  yon     +9 rota     +7 hata   +2  rota  4708 mm
    +244 ms SOL      D/C/E/F   8   3  91  87  komut    0/1000  yon    +11 rota    +11 hata   +0  rota  4713 mm
    +254 ms SOL      D/C/E/F  13  24  85  80  komut    0/1000  yon    +14 rota    +15 hata   -1  rota  4716 mm
    +264 ms SOL      D/C/E/F  10  34  86  85  komut    0/1000  yon    +16 rota    +20 hata   -4  rota  4720 mm
    +274 ms SOL      D/C/E/F  11  44  86  83  komut    0/1000  yon    +18 rota    +20 hata   -2  rota  4720 mm
    +285 ms SOL      D/C/E/F   4  52  90  83  komut    0/1000  yon    +21 rota    +20 hata   +1  rota  4720 mm
    +295 ms SOL      D/C/E/F   3  60  92  83  komut    0/1000  yon    +23 rota    +20 hata   +3  rota  4720 mm
    +306 ms SOL      D/C/E/F   0  65  94  86  komut    0/1000  yon    +26 rota    +20 hata   +5  rota  4720 mm
    +318 ms SOL      D/C/E/F   0  67  95  85  komut    0/1000  yon    +28 rota    +28 hata   +1  rota  4725 mm
    +328 ms SOL      D/C/E/F   0  67  95  85  komut    0/1000  yon    +31 rota    +34 hata   -3  rota  4728 mm
    +339 ms SOL      D/C/E/F   0  64  95  84  komut    0/1000  yon    +34 rota    +34 hata   +0  rota  4728 mm
    +343 ms SOL      D/C/E/F   8  57  95  84  komut    0/1000  yon    +35 rota    +34 hata   +1  rota  4728 mm
    +350 ms SOL      D/C/E/F  25  57  95  85  komut -1000/1000  yon    +37 rota    +34 hata   +3  rota  4728 mm
    +360 ms SOL      D/C/E/F  52  48  92  82  komut    0/1000  yon    +39 rota    +39 hata   +0  rota  4731 mm
    +371 ms SOL      D/C/E/F  72  39  94  83  komut    0/1000  yon    +42 rota    +45 hata   -3  rota  4734 mm
    +382 ms SOL      D/C/E/F  91  14  95  84  komut    0/1000  yon    +45 rota    +47 hata   -2  rota  4736 mm
    +393 ms SOL      D/C/E/F  90   3  94  85  komut    0/1000  yon    +48 rota    +48 hata   +0  rota  4736 mm
    +404 ms SOL      D/C/E/F  93   0  94  84  komut    0/1000  yon    +51 rota    +53 hata   -2  rota  4739 mm
    +415 ms SOL      D/C/E/F  93   0  94  85  komut    0/1000  yon    +54 rota    +60 hata   -6  rota  4743 mm
    +426 ms SOL      D/C/E/F  96   9  94  86  komut    0/1000  yon    +57 rota    +63 hata   -6  rota  4744 mm
    +435 ms SOL      D/C/E/F  96  33  92  85  komut    0/1000  yon    +59 rota    +62 hata   -3  rota  4744 mm
    +448 ms SOL_BIT  D/C/E/F  92  62  68  85  komut 1000/   0  yon    +63 rota    +62 hata   +1  rota  4744 mm
    +458 ms T        D/C/E/F  92  81  39  84  komut 1000/   0  yon    +66 rota    +62 hata   +4  rota  4744 mm
    +468 ms T        D/C/E/F  90  84  13  85  komut 1000/   0  yon    +69 rota    +67 hata   +2  rota  4747 mm
    +478 ms T        D/C/E/F  91  85   0  86  komut 1000/   0  yon    +71 rota    +72 hata   -1  rota  4750 mm
    +488 ms T        D/C/E/F  92  84   0  88  komut 1000/   0  yon    +73 rota    +74 hata   -1  rota  4752 mm
```

### 2. TERS_DONUS + ROTADAN_KOPMA  (15.29 - 16.85 sn)
Yer: rota 7527 mm: onceki eleman 28 L90S (87 mm geride), sonraki 27 X (257 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -62 derece farkli
- robot SAG dondu (-73 derece, 362 ms); burada beklenen eleman 28 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 99/91/89/15
- olaydan once cizgi: -58 ms robotun SAGINDA 44 mm, -48 ms robotun SAGINDA 51 mm, -37 ms robotun SAGINDA 53 mm, -23 ms robotun SAGINDA 56 mm, -11 ms robotun SAGINDA 56 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -112 ms T        D/C/E/F  90  79   0  84  komut 1000/   0  yon   +291 rota   +272 hata  +19  rota  7472 mm
    -102 ms T        D/C/E/F  90  79  22  82  komut 1000/   0  yon   +293 rota   +272 hata  +21  rota  7476 mm
     -92 ms T        D/C/E/F  95  80  62  85  komut 1000/   0  yon   +295 rota   +272 hata  +23  rota  7481 mm
     -82 ms T        D/C/E/F  93  83  84  88  komut 1000/ 691  yon   +296 rota   +273 hata  +23  rota  7482 mm
     -70 ms T        D/C/E/F  92  83  84  83  komut  902/ 917  yon   +297 rota   +272 hata  +25  rota  7487 mm
     -58 ms T        D/C/E/F  93  85  83  67  komut 1000/ 900  yon   +297 rota   +272 hata  +25  rota  7494 mm
     -48 ms T        D/C/E/F  93  86  84  49  komut 1000/ 918  yon   +297 rota   +272 hata  +25  rota  7500 mm
     -37 ms T        D/C/E/F  90  85  87  40  komut 1000/ 877  yon   +297 rota   +272 hata  +25  rota  7504 mm
     -23 ms T        D/C/E/F  97  88  88  29  komut 1000/ 911  yon   +296 rota   +272 hata  +25  rota  7511 mm
     -11 ms T        D/C/E/F  95  90  90  20  komut 1000/ 893  yon   +296 rota   +272 hata  +24  rota  7520 mm
      +0 ms SAG_BAS  D/C/E/F  99  91  89  15  komut 1000/-1000  yon   +295 rota   +272 hata  +23  rota  7527 mm
     +11 ms SAG      D/C/E/F  99  91  91  11  komut 1000/-1000  yon   +295 rota   +272 hata  +23  rota  7533 mm
     +21 ms SAG      D/C/E/F  98  95  90   6  komut 1000/-1000  yon   +294 rota   +272 hata  +22  rota  7538 mm
     +32 ms SAG      D/C/E/F  93  96  91   2  komut 1000/-1000  yon   +293 rota   +272 hata  +22  rota  7543 mm
     +42 ms SAG      D/C/E/F  97  96  92   0  komut 1000/   0  yon   +293 rota   +272 hata  +20  rota  7548 mm
     +52 ms SAG      D/C/E/F 100  99  97   0  komut 1000/   0  yon   +292 rota   +272 hata  +20  rota  7551 mm
     +62 ms SAG      D/C/E/F  98  98  98   1  komut 1000/   0  yon   +291 rota   +272 hata  +19  rota  7553 mm
     +74 ms SAG      D/C/E/F  97  95  92   2  komut 1000/   0  yon   +289 rota   +272 hata  +17  rota  7560 mm
     +84 ms SAG      D/C/E/F 100  97  80  18  komut 1000/   0  yon   +288 rota   +272 hata  +16  rota  7563 mm
     +94 ms SAG      D/C/E/F 100  95  72  30  komut 1000/   0  yon   +286 rota   +272 hata  +14  rota  7566 mm
    +104 ms SAG      D/C/E/F  97  95  68  39  komut 1000/   0  yon   +284 rota   +272 hata  +12  rota  7571 mm
    +115 ms SAG      D/C/E/F 100  96  70  40  komut 1000/   0  yon   +282 rota   +272 hata  +10  rota  7575 mm
    +126 ms SAG      D/C/E/F  98  90  73  16  komut 1000/   0  yon   +280 rota   +272 hata   +8  rota  7579 mm
    +136 ms SAG      D/C/E/F  89  88  81   4  komut 1000/   0  yon   +278 rota   +272 hata   +6  rota  7583 mm
    +146 ms SAG      D/C/E/F  36  83  77   0  komut 1000/   0  yon   +276 rota   +272 hata   +4  rota  7587 mm
    +156 ms SAG      D/C/E/F   0  51  44   0  komut 1000/   0  yon   +274 rota   +272 hata   +2  rota  7591 mm
    +167 ms SAG      D/C/E/F   8  17  13   0  komut 1000/   0  yon   +271 rota   +272 hata   -1  rota  7595 mm
    +177 ms SAG      D/C/E/F  52   0   0   8  komut 1000/   0  yon   +269 rota   +272 hata   -3  rota  7599 mm
    +187 ms SAG      D/C/E/F  90   2   0  15  komut 1000/   0  yon   +266 rota   +271 hata   -5  rota  7601 mm
    +198 ms SAG      D/C/E/F  93  51   0  23  komut 1000/   0  yon   +264 rota   +272 hata   -8  rota  7608 mm
    +208 ms SAG      D/C/E/F  97  73  15  29  komut 1000/   0  yon   +262 rota   +272 hata  -10  rota  7611 mm
    +218 ms SAG      D/C/E/F  92  75  43  34  komut 1000/   0  yon   +259 rota   +271 hata  -12  rota  7613 mm
    +229 ms SAG      D/C/E/F  95  42  64  35  komut 1000/   0  yon   +257 rota   +272 hata  -15  rota  7618 mm
    +240 ms SAG      D/C/E/F  94   6  77  32  komut 1000/   0  yon   +254 rota   +272 hata  -18  rota  7623 mm
    +250 ms SAG      D/C/E/F  95   3  83  26  komut 1000/   0  yon   +251 rota   +271 hata  -20  rota  7626 mm
    +260 ms SAG      D/C/E/F  89  34  85  16  komut 1000/   0  yon   +249 rota   +272 hata  -23  rota  7630 mm
    +270 ms SAG      D/C/E/F  93  75  87   8  komut 1000/   0  yon   +247 rota   +271 hata  -25  rota  7633 mm
    +280 ms SAG      D/C/E/F  52  80  86   2  komut 1000/   0  yon   +244 rota   +272 hata  -27  rota  7637 mm
    +290 ms SAG      D/C/E/F   3  82  85   0  komut 1000/   0  yon   +242 rota   +272 hata  -30  rota  7641 mm
    +300 ms SAG      D/C/E/F  15  81  84   0  komut 1000/   0  yon   +239 rota   +271 hata  -32  rota  7644 mm
    +311 ms SAG      D/C/E/F  69  82  82   1  komut 1000/   0  yon   +237 rota   +272 hata  -35  rota  7648 mm
    +322 ms SAG      D/C/E/F  90  83  80  11  komut 1000/   0  yon   +234 rota   +269 hata  -35  rota  7648 mm
    +333 ms SAG      D/C/E/F  92  81  73  29  komut 1000/   0  yon   +231  (ROTADAN KOPUK)
    +344 ms SAG      D/C/E/F  92  81  61  51  komut 1000/   0  yon   +228  (ROTADAN KOPUK)
    +352 ms SAG      D/C/E/F  92  82  45  77  komut 1000/   0  yon   +226  (ROTADAN KOPUK)
    +362 ms SAG_BIT  D/C/E/F  90  82  28  84  komut    0/1000  yon   +222  (ROTADAN KOPUK)
    +373 ms T        D/C/E/F  90  81  12  84  komut    0/1000  yon   +220  (ROTADAN KOPUK)
    +383 ms T        D/C/E/F  95  83   0  85  komut    0/1000  yon   +217  (ROTADAN KOPUK)
    +393 ms T        D/C/E/F  95  80   0  86  komut    0/1000  yon   +215  (ROTADAN KOPUK)
    +403 ms T        D/C/E/F  97  82   0  84  komut    0/1000  yon   +214  (ROTADAN KOPUK)
    +413 ms T        D/C/E/F 100  83   2  84  komut    0/1000  yon   +212  (ROTADAN KOPUK)
    +426 ms T        D/C/E/F  95  82   6  84  komut 1000/ 621  yon   +212  (ROTADAN KOPUK)
    +437 ms T        D/C/E/F  98  83   3  82  komut 1000/ 604  yon   +211  (ROTADAN KOPUK)
    +448 ms T        D/C/E/F 100  83   0  81  komut 1000/ 547  yon   +211  (ROTADAN KOPUK)
    +460 ms T        D/C/E/F  96  84   0  81  komut 1000/ 575  yon   +212  (ROTADAN KOPUK)
    +472 ms T        D/C/E/F  97  85   0  81  komut 1000/ 576  yon   +211  (ROTADAN KOPUK)
    +483 ms T        D/C/E/F  95  85   0  85  komut 1000/ 653  yon   +211  (ROTADAN KOPUK)
    +495 ms T        D/C/E/F  97  87  15  82  komut 1000/ 755  yon   +211  (ROTADAN KOPUK)
    +505 ms T        D/C/E/F  96  92  27  85  komut 1000/ 792  yon   +210  (ROTADAN KOPUK)
    +516 ms T        D/C/E/F  92  93  36  84  komut 1000/ 835  yon   +210  (ROTADAN KOPUK)
    +528 ms T        D/C/E/F  93  92  47  82  komut 1000/ 904  yon   +209  (ROTADAN KOPUK)
    +539 ms T        D/C/E/F  94  91  57  86  komut 1000/ 937  yon   +208  (ROTADAN KOPUK)
    +550 ms T        D/C/E/F  95  93  68  86  komut  999/ 960  yon   +208  (ROTADAN KOPUK)
    +561 ms T        D/C/E/F  97  93  90  85  komut  870/1000  yon   +207  (ROTADAN KOPUK)
    +574 ms T        D/C/E/F  96  93  93  85  komut  932/1000  yon   +207  (ROTADAN KOPUK)
    +585 ms T        D/C/E/F  97  94  95  83  komut  951/1000  yon   +206  (ROTADAN KOPUK)
    +597 ms T        D/C/E/F  96  94  95  67  komut 1000/ 923  yon   +206  (ROTADAN KOPUK)
    +610 ms T        D/C/E/F  96  95  94  47  komut 1000/ 884  yon   +206  (ROTADAN KOPUK)
    +616 ms SAG_BAS  D/C/E/F  98  95  94  27  komut 1000/-1000  yon   +206  (ROTADAN KOPUK)
    +627 ms SAG      D/C/E/F  97  95  96   7  komut 1000/-1000  yon   +206  (ROTADAN KOPUK)
    +637 ms SAG      D/C/E/F  94  92  93   0  komut 1000/-1000  yon   +206  (ROTADAN KOPUK)
    +647 ms SAG      D/C/E/F  92  92  94   0  komut 1000/-1000  yon   +206  (ROTADAN KOPUK)
    +657 ms SAG      D/C/E/F  94  94  94   0  komut 1000/-1000  yon   +205  (ROTADAN KOPUK)
    +669 ms SAG      D/C/E/F  97  95  96   6  komut 1000/   0  yon   +205  (ROTADAN KOPUK)
    +679 ms SAG      D/C/E/F  95  92  95  21  komut 1000/   0  yon   +203  (ROTADAN KOPUK)
    +689 ms SAG      D/C/E/F 100  93  95  22  komut 1000/   0  yon   +202  (ROTADAN KOPUK)
    +700 ms SAG      D/C/E/F  98  92  95  27  komut 1000/   0  yon   +201  (ROTADAN KOPUK)
    +711 ms SAG      D/C/E/F  98  91  94  19  komut 1000/   0  yon   +199  (ROTADAN KOPUK)
    +721 ms SAG      D/C/E/F  98  90  93  13  komut 1000/   0  yon   +198  (ROTADAN KOPUK)
    +732 ms SAG      D/C/E/F  97  88  92   7  komut 1000/   0  yon   +196  (ROTADAN KOPUK)
    +756 ms SAG      D/C/E/F  96  86  88   0  komut 1000/   0  yon   +194  (ROTADAN KOPUK)
    +768 ms SAG      D/C/E/F  93  83  85   0  komut 1000/   0  yon   +188  (ROTADAN KOPUK)
    +779 ms SAG      D/C/E/F  95  85  87  16  komut 1000/   0  yon   +186  (ROTADAN KOPUK)
    +789 ms SAG      D/C/E/F  98  80  84  35  komut 1000/   0  yon   +183  (ROTADAN KOPUK)
    +799 ms SAG      D/C/E/F  94  80  85  72  komut 1000/   0  yon   +181  (ROTADAN KOPUK)
    +809 ms SAG      D/C/E/F  96  78  85  78  komut 1000/   0  yon   +178  (ROTADAN KOPUK)
    +819 ms SAG      D/C/E/F  95  78  81  75  komut 1000/   0  yon   +176  (ROTADAN KOPUK)
    +829 ms SAG      D/C/E/F  88  79  77  70  komut 1000/   0  yon   +174  (ROTADAN KOPUK)
    +834 ms SAG      D/C/E/F  90  79  46  70  komut 1000/   0  yon   +173  (ROTADAN KOPUK)
    +846 ms SAG_BIT  D/C/E/F  86  78  25  64  komut 1000/ 661  yon   +171  (ROTADAN KOPUK)
    +857 ms T        D/C/E/F  99  80  10  66  komut 1000/ 649  yon   +170  (ROTADAN KOPUK)
    +869 ms T        D/C/E/F  94  81   0  79  komut 1000/ 767  yon   +169  (ROTADAN KOPUK)
    +880 ms T        D/C/E/F  92  81   0  81  komut 1000/ 774  yon   +167  (ROTADAN KOPUK)
    +892 ms T        D/C/E/F  90  79   0  90  komut 1000/ 829  yon   +166  (ROTADAN KOPUK)
    +903 ms T        D/C/E/F  92  77   0  81  komut 1000/ 834  yon   +165  (ROTADAN KOPUK)
    +914 ms T        D/C/E/F  87  75   0  89  komut 1000/ 869  yon   +163  (ROTADAN KOPUK)
    +926 ms T        D/C/E/F  81  64   0  63  komut 1000/ 865  yon   +161  (ROTADAN KOPUK)
    +938 ms T        D/C/E/F  36  43   0  45  komut  925/1000  yon   +160  (ROTADAN KOPUK)
    +942 ms SAG_BAS  D/C/E/F  36  29   0  25  komut 1000/-1000  yon   +159  (ROTADAN KOPUK)
    +947 ms SAG_BIT  D/C/E/F  23  29   0  25  komut  960/ 960  yon   +159  (ROTADAN KOPUK)
    +957 ms K        D/C/E/F  18  23   0  17  komut  960/ 960  yon   +158  (ROTADAN KOPUK)
    +967 ms K        D/C/E/F  19  24   0  16  komut  960/ 960  yon   +157  (ROTADAN KOPUK)
    +977 ms K        D/C/E/F  22  28   0  19  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
    +988 ms K        D/C/E/F  29  35   0  24  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
    +998 ms K        D/C/E/F  30  39   0  27  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
   +1008 ms K        D/C/E/F  32  40   0  27  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
   +1018 ms K        D/C/E/F  31  40   0  15  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
   +1029 ms K        D/C/E/F  29  39   1  10  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
   +1040 ms K        D/C/E/F  31  39   4   4  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
   +1051 ms K        D/C/E/F  31  40  16   0  komut  960/ 960  yon   +156  (ROTADAN KOPUK)
   +1061 ms T        D/C/E/F  35  43  23   0  komut 1000/ 819  yon   +156  (ROTADAN KOPUK)
   +1073 ms T        D/C/E/F  37  46  36   0  komut 1000/ 908  yon   +155  (ROTADAN KOPUK)
   +1084 ms T        D/C/E/F  43  51  44   0  komut 1000/ 901  yon   +155  (ROTADAN KOPUK)
   +1095 ms T        D/C/E/F  47  56  51  26  komut  964/ 995  yon   +155  (ROTADAN KOPUK)
   +1107 ms T        D/C/E/F  61  65  59  54  komut  988/ 971  yon   +154  (ROTADAN KOPUK)
   +1118 ms T        D/C/E/F 100  79  76  81  komut  971/ 988  yon   +154  (ROTADAN KOPUK)
   +1129 ms T        D/C/E/F  99  94  96  90  komut  935/1000  yon   +154  (ROTADAN KOPUK)
   +1141 ms T        D/C/E/F  88  89  89  78  komut  967/ 992  yon   +153  (ROTADAN KOPUK)
   +1152 ms T        D/C/E/F  95  91  93  82  komut  981/ 978  yon   +153  (ROTADAN KOPUK)
   +1162 ms T        D/C/E/F  98  92  95  86  komut 1000/ 959  yon   +153  (ROTADAN KOPUK)
   +1175 ms T        D/C/E/F  96  89  91  84  komut 1000/ 944  yon   +153  (ROTADAN KOPUK)
   +1187 ms T        D/C/E/F  87  83  83  76  komut 1000/ 909  yon   +154  (ROTADAN KOPUK)
   +1197 ms T        D/C/E/F  71  60  70  67  komut  950/1000  yon   +154  (ROTADAN KOPUK)
   +1210 ms T        D/C/E/F  56  45  55  51  komut  958/1000  yon   +154  (ROTADAN KOPUK)
   +1221 ms T        D/C/E/F  44  34  44  42  komut  983/ 976  yon   +155  (ROTADAN KOPUK)
   +1233 ms T        D/C/E/F  42  32  40  39  komut  999/ 960  yon   +155  (ROTADAN KOPUK)
   +1245 ms T        D/C/E/F  41  32  39  38  komut  985/ 974  yon   +155  (ROTADAN KOPUK)
   +1257 ms T        D/C/E/F  41  29  38  37  komut  984/ 975  yon   +156  (ROTADAN KOPUK)
   +1269 ms T        D/C/E/F  39  30  36  37  komut 1000/ 929  yon   +156  (ROTADAN KOPUK)
   +1280 ms T        D/C/E/F  43  31  35  41  komut 1000/ 877  yon   +157  (ROTADAN KOPUK)
   +1292 ms T        D/C/E/F  51  36  44  46  komut 1000/ 907  yon   +157  (ROTADAN KOPUK)
   +1304 ms T        D/C/E/F  57  43  49  53  komut 1000/ 832  yon   +159  (ROTADAN KOPUK)
   +1316 ms T        D/C/E/F  63  55  53  57  komut 1000/ 718  yon   +160  (ROTADAN KOPUK)
   +1326 ms T        D/C/E/F  69  55  56  58  komut 1000/ 667  yon   +161  (ROTADAN KOPUK)
   +1338 ms T        D/C/E/F  61  53  54  57  komut 1000/ 658  yon   +164  (ROTADAN KOPUK)
   +1350 ms T        D/C/E/F  57  50  48  57  komut 1000/ 665  yon   +167  (ROTADAN KOPUK)
   +1361 ms T        D/C/E/F  52  46  46  57  komut 1000/ 694  yon   +169  (ROTADAN KOPUK)
   +1374 ms T        D/C/E/F  46  38  42  57  komut 1000/ 762  yon   +171  (ROTADAN KOPUK)
   +1385 ms SOL_BAS  D/C/E/F  31  30  33  43  komut -1000/1000  yon   +173  (ROTADAN KOPUK)
   +1389 ms SOL_BIT  D/C/E/F  31  30  23  43  komut  960/ 960  yon   +174  (ROTADAN KOPUK)
   +1399 ms T        D/C/E/F  22  23  14  34  komut 1000/ 804  yon   +175  (ROTADAN KOPUK)
   +1409 ms K        D/C/E/F  17  18   6  26  komut  960/ 960  yon   +176  (ROTADAN KOPUK)
   +1419 ms K        D/C/E/F  13  14   2  18  komut  960/ 960  yon   +177  (ROTADAN KOPUK)
   +1429 ms K        D/C/E/F  10  11   0  13  komut  960/ 960  yon   +178  (ROTADAN KOPUK)
   +1441 ms K        D/C/E/F   6   9   0   9  komut  960/ 960  yon   +179  (ROTADAN KOPUK)
   +1451 ms K        D/C/E/F   2   7   0   5  komut  960/ 960  yon   +180  (ROTADAN KOPUK)
   +1461 ms K        D/C/E/F   0   5   0   0  komut  960/ 960  yon   +181  (ROTADAN KOPUK)
   +1471 ms K        D/C/E/F   0   3   0   0  komut  960/ 960  yon   +183  (ROTADAN KOPUK)
   +1481 ms K        D/C/E/F   0   1   0   0  komut  960/ 960  yon   +184  (ROTADAN KOPUK)
   +1491 ms K        D/C/E/F   0   0   0   0  komut  960/ 960  yon   +186  (ROTADAN KOPUK)
   +1501 ms K        D/C/E/F   0   0   0   0  komut  960/ 960  yon   +188  (ROTADAN KOPUK)
   +1511 ms K        D/C/E/F   0   0   0   0  komut  960/ 960  yon   +191  (ROTADAN KOPUK)
   +1522 ms T        D/C/E/F   0   0   0   0  komut 1000/ 566  yon   +194  (ROTADAN KOPUK)
   +1535 ms T        D/C/E/F   0   0   0   0  komut 1000/ 541  yon   +197  (ROTADAN KOPUK)
   +1547 ms T        D/C/E/F   0   0   0   0  komut 1000/ 526  yon   +201  (ROTADAN KOPUK)
   +1558 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   +205  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  762 |  1.7 /  0.4 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  764 |  2.0 /  0.6 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  693 |  9.0 /  2.5 |  4.3 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  440 | 26.5 /  8.2 |  9.3 | 0 |  26% | 1
 1 L90S  -> 34 L90S  |  616 |  543 | 32.1 / 11.1 |  6.3 | 3 |  65% | 1
33 L45S  -> 32 R90S  |  324 |  484 | 39.1 / 14.9 |  4.1 | 1 |  57% | 1
32 R90S  -> 31 L90S  |  316 |  653 |  9.7 /  3.2 |  6.2 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  511 | 26.7 /  7.1 |  6.2 | 1 |  63% | 1
30 R90S  -> 29 L45S  |  324 |  706 |  7.9 /  2.3 |  5.3 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  412 | 63.1 / 20.1 |  6.8 | 0 |   9% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.30 | SOL |  +91 |  419 | 10 L90C (-22) | kose | 27/35/92/77
  2.60 | SAG |  -85 |  389 | 9 R90C (-16) | kose | 88/87/47/1
  3.35 | SAG |  -80 |  363 | 8 R90C (-12) | kose | 100/84/86/16
  4.59 | SOL |  +79 |  360 | 7 L90C (-25) | kose | 5/81/90/83
  5.78 | SOL |  +82 |  366 | 5 L90C (-9) | kose | 0/39/92/85
  6.46 | SOL |  +59 |  297 | 4 L60S (-37) | kose | 9/38/82/84
  7.27 | SAG |  -65 |  360 | 3 R60S (-39) | kose | 93/62/21/28
  8.01 | SAG | -108 |  525 | 2 R90S (-45) | kose | 93/80/47/13
  8.69 | SOL |  +90 |  448 | 2 R90S (+170) | TERS | 6/84/97/89
  9.65 | SOL |  +22 |  197 | 1 L90S (+173) | kose | 33/88/97/86
 10.21 | SOL | +142 |  646 | 34 L90S (-46) | kose | 0/45/58/81
 11.05 | SAG |  -27 |  194 | 33 L45S (+184) | ters_kipirti | 96/94/96/30
 11.49 | SAG |  -86 |  421 | 32 R90S (-41) | kose | 97/35/44/19
 12.34 | SOL | +102 |  487 | 31 L90S (-38) | kose | 0/67/75/80
 13.05 | SAG | -100 |  456 | 30 R90S (-88) | kose | 95/86/95/14
 14.05 | SOL |  +37 |  199 | 29 L45S (-27) | kose | 30/38/92/89
 14.67 | SOL | +105 |  489 | 28 L90S (-42) | kose | 10/78/78/84
 15.29 | SAG |  -73 |  362 | 28 L90S (+159) | TERS | 99/91/89/15
 15.91 | SAG |  -35 |  230 | - | kopukken | 98/95/94/27
 16.24 | SAG |   -0 |    5 | - | kopukken | 36/29/0/25
 16.68 | SOL |   +1 |    4 | - | kopukken | 31/30/33/43

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 21 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.30 | Sol | 27 | 35 | Keskin | S viraj sonu |
| 2 | 2.60 | Sağ | 1 | 47 | Keskin | S viraj 2 |
| 3 | 3.35 | Sağ | 16 | 86 | Yay | S viraj 1 |
| 4 | 4.59 | Sol | 5 | 81 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.78 | Sol | 0 | 39 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.46 | Sol | 9 | 38 | Keskin | çapraz sonu |
| 7 | 7.27 | Sağ | 28 | 21 | Keskin | çapraz başlangıcı |
| 8 | 8.01 | Sağ | 13 | 47 | Keskin | iç basamak |
| 9 | 8.69 | Sol | 6 | 84 | Yay | iç basamak |
| 10 | 9.65 | Sol | 33 | 88 | Yay | üst kenar sonu köşesi |
| 11 | 10.21 | Sol | 0 | 45 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 11.05 | Sağ | 30 | 96 | Yay | zikzak çıkışı |
| 13 | 11.49 | Sağ | 19 | 44 | Keskin | zikzak 3. köşe |
| 14 | 12.34 | Sol | 0 | 67 | Yay | zikzak 2. köşe |
| 15 | 13.05 | Sağ | 14 | 95 | Yay | zikzak 1. köşe |
| 16 | 14.05 | Sol | 30 | 38 | Keskin | zikzak girişi |
| 17 | 14.67 | Sol | 10 | 78 | Yay | sol kenar köşesi |
| 18 | 15.29 | Sağ | 15 | 89 | Yay | sol kenar köşesi |
| 19 | 15.91 | Sağ | 27 | 94 | Yay | Konum belirsiz |
| 20 | 16.24 | Sağ | 25 | 0 | Keskin | Konum belirsiz |
| 21 | 16.68 | Sol | 31 | 30 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.05 | 0.07 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.06 | 0.10 | Sağ | 66 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.23 | 1.24 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.26 | 1.26 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.26 | 1.27 | Sağ | 51 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.30 | Sol | 27 | altı | S viraj sonu | 1.30 sn dönüş başladı (okuma 27), 91° / 419 ms |
| 1.31 | 1.32 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.32 | 1.34 | Sol | 12 | altı | S viraj sonu | Yeni dönüş yok |
| 1.34 | 1.37 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.63 | 1.64 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.66 | 1.67 | Sol | 18 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.72 | 1.72 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.53 | 2.54 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.59 | 2.59 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.62 | 2.62 | Sağ | 43 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.66 | 2.67 | Sol | 60 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.91 | 2.91 | Sağ | 29 | altı | S viraj 1 | Yeni dönüş yok |
| 2.94 | 2.94 | Sağ | 35 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.29 | 3.31 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.35 | 3.35 | Sağ | 16 | altı | S viraj 1 | 3.35 sn dönüş başladı (okuma 16), 80° / 363 ms |
| 3.37 | 3.38 | Sağ | 9 | altı | S viraj 1 | Yeni dönüş yok |
| 3.62 | 3.63 | Sağ | 38 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.68 | 3.68 | Sağ | 44 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.58 | 4.58 | Sol | 45 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.61 | 4.62 | Sol | 36 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.87 | 4.88 | Sol | 22 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.90 | 4.90 | Sol | 38 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.79 | 5.80 | Sol | 16 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.07 | 6.08 | Sol | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.10 | 6.12 | Sol | 22 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.45 | 6.46 | Sol | 9 | altı | çapraz sonu | 6.46 sn dönüş başladı (okuma 9), 59° / 297 ms, keskin köşe |
| 6.48 | 6.49 | Sol | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 6.67 | 6.67 | Sol | 13 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.71 | 6.71 | Sol | 38 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.27 | 7.27 | Sağ | 28 | altı | çapraz başlangıcı | 7.27 sn dönüş başladı (okuma 28), 65° / 360 ms, keskin köşe |
| 7.30 | 7.32 | Sağ | 27 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.53 | 7.54 | Sağ | 29 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.58 | 7.58 | Sağ | 46 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.01 | 8.01 | Sağ | 13 | altı | iç basamak | 8.01 sn dönüş başladı (okuma 13), 108° / 525 ms, keskin köşe |
| 8.04 | 8.04 | Sağ | 43 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.45 | 8.45 | Sağ | 30 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.47 | 8.48 | Sağ | 11 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.64 | 8.68 | Sol | 17 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.83 | 8.85 | Sol | 13 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.92 | 8.96 | Sol | 8 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.03 | 9.06 | Sol | 8 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.62 | 9.67 | Sol | 10 | altı | üst kenar sonu köşesi | 9.65 sn dönüş başladı (okuma 33), 22° / 197 ms, keskin köşe |
| 9.74 | 9.78 | Sol | 12 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.14 | 10.17 | Sol | 61 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.21 | 10.21 | Sol | 42 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.22 | 10.23 | Sol | 13 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.78 | 10.79 | Sol | 22 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.81 | 10.82 | Sol | 20 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.01 | 11.06 | Sağ | 15 | altı | zikzak çıkışı | 11.05 sn dönüş başladı (okuma 30), 27° / 194 ms, keskin köşe |
| 11.15 | 11.17 | Sağ | 14 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.40 | 11.43 | Sağ | 65 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.49 | 11.49 | Sağ | 19 | altı | zikzak 3. köşe | 11.49 sn dönüş başladı (okuma 19), 86° / 421 ms, keskin köşe |
| 11.51 | 11.51 | Sağ | 33 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.83 | 11.84 | Sağ | 27 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.86 | 11.87 | Sağ | 14 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.33 | 12.33 | Sol | 34 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.35 | 12.35 | Sol | 23 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.75 | 12.76 | Sol | 8 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.78 | 12.78 | Sol | 36 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 13.03 | 13.05 | Sağ | 14 | altı | zikzak 1. köşe | 13.05 sn dönüş başladı (okuma 14), 100° / 456 ms, keskin köşe |
| 13.11 | 13.17 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.45 | 13.45 | Sağ | 63 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.48 | 13.49 | Sağ | 18 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.73 | 13.73 | Sol | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.89 | 13.91 | Sağ | 58 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.90 | 13.91 | Sol | 63 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.93 | 13.96 | Sağ | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.94 | 13.99 | Sol | 60 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.04 | 14.06 | Sol | 11 | altı | zikzak girişi | 14.05 sn dönüş başladı (okuma 30), 37° / 199 ms, keskin köşe |
| 14.11 | 14.13 | Sol | 8 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.19 | 14.21 | Sol | 8 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.67 | 14.67 | Sol | 10 | altı | sol kenar köşesi | 14.67 sn dönüş başladı (okuma 10), 105° / 489 ms, keskin köşe |
| 14.69 | 14.69 | Sol | 57 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.06 | 15.07 | Sol | 20 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 30 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.24 | 15.31 | Sağ | 11 | altı | sol kenar köşesi | 15.29 sn dönüş başladı (okuma 15), 73° / 362 ms, keskin köşe |
| 15.38 | 15.42 | Sağ | 16 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.44 | 15.44 | Sol | 36 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.46 | 15.47 | Sol | 8 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.47 | 15.56 | Sağ | 8 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.57 | 15.57 | Sol | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.60 | 15.61 | Sol | 15 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.62 | 15.64 | Sağ | 11 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.89 | 15.91 | Sağ | 27 | altı | Konum belirsiz | 15.91 sn dönüş başladı (okuma 27), 35° / 230 ms |
| 15.97 | 16.02 | Sağ | 13 | altı | Konum belirsiz | Yeni dönüş yok |
| 16.07 | 16.09 | Sağ | 16 | altı | Konum belirsiz | Yeni dönüş yok |
| 16.12 | 16.15 | Sağ | 64 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 16.22 | 16.32 | Sağ | 10 | altı | Konum belirsiz | 16.24 sn dönüş başladı (okuma 25), 0° / 5 ms |
| 16.23 | 16.40 | Sol | 18 | altı | Konum belirsiz | Kavşak |
| 16.39 | 16.40 | Sağ | 26 | altı | Konum belirsiz | Yeni dönüş yok |
| 16.49 | 16.72 | Sol | 10 | altı | Konum belirsiz | 16.68 sn dönüş başladı (okuma 31), 1° / 4 ms |
| 16.49 | 16.74 | Sağ | 9 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.6, 8 R90C 3.4, 7 L90C 4.6, 6 GAP 5.2, 5 L90C 5.8, 4 L60S 6.5, 3 R60S 7.4, 2 R90S 8.1, 1 L90S 8.9, 34 L90S 10.3, 33 L45S 10.7, 32 R90S 11.6, 31 L90S 12.4, 30 R90S 13.3, 29 L45S 14.1, 28 L90S 14.8

Gorseller:
- docs/analiz/kuzeyking_v26_pil_kosu1/2026-11-27-kuzeyking-v26-pil-kosu1_kart.png
- docs/analiz/kuzeyking_v26_pil_kosu1/2026-11-27-kuzeyking-v26-pil-kosu1_donusler.png
- docs/analiz/kuzeyking_v26_pil_kosu1/2026-11-27-kuzeyking-v26-pil-kosu1_genel.png
- docs/analiz/kuzeyking_v26_pil_kosu1/2026-11-27-kuzeyking-v26-pil-kosu1_yon.png
- docs/analiz/kuzeyking_v26_pil_kosu1/2026-11-27-kuzeyking-v26-pil-kosu1_olay1.png
- docs/analiz/kuzeyking_v26_pil_kosu1/2026-11-27-kuzeyking-v26-pil-kosu1_olay2.png
