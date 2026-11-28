# Kosu analizi: 2026-11-27-kuzeyking-hiz-seri-01

Kaynak: YOGUN bellek kaydi (2482 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 24.95 sn.
Son durum: DUR. Donus 36 (kose 32, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 11.3 sn. Ani teker komut degisimi 153 (5.5/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (15.67 - 16.24 sn)
Yer: rota 8793 mm: onceki eleman 25 L90C (257 mm geride), sonraki 23 X (307 mm ileride)
- 300 mm robot yolunda rota 552 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -58 ms robotun SOLUNDA 10 mm, -47 ms robotun SOLUNDA 11 mm, -36 ms robotun SOLUNDA 14 mm, -24 ms robotun SOLUNDA 12 mm, -11 ms robotun SOLUNDA 13 mm
- olaydan onceki 3 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -118 ms T        D/C/E/F  94  84  38  85  komut 1000/ 817  yon   +528 rota   +526 hata   +2  rota  8792 mm
    -105 ms T        D/C/E/F  89  83  49  93  komut 1000/ 901  yon   +528 rota   +526 hata   +2  rota  8792 mm
     -93 ms T        D/C/E/F  87  82  62  90  komut  958/1000  yon   +528 rota   +526 hata   +2  rota  8792 mm
     -80 ms T        D/C/E/F  89  78  84  83  komut  848/1000  yon   +527 rota   +526 hata   +1  rota  8792 mm
     -70 ms T        D/C/E/F  87  65  87  89  komut  817/1000  yon   +526 rota   +526 hata   +0  rota  8792 mm
     -58 ms T        D/C/E/F  90  45  88  84  komut  725/1000  yon   +526 rota   +526 hata   -0  rota  8792 mm
     -47 ms T        D/C/E/F  90  31  90  84  komut  712/1000  yon   +526 rota   +526 hata   -0  rota  8792 mm
     -36 ms T        D/C/E/F  92  19  90  86  komut  673/1000  yon   +526 rota   +526 hata   +0  rota  8792 mm
     -24 ms T        D/C/E/F  90   3  91  83  komut  610/1000  yon   +526 rota   +526 hata   +0  rota  8792 mm
     -11 ms T        D/C/E/F  93   1  93  84  komut  629/1000  yon   +526 rota   +526 hata   +0  rota  8792 mm
      +0 ms T        D/C/E/F  93   0  93  82  komut  656/1000  yon   +527 rota   +526 hata   +0  rota  8793 mm
     +11 ms T        D/C/E/F  93   0  95  83  komut  676/1000  yon   +527 rota   +530 hata   -3  rota  8801 mm
     +22 ms T        D/C/E/F  93   0  94  85  komut  699/1000  yon   +528 rota   +534 hata   -6  rota  8810 mm
     +34 ms T        D/C/E/F  92   1  93  85  komut  730/1000  yon   +529 rota   +536 hata   -7  rota  8816 mm
     +44 ms T        D/C/E/F  92   2  94  84  komut  739/1000  yon   +530 rota   +538 hata   -8  rota  8823 mm
     +57 ms T        D/C/E/F  94   2  94  83  komut  746/1000  yon   +531 rota   +539 hata   -8  rota  8832 mm
     +67 ms T        D/C/E/F  93   6  93  83  komut  763/1000  yon   +532 rota   +540 hata   -8  rota  8839 mm
     +77 ms T        D/C/E/F  94  11  94  83  komut  802/1000  yon   +533 rota   +540 hata   -7  rota  8845 mm
     +89 ms T        D/C/E/F  93  22  93  84  komut  866/1000  yon   +534 rota   +540 hata   -5  rota  8853 mm
    +101 ms T        D/C/E/F  93  33  93  85  komut  908/1000  yon   +535 rota   +539 hata   -4  rota  8861 mm
    +113 ms T        D/C/E/F  95  45  91  83  komut  953/1000  yon   +537 rota   +539 hata   -3  rota  8870 mm
    +123 ms T        D/C/E/F  94  72  90  84  komut 1000/ 942  yon   +538 rota   +539 hata   -1  rota  8880 mm
    +134 ms T        D/C/E/F  94  78  87  84  komut 1000/ 938  yon   +538 rota   +539 hata   -1  rota  8886 mm
    +145 ms T        D/C/E/F  94  82  78  84  komut 1000/ 915  yon   +539 rota   +539 hata   -1  rota  8894 mm
    +157 ms T        D/C/E/F  93  84  77  85  komut 1000/ 920  yon   +539 rota   +540 hata   -1  rota  8903 mm
    +167 ms T        D/C/E/F  90  83  77  85  komut 1000/ 954  yon   +539 rota   +541 hata   -1  rota  8913 mm
    +179 ms T        D/C/E/F  56  80  75  47  komut 1000/ 904  yon   +539 rota   +541 hata   -2  rota  8919 mm
    +184 ms K        D/C/E/F   4  51  70   0  komut 1000/1000  yon   +540 rota   +541 hata   -2  rota  8924 mm
    +194 ms K        D/C/E/F  12   2  16  21  komut 1000/1000  yon   +540 rota   +542 hata   -2  rota  8932 mm
    +206 ms T        D/C/E/F  69  14   1  76  komut  999/1000  yon   +540 rota   +542 hata   -2  rota  8939 mm
    +218 ms T        D/C/E/F  91  66  78  86  komut  951/1000  yon   +540 rota   +541 hata   -2  rota  8951 mm
    +231 ms T        D/C/E/F  89  74  80  84  komut  914/1000  yon   +539 rota   +541 hata   -2  rota  8958 mm
    +243 ms T        D/C/E/F  88  74  80  83  komut  950/1000  yon   +539 rota   +541 hata   -1  rota  8969 mm
    +265 ms T        D/C/E/F  94  76  82  88  komut  979/1000  yon   +539 rota   +540 hata   -1  rota  8986 mm
    +275 ms T        D/C/E/F  95  73  84  85  komut  953/1000  yon   +539 rota   +540 hata   -1  rota  8994 mm
    +287 ms T        D/C/E/F  94  74  84  88  komut  978/1000  yon   +539 rota   +540 hata   -1  rota  9004 mm
    +298 ms T        D/C/E/F  91  74  83  86  komut  980/1000  yon   +539 rota   +540 hata   -1  rota  9015 mm
    +308 ms T        D/C/E/F  91  74  84  87  komut  976/1000  yon   +540 rota   +540 hata   -1  rota  9024 mm
    +319 ms T        D/C/E/F  92  76  83  89  komut  999/1000  yon   +540 rota   +540 hata   -0  rota  9032 mm
    +331 ms T        D/C/E/F  92  75  85  86  komut  969/1000  yon   +540 rota   +540 hata   -0  rota  9040 mm
    +343 ms T        D/C/E/F  93  78  86  88  komut  980/1000  yon   +540 rota   +540 hata   -0  rota  9052 mm
    +356 ms T        D/C/E/F  91  77  85  87  komut  985/1000  yon   +540 rota   +540 hata   -0  rota  9124 mm
    +367 ms T        D/C/E/F  92  80  84  86  komut 1000/ 965  yon   +540 rota   +540 hata   +0  rota  9328 mm
    +379 ms T        D/C/E/F  92  81  83  89  komut 1000/ 987  yon   +540 rota   +540 hata   +0  rota  9335 mm
    +390 ms T        D/C/E/F  90  83  84  85  komut 1000/ 990  yon   +541 rota   +540 hata   +0  rota  9343 mm
    +402 ms T        D/C/E/F  93  85  84  87  komut 1000/ 995  yon   +541 rota   +540 hata   +0  rota  9356 mm
    +414 ms T        D/C/E/F  92  85  86  86  komut  999/1000  yon   +541 rota   +540 hata   +0  rota  9363 mm
    +425 ms T        D/C/E/F  92  85  85  87  komut  996/1000  yon   +541 rota   +540 hata   +0  rota  9371 mm
    +436 ms T        D/C/E/F  94  85  87  88  komut  997/1000  yon   +541 rota   +540 hata   +0  rota  9382 mm
    +449 ms T        D/C/E/F  94  89  88  88  komut 1000/ 992  yon   +541 rota   +540 hata   +0  rota  9393 mm
    +459 ms T        D/C/E/F  93  89  87  87  komut 1000/ 987  yon   +541 rota   +540 hata   +0  rota  9402 mm
    +469 ms T        D/C/E/F  95  88  85  86  komut 1000/ 996  yon   +541 rota   +540 hata   +1  rota  9411 mm
    +481 ms T        D/C/E/F  94  89  82  86  komut 1000/ 947  yon   +541 rota   +540 hata   +1  rota  9422 mm
    +494 ms T        D/C/E/F  95  88  83  87  komut  989/1000  yon   +541 rota   +540 hata   +1  rota  9432 mm
    +505 ms T        D/C/E/F  95  89  80  87  komut 1000/ 944  yon   +541 rota   +540 hata   +1  rota  9439 mm
    +515 ms T        D/C/E/F  94  88  78  86  komut 1000/ 957  yon   +541 rota   +540 hata   +1  rota  9447 mm
    +527 ms T        D/C/E/F  95  89  76  89  komut 1000/ 943  yon   +541 rota   +540 hata   +1  rota  9460 mm
    +538 ms T        D/C/E/F  93  89  72  88  komut 1000/ 934  yon   +541 rota   +540 hata   +1  rota  9467 mm
    +548 ms T        D/C/E/F  93  90  70  89  komut 1000/ 925  yon   +541 rota   +540 hata   +0  rota  9476 mm
    +560 ms T        D/C/E/F  91  89  62  87  komut 1000/ 902  yon   +540 rota   +540 hata   +0  rota  9483 mm
    +571 ms T        D/C/E/F  93  88  52  72  komut 1000/ 689  yon   +540 rota   +540 hata   +0  rota  9493 mm
    +583 ms T        D/C/E/F  93  88  24  52  komut 1000/ 330  yon   +540 rota   +540 hata   -0  rota  9503 mm
    +596 ms T        D/C/E/F  91  86   7  51  komut 1000/ 254  yon   +540 rota   +540 hata   -0  rota  9513 mm
    +609 ms T        D/C/E/F  92  86   0  85  komut 1000/ 625  yon   +539 rota   +540 hata   -1  rota  9523 mm
    +621 ms T        D/C/E/F  91  86  14  86  komut 1000/ 733  yon   +539 rota   +540 hata   -1  rota  9533 mm
```

## Kavsaklar
- eleman 27 X, 13.6 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 16.0 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 19.7 sn: K algisi yok, donus [('SOL', 3)], yon degisimi +7 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 22.3 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  737 |  8.5 /  2.8 |  9.8 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  812 |  3.1 /  0.9 |  2.6 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  735 |  7.3 /  1.9 |  4.5 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  660 | 14.4 /  4.5 |  7.7 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  779 | 14.6 /  4.2 |  2.1 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  769 |  3.2 /  1.0 |  5.4 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  676 | 13.8 /  4.9 |  6.8 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  688 | 13.6 /  4.6 |  7.1 | 0 |  89% | 1
30 R90S  -> 29 L45S  |  324 |  739 |  6.7 /  2.6 |  5.3 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  767 |  3.6 /  1.2 |  0.0 | 2 |  92% | 1
24 L90C  -> 23 X     |  280 |  789 |  1.5 /  0.3 |  0.0 | 1 |  88% | 0
23 X     -> 22 R90C  |  452 |  803 |  0.5 /  0.1 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  735 |  9.6 /  3.3 |  6.6 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  733 |  9.0 /  3.3 |  9.5 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  741 |  6.7 /  2.4 |  5.8 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  735 |  9.7 /  3.3 |  6.5 | 1 |  85% | 1
13 X     -> 12 L90S  |  388 |  721 |  6.6 /  1.9 |  4.3 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  624 | 41.4 / 14.6 |  2.4 | 3 |  70% | 1
11 L90C  -> 10 L90C  | 1072 |  754 | 24.7 /  5.7 |  4.9 | 5 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.32 | SOL |  +62 |  272 | 10 L90C (+16) | kose | 12/64/70/74
  2.48 | SAG |  -74 |  322 | 9 R90C (+0) | kose | 92/94/36/5
  3.09 | SAG |  -74 |  319 | 8 R90C (-8) | kose | 95/95/88/3
  4.16 | SOL |  +73 |  322 | 7 L90C (-18) | kose | 3/81/87/87
  5.22 | SOL |  +76 |  344 | 5 L90C (-20) | kose | 5/72/86/85
  5.82 | SOL |  +50 |  252 | 4 L60S (-25) | kose | 8/66/90/83
  6.56 | SAG |  -55 |  264 | 3 R60S (-22) | kose | 91/67/62/2
  7.20 | SAG | -101 |  455 | 2 R90S (-20) | kose | 91/90/49/21
  7.93 | SOL |  +63 |  263 | 1 L90S (-48) | kose | 0/6/85/86
  9.02 | SOL | +131 |  542 | 34 L90S (-42) | kose | 20/82/66/84
  9.97 | SAG |  -97 |  440 | 32 R90S (-16) | kose | 91/80/81/12
 10.75 | SOL |  +89 |  397 | 31 L90S (-28) | kose | 17/76/83/85
 11.42 | SAG |  -98 |  423 | 30 R90S (-115) | kose | 93/66/88/14
 12.24 | SOL |  +35 |  171 | 29 L45S (-20) | kose | 15/56/85/90
 12.81 | SOL |  +87 |  385 | 28 L90S (-37) | kose | 3/80/87/82
 13.42 | SOL |   -0 |    5 | 28 L90S (+230) | kose | 5/52/56/22
 13.93 | SOL |  +75 |  351 | 26 L90C (-6) | kose | 4/61/92/91
 14.58 | SOL |  +74 |  326 | 25 L90C (-2) | kose | 0/26/87/87
 15.19 | SOL |  +66 |  275 | 24 L90C (-15) | kose | 17/93/97/87
 16.32 | SAG |  -76 |  345 | 22 R90C (+3) | kose | 91/81/92/1
 16.87 | SOL |  +69 |  298 | 21 L90C (-37) | kose | 4/78/86/87
 17.39 | SOL |  +73 |  329 | 20 L90C (-22) | kose | 4/62/87/88
 18.36 | SOL |  +85 |  414 | 19 L90S (-36) | kose | 0/0/78/85
 19.14 | SAG |  -91 |  427 | 18 R90S (-42) | kose | 84/49/75/0
 19.71 | SOL |   +3 |   26 | 17 X (-79) | kavsakta | 11/0/89/86
 20.25 | SOL |  +93 |  412 | 16 L90S (-24) | kose | 2/49/83/85
 20.92 | SOL |  +87 |  412 | 15 L90S (-50) | kose | 0/64/77/63
 21.59 | SOL |  +89 |  400 | 14 L90S (-44) | kose | 9/64/85/86
 22.21 | SAG |   -0 |    5 | 13 X (-127) | kavsakta | 73/82/36/7
 22.85 | SOL |  +94 |  427 | 12 L90S (-36) | kose | 0/39/91/84
 23.64 | SAG |  -23 |  174 | - | duzeltme | 91/94/95/14
 24.03 | SOL |  +65 |  317 | 11 L90C (-56) | kose | 5/88/87/86
 24.57 | SOL |  +35 |  198 | 11 L90C (+120) | kose | 6/94/93/88
 25.96 | SOL | +104 |  547 | 10 L90C (-31) | kose | 17/69/73/81
 26.70 | SAG |  -28 |  178 | 10 L90C (+329) | ters_kipirti | 89/79/88/18
 27.39 | SAG |  -62 |  304 | 9 R90C (+24) | kose | 58/87/36/11

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.32 | Sol | 12 | 64 | Yay | S viraj sonu |
| 2 | 2.48 | Sağ | 5 | 36 | Keskin | S viraj 2 |
| 3 | 3.09 | Sağ | 3 | 88 | Yay | S viraj 1 |
| 4 | 4.16 | Sol | 3 | 81 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.22 | Sol | 5 | 72 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.82 | Sol | 8 | 66 | Yay | çapraz sonu |
| 7 | 6.56 | Sağ | 2 | 62 | Yay | çapraz başlangıcı |
| 8 | 7.20 | Sağ | 21 | 49 | Keskin | iç basamak |
| 9 | 7.93 | Sol | 0 | 6 | Keskin | üst kenar sonu köşesi |
| 10 | 9.02 | Sol | 20 | 82 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.97 | Sağ | 12 | 81 | Yay | zikzak 3. köşe |
| 12 | 10.75 | Sol | 17 | 76 | Yay | zikzak 2. köşe |
| 13 | 11.42 | Sağ | 14 | 88 | Yay | zikzak 1. köşe |
| 14 | 12.24 | Sol | 15 | 56 | Yay | zikzak girişi |
| 15 | 12.81 | Sol | 3 | 80 | Yay | sol kenar köşesi |
| 16 | 13.42 | Sol | 5 | 52 | Yay | sol kenar köşesi |
| 17 | 13.93 | Sol | 4 | 61 | Yay | yuvarlak kare 3. köşe |
| 18 | 14.58 | Sol | 0 | 26 | Keskin | yuvarlak kare 2. köşe |
| 19 | 15.19 | Sol | 17 | 93 | Yay | yuvarlak kare 1. köşe |
| 20 | 16.32 | Sağ | 1 | 92 | Yay | yuvarlak kare girişi |
| 21 | 16.87 | Sol | 4 | 78 | Yay | sol alt yuvarlak köşe 2 |
| 22 | 17.39 | Sol | 4 | 62 | Yay | sol alt yuvarlak köşe |
| 23 | 18.36 | Sol | 0 | 0 | Keskin | alt basamak |
| 24 | 19.14 | Sağ | 0 | 75 | Yay | kare çıkışı |
| 25 | 19.71 | Sol | 11 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 26 | 20.25 | Sol | 2 | 49 | Keskin | sağ kare 3. köşe |
| 27 | 20.92 | Sol | 0 | 64 | Yay | sağ kare 2. köşe |
| 28 | 21.59 | Sol | 9 | 64 | Yay | sağ kare 1. köşe |
| 29 | 22.21 | Sağ | 7 | 36 | Keskin | sağ kare kavşağı (1. geçiş) |
| 30 | 22.85 | Sol | 0 | 39 | Keskin | sağ kare girişi |
| 31 | 23.64 | Sağ | 14 | 95 | Yay | sağ kare girişi ile sağ alt yuvarlak köşe arası |
| 32 | 24.03 | Sol | 5 | 88 | Yay | sağ alt yuvarlak köşe |
| 33 | 24.57 | Sol | 6 | 94 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.12 | Sağ | 59 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.07 | 0.12 | Sol | 63 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.23 | 1.25 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.25 | 1.28 | Sağ | 65 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.31 | 1.32 | Sol | 12 | altı | S viraj sonu | 1.32 sn dönüş başladı (okuma 12), 62° / 272 ms |
| 1.32 | 1.38 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.35 | 1.37 | Sol | 20 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.41 | 1.41 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.51 | 1.52 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.55 | 1.55 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.61 | 1.62 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.74 | 1.84 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.41 | 2.43 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.50 | 2.51 | Sağ | 36 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.51 | 2.54 | Sol | 60 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.72 | 2.72 | Sağ | 42 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.75 | 2.76 | Sağ | 19 | altı | S viraj 1 | Yeni dönüş yok |
| 3.03 | 3.06 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.11 | 3.12 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.33 | 3.33 | Sağ | 41 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.36 | 3.37 | Sağ | 15 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.16 | 4.16 | Sol | 44 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.18 | 4.18 | Sol | 44 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.41 | 4.42 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.44 | 4.45 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.16 | 5.18 | Sol | 65 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.21 | 5.21 | Sol | 60 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.25 | 5.25 | Sol | 56 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.48 | 5.48 | Sol | 43 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.51 | 5.51 | Sol | 32 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.81 | 5.82 | Sol | 8 | altı | çapraz sonu | 5.82 sn dönüş başladı (okuma 8), 50° / 252 ms, keskin köşe |
| 5.84 | 5.85 | Sol | 13 | altı | çapraz sonu | Yeni dönüş yok |
| 5.97 | 5.98 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.02 | 6.03 | Sol | 27 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.55 | 6.55 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.58 | 6.59 | Sağ | 15 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.73 | 6.75 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.78 | 6.78 | Sağ | 51 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.20 | 7.20 | Sağ | 21 | altı | iç basamak | 7.20 sn dönüş başladı (okuma 21), 101° / 455 ms, keskin köşe |
| 7.23 | 7.23 | Sağ | 33 | altı | iç basamak | Yeni dönüş yok |
| 7.60 | 7.60 | Sağ | 25 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.84 | 7.88 | Sol | 56 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.92 | 7.92 | Sol | 25 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.95 | 7.97 | Sol | 17 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.09 | 8.11 | Sol | 8 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.15 | 8.15 | Sol | 19 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.95 | 8.98 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.01 | 9.02 | Sol | 20 | altı | sol üst köşe (bitişten önce) | 9.02 sn dönüş başladı (okuma 20), 131° / 542 ms, keskin köşe |
| 9.04 | 9.04 | Sol | 32 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.49 | 9.49 | Sol | 54 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.53 | 9.53 | Sol | 55 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.89 | 9.93 | Sağ | 54 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.97 | 9.97 | Sağ | 12 | altı | zikzak 3. köşe | 9.97 sn dönüş başladı (okuma 12), 97° / 440 ms, keskin köşe |
| 9.99 | 9.99 | Sağ | 42 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.34 | 10.34 | Sağ | 48 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.37 | 10.37 | Sağ | 58 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.75 | 10.75 | Sol | 17 | altı | zikzak 2. köşe | 10.75 sn dönüş başladı (okuma 17), 89° / 397 ms, keskin köşe |
| 10.77 | 10.77 | Sol | 40 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.11 | 11.11 | Sol | 73 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.34 | 11.37 | Sağ | 63 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.41 | 11.42 | Sağ | 14 | altı | zikzak 1. köşe | 11.42 sn dönüş başladı (okuma 14), 98° / 423 ms, keskin köşe |
| 11.44 | 11.45 | Sağ | 15 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.77 | 11.77 | Sağ | 37 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.80 | 11.80 | Sağ | 50 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.92 | 11.94 | Sol | 66 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.10 | 12.14 | Sağ | 32 | altı | zikzak girişi | Yeni dönüş yok |
| 12.11 | 12.18 | Sol | 45 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.23 | 12.24 | Sol | 15 | altı | zikzak girişi | 12.24 sn dönüş başladı (okuma 15), 35° / 171 ms, keskin köşe |
| 12.37 | 12.37 | Sol | 48 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.76 | 12.78 | Sol | 63 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.83 | 12.83 | Sol | 65 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.13 | 13.13 | Sol | 59 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.15 | 13.15 | Sol | 42 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.41 | 13.41 | Sol | 58 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.42 | 13.42 | Sağ | 22 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.43 | 13.43 | Sağ | 39 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.43 | 13.43 | Sol | 8 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.95 | 13.95 | Sol | 46 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.19 | 14.20 | Sol | 26 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.22 | 14.22 | Sol | 30 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.50 | 14.51 | Sol | 66 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.57 | 14.57 | Sol | 47 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.60 | 14.60 | Sol | 48 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.62 | 14.62 | Sağ | 61 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.65 | 14.66 | Sol | 68 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.76 | 14.78 | Sol | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.83 | 14.84 | Sol | 27 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.86 | 14.86 | Sol | 54 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.14 | 15.14 | Sol | 73 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.18 | 15.19 | Sol | 17 | altı | yuvarlak kare 1. köşe | 15.19 sn dönüş başladı (okuma 17), 66° / 275 ms |
| 15.22 | 15.23 | Sol | 36 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.25 | 15.26 | Sağ | 62 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.38 | 15.39 | Sol | 30 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.42 | 15.43 | Sol | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.85 | 15.85 | Sağ | 47 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 15.85 | 15.85 | Sol | 56 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 15.87 | 15.87 | Sağ | 21 | altı | yuvarlak kare 1. köşe sonrası | Kavşak |
| 15.87 | 15.88 | Sol | 12 | altı | yuvarlak kare 1. köşe sonrası | Kavşak |
| 16.24 | 16.27 | Sağ | 51 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.32 | 16.32 | Sağ | 31 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 16.34 | 16.35 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.57 | 16.58 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.61 | 16.62 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.80 | 16.82 | Sol | 51 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.89 | 16.90 | Sol | 30 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.09 | 17.10 | Sol | 19 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.13 | 17.14 | Sol | 26 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.38 | 17.38 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.41 | 17.42 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.63 | 17.64 | Sol | 22 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.68 | 17.69 | Sol | 20 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.35 | 18.35 | Sol | 24 | altı | alt basamak | Yeni dönüş yok |
| 18.37 | 18.38 | Sol | 11 | altı | alt basamak | Yeni dönüş yok |
| 18.70 | 18.70 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.73 | 18.73 | Sol | 46 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.11 | 19.13 | Sol | 65 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.13 | 19.13 | Sağ | 40 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.15 | 19.16 | Sağ | 19 | altı | kare çıkışı | Yeni dönüş yok |
| 19.50 | 19.50 | Sağ | 25 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.70 | 19.71 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) | 19.71 sn dönüş başladı (okuma 11), 3° / 26 ms |
| 19.73 | 19.74 | Sağ | 13 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.73 | 19.74 | Sol | 19 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.76 | 19.76 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.81 | 19.85 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.25 | 20.25 | Sol | 61 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 20.26 | 20.27 | Sol | 12 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 20.61 | 20.61 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.63 | 20.63 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.88 | 20.93 | Sağ | 63 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 20.94 | 20.94 | Sol | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.27 | 21.28 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.30 | 21.30 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.58 | 21.59 | Sol | 9 | altı | sağ kare 1. köşe | 21.59 sn dönüş başladı (okuma 9), 89° / 400 ms, keskin köşe |
| 21.61 | 21.61 | Sol | 58 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 21.92 | 21.92 | Sol | 44 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.94 | 21.95 | Sol | 13 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.20 | 22.20 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.21 | 22.22 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.24 | 22.24 | Sağ | 43 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.24 | 22.24 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.27 | 22.30 | Sol | 55 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.86 | 22.86 | Sol | 32 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.20 | 23.20 | Sol | 74 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.23 | 23.23 | Sol | 26 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.60 | 23.64 | Sağ | 14 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | 23.64 sn dönüş başladı (okuma 14), 23° / 174 ms |
| 23.72 | 23.74 | Sağ | 8 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.02 | 24.02 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.05 | 24.07 | Sol | 9 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.25 | 24.27 | Sol | 24 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.30 | 24.32 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.55 | 24.57 | Sol | 28 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.60 | 24.67 | Sol | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.71 | 24.72 | Sol | 27 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.89 | 25.90 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 25.92 | 25.95 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 25.95 | 25.96 | Sol | 17 | altı | S viraj sonu | 25.96 sn dönüş başladı (okuma 17), 104° / 547 ms |
| 25.98 | 25.98 | Sağ | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.99 | 26.04 | Sol | 20 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.00 | 26.01 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.42 | 26.46 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.50 | 26.53 | Sol | 59 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 26.66 | 26.70 | Sağ | 18 | altı | S viraj sonu | 26.70 sn dönüş başladı (okuma 18), 28° / 178 ms |
| 26.79 | 26.81 | Sağ | 14 | altı | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 26.92 | 27.03 | Sol | 60 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 27.29 | 27.32 | Sağ | 60 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 27.37 | 27.41 | Sol | 58 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 27.39 | 27.39 | Sağ | 11 | altı | S viraj 2 | 27.39 sn dönüş başladı (okuma 11), 62° / 304 ms |
| 27.42 | 27.44 | Sağ | 29 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 27.52 | 27.52 | Sağ | 73 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 27.59 | 27.60 | Sağ | 32 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 27.64 | 27.66 | Sağ | 28 | altı | S viraj 1 | Yeni dönüş yok |
| 27.70 | 27.75 | Sol | 10 | altı | S viraj 1 | Kavşak |
| 27.70 | 27.76 | Sağ | 9 | altı | S viraj 1 | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.5, 8 R90C 3.1, 7 L90C 4.2, 6 GAP 4.7, 5 L90C 5.3, 4 L60S 5.9, 3 R60S 6.6, 2 R90S 7.3, 1 L90S 8.0, 34 L90S 9.1, 33 L45S 9.5, 32 R90S 10.1, 31 L90S 10.8, 30 R90S 11.5, 29 L45S 12.3, 28 L90S 12.9, 27 X 13.7, 26 L90C 13.9, 25 L90C 14.6, 24 L90C 15.2, 23 X 16.0, 22 R90C 16.3, 21 L90C 16.9, 20 L90C 17.4, 19 L90S 18.4, 18 R90S 19.2, 17 X 19.9, 16 L90S 20.3, 15 L90S 21.0, 14 L90S 21.7, 13 X 22.4, 12 L90S 22.9, 11 L90C 24.2

Gorseller:
- docs/analiz/kuzeyking_hiz_seri_01/2026-11-27-kuzeyking-hiz-seri-01_kart.png
- docs/analiz/kuzeyking_hiz_seri_01/2026-11-27-kuzeyking-hiz-seri-01_donusler.png
- docs/analiz/kuzeyking_hiz_seri_01/2026-11-27-kuzeyking-hiz-seri-01_genel.png
- docs/analiz/kuzeyking_hiz_seri_01/2026-11-27-kuzeyking-hiz-seri-01_yon.png
- docs/analiz/kuzeyking_hiz_seri_01/2026-11-27-kuzeyking-hiz-seri-01_olay1.png
