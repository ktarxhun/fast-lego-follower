# Kosu analizi: 2026-11-26-pb-v26-g1-test1

Kaynak: YOGUN bellek kaydi (2419 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 4.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 24.64 sn.
Son durum: DUR. Donus 34 (kose 27, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 3, TERS 1), donuslerde toplam 11.0 sn. Ani teker komut degisimi 124 (4.8/sn).

## Kritik olaylar

### 1. TERS_DONUS  (8.35 - 8.70 sn)
Yer: rota 4501 mm: onceki eleman 2 R90S (121 mm geride), sonraki 1 L90S (195 mm ileride)
- robot SOL dondu (+77 derece, 354 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 0/89/85/91
- olaydan once cizgi: -49 ms robotun SOLUNDA 28 mm, -37 ms robotun SOLUNDA 41 mm, -27 ms robotun SOLUNDA 48 mm, -17 ms robotun SOLUNDA 52 mm, -5 ms robotun SOLUNDA 53 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -106 ms T        D/C/E/F  88  76  82  88  komut 1000/ 959  yon    -20 rota     -1 hata  -18  rota  4433 mm
     -95 ms T        D/C/E/F  89  79  80  82  komut 1000/ 939  yon    -19 rota     -2 hata  -18  rota  4440 mm
     -84 ms T        D/C/E/F  93  78  83  87  komut 1000/ 932  yon    -19 rota     -2 hata  -17  rota  4446 mm
     -72 ms T        D/C/E/F  87  78  81  87  komut 1000/ 942  yon    -18 rota     -2 hata  -16  rota  4453 mm
     -60 ms T        D/C/E/F  80  78  80  86  komut 1000/ 976  yon    -18 rota     -2 hata  -16  rota  4460 mm
     -49 ms T        D/C/E/F  80  83  85  93  komut  983/1000  yon    -18 rota     -2 hata  -16  rota  4467 mm
     -37 ms T        D/C/E/F  66  84  85  90  komut  950/1000  yon    -18 rota     -1 hata  -16  rota  4475 mm
     -27 ms T        D/C/E/F  46  87  85  92  komut  898/1000  yon    -18 rota     -1 hata  -16  rota  4479 mm
     -17 ms T        D/C/E/F  12  87  85  90  komut  828/1000  yon    -18 rota     -0 hata  -17  rota  4488 mm
      -5 ms T        D/C/E/F   0  88  85  92  komut  812/1000  yon    -18 rota     +0 hata  -18  rota  4497 mm
      +0 ms SOL_BAS  D/C/E/F   0  89  85  91  komut -1000/1000  yon    -18 rota     +0 hata  -18  rota  4501 mm
     +10 ms SOL      D/C/E/F   0  89  86  88  komut -1000/1000  yon    -17 rota     +0 hata  -17  rota  4507 mm
     +20 ms SOL      D/C/E/F   0  92  90  87  komut -1000/1000  yon    -17 rota     +0 hata  -17  rota  4514 mm
     +30 ms SOL      D/C/E/F   5  92  90  89  komut -1000/1000  yon    -17 rota     +0 hata  -17  rota  4521 mm
     +41 ms SOL      D/C/E/F  12  92  93  89  komut    0/1000  yon    -16 rota     -0 hata  -16  rota  4526 mm
     +51 ms SOL      D/C/E/F  19  95  95  88  komut    0/1000  yon    -16 rota     -0 hata  -15  rota  4530 mm
     +61 ms SOL      D/C/E/F  15  95  95  87  komut    0/1000  yon    -14 rota     +0 hata  -15  rota  4533 mm
     +72 ms SOL      D/C/E/F  14  98  97  90  komut    0/1000  yon    -13 rota     +0 hata  -13  rota  4537 mm
     +82 ms SOL      D/C/E/F   5  96  98  87  komut    0/1000  yon    -12 rota     +0 hata  -12  rota  4542 mm
     +94 ms SOL      D/C/E/F   2  98  97  89  komut    0/1000  yon    -10 rota     +0 hata  -10  rota  4547 mm
    +104 ms SOL      D/C/E/F   0  98  95  88  komut    0/1000  yon     -8 rota     +0 hata   -8  rota  4552 mm
    +114 ms SOL      D/C/E/F  13  94  95  88  komut    0/1000  yon     -6 rota     +0 hata   -6  rota  4556 mm
    +124 ms SOL      D/C/E/F  38  94  96  88  komut    0/1000  yon     -4 rota     +0 hata   -4  rota  4560 mm
    +135 ms SOL      D/C/E/F  65  94  95  86  komut    0/1000  yon     -1 rota     +0 hata   -1  rota  4596 mm
    +145 ms SOL      D/C/E/F  96  97  94  86  komut    0/1000  yon     +1 rota     -0 hata   +1  rota  4632 mm
    +155 ms SOL      D/C/E/F  89  96  96  87  komut    0/1000  yon     +3 rota     +2 hata   +2  rota  4668 mm
    +165 ms SOL      D/C/E/F  98  92  95  86  komut    0/1000  yon     +6 rota     +4 hata   +2  rota  4695 mm
    +175 ms SOL      D/C/E/F  92  91  94  90  komut    0/1000  yon     +8 rota     +7 hata   +2  rota  4707 mm
    +185 ms SOL      D/C/E/F  97  90  93  86  komut    0/1000  yon    +11 rota    +10 hata   +1  rota  4711 mm
    +196 ms SOL      D/C/E/F  95  89  94  87  komut    0/1000  yon    +14 rota    +14 hata   -0  rota  4715 mm
    +206 ms SOL      D/C/E/F  92  90  93  86  komut    0/1000  yon    +17 rota    +20 hata   -2  rota  4719 mm
    +216 ms SOL      D/C/E/F  99  88  92  86  komut    0/1000  yon    +20 rota    +20 hata   -1  rota  4720 mm
    +226 ms SOL      D/C/E/F  86  82  89  84  komut    0/1000  yon    +23 rota    +21 hata   +2  rota  4720 mm
    +236 ms SOL      D/C/E/F  86  84  88  80  komut    0/1000  yon    +25 rota    +26 hata   -0  rota  4723 mm
    +246 ms SOL      D/C/E/F  87  83  88  83  komut    0/1000  yon    +28 rota    +33 hata   -4  rota  4727 mm
    +256 ms SOL      D/C/E/F  89  83  87  85  komut    0/1000  yon    +31 rota    +34 hata   -3  rota  4728 mm
    +266 ms SOL      D/C/E/F  85  81  90  87  komut    0/1000  yon    +34 rota    +34 hata   -1  rota  4728 mm
    +277 ms SOL      D/C/E/F  68  82  87  85  komut    0/1000  yon    +37 rota    +35 hata   +2  rota  4728 mm
    +287 ms SOL      D/C/E/F  21  80  86  86  komut    0/1000  yon    +40 rota    +34 hata   +5  rota  4728 mm
    +298 ms SOL      D/C/E/F   0  79  84  86  komut    0/1000  yon    +43 rota    +40 hata   +3  rota  4731 mm
    +308 ms SOL      D/C/E/F   0  78  84  84  komut    0/1000  yon    +46 rota    +47 hata   -1  rota  4735 mm
    +319 ms SOL      D/C/E/F   6  78  82  86  komut    0/1000  yon    +49 rota    +48 hata   +1  rota  4736 mm
    +329 ms SOL      D/C/E/F  37  77  81  84  komut    0/1000  yon    +52 rota    +49 hata   +3  rota  4736 mm
    +339 ms SOL      D/C/E/F  76  67  83  86  komut    0/1000  yon    +55 rota    +55 hata   -1  rota  4740 mm
    +344 ms SOL      D/C/E/F  76  44  83  86  komut    0/1000  yon    +56 rota    +57 hata   -1  rota  4740 mm
    +354 ms SOL_BIT  D/C/E/F  93  17  81  83  komut 1000/ 100  yon    +59 rota    +63 hata   -3  rota  4744 mm
    +366 ms T        D/C/E/F  94   0  80  83  komut 1000/ 100  yon    +63 rota    +63 hata   +0  rota  4744 mm
    +376 ms T        D/C/E/F  94   0  78  82  komut 1000/ 100  yon    +66 rota    +63 hata   +2  rota  4744 mm
    +386 ms T        D/C/E/F  95   7  80  83  komut 1000/ 100  yon    +68 rota    +63 hata   +5  rota  4744 mm
    +396 ms T        D/C/E/F  95  30  79  84  komut 1000/ 100  yon    +70 rota    +69 hata   +1  rota  4748 mm
```

### 2. ROTA_ATLAMA + ROTADAN_KOPMA, ROTA_ATLAMA  (21.48 - 22.42 sn)
Yer: rota 11320 mm: onceki eleman 19 L90S (392 mm geride), sonraki 17 X (220 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1296 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -96 derece farkli
- geri girdigi yer: rota 12856 mm, eleman 13 X'den 24 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 1560 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -126 ms robotun SAGINDA 10 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -104 ms SAG      D/C/E/F  94  81  89  86  komut 1000/   0  yon   +685 rota   +686 hata   -1  rota 11304 mm
     -94 ms SAG      D/C/E/F  88  78  87  97  komut 1000/   0  yon   +683 rota   +687 hata   -4  rota 11304 mm
     -83 ms SAG      D/C/E/F  94  81  86  86  komut 1000/   0  yon   +680 rota   +685 hata   -5  rota 11304 mm
     -73 ms SAG      D/C/E/F  90  81  88  93  komut 1000/   0  yon   +678 rota   +678 hata   -0  rota 11309 mm
     -63 ms SAG      D/C/E/F  93  81  87  89  komut 1000/   0  yon   +676 rota   +673 hata   +2  rota 11311 mm
     -52 ms SAG      D/C/E/F  93  81  88  88  komut 1000/   0  yon   +672 rota   +672 hata   +1  rota 11312 mm
     -41 ms SAG      D/C/E/F  92  84  88  91  komut 1000/   0  yon   +670 rota   +672 hata   -2  rota 11312 mm
     -31 ms SAG      D/C/E/F  97  86  83  85  komut 1000/   0  yon   +667 rota   +666 hata   +1  rota 11315 mm
     -21 ms SAG      D/C/E/F  93  87  85  95  komut 1000/   0  yon   +664 rota   +659 hata   +6  rota 11319 mm
     -10 ms SAG      D/C/E/F  95  89  83  86  komut 1000/   0  yon   +662 rota   +658 hata   +4  rota 11320 mm
      +0 ms SAG      D/C/E/F  94  90  87  91  komut 1000/   0  yon   +659 rota   +657 hata   +1  rota 11320 mm
     +10 ms SAG      D/C/E/F  96  90  86  90  komut 1000/   0  yon   +656 rota   +656 hata   -0  rota 11320 mm
     +30 ms SAG      D/C/E/F  96  90  86  85  komut 1000/   0  yon   +655 rota   +657 hata   -2  rota 11320 mm
     +41 ms SAG      D/C/E/F  93  93  90   1  komut 1000/   0  yon   +647 rota   +645 hata   +2  rota 11328 mm
     +51 ms SAG      D/C/E/F  93  94  89  34  komut 1000/   0  yon   +644 rota   +641 hata   +3  rota 11331 mm
     +61 ms SAG      D/C/E/F  92  94  92  84  komut 1000/   0  yon   +641 rota   +637 hata   +4  rota 11336 mm
     +72 ms SAG      D/C/E/F  89  93  92  88  komut 1000/   0  yon   +638 rota   +634 hata   +3  rota 11339 mm
     +83 ms SAG      D/C/E/F  91  93  84  89  komut 1000/   0  yon   +635 rota   +633 hata   +2  rota 11343 mm
     +91 ms SAG      D/C/E/F  91  90  32  88  komut 1000/   0  yon   +632 rota   +632 hata   -0  rota 11347 mm
    +101 ms SAG_BIT  D/C/E/F  92  90   2  88  komut  100/1000  yon   +629 rota   +631 hata   -2  rota 11351 mm
    +111 ms T        D/C/E/F  88  88  20  86  komut  100/1000  yon   +626 rota   +631 hata   -5  rota 11355 mm
    +121 ms T        D/C/E/F  88  83  70  85  komut  100/1000  yon   +623 rota   +630 hata   -7  rota 11359 mm
    +132 ms T        D/C/E/F  86  62  92  86  komut  100/1000  yon   +621 rota   +630 hata   -9  rota 11363 mm
    +142 ms T        D/C/E/F  87  16  94  88  komut  100/1000  yon   +618 rota   +630 hata  -12  rota 11369 mm
    +155 ms T        D/C/E/F  94   1  94  86  komut  347/1000  yon   +617 rota   +630 hata  -13  rota 11373 mm
    +166 ms T        D/C/E/F  89   9  96  90  komut  526/1000  yon   +616 rota   +630 hata  -14  rota 11377 mm
    +176 ms T        D/C/E/F  95  28  93  83  komut  730/1000  yon   +616 rota   +630 hata  -14  rota 11381 mm
    +187 ms T        D/C/E/F  97  53  97  90  komut  914/1000  yon   +616 rota   +630 hata  -14  rota 11388 mm
    +199 ms T        D/C/E/F  87  59  95  83  komut  894/1000  yon   +617 rota   +630 hata  -14  rota 11392 mm
    +210 ms T        D/C/E/F  95  64  95  84  komut  964/1000  yon   +617 rota   +630 hata  -13  rota 11398 mm
    +223 ms T        D/C/E/F  89  59  95  88  komut  926/1000  yon   +618 rota   +630 hata  -13  rota 11405 mm
    +234 ms T        D/C/E/F  92  58  91  85  komut  934/1000  yon   +618 rota   +630 hata  -12  rota 11411 mm
    +247 ms T        D/C/E/F  85  49  86  81  komut  922/1000  yon   +619 rota   +630 hata  -11  rota 11419 mm
    +257 ms T        D/C/E/F  88  50  88  84  komut  907/1000  yon   +620 rota   +630 hata  -11  rota 11427 mm
    +267 ms T        D/C/E/F  81  55  93  90  komut  858/1000  yon   +620 rota   +630 hata  -10  rota 11433 mm
    +280 ms T        D/C/E/F  21  56  93  90  komut  752/1000  yon   +621 rota   +630 hata  -10  rota 11440 mm
    +292 ms T        D/C/E/F   0  55  90  88  komut  715/1000  yon   +621 rota   +630 hata   -9  rota 11449 mm
    +303 ms T        D/C/E/F  16  43  86  88  komut  694/1000  yon   +622 rota   +630 hata   -9  rota 11456 mm
    +314 ms T        D/C/E/F  72   0  45  60  komut  836/1000  yon   +622 rota   +630 hata   -8  rota 11463 mm
    +323 ms SAG_BAS  D/C/E/F  93  22   0   7  komut 1000/-1000  yon   +623 rota   +630 hata   -8  rota 11470 mm
    +333 ms SAG      D/C/E/F  92  59   6   0  komut 1000/-1000  yon   +623 rota   +630 hata   -7  rota 11477 mm
    +344 ms SAG      D/C/E/F  91  62  55  51  komut 1000/-1000  yon   +624 rota   +630 hata   -7  rota 11483 mm
    +356 ms SAG      D/C/E/F  90  58  84  85  komut 1000/-1000  yon   +624 rota   +630 hata   -6  rota 11492 mm
    +366 ms SAG      D/C/E/F  89  57  83  85  komut 1000/   0  yon   +624 rota   +631 hata   -6  rota 11498 mm
    +376 ms SAG      D/C/E/F  92  63  84  82  komut 1000/   0  yon   +624 rota   +631 hata   -7  rota 11501 mm
    +388 ms SAG      D/C/E/F  90  73  68  86  komut 1000/   0  yon   +623 rota   +630 hata   -7  rota 11505 mm
    +399 ms SAG      D/C/E/F  92  81  57  90  komut 1000/   0  yon   +622 rota   +631 hata   -8  rota 11509 mm
    +410 ms SAG      D/C/E/F  89  81  58  88  komut 1000/   0  yon   +621 rota   +630 hata  -10  rota 11514 mm
    +421 ms SAG      D/C/E/F  69  83  67  91  komut 1000/   0  yon   +619 rota   +630 hata  -11  rota 11520 mm
    +431 ms SAG      D/C/E/F  34  82  80  91  komut 1000/   0  yon   +617 rota   +631 hata  -13  rota 11523 mm
    +442 ms SAG      D/C/E/F   2  81  84  86  komut 1000/   0  yon   +615 rota   +630 hata  -15  rota 11526 mm
    +453 ms SAG      D/C/E/F   4  86  87  95  komut 1000/   0  yon   +613 rota   +631 hata  -18  rota 11531 mm
    +463 ms SAG      D/C/E/F  44  85  89  89  komut 1000/   0  yon   +611 rota   +630 hata  -19  rota 11534 mm
    +473 ms SAG      D/C/E/F  77  83  87  85  komut 1000/   0  yon   +609 rota   +631 hata  -22  rota 11539 mm
    +485 ms SAG      D/C/E/F  91  85  89  85  komut 1000/   0  yon   +606 rota   +631 hata  -25  rota 11544 mm
    +495 ms SAG      D/C/E/F  81  85  90  91  komut 1000/   0  yon   +604 rota   +631 hata  -27  rota 11549 mm
    +505 ms SAG      D/C/E/F  88  86  96  97  komut 1000/   0  yon   +602 rota   +631 hata  -29  rota 11552 mm
    +516 ms SAG      D/C/E/F  89  89  93  85  komut 1000/   0  yon   +599 rota   +631 hata  -32  rota 11556 mm
    +526 ms SAG      D/C/E/F  86  89  93  98  komut 1000/   0  yon   +596 rota   +631 hata  -34  rota 11560 mm
    +538 ms SAG      D/C/E/F  91  90  93  89  komut 1000/   0  yon   +594 rota   +623 hata  -30  rota 11670 mm
    +548 ms SAG      D/C/E/F  85  91  91  91  komut 1000/   0  yon   +591  (ROTADAN KOPUK)
    +558 ms SAG      D/C/E/F  90  92  94  92  komut 1000/   0  yon   +588  (ROTADAN KOPUK)
    +568 ms SAG      D/C/E/F  89  91  97  85  komut 1000/   0  yon   +586  (ROTADAN KOPUK)
    +580 ms SAG      D/C/E/F  90  92  96  86  komut 1000/   0  yon   +582  (ROTADAN KOPUK)
    +591 ms SAG      D/C/E/F  88  91  96  90  komut 1000/   0  yon   +579  (ROTADAN KOPUK)
    +602 ms SAG      D/C/E/F  92  92  94  87  komut 1000/   0  yon   +576  (ROTADAN KOPUK)
    +613 ms SAG      D/C/E/F  89  92  95  89  komut 1000/   0  yon   +573  (ROTADAN KOPUK)
    +624 ms SAG      D/C/E/F  89  92  96  79  komut 1000/   0  yon   +569  (ROTADAN KOPUK)
    +634 ms SAG      D/C/E/F  89  93  93  33  komut 1000/   0  yon   +566  (ROTADAN KOPUK)
    +645 ms SAG      D/C/E/F  89  94  94   0  komut 1000/   0  yon   +563  (ROTADAN KOPUK)
    +655 ms SAG      D/C/E/F  91  93  94   5  komut 1000/   0  yon   +560 rota   +540 hata  +20  rota 12883 mm
    +665 ms SAG      D/C/E/F  90  90  92  51  komut 1000/   0  yon   +557 rota   +540 hata  +17  rota 12887 mm
    +676 ms SAG      D/C/E/F  90  90  92  88  komut 1000/   0  yon   +553 rota   +540 hata  +13  rota 12891 mm
    +687 ms SAG      D/C/E/F  92  89  67  88  komut 1000/   0  yon   +550 rota   +540 hata  +10  rota 12895 mm
    +695 ms SAG      D/C/E/F  92  89  15  88  komut 1000/   0  yon   +548 rota   +540 hata   +8  rota 12899 mm
    +705 ms SAG_BIT  D/C/E/F  89  85   0  87  komut  100/1000  yon   +545 rota   +540 hata   +5  rota 12904 mm
    +717 ms T        D/C/E/F  89  83  26  86  komut  100/1000  yon   +541 rota   +540 hata   +1  rota 12908 mm
    +728 ms T        D/C/E/F  89  79  75  85  komut  100/1000  yon   +538 rota   +540 hata   -2  rota 12913 mm
    +739 ms T        D/C/E/F  90  41  85  86  komut  100/1000  yon   +536 rota   +540 hata   -5  rota 12918 mm
    +751 ms T        D/C/E/F  90   3  86  85  komut  339/1000  yon   +534 rota   +540 hata   -6  rota 12922 mm
    +762 ms T        D/C/E/F  95   0  87  88  komut  439/1000  yon   +532 rota   +540 hata   -8  rota 12927 mm
    +775 ms T        D/C/E/F  91  19  86  86  komut  725/1000  yon   +532 rota   +540 hata   -8  rota 12931 mm
    +787 ms T        D/C/E/F  99  32  83  83  komut  865/1000  yon   +532 rota   +540 hata   -8  rota 12938 mm
    +799 ms T        D/C/E/F  92  36  85  89  komut  863/1000  yon   +532 rota   +540 hata   -8  rota 12944 mm
    +811 ms T        D/C/E/F  97  41  87  85  komut  911/1000  yon   +533 rota   +540 hata   -7  rota 12950 mm
    +822 ms T        D/C/E/F  90  30  86  85  komut  845/1000  yon   +534 rota   +540 hata   -6  rota 12955 mm
    +834 ms T        D/C/E/F  96  20  86  83  komut  788/1000  yon   +535 rota   +540 hata   -5  rota 12962 mm
    +862 ms T        D/C/E/F  91  13  89  90  komut  739/1000  yon   +536 rota   +540 hata   -5  rota 12969 mm
    +872 ms T        D/C/E/F  96   5  88  86  komut  707/1000  yon   +537 rota   +540 hata   -3  rota 12985 mm
    +884 ms T        D/C/E/F  98   2  88  87  komut  710/1000  yon   +538 rota   +540 hata   -3  rota 12993 mm
    +896 ms T        D/C/E/F  98   1  88  85  komut  713/1000  yon   +539 rota   +541 hata   -2  rota 13001 mm
    +908 ms T        D/C/E/F  95   0  87  84  komut  721/1000  yon   +539 rota   +541 hata   -1  rota 13008 mm
    +919 ms T        D/C/E/F  95   0  86  85  komut  743/1000  yon   +540 rota   +541 hata   -0  rota 13015 mm
    +929 ms T        D/C/E/F  95   0  89  85  komut  729/1000  yon   +541 rota   +541 hata   +0  rota 13028 mm
    +940 ms T        D/C/E/F  93   1  88  86  komut  749/1000  yon   +542 rota   +541 hata   +1  rota 13036 mm
    +953 ms T        D/C/E/F  96  10  89  86  komut  772/1000  yon   +543 rota   +541 hata   +2  rota 13044 mm
    +966 ms T        D/C/E/F  91  24  89  84  komut  853/1000  yon   +544 rota   +541 hata   +3  rota 13053 mm
    +978 ms T        D/C/E/F  96  35  86  83  komut  944/1000  yon   +545 rota   +541 hata   +4  rota 13061 mm
    +988 ms T        D/C/E/F  93  54  86  85  komut 1000/ 985  yon   +546 rota   +541 hata   +5  rota 13069 mm
```

## Kavsaklar
- eleman 27 X, 14.8 sn: K algisi yok, donus [('SAG', -20)], yon degisimi -21 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X, 17.4 sn: K algisi VAR, donus [('SOL', 1)], yon degisimi +2 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 21.8 sn: K algisi yok, donus [('SAG', -78)], yon degisimi -30 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 22.1 sn: K algisi yok, donus -, yon degisimi -31 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  792 |  1.0 /  0.3 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  781 |  3.7 /  1.0 |  0.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  716 |  7.4 /  1.8 |  4.0 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  533 | 19.9 /  5.8 |  8.2 | 0 |  35% | 1
 1 L90S  -> 34 L90S  |  616 |  767 |  8.6 /  1.9 |  5.1 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  492 | 38.1 / 12.9 |  5.1 | 1 |  47% | 1
32 R90S  -> 31 L90S  |  316 |  669 | 10.4 /  3.4 | 12.0 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  654 | 14.9 /  4.1 |  5.7 | 0 |  73% | 1
30 R90S  -> 29 L45S  |  324 |  585 | 23.5 /  6.3 |  5.0 | 0 |  53% | 1
28 L90S  -> 27 X     |  344 |  666 | 12.2 /  4.0 |  4.6 | 0 |  72% | 2
24 L90C  -> 23 X     |  280 |  690 | 12.2 /  4.1 |  6.4 | 2 |  86% | 1
23 X     -> 22 R90C  |  452 |  793 |  1.8 /  0.7 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  743 | 13.1 /  3.5 |  8.4 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  548 | 13.9 /  3.5 | 17.4 | 0 |  85% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.35 | SOL |  +81 |  362 | 10 L90C (-25) | kose | 11/66/83/84
  2.54 | SAG |  -84 |  365 | 9 R90C (-23) | kose | 95/85/55/27
  3.24 | SAG |  -76 |  332 | 8 R90C (-20) | kose | 93/92/68/29
  4.41 | SOL |  +85 |  377 | 7 L90C (-31) | kose | 5/62/88/88
  5.57 | SOL |  +85 |  380 | 5 L90C (-20) | kose | 6/48/88/89
  6.25 | SOL |  +56 |  284 | 4 L60S (-40) | kose | 23/3/88/87
  7.06 | SAG |  -57 |  284 | 3 R60S (-33) | kose | 91/90/91/0
  7.71 | SAG |  -96 |  440 | 2 R90S (-41) | kose | 96/83/55/16
  8.35 | SOL |  +77 |  354 | 2 R90S (+193) | TERS | 0/89/85/91
  9.59 | SOL | +141 |  560 | 34 L90S (-46) | kose | 5/77/51/89
 10.39 | SAG |  -26 |  191 | 33 L45S (+210) | ters_kipirti | 96/95/97/19
 10.74 | SAG |  -72 |  365 | 32 R90S (-8) | kose | 91/14/2/17
 11.53 | SOL |  +91 |  425 | 31 L90S (-48) | kose | 25/81/36/89
 12.27 | SAG | -112 |  471 | 30 R90S (-114) | kose | 95/92/38/7
 13.01 | SOL |  +28 |  194 | 29 L45S (-135) | kose | 20/87/91/91
 13.49 | SOL |  +31 |  204 | 29 L45S (+36) | kose | 25/85/86/91
 13.95 | SOL |  +92 |  444 | 28 L90S (-8) | kose | 6/37/45/86
 14.62 | SAG |   -0 |   29 | 28 L90S (+214) | ters_kipirti | 99/93/69/16
 14.80 | SAG |  -20 |  162 | 27 X (-78) | kavsakta | 91/80/86/33
 15.32 | SOL |  +77 |  334 | 26 L90C (-13) | kose | 13/50/80/89
 16.00 | SOL |  +82 |  354 | 25 L90C (-27) | kose | 8/65/93/88
 16.69 | SOL |  +76 |  330 | 24 L90C (-24) | kose | 8/81/86/86
 17.42 | SOL |   +1 |    8 | 23 X (-76) | kavsakta | 22/76/78/84
 17.90 | SAG |  -90 |  418 | 22 R90C (-40) | kose | 92/89/54/12
 18.61 | SOL |  +66 |  293 | 21 L90C (+4) | kose | 7/60/82/87
 19.15 | SOL |  +74 |  318 | 20 L90C (-23) | kose | 1/83/88/85
 20.17 | SOL |  +97 |  444 | 19 L90S (-48) | kose | 21/63/84/85
 20.81 | SAG |  -31 |  193 | 18 R90S (-72) | kose | 93/84/93/19
 21.19 | SAG |  -75 |  393 | 18 R90S (+28) | kose | 97/82/3/19
 21.80 | SAG |  -78 |  382 | 17 X (-70) | kavsakta | 93/22/0/7
 22.61 | SOL |  +87 |  434 | 12 L90S (-49) | kose | 11/22/29/86
 23.24 | SAG |  -27 |  177 | 12 L90S (+164) | ters_kipirti | 95/84/83/17
 23.85 | SOL |  +71 |  392 | 11 L90C (-55) | kose | 25/92/92/91
 25.71 | SOL |  +32 |  316 | 10 L90C (-33) | kose | 7/30/77/76

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.35 | Sol | 11 | 66 | Yay | S viraj sonu |
| 2 | 2.54 | Sağ | 27 | 55 | Yay | S viraj 2 |
| 3 | 3.24 | Sağ | 29 | 68 | Yay | S viraj 1 |
| 4 | 4.41 | Sol | 5 | 62 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.57 | Sol | 6 | 48 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.25 | Sol | 23 | 3 | Keskin | çapraz sonu |
| 7 | 7.06 | Sağ | 0 | 91 | Yay | çapraz başlangıcı |
| 8 | 7.71 | Sağ | 16 | 55 | Yay | iç basamak |
| 9 | 8.35 | Sol | 0 | 89 | Yay | iç basamak |
| 10 | 9.59 | Sol | 5 | 77 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.39 | Sağ | 19 | 97 | Yay | zikzak çıkışı |
| 12 | 10.74 | Sağ | 17 | 2 | Keskin | zikzak 3. köşe |
| 13 | 11.53 | Sol | 25 | 81 | Yay | zikzak 2. köşe |
| 14 | 12.27 | Sağ | 7 | 38 | Keskin | zikzak 1. köşe |
| 15 | 13.01 | Sol | 20 | 87 | Yay | zikzak girişi |
| 16 | 13.49 | Sol | 25 | 85 | Yay | zikzak girişi |
| 17 | 13.95 | Sol | 6 | 37 | Keskin | sol kenar köşesi |
| 18 | 14.62 | Sağ | 16 | 69 | Yay | sol kenar köşesi |
| 19 | 14.80 | Sağ | 33 | 86 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 20 | 15.32 | Sol | 13 | 50 | Yay | yuvarlak kare 3. köşe |
| 21 | 16.00 | Sol | 8 | 65 | Yay | yuvarlak kare 2. köşe |
| 22 | 16.69 | Sol | 8 | 81 | Yay | yuvarlak kare 1. köşe |
| 23 | 17.42 | Sol | 22 | 76 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 24 | 17.90 | Sağ | 12 | 54 | Yay | yuvarlak kare girişi |
| 25 | 18.61 | Sol | 7 | 60 | Yay | sol alt yuvarlak köşe 2 |
| 26 | 19.15 | Sol | 1 | 83 | Yay | sol alt yuvarlak köşe |
| 27 | 20.17 | Sol | 21 | 63 | Yay | alt basamak |
| 28 | 20.81 | Sağ | 19 | 93 | Yay | kare çıkışı |
| 29 | 21.19 | Sağ | 19 | 3 | Keskin | kare çıkışı |
| 30 | 21.80 | Sağ | 7 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 31 | 22.61 | Sol | 11 | 22 | Keskin | sağ kare girişi |
| 32 | 23.24 | Sağ | 17 | 83 | Yay | sağ kare girişi |
| 33 | 23.85 | Sol | 25 | 92 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.08 | 0.12 | Sağ | 68 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.09 | 0.09 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.27 | 1.31 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.31 | 1.31 | Sağ | 57 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.34 | 1.35 | Sol | 11 | altı | S viraj sonu | 1.35 sn dönüş başladı (okuma 11), 81° / 362 ms |
| 1.37 | 1.38 | Sol | 34 | altı | S viraj sonu | Yeni dönüş yok |
| 1.65 | 1.66 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.68 | 1.69 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.73 | 1.75 | Sol | 63 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.48 | 2.50 | Sağ | 68 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.54 | 2.54 | Sağ | 27 | altı | S viraj 2 | 2.54 sn dönüş başladı (okuma 27), 84° / 365 ms |
| 2.57 | 2.58 | Sağ | 15 | altı | S viraj 2 | Yeni dönüş yok |
| 2.61 | 2.62 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.83 | 2.84 | Sağ | 27 | altı | S viraj 1 | Yeni dönüş yok |
| 2.86 | 2.86 | Sağ | 46 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.18 | 3.20 | Sağ | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.23 | 3.24 | Sağ | 29 | altı | S viraj 1 | 3.24 sn dönüş başladı (okuma 29), 76° / 332 ms |
| 3.27 | 3.28 | Sağ | 35 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.50 | 3.50 | Sağ | 70 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.52 | 3.53 | Sağ | 8 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.40 | 4.40 | Sol | 47 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.44 | 4.44 | Sol | 39 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.72 | 4.72 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.75 | 4.75 | Sol | 18 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.10 | 5.10 | Sol | 61 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.57 | 5.57 | Sol | 55 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.59 | 5.59 | Sol | 57 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.88 | 5.89 | Sol | 15 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.91 | 5.91 | Sol | 24 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.25 | 6.25 | Sol | 23 | altı | çapraz sonu | 6.25 sn dönüş başladı (okuma 23), 56° / 284 ms, keskin köşe |
| 6.27 | 6.28 | Sol | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 6.45 | 6.46 | Sol | 11 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.49 | 6.49 | Sol | 46 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.04 | 7.04 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.07 | 7.08 | Sağ | 13 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.27 | 7.27 | Sağ | 40 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.30 | 7.31 | Sağ | 20 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.71 | 7.71 | Sağ | 16 | altı | iç basamak | 7.71 sn dönüş başladı (okuma 16), 96° / 440 ms, keskin köşe |
| 7.73 | 7.73 | Sağ | 51 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.08 | 8.08 | Sağ | 46 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.11 | 8.11 | Sağ | 55 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.31 | 8.33 | Sol | 12 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.39 | 8.42 | Sol | 12 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.46 | 8.48 | Sol | 13 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.63 | 8.64 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.68 | 8.68 | Sol | 37 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.53 | 9.54 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.59 | 9.59 | Sol | 62 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.61 | 9.61 | Sol | 60 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.09 | 10.09 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.11 | 10.12 | Sol | 10 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.36 | 10.39 | Sağ | 19 | altı | zikzak çıkışı | 10.39 sn dönüş başladı (okuma 19), 26° / 191 ms, keskin köşe |
| 10.51 | 10.53 | Sağ | 19 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.59 | 10.64 | Sağ | 60 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.73 | 10.74 | Sağ | 17 | altı | zikzak 3. köşe | 10.74 sn dönüş başladı (okuma 17), 72° / 365 ms, keskin köşe |
| 10.77 | 10.77 | Sağ | 40 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.06 | 11.06 | Sağ | 51 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.53 | 11.53 | Sol | 25 | altı | zikzak 2. köşe | 11.53 sn dönüş başladı (okuma 25), 91° / 425 ms, keskin köşe |
| 11.90 | 11.90 | Sol | 27 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.26 | 12.26 | Sağ | 60 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.29 | 12.29 | Sağ | 44 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.66 | 12.67 | Sağ | 18 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.69 | 12.69 | Sağ | 29 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.96 | 13.02 | Sol | 10 | altı | zikzak girişi | 13.01 sn dönüş başladı (okuma 20), 28° / 194 ms, keskin köşe |
| 13.09 | 13.10 | Sol | 21 | altı | zikzak girişi | Yeni dönüş yok |
| 13.14 | 13.17 | Sol | 57 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.14 | 13.18 | Sağ | 42 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.19 | 13.23 | Sol | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.47 | 13.49 | Sol | 25 | altı | zikzak girişi | 13.49 sn dönüş başladı (okuma 25), 31° / 204 ms, keskin köşe |
| 13.62 | 13.63 | Sol | 25 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.95 | 13.95 | Sol | 60 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.96 | 13.97 | Sol | 8 | altı | sol kenar köşesi | Yeni dönüş yok |
| 14.34 | 14.34 | Sol | 24 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.36 | 14.36 | Sol | 33 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.62 | 14.62 | Sağ | 16 | altı | sol kenar köşesi | 14.62 sn dönüş başladı (okuma 16), 0° / 29 ms, keskin köşe |
| 14.65 | 14.65 | Sol | 50 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.68 | 14.69 | Sol | 10 | altı | sol kenar köşesi sonrası | Kavşak |
| 14.73 | 14.90 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) | 14.80 sn dönüş başladı (okuma 33), 20° / 162 ms |
| 15.32 | 15.32 | Sol | 13 | altı | yuvarlak kare 3. köşe | 15.32 sn dönüş başladı (okuma 13), 77° / 334 ms |
| 15.35 | 15.36 | Sol | 22 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.58 | 15.61 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.99 | 16.00 | Sol | 8 | altı | yuvarlak kare 2. köşe | 16.00 sn dönüş başladı (okuma 8), 82° / 354 ms |
| 16.02 | 16.02 | Sol | 27 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.09 | 16.11 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.21 | 16.23 | Sol | 69 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.27 | 16.29 | Sol | 14 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.31 | 16.32 | Sol | 21 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.43 | 16.50 | Sağ | 60 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.68 | 16.69 | Sol | 8 | altı | yuvarlak kare 1. köşe | 16.69 sn dönüş başladı (okuma 8), 76° / 330 ms |
| 16.71 | 16.73 | Sol | 10 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.79 | 16.80 | Sağ | 60 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.94 | 16.94 | Sol | 71 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.97 | 16.98 | Sol | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.41 | 17.42 | Sol | 22 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.42 sn dönüş başladı (okuma 22), 1° / 8 ms |
| 17.43 | 17.43 | Sağ | 46 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.44 | 17.44 | Sol | 33 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 17.45 | 17.45 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.86 | 17.86 | Sağ | 61 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.89 | 17.90 | Sağ | 12 | altı | yuvarlak kare girişi | 17.90 sn dönüş başladı (okuma 12), 90° / 418 ms |
| 17.93 | 17.94 | Sağ | 24 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 18.23 | 18.24 | Sağ | 26 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.27 | 18.27 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.53 | 18.54 | Sol | 64 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.61 | 18.61 | Sol | 71 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.64 | 18.64 | Sol | 19 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 18.84 | 18.84 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.88 | 18.88 | Sol | 28 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.14 | 19.14 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.17 | 19.18 | Sol | 13 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.40 | 19.41 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.44 | 19.44 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.17 | 20.17 | Sol | 21 | altı | alt basamak | 20.17 sn dönüş başladı (okuma 21), 97° / 444 ms, keskin köşe |
| 20.19 | 20.19 | Sol | 30 | altı | alt basamak | Yeni dönüş yok |
| 20.53 | 20.53 | Sol | 65 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.55 | 20.55 | Sol | 34 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.69 | 20.71 | Sağ | 9 | altı | kare çıkışı | Yeni dönüş yok |
| 20.80 | 20.90 | Sağ | 8 | altı | kare çıkışı | 20.81 sn dönüş başladı (okuma 19), 31° / 193 ms, keskin köşe |
| 20.93 | 20.94 | Sağ | 34 | altı | kare çıkışı | Yeni dönüş yok |
| 21.03 | 21.07 | Sol | 58 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.19 | 21.19 | Sağ | 19 | altı | kare çıkışı | 21.19 sn dönüş başladı (okuma 19), 75° / 393 ms, keskin köşe |
| 21.21 | 21.21 | Sağ | 37 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.53 | 21.53 | Sağ | 34 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.76 | 21.76 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.78 | 21.79 | Sol | 16 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.79 | 21.79 | Sağ | 60 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.82 | 21.82 | Sağ | 51 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.90 | 21.91 | Sol | 34 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.94 | 21.94 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.11 | 22.11 | Sağ | 33 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.14 | 22.14 | Sağ | 51 | üstü veya eşit | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 22.61 | 22.61 | Sol | 11 | altı | sağ kare girişi | 22.61 sn dönüş başladı (okuma 11), 87° / 434 ms, keskin köşe |
| 22.63 | 22.63 | Sol | 56 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.97 | 22.97 | Sol | 32 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.99 | 22.99 | Sol | 23 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.20 | 23.24 | Sağ | 17 | altı | sağ kare girişi | 23.24 sn dönüş başladı (okuma 17), 27° / 177 ms, keskin köşe |
| 23.33 | 23.36 | Sağ | 11 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 23.83 | 23.85 | Sol | 25 | altı | sağ alt yuvarlak köşe | 23.85 sn dönüş başladı (okuma 25), 71° / 392 ms |
| 23.90 | 23.91 | Sol | 32 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.14 | 24.15 | Sol | 37 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.20 | 24.21 | Sol | 22 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.65 | 25.65 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.67 | 25.67 | Sağ | 45 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.67 | 25.67 | Sol | 57 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.70 | 25.70 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.72 | 25.73 | Sağ | 69 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.73 | 25.74 | Sol | 36 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 26.01 | 26.05 | Sağ | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Kavşak |
| 26.02 | 26.05 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.6, 8 R90C 3.3, 7 L90C 4.5, 6 GAP 5.1, 5 L90C 5.6, 4 L60S 6.3, 3 R60S 7.1, 2 R90S 7.8, 1 L90S 8.5, 34 L90S 9.7, 33 L45S 10.0, 32 R90S 10.8, 31 L90S 11.6, 30 R90S 12.4, 29 L45S 13.3, 28 L90S 14.0, 27 X 15.0, 26 L90C 15.3, 25 L90C 16.0, 24 L90C 16.7, 23 X 17.5, 22 R90C 18.0, 21 L90C 18.6, 20 L90C 19.2, 19 L90S 20.3, 18 R90S 21.0, 17 X 22.0, 16 L90S 22.1, 15 L90S 22.1, 14 L90S 22.1, 13 X 22.1, 12 L90S 22.7, 11 L90C 24.0

Gorseller:
- docs/analiz/pb_v26_g1_test1/2026-11-26-pb-v26-g1-test1_kart.png
- docs/analiz/pb_v26_g1_test1/2026-11-26-pb-v26-g1-test1_donusler.png
- docs/analiz/pb_v26_g1_test1/2026-11-26-pb-v26-g1-test1_genel.png
- docs/analiz/pb_v26_g1_test1/2026-11-26-pb-v26-g1-test1_yon.png
- docs/analiz/pb_v26_g1_test1/2026-11-26-pb-v26-g1-test1_olay1.png
- docs/analiz/pb_v26_g1_test1/2026-11-26-pb-v26-g1-test1_olay2.png
