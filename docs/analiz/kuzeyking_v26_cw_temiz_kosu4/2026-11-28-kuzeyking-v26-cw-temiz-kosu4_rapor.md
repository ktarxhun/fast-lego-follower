# Kosu analizi: 2026-11-28-kuzeyking-v26-cw-temiz-kosu4

Kaynak: YOGUN bellek kaydi (2570 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 28.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -3 derece (duzeltildi).
TUR SURESI: 25.92 sn.
Son durum: DUR. Donus 37 (kose 34, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.3 sn. Ani teker komut degisimi 144 (5.1/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (9.67 - 10.27 sn)
Yer: rota 5257 mm: onceki eleman 22 L90C (29 mm geride), sonraki 23 X (423 mm ileride)
- 300 mm robot yolunda rota 560 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -59 ms robotun SOLUNDA 14 mm, -49 ms robotun SOLUNDA 14 mm, -37 ms robotun SOLUNDA 15 mm, -25 ms robotun SOLUNDA 14 mm, -13 ms robotun SOLUNDA 12 mm
```
    -114 ms T        D/C/E/F  95  12  92  86  komut  789/1000  yon   -556 rota   -557 hata   +1  rota  5192 mm
    -103 ms T        D/C/E/F  93   9  92  86  komut  767/1000  yon   -555 rota   -554 hata   -1  rota  5197 mm
     -91 ms T        D/C/E/F  95   6  92  85  komut  749/1000  yon   -554 rota   -553 hata   -1  rota  5200 mm
     -80 ms T        D/C/E/F  93   3  93  86  komut  732/1000  yon   -553 rota   -551 hata   -2  rota  5205 mm
     -69 ms T        D/C/E/F  95   0  92  85  komut  723/1000  yon   -552 rota   -548 hata   -4  rota  5213 mm
     -59 ms T        D/C/E/F  94   0  91  86  komut  725/1000  yon   -551 rota   -546 hata   -5  rota  5218 mm
     -49 ms T        D/C/E/F  95   0  90  85  komut  724/1000  yon   -550 rota   -544 hata   -6  rota  5226 mm
     -37 ms T        D/C/E/F  94   0  89  87  komut  732/1000  yon   -549 rota   -542 hata   -7  rota  5233 mm
     -25 ms T        D/C/E/F  93   1  88  85  komut  751/1000  yon   -548 rota   -541 hata   -7  rota  5241 mm
     -13 ms T        D/C/E/F  92   3  86  84  komut  769/1000  yon   -547 rota   -541 hata   -6  rota  5251 mm
      +0 ms T        D/C/E/F  94   9  84  85  komut  826/1000  yon   -546 rota   -541 hata   -5  rota  5257 mm
     +10 ms T        D/C/E/F  55  27  83  83  komut  865/1000  yon   -545 rota   -541 hata   -4  rota  5265 mm
     +22 ms SOL_BAS  D/C/E/F  11  37  81  81  komut -1000/1000  yon   -544 rota   -541 hata   -3  rota  5275 mm
     +27 ms SOL_BIT  D/C/E/F  11  37  55  31  komut 1000/1000  yon   -543 rota   -541 hata   -3  rota  5279 mm
     +39 ms K        D/C/E/F  33   2   7   0  komut 1000/1000  yon   -542 rota   -540 hata   -2  rota  5285 mm
     +50 ms T        D/C/E/F  77  21   2  33  komut 1000/ 651  yon   -541 rota   -540 hata   -1  rota  5292 mm
     +60 ms T        D/C/E/F  92  65  42  77  komut 1000/ 741  yon   -540 rota   -541 hata   +0  rota  5302 mm
     +71 ms T        D/C/E/F  94  62  66  85  komut 1000/ 962  yon   -540 rota   -540 hata   +1  rota  5309 mm
     +82 ms T        D/C/E/F  93  54  54  84  komut 1000/ 949  yon   -539 rota   -541 hata   +1  rota  5318 mm
     +94 ms T        D/C/E/F  86  50  28  79  komut 1000/ 802  yon   -539 rota   -541 hata   +2  rota  5325 mm
    +105 ms T        D/C/E/F  92  52  22  85  komut 1000/ 829  yon   -538 rota   -541 hata   +2  rota  5333 mm
    +115 ms T        D/C/E/F  91  61  18  86  komut 1000/ 771  yon   -538 rota   -541 hata   +2  rota  5340 mm
    +126 ms T        D/C/E/F  90  79  13  89  komut 1000/ 665  yon   -538 rota   -541 hata   +2  rota  5349 mm
    +137 ms T        D/C/E/F  94  81   9  86  komut 1000/ 672  yon   -538 rota   -541 hata   +2  rota  5356 mm
    +150 ms T        D/C/E/F  87  83   5  86  komut 1000/ 647  yon   -538 rota   -541 hata   +2  rota  5363 mm
    +160 ms T        D/C/E/F  90  84   1  90  komut 1000/ 636  yon   -538 rota   -541 hata   +2  rota  5372 mm
    +171 ms T        D/C/E/F  94  87   0  89  komut 1000/ 640  yon   -538 rota   -541 hata   +2  rota  5381 mm
    +183 ms T        D/C/E/F  93  88   0  91  komut 1000/ 653  yon   -539 rota   -541 hata   +2  rota  5388 mm
    +195 ms T        D/C/E/F  92  88   0  89  komut 1000/ 670  yon   -539 rota   -541 hata   +1  rota  5394 mm
    +206 ms T        D/C/E/F  93  89   0  88  komut 1000/ 686  yon   -540 rota   -541 hata   +1  rota  5404 mm
    +218 ms T        D/C/E/F  93  91   6  86  komut 1000/ 725  yon   -540 rota   -541 hata   +0  rota  5459 mm
    +228 ms T        D/C/E/F  95  91  10  88  komut 1000/ 749  yon   -541 rota   -541 hata   -0  rota  5598 mm
    +238 ms T        D/C/E/F  92  91  19  86  komut 1000/ 800  yon   -542 rota   -541 hata   -1  rota  5689 mm
    +248 ms T        D/C/E/F  91  93  27  87  komut 1000/ 831  yon   -542 rota   -541 hata   -2  rota  5697 mm
    +260 ms T        D/C/E/F  89  90  36  84  komut 1000/ 902  yon   -543 rota   -541 hata   -3  rota  5705 mm
    +271 ms T        D/C/E/F  92  90  50  88  komut 1000/ 971  yon   -544 rota   -541 hata   -3  rota  5713 mm
    +281 ms T        D/C/E/F  89  89  66  87  komut  944/1000  yon   -545 rota   -541 hata   -4  rota  5719 mm
    +294 ms T        D/C/E/F  92  90  79  87  komut  937/1000  yon   -546 rota   -541 hata   -5  rota  5727 mm
    +304 ms T        D/C/E/F  91  81  89  86  komut  897/1000  yon   -546 rota   -541 hata   -6  rota  5734 mm
    +314 ms T        D/C/E/F  95  74  90  83  komut  911/1000  yon   -546 rota   -541 hata   -6  rota  5741 mm
    +325 ms T        D/C/E/F  95  70  91  84  komut  906/1000  yon   -546 rota   -541 hata   -6  rota  5749 mm
    +336 ms T        D/C/E/F  95  68  90  82  komut  917/1000  yon   -546 rota   -541 hata   -6  rota  5758 mm
    +347 ms T        D/C/E/F  94  68  91  85  komut  930/1000  yon   -546 rota   -541 hata   -6  rota  5765 mm
    +358 ms T        D/C/E/F  95  69  90  86  komut  956/1000  yon   -546 rota   -541 hata   -5  rota  5772 mm
    +370 ms T        D/C/E/F  92  72  90  87  komut  975/1000  yon   -546 rota   -541 hata   -5  rota  5780 mm
    +381 ms T        D/C/E/F  95  76  89  86  komut 1000/ 995  yon   -545 rota   -541 hata   -5  rota  5789 mm
    +391 ms T        D/C/E/F  94  77  89  86  komut 1000/ 983  yon   -545 rota   -541 hata   -4  rota  5795 mm
    +402 ms T        D/C/E/F  93  83  87  86  komut 1000/ 923  yon   -544 rota   -541 hata   -4  rota  5806 mm
    +413 ms T        D/C/E/F  93  84  87  87  komut 1000/ 946  yon   -544 rota   -540 hata   -4  rota  5814 mm
    +426 ms T        D/C/E/F  92  83  83  86  komut 1000/ 975  yon   -544 rota   -540 hata   -4  rota  5826 mm
    +437 ms T        D/C/E/F  92  82  78  88  komut 1000/ 974  yon   -544 rota   -540 hata   -4  rota  5834 mm
    +447 ms T        D/C/E/F  92  81  75  89  komut 1000/ 943  yon   -543 rota   -539 hata   -4  rota  5842 mm
    +458 ms T        D/C/E/F  94  81  73  88  komut 1000/ 960  yon   -543 rota   -539 hata   -4  rota  5849 mm
    +470 ms T        D/C/E/F  92  80  73  88  komut 1000/ 964  yon   -543 rota   -539 hata   -4  rota  5857 mm
    +480 ms T        D/C/E/F  93  79  72  87  komut 1000/ 963  yon   -543 rota   -540 hata   -3  rota  5869 mm
    +492 ms T        D/C/E/F  91  78  72  87  komut 1000/ 974  yon   -543 rota   -541 hata   -2  rota  5876 mm
    +504 ms T        D/C/E/F  93  78  67  87  komut 1000/ 940  yon   -543 rota   -541 hata   -2  rota  5883 mm
    +515 ms T        D/C/E/F  92  79  38  59  komut 1000/ 710  yon   -543 rota   -542 hata   -1  rota  5895 mm
    +527 ms T        D/C/E/F  92  81  17  58  komut 1000/ 598  yon   -543 rota   -542 hata   -1  rota  5902 mm
    +539 ms T        D/C/E/F  88  81   0  69  komut 1000/ 572  yon   -543 rota   -542 hata   -1  rota  5909 mm
    +550 ms T        D/C/E/F  89  82   0  87  komut 1000/ 621  yon   -543 rota   -542 hata   -1  rota  5920 mm
    +562 ms T        D/C/E/F  93  82  13  88  komut 1000/ 736  yon   -543 rota   -541 hata   -2  rota  5927 mm
    +572 ms T        D/C/E/F  90  81  43  81  komut 1000/ 903  yon   -543 rota   -541 hata   -2  rota  5935 mm
    +582 ms T        D/C/E/F  92  83  77  37  komut 1000/ 975  yon   -544 rota   -541 hata   -2  rota  5942 mm
    +586 ms SAG_BAS  D/C/E/F  92  83  83   2  komut 1000/-1000  yon   -544 rota   -541 hata   -2  rota  5946 mm
    +597 ms SAG      D/C/E/F  90  83  81   4  komut 1000/-1000  yon   -544 rota   -542 hata   -2  rota  5953 mm
    +607 ms SAG      D/C/E/F  90  84  83  48  komut 1000/-1000  yon   -544 rota   -543 hata   -2  rota  5960 mm
    +619 ms SAG      D/C/E/F  94  86  83  82  komut 1000/-1000  yon   -545 rota   -544 hata   -1  rota  5966 mm
    +629 ms SAG      D/C/E/F  91  87  84  88  komut 1000/   0  yon   -546 rota   -545 hata   -1  rota  5971 mm
    +639 ms SAG      D/C/E/F  94  89  87  93  komut 1000/   0  yon   -547 rota   -547 hata   -1  rota  5974 mm
    +659 ms SAG      D/C/E/F  70  94  87  95  komut 1000/   0  yon   -548 rota   -547 hata   -1  rota  5975 mm
```

## Kavsaklar
- eleman 13 X, 3.3 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 5.8 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 9.9 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 27 X, 12.3 sn: K algisi yok, donus [('SOL', 0)], yon degisimi -3 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  751 | 12.5 /  3.4 |  2.8 | 1 |  95% | 1
12 R90S  -> 13 X     |  388 |  741 |  1.1 /  0.3 |  0.0 | 2 |  94% | 1
13 X     -> 14 R90S  |  288 |  762 |  2.8 /  0.9 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  719 |  5.7 /  1.8 |  0.0 | 2 |  91% | 0
18 L90S  -> 19 R90S  |  340 |  671 |  5.8 /  1.9 |  9.5 | 2 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  721 |  5.5 /  1.9 |  2.8 | 0 | 100% | 0
22 L90C  -> 23 X     |  452 |  713 |  3.0 /  1.0 |  0.0 | 0 | 100% | 0
23 X     -> 24 R90C  |  280 |  766 |  3.5 /  1.3 |  0.0 | 1 | 100% | 0
27 X     -> 28 R90S  |  344 |  776 |  0.8 /  0.2 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  743 |  5.7 /  1.8 |  0.0 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  646 |  3.4 /  0.9 |  6.8 | 2 |  64% | 1
31 R90S  -> 32 L90S  |  316 |  718 |  1.2 /  0.4 |  0.0 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  711 |  7.6 /  2.8 |  5.0 | 1 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  739 |  8.6 /  2.2 |  2.1 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  668 |  3.8 /  0.8 |  6.8 | 1 |  68% | 1
 3 L60S  ->  4 R60S  |  396 |  716 |  4.8 /  1.5 |  8.0 | 0 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  767 |  2.0 /  0.7 |  0.0 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  768 |  0.7 /  0.2 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  603 | 41.6 / 12.1 |  2.6 | 4 |  69% | 2

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.13 | SAG |  -56 |  255 | 11 R90C (-7) | kose | 90/85/78/23
  1.65 | SAG |  -30 |  194 | 11 R90C (+132) | kose | 96/92/85/26
  2.42 | SAG |  -86 |  385 | 12 R90S (-104) | kose | 92/80/23/3
  3.21 | SAG |   +0 |    8 | 13 X (-127) | kavsakta | 70/78/82/25
  3.69 | SAG |  -88 |  382 | 14 R90S (-51) | kose | 91/91/64/2
  4.36 | SAG |  -86 |  378 | 15 R90S (-49) | kose | 92/83/29/5
  5.04 | SAG |  -78 |  335 | 16 R90S (-75) | kose | 91/78/6/5
  6.07 | SOL |  +80 |  352 | 18 L90S (-46) | kose | 30/88/74/88
  6.85 | SAG |  -82 |  363 | 19 R90S (-42) | kose | 90/83/31/11
  7.87 | SAG |  -64 |  281 | 20 R90C (-10) | kose | 95/86/82/1
  8.41 | SAG |  -77 |  346 | 21 R90C (-47) | kose | 90/86/83/18
  9.10 | SOL |  +56 |  231 | 22 L90C (-13) | kose | 18/21/90/84
  9.69 | SOL |   +0 |    5 | 22 L90C (+223) | kose | 11/37/81/81
 10.25 | SAG |  -66 |  278 | 24 R90C (-14) | kose | 92/83/83/2
 10.88 | SAG |  -83 |  375 | 25 R90C (-54) | kose | 89/91/90/26
 11.67 | SAG |  -68 |  295 | 26 R90C (-7) | kose | 89/82/49/33
 12.36 | SOL |   -0 |    8 | 27 X (-45) | kavsakta | 23/88/82/80
 12.83 | SAG |  -84 |  376 | 28 R90S (-36) | kose | 93/94/18/0
 13.59 | SAG |  -42 |  219 | 29 R45S (+8) | kose | 90/81/70/30
 14.29 | SOL | +101 |  405 | 30 L90S (-58) | kose | 0/88/82/85
 14.99 | SAG |  -91 |  417 | 31 R90S (-147) | kose | 95/74/75/1
 15.79 | SOL |  +81 |  338 | 32 L90S (-41) | kose | 0/83/85/87
 16.58 | SAG | -128 |  497 | 33 R45S (-47) | kose | 90/85/80/3
 17.89 | SAG |  -91 |  408 | 1 R90S (-47) | kose | 93/74/54/0
 18.59 | SOL |  +92 |  413 | 2 L90S (-138) | kose | 0/82/81/91
 19.41 | SOL |  +47 |  222 | 3 L60S (-30) | kose | 20/41/83/87
 20.13 | SAG |  -44 |  208 | 4 R60S (-22) | kose | 90/94/42/15
 20.67 | SAG | -107 |  432 | 5 R90C (-3) | kose | 89/88/80/7
 21.98 | SAG |  -69 |  309 | 7 R90C (+27) | kose | 92/93/92/21
 23.14 | SOL |  +68 |  281 | 8 L90C (-15) | kose | 32/15/87/85
 23.79 | SOL |  +72 |  290 | 9 L90C (-29) | kose | 2/18/84/87
 24.89 | SAG |  -58 |  268 | 10 R90C (-11) | kose | 86/76/79/20
 25.57 | SAG |  -26 |  185 | 10 R90C (+280) | kose | 94/83/88/27
 26.04 | SOL |  +24 |  154 | - | duzeltme | 31/83/87/88
 26.87 | SAG |  -57 |  251 | 11 R90C (+3) | kose | 91/95/87/20
 27.46 | SAG |  -26 |  181 | 11 R90C (+148) | kose | 94/89/92/17
 27.83 | SAG |   +0 |    5 | 11 R90C (+296) | kose | 35/8/42/26

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.13 | Sağ | 23 | 78 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.65 | Sağ | 26 | 85 | Yay | sağ alt yuvarlak köşe |
| 3 | 2.42 | Sağ | 3 | 23 | Keskin | sağ kare girişi |
| 4 | 3.21 | Sağ | 25 | 82 | Yay | sağ kare kavşağı (1. geçiş) |
| 5 | 3.69 | Sağ | 2 | 64 | Yay | sağ kare 1. köşe |
| 6 | 4.36 | Sağ | 5 | 29 | Keskin | sağ kare 2. köşe |
| 7 | 5.04 | Sağ | 5 | 6 | Keskin | sağ kare 3. köşe |
| 8 | 6.07 | Sol | 30 | 88 | Yay | kare çıkışı |
| 9 | 6.85 | Sağ | 11 | 31 | Keskin | alt basamak |
| 10 | 7.87 | Sağ | 1 | 82 | Yay | sol alt yuvarlak köşe |
| 11 | 8.41 | Sağ | 18 | 83 | Yay | sol alt yuvarlak köşe 2 |
| 12 | 9.10 | Sol | 18 | 21 | Keskin | yuvarlak kare girişi |
| 13 | 9.69 | Sol | 11 | 37 | Keskin | yuvarlak kare girişi |
| 14 | 10.25 | Sağ | 2 | 83 | Yay | yuvarlak kare 1. köşe |
| 15 | 10.88 | Sağ | 26 | 90 | Yay | yuvarlak kare 2. köşe |
| 16 | 11.67 | Sağ | 33 | 49 | Keskin | yuvarlak kare 3. köşe |
| 17 | 12.36 | Sol | 23 | 88 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 12.83 | Sağ | 0 | 18 | Keskin | sol kenar köşesi |
| 19 | 13.59 | Sağ | 30 | 70 | Yay | zikzak girişi |
| 20 | 14.29 | Sol | 0 | 88 | Yay | zikzak 1. köşe |
| 21 | 14.99 | Sağ | 1 | 75 | Yay | zikzak 2. köşe |
| 22 | 15.79 | Sol | 0 | 83 | Yay | zikzak 3. köşe |
| 23 | 16.58 | Sağ | 3 | 80 | Yay | zikzak çıkışı |
| 24 | 17.89 | Sağ | 0 | 54 | Yay | üst kenar sonu köşesi |
| 25 | 18.59 | Sol | 0 | 82 | Yay | iç basamak |
| 26 | 19.41 | Sol | 20 | 41 | Keskin | çapraz başlangıcı |
| 27 | 20.13 | Sağ | 15 | 42 | Keskin | çapraz sonu |
| 28 | 20.67 | Sağ | 7 | 80 | Yay | sağ üst yuvarlak köşe |
| 29 | 21.98 | Sağ | 21 | 92 | Yay | kesikli bölümün alt köşesi |
| 30 | 23.14 | Sol | 32 | 15 | Keskin | S viraj 1 |
| 31 | 23.79 | Sol | 2 | 18 | Keskin | S viraj 2 |
| 32 | 24.89 | Sağ | 20 | 79 | Yay | S viraj sonu |
| 33 | 25.57 | Sağ | 27 | 88 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.16 | Sağ | 35 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.16 | Sol | 37 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 1.06 | 1.10 | Sağ | 51 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.13 | 1.13 | Sağ | 23 | altı | sağ alt yuvarlak köşe | 1.13 sn dönüş başladı (okuma 23), 56° / 255 ms |
| 1.17 | 1.18 | Sağ | 37 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.29 | 1.31 | Sağ | 28 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.35 | 1.36 | Sağ | 30 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.63 | 1.65 | Sağ | 26 | altı | sağ alt yuvarlak köşe | 1.65 sn dönüş başladı (okuma 26), 30° / 194 ms |
| 1.69 | 1.74 | Sağ | 11 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.77 | 1.78 | Sağ | 31 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.36 | 2.37 | Sağ | 73 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.41 | 2.41 | Sağ | 54 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.44 | 2.44 | Sağ | 62 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.73 | 2.74 | Sağ | 14 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.76 | 2.76 | Sağ | 25 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.17 | 3.18 | Sağ | 52 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.21 | 3.23 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.21 | 3.23 | Sağ | 25 | altı | sağ kare kavşağı (1. geçiş) | 3.21 sn dönüş başladı (okuma 25), 0° / 8 ms |
| 3.68 | 3.68 | Sağ | 54 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.70 | 3.71 | Sağ | 8 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 4.00 | 4.00 | Sağ | 42 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.02 | 4.02 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.35 | 4.35 | Sağ | 58 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.38 | 4.38 | Sağ | 48 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.66 | 4.66 | Sağ | 33 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.69 | 4.69 | Sağ | 50 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.04 | 5.04 | Sağ | 48 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.06 | 5.06 | Sağ | 51 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.30 | 5.31 | Sağ | 21 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.33 | 5.33 | Sağ | 56 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.68 | 5.68 | Sol | 60 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.68 | 5.68 | Sağ | 30 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 5.70 | 5.70 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.70 | 5.72 | Sağ | 17 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.07 | 6.07 | Sol | 30 | altı | kare çıkışı | 6.07 sn dönüş başladı (okuma 30), 80° / 352 ms, keskin köşe |
| 6.09 | 6.09 | Sol | 28 | altı | kare çıkışı | Yeni dönüş yok |
| 6.36 | 6.36 | Sol | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.39 | 6.39 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.84 | 6.87 | Sağ | 11 | altı | alt basamak | 6.85 sn dönüş başladı (okuma 11), 82° / 363 ms, keskin köşe |
| 7.13 | 7.13 | Sağ | 33 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.17 | 7.17 | Sağ | 39 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.87 | 7.87 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.89 | 7.90 | Sağ | 32 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 8.07 | 8.09 | Sağ | 9 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.12 | 8.12 | Sağ | 65 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.40 | 8.41 | Sağ | 18 | altı | sol alt yuvarlak köşe 2 | 8.41 sn dönüş başladı (okuma 18), 77° / 346 ms |
| 8.43 | 8.44 | Sağ | 15 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.67 | 8.69 | Sağ | 13 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.72 | 8.72 | Sağ | 28 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.04 | 9.06 | Sol | 68 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.10 | 9.10 | Sol | 18 | altı | yuvarlak kare girişi | 9.10 sn dönüş başladı (okuma 18), 56° / 231 ms |
| 9.12 | 9.13 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.25 | 9.26 | Sol | 24 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.29 | 9.30 | Sol | 15 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.68 | 9.71 | Sol | 11 | altı | yuvarlak kare girişi | 9.69 sn dönüş başladı (okuma 11), 0° / 5 ms |
| 9.69 | 9.69 | Sağ | 31 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.72 | 9.72 | Sağ | 33 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.18 | 10.21 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.25 | 10.25 | Sağ | 37 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.27 | 10.27 | Sağ | 48 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.32 | 10.32 | Sol | 70 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.45 | 10.45 | Sağ | 59 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.48 | 10.49 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.87 | 10.88 | Sağ | 26 | altı | yuvarlak kare 2. köşe | 10.88 sn dönüş başladı (okuma 26), 83° / 375 ms |
| 10.91 | 10.91 | Sağ | 53 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.08 | 11.08 | Sol | 63 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.16 | 11.18 | Sağ | 20 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.67 | 11.67 | Sağ | 33 | altı | yuvarlak kare 3. köşe | 11.67 sn dönüş başladı (okuma 33), 68° / 295 ms |
| 11.69 | 11.70 | Sağ | 10 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.88 | 11.88 | Sağ | 70 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.91 | 11.93 | Sağ | 18 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.36 | 12.36 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) | 12.36 sn dönüş başladı (okuma 23), 0° / 8 ms |
| 12.37 | 12.37 | Sağ | 30 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.38 | 12.38 | Sol | 40 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.39 | 12.39 | Sağ | 25 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.83 | 12.83 | Sağ | 39 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.84 | 12.86 | Sağ | 14 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.13 | 13.14 | Sağ | 24 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.18 | 13.18 | Sağ | 46 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.52 | 13.54 | Sağ | 64 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.59 | 13.59 | Sağ | 30 | altı | zikzak girişi | 13.59 sn dönüş başladı (okuma 30), 42° / 219 ms, keskin köşe |
| 13.63 | 13.73 | Sağ | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.65 | 13.65 | Sol | 70 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.67 | 13.77 | Sol | 67 | üstü veya eşit | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.75 | 13.78 | Sağ | 21 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.93 | 13.94 | Sağ | 62 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.21 | 14.24 | Sol | 58 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.28 | 14.28 | Sol | 40 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.30 | 14.30 | Sol | 16 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.63 | 14.63 | Sol | 53 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.65 | 14.65 | Sol | 50 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.98 | 14.98 | Sağ | 50 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.00 | 15.00 | Sağ | 19 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 15.13 | 15.15 | Sol | 57 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.33 | 15.35 | Sağ | 8 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.70 | 15.72 | Sol | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.78 | 15.78 | Sol | 51 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.80 | 15.81 | Sol | 8 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.07 | 16.07 | Sol | 32 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.09 | 16.09 | Sol | 11 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.56 | 16.57 | Sağ | 37 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 16.60 | 16.61 | Sağ | 22 | altı | zikzak çıkışı | Yeni dönüş yok |
| 17.00 | 17.00 | Sağ | 46 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.04 | 17.05 | Sağ | 23 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.85 | 17.85 | Sağ | 73 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.88 | 17.88 | Sağ | 36 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.90 | 17.91 | Sağ | 13 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.23 | 18.23 | Sağ | 36 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.25 | 18.26 | Sağ | 9 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.58 | 18.58 | Sol | 44 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 18.60 | 18.61 | Sol | 12 | altı | iç basamak | Yeni dönüş yok |
| 18.94 | 18.94 | Sol | 32 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.96 | 18.98 | Sol | 9 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.38 | 19.39 | Sağ | 67 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.40 | 19.41 | Sol | 20 | altı | çapraz başlangıcı | 19.41 sn dönüş başladı (okuma 20), 47° / 222 ms, keskin köşe |
| 19.44 | 19.45 | Sol | 32 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 19.54 | 19.55 | Sol | 27 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.59 | 19.59 | Sol | 41 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.12 | 20.13 | Sağ | 15 | altı | çapraz sonu | 20.13 sn dönüş başladı (okuma 15), 44° / 208 ms, keskin köşe |
| 20.15 | 20.16 | Sağ | 14 | altı | çapraz sonu | Yeni dönüş yok |
| 20.26 | 20.27 | Sağ | 12 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.29 | 20.30 | Sağ | 18 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.56 | 20.58 | Sağ | 56 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.66 | 20.67 | Sağ | 35 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.69 | 20.70 | Sağ | 36 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 21.09 | 21.09 | Sol | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.12 | 21.12 | Sol | 69 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.30 | 21.30 | Sol | 50 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.32 | 21.32 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.46 | 21.47 | Sağ | 67 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.91 | 21.92 | Sağ | 68 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 21.98 | 21.98 | Sağ | 21 | altı | kesikli bölümün alt köşesi | 21.98 sn dönüş başladı (okuma 21), 69° / 309 ms |
| 22.02 | 22.02 | Sağ | 46 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.21 | 22.23 | Sağ | 8 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.25 | 22.25 | Sağ | 13 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 23.08 | 23.11 | Sol | 66 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.14 | 23.14 | Sol | 32 | altı | S viraj 1 | 23.14 sn dönüş başladı (okuma 32), 68° / 281 ms |
| 23.16 | 23.17 | Sol | 16 | altı | S viraj 1 | Yeni dönüş yok |
| 23.34 | 23.36 | Sol | 26 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 23.38 | 23.38 | Sol | 36 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 23.72 | 23.73 | Sol | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.78 | 23.78 | Sol | 45 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.81 | 23.81 | Sol | 37 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.86 | 23.86 | Sağ | 63 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 23.89 | 23.89 | Sol | 73 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 23.91 | 23.91 | Sol | 71 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.01 | 24.01 | Sol | 58 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.04 | 24.05 | Sol | 16 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 24.80 | 24.80 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 24.84 | 24.85 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 24.87 | 24.89 | Sağ | 20 | altı | S viraj sonu | 24.89 sn dönüş başladı (okuma 20), 58° / 268 ms |
| 24.91 | 24.98 | Sağ | 15 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.00 | 25.00 | Sağ | 73 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.03 | 25.04 | Sağ | 71 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.07 | 25.10 | Sağ | 14 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.07 | 25.10 | Sol | 72 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.13 | 25.14 | Sağ | 26 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.57 | 25.58 | Sağ | 11 | altı | S viraj sonu | 25.57 sn dönüş başladı (okuma 27), 26° / 185 ms |
| 25.68 | 25.70 | Sağ | 19 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 26.01 | 26.06 | Sol | 8 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 26.04 sn dönüş başladı (okuma 31), 24° / 154 ms |
| 26.12 | 26.13 | Sol | 22 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.80 | 26.82 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.86 | 26.87 | Sağ | 20 | altı | sağ alt yuvarlak köşe | 26.87 sn dönüş başladı (okuma 20), 57° / 251 ms |
| 26.90 | 26.91 | Sağ | 39 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 27.04 | 27.06 | Sağ | 12 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 27.09 | 27.09 | Sağ | 27 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 27.24 | 27.26 | Sağ | 67 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 27.25 | 27.26 | Sol | 63 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 27.43 | 27.46 | Sağ | 17 | altı | sağ alt yuvarlak köşe | 27.46 sn dönüş başladı (okuma 17), 26° / 181 ms |
| 27.50 | 27.52 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 27.58 | 27.59 | Sağ | 25 | altı | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 27.81 | 27.86 | Sağ | 10 | altı | sağ alt yuvarlak köşe | 27.83 sn dönüş başladı (okuma 26), 0° / 5 ms |
| 27.81 | 27.89 | Sol | 8 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.5, 13 X 3.4, 14 R90S 3.8, 15 R90S 4.5, 16 R90S 5.1, 17 X 5.9, 18 L90S 6.2, 19 R90S 6.9, 20 R90C 7.9, 21 R90C 8.5, 22 L90C 9.1, 23 X 9.9, 24 R90C 10.3, 25 R90C 11.0, 26 R90C 11.7, 27 X 12.4, 28 R90S 12.9, 29 R45S 13.5, 30 L90S 14.4, 31 R90S 15.1, 32 L90S 15.9, 33 R45S 16.7, 34 R90S 16.9, 1 R90S 18.0, 2 L90S 18.7, 3 L60S 19.5, 4 R60S 20.2, 5 R90C 20.7, 6 GAP 21.2, 7 R90C 22.0, 8 L90C 23.2, 9 L90C 23.8, 10 R90C 24.9

Gorseller:
- docs/analiz/kuzeyking_v26_cw_temiz_kosu4/2026-11-28-kuzeyking-v26-cw-temiz-kosu4_kart.png
- docs/analiz/kuzeyking_v26_cw_temiz_kosu4/2026-11-28-kuzeyking-v26-cw-temiz-kosu4_donusler.png
- docs/analiz/kuzeyking_v26_cw_temiz_kosu4/2026-11-28-kuzeyking-v26-cw-temiz-kosu4_genel.png
- docs/analiz/kuzeyking_v26_cw_temiz_kosu4/2026-11-28-kuzeyking-v26-cw-temiz-kosu4_yon.png
- docs/analiz/kuzeyking_v26_cw_temiz_kosu4/2026-11-28-kuzeyking-v26-cw-temiz-kosu4_olay1.png
