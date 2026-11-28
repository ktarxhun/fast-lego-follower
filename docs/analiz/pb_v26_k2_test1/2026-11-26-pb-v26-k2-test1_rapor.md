# Kosu analizi: 2026-11-26-pb-v26-k2-test1

Kaynak: YOGUN bellek kaydi (2510 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 4.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +5 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12432 / 14096 mm ilerledi).
Son durum: DUR. Donus 36 (kose 25, duzlukte duzeltme 1, kavsakta 1, ters taraf kipirtisi 7, TERS 2), donuslerde toplam 11.3 sn. Ani teker komut degisimi 139 (5.1/sn).

## Kritik olaylar

### 1. TERS_DONUS  (8.42 - 8.84 sn)
Yer: rota 4490 mm: onceki eleman 2 R90S (110 mm geride), sonraki 1 L90S (206 mm ileride)
- robot SOL dondu (+85 derece, 413 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 25/96/96/85
- olaydan once cizgi: -132 ms robotun SOLUNDA 13 mm, -120 ms robotun SOLUNDA 13 mm, -108 ms robotun SAGINDA 4 mm, -19 ms robotun SOLUNDA 52 mm, -9 ms robotun SOLUNDA 49 mm
- olaydan onceki 9 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -108 ms T        D/C/E/F  98  69  92  80  komut  996/ 923  yon    -24 rota     -3 hata  -21  rota  4426 mm
     -96 ms T        D/C/E/F  95  81  93  82  komut  987/ 972  yon    -24 rota     -3 hata  -20  rota  4433 mm
     -85 ms T        D/C/E/F  93  88  93  81  komut 1000/ 878  yon    -23 rota     -3 hata  -20  rota  4437 mm
     -73 ms T        D/C/E/F  98  90  94  83  komut 1000/ 897  yon    -23 rota     -4 hata  -19  rota  4444 mm
     -61 ms T        D/C/E/F  93  91  93  83  komut 1000/ 923  yon    -22 rota     -4 hata  -18  rota  4449 mm
     -51 ms T        D/C/E/F  92  91  95  82  komut 1000/ 929  yon    -22 rota     -4 hata  -17  rota  4458 mm
     -41 ms T        D/C/E/F  89  96  96  84  komut 1000/ 948  yon    -21 rota     -4 hata  -17  rota  4464 mm
     -29 ms T        D/C/E/F  78  96  96  85  komut  981/ 978  yon    -21 rota     -4 hata  -18  rota  4470 mm
     -19 ms T        D/C/E/F  61  96  97  86  komut  931/1000  yon    -21 rota     -3 hata  -18  rota  4478 mm
      -9 ms T        D/C/E/F  44  98  95  84  komut  895/1000  yon    -21 rota     -3 hata  -18  rota  4485 mm
      +0 ms SOL_BAS  D/C/E/F  25  96  96  85  komut -1000/1000  yon    -21 rota     -2 hata  -19  rota  4490 mm
     +10 ms SOL      D/C/E/F   7  93  94  83  komut -1000/1000  yon    -21 rota     -2 hata  -19  rota  4497 mm
     +20 ms SOL      D/C/E/F   0  91  95  85  komut -1000/1000  yon    -21 rota     -2 hata  -19  rota  4503 mm
     +30 ms SOL      D/C/E/F   0  92  93  82  komut -1000/1000  yon    -21 rota     -2 hata  -19  rota  4509 mm
     +40 ms SOL      D/C/E/F   0  91  93  85  komut -1000/1000  yon    -20 rota     -2 hata  -18  rota  4513 mm
     +50 ms SOL      D/C/E/F   0  88  94  84  komut    0/1000  yon    -20 rota     -2 hata  -18  rota  4516 mm
     +60 ms SOL      D/C/E/F   4  88  93  82  komut    0/1000  yon    -19 rota     -2 hata  -17  rota  4520 mm
     +70 ms SOL      D/C/E/F   3  87  94  87  komut    0/1000  yon    -18 rota     -2 hata  -16  rota  4523 mm
     +80 ms SOL      D/C/E/F   2  88  94  84  komut    0/1000  yon    -17 rota     -2 hata  -15  rota  4527 mm
     +91 ms SOL      D/C/E/F   2  84  91  83  komut    0/1000  yon    -15 rota     -2 hata  -13  rota  4534 mm
    +101 ms SOL      D/C/E/F   0  84  92  86  komut    0/1000  yon    -14 rota     -2 hata  -12  rota  4537 mm
    +111 ms SOL      D/C/E/F   0  85  91  84  komut    0/1000  yon    -12 rota     -2 hata  -10  rota  4542 mm
    +121 ms SOL      D/C/E/F   0  82  87  85  komut    0/1000  yon    -10 rota     -2 hata   -8  rota  4546 mm
    +131 ms SOL      D/C/E/F  13  82  87  86  komut    0/1000  yon     -9 rota     -2 hata   -7  rota  4550 mm
    +141 ms SOL      D/C/E/F  41  83  86  82  komut    0/1000  yon     -6 rota     -2 hata   -4  rota  4570 mm
    +151 ms SOL      D/C/E/F  68  84  86  84  komut    0/1000  yon     -4 rota     -2 hata   -2  rota  4606 mm
    +162 ms SOL      D/C/E/F  91  84  83  82  komut    0/1000  yon     -2 rota     -2 hata   -0  rota  4642 mm
    +172 ms SOL      D/C/E/F  96  83  86  82  komut    0/1000  yon     +0 rota     -1 hata   +1  rota  4669 mm
    +183 ms SOL      D/C/E/F  89  72  83  82  komut    0/1000  yon     +3 rota     -0 hata   +3  rota  4698 mm
    +194 ms SOL      D/C/E/F 100  70  84  86  komut    0/1000  yon     +5 rota     +1 hata   +4  rota  4701 mm
    +204 ms SOL      D/C/E/F  97  79  85  84  komut    0/1000  yon     +8 rota     +3 hata   +5  rota  4705 mm
    +215 ms SOL      D/C/E/F  96  80  84  82  komut    0/1000  yon    +11 rota     +7 hata   +5  rota  4709 mm
    +225 ms SOL      D/C/E/F  90  77  86  85  komut    0/1000  yon    +13 rota    +10 hata   +4  rota  4713 mm
    +235 ms SOL      D/C/E/F  90  77  81  77  komut    0/1000  yon    +16 rota    +15 hata   +1  rota  4717 mm
    +245 ms SOL      D/C/E/F  89  79  78  80  komut    0/1000  yon    +18 rota    +18 hata   -0  rota  4720 mm
    +255 ms SOL      D/C/E/F  90  81  82  81  komut    0/1000  yon    +21 rota    +18 hata   +2  rota  4720 mm
    +265 ms SOL      D/C/E/F  94  84  80  78  komut    0/1000  yon    +23 rota    +22 hata   +1  rota  4722 mm
    +275 ms SOL      D/C/E/F  89  83  81  83  komut    0/1000  yon    +26 rota    +28 hata   -3  rota  4726 mm
    +285 ms SOL      D/C/E/F  94  86  83  79  komut    0/1000  yon    +28 rota    +32 hata   -4  rota  4728 mm
    +295 ms SOL      D/C/E/F  92  87  85  81  komut    0/1000  yon    +31 rota    +32 hata   -1  rota  4728 mm
    +305 ms SOL      D/C/E/F  86  86  84  81  komut    0/1000  yon    +33 rota    +33 hata   +1  rota  4728 mm
    +316 ms SOL      D/C/E/F  80  91  86  80  komut    0/1000  yon    +36 rota    +32 hata   +4  rota  4728 mm
    +326 ms SOL      D/C/E/F  56  88  86  81  komut    0/1000  yon    +39 rota    +39 hata   -1  rota  4732 mm
    +336 ms SOL      D/C/E/F  31  91  88  79  komut    0/1000  yon    +42 rota    +47 hata   -5  rota  4736 mm
    +346 ms SOL      D/C/E/F   6  91  88  79  komut    0/1000  yon    +45 rota    +47 hata   -3  rota  4736 mm
    +356 ms SOL      D/C/E/F   0  93  90  80  komut    0/1000  yon    +47 rota    +47 hata   +1  rota  4736 mm
    +366 ms SOL      D/C/E/F   0  90  91  81  komut    0/1000  yon    +50 rota    +52 hata   -2  rota  4739 mm
    +389 ms SOL      D/C/E/F  22  87  92  81  komut    0/1000  yon    +52 rota    +55 hata   -3  rota  4741 mm
    +399 ms SOL      D/C/E/F  96  26  93  81  komut    0/1000  yon    +60 rota    +61 hata   -1  rota  4744 mm
    +401 ms SOL      D/C/E/F  96  26  93  81  komut    0/1000  yon    +60 rota    +61 hata   -1  rota  4744 mm
    +413 ms SOL_BIT  D/C/E/F  94   1  88  78  komut 1000/   0  yon    +64 rota    +61 hata   +3  rota  4744 mm
    +423 ms T        D/C/E/F  92   0  90  77  komut 1000/   0  yon    +66 rota    +61 hata   +6  rota  4744 mm
    +434 ms T        D/C/E/F  92   7  88  79  komut 1000/   0  yon    +69 rota    +67 hata   +2  rota  4748 mm
    +447 ms T        D/C/E/F  93  41  85  79  komut 1000/   0  yon    +72 rota    +73 hata   -1  rota  4752 mm
    +457 ms T        D/C/E/F  90  71  75  82  komut 1000/   0  yon    +74 rota    +73 hata   +1  rota  4752 mm
```

### 2. ROTA_ATLAMA + ROTA_ATLAMA  (17.74 - 18.43 sn)
Yer: rota 8897 mm: onceki eleman 24 L90C (77 mm geride), sonraki 23 X (203 mm ileride)
- 300 mm robot yolunda rota 608 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -55 ms robotun SOLUNDA 4 mm, -45 ms robotun SAGINDA 9 mm, -34 ms robotun SAGINDA 8 mm, -23 ms robotun SOLUNDA 7 mm, -12 ms robotun SOLUNDA 13 mm
```
    -102 ms T        D/C/E/F  99  17  72  83  komut  850/1000  yon   +533 rota   +539 hata   -6  rota  8824 mm
     -90 ms T        D/C/E/F  97  13  64  83  komut  856/1000  yon   +534 rota   +540 hata   -7  rota  8836 mm
     -78 ms T        D/C/E/F  71  10  61  83  komut  820/1000  yon   +534 rota   +540 hata   -6  rota  8843 mm
     -70 ms SOL_BAS  D/C/E/F  14   5  62  82  komut -1000/1000  yon   +535 rota   +540 hata   -5  rota  8851 mm
     -59 ms SOL      D/C/E/F   4   0  51  67  komut -1000/1000  yon   +535 rota   +540 hata   -5  rota  8858 mm
     -55 ms SOL_BIT  D/C/E/F   4   0  51  10  komut  960/ 960  yon   +536 rota   +540 hata   -4  rota  8861 mm
     -45 ms T        D/C/E/F  50   0   3   3  komut 1000/ 887  yon   +536 rota   +540 hata   -4  rota  8867 mm
     -34 ms T        D/C/E/F  96   0   8  56  komut 1000/ 720  yon   +537 rota   +540 hata   -3  rota  8875 mm
     -23 ms T        D/C/E/F  94   0  60  84  komut  712/1000  yon   +538 rota   +540 hata   -2  rota  8881 mm
     -12 ms T        D/C/E/F  97   0  84  85  komut  674/1000  yon   +539 rota   +540 hata   -1  rota  8889 mm
      +0 ms T        D/C/E/F  97   3  83  84  komut  732/1000  yon   +540 rota   +540 hata   -1  rota  8897 mm
     +10 ms T        D/C/E/F  97   9  81  82  komut  762/1000  yon   +540 rota   +541 hata   -0  rota  8904 mm
     +22 ms T        D/C/E/F  97  17  83  80  komut  838/1000  yon   +541 rota   +541 hata   -0  rota  8911 mm
     +32 ms T        D/C/E/F  96  23  85  82  komut  811/1000  yon   +541 rota   +542 hata   -0  rota  8917 mm
     +44 ms T        D/C/E/F  97  44  84  82  komut  941/1000  yon   +542 rota   +542 hata   +0  rota  8926 mm
     +55 ms T        D/C/E/F  97  65  84  81  komut 1000/ 874  yon   +543 rota   +542 hata   +1  rota  8934 mm
     +67 ms T        D/C/E/F  97  74  85  81  komut 1000/ 844  yon   +544 rota   +542 hata   +2  rota  8941 mm
     +79 ms T        D/C/E/F  95  86  84  83  komut 1000/ 896  yon   +545 rota   +542 hata   +3  rota  8951 mm
    +107 ms T        D/C/E/F  95  87  80  83  komut 1000/ 888  yon   +545 rota   +542 hata   +4  rota  8960 mm
    +117 ms T        D/C/E/F  93  86  58  83  komut 1000/ 793  yon   +546 rota   +541 hata   +5  rota  8979 mm
    +129 ms T        D/C/E/F  95  86  53  84  komut 1000/ 834  yon   +546 rota   +541 hata   +5  rota  8988 mm
    +142 ms T        D/C/E/F  96  86  48  84  komut 1000/ 830  yon   +546 rota   +541 hata   +5  rota  8998 mm
    +155 ms T        D/C/E/F  94  88  43  85  komut 1000/ 816  yon   +545 rota   +541 hata   +4  rota  9007 mm
    +165 ms T        D/C/E/F  91  88  43  86  komut 1000/ 827  yon   +545 rota   +541 hata   +4  rota  9016 mm
    +176 ms T        D/C/E/F  93  89  45  84  komut 1000/ 845  yon   +545 rota   +541 hata   +4  rota  9023 mm
    +188 ms T        D/C/E/F  92  90  48  85  komut 1000/ 865  yon   +544 rota   +541 hata   +3  rota  9032 mm
    +200 ms T        D/C/E/F  93  88  51  84  komut 1000/ 904  yon   +544 rota   +541 hata   +3  rota  9039 mm
    +210 ms T        D/C/E/F  94  88  65  85  komut  985/ 974  yon   +543 rota   +541 hata   +2  rota  9046 mm
    +220 ms T        D/C/E/F  95  87  72  84  komut  945/1000  yon   +542 rota   +541 hata   +1  rota  9056 mm
    +232 ms T        D/C/E/F  96  87  78  85  komut  947/1000  yon   +542 rota   +541 hata   +1  rota  9063 mm
    +243 ms T        D/C/E/F  96  87  83  84  komut  930/1000  yon   +542 rota   +541 hata   +0  rota  9071 mm
    +253 ms T        D/C/E/F  94  88  84  83  komut  938/1000  yon   +541 rota   +541 hata   +0  rota  9081 mm
    +264 ms T        D/C/E/F  96  86  86  83  komut  969/ 990  yon   +541 rota   +541 hata   +0  rota  9088 mm
    +275 ms T        D/C/E/F  97  83  83  84  komut  975/ 984  yon   +541 rota   +541 hata   +0  rota  9098 mm
    +286 ms T        D/C/E/F  97  82  82  83  komut  978/ 981  yon   +541 rota   +541 hata   -0  rota  9106 mm
    +298 ms T        D/C/E/F  94  80  80  84  komut  983/ 976  yon   +541 rota   +541 hata   -0  rota  9116 mm
    +309 ms T        D/C/E/F  97  81  80  84  komut  980/ 979  yon   +541 rota   +541 hata   -0  rota  9123 mm
    +321 ms T        D/C/E/F  96  80  76  83  komut  987/ 972  yon   +541 rota   +541 hata   -0  rota  9133 mm
    +332 ms T        D/C/E/F  95  78  75  83  komut  985/ 974  yon   +541 rota   +541 hata   +0  rota  9236 mm
    +343 ms T        D/C/E/F  96  79  71  85  komut 1000/ 932  yon   +541 rota   +541 hata   -0  rota  9443 mm
    +355 ms T        D/C/E/F  94  77  58  82  komut 1000/ 895  yon   +541 rota   +541 hata   -0  rota  9473 mm
    +367 ms T        D/C/E/F  94  78  46  82  komut 1000/ 826  yon   +541 rota   +541 hata   -0  rota  9480 mm
    +379 ms T        D/C/E/F  95  78  30  62  komut 1000/ 685  yon   +541 rota   +541 hata   -0  rota  9491 mm
    +390 ms T        D/C/E/F  94  78  17  56  komut 1000/ 589  yon   +541 rota   +541 hata   -0  rota  9498 mm
    +400 ms T        D/C/E/F  93  77   0  57  komut 1000/ 555  yon   +541 rota   +541 hata   -0  rota  9506 mm
    +410 ms T        D/C/E/F  95  79   0  73  komut 1000/ 620  yon   +540 rota   +541 hata   -1  rota  9513 mm
    +420 ms T        D/C/E/F  92  76  10  82  komut 1000/ 725  yon   +540 rota   +541 hata   -1  rota  9522 mm
    +431 ms T        D/C/E/F  93  77  35  82  komut 1000/ 882  yon   +540 rota   +541 hata   -1  rota  9529 mm
    +444 ms T        D/C/E/F  95  76  63  46  komut 1000/ 949  yon   +539 rota   +541 hata   -1  rota  9539 mm
    +449 ms SAG_BAS  D/C/E/F  95  80  63   6  komut 1000/-1000  yon   +539 rota   +540 hata   -1  rota  9543 mm
    +459 ms SAG      D/C/E/F  99  77  80   0  komut 1000/-1000  yon   +538 rota   +539 hata   -1  rota  9552 mm
    +469 ms SAG      D/C/E/F  92  80  81  16  komut 1000/-1000  yon   +538 rota   +538 hata   -0  rota  9559 mm
    +479 ms SAG      D/C/E/F  96  83  83  53  komut 1000/-1000  yon   +537 rota   +536 hata   +1  rota  9565 mm
    +489 ms SAG      D/C/E/F  93  85  82  78  komut 1000/-1000  yon   +536 rota   +535 hata   +1  rota  9569 mm
    +499 ms SAG      D/C/E/F  97  85  83  80  komut 1000/   0  yon   +535 rota   +534 hata   +1  rota  9573 mm
    +509 ms SAG      D/C/E/F  95  90  87  85  komut 1000/   0  yon   +534 rota   +532 hata   +2  rota  9577 mm
    +519 ms SAG      D/C/E/F  96  92  89  85  komut 1000/   0  yon   +532 rota   +531 hata   +2  rota  9580 mm
    +529 ms SAG      D/C/E/F  96  93  90  88  komut 1000/   0  yon   +530 rota   +529 hata   +1  rota  9583 mm
    +539 ms SAG      D/C/E/F  96  90  91  87  komut 1000/   0  yon   +529 rota   +527 hata   +2  rota  9588 mm
    +550 ms SAG      D/C/E/F  97  92  90  86  komut 1000/   0  yon   +527 rota   +525 hata   +2  rota  9592 mm
    +560 ms SAG      D/C/E/F  97  92  92  88  komut 1000/   0  yon   +525 rota   +523 hata   +2  rota  9596 mm
    +570 ms SAG      D/C/E/F 100  94  94  87  komut 1000/   0  yon   +523 rota   +521 hata   +2  rota  9600 mm
    +580 ms SAG      D/C/E/F  98  95  94  83  komut 1000/   0  yon   +520 rota   +518 hata   +2  rota  9604 mm
    +591 ms SAG      D/C/E/F  98  95  96  93  komut 1000/   0  yon   +518 rota   +516 hata   +2  rota  9609 mm
    +602 ms SAG      D/C/E/F 100  97  98  83  komut 1000/   0  yon   +515 rota   +514 hata   +2  rota  9612 mm
    +612 ms SAG      D/C/E/F  97  94  99  90  komut 1000/   0  yon   +513 rota   +511 hata   +1  rota  9617 mm
    +622 ms SAG      D/C/E/F  98  94  95  87  komut 1000/   0  yon   +510 rota   +509 hata   +1  rota  9620 mm
    +632 ms SAG      D/C/E/F  94  94  97  85  komut 1000/   0  yon   +508 rota   +507 hata   +1  rota  9625 mm
    +642 ms SAG      D/C/E/F  98  94  96  90  komut 1000/   0  yon   +506 rota   +504 hata   +1  rota  9629 mm
    +654 ms SAG      D/C/E/F  97  94  93  81  komut 1000/   0  yon   +502 rota   +501 hata   +1  rota  9635 mm
    +664 ms SAG      D/C/E/F  95  94  96  93  komut 1000/   0  yon   +500 rota   +498 hata   +2  rota  9640 mm
    +674 ms SAG      D/C/E/F  98  92  93  82  komut 1000/   0  yon   +497 rota   +496 hata   +1  rota  9643 mm
    +685 ms SAG      D/C/E/F  94  92  97  89  komut 1000/   0  yon   +494 rota   +494 hata   +1  rota  9647 mm
    +696 ms SAG      D/C/E/F  96  91  94  84  komut 1000/   0  yon   +491 rota   +491 hata   -0  rota  9651 mm
    +706 ms SAG      D/C/E/F  96  90  94  90  komut 1000/   0  yon   +489 rota   +489 hata   -1  rota  9655 mm
    +717 ms SAG      D/C/E/F  92  89  97  80  komut 1000/   0  yon   +486 rota   +487 hata   -1  rota  9659 mm
    +727 ms SAG      D/C/E/F  89  87  93  81  komut 1000/   0  yon   +483 rota   +485 hata   -2  rota  9662 mm
    +737 ms SAG      D/C/E/F  92  85  92  51  komut 1000/   0  yon   +480 rota   +482 hata   -2  rota  9667 mm
```

### 3. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (23.16 - 26.27 sn)
Yer: rota 11952 mm: onceki eleman 16 L90S (48 mm geride), sonraki 15 L90S (200 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotanin 624 mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi
- kopus aninda robotun yonu rotadan -89 derece farkli
- geri girdigi yer: rota 11856 mm, eleman 17 X'den 316 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SAG dondu (-88 derece, 434 ms); burada beklenen eleman 14 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 100/93/96/25
- olaydan once cizgi: -74 ms robotun SOLUNDA 8 mm, -52 ms robotun SAGINDA 23 mm, -42 ms robotun SAGINDA 19 mm, -30 ms robotun SAGINDA 19 mm, -12 ms robotun SAGINDA 20 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -111 ms SOL      D/C/E/F  95  89  92  84  komut    0/1000  yon   +727 rota   +724 hata   +3  rota 11916 mm
    -100 ms SOL      D/C/E/F  93  76  91  83  komut    0/1000  yon   +730 rota   +724 hata   +6  rota 11921 mm
     -95 ms SOL      D/C/E/F  93  21  91  83  komut    0/1000  yon   +731 rota   +724 hata   +8  rota 11923 mm
     -84 ms SOL_BIT  D/C/E/F  94   0  91  84  komut 1000/   0  yon   +735 rota   +724 hata  +11  rota 11928 mm
     -74 ms T        D/C/E/F  95  31  91  80  komut 1000/   0  yon   +738 rota   +725 hata  +13  rota 11931 mm
     -64 ms T        D/C/E/F  98  80  87  80  komut 1000/   0  yon   +740 rota   +724 hata  +16  rota 11935 mm
     -52 ms T        D/C/E/F  96  88  42  78  komut 1000/   0  yon   +743 rota   +725 hata  +19  rota 11939 mm
     -42 ms T        D/C/E/F  96  91   0  80  komut 1000/   0  yon   +745 rota   +724 hata  +21  rota 11943 mm
     -30 ms T        D/C/E/F  96  91   2  81  komut 1000/ 281  yon   +747 rota   +725 hata  +22  rota 11947 mm
     -12 ms T        D/C/E/F  94  90  59  84  komut  965/ 854  yon   +747 rota   +725 hata  +22  rota 11949 mm
      +0 ms T        D/C/E/F 100  93  80  79  komut  995/ 924  yon   +748 rota   +724 hata  +23  rota 11952 mm
     +12 ms T        D/C/E/F  97  91  93  78  komut  967/ 992  yon   +747 rota   +724 hata  +23  rota 11952 mm
     +23 ms T        D/C/E/F  98  91  93  80  komut  945/1000  yon   +747 rota   +725 hata  +23  rota 11952 mm
     +34 ms T        D/C/E/F  93  89  93  85  komut  872/1000  yon   +746 rota   +724 hata  +22  rota 11952 mm
     +45 ms T        D/C/E/F  96  93  94  84  komut  903/1000  yon   +746 rota   +724 hata  +21  rota 11952 mm
     +59 ms T        D/C/E/F 100  92  93  80  komut  968/ 991  yon   +745 rota   +724 hata  +21  rota 11952 mm
     +71 ms T        D/C/E/F 100  90  93  71  komut 1000/ 936  yon   +745 rota   +724 hata  +21  rota 11952 mm
     +83 ms T        D/C/E/F  98  88  93  59  komut 1000/ 907  yon   +745 rota   +724 hata  +20  rota 11952 mm
     +94 ms T        D/C/E/F  97  88  90  42  komut 1000/ 873  yon   +744 rota   +724 hata  +20  rota 11952 mm
    +102 ms SAG_BAS  D/C/E/F  99  87  92  24  komut 1000/-1000  yon   +744 rota   +724 hata  +20  rota 11952 mm
    +113 ms SAG      D/C/E/F  95  83  91   6  komut 1000/-1000  yon   +744 rota   +724 hata  +20  rota 11952 mm
    +123 ms SAG      D/C/E/F  94  83  89   0  komut 1000/-1000  yon   +744 rota   +724 hata  +20  rota 11952 mm
    +133 ms SAG      D/C/E/F  93  82  87   0  komut 1000/-1000  yon   +744 rota   +724 hata  +19  rota 11952 mm
    +145 ms SAG      D/C/E/F  91  79  86   0  komut 1000/   0  yon   +743 rota   +724 hata  +19  rota 11952 mm
    +155 ms SAG      D/C/E/F  95  82  87   0  komut 1000/   0  yon   +742 rota   +724 hata  +18  rota 11952 mm
    +166 ms SAG      D/C/E/F  90  82  86   5  komut 1000/   0  yon   +741 rota   +725 hata  +17  rota 11952 mm
    +176 ms SAG      D/C/E/F  95  79  84   0  komut 1000/   0  yon   +740 rota   +724 hata  +16  rota 11952 mm
    +187 ms SAG      D/C/E/F  95  82  84   5  komut 1000/   0  yon   +739 rota   +724 hata  +15  rota 11952 mm
    +198 ms SAG      D/C/E/F  90  76  52  39  komut 1000/   0  yon   +737 rota   +724 hata  +13  rota 11952 mm
    +208 ms SAG      D/C/E/F  87  42   9  73  komut 1000/   0  yon   +736 rota   +725 hata  +11  rota 11952 mm
    +219 ms SAG      D/C/E/F  41   1   0  83  komut 1000/   0  yon   +734 rota   +724 hata  +10  rota 11952 mm
    +221 ms SAG      D/C/E/F  41   1   0  83  komut 1000/   0  yon   +734 rota   +724 hata  +10  rota 11952 mm
    +231 ms SAG_BIT  D/C/E/F  28   0  12  88  komut    0/1000  yon   +732 rota   +725 hata   +7  rota 11952 mm
    +241 ms T        D/C/E/F  89  39  52  84  komut    0/1000  yon   +730 rota   +725 hata   +5  rota 11952 mm
    +254 ms T        D/C/E/F  88  77  83  90  komut    0/1000  yon   +727 rota   +724 hata   +4  rota 11952 mm
    +264 ms T        D/C/E/F  89  80  85  86  komut    0/1000  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +275 ms T        D/C/E/F  93  81  81  78  komut    0/1000  yon   +724 rota   +724 hata   +0  rota 11952 mm
    +285 ms T        D/C/E/F  88  80  81  82  komut  796/ 923  yon   +723 rota   +724 hata   -1  rota 11952 mm
    +298 ms T        D/C/E/F  95  87  81  78  komut  982/ 837  yon   +723 rota   +724 hata   -1  rota 11952 mm
    +309 ms T        D/C/E/F  89  86  82  82  komut 1000/ 886  yon   +723 rota   +724 hata   -1  rota 11952 mm
    +320 ms T        D/C/E/F  98  90  83  77  komut 1000/ 827  yon   +724 rota   +724 hata   -1  rota 11952 mm
    +330 ms T        D/C/E/F  97  92  86  81  komut 1000/ 800  yon   +724 rota   +724 hata   -0  rota 11952 mm
    +342 ms T        D/C/E/F  98  93  86  82  komut 1000/ 883  yon   +725 rota   +724 hata   +1  rota 11952 mm
    +354 ms T        D/C/E/F  98  94  89  84  komut 1000/ 930  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +365 ms T        D/C/E/F 100  96  89  82  komut 1000/ 931  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +377 ms T        D/C/E/F  97  97  90  85  komut 1000/ 945  yon   +726 rota   +724 hata   +2  rota 11952 mm
    +388 ms T        D/C/E/F  99  97  92  85  komut  977/ 982  yon   +726 rota   +724 hata   +2  rota 11952 mm
    +399 ms T        D/C/E/F  99  96  93  84  komut  949/1000  yon   +726 rota   +724 hata   +2  rota 11952 mm
    +410 ms T        D/C/E/F  99  95  95  86  komut  956/1000  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +421 ms T        D/C/E/F 100  96  95  85  komut  966/ 993  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +434 ms T        D/C/E/F 100  97  94  84  komut  979/ 980  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +447 ms T        D/C/E/F 100  96  94  83  komut  987/ 972  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +459 ms T        D/C/E/F 100  96  95  85  komut  992/ 967  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +469 ms T        D/C/E/F  98  97  97  86  komut  981/ 978  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +481 ms T        D/C/E/F  99  97  97  86  komut  980/ 979  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +494 ms T        D/C/E/F  98  93  96  86  komut  978/ 981  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +505 ms T        D/C/E/F  99  93  96  86  komut  969/ 990  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +517 ms T        D/C/E/F  97  92  95  85  komut  976/ 983  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +528 ms T        D/C/E/F  96  92  94  84  komut  983/ 976  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +540 ms T        D/C/E/F  96  91  96  84  komut  985/ 974  yon   +726 rota   +724 hata   +1  rota 11952 mm
    +552 ms T        D/C/E/F  98  89  94  86  komut  964/ 995  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +564 ms T        D/C/E/F  97  88  91  85  komut 1000/ 951  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +575 ms T        D/C/E/F  96  87  92  86  komut  992/ 967  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +588 ms T        D/C/E/F  95  85  91  85  komut  955/1000  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +600 ms T        D/C/E/F  96  84  89  86  komut  966/ 993  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +612 ms T        D/C/E/F  95  85  89  86  komut  998/ 961  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +625 ms T        D/C/E/F  97  84  87  85  komut  981/ 978  yon   +726 rota   +725 hata   +1  rota 11952 mm
    +638 ms T        D/C/E/F  98  84  87  86  komut  982/ 977  yon   +726 rota   +725 hata   +1  rota 11957 mm
    +650 ms T        D/C/E/F  98  87  85  86  komut  979/ 980  yon   +726 rota   +725 hata   +1  rota 11960 mm
    +660 ms T        D/C/E/F 100  86  84  84  komut  971/ 988  yon   +726 rota   +725 hata   +1  rota 11960 mm
    +671 ms T        D/C/E/F  96  86  83  84  komut  977/ 982  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +683 ms T        D/C/E/F 100  85  84  87  komut  980/ 979  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +695 ms T        D/C/E/F  99  87  83  84  komut  975/ 984  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +706 ms T        D/C/E/F  97  87  85  85  komut  968/ 991  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +716 ms T        D/C/E/F  98  87  84  82  komut  976/ 983  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +727 ms T        D/C/E/F  68  75  82  72  komut  953/1000  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +738 ms T        D/C/E/F  80  57  54  80  komut 1000/ 932  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +749 ms T        D/C/E/F  92  83  77  79  komut  949/1000  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +761 ms T        D/C/E/F  92  83  79  71  komut 1000/ 894  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +766 ms SAG_BAS  D/C/E/F  77  83  79  13  komut 1000/-1000  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +793 ms SAG_BIT  D/C/E/F  16  83  60   0  komut  960/ 960  yon   +726 rota   +725 hata   +1  rota 11968 mm
    +803 ms T        D/C/E/F  94  22  51  82  komut  868/1000  yon   +725 rota   +725 hata   +1  rota 11990 mm
    +816 ms T        D/C/E/F  97  89  86  84  komut  979/ 980  yon   +725 rota   +725 hata   +1  rota 12001 mm
    +829 ms T        D/C/E/F  96  90  88  84  komut  900/1000  yon   +725 rota   +725 hata   +0  rota 12008 mm
    +840 ms T        D/C/E/F  96  90  90  85  komut  945/1000  yon   +725 rota   +725 hata   +0  rota 12018 mm
    +852 ms T        D/C/E/F  95  93  91  83  komut  938/1000  yon   +724 rota   +724 hata   +0  rota 12025 mm
    +864 ms T        D/C/E/F  96  94  92  85  komut  943/1000  yon   +724 rota   +724 hata   -0  rota 12034 mm
    +876 ms T        D/C/E/F  96  95  94  85  komut  962/ 997  yon   +724 rota   +724 hata   -0  rota 12044 mm
    +889 ms T        D/C/E/F  98  95  94  84  komut  974/ 985  yon   +724 rota   +724 hata   -0  rota 12052 mm
    +899 ms T        D/C/E/F  96  95  97  85  komut  978/ 981  yon   +724 rota   +724 hata   -0  rota 12060 mm
    +911 ms T        D/C/E/F  97  94  97  85  komut  988/ 971  yon   +724 rota   +724 hata   -0  rota 12070 mm
    +923 ms T        D/C/E/F  94  94  94  86  komut  992/ 967  yon   +724 rota   +724 hata   -0  rota 12078 mm
    +935 ms T        D/C/E/F 100  96  93  84  komut  993/ 966  yon   +724 rota   +724 hata   -0  rota 12089 mm
    +947 ms T        D/C/E/F  96  95  96  84  komut  981/ 978  yon   +724 rota   +724 hata   -0  rota 12096 mm
    +959 ms T        D/C/E/F  98  95  94  84  komut  980/ 979  yon   +724 rota   +724 hata   -0  rota 12096 mm
    +971 ms T        D/C/E/F  94  95  96  85  komut  982/ 977  yon   +724 rota   +724 hata   +0  rota 12102 mm
    +983 ms T        D/C/E/F  97  95  93  83  komut  971/ 988  yon   +724 rota   +724 hata   +0  rota 12104 mm
    +994 ms T        D/C/E/F  96  94  95  85  komut  975/ 984  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1006 ms T        D/C/E/F  96  93  94  86  komut  984/ 975  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1019 ms T        D/C/E/F  97  93  93  83  komut  976/ 983  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1031 ms T        D/C/E/F 100  90  92  84  komut  975/ 984  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1042 ms T        D/C/E/F 100  90  90  85  komut  987/ 972  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1053 ms T        D/C/E/F  98  89  91  84  komut  980/ 979  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1065 ms T        D/C/E/F  98  87  89  81  komut 1000/ 954  yon   +724 rota   +724 hata   +0  rota 12104 mm
   +1076 ms T        D/C/E/F  99  88  87  84  komut  974/ 985  yon   +724 rota   +724 hata   -0  rota 12104 mm
   +1089 ms T        D/C/E/F 100  86  87  82  komut  977/ 982  yon   +724 rota   +724 hata   -0  rota 12104 mm
   +1102 ms T        D/C/E/F  98  84  85  83  komut  976/ 983  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1114 ms T        D/C/E/F  99  84  85  85  komut  976/ 983  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1126 ms T        D/C/E/F  97  84  83  84  komut  979/ 980  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1138 ms T        D/C/E/F  99  83  83  84  komut  977/ 982  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1149 ms T        D/C/E/F  98  80  82  84  komut  976/ 983  yon   +724 rota   +724 hata   -0  rota 12112 mm
   +1161 ms T        D/C/E/F 100  79  85  82  komut  959/1000  yon   +724 rota   +724 hata   -0  rota 12112 mm
   +1172 ms T        D/C/E/F  96  80  84  83  komut  983/ 976  yon   +724 rota   +724 hata   -0  rota 12112 mm
   +1184 ms T        D/C/E/F  96  80  84  84  komut  982/ 977  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1196 ms T        D/C/E/F  94  79  84  85  komut  986/ 973  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1207 ms T        D/C/E/F  96  79  85  84  komut  951/1000  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1219 ms T        D/C/E/F  96  81  83  85  komut  991/ 968  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1230 ms T        D/C/E/F  96  82  84  83  komut  985/ 974  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1240 ms T        D/C/E/F  96  86  83  84  komut  984/ 975  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1252 ms T        D/C/E/F  96  84  83  83  komut  984/ 975  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1264 ms T        D/C/E/F  96  85  85  83  komut  980/ 979  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1276 ms T        D/C/E/F  96  84  86  40  komut 1000/ 850  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1284 ms SAG_BAS  D/C/E/F  59  84  84   0  komut 1000/-1000  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1288 ms SAG_BIT  D/C/E/F   0  62  36   0  komut  960/ 960  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1300 ms K        D/C/E/F   4   5   0  15  komut  960/ 960  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1310 ms T        D/C/E/F  65   3  20  72  komut  878/1000  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1322 ms T        D/C/E/F  94  59  80  85  komut  952/1000  yon   +724 rota   +724 hata   +0  rota 12112 mm
   +1334 ms T        D/C/E/F  97  91  90  84  komut  886/1000  yon   +724 rota   +724 hata   -0  rota 12114 mm
   +1346 ms T        D/C/E/F  96  91  92  83  komut  955/1000  yon   +724 rota   +724 hata   +0  rota 12120 mm
   +1358 ms T        D/C/E/F  96  91  92  85  komut  968/ 991  yon   +724 rota   +724 hata   +0  rota 12126 mm
   +1369 ms T        D/C/E/F  96  93  93  84  komut  973/ 986  yon   +724 rota   +724 hata   +0  rota 12128 mm
   +1380 ms T        D/C/E/F 100  94  94  84  komut  976/ 983  yon   +724 rota   +724 hata   -0  rota 12128 mm
   +1390 ms T        D/C/E/F  98  93  94  85  komut  979/ 980  yon   +724 rota   +724 hata   -0  rota 12128 mm
   +1402 ms T        D/C/E/F  99  94  93  84  komut  982/ 977  yon   +724 rota   +724 hata   -0  rota 12128 mm
   +1413 ms T        D/C/E/F  98  94  95  84  komut  980/ 979  yon   +724 rota   +724 hata   -0  rota 12128 mm
   +1424 ms T        D/C/E/F 100  97  96  84  komut  984/ 975  yon   +724 rota   +724 hata   -0  rota 12128 mm
   +1434 ms T        D/C/E/F  97  95  94  85  komut  988/ 971  yon   +724 rota   +723 hata   +0  rota 12134 mm
   +1445 ms T        D/C/E/F 100  94  95  84  komut  989/ 970  yon   +724 rota   +724 hata   -0  rota 12143 mm
   +1457 ms T        D/C/E/F  98  92  94  85  komut  982/ 977  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1470 ms T        D/C/E/F  98  92  95  86  komut  989/ 970  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1480 ms T        D/C/E/F  97  90  96  86  komut  961/ 998  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1490 ms T        D/C/E/F  97  89  95  85  komut  941/1000  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1502 ms T        D/C/E/F  97  89  94  86  komut  986/ 973  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1514 ms T        D/C/E/F  98  84  94  84  komut  962/ 997  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1525 ms T        D/C/E/F  97  84  92  84  komut  936/1000  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1536 ms T        D/C/E/F  95  83  91  86  komut  958/1000  yon   +724 rota   +724 hata   +0  rota 12144 mm
   +1547 ms T        D/C/E/F  98  82  90  85  komut  963/ 996  yon   +724 rota   +724 hata   +0  rota 12146 mm
   +1559 ms T        D/C/E/F  96  81  88  87  komut  973/ 986  yon   +724 rota   +725 hata   -0  rota 12152 mm
   +1585 ms T        D/C/E/F  97  78  87  85  komut  955/1000  yon   +724 rota   +725 hata   -0  rota 12152 mm
   +1597 ms T        D/C/E/F  97  80  83  85  komut 1000/ 944  yon   +725 rota   +725 hata   -0  rota 12152 mm
   +1609 ms T        D/C/E/F  98  80  85  86  komut  995/ 964  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1621 ms T        D/C/E/F  97  79  85  86  komut  960/ 999  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1632 ms T        D/C/E/F  97  82  86  86  komut  976/ 983  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1644 ms T        D/C/E/F  97  80  86  87  komut  972/ 987  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1658 ms T        D/C/E/F  97  81  84  87  komut  983/ 976  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1669 ms T        D/C/E/F  98  81  86  86  komut  984/ 975  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1679 ms T        D/C/E/F  99  81  85  87  komut  987/ 972  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1690 ms T        D/C/E/F  98  82  83  86  komut  982/ 977  yon   +725 rota   +725 hata   +1  rota 12152 mm
   +1702 ms T        D/C/E/F  98  84  80  87  komut  986/ 973  yon   +725 rota   +725 hata   +1  rota 12152 mm
   +1714 ms T        D/C/E/F  96  84  75  88  komut 1000/ 938  yon   +725 rota   +725 hata   +1  rota 12152 mm
   +1725 ms T        D/C/E/F  98  84  71  87  komut 1000/ 911  yon   +725 rota   +725 hata   +1  rota 12152 mm
   +1736 ms T        D/C/E/F  95  86  68  87  komut 1000/ 887  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1748 ms T        D/C/E/F  59  85  77  84  komut  937/1000  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1756 ms SOL_BAS  D/C/E/F   1  53  84  88  komut -1000/1000  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1766 ms SOL      D/C/E/F   1   0  85  83  komut -1000/1000  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1776 ms SOL      D/C/E/F  55   2  79  84  komut -1000/1000  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1788 ms SOL      D/C/E/F  92  56   8  83  komut -1000/1000  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1798 ms SOL      D/C/E/F  96  86   0  86  komut    0/1000  yon   +725 rota   +725 hata   +0  rota 12152 mm
   +1809 ms SOL      D/C/E/F  96  95   4  86  komut    0/1000  yon   +725 rota   +725 hata   +1  rota 12152 mm
   +1819 ms SOL      D/C/E/F  96  92  40  77  komut    0/1000  yon   +726 rota   +725 hata   +1  rota 12153 mm
   +1830 ms SOL      D/C/E/F  90  90  82  63  komut    0/1000  yon   +726 rota   +726 hata   +0  rota 12159 mm
   +1840 ms SOL      D/C/E/F 100  94  89  21  komut    0/1000  yon   +728 rota   +728 hata   -1  rota 12163 mm
   +1850 ms SOL      D/C/E/F  99  96  95   0  komut    0/1000  yon   +729 rota   +730 hata   -2  rota 12167 mm
   +1862 ms SOL      D/C/E/F 100  96  99  60  komut    0/1000  yon   +730 rota   +731 hata   -0  rota 12168 mm
   +1872 ms SOL      D/C/E/F  97  95  96  82  komut    0/1000  yon   +732 rota   +731 hata   +1  rota 12168 mm
   +1882 ms SOL      D/C/E/F 100  94  97  85  komut    0/1000  yon   +734 rota   +734 hata   -1  rota 12172 mm
   +1892 ms SOL      D/C/E/F 100  91  95  86  komut    0/1000  yon   +736 rota   +738 hata   -2  rota 12176 mm
   +1903 ms SOL      D/C/E/F  94  90  95  84  komut    0/1000  yon   +738 rota   +738 hata   -1  rota 12176 mm
   +1914 ms SOL      D/C/E/F 100  93  95  85  komut    0/1000  yon   +740 rota   +738 hata   +2  rota 12176 mm
   +1924 ms SOL      D/C/E/F 100  89  94  87  komut    0/1000  yon   +742 rota   +738 hata   +4  rota 12176 mm
   +1934 ms SOL      D/C/E/F  95  91  94  82  komut    0/1000  yon   +744 rota   +742 hata   +2  rota 12179 mm
   +1944 ms SOL      D/C/E/F 100  89  95  85  komut    0/1000  yon   +746 rota   +748 hata   -1  rota 12183 mm
   +1955 ms SOL      D/C/E/F  93  86  95  86  komut    0/1000  yon   +749 rota   +748 hata   +0  rota 12184 mm
   +1966 ms SOL      D/C/E/F 100  89  93  81  komut    0/1000  yon   +751 rota   +749 hata   +2  rota 12184 mm
   +1976 ms SOL      D/C/E/F  92  88  97  86  komut    0/1000  yon   +754 rota   +753 hata   +1  rota 12186 mm
   +1986 ms SOL      D/C/E/F  96  85  92  85  komut    0/1000  yon   +756 rota   +761 hata   -5  rota 12191 mm
   +1996 ms SOL      D/C/E/F 100  87  91  89  komut    0/1000  yon   +758 rota   +763 hata   -4  rota 12192 mm
   +2006 ms SOL      D/C/E/F  90  84  94  84  komut    0/1000  yon   +761 rota   +762 hata   -2  rota 12192 mm
   +2018 ms SOL      D/C/E/F  99  85  91  84  komut    0/1000  yon   +764 rota   +764 hata   +0  rota 12192 mm
   +2030 ms SOL      D/C/E/F  96  83  89  86  komut    0/1000  yon   +767 rota   +764 hata   +2  rota 12193 mm
   +2040 ms SOL      D/C/E/F 100  85  89  83  komut    0/1000  yon   +770 rota   +772 hata   -2  rota 12197 mm
   +2051 ms SOL      D/C/E/F  95  84  90  85  komut    0/1000  yon   +772 rota   +777 hata   -5  rota 12200 mm
   +2062 ms SOL      D/C/E/F  92  81  85  85  komut    0/1000  yon   +775 rota   +777 hata   -2  rota 12200 mm
   +2072 ms SOL      D/C/E/F  98  84  85  82  komut    0/1000  yon   +778 rota   +777 hata   +0  rota 12200 mm
   +2082 ms SOL      D/C/E/F  94  81  85  85  komut    0/1000  yon   +780 rota   +777 hata   +3  rota 12200 mm
   +2092 ms SOL      D/C/E/F  94  80  85  84  komut    0/1000  yon   +783 rota   +779 hata   +4  rota 12201 mm
   +2103 ms SOL      D/C/E/F  97  83  85  84  komut    0/1000  yon   +786 rota   +787 hata   -1  rota 12206 mm
   +2113 ms SOL      D/C/E/F  96  82  85  84  komut    0/1000  yon   +789 rota   +791 hata   -2  rota 12208 mm
   +2123 ms SOL      D/C/E/F  95  80  84  83  komut    0/1000  yon   +792 rota   +791 hata   +1  rota 12208 mm
   +2134 ms SOL      D/C/E/F  96  80  85  85  komut    0/1000  yon   +795 rota   +793 hata   +1  rota 12210 mm
   +2144 ms SOL      D/C/E/F  93  80  84  85  komut    0/1000  yon   +798 rota   +799 hata   -1  rota 12214 mm
   +2155 ms SOL      D/C/E/F   4  80  86  85  komut    0/1000  yon   +801 rota   +801 hata   -1  rota 12216 mm
   +2165 ms SOL      D/C/E/F   0  79  86  85  komut    0/1000  yon   +804 rota   +802 hata   +2  rota 12216 mm
   +2175 ms SOL      D/C/E/F  33  81  84  85  komut    0/1000  yon   +807 rota   +804 hata   +3  rota 12218 mm
   +2185 ms SOL      D/C/E/F  87  83  85  84  komut    0/1000  yon   +810 rota   +809 hata   +1  rota 12223 mm
   +2195 ms SOL      D/C/E/F  93  77  85  85  komut    0/1000  yon   +813 rota   +811 hata   +2  rota 12227 mm
   +2205 ms SOL      D/C/E/F  93  41  83  85  komut    0/1000  yon   +816 rota   +813 hata   +3  rota 12231 mm
   +2207 ms SOL      D/C/E/F  93  41  83  85  komut    0/1000  yon   +816 rota   +813 hata   +3  rota 12231 mm
   +2218 ms SOL_BIT  D/C/E/F  94   0  84  82  komut 1000/   0  yon   +820 rota   +814 hata   +5  rota 12235 mm
   +2230 ms T        D/C/E/F  91   1  85  80  komut 1000/   0  yon   +823 rota   +814 hata   +9  rota 12241 mm
   +2243 ms T        D/C/E/F  92  46  82  80  komut 1000/   0  yon   +826 rota   +816 hata  +11  rota 12244 mm
   +2253 ms T        D/C/E/F  90  82  56  79  komut 1000/   0  yon   +828 rota   +815 hata  +14  rota 12248 mm
   +2263 ms T        D/C/E/F  93  83   9  82  komut 1000/   0  yon   +830 rota   +815 hata  +15  rota 12254 mm
   +2273 ms T        D/C/E/F  95  85   0  83  komut 1000/ 313  yon   +831 rota   +815 hata  +16  rota 12257 mm
   +2285 ms T        D/C/E/F  94  86   0  80  komut 1000/ 437  yon   +832 rota   +815 hata  +17  rota 12261 mm
   +2295 ms T        D/C/E/F  91  90  35  83  komut 1000/ 714  yon   +833 rota   +815 hata  +18  rota 12266 mm
   +2306 ms T        D/C/E/F  98  90  53  81  komut 1000/ 842  yon   +833 rota   +815 hata  +18  rota 12273 mm
   +2317 ms T        D/C/E/F  89  89  66  82  komut  987/ 972  yon   +833 rota   +815 hata  +18  rota 12277 mm
   +2329 ms T        D/C/E/F  93  90  78  85  komut  934/1000  yon   +832 rota   +815 hata  +17  rota 12284 mm
   +2340 ms T        D/C/E/F  93  94  84  79  komut  945/1000  yon   +832 rota   +815 hata  +17  rota 12289 mm
   +2352 ms T        D/C/E/F  90  94  90  84  komut  867/1000  yon   +831 rota   +815 hata  +16  rota 12297 mm
   +2364 ms T        D/C/E/F  99  96  92  81  komut  948/1000  yon   +830 rota   +815 hata  +15  rota 12304 mm
   +2375 ms T        D/C/E/F  97  96  93  85  komut  912/1000  yon   +830 rota   +815 hata  +15  rota 12312 mm
   +2386 ms T        D/C/E/F 100  99  93  81  komut 1000/ 948  yon   +830 rota   +815 hata  +14  rota 12319 mm
   +2413 ms T        D/C/E/F 100  96  97  82  komut  947/1000  yon   +829 rota   +815 hata  +14  rota 12335 mm
   +2426 ms T        D/C/E/F  98  93  95  71  komut 1000/ 921  yon   +829 rota   +815 hata  +14  rota 12344 mm
   +2436 ms T        D/C/E/F 100  95  97  59  komut 1000/ 881  yon   +829 rota   +815 hata  +14  rota 12353 mm
   +2446 ms T        D/C/E/F  97  93  95  43  komut 1000/ 858  yon   +829 rota   +815 hata  +14  rota 12360 mm
   +2450 ms SAG_BAS  D/C/E/F 100  93  96  25  komut 1000/-1000  yon   +829 rota   +815 hata  +14  rota 12363 mm
   +2462 ms SAG      D/C/E/F  96  90  92   9  komut 1000/-1000  yon   +829 rota   +815 hata  +14  rota 12370 mm
   +2472 ms SAG      D/C/E/F  95  87  92   0  komut 1000/-1000  yon   +829 rota   +815 hata  +14  rota 12377 mm
   +2482 ms SAG      D/C/E/F  95  87  90   0  komut 1000/-1000  yon   +828 rota   +815 hata  +14  rota 12384 mm
   +2492 ms SAG      D/C/E/F  95  84  91   0  komut 1000/   0  yon   +828 rota   +815 hata  +13  rota 12389 mm
   +2502 ms SAG      D/C/E/F  98  88  90   0  komut 1000/   0  yon   +828 rota   +815 hata  +13  rota 12392 mm
   +2512 ms SAG      D/C/E/F  95  85  92   0  komut 1000/   0  yon   +827 rota   +815 hata  +12  rota 12396 mm
   +2522 ms SAG      D/C/E/F  95  84  90   0  komut 1000/   0  yon   +826 rota   +815 hata  +11  rota 12401 mm
   +2532 ms SAG      D/C/E/F 100  85  90   0  komut 1000/   0  yon   +825 rota   +815 hata  +10  rota 12404 mm
   +2544 ms SAG      D/C/E/F  95  81  88   0  komut 1000/   0  yon   +824 rota   +815 hata   +9  rota 12407 mm
   +2554 ms SAG      D/C/E/F  99  83  87   0  komut 1000/   0  yon   +822 rota   +815 hata   +7  rota 12412 mm
   +2566 ms SAG      D/C/E/F  95  83  87   0  komut 1000/   0  yon   +820 rota   +815 hata   +5  rota 12418 mm
   +2576 ms SAG      D/C/E/F  89  80  85   0  komut 1000/   0  yon   +818 rota   +815 hata   +4  rota 12422 mm
   +2586 ms SAG      D/C/E/F  95  81  87   0  komut 1000/   0  yon   +816 rota   +814 hata   +2  rota 12426 mm
   +2596 ms SAG      D/C/E/F  96  84  85  13  komut 1000/   0  yon   +815 rota   +814 hata   +0  rota 12430 mm
   +2607 ms SAG      D/C/E/F  88  81  86  40  komut 1000/   0  yon   +812 rota   +814 hata   -2  rota 12435 mm
   +2619 ms SAG      D/C/E/F  97  84  85  58  komut 1000/   0  yon   +810 rota   +814 hata   -4  rota 12438 mm
   +2630 ms SAG      D/C/E/F  94  80  85  77  komut 1000/   0  yon   +808 rota   +814 hata   -6  rota 12443 mm
   +2640 ms SAG      D/C/E/F  97  76  80  85  komut 1000/   0  yon   +805 rota   +814 hata   -9  rota 12448 mm
   +2650 ms SAG      D/C/E/F  90  66  86  92  komut 1000/   0  yon   +803 rota   +814 hata  -11  rota 12454 mm
   +2661 ms SAG      D/C/E/F  94  59  85  83  komut 1000/   0  yon   +801 rota   +814 hata  -13  rota 12458 mm
   +2672 ms SAG      D/C/E/F  93  58  85  88  komut 1000/   0  yon   +798 rota   +814 hata  -16  rota 12462 mm
   +2683 ms SAG      D/C/E/F  94  59  87  88  komut 1000/   0  yon   +796 rota   +815 hata  -20  rota 12467 mm
   +2694 ms SAG      D/C/E/F  92  69  85  81  komut 1000/   0  yon   +793 rota   +815 hata  -22  rota 12470 mm
   +2704 ms SAG      D/C/E/F  88  85  89  91  komut 1000/   0  yon   +790 rota   +816 hata  -26  rota 12474 mm
   +2715 ms SAG      D/C/E/F  90  88  86  81  komut 1000/   0  yon   +788 rota   +817 hata  -29  rota 12478 mm
   +2725 ms SAG      D/C/E/F  86  89  84  81  komut 1000/   0  yon   +785 rota   +809 hata  -23  rota 12430 mm
   +2738 ms SAG      D/C/E/F  95  91  92  85  komut 1000/   0  yon   +782  (ROTADAN KOPUK)
   +2748 ms SAG      D/C/E/F  90  90  94  90  komut 1000/   0  yon   +779  (ROTADAN KOPUK)
   +2759 ms SAG      D/C/E/F  93  91  93  85  komut 1000/   0  yon   +777  (ROTADAN KOPUK)
   +2770 ms SAG      D/C/E/F  91  94  89  83  komut 1000/   0  yon   +774  (ROTADAN KOPUK)
   +2783 ms SAG      D/C/E/F  88  93  92  74  komut 1000/   0  yon   +770  (ROTADAN KOPUK)
   +2793 ms SAG      D/C/E/F  87  91  92  50  komut 1000/   0  yon   +768  (ROTADAN KOPUK)
   +2803 ms SAG      D/C/E/F  89  90  97  27  komut 1000/   0  yon   +765  (ROTADAN KOPUK)
   +2813 ms SAG      D/C/E/F  89  86  97   3  komut 1000/   0  yon   +762  (ROTADAN KOPUK)
   +2823 ms SAG      D/C/E/F  89  89  96   8  komut 1000/   0  yon   +759  (ROTADAN KOPUK)
   +2834 ms SAG      D/C/E/F  91  92  95  37  komut 1000/   0  yon   +756  (ROTADAN KOPUK)
   +2846 ms SAG      D/C/E/F  90  91  94  77  komut 1000/   0  yon   +752 rota   +696 hata  +57  rota 11882 mm
   +2858 ms SAG      D/C/E/F  89  92  93  84  komut 1000/   0  yon   +749 rota   +704 hata  +46  rota 11887 mm
   +2870 ms SAG      D/C/E/F  87  89  67  86  komut 1000/   0  yon   +746 rota   +713 hata  +33  rota 11893 mm
   +2874 ms SAG      D/C/E/F  87  89  30  86  komut 1000/   0  yon   +745 rota   +711 hata  +33  rota 11893 mm
   +2884 ms SAG_BIT  D/C/E/F  87  88   3  86  komut    0/1000  yon   +741 rota   +718 hata  +23  rota 11899 mm
   +2897 ms T        D/C/E/F  85  85   0  85  komut    0/1000  yon   +738 rota   +721 hata  +17  rota 11903 mm
   +2910 ms T        D/C/E/F  84  80  63  86  komut    0/1000  yon   +734 rota   +723 hata  +12  rota 11908 mm
   +2920 ms T        D/C/E/F  85  76  86  84  komut    0/1000  yon   +732 rota   +724 hata   +8  rota 11912 mm
   +2932 ms T        D/C/E/F  87  59  89  83  komut    0/1000  yon   +730 rota   +724 hata   +6  rota 11916 mm
   +2943 ms T        D/C/E/F  92  40  92  87  komut  532/1000  yon   +730 rota   +725 hata   +5  rota 11919 mm
   +2954 ms T        D/C/E/F  96  29  92  86  komut  581/1000  yon   +729 rota   +725 hata   +4  rota 11924 mm
   +2966 ms T        D/C/E/F  94  28  90  81  komut  767/1000  yon   +729 rota   +725 hata   +4  rota 11929 mm
   +2978 ms T        D/C/E/F  91  32  88  81  komut  862/1000  yon   +730 rota   +725 hata   +5  rota 11934 mm
   +2990 ms T        D/C/E/F 100  52  88  84  komut  943/1000  yon   +731 rota   +725 hata   +6  rota 11940 mm
   +3002 ms T        D/C/E/F  94  64  86  84  komut 1000/ 896  yon   +732 rota   +725 hata   +6  rota 11944 mm
   +3013 ms T        D/C/E/F  94  75  81  80  komut 1000/ 837  yon   +732 rota   +725 hata   +7  rota 11951 mm
   +3025 ms T        D/C/E/F  89  81  67  84  komut 1000/ 829  yon   +733 rota   +725 hata   +8  rota 11959 mm
   +3036 ms T        D/C/E/F  95  82  48  84  komut 1000/ 762  yon   +734 rota   +725 hata   +8  rota 11965 mm
   +3048 ms T        D/C/E/F  93  84  29  85  komut 1000/ 633  yon   +734 rota   +725 hata   +9  rota 11971 mm
   +3060 ms T        D/C/E/F  97  85  17  83  komut 1000/ 660  yon   +734 rota   +725 hata   +9  rota 11980 mm
   +3072 ms T        D/C/E/F  92  83   4  86  komut 1000/ 628  yon   +734 rota   +725 hata   +9  rota 11987 mm
   +3083 ms T        D/C/E/F  96  85   0  86  komut 1000/ 637  yon   +734 rota   +725 hata   +8  rota 11995 mm
   +3095 ms T        D/C/E/F  95  85   0  84  komut 1000/ 665  yon   +734 rota   +725 hata   +8  rota 12004 mm
   +3107 ms T        D/C/E/F  94  83   0  85  komut 1000/ 699  yon   +733 rota   +725 hata   +8  rota 12011 mm
   +3120 ms T        D/C/E/F  92  85   0  83  komut 1000/ 700  yon   +732 rota   +725 hata   +7  rota 12021 mm
   +3132 ms T        D/C/E/F  97  88   0  84  komut 1000/ 697  yon   +731 rota   +725 hata   +6  rota 12028 mm
   +3143 ms T        D/C/E/F  96  87   0  85  komut 1000/ 706  yon   +731 rota   +725 hata   +6  rota 12036 mm
   +3154 ms T        D/C/E/F  97  88   0  86  komut 1000/ 716  yon   +730 rota   +725 hata   +5  rota 12045 mm
```

## Kavsaklar
- eleman 27 X, 15.1 sn: K algisi yok, donus -, yon degisimi +8 -> duz gecti
- eleman 23 X, 17.9 sn: K algisi yok, donus -, yon degisimi -4 -> duz gecti
- eleman 17 X, 22.1 sn: K algisi VAR, donus [('SAG', 0)], yon degisimi -6 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  770 |  2.5 /  0.7 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  785 |  2.2 /  0.8 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  716 |  4.7 /  1.3 |  8.9 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  509 | 18.4 /  5.4 |  8.8 | 0 |  30% | 1
 1 L90S  -> 34 L90S  |  616 |  765 |  7.0 /  1.5 |  0.0 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  679 | 11.8 /  3.9 |  5.3 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  446 | 40.2 / 13.8 |  6.7 | 2 |  44% | 1
31 L90S  -> 30 R90S  |  316 |  672 |  6.1 /  1.8 |  8.1 | 3 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  610 | 13.5 /  3.5 |  5.0 | 0 |  67% | 1
28 L90S  -> 27 X     |  344 |  484 | 38.5 / 14.8 |  4.9 | 3 |  54% | 1
24 L90C  -> 23 X     |  280 |  709 |  7.9 /  2.5 |  6.3 | 1 | 100% | 0
23 X     -> 22 R90C  |  452 |  809 |  0.1 /  0.0 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  726 |  2.5 /  0.6 |  0.0 | 2 |  81% | 1
19 L90S  -> 18 R90S  |  340 |  559 | 17.9 /  4.7 |  7.0 | 0 |  44% | 1
17 X     -> 16 L90S  |  292 |  772 |  1.6 /  0.4 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.34 | SOL |  +76 |  331 | 10 L90C (-10) | kose | 26/22/91/78
  2.56 | SAG |  -84 |  371 | 9 R90C (-14) | kose | 95/91/69/0
  3.27 | SAG |  -81 |  361 | 8 R90C (-14) | kose | 93/87/73/16
  4.47 | SOL |  +72 |  312 | 7 L90C (-20) | kose | 16/61/89/84
  5.61 | SOL |  +87 |  379 | 5 L90C (-16) | kose | 4/57/94/80
  6.30 | SOL |  +53 |  282 | 4 L60S (-43) | kose | 0/37/85/86
  7.09 | SAG |  -56 |  289 | 3 R60S (-32) | kose | 99/65/24/23
  7.78 | SAG |  -99 |  457 | 2 R90S (-12) | kose | 97/84/54/15
  8.42 | SOL |  +85 |  413 | 2 R90S (+182) | TERS | 25/96/96/85
  9.72 | SOL | +140 |  576 | 34 L90S (-46) | kose | 4/73/82/84
 10.77 | SAG | -105 |  488 | 32 R90S (-20) | kose | 95/84/37/0
 11.43 | SOL |  +28 |  187 | 32 R90S (+182) | ters_kipirti | 29/84/84/84
 11.77 | SOL |  +74 |  352 | 31 L90S (-18) | kose | 3/48/41/81
 12.46 | SAG | -107 |  503 | 30 R90S (-56) | kose | 96/47/83/10
 13.27 | SOL |  +47 |  306 | 29 L45S (-117) | kose | 21/85/94/88
 14.10 | SOL | +103 |  470 | 28 L90S (-46) | kose | 1/68/90/84
 14.75 | SAG |  -28 |  180 | 28 L90S (+179) | ters_kipirti | 93/83/87/20
 15.49 | SOL |  +83 |  394 | 26 L90C (-11) | kose | 33/34/91/83
 16.24 | SOL |  +81 |  377 | 25 L90C (-28) | kose | 21/40/83/84
 16.96 | SOL |  +62 |  274 | 24 L90C (-20) | kose | 23/90/95/83
 17.67 | SOL |   +1 |   15 | 24 L90C (+199) | kose | 14/5/62/82
 18.18 | SAG |  -84 |  377 | 22 R90C (-9) | kose | 95/80/63/6
 18.85 | SOL |  +73 |  329 | 21 L90C (-12) | kose | 6/59/93/85
 19.42 | SOL |  +68 |  305 | 20 L90C (-30) | kose | 17/82/93/85
 20.45 | SOL | +100 |  493 | - | duzeltme | 17/60/82/83
 21.18 | SAG |  -28 |  197 | 19 L90S (+214) | ters_kipirti | 98/97/93/21
 21.49 | SAG |  -63 |  334 | 18 R90S (+28) | kose | 93/41/9/23
 22.08 | SAG |   -0 |    8 | 17 X (-73) | kavsakta | 63/89/29/21
 22.57 | SOL | +105 |  513 | 16 L90S (-24) | kose | 8/81/84/84
 23.27 | SAG |  -13 |  129 | 16 L90S (+120) | ters_kipirti | 99/87/92/24
 23.93 | SAG |   +0 |   27 | 16 L90S (+136) | ters_kipirti | 77/83/79/13
 24.45 | SAG |   +0 |    4 | 15 L90S (-40) | ters_kipirti | 59/84/84/0
 24.92 | SOL |  +95 |  462 | 15 L90S (+0) | kose | 1/53/84/88
 25.61 | SAG |  -88 |  434 | 14 L90S (-109) | TERS | 100/93/96/25
 26.45 | SOL |  +83 |  371 | 15 L90S (-20) | kose | 5/59/91/84
 27.14 | SAG |   +1 |   20 | 14 L90S (-84) | ters_kipirti | 93/73/79/11

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 36 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.34 | Sol | 26 | 22 | Keskin | S viraj sonu |
| 2 | 2.56 | Sağ | 0 | 69 | Yay | S viraj 2 |
| 3 | 3.27 | Sağ | 16 | 73 | Yay | S viraj 1 |
| 4 | 4.47 | Sol | 16 | 61 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.61 | Sol | 4 | 57 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.30 | Sol | 0 | 37 | Keskin | çapraz sonu |
| 7 | 7.09 | Sağ | 23 | 24 | Keskin | çapraz başlangıcı |
| 8 | 7.78 | Sağ | 15 | 54 | Yay | iç basamak |
| 9 | 8.42 | Sol | 25 | 96 | Yay | iç basamak |
| 10 | 9.72 | Sol | 4 | 73 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.77 | Sağ | 0 | 37 | Keskin | zikzak 3. köşe |
| 12 | 11.43 | Sol | 29 | 84 | Yay | zikzak 3. köşe |
| 13 | 11.77 | Sol | 3 | 48 | Keskin | zikzak 2. köşe |
| 14 | 12.46 | Sağ | 10 | 83 | Yay | zikzak 1. köşe |
| 15 | 13.27 | Sol | 21 | 85 | Yay | zikzak girişi |
| 16 | 14.10 | Sol | 1 | 68 | Yay | sol kenar köşesi |
| 17 | 14.75 | Sağ | 20 | 87 | Yay | sol kenar köşesi |
| 18 | 15.49 | Sol | 33 | 34 | Keskin | yuvarlak kare 3. köşe |
| 19 | 16.24 | Sol | 21 | 40 | Keskin | yuvarlak kare 2. köşe |
| 20 | 16.96 | Sol | 23 | 90 | Yay | yuvarlak kare 1. köşe |
| 21 | 17.67 | Sol | 14 | 5 | Keskin | yuvarlak kare 1. köşe |
| 22 | 18.18 | Sağ | 6 | 63 | Yay | yuvarlak kare girişi |
| 23 | 18.85 | Sol | 6 | 59 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 19.42 | Sol | 17 | 82 | Yay | sol alt yuvarlak köşe |
| 25 | 20.45 | Sol | 17 | 60 | Yay | sol alt yuvarlak köşe ile alt basamak arası |
| 26 | 21.18 | Sağ | 21 | 93 | Yay | alt basamak |
| 27 | 21.49 | Sağ | 23 | 9 | Keskin | kare çıkışı |
| 28 | 22.08 | Sağ | 21 | 29 | Keskin | sağ kare kavşağı (2. geçiş) |
| 29 | 22.57 | Sol | 8 | 81 | Yay | sağ kare 3. köşe |
| 30 | 23.27 | Sağ | 24 | 92 | Yay | sağ kare 3. köşe |
| 31 | 23.93 | Sağ | 13 | 79 | Yay | sağ kare 3. köşe |
| 32 | 24.45 | Sağ | 0 | 84 | Yay | sağ kare 2. köşe |
| 33 | 24.92 | Sol | 1 | 53 | Yay | sağ kare 2. köşe |
| 34 | 25.61 | Sağ | 25 | 96 | Yay | sağ kare 1. köşe |
| 35 | 26.45 | Sol | 5 | 59 | Yay | sağ kare 2. köşe |
| 36 | 27.14 | Sağ | 11 | 79 | Yay | sağ kare 1. köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.08 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.25 | 1.30 | Sol | 51 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.30 | Sağ | 50 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.33 | 1.34 | Sol | 26 | altı | S viraj sonu | 1.34 sn dönüş başladı (okuma 26), 76° / 331 ms |
| 1.35 | 1.37 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.38 | Sol | 15 | altı | S viraj sonu | Yeni dönüş yok |
| 1.39 | 1.39 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.59 | 1.61 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.63 | 1.63 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.68 | 1.69 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.89 | 1.99 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.48 | 2.52 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.56 | 2.56 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.58 | 2.60 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.62 | 2.63 | Sol | 67 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.86 | 2.87 | Sağ | 23 | altı | S viraj 1 | Yeni dönüş yok |
| 3.21 | 3.24 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.27 | 3.27 | Sağ | 16 | altı | S viraj 1 | 3.27 sn dönüş başladı (okuma 16), 81° / 361 ms |
| 3.30 | 3.31 | Sağ | 9 | altı | S viraj 1 | Yeni dönüş yok |
| 3.55 | 3.56 | Sağ | 13 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.60 | 3.60 | Sağ | 46 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.46 | 4.47 | Sol | 16 | altı | kesikli bölümün alt köşesi | 4.47 sn dönüş başladı (okuma 16), 72° / 312 ms |
| 4.49 | 4.50 | Sol | 22 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.72 | 4.72 | Sol | 39 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.75 | 4.75 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.60 | 5.60 | Sol | 49 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.63 | 5.63 | Sol | 53 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.92 | 5.92 | Sol | 45 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.95 | 5.95 | Sol | 55 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 6.29 | 6.29 | Sol | 50 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.32 | 6.32 | Sol | 43 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.50 | 6.51 | Sol | 31 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.54 | 6.54 | Sol | 30 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.09 | 7.09 | Sağ | 23 | altı | çapraz başlangıcı | 7.09 sn dönüş başladı (okuma 23), 56° / 289 ms, keskin köşe |
| 7.12 | 7.13 | Sağ | 18 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.28 | 7.30 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.34 | 7.34 | Sağ | 63 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.77 | 7.78 | Sağ | 15 | altı | iç basamak | 7.78 sn dönüş başladı (okuma 15), 99° / 457 ms, keskin köşe |
| 7.80 | 7.80 | Sağ | 40 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.16 | 8.16 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.19 | 8.19 | Sağ | 48 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.40 | 8.42 | Sol | 25 | altı | iç basamak | 8.42 sn dönüş başladı (okuma 25), 85° / 413 ms, keskin köşe |
| 8.55 | 8.57 | Sol | 13 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.75 | 8.76 | Sol | 31 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.81 | 8.81 | Sol | 22 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.68 | 9.68 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.72 | 9.72 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.75 | 9.75 | Sol | 61 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.23 | 10.26 | Sol | 11 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.69 | 10.72 | Sağ | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.77 | 10.77 | Sağ | 34 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.78 | 10.80 | Sağ | 22 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.19 | 11.20 | Sağ | 18 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.22 | 11.22 | Sağ | 37 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 11.40 | 11.44 | Sol | 11 | altı | zikzak 3. köşe | 11.43 sn dönüş başladı (okuma 29), 28° / 187 ms, keskin köşe |
| 11.55 | 11.56 | Sol | 24 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.76 | 11.76 | Sol | 48 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.79 | 11.79 | Sol | 44 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.05 | 12.06 | Sol | 17 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.08 | 12.08 | Sol | 24 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.40 | 12.41 | Sağ | 65 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.46 | 12.46 | Sağ | 10 | altı | zikzak 1. köşe | 12.46 sn dönüş başladı (okuma 10), 107° / 503 ms, keskin köşe |
| 12.49 | 12.49 | Sağ | 38 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.90 | 12.90 | Sağ | 32 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.92 | 12.93 | Sağ | 12 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.15 | 13.15 | Sol | 74 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.25 | 13.28 | Sol | 9 | altı | zikzak girişi | 13.27 sn dönüş başladı (okuma 21), 47° / 306 ms, keskin köşe |
| 13.36 | 13.39 | Sağ | 66 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.39 | 13.48 | Sol | 9 | altı | zikzak girişi | Yeni dönüş yok |
| 13.41 | 13.43 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.53 | 13.54 | Sol | 26 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.05 | 14.07 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.10 | 14.10 | Sol | 42 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.11 | 14.11 | Sol | 27 | altı | sol kenar köşesi | Yeni dönüş yok |
| 14.51 | 14.51 | Sol | 42 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.53 | 14.53 | Sol | 20 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.71 | 14.75 | Sağ | 20 | altı | sol kenar köşesi | 14.75 sn dönüş başladı (okuma 20), 28° / 180 ms, keskin köşe |
| 14.85 | 14.85 | Sol | 35 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.86 | 14.88 | Sağ | 15 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.87 | 14.87 | Sol | 27 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.49 | 15.49 | Sol | 33 | altı | yuvarlak kare 3. köşe | 15.49 sn dönüş başladı (okuma 33), 83° / 394 ms |
| 15.51 | 15.52 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.81 | 15.82 | Sol | 20 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.84 | 15.84 | Sol | 37 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.23 | 16.24 | Sol | 21 | altı | yuvarlak kare 2. köşe | 16.24 sn dönüş başladı (okuma 21), 81° / 377 ms |
| 16.26 | 16.27 | Sol | 14 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.31 | 16.31 | Sağ | 58 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.33 | 16.33 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.46 | 16.49 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.55 | 16.55 | Sağ | 74 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.55 | 16.55 | Sol | 39 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.57 | 16.57 | Sol | 29 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.69 | 16.76 | Sağ | 63 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.95 | 16.96 | Sol | 23 | altı | yuvarlak kare 1. köşe | 16.96 sn dönüş başladı (okuma 23), 62° / 274 ms |
| 16.99 | 17.02 | Sol | 13 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.06 | 17.07 | Sağ | 63 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.15 | 17.18 | Sol | 12 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.20 | 17.21 | Sol | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.66 | 17.67 | Sol | 14 | altı | yuvarlak kare 1. köşe | 17.67 sn dönüş başladı (okuma 14), 1° / 15 ms |
| 17.68 | 17.68 | Sağ | 10 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 17.69 | 17.69 | Sol | 50 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 17.70 | 17.70 | Sağ | 56 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 18.11 | 18.15 | Sağ | 56 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.18 | 18.18 | Sağ | 46 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.20 | 18.21 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.47 | 18.48 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.52 | 18.52 | Sağ | 31 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.78 | 18.79 | Sol | 64 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.85 | 18.85 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.88 | 18.89 | Sol | 31 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 19.11 | 19.11 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.15 | 19.16 | Sol | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.41 | 19.42 | Sol | 17 | altı | sol alt yuvarlak köşe | 19.42 sn dönüş başladı (okuma 17), 68° / 305 ms |
| 19.45 | 19.46 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.64 | 19.66 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.70 | 19.70 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.45 | 20.45 | Sol | 17 | altı | sol alt yuvarlak köşe ile alt basamak arası | 20.45 sn dönüş başladı (okuma 17), 100° / 493 ms |
| 20.48 | 20.48 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 20.59 | 20.59 | Sağ | 72 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.89 | 20.91 | Sol | 10 | altı | alt basamak sonrası | Yeni dönüş yok |
| 21.16 | 21.19 | Sağ | 9 | altı | alt basamak | 21.18 sn dönüş başladı (okuma 21), 28° / 197 ms, keskin köşe |
| 21.29 | 21.30 | Sağ | 19 | altı | kare çıkışı | Yeni dönüş yok |
| 21.48 | 21.49 | Sağ | 23 | altı | kare çıkışı | 21.49 sn dönüş başladı (okuma 23), 63° / 334 ms, keskin köşe |
| 21.51 | 21.52 | Sağ | 10 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.74 | 21.75 | Sağ | 32 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.78 | 21.79 | Sağ | 24 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.07 | 22.08 | Sağ | 21 | altı | sağ kare kavşağı (2. geçiş) | 22.08 sn dönüş başladı (okuma 21), 0° / 8 ms |
| 22.08 | 22.08 | Sol | 63 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.10 | 22.11 | Sağ | 20 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 22.11 | 22.11 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.16 | 22.18 | Sağ | 59 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.57 | 22.57 | Sol | 8 | altı | sağ kare 3. köşe | 22.57 sn dönüş başladı (okuma 8), 105° / 513 ms, keskin köşe |
| 22.59 | 22.59 | Sol | 62 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.01 | 23.01 | Sol | 46 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.03 | 23.03 | Sol | 8 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 23.23 | 23.27 | Sağ | 24 | altı | sağ kare 3. köşe | 23.27 sn dönüş başladı (okuma 24), 13° / 129 ms, keskin köşe |
| 23.36 | 23.37 | Sağ | 39 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 23.38 | 23.39 | Sol | 28 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 23.89 | 23.89 | Sağ | 72 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 23.89 | 23.89 | Sol | 68 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 23.92 | 23.93 | Sağ | 13 | altı | sağ kare 3. köşe | 23.93 sn dönüş başladı (okuma 13), 0° / 27 ms, keskin köşe |
| 23.96 | 23.96 | Sol | 16 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 24.44 | 24.44 | Sağ | 40 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.45 | 24.45 | Sol | 59 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.46 | 24.47 | Sağ | 15 | altı | sağ kare 2. köşe | Kavşak |
| 24.47 | 24.47 | Sol | 65 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.91 | 24.91 | Sol | 59 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.94 | 24.94 | Sol | 55 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.99 | 25.00 | Sağ | 21 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.02 | 25.02 | Sağ | 60 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.34 | 25.34 | Sol | 33 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.59 | 25.62 | Sağ | 9 | altı | sağ kare 1. köşe | 25.61 sn dönüş başladı (okuma 25), 88° / 434 ms, keskin köşe |
| 25.76 | 25.78 | Sağ | 13 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 25.95 | 25.97 | Sağ | 27 | altı | Konum belirsiz | Yeni dönüş yok |
| 25.99 | 26.00 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 26.44 | 26.44 | Sol | 65 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 26.47 | 26.47 | Sol | 49 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 26.75 | 26.76 | Sol | 22 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.78 | 26.79 | Sol | 13 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.12 | 27.14 | Sağ | 11 | altı | sağ kare 1. köşe | 27.14 sn dönüş başladı (okuma 11), 1° / 20 ms, keskin köşe |
| 27.16 | 27.20 | Sol | 12 | altı | sağ kare 1. köşe | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.6, 8 R90C 3.3, 7 L90C 4.5, 6 GAP 5.0, 5 L90C 5.6, 4 L60S 6.4, 3 R60S 7.2, 2 R90S 7.9, 1 L90S 8.6, 34 L90S 9.8, 33 L45S 10.2, 32 R90S 10.9, 31 L90S 11.8, 30 R90S 12.6, 29 L45S 13.5, 28 L90S 14.2, 27 X 15.2, 26 L90C 15.5, 25 L90C 16.3, 24 L90C 17.0, 23 X 18.0, 22 R90C 18.2, 21 L90C 18.9, 20 L90C 19.5, 19 L90S 20.6, 18 R90S 21.3, 17 X 22.2, 16 L90S 22.7, 15 L90S 24.7, 14 L90S 25.9

Gorseller:
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_kart.png
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_donusler.png
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_genel.png
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_yon.png
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_olay1.png
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_olay2.png
- docs/analiz/pb_v26_k2_test1/2026-11-26-pb-v26-k2-test1_olay3.png
