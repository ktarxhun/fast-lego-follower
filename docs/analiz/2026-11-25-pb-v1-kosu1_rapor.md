# Kosu analizi: 2026-11-25-pb-v1-kosu1

Kaynak: YOGUN bellek kaydi (2748 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 91, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 13943 / 14096 mm ilerledi).
Son durum: DUR. Donus 34 (kose 32, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.2 sn. Ani teker komut degisimi 87 (2.9/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (19.10 - 19.92 sn)
Yer: rota 8961 mm: onceki eleman 24 L90C (141 mm geride), sonraki 23 X (139 mm ileride)
- 300 mm robot yolunda rota 560 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -51 ms robotun SAGINDA 11 mm, -40 ms robotun SAGINDA 6 mm, -30 ms robotun SOLUNDA 6 mm, -20 ms robotun SOLUNDA 8 mm, -10 ms robotun SOLUNDA 11 mm
- olaydan onceki 3 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -102 ms T        D/C/E/F  87  84  75  90  komut  693/ 826  yon   +537 rota   +541 hata   -4  rota  8906 mm
     -92 ms SOL_BAS  D/C/E/F   3  75  70  88  komut -380/ 880  yon   +536 rota   +541 hata   -5  rota  8912 mm
     -82 ms SOL      D/C/E/F   7  18  71  61  komut -380/ 880  yon   +535 rota   +542 hata   -6  rota  8917 mm
     -71 ms SOL_BIT  D/C/E/F  47   0  62  26  komut  620/ 620  yon   +535 rota   +542 hata   -7  rota  8922 mm
     -61 ms T        D/C/E/F  88   0  26   3  komut  746/ 773  yon   +534 rota   +542 hata   -8  rota  8928 mm
     -51 ms T        D/C/E/F  94   0   8   6  komut  970/ 549  yon   +535 rota   +542 hata   -8  rota  8933 mm
     -40 ms T        D/C/E/F  97   4  47  47  komut  722/ 797  yon   +535 rota   +542 hata   -7  rota  8941 mm
     -30 ms T        D/C/E/F  98   6  86  82  komut  419/1000  yon   +536 rota   +542 hata   -6  rota  8945 mm
     -20 ms T        D/C/E/F  96   8  89  85  komut  405/1000  yon   +536 rota   +542 hata   -6  rota  8951 mm
     -10 ms T        D/C/E/F  98  11  90  89  komut  470/1000  yon   +537 rota   +542 hata   -5  rota  8955 mm
      +0 ms T        D/C/E/F  92  16  90  84  komut  529/ 990  yon   +537 rota   +542 hata   -4  rota  8961 mm
     +10 ms T        D/C/E/F  95  22  90  89  komut  576/ 943  yon   +538 rota   +541 hata   -3  rota  8967 mm
     +21 ms T        D/C/E/F  93  30  90  90  komut  620/ 899  yon   +539 rota   +541 hata   -2  rota  8973 mm
     +32 ms T        D/C/E/F  97  45  92  89  komut  708/ 811  yon   +540 rota   +541 hata   -1  rota  8978 mm
     +53 ms T        D/C/E/F  97  66  92  89  komut  788/ 731  yon   +541 rota   +541 hata   -0  rota  8981 mm
     +65 ms T        D/C/E/F  95  86  81  92  komut  889/ 630  yon   +544 rota   +541 hata   +2  rota  8996 mm
     +76 ms T        D/C/E/F  97  89  68  90  komut  916/ 603  yon   +545 rota   +541 hata   +3  rota  9005 mm
     +87 ms T        D/C/E/F  93  88  52  93  komut  983/ 536  yon   +545 rota   +541 hata   +4  rota  9011 mm
     +98 ms T        D/C/E/F  94  87  40  91  komut  988/ 531  yon   +545 rota   +541 hata   +4  rota  9017 mm
    +110 ms T        D/C/E/F  92  86  35  91  komut  976/ 543  yon   +545 rota   +541 hata   +4  rota  9026 mm
    +121 ms T        D/C/E/F  90  85  32  92  komut  961/ 558  yon   +545 rota   +541 hata   +4  rota  9033 mm
    +132 ms T        D/C/E/F  92  86  35  91  komut  938/ 581  yon   +545 rota   +541 hata   +4  rota  9039 mm
    +143 ms T        D/C/E/F  92  86  42  95  komut  887/ 632  yon   +544 rota   +541 hata   +3  rota  9045 mm
    +154 ms T        D/C/E/F  93  85  52  92  komut  815/ 704  yon   +544 rota   +541 hata   +3  rota  9051 mm
    +167 ms T        D/C/E/F  94  83  63  93  komut  754/ 765  yon   +543 rota   +541 hata   +2  rota  9059 mm
    +178 ms T        D/C/E/F  97  85  73  94  komut  703/ 816  yon   +542 rota   +541 hata   +1  rota  9066 mm
    +189 ms T        D/C/E/F  94  83  81  92  komut  687/ 832  yon   +541 rota   +541 hata   +0  rota  9071 mm
    +200 ms T        D/C/E/F  97  83  83  93  komut  691/ 828  yon   +541 rota   +541 hata   -1  rota  9080 mm
    +210 ms T        D/C/E/F  94  77  83  91  komut  670/ 849  yon   +540 rota   +541 hata   -1  rota  9085 mm
    +221 ms T        D/C/E/F  96  68  83  92  komut  641/ 878  yon   +540 rota   +541 hata   -2  rota  9092 mm
    +232 ms T        D/C/E/F  97  44  83  93  komut  566/ 953  yon   +539 rota   +541 hata   -2  rota  9098 mm
    +242 ms T        D/C/E/F  96  38  83  92  komut  557/ 962  yon   +539 rota   +541 hata   -2  rota  9104 mm
    +253 ms T        D/C/E/F  98  34  82  92  komut  569/ 950  yon   +539 rota   +541 hata   -2  rota  9110 mm
    +265 ms T        D/C/E/F  97  34  82  92  komut  595/ 924  yon   +539 rota   +541 hata   -2  rota  9119 mm
    +277 ms T        D/C/E/F  97  37  83  92  komut  622/ 897  yon   +540 rota   +541 hata   -1  rota  9127 mm
    +288 ms T        D/C/E/F  97  46  84  92  komut  681/ 838  yon   +541 rota   +541 hata   -0  rota  9213 mm
    +299 ms T        D/C/E/F  93  58  82  91  komut  740/ 779  yon   +541 rota   +541 hata   +0  rota  9318 mm
    +310 ms T        D/C/E/F  93  66  82  91  komut  776/ 743  yon   +542 rota   +541 hata   +1  rota  9413 mm
    +320 ms T        D/C/E/F  92  74  81  90  komut  809/ 710  yon   +543 rota   +541 hata   +2  rota  9417 mm
    +332 ms T        D/C/E/F  95  84  80  91  komut  826/ 693  yon   +544 rota   +541 hata   +2  rota  9424 mm
    +342 ms T        D/C/E/F  95  85  71  92  komut  884/ 635  yon   +544 rota   +541 hata   +3  rota  9429 mm
    +353 ms T        D/C/E/F  95  85  62  91  komut  906/ 613  yon   +545 rota   +541 hata   +3  rota  9435 mm
    +366 ms T        D/C/E/F  92  86  50  92  komut  936/ 583  yon   +545 rota   +541 hata   +4  rota  9444 mm
    +376 ms T        D/C/E/F  91  85  39  93  komut  966/ 553  yon   +545 rota   +541 hata   +4  rota  9451 mm
    +386 ms T        D/C/E/F  90  87  35  94  komut  983/ 536  yon   +545 rota   +541 hata   +4  rota  9457 mm
    +396 ms T        D/C/E/F  89  88  33  92  komut  961/ 558  yon   +545 rota   +541 hata   +4  rota  9463 mm
    +406 ms T        D/C/E/F  90  88  34  92  komut  942/ 577  yon   +544 rota   +541 hata   +3  rota  9469 mm
    +416 ms T        D/C/E/F  91  88  36  90  komut  924/ 595  yon   +544 rota   +541 hata   +3  rota  9475 mm
    +428 ms T        D/C/E/F  90  89  43  90  komut  886/ 633  yon   +543 rota   +541 hata   +2  rota  9481 mm
    +438 ms T        D/C/E/F  90  88  48  90  komut  844/ 675  yon   +542 rota   +541 hata   +1  rota  9487 mm
    +448 ms T        D/C/E/F  92  88  51  90  komut  827/ 692  yon   +542 rota   +541 hata   +1  rota  9493 mm
    +460 ms T        D/C/E/F  92  88  55  82  komut  822/ 697  yon   +541 rota   +541 hata   -0  rota  9502 mm
    +470 ms T        D/C/E/F  91  87  55  68  komut  860/ 659  yon   +540 rota   +541 hata   -1  rota  9508 mm
    +480 ms T        D/C/E/F  92  89  53  64  komut  887/ 632  yon   +539 rota   +541 hata   -2  rota  9515 mm
    +491 ms T        D/C/E/F  92  88  48  63  komut  912/ 607  yon   +539 rota   +541 hata   -2  rota  9521 mm
    +503 ms T        D/C/E/F  93  89  41  68  komut  939/ 580  yon   +538 rota   +541 hata   -3  rota  9527 mm
    +514 ms T        D/C/E/F  93  90  31  92  komut  958/ 561  yon   +537 rota   +541 hata   -4  rota  9537 mm
    +525 ms T        D/C/E/F  93  92   6  92  komut 1000/ 463  yon   +536 rota   +540 hata   -4  rota  9543 mm
    +536 ms T        D/C/E/F  92  91   1  94  komut 1000/ 453  yon   +535 rota   +540 hata   -5  rota  9549 mm
    +548 ms T        D/C/E/F  94  90   0  93  komut 1000/ 476  yon   +534 rota   +538 hata   -4  rota  9556 mm
    +560 ms T        D/C/E/F  95  89   0  70  komut 1000/ 450  yon   +533 rota   +536 hata   -4  rota  9565 mm
    +570 ms T        D/C/E/F  95  89   4  35  komut 1000/ 416  yon   +532 rota   +534 hata   -3  rota  9571 mm
    +580 ms SAG_BAS  D/C/E/F  96  88  19   6  komut  880/-380  yon   +530 rota   +532 hata   -2  rota  9577 mm
    +591 ms SAG      D/C/E/F  94  88  63   0  komut  880/-380  yon   +529 rota   +529 hata   -0  rota  9583 mm
    +603 ms SAG      D/C/E/F  96  87  83   0  komut  880/-380  yon   +528 rota   +527 hata   +1  rota  9588 mm
    +613 ms SAG      D/C/E/F  99  86  85  20  komut  880/-380  yon   +526 rota   +525 hata   +1  rota  9592 mm
    +623 ms SAG      D/C/E/F  94  85  87  52  komut  880/-380  yon   +525 rota   +525 hata   -0  rota  9592 mm
    +633 ms SAG      D/C/E/F  98  87  86  74  komut  880/-220  yon   +523 rota   +524 hata   -1  rota  9593 mm
    +643 ms SAG      D/C/E/F  95  85  90  90  komut  880/-220  yon   +522 rota   +523 hata   -1  rota  9595 mm
    +653 ms SAG      D/C/E/F  98  86  88  96  komut  880/-220  yon   +520 rota   +521 hata   -0  rota  9600 mm
    +663 ms SAG      D/C/E/F 100  85  89  93  komut  880/-220  yon   +518 rota   +519 hata   -0  rota  9602 mm
    +673 ms SAG      D/C/E/F  91  84  86  94  komut  880/-220  yon   +517 rota   +517 hata   -0  rota  9606 mm
    +683 ms SAG      D/C/E/F 100  86  84  92  komut  880/-220  yon   +515 rota   +515 hata   -0  rota  9610 mm
    +693 ms SAG      D/C/E/F  92  83  88  91  komut  880/-220  yon   +513 rota   +514 hata   -1  rota  9612 mm
    +703 ms SAG      D/C/E/F  99  84  86  97  komut  880/-220  yon   +511 rota   +511 hata   -1  rota  9617 mm
    +713 ms SAG      D/C/E/F  97  83  84  88  komut  880/-220  yon   +509 rota   +509 hata   -0  rota  9620 mm
    +723 ms SAG      D/C/E/F  91  84  89 100  komut  880/-220  yon   +506 rota   +507 hata   -0  rota  9626 mm
    +733 ms SAG      D/C/E/F  99  84  84  90  komut  880/-220  yon   +504 rota   +505 hata   -1  rota  9628 mm
    +743 ms SAG      D/C/E/F  92  84  85  90  komut  880/-220  yon   +502 rota   +503 hata   -1  rota  9630 mm
    +753 ms SAG      D/C/E/F  96  85  87  84  komut  880/-220  yon   +500 rota   +502 hata   -2  rota  9634 mm
    +763 ms SAG      D/C/E/F  95  84  84  84  komut  880/-220  yon   +498 rota   +499 hata   -2  rota  9636 mm
    +773 ms SAG      D/C/E/F  92  87  90  57  komut  880/-220  yon   +495 rota   +497 hata   -2  rota  9642 mm
    +783 ms SAG      D/C/E/F  97  84  87  36  komut  880/-220  yon   +493 rota   +493 hata   -0  rota  9648 mm
    +793 ms SAG      D/C/E/F  93  87  87   6  komut  880/-220  yon   +491 rota   +489 hata   +1  rota  9654 mm
    +803 ms SAG      D/C/E/F  96  88  85   0  komut  880/-220  yon   +488 rota   +488 hata   +1  rota  9660 mm
    +813 ms SAG      D/C/E/F  94  90  91   0  komut  880/-220  yon   +486 rota   +485 hata   +1  rota  9661 mm
    +823 ms SAG      D/C/E/F  94  92  87  14  komut  880/-220  yon   +484 rota   +484 hata   -0  rota  9664 mm
    +834 ms SAG      D/C/E/F  93  92  91  54  komut  880/-220  yon   +481 rota   +482 hata   -1  rota  9669 mm
    +844 ms SAG      D/C/E/F  97  94  87  87  komut  880/-220  yon   +478 rota   +480 hata   -1  rota  9671 mm
    +856 ms SAG      D/C/E/F  95  94  81  93  komut  880/-220  yon   +475 rota   +477 hata   -2  rota  9675 mm
    +869 ms SAG      D/C/E/F  95  96  48  94  komut  880/-220  yon   +472 rota   +475 hata   -3  rota  9679 mm
```

## Kavsaklar
- eleman 27 X, 16.3 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 23 X, 19.2 sn: K algisi yok, donus -, yon degisimi -4 -> duz gecti
- eleman 17 X, 23.8 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 13 X, 26.7 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  597 |  4.1 /  0.9 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  598 | 10.3 /  3.0 | 13.2 | 4 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  564 | 12.2 /  4.0 | 11.5 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  568 | 17.7 /  6.3 |  7.5 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  589 | 17.8 /  4.7 | 12.6 | 5 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  579 | 18.2 /  6.6 |  5.1 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  588 | 10.9 /  3.4 | 14.9 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  545 | 15.9 /  4.8 | 12.3 | 2 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  584 | 15.5 /  5.5 | 10.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  540 |  9.6 /  2.5 | 10.5 | 1 | 100% | 0
24 L90C  -> 23 X     |  280 |  571 | 10.9 /  3.8 | 13.1 | 4 |  88% | 1
23 X     -> 22 R90C  |  452 |  600 |  4.4 /  1.3 | 22.2 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  581 | 22.2 /  6.4 | 12.3 | 3 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  577 | 15.8 /  5.4 |  9.9 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  598 | 11.4 /  4.3 |  6.1 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  559 | 19.6 /  6.8 | 12.3 | 2 |  85% | 1
13 X     -> 12 L90S  |  388 |  585 | 13.4 /  4.3 | 15.3 | 3 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  595 | 16.2 /  4.8 | 10.2 | 5 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.80 | SOL |  +50 |  229 | 10 L90C (+5) | kose | 21/33/74/78
  3.13 | SAG |  -60 |  286 | 9 R90C (+6) | kose | 88/87/36/31
  3.87 | SAG |  -68 |  337 | 8 R90C (+3) | kose | 92/89/7/23
  5.26 | SOL |  +46 |  222 | 7 L90C (-10) | kose | 27/87/88/92
  6.54 | SOL |  +60 |  279 | 5 L90C (-67) | kose | 0/20/84/90
  7.24 | SOL |  +38 |  199 | 4 L60S (-12) | kose | 20/45/93/89
  8.05 | SAG |  -45 |  265 | 3 R60S (-24) | kose | 89/76/17/28
  8.81 | SAG |  -87 |  442 | 2 R90S (-31) | kose | 97/79/46/0
  9.65 | SOL |  +72 |  369 | 1 L90S (-38) | kose | 0/18/7/90
 11.04 | SOL | +113 |  482 | 34 L90S (-21) | kose | 34/87/28/93
 12.10 | SAG |  -82 |  442 | 32 R90S (-31) | kose | 93/15/24/0
 12.99 | SOL |  +75 |  311 | 31 L90S (-20) | kose | 0/24/94/86
 13.73 | SAG |  -96 |  434 | 30 R90S (-36) | kose | 94/86/3/0
 14.86 | SOL |  +26 |  177 | 29 L45S (+28) | kose | 34/96/97/92
 15.39 | SOL |  +61 |  254 | 28 L90S (-16) | kose | 30/28/94/89
 16.02 | SOL |   +2 |   38 | 28 L90S (+102) | kose | 3/79/86/91
 16.76 | SOL |  +63 |  320 | 26 L90C (-1) | kose | 19/35/95/93
 17.55 | SOL |  +60 |  304 | 25 L90C (-7) | kose | 23/18/88/93
 18.34 | SOL |  +49 |  218 | 24 L90C (+8) | kose | 10/46/87/66
 19.01 | SOL |   -1 |   21 | 24 L90C (+260) | kose | 3/75/70/88
 19.68 | SAG |  -63 |  305 | 22 R90C (+25) | kose | 96/88/19/6
 20.34 | SOL |  +57 |  279 | 21 L90C (+12) | kose | 3/80/84/93
 20.87 | SOL |  +45 |  225 | 20 L90C (-40) | kose | 29/80/87/95
 21.39 | SOL |  +28 |  214 | 20 L90C (+128) | kose | 33/95/93/93
 22.14 | SOL |  +75 |  421 | 19 L90S (-66) | kose | 21/53/38/92
 23.12 | SAG |  -75 |  405 | 18 R90S (-31) | kose | 94/8/28/16
 23.75 | SAG |   +0 |   18 | 17 X (-94) | kavsakta | 90/89/33/18
 24.40 | SOL |  +71 |  380 | 16 L90S (-6) | kose | 26/70/4/93
 25.14 | SOL |  +76 |  392 | 15 L90S (-18) | kose | 29/83/65/68
 25.91 | SOL |  +70 |  331 | 14 L90S (-27) | kose | 25/67/36/94
 26.58 | SOL |   +2 |   11 | 13 X (-121) | kavsakta | 30/40/87/83
 27.42 | SOL |  +75 |  366 | 12 L90S (-29) | kose | 9/4/83/89
 28.86 | SOL |  +47 |  239 | 11 L90C (+8) | kose | 27/48/86/94
 29.48 | SOL |   +3 |   22 | 11 L90C (+160) | kose | 22/14/67/97

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 22 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.80 | Sol | 21 | 33 | Keskin | S viraj sonu |
| 2 | 3.13 | Sağ | 31 | 36 | Keskin | S viraj 2 |
| 3 | 3.87 | Sağ | 23 | 7 | Keskin | S viraj 1 |
| 4 | 5.26 | Sol | 27 | 87 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.54 | Sol | 0 | 20 | Keskin | sağ üst yuvarlak köşe |
| 6 | 7.24 | Sol | 20 | 45 | Keskin | çapraz sonu |
| 7 | 8.05 | Sağ | 28 | 17 | Keskin | çapraz başlangıcı |
| 8 | 8.81 | Sağ | 0 | 46 | Keskin | iç basamak |
| 9 | 9.65 | Sol | 0 | 18 | Keskin | üst kenar sonu köşesi |
| 10 | 11.04 | Sol | 34 | 87 | Yay | sol üst köşe (bitişten önce) |
| 11 | 12.10 | Sağ | 0 | 24 | Keskin | zikzak 3. köşe |
| 12 | 12.99 | Sol | 0 | 24 | Keskin | zikzak 2. köşe |
| 13 | 13.73 | Sağ | 0 | 3 | Keskin | zikzak 1. köşe |
| 14 | 14.86 | Sol | 34 | 96 | Yay | zikzak girişi |
| 15 | 15.39 | Sol | 30 | 28 | Keskin | sol kenar köşesi |
| 16 | 16.02 | Sol | 3 | 79 | Yay | sol kenar köşesi |
| 17 | 16.76 | Sol | 19 | 35 | Keskin | yuvarlak kare 3. köşe |
| 18 | 17.55 | Sol | 23 | 18 | Keskin | yuvarlak kare 2. köşe |
| 19 | 18.34 | Sol | 10 | 46 | Keskin | yuvarlak kare 1. köşe |
| 20 | 19.01 | Sol | 3 | 75 | Yay | yuvarlak kare 1. köşe |
| 21 | 19.68 | Sağ | 6 | 19 | Keskin | yuvarlak kare girişi |
| 22 | 20.34 | Sol | 3 | 80 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 20.87 | Sol | 29 | 80 | Yay | sol alt yuvarlak köşe |
| 24 | 21.39 | Sol | 33 | 95 | Yay | sol alt yuvarlak köşe |
| 25 | 22.14 | Sol | 21 | 53 | Yay | alt basamak |
| 26 | 23.12 | Sağ | 16 | 28 | Keskin | kare çıkışı |
| 27 | 23.75 | Sağ | 18 | 33 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 24.40 | Sol | 26 | 70 | Yay | sağ kare 3. köşe |
| 29 | 25.14 | Sol | 29 | 83 | Yay | sağ kare 2. köşe |
| 30 | 25.91 | Sol | 25 | 67 | Yay | sağ kare 1. köşe |
| 31 | 26.58 | Sol | 30 | 40 | Keskin | sağ kare kavşağı (1. geçiş) |
| 32 | 27.42 | Sol | 9 | 4 | Keskin | sağ kare girişi |
| 33 | 28.86 | Sol | 27 | 48 | Keskin | sağ alt yuvarlak köşe |
| 34 | 29.48 | Sol | 22 | 14 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.69 | 1.71 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.73 | 1.75 | Sağ | 50 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.73 | 1.75 | Sol | 51 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.80 | 1.80 | Sol | 21 | altı | S viraj sonu | 1.80 sn dönüş başladı (okuma 21), 50° / 229 ms |
| 1.83 | 1.88 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.93 | 1.96 | Sol | 18 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.00 | 2.01 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.08 | 2.28 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.04 | 3.07 | Sağ | 70 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.12 | 3.13 | Sağ | 31 | altı | S viraj 2 | 3.13 sn dönüş başladı (okuma 31), 60° / 286 ms |
| 3.14 | 3.16 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.17 | 3.18 | Sağ | 39 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.31 | 3.32 | Sağ | 31 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.36 | 3.37 | Sağ | 21 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.78 | 3.82 | Sağ | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.86 | 3.87 | Sağ | 23 | altı | S viraj 1 | 3.87 sn dönüş başladı (okuma 23), 68° / 337 ms |
| 3.90 | 3.91 | Sağ | 14 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.12 | 4.13 | Sağ | 18 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.16 | 4.17 | Sağ | 28 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.24 | 5.26 | Sol | 27 | altı | kesikli bölümün alt köşesi | 5.26 sn dönüş başladı (okuma 27), 46° / 222 ms |
| 5.30 | 5.40 | Sol | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.44 | 5.46 | Sol | 14 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.46 | 6.50 | Sol | 70 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.54 | 6.54 | Sol | 42 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.57 | 6.57 | Sol | 42 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.74 | 6.78 | Sol | 8 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.22 | 7.24 | Sol | 20 | altı | çapraz sonu | 7.24 sn dönüş başladı (okuma 20), 38° / 199 ms, keskin köşe |
| 7.37 | 7.39 | Sol | 10 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.05 | 8.05 | Sağ | 28 | altı | çapraz başlangıcı | 8.05 sn dönüş başladı (okuma 28), 45° / 265 ms, keskin köşe |
| 8.09 | 8.10 | Sağ | 25 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.21 | 8.23 | Sağ | 22 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.27 | 8.27 | Sağ | 47 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.81 | 8.81 | Sağ | 38 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.82 | 8.84 | Sağ | 10 | altı | iç basamak | Yeni dönüş yok |
| 9.19 | 9.19 | Sağ | 51 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.21 | 9.21 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.64 | 9.64 | Sol | 39 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.67 | 9.67 | Sol | 49 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.94 | 9.95 | Sol | 24 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.97 | 9.97 | Sol | 58 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.96 | 10.98 | Sol | 69 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.03 | 11.04 | Sol | 34 | altı | sol üst köşe (bitişten önce) | 11.04 sn dönüş başladı (okuma 34), 113° / 482 ms, keskin köşe |
| 11.08 | 11.08 | Sol | 69 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 11.31 | 11.32 | Sol | 70 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.45 | 11.46 | Sol | 11 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.48 | 11.49 | Sol | 12 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.99 | 12.02 | Sağ | 64 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.11 | 12.11 | Sağ | 21 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 12.46 | 12.46 | Sağ | 36 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.97 | 12.97 | Sol | 63 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 13.01 | 13.02 | Sol | 16 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 13.23 | 13.24 | Sol | 9 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.26 | 13.27 | Sol | 12 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.64 | 13.65 | Sağ | 65 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.72 | 13.72 | Sağ | 37 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.75 | 13.75 | Sağ | 47 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.07 | 14.09 | Sağ | 17 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.12 | 14.12 | Sağ | 43 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.33 | 14.33 | Sol | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.56 | 14.57 | Sağ | 72 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.61 | 14.65 | Sol | 60 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.62 | 14.63 | Sağ | 60 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.84 | 14.87 | Sol | 15 | altı | zikzak girişi | 14.86 sn dönüş başladı (okuma 34), 26° / 177 ms, keskin köşe |
| 14.98 | 14.99 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.32 | 15.35 | Sol | 61 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.39 | 15.39 | Sol | 30 | altı | sol kenar köşesi | 15.39 sn dönüş başladı (okuma 30), 61° / 254 ms, keskin köşe |
| 15.43 | 15.44 | Sol | 18 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 15.56 | 15.57 | Sol | 20 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 15.60 | 15.61 | Sol | 19 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.96 | 15.98 | Sol | 67 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.02 | 16.02 | Sol | 35 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.05 | 16.05 | Sol | 37 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.06 | 16.06 | Sağ | 50 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.08 | 16.08 | Sağ | 54 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.76 | 16.76 | Sol | 19 | altı | yuvarlak kare 3. köşe | 16.76 sn dönüş başladı (okuma 19), 63° / 320 ms |
| 16.78 | 16.80 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.00 | 17.04 | Sol | 9 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.45 | 17.48 | Sol | 65 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 17.55 | 17.55 | Sol | 23 | altı | yuvarlak kare 2. köşe | 17.55 sn dönüş başladı (okuma 23), 60° / 304 ms |
| 17.59 | 17.59 | Sol | 38 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 17.62 | 17.63 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.77 | 17.80 | Sol | 12 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.83 | 17.84 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.25 | 18.29 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.33 | 18.34 | Sağ | 66 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.33 | 18.34 | Sol | 10 | altı | yuvarlak kare 1. köşe | 18.34 sn dönüş başladı (okuma 10), 49° / 218 ms |
| 18.37 | 18.41 | Sol | 10 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.45 | 18.48 | Sol | 23 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.52 | 18.53 | Sol | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.02 | 19.03 | Sağ | 26 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 19.03 | 19.03 | Sol | 47 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 19.06 | 19.06 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.57 | 19.60 | Sağ | 63 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 19.66 | 19.67 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.71 | 19.73 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.87 | 19.88 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.92 | 19.93 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.34 | 20.34 | Sol | 42 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 20.36 | 20.37 | Sol | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 20.52 | 20.54 | Sol | 17 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.57 | 20.58 | Sol | 8 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.87 | 20.88 | Sol | 11 | altı | sol alt yuvarlak köşe | 20.87 sn dönüş başladı (okuma 29), 45° / 225 ms |
| 20.94 | 21.01 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.08 | 21.11 | Sol | 14 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.38 | 21.40 | Sol | 15 | altı | sol alt yuvarlak köşe | 21.39 sn dönüş başladı (okuma 33), 28° / 214 ms |
| 21.52 | 21.54 | Sol | 10 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 22.14 | 22.14 | Sol | 21 | altı | alt basamak | 22.14 sn dönüş başladı (okuma 21), 75° / 421 ms, keskin köşe |
| 22.16 | 22.17 | Sol | 18 | altı | alt basamak | Yeni dönüş yok |
| 22.47 | 22.48 | Sol | 16 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.50 | 22.51 | Sol | 12 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.09 | 23.09 | Sol | 71 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 23.11 | 23.12 | Sağ | 16 | altı | kare çıkışı | 23.12 sn dönüş başladı (okuma 16), 75° / 405 ms, keskin köşe |
| 23.14 | 23.14 | Sağ | 28 | altı | kare çıkışı | Yeni dönüş yok |
| 23.43 | 23.44 | Sağ | 8 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.46 | 23.47 | Sağ | 19 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.74 | 23.75 | Sağ | 18 | altı | sağ kare kavşağı (2. geçiş) | 23.75 sn dönüş başladı (okuma 18), 0° / 18 ms |
| 23.76 | 23.77 | Sol | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.77 | 23.78 | Sağ | 16 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.79 | 23.80 | Sol | 22 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.86 | 23.88 | Sağ | 59 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.39 | 24.42 | Sol | 26 | altı | sağ kare 3. köşe | 24.40 sn dönüş başladı (okuma 26), 71° / 380 ms, keskin köşe |
| 24.70 | 24.71 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.73 | 24.74 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 25.13 | 25.14 | Sol | 29 | altı | sağ kare 2. köşe | 25.14 sn dönüş başladı (okuma 29), 76° / 392 ms, keskin köşe |
| 25.13 | 25.16 | Sağ | 68 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.18 | 25.19 | Sol | 31 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.45 | 25.46 | Sol | 35 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.49 | 25.49 | Sol | 26 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.91 | 25.91 | Sol | 25 | altı | sağ kare 1. köşe | 25.91 sn dönüş başladı (okuma 25), 70° / 331 ms, keskin köşe |
| 25.95 | 25.95 | Sol | 40 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 26.17 | 26.18 | Sol | 12 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.57 | 26.58 | Sol | 30 | altı | sağ kare kavşağı (1. geçiş) | 26.58 sn dönüş başladı (okuma 30), 2° / 11 ms |
| 26.59 | 26.59 | Sağ | 33 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.61 | 26.62 | Sağ | 21 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 26.61 | 26.62 | Sol | 29 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 27.41 | 27.42 | Sol | 9 | altı | sağ kare girişi | 27.42 sn dönüş başladı (okuma 9), 75° / 366 ms, keskin köşe |
| 27.44 | 27.45 | Sol | 30 | altı | sağ kare girişi | Yeni dönüş yok |
| 27.72 | 27.72 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.74 | 27.74 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 28.79 | 28.80 | Sol | 63 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 28.85 | 28.86 | Sol | 27 | altı | sağ alt yuvarlak köşe | 28.86 sn dönüş başladı (okuma 27), 47° / 239 ms |
| 28.90 | 29.00 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.05 | 29.07 | Sol | 16 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.46 | 29.49 | Sol | 8 | altı | sağ alt yuvarlak köşe | 29.48 sn dönüş başladı (okuma 22), 3° / 22 ms |
| 29.49 | 29.51 | Sağ | 8 | altı | sağ kare girişi ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.1, 8 R90C 3.9, 7 L90C 5.3, 6 GAP 6.1, 5 L90C 6.6, 4 L60S 7.3, 3 R60S 8.1, 2 R90S 9.0, 1 L90S 9.7, 34 L90S 11.1, 33 L45S 11.4, 32 R90S 12.2, 31 L90S 13.0, 30 R90S 13.8, 29 L45S 14.7, 28 L90S 15.4, 27 X 16.4, 26 L90C 16.8, 25 L90C 17.6, 24 L90C 18.3, 23 X 19.3, 22 R90C 19.6, 21 L90C 20.3, 20 L90C 21.0, 19 L90S 22.3, 18 R90S 23.2, 17 X 23.9, 16 L90S 24.4, 15 L90S 25.2, 14 L90S 26.0, 13 X 26.8, 12 L90S 27.5, 11 L90C 28.7

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu1_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu1_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu1_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-kosu1_olay1.png
