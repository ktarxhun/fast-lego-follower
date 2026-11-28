# Kosu analizi: 2026-11-26-pb-v26-k1-test1

Kaynak: seyrek KZK satirlari (364 satir; donus icleri yok). Yon: saat yonu tersi (CCW). Sure 27.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 27.35 sn.
Son durum: T. Donus 33 (kose 29, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 3, TERS 0), donuslerde toplam 11.0 sn. Ani teker komut degisimi 139 (5.1/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (17.75 - 18.49 sn)
Yer: rota 9035 mm: onceki eleman 24 L90C (215 mm geride), sonraki 23 X (65 mm ileride)
- 300 mm robot yolunda rota 568 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -254 ms robotun SOLUNDA 16 mm, -160 ms robotun SOLUNDA 21 mm, -155 ms robotun SOLUNDA 2 mm, -105 ms robotun SAGINDA 12 mm, -51 ms robotun SAGINDA 3 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -462 ms T        D/C/E/F  90  85  52  92  komut 1000/ 940  yon   +527 rota   +526 hata   +1  rota  8792 mm
    -409 ms T        D/C/E/F  95  26  92  90  komut  609/1000  yon   +524 rota   +526 hata   -1  rota  8792 mm
    -359 ms T        D/C/E/F  95   1  95  86  komut  645/1000  yon   +525 rota   +526 hata   -0  rota  8792 mm
    -307 ms T        D/C/E/F  94   1  96  87  komut  690/1000  yon   +528 rota   +535 hata   -7  rota  8813 mm
    -254 ms T        D/C/E/F  93  27  94  89  komut  844/1000  yon   +533 rota   +540 hata   -6  rota  8850 mm
    -202 ms T        D/C/E/F  93  79  83  88  komut 1000/ 834  yon   +537 rota   +539 hata   -2  rota  8885 mm
    -160 ms SOL_BAS  D/C/E/F  13  76  51  72  komut -1000/1000  yon   +539 rota   +541 hata   -2  rota  8917 mm
    -155 ms K_IPTAL  D/C/E/F  13  38  51  17  komut  960/ 960  yon   +539 rota   +541 hata   -2  rota  8921 mm
    -105 ms T        D/C/E/F  91  79  68  84  komut 1000/ 916  yon   +539 rota   +541 hata   -2  rota  8957 mm
     -51 ms T        D/C/E/F  96  81  78  88  komut  949/1000  yon   +538 rota   +540 hata   -2  rota  8995 mm
      +0 ms T        D/C/E/F  97  80  84  86  komut  968/ 991  yon   +537 rota   +540 hata   -3  rota  9035 mm
     +52 ms T        D/C/E/F  93  71  90  87  komut  901/1000  yon   +537 rota   +540 hata   -3  rota  9077 mm
    +104 ms T        D/C/E/F  93  68  94  86  komut  895/1000  yon   +538 rota   +540 hata   -2  rota  9116 mm
    +154 ms T        D/C/E/F  93  80  93  85  komut  965/ 994  yon   +539 rota   +540 hata   -1  rota  9156 mm
    +204 ms T        D/C/E/F  94  85  86  86  komut  988/ 971  yon   +540 rota   +540 hata   +0  rota  9195 mm
    +254 ms T        D/C/E/F  92  85  30  83  komut 1000/ 729  yon   +540 rota   +540 hata   +0  rota  9304 mm
    +304 ms T        D/C/E/F  95  83  11  84  komut 1000/ 746  yon   +538 rota   +539 hata   -1  rota  9546 mm
    +325 ms SAG_BAS  D/C/E/F  96  81  65  10  komut 1000/-1000  yon   +537 rota   +537 hata   +1  rota  9563 mm
    +628 ms SAG_BIT  D/C/E/F   -  94  52   -  komut 1000/   0  yon   +469 rota   +467 hata   +2  rota  9691 mm
    +685 ms T        D/C/E/F  88  82  91  83  komut  668/1000  yon   +455 rota   +455 hata   +0  rota  9714 mm
    +737 ms T        D/C/E/F  92  66  83  79  komut 1000/ 929  yon   +455 rota   +451 hata   +4  rota  9736 mm
    +787 ms T        D/C/E/F  89  80  47  86  komut 1000/ 813  yon   +457 rota   +450 hata   +7  rota  9765 mm
    +837 ms T        D/C/E/F  88  76  21  83  komut 1000/ 796  yon   +456 rota   +450 hata   +6  rota  9797 mm
    +891 ms T        D/C/E/F  69  78  79  85  komut  830/1000  yon   +453 rota   +450 hata   +3  rota  9838 mm
    +944 ms SOL_BAS  D/C/E/F  16  63  85  86  komut -1000/1000  yon   +452 rota   +452 hata   +0  rota  9906 mm
```

## Kavsaklar
- eleman 27 X, 15.1 sn: K algisi yok, donus -, yon degisimi -8 -> duz gecti
- eleman 23 X, 17.8 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 21.8 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti
- eleman 13 X, 24.6 sn: K algisi yok, donus [('SAG', -24)], yon degisimi -24 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  541 | 33.0 / 13.6 |  3.4 | 2 |  78% | 1
 8 R90C  ->  7 L90C  |  428 |  772 |  4.0 /  1.2 |  3.6 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  693 | 10.0 /  3.8 |  5.6 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  647 |  7.0 /  2.9 | 15.2 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  706 | 12.0 /  3.1 |  2.5 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  663 | 14.0 /  5.0 |  5.5 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  495 | 16.0 /  5.9 | 10.4 | 0 |  60% | 1
31 L90S  -> 30 R90S  |  316 |  629 |  8.0 /  3.3 | 15.2 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  490 | 37.0 / 15.7 |  5.8 | 0 |  60% | 1
28 L90S  -> 27 X     |  344 |  669 | 10.0 /  4.0 |  0.0 | 0 |  71% | 0
24 L90C  -> 23 X     |  280 |  743 |  2.0 /  0.9 |  0.0 | 1 |  67% | 0
20 L90C  -> 19 L90S  |  540 |  779 |  2.0 /  0.9 |  0.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  682 |  6.0 /  2.5 |  9.5 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  771 |  1.0 /  0.4 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  526 | 16.0 /  5.3 |  8.2 | 0 |  67% | 1
13 X     -> 12 L90S  |  388 |  724 | 13.0 /  4.6 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  571 | 34.0 / 11.8 |  5.5 | 1 |  83% | 1
11 L90C  -> 10 L90C  | 1072 |  733 |  7.0 /  2.9 | 13.5 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.34 | SOL |  +86 |  401 | 10 L90C (+0) | kose | 1/51/78/78
  2.05 | SAG |  -21 |  182 | 10 L90C (+331) | ters_kipirti | 93/95/95/33
  2.73 | SAG |  -81 |  357 | 9 R90C (+3) | kose | 94/84/81/0
  3.44 | SAG |  -72 |  317 | 8 R90C (+1) | kose | 95/97/96/6
  4.63 | SOL |  +71 |  308 | 7 L90C (+1) | kose | 17/51/80/85
  5.75 | SOL |  +78 |  354 | 5 L90C (+5) | kose | 23/43/95/91
  6.42 | SOL |  +45 |  225 | 4 L60S (-24) | kose | 31/7/90/88
  7.22 | SAG |  -50 |  258 | 3 R60S (-8) | kose | 91/83/50/19
  7.89 | SAG |  -90 |  417 | 2 R90S (-8) | kose | 95/83/68/22
  8.63 | SOL |  +80 |  364 | 1 L90S (-8) | kose | 22/59/79/88
  9.80 | SOL | +136 |  574 | 34 L90S (-3) | kose | 19/78/61/82
 10.84 | SAG | -100 |  472 | 32 R90S (-11) | kose | 91/79/57/19
 11.51 | SOL |  +27 |  196 | 31 L90S (-77) | kose | 20/84/92/88
 11.82 | SOL |  +49 |  282 | 31 L90S (+32) | kose | 31/34/0/87
 12.51 | SAG | -109 |  488 | 30 R90S (-17) | kose | 92/78/75/8
 13.20 | SOL |  +27 |  202 | 30 R90S (+219) | ters_kipirti | 31/94/100/88
 13.66 | SOL |  +27 |  174 | 29 L45S (+20) | kose | 17/90/97/93
 14.21 | SOL |  +89 |  411 | 28 L90S (-6) | kose | 7/76/83/88
 15.45 | SOL |  +96 |  484 | 26 L90C (+1) | kose | 4/50/36/89
 16.28 | SOL |  +60 |  312 | 25 L90C (+42) | kose | 3/0/79/60
 16.89 | SOL |  +65 |  290 | 24 L90C (-3) | kose | 4/87/93/85
 18.08 | SAG |  -68 |  303 | 22 R90C (+11) | kose | 96/81/65/10
 18.70 | SOL |  +69 |  331 | 21 L90C (+2) | kose | 16/63/85/86
 19.28 | SOL |  +61 |  270 | 20 L90C (-7) | kose | 12/79/94/85
 20.30 | SOL |  +85 |  397 | 19 L90S (-17) | kose | 0/61/90/88
 21.14 | SAG |  -86 |  392 | 18 R90S (-5) | kose | 91/84/79/16
 22.26 | SOL |  +88 |  413 | 16 L90S (-8) | kose | 0/71/85/85
 22.97 | SOL |  +89 |  428 | 15 L90S (-7) | kose | 3/86/78/67
 23.70 | SOL |  +91 |  454 | 14 L90S (-8) | kose | 6/65/10/89
 24.39 | SAG |  -24 |  184 | 13 X (-91) | kavsakta | 93/91/94/12
 25.17 | SOL |  +84 |  391 | 12 L90S (-5) | kose | 0/29/83/84
 25.83 | SAG |  -21 |  164 | 12 L90S (+178) | ters_kipirti | 93/93/96/29
 26.54 | SOL |  +55 |  251 | 11 L90C (+7) | kose | 9/71/88/86

## Numaralı dış sensör dönüşleri
İlk tur: 36 tetik, 6 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.34 | Sol | 1 | 51 | Yay | S viraj sonu |
| 2 | 2.05 | Sağ | 33 | 95 | Yay | S viraj sonu |
| 3 | 2.73 | Sağ | 0 | 81 | Yay | S viraj 2 |
| 4 | 3.44 | Sağ | 6 | 96 | Yay | S viraj 1 |
| 5 | 4.63 | Sol | 17 | 51 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.75 | Sol | 23 | 43 | Keskin | sağ üst yuvarlak köşe |
| 7 | 6.42 | Sol | 31 | 7 | Keskin | çapraz sonu |
| 8 | 7.22 | Sağ | 19 | 50 | Yay | çapraz başlangıcı |
| 9 | 7.89 | Sağ | 22 | 68 | Yay | iç basamak |
| 10 | 8.63 | Sol | 22 | 59 | Yay | üst kenar sonu köşesi |
| 11 | 9.80 | Sol | 19 | 78 | Yay | sol üst köşe (bitişten önce) |
| 12 | 10.84 | Sağ | 19 | 57 | Yay | zikzak 3. köşe |
| 13 | 11.51 | Sol | 20 | 84 | Yay | zikzak 2. köşe |
| 14 | 11.82 | Sol | 31 | 34 | Keskin | zikzak 2. köşe |
| 15 | 12.51 | Sağ | 8 | 75 | Yay | zikzak 1. köşe |
| 16 | 13.20 | Sol | 31 | 94 | Yay | zikzak 1. köşe |
| 17 | 13.66 | Sol | 17 | 90 | Yay | zikzak girişi |
| 18 | 14.21 | Sol | 7 | 76 | Yay | sol kenar köşesi |
| 19 | 14.87 | Sağ | 33 | 62 | Yay | sol kenar köşesi sonrası |
| 20 | 15.45 | Sol | 4 | 50 | Yay | yuvarlak kare 3. köşe |
| 21 | 16.28 | Sol | 3 | 0 | Keskin | yuvarlak kare 2. köşe |
| 22 | 16.89 | Sol | 4 | 87 | Yay | yuvarlak kare 1. köşe |
| 23 | 17.59 | Sol | 13 | 76 | Yay | yuvarlak kare 1. köşe sonrası |
| 24 | 18.08 | Sağ | 10 | 65 | Yay | yuvarlak kare girişi |
| 25 | 18.70 | Sol | 16 | 63 | Yay | sol alt yuvarlak köşe 2 |
| 26 | 19.28 | Sol | 12 | 79 | Yay | sol alt yuvarlak köşe |
| 27 | 20.30 | Sol | 0 | 61 | Yay | alt basamak |
| 28 | 21.14 | Sağ | 16 | 79 | Yay | kare çıkışı |
| 29 | 21.73 | Sol | 25 | 9 | Keskin | sağ kare kavşağı (2. geçiş) |
| 30 | 22.26 | Sol | 0 | 71 | Yay | sağ kare 3. köşe |
| 31 | 22.97 | Sol | 3 | 86 | Yay | sağ kare 2. köşe |
| 32 | 23.70 | Sol | 6 | 65 | Yay | sağ kare 1. köşe |
| 33 | 24.39 | Sağ | 12 | 94 | Yay | sağ kare kavşağı (1. geçiş) |
| 34 | 25.17 | Sol | 0 | 29 | Keskin | sağ kare girişi |
| 35 | 25.83 | Sağ | 29 | 96 | Yay | sağ kare girişi |
| 36 | 26.54 | Sol | 9 | 71 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.30 | 1.30 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.30 | Sol | 48 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.05 | 2.05 | Sağ | 33 | altı | S viraj sonu | 2.05 sn dönüş başladı (okuma 33), 21° / 182 ms |
| 2.29 | 2.39 | Sol | 59 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 67 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 4.63 | 4.63 | Sol | 17 | altı | kesikli bölümün alt köşesi | 4.63 sn dönüş başladı (okuma 17), 71° / 308 ms |
| 5.75 | 5.75 | Sol | 23 | altı | sağ üst yuvarlak köşe | 5.75 sn dönüş başladı (okuma 23), 78° / 354 ms |
| 6.42 | 6.42 | Sol | 31 | altı | çapraz sonu | 6.42 sn dönüş başladı (okuma 31), 45° / 225 ms, keskin köşe |
| 7.22 | 7.22 | Sağ | 19 | altı | çapraz başlangıcı | 7.22 sn dönüş başladı (okuma 19), 50° / 258 ms, keskin köşe |
| 7.89 | 7.89 | Sağ | 22 | altı | iç basamak | 7.89 sn dönüş başladı (okuma 22), 90° / 417 ms, keskin köşe |
| 8.57 | 8.57 | Sol | 71 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.63 | 8.63 | Sol | 22 | altı | üst kenar sonu köşesi | 8.63 sn dönüş başladı (okuma 22), 80° / 364 ms, keskin köşe |
| 9.73 | 9.73 | Sol | 73 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.80 | 9.80 | Sol | 19 | altı | sol üst köşe (bitişten önce) | 9.80 sn dönüş başladı (okuma 19), 136° / 574 ms, keskin köşe |
| 10.84 | 10.84 | Sağ | 19 | altı | zikzak 3. köşe | 10.84 sn dönüş başladı (okuma 19), 100° / 472 ms, keskin köşe |
| 11.48 | 11.51 | Sol | 20 | altı | zikzak 2. köşe | 11.51 sn dönüş başladı (okuma 20), 27° / 196 ms, keskin köşe |
| 11.82 | 11.82 | Sol | 31 | altı | zikzak 2. köşe | 11.82 sn dönüş başladı (okuma 31), 49° / 282 ms, keskin köşe |
| 12.51 | 12.51 | Sağ | 8 | altı | zikzak 1. köşe | 12.51 sn dönüş başladı (okuma 8), 109° / 488 ms, keskin köşe |
| 13.20 | 13.20 | Sol | 31 | altı | zikzak 1. köşe | 13.20 sn dönüş başladı (okuma 31), 27° / 202 ms, keskin köşe |
| 13.46 | 13.51 | Sol | 71 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.66 | 13.66 | Sol | 17 | altı | zikzak girişi | 13.66 sn dönüş başladı (okuma 17), 27° / 174 ms, keskin köşe |
| 14.16 | 14.16 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.87 | 14.87 | Sağ | 33 | altı | sol kenar köşesi sonrası | 14.87 sn dönüş başladı (okuma 33) |
| 14.91 | 14.91 | Sol | 32 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.96 | 15.01 | Sağ | 19 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 15.11 | 15.32 | Sağ | 55 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.42 | 15.42 | Sağ | 71 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.16 | 16.16 | Sağ | 71 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.28 | 16.28 | Sağ | 60 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.59 | 17.60 | Sağ | 17 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 17.59 | 17.60 | Sol | 13 | altı | yuvarlak kare 1. köşe sonrası | 17.59 sn dönüş başladı (okuma 13) |
| 18.08 | 18.08 | Sağ | 10 | altı | yuvarlak kare girişi | 18.08 sn dönüş başladı (okuma 10), 68° / 303 ms |
| 18.64 | 18.70 | Sol | 16 | altı | sol alt yuvarlak köşe 2 | 18.70 sn dönüş başladı (okuma 16), 69° / 331 ms |
| 19.28 | 19.28 | Sol | 12 | altı | sol alt yuvarlak köşe | 19.28 sn dönüş başladı (okuma 12), 61° / 270 ms |
| 21.14 | 21.14 | Sağ | 16 | altı | kare çıkışı | 21.14 sn dönüş başladı (okuma 16), 86° / 392 ms, keskin köşe |
| 21.73 | 21.73 | Sol | 25 | altı | sağ kare kavşağı (2. geçiş) | 21.73 sn dönüş başladı (okuma 25) |
| 21.75 | 21.75 | Sağ | 17 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.85 | 21.85 | Sağ | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.94 | 22.97 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.38 | 24.39 | Sağ | 12 | altı | sağ kare kavşağı (1. geçiş) | 24.39 sn dönüş başladı (okuma 12), 24° / 184 ms |
| 25.11 | 25.16 | Sol | 42 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 25.83 | 25.83 | Sağ | 29 | altı | sağ kare girişi | 25.83 sn dönüş başladı (okuma 29), 21° / 164 ms, keskin köşe |
| 26.54 | 26.54 | Sol | 9 | altı | sağ alt yuvarlak köşe | 26.54 sn dönüş başladı (okuma 9), 55° / 251 ms |
| 27.10 | 27.10 | Sol | 43 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.6, 8 R90C 3.4, 7 L90C 4.6, 6 GAP 5.2, 5 L90C 5.7, 4 L60S 6.6, 3 R60S 7.5, 2 R90S 8.3, 1 L90S 9.0, 34 L90S 10.4, 33 L45S 10.4, 32 R90S 11.3, 31 L90S 11.7, 30 R90S 13.0, 29 L45S 13.6, 28 L90S 14.6, 27 X 15.2, 26 L90C 15.4, 25 L90C 15.9, 24 L90C 17.2, 23 X 17.9, 22 R90C 18.1, 21 L90C 18.7, 20 L90C 19.5, 19 L90S 20.7, 18 R90S 21.5, 17 X 21.9, 16 L90S 22.7, 15 L90S 23.4, 14 L90S 24.2, 13 X 24.6, 12 L90S 25.6, 11 L90C 26.5

Gorseller:
- docs/analiz/pb_v26_k1_test1/2026-11-26-pb-v26-k1-test1_kart.png
- docs/analiz/pb_v26_k1_test1/2026-11-26-pb-v26-k1-test1_donusler.png
- docs/analiz/pb_v26_k1_test1/2026-11-26-pb-v26-k1-test1_genel.png
- docs/analiz/pb_v26_k1_test1/2026-11-26-pb-v26-k1-test1_yon.png
- docs/analiz/pb_v26_k1_test1/2026-11-26-pb-v26-k1-test1_olay1.png
