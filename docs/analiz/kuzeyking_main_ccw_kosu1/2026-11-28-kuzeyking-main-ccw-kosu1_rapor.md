# Kosu analizi: 2026-11-28-kuzeyking-main-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2505 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 26.18 sn.
Son durum: DUR. Donus 36 (kose 34, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.3 sn. Ani teker komut degisimi 139 (5.1/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA  (16.88 - 17.38 sn)
Yer: rota 9119 mm: onceki eleman 23 X (19 mm geride), sonraki 22 R90C (433 mm ileride)
- 300 mm robot yolunda rota 552 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -117 ms T        D/C/E/F  98  94  83  92  komut 1000/ 938  yon   +540 rota   +540 hata   -1  rota  9029 mm
    -104 ms T        D/C/E/F  96  93  85  93  komut  999/ 960  yon   +540 rota   +540 hata   -1  rota  9037 mm
     -92 ms T        D/C/E/F  96  91  89  92  komut  943/1000  yon   +540 rota   +540 hata   -1  rota  9047 mm
     -81 ms T        D/C/E/F  96  91  89  94  komut  960/ 999  yon   +540 rota   +540 hata   -1  rota  9056 mm
     -70 ms T        D/C/E/F  97  89  89  91  komut  963/ 996  yon   +539 rota   +540 hata   -1  rota  9065 mm
     -58 ms T        D/C/E/F  95  86  90  92  komut  972/ 987  yon   +539 rota   +540 hata   -1  rota  9072 mm
     -46 ms T        D/C/E/F  95  85  91  89  komut  949/1000  yon   +539 rota   +540 hata   -1  rota  9082 mm
     -35 ms T        D/C/E/F  97  83  90  89  komut  958/1000  yon   +539 rota   +540 hata   -1  rota  9089 mm
     -23 ms T        D/C/E/F  95  84  89  90  komut 1000/ 959  yon   +539 rota   +540 hata   -1  rota  9099 mm
     -11 ms T        D/C/E/F  96  84  91  89  komut  952/1000  yon   +540 rota   +540 hata   -1  rota  9109 mm
      +0 ms T        D/C/E/F  94  82  91  89  komut  949/1000  yon   +540 rota   +540 hata   -1  rota  9119 mm
     +13 ms T        D/C/E/F  95  83  91  88  komut  968/ 991  yon   +540 rota   +540 hata   -1  rota  9127 mm
     +23 ms T        D/C/E/F  94  83  90  89  komut  979/ 980  yon   +540 rota   +540 hata   -1  rota  9137 mm
     +35 ms T        D/C/E/F  96  84  91  89  komut  973/ 986  yon   +540 rota   +540 hata   -0  rota  9148 mm
     +47 ms T        D/C/E/F  95  83  89  89  komut  974/ 985  yon   +540 rota   +541 hata   -0  rota  9155 mm
     +59 ms T        D/C/E/F  94  83  87  89  komut 1000/ 948  yon   +540 rota   +540 hata   -0  rota  9240 mm
     +69 ms T        D/C/E/F  96  85  84  88  komut  996/ 963  yon   +541 rota   +541 hata   +0  rota  9356 mm
     +80 ms T        D/C/E/F  94  84  80  89  komut  983/ 976  yon   +541 rota   +541 hata   +0  rota  9428 mm
     +92 ms T        D/C/E/F  95  83  78  90  komut  980/ 979  yon   +541 rota   +540 hata   +0  rota  9438 mm
    +104 ms T        D/C/E/F  95  83  78  90  komut  978/ 981  yon   +541 rota   +541 hata   +0  rota  9447 mm
    +117 ms T        D/C/E/F  95  84  76  90  komut 1000/ 933  yon   +541 rota   +541 hata   +0  rota  9456 mm
    +128 ms T        D/C/E/F  97  84  72  88  komut 1000/ 934  yon   +541 rota   +541 hata   +0  rota  9466 mm
    +139 ms T        D/C/E/F  97  84  70  87  komut 1000/ 927  yon   +541 rota   +541 hata   +0  rota  9473 mm
    +150 ms T        D/C/E/F  97  85  64  88  komut 1000/ 886  yon   +540 rota   +541 hata   -0  rota  9482 mm
    +162 ms T        D/C/E/F  96  85  56  88  komut 1000/ 859  yon   +540 rota   +541 hata   -0  rota  9490 mm
    +174 ms T        D/C/E/F  98  86  44  81  komut 1000/ 769  yon   +540 rota   +541 hata   -1  rota  9500 mm
    +186 ms T        D/C/E/F  97  85  16  53  komut 1000/ 597  yon   +540 rota   +541 hata   -1  rota  9509 mm
    +197 ms T        D/C/E/F  98  86   2  55  komut 1000/ 529  yon   +539 rota   +541 hata   -1  rota  9517 mm
    +208 ms T        D/C/E/F  96  87   0  76  komut 1000/ 569  yon   +539 rota   +540 hata   -1  rota  9524 mm
    +219 ms T        D/C/E/F  97  86   0  90  komut 1000/ 659  yon   +539 rota   +540 hata   -2  rota  9534 mm
    +229 ms T        D/C/E/F  96  85  12  88  komut 1000/ 750  yon   +538 rota   +540 hata   -2  rota  9541 mm
    +239 ms T        D/C/E/F  96  85  39  71  komut 1000/ 848  yon   +538 rota   +539 hata   -1  rota  9547 mm
    +242 ms SAG_BAS  D/C/E/F  96  86  70  21  komut 1000/-1000  yon   +538 rota   +539 hata   -1  rota  9550 mm
    +253 ms SAG      D/C/E/F  94  83  81   0  komut 1000/-1000  yon   +537 rota   +537 hata   -0  rota  9559 mm
    +265 ms SAG      D/C/E/F  95  84  84   5  komut 1000/-1000  yon   +536 rota   +535 hata   +1  rota  9567 mm
    +275 ms SAG      D/C/E/F  98  86  84  45  komut 1000/-1000  yon   +535 rota   +534 hata   +2  rota  9572 mm
    +285 ms SAG      D/C/E/F  96  88  85  77  komut 1000/   0  yon   +534 rota   +532 hata   +2  rota  9575 mm
    +296 ms SAG      D/C/E/F  99  88  87  88  komut 1000/   0  yon   +532 rota   +530 hata   +2  rota  9578 mm
    +306 ms SAG      D/C/E/F  92  92  90  94  komut 1000/   0  yon   +530 rota   +529 hata   +2  rota  9583 mm
    +317 ms SAG      D/C/E/F  98  94  89  94  komut 1000/   0  yon   +528 rota   +527 hata   +1  rota  9587 mm
    +327 ms SAG      D/C/E/F  97  92  92  97  komut 1000/   0  yon   +526 rota   +525 hata   +1  rota  9590 mm
    +338 ms SAG      D/C/E/F  95  93  89  90  komut 1000/   0  yon   +524 rota   +523 hata   +1  rota  9596 mm
    +348 ms SAG      D/C/E/F  95  94  92  94  komut 1000/   0  yon   +521 rota   +520 hata   +1  rota  9600 mm
    +358 ms SAG      D/C/E/F  95  94  90  87  komut 1000/   0  yon   +519 rota   +518 hata   +1  rota  9603 mm
    +370 ms SAG      D/C/E/F  95  96  93  95  komut 1000/   0  yon   +516 rota   +515 hata   +0  rota  9609 mm
    +381 ms SAG      D/C/E/F  93  96  96  93  komut 1000/   0  yon   +513 rota   +514 hata   -1  rota  9614 mm
    +392 ms SAG      D/C/E/F  93  95  93  88  komut 1000/   0  yon   +510 rota   +511 hata   -1  rota  9616 mm
    +402 ms SAG      D/C/E/F  93  94  96  94  komut 1000/   0  yon   +507 rota   +508 hata   -1  rota  9621 mm
    +412 ms SAG      D/C/E/F  92  95  98  92  komut 1000/   0  yon   +505 rota   +506 hata   -2  rota  9625 mm
    +422 ms SAG      D/C/E/F  90  94  95  87  komut 1000/   0  yon   +502 rota   +505 hata   -2  rota  9628 mm
    +432 ms SAG      D/C/E/F  93  96  98  82  komut 1000/   0  yon   +499 rota   +502 hata   -3  rota  9631 mm
    +443 ms SAG      D/C/E/F  90  95  98  55  komut 1000/   0  yon   +497 rota   +499 hata   -2  rota  9638 mm
    +453 ms SAG      D/C/E/F  92  96  97   0  komut 1000/   0  yon   +493 rota   +494 hata   -0  rota  9646 mm
    +476 ms SAG      D/C/E/F  92  96  97   0  komut 1000/   0  yon   +491 rota   +492 hata   -0  rota  9651 mm
    +486 ms SAG      D/C/E/F  94  96  96  54  komut 1000/   0  yon   +483 rota   +485 hata   -2  rota  9660 mm
    +497 ms SAG      D/C/E/F  94  96  93  89  komut 1000/   0  yon   +480 rota   +483 hata   -3  rota  9664 mm
    +508 ms SAG      D/C/E/F  91  93  69  89  komut 1000/   0  yon   +477 rota   +479 hata   -2  rota  9670 mm
    +513 ms SAG      D/C/E/F  91  93  33  92  komut 1000/   0  yon   +476 rota   +477 hata   -1  rota  9674 mm
    +525 ms SAG_BIT  D/C/E/F  90  91   3  90  komut  150/1000  yon   +472 rota   +473 hata   -0  rota  9683 mm
    +538 ms T        D/C/E/F  92  89   0  89  komut  150/1000  yon   +469 rota   +470 hata   -1  rota  9686 mm
```

## Kavsaklar
- eleman 27 X, 14.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 16.8 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 20.9 sn: K algisi VAR, donus -, yon degisimi -2 -> duz gecti
- eleman 13 X, 23.4 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  776 |  3.8 /  1.4 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  764 |  4.9 /  1.5 |  6.4 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  709 |  6.5 /  2.3 |  4.5 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  642 |  6.6 /  1.7 |  0.0 | 2 |  83% | 1
 1 L90S  -> 34 L90S  |  616 |  737 |  7.4 /  2.1 |  2.2 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  623 |  7.9 /  3.1 |  5.7 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  709 |  3.1 /  0.8 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  644 |  3.6 /  1.4 | 12.6 | 1 |  70% | 1
30 R90S  -> 29 L45S  |  324 |  662 | 10.6 /  2.9 |  5.0 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  680 |  6.9 /  2.5 |  4.7 | 1 |  90% | 1
24 L90C  -> 23 X     |  280 |  722 |  1.5 /  0.6 |  0.0 | 2 |  90% | 1
23 X     -> 22 R90C  |  452 |  748 |  0.4 /  0.1 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  671 | 11.3 /  4.2 |  5.2 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  672 |  4.9 /  1.5 |  4.8 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  750 |  1.8 /  0.6 |  0.0 | 4 | 100% | 0
14 L90S  -> 13 X     |  288 |  698 |  5.1 /  1.6 |  6.1 | 3 |  86% | 1
13 X     -> 12 L90S  |  388 |  769 |  1.5 /  0.5 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  739 |  8.3 /  1.8 |  2.3 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  735 | 18.6 /  4.5 |  1.5 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.20 | SOL |  +60 |  282 | 10 L90C (-15) | kose | 23/81/78/74
  2.37 | SAG |  -73 |  304 | 9 R90C (-9) | kose | 95/88/28/18
  3.05 | SAG |  -65 |  269 | 8 R90C (+5) | kose | 95/95/60/5
  4.17 | SOL |  +68 |  297 | 7 L90C (-26) | kose | 15/71/93/80
  4.76 | SOL |  +30 |  190 | 7 L90C (+136) | kose | 22/85/85/81
  5.44 | SOL |  +80 |  364 | 5 L90C (-68) | kose | 0/77/83/89
  6.12 | SOL |  +46 |  231 | 4 L60S (-42) | kose | 26/30/82/88
  6.87 | SAG |  -50 |  248 | 3 R60S (-30) | kose | 92/71/48/16
  7.52 | SAG |  -89 |  390 | 2 R90S (-4) | kose | 95/90/74/6
  8.20 | SOL |  +84 |  381 | 1 L90S (-120) | kose | 8/49/86/87
  9.38 | SOL | +134 |  552 | 34 L90S (-40) | kose | 0/47/81/81
 10.40 | SAG |  -90 |  402 | 32 R90S (-35) | kose | 95/90/66/1
 11.18 | SOL |  +88 |  398 | 31 L90S (-36) | kose | 7/64/84/86
 11.89 | SAG | -104 |  427 | 30 R90S (-127) | kose | 95/90/73/0
 12.78 | SOL |  +34 |  176 | 29 L45S (-28) | kose | 29/47/83/92
 13.39 | SOL |  +86 |  376 | 28 L90S (-42) | kose | 5/71/90/85
 14.03 | SOL |   +0 |    4 | 28 L90S (+221) | kose | 4/63/79/51
 14.59 | SOL |  +69 |  292 | 26 L90C (-8) | kose | 8/62/79/89
 15.25 | SOL |  +67 |  295 | 25 L90C (-16) | kose | 28/30/86/89
 15.93 | SOL |  +67 |  303 | 24 L90C (-18) | kose | 27/85/96/88
 16.62 | SOL |   +0 |    8 | 24 L90C (+275) | kose | 25/81/70/72
 17.12 | SAG |  -66 |  283 | 22 R90C (-2) | kose | 96/86/70/21
 17.74 | SOL |  +68 |  306 | 21 L90C (-20) | kose | 6/78/91/88
 18.26 | SOL |  +60 |  270 | 20 L90C (-37) | kose | 26/87/94/88
 18.80 | SOL |  +28 |  189 | 20 L90C (+128) | kose | 22/94/94/86
 19.42 | SOL |  +82 |  389 | 19 L90S (-47) | kose | 5/55/85/85
 20.23 | SAG |  -88 |  407 | 18 R90S (-41) | kose | 92/89/60/15
 20.85 | SOL |   +0 |    7 | 17 X (-95) | kavsakta | 23/82/88/84
 21.36 | SOL |  +84 |  388 | 16 L90S (-22) | kose | 10/80/86/87
 22.02 | SOL |  +84 |  377 | 15 L90S (-36) | kose | 18/80/77/67
 22.70 | SOL |  +87 |  373 | 14 L90S (-35) | kose | 0/38/92/89
 23.36 | SOL |   +0 |    5 | 13 X (-130) | kavsakta | 26/71/84/74
 23.98 | SOL |  +88 |  419 | 12 L90S (-44) | kose | 1/47/75/85
 25.22 | SOL |  +52 |  225 | 11 L90C (+3) | kose | 16/81/93/88
 25.84 | SOL |  +23 |  160 | 11 L90C (+144) | kose | 25/89/89/91
 27.03 | SOL |  +53 |  283 | 10 L90C (-22) | kose | 25/78/73/76

## Numaralı dış sensör dönüşleri
İlk tur: 35 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.20 | Sol | 23 | 81 | Yay | S viraj sonu |
| 2 | 2.37 | Sağ | 18 | 28 | Keskin | S viraj 2 |
| 3 | 3.05 | Sağ | 5 | 60 | Yay | S viraj 1 |
| 4 | 4.17 | Sol | 15 | 71 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.76 | Sol | 22 | 85 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.44 | Sol | 0 | 77 | Yay | sağ üst yuvarlak köşe |
| 7 | 6.12 | Sol | 26 | 30 | Keskin | çapraz sonu |
| 8 | 6.87 | Sağ | 16 | 48 | Keskin | çapraz başlangıcı |
| 9 | 7.52 | Sağ | 6 | 74 | Yay | iç basamak |
| 10 | 8.20 | Sol | 8 | 49 | Keskin | üst kenar sonu köşesi |
| 11 | 9.38 | Sol | 0 | 47 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 10.40 | Sağ | 1 | 66 | Yay | zikzak 3. köşe |
| 13 | 11.18 | Sol | 7 | 64 | Yay | zikzak 2. köşe |
| 14 | 11.89 | Sağ | 0 | 73 | Yay | zikzak 1. köşe |
| 15 | 12.78 | Sol | 29 | 47 | Keskin | zikzak girişi |
| 16 | 13.39 | Sol | 5 | 71 | Yay | sol kenar köşesi |
| 17 | 14.03 | Sol | 4 | 63 | Yay | sol kenar köşesi |
| 18 | 14.59 | Sol | 8 | 62 | Yay | yuvarlak kare 3. köşe |
| 19 | 15.25 | Sol | 28 | 30 | Keskin | yuvarlak kare 2. köşe |
| 20 | 15.93 | Sol | 27 | 85 | Yay | yuvarlak kare 1. köşe |
| 21 | 16.62 | Sol | 25 | 81 | Yay | yuvarlak kare 1. köşe |
| 22 | 17.12 | Sağ | 21 | 70 | Yay | yuvarlak kare girişi |
| 23 | 17.74 | Sol | 6 | 78 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 18.26 | Sol | 26 | 87 | Yay | sol alt yuvarlak köşe |
| 25 | 18.80 | Sol | 22 | 94 | Yay | sol alt yuvarlak köşe |
| 26 | 19.42 | Sol | 5 | 55 | Yay | alt basamak |
| 27 | 20.23 | Sağ | 15 | 60 | Yay | kare çıkışı |
| 28 | 20.85 | Sol | 23 | 82 | Yay | sağ kare kavşağı (2. geçiş) |
| 29 | 21.36 | Sol | 10 | 80 | Yay | sağ kare 3. köşe |
| 30 | 22.02 | Sol | 18 | 80 | Yay | sağ kare 2. köşe |
| 31 | 22.70 | Sol | 0 | 38 | Keskin | sağ kare 1. köşe |
| 32 | 23.36 | Sol | 26 | 71 | Yay | sağ kare kavşağı (1. geçiş) |
| 33 | 23.98 | Sol | 1 | 47 | Keskin | sağ kare girişi |
| 34 | 25.22 | Sol | 16 | 81 | Yay | sağ alt yuvarlak köşe |
| 35 | 25.84 | Sol | 25 | 89 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.13 | Sağ | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.13 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.13 | 1.14 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.14 | 1.30 | Sağ | 69 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.20 | 1.20 | Sol | 23 | altı | S viraj sonu | 1.20 sn dönüş başladı (okuma 23), 60° / 282 ms |
| 1.23 | 1.29 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.33 | 1.33 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.35 | 1.35 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.37 | 1.37 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.40 | 1.40 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.40 | 1.42 | Sol | 18 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.44 | 1.44 | Sol | 35 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.47 | 1.47 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.49 | 1.50 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.78 | 1.83 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.30 | 2.34 | Sağ | 60 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.36 | 2.37 | Sağ | 18 | altı | S viraj 2 | 2.37 sn dönüş başladı (okuma 18), 73° / 304 ms |
| 2.39 | 2.40 | Sağ | 22 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.42 | 2.44 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.59 | 2.59 | Sağ | 45 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.63 | 2.64 | Sağ | 15 | altı | S viraj 1 | Yeni dönüş yok |
| 2.96 | 3.00 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.03 | 3.04 | Sağ | 35 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.08 | 3.09 | Sağ | 38 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.25 | 3.25 | Sağ | 32 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.29 | 3.29 | Sağ | 71 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.16 | 4.17 | Sol | 15 | altı | kesikli bölümün alt köşesi | 4.17 sn dönüş başladı (okuma 15), 68° / 297 ms |
| 4.39 | 4.40 | Sol | 29 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.43 | 4.43 | Sol | 26 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.45 | 4.46 | Sağ | 72 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.48 | 4.48 | Sağ | 73 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.61 | 4.61 | Sağ | 73 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.73 | 4.76 | Sol | 22 | altı | kesikli bölümün alt köşesi | 4.76 sn dönüş başladı (okuma 22), 30° / 190 ms |
| 4.78 | 4.79 | Sol | 21 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.37 | 5.39 | Sol | 61 | üstü veya eşit | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.45 | 5.46 | Sol | 13 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.73 | 5.73 | Sol | 44 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.76 | 5.76 | Sol | 28 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.11 | 6.12 | Sol | 26 | altı | çapraz sonu | 6.12 sn dönüş başladı (okuma 26), 46° / 231 ms, keskin köşe |
| 6.15 | 6.16 | Sol | 17 | altı | çapraz sonu | Yeni dönüş yok |
| 6.25 | 6.26 | Sol | 48 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.29 | 6.30 | Sol | 13 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.87 | 6.87 | Sağ | 16 | altı | çapraz başlangıcı | 6.87 sn dönüş başladı (okuma 16), 50° / 248 ms, keskin köşe |
| 6.90 | 6.91 | Sağ | 38 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.04 | 7.05 | Sağ | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.08 | 7.08 | Sağ | 43 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.54 | 7.54 | Sağ | 54 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.83 | 7.83 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.87 | 7.87 | Sağ | 52 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.20 | 8.20 | Sol | 8 | altı | üst kenar sonu köşesi | 8.20 sn dönüş başladı (okuma 8), 84° / 381 ms, keskin köşe |
| 8.22 | 8.22 | Sol | 42 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.54 | 8.54 | Sol | 43 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.32 | 9.34 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.38 | 9.38 | Sol | 45 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.39 | 9.40 | Sol | 12 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.87 | 9.87 | Sol | 37 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.89 | 9.89 | Sol | 47 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.30 | 10.36 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.39 | 10.39 | Sağ | 38 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.41 | 10.42 | Sağ | 9 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.73 | 10.74 | Sağ | 9 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.18 | 11.18 | Sol | 69 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.20 | 11.20 | Sol | 60 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.51 | 11.52 | Sol | 11 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.54 | 11.54 | Sol | 32 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.81 | 11.84 | Sağ | 60 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.88 | 11.88 | Sağ | 41 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.90 | 11.91 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.24 | 12.25 | Sağ | 10 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.27 | 12.27 | Sağ | 32 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.48 | 12.48 | Sol | 73 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.64 | 12.70 | Sağ | 48 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.65 | 12.72 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.78 | 12.78 | Sol | 29 | altı | zikzak girişi | 12.78 sn dönüş başladı (okuma 29), 34° / 176 ms, keskin köşe |
| 12.83 | 12.86 | Sol | 14 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.91 | 12.92 | Sol | 23 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.33 | 13.35 | Sol | 61 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.37 | 13.37 | Sol | 57 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.40 | 13.41 | Sol | 12 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.69 | 13.71 | Sol | 12 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 44 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.03 | 14.04 | Sağ | 51 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.06 | 14.06 | Sağ | 67 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.58 | 14.59 | Sol | 8 | altı | yuvarlak kare 3. köşe | 14.59 sn dönüş başladı (okuma 8), 69° / 292 ms |
| 14.61 | 14.61 | Sol | 48 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.81 | 14.84 | Sol | 9 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.18 | 15.18 | Sol | 73 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.25 | 15.25 | Sol | 28 | altı | yuvarlak kare 2. köşe | 15.25 sn dönüş başladı (okuma 28), 67° / 295 ms |
| 15.28 | 15.29 | Sol | 11 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.32 | 15.32 | Sağ | 61 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.36 | 15.36 | Sol | 73 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.38 | 15.39 | Sol | 73 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.47 | 15.48 | Sol | 15 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.51 | 15.51 | Sol | 46 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.92 | 15.93 | Sol | 27 | altı | yuvarlak kare 1. köşe | 15.93 sn dönüş başladı (okuma 27), 67° / 303 ms |
| 15.96 | 15.97 | Sol | 32 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.99 | 16.01 | Sağ | 64 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.15 | 16.16 | Sol | 33 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.18 | 16.19 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.62 | 16.62 | Sol | 25 | altı | yuvarlak kare 1. köşe | 16.62 sn dönüş başladı (okuma 25), 0° / 8 ms |
| 16.62 | 16.63 | Sağ | 14 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.64 | 16.64 | Sol | 42 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.65 | 16.65 | Sağ | 50 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.07 | 17.08 | Sağ | 53 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.12 | 17.12 | Sağ | 21 | altı | yuvarlak kare girişi | 17.12 sn dönüş başladı (okuma 21), 66° / 283 ms |
| 17.16 | 17.16 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.32 | 17.32 | Sağ | 55 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.37 | 17.37 | Sağ | 54 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.73 | 17.73 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.76 | 17.76 | Sol | 39 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.97 | 17.98 | Sol | 15 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.01 | 18.01 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.26 | 18.26 | Sol | 26 | altı | sol alt yuvarlak köşe | 18.26 sn dönüş başladı (okuma 26), 60° / 270 ms |
| 18.30 | 18.32 | Sol | 23 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.42 | 18.46 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.51 | 18.52 | Sol | 14 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.79 | 18.80 | Sol | 22 | altı | sol alt yuvarlak köşe | 18.80 sn dönüş başladı (okuma 22), 28° / 189 ms |
| 18.92 | 18.93 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 19.41 | 19.41 | Sol | 56 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.44 | 19.44 | Sol | 40 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.74 | 19.75 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.77 | 19.77 | Sol | 18 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.23 | 20.23 | Sağ | 15 | altı | kare çıkışı | 20.23 sn dönüş başladı (okuma 15), 88° / 407 ms, keskin köşe |
| 20.26 | 20.26 | Sağ | 44 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.57 | 20.58 | Sağ | 13 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.60 | 20.60 | Sağ | 27 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.85 | 20.90 | Sol | 14 | altı | sağ kare kavşağı (2. geçiş) | 20.85 sn dönüş başladı (okuma 23), 0° / 7 ms |
| 20.86 | 20.86 | Sağ | 33 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.88 | 20.90 | Sağ | 16 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.93 | 20.97 | Sağ | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.36 | 21.36 | Sol | 10 | altı | sağ kare 3. köşe | 21.36 sn dönüş başladı (okuma 10), 84° / 388 ms, keskin köşe |
| 21.38 | 21.38 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.68 | 21.68 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.70 | 21.70 | Sol | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.00 | 22.04 | Sağ | 67 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.02 | 22.02 | Sol | 18 | altı | sağ kare 2. köşe | 22.02 sn dönüş başladı (okuma 18), 84° / 377 ms, keskin köşe |
| 22.05 | 22.05 | Sol | 40 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.33 | 22.33 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.35 | 22.35 | Sol | 31 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.69 | 22.69 | Sol | 38 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 22.72 | 22.72 | Sol | 20 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 23.00 | 23.01 | Sol | 20 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.03 | 23.03 | Sol | 16 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.36 | 23.37 | Sağ | 19 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.36 | 23.40 | Sol | 26 | altı | sağ kare kavşağı (1. geçiş) | 23.36 sn dönüş başladı (okuma 26), 0° / 5 ms |
| 23.43 | 23.45 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.98 | 23.98 | Sol | 52 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.99 | 24.00 | Sol | 13 | altı | sağ kare girişi | Yeni dönüş yok |
| 24.33 | 24.33 | Sol | 26 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.35 | 24.35 | Sol | 26 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.16 | 25.17 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.22 | 25.22 | Sol | 16 | altı | sağ alt yuvarlak köşe | 25.22 sn dönüş başladı (okuma 16), 52° / 225 ms |
| 25.25 | 25.26 | Sol | 34 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.36 | 25.37 | Sol | 21 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.41 | 25.44 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.81 | 25.85 | Sol | 12 | altı | sağ alt yuvarlak köşe | 25.84 sn dönüş başladı (okuma 25), 23° / 160 ms |
| 25.92 | 25.93 | Sol | 31 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.96 | 26.97 | Sol | 62 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 26.97 | 27.02 | Sağ | 69 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 27.02 | 27.03 | Sol | 25 | altı | S viraj sonu | 27.03 sn dönüş başladı (okuma 25), 53° / 283 ms |
| 27.06 | 27.11 | Sol | 14 | altı | S viraj sonu | Yeni dönüş yok |
| 27.08 | 27.10 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 27.12 | 27.12 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 27.27 | 27.29 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 27.27 | 27.35 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.2, 6 GAP 5.2, 5 L90C 5.5, 4 L60S 6.2, 3 R60S 6.9, 2 R90S 7.6, 1 L90S 8.3, 34 L90S 9.5, 33 L45S 9.8, 32 R90S 10.5, 31 L90S 11.2, 30 R90S 12.0, 29 L45S 12.8, 28 L90S 13.5, 27 X 14.3, 26 L90C 14.6, 25 L90C 15.3, 24 L90C 16.0, 23 X 16.9, 22 R90C 17.1, 21 L90C 17.8, 20 L90C 18.3, 19 L90S 19.5, 18 R90S 20.3, 17 X 21.0, 16 L90S 21.4, 15 L90S 22.1, 14 L90S 22.8, 13 X 23.5, 12 L90S 24.1, 11 L90C 25.2

Gorseller:
- docs/analiz/kuzeyking_main_ccw_kosu1/2026-11-28-kuzeyking-main-ccw-kosu1_kart.png
- docs/analiz/kuzeyking_main_ccw_kosu1/2026-11-28-kuzeyking-main-ccw-kosu1_donusler.png
- docs/analiz/kuzeyking_main_ccw_kosu1/2026-11-28-kuzeyking-main-ccw-kosu1_genel.png
- docs/analiz/kuzeyking_main_ccw_kosu1/2026-11-28-kuzeyking-main-ccw-kosu1_yon.png
- docs/analiz/kuzeyking_main_ccw_kosu1/2026-11-28-kuzeyking-main-ccw-kosu1_olay1.png
