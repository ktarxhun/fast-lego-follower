# Kosu analizi: pb_v22_vs_v23

Kaynak: YOGUN bellek kaydi (2479 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 89, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 2.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: ~27.25 sn (Hub BITIS_ADAY; DTW 13987 / 14096 mm, erken kaldirma).
Son durum: DUR. Donus 32 (kose 29, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.1 sn. Ani teker komut degisimi 122 (4.5/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 15.2 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 23 X, 17.8 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi +1 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 22.3 sn: K algisi VAR, donus -, yon degisimi -0 -> duz gecti
- eleman 13 X, 24.9 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  697 |  0.6 /  0.2 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  707 |  2.5 /  0.9 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  645 |  4.6 /  1.5 |  0.0 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  635 |  6.0 /  1.7 |  9.3 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  685 |  5.7 /  1.2 |  4.4 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  664 |  4.5 /  1.7 |  0.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  580 | 11.9 /  4.6 |  5.4 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  589 | 12.0 /  2.9 |  5.9 | 0 |  70% | 1
30 R90S  -> 29 L45S  |  324 |  638 | 10.0 /  2.7 |  5.0 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  646 |  8.5 /  2.1 |  9.3 | 2 |  90% | 1
24 L90C  -> 23 X     |  280 |  654 |  8.6 /  3.0 |  9.6 | 0 | 100% | 0
23 X     -> 22 R90C  |  452 |  697 |  2.8 /  1.0 |  0.0 | 3 |  95% | 0
20 L90C  -> 19 L90S  |  540 |  691 |  9.6 /  2.3 |  0.0 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  662 |  4.0 /  1.2 |  5.3 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  683 |  2.6 /  0.7 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  640 |  3.8 /  1.4 |  6.5 | 2 |  91% | 0
13 X     -> 12 L90S  |  388 |  707 |  1.0 /  0.3 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  684 |  6.6 /  1.7 |  2.4 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  595 |  3.1 /  1.1 | 20.0 | 0 |  80% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.50 | SOL |  +80 |  366 | 10 L90C (+0) | kose | 22/22/77/80
  2.81 | SAG |  -70 |  314 | 9 R90C (-8) | kose | 96/83/65/4
  3.51 | SAG |  -77 |  339 | 8 R90C (-13) | kose | 92/88/55/2
  4.77 | SOL |  +69 |  304 | 7 L90C (+0) | kose | 19/60/82/87
  5.95 | SOL |  +76 |  349 | 5 L90C (-12) | kose | 31/33/88/83
  6.64 | SOL |  +47 |  248 | 4 L60S (-35) | kose | 27/30/74/88
  7.46 | SAG |  -54 |  290 | 3 R60S (-27) | kose | 89/68/39/9
  8.17 | SAG |  -90 |  422 | 2 R90S (-20) | kose | 93/81/43/11
  8.93 | SOL |  +87 |  403 | 1 L90S (-40) | kose | 2/62/86/90
 10.18 | SOL | +132 |  555 | 34 L90S (-37) | kose | 32/85/75/87
 11.22 | SAG |  -92 |  413 | 32 R90S (-34) | kose | 88/81/54/1
 12.04 | SOL |  +90 |  409 | 31 L90S (-28) | kose | 11/84/78/85
 12.78 | SAG | -103 |  463 | 30 R90S (-121) | kose | 95/74/83/3
 13.79 | SOL |  +37 |  234 | 29 L45S (+4) | kose | 22/73/84/95
 14.39 | SOL |  +86 |  396 | 28 L90S (-24) | kose | 19/79/81/86
 15.06 | SOL |   +0 |    7 | 28 L90S (+222) | kose | 26/57/90/87
 15.67 | SOL |  +75 |  333 | 26 L90C (-3) | kose | 6/39/83/89
 16.40 | SOL |  +75 |  351 | 25 L90C (+0) | kose | 17/28/94/91
 17.17 | SOL |  +70 |  319 | 24 L90C (+20) | kose | 6/58/84/69
 17.88 | SOL |   -0 |    5 | 23 X (+60) | kavsakta | 13/85/75/86
 18.43 | SAG |  -66 |  291 | 22 R90C (-6) | kose | 94/87/81/4
 19.06 | SOL |  +62 |  273 | 21 L90C (+10) | kose | 11/70/83/89
 19.61 | SOL |  +76 |  351 | 20 L90C (-45) | kose | 20/69/85/91
 20.73 | SOL |  +83 |  399 | 19 L90S (-47) | kose | 32/82/83/89
 21.60 | SAG |  -90 |  414 | 18 R90S (-43) | kose | 85/81/31/6
 22.22 | SOL |   +1 |   10 | 17 X (-95) | kavsakta | 14/18/89/83
 22.77 | SOL |  +83 |  384 | 16 L90S (-21) | kose | 9/67/77/89
 23.47 | SOL |  +83 |  391 | 15 L90S (-31) | kose | 5/73/86/78
 24.18 | SOL |  +81 |  381 | 14 L90S (-44) | kose | 32/80/84/91
 25.54 | SOL |  +80 |  374 | 12 L90S (-34) | kose | 14/64/87/89
 26.81 | SOL |  +58 |  266 | 11 L90C (+8) | kose | 16/60/90/89
 27.26 | SAG |   +0 |    5 | 11 L90C (+195) | ters_kipirti | 55/34/28/19

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 32 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.50 | Sol | 22 | 22 | Keskin | S viraj sonu |
| 2 | 2.81 | Sağ | 4 | 65 | Yay | S viraj 2 |
| 3 | 3.51 | Sağ | 2 | 55 | Yay | S viraj 1 |
| 4 | 4.77 | Sol | 19 | 60 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.95 | Sol | 31 | 33 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.64 | Sol | 27 | 30 | Keskin | çapraz sonu |
| 7 | 7.46 | Sağ | 9 | 39 | Keskin | çapraz başlangıcı |
| 8 | 8.17 | Sağ | 11 | 43 | Keskin | iç basamak |
| 9 | 8.93 | Sol | 2 | 62 | Yay | üst kenar sonu köşesi |
| 10 | 10.18 | Sol | 32 | 85 | Yay | sol üst köşe (bitişten önce) |
| 11 | 11.22 | Sağ | 1 | 54 | Yay | zikzak 3. köşe |
| 12 | 12.04 | Sol | 11 | 84 | Yay | zikzak 2. köşe |
| 13 | 12.78 | Sağ | 3 | 83 | Yay | zikzak 1. köşe |
| 14 | 13.79 | Sol | 22 | 73 | Yay | zikzak girişi |
| 15 | 14.39 | Sol | 19 | 79 | Yay | sol kenar köşesi |
| 16 | 15.06 | Sol | 26 | 57 | Yay | sol kenar köşesi |
| 17 | 15.67 | Sol | 6 | 39 | Keskin | yuvarlak kare 3. köşe |
| 18 | 16.40 | Sol | 17 | 28 | Keskin | yuvarlak kare 2. köşe |
| 19 | 17.17 | Sol | 6 | 58 | Yay | yuvarlak kare 1. köşe |
| 20 | 17.88 | Sol | 13 | 85 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 18.43 | Sağ | 4 | 81 | Yay | yuvarlak kare girişi |
| 22 | 19.06 | Sol | 11 | 70 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 19.61 | Sol | 20 | 69 | Yay | sol alt yuvarlak köşe |
| 24 | 20.73 | Sol | 32 | 82 | Yay | alt basamak |
| 25 | 21.60 | Sağ | 6 | 31 | Keskin | kare çıkışı |
| 26 | 22.22 | Sol | 14 | 18 | Keskin | sağ kare kavşağı (2. geçiş) |
| 27 | 22.77 | Sol | 9 | 67 | Yay | sağ kare 3. köşe |
| 28 | 23.47 | Sol | 5 | 73 | Yay | sağ kare 2. köşe |
| 29 | 24.18 | Sol | 32 | 80 | Yay | sağ kare 1. köşe |
| 30 | 25.54 | Sol | 14 | 64 | Yay | sağ kare girişi |
| 31 | 26.81 | Sol | 16 | 60 | Yay | sağ alt yuvarlak köşe |
| 32 | 27.26 | Sağ | 19 | 28 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.11 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.11 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.41 | 1.46 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.46 | 1.47 | Sağ | 51 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.49 | 1.50 | Sol | 22 | altı | S viraj sonu | 1.50 sn dönüş başladı (okuma 22), 80° / 366 ms |
| 1.52 | 1.52 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.52 | 1.54 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.79 | 1.79 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.82 | 1.83 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.87 | 1.88 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.11 | 2.12 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.72 | 2.75 | Sağ | 68 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.80 | 2.80 | Sağ | 39 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.83 | 2.84 | Sağ | 24 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.85 | 2.86 | Sol | 64 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.04 | 3.05 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.08 | 3.08 | Sağ | 39 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.44 | 3.47 | Sağ | 58 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.50 | 3.50 | Sağ | 37 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.54 | 3.55 | Sağ | 32 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.78 | 3.79 | Sağ | 14 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.82 | 3.82 | Sağ | 51 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.77 | 4.77 | Sol | 19 | altı | kesikli bölümün alt köşesi | 4.77 sn dönüş başladı (okuma 19), 69° / 304 ms |
| 4.79 | 4.80 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.99 | 5.00 | Sol | 34 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.03 | 5.04 | Sol | 21 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.95 | 5.95 | Sol | 31 | altı | sağ üst yuvarlak köşe | 5.95 sn dönüş başladı (okuma 31), 76° / 349 ms |
| 5.97 | 5.98 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.22 | 6.22 | Sol | 56 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.25 | 6.25 | Sol | 39 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.64 | 6.64 | Sol | 27 | altı | çapraz sonu | 6.64 sn dönüş başladı (okuma 27), 47° / 248 ms, keskin köşe |
| 6.67 | 6.70 | Sol | 18 | altı | çapraz sonu | Yeni dönüş yok |
| 6.80 | 6.82 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.84 | 6.85 | Sol | 26 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.45 | 7.46 | Sağ | 9 | altı | çapraz başlangıcı | 7.46 sn dönüş başladı (okuma 9), 54° / 290 ms, keskin köşe |
| 7.49 | 7.50 | Sağ | 28 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.64 | 7.65 | Sağ | 33 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.69 | 7.70 | Sağ | 22 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.16 | 8.17 | Sağ | 11 | altı | iç basamak | 8.17 sn dönüş başladı (okuma 11), 90° / 422 ms, keskin köşe |
| 8.19 | 8.19 | Sağ | 39 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.52 | 8.53 | Sağ | 11 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.55 | 8.55 | Sağ | 28 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.95 | 8.95 | Sol | 44 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.26 | 9.26 | Sol | 40 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.29 | 9.29 | Sol | 46 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.12 | 10.15 | Sol | 62 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.18 | 10.18 | Sol | 32 | altı | sol üst köşe (bitişten önce) | 10.18 sn dönüş başladı (okuma 32), 132° / 555 ms, keskin köşe |
| 10.20 | 10.21 | Sol | 11 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.70 | 10.70 | Sol | 49 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.13 | 11.16 | Sağ | 61 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.21 | 11.21 | Sağ | 38 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.25 | 11.25 | Sağ | 9 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.55 | 11.56 | Sağ | 28 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.58 | 11.59 | Sağ | 15 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.04 | 12.04 | Sol | 11 | altı | zikzak 2. köşe | 12.04 sn dönüş başladı (okuma 11), 90° / 409 ms, keskin köşe |
| 12.06 | 12.06 | Sol | 41 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.38 | 12.39 | Sol | 14 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.41 | 12.41 | Sol | 29 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.69 | 12.72 | Sağ | 60 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.78 | 12.78 | Sağ | 49 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.80 | 12.80 | Sağ | 50 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.16 | 13.20 | Sağ | 27 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.41 | 13.42 | Sol | 66 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.59 | 13.66 | Sağ | 58 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.60 | 13.67 | Sol | 57 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.76 | 13.79 | Sol | 22 | altı | zikzak girişi | 13.79 sn dönüş başladı (okuma 22), 37° / 234 ms, keskin köşe |
| 13.84 | 13.92 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.96 | 13.97 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.35 | 14.35 | Sol | 71 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.39 | 14.39 | Sol | 19 | altı | sol kenar köşesi | 14.39 sn dönüş başladı (okuma 19), 86° / 396 ms, keskin köşe |
| 14.42 | 14.42 | Sol | 38 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.71 | 14.73 | Sol | 16 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.75 | 14.75 | Sol | 32 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.05 | 15.06 | Sol | 26 | altı | sol kenar köşesi | 15.06 sn dönüş başladı (okuma 26), 0° / 7 ms, keskin köşe |
| 15.07 | 15.07 | Sağ | 46 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.08 | 15.11 | Sol | 12 | altı | sol kenar köşesi sonrası | Kavşak |
| 15.69 | 15.69 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.93 | 15.96 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.40 | 16.40 | Sol | 17 | altı | yuvarlak kare 2. köşe | 16.40 sn dönüş başladı (okuma 17), 75° / 351 ms |
| 16.42 | 16.43 | Sol | 12 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.46 | 16.46 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.50 | 16.53 | Sol | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.58 | 16.61 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.68 | 16.68 | Sol | 34 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.71 | 16.71 | Sol | 30 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.09 | 17.11 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.14 | 17.16 | Sol | 44 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.17 | 17.19 | Sağ | 59 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.19 | 17.20 | Sol | 10 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.40 | 17.41 | Sol | 26 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.44 | 17.44 | Sol | 42 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.87 | 17.88 | Sol | 13 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.88 sn dönüş başladı (okuma 13), 0° / 5 ms |
| 17.88 | 17.88 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.91 | 17.91 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 18.35 | 18.38 | Sağ | 60 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.42 | 18.42 | Sağ | 41 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.45 | 18.46 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.64 | 18.65 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.68 | 18.68 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.98 | 19.00 | Sol | 63 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.06 | 19.06 | Sol | 11 | altı | sol alt yuvarlak köşe 2 | 19.06 sn dönüş başladı (okuma 11), 62° / 273 ms |
| 19.09 | 19.09 | Sol | 17 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 19.26 | 19.27 | Sol | 25 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.29 | 19.30 | Sol | 11 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.61 | 19.61 | Sol | 20 | altı | sol alt yuvarlak köşe | 19.61 sn dönüş başladı (okuma 20), 76° / 351 ms |
| 19.64 | 19.65 | Sol | 12 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.89 | 19.90 | Sol | 19 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.93 | 19.94 | Sol | 19 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.73 | 20.73 | Sol | 32 | altı | alt basamak | 20.73 sn dönüş başladı (okuma 32), 83° / 399 ms, keskin köşe |
| 21.05 | 21.06 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.08 | 21.09 | Sol | 15 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.59 | 21.59 | Sağ | 49 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.62 | 21.62 | Sağ | 57 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.94 | 21.94 | Sağ | 42 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.96 | 21.96 | Sağ | 48 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.21 | 22.22 | Sol | 14 | altı | sağ kare kavşağı (2. geçiş) | 22.22 sn dönüş başladı (okuma 14), 1° / 10 ms |
| 22.23 | 22.23 | Sağ | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.24 | 22.25 | Sol | 12 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 22.25 | 22.26 | Sağ | 12 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.31 | 22.35 | Sağ | 56 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.76 | 22.77 | Sol | 9 | altı | sağ kare 3. köşe | 22.77 sn dönüş başladı (okuma 9), 83° / 384 ms, keskin köşe |
| 22.79 | 22.79 | Sol | 46 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.08 | 23.09 | Sol | 22 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.11 | 23.11 | Sol | 65 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.46 | 23.46 | Sol | 52 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 23.49 | 23.49 | Sol | 46 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 23.79 | 23.79 | Sol | 40 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 23.82 | 23.82 | Sol | 48 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.18 | 24.18 | Sol | 32 | altı | sağ kare 1. köşe | 24.18 sn dönüş başladı (okuma 32), 81° / 381 ms, keskin köşe |
| 24.20 | 24.21 | Sol | 16 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 24.48 | 24.50 | Sol | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.53 | 24.53 | Sol | 50 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.87 | 24.87 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.88 | 24.88 | Sağ | 34 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 24.89 | 24.90 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 24.90 | 24.90 | Sağ | 19 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.94 | 24.95 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.54 | 25.54 | Sol | 14 | altı | sağ kare girişi | 25.54 sn dönüş başladı (okuma 14), 80° / 374 ms, keskin köşe |
| 25.56 | 25.56 | Sol | 42 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 25.84 | 25.84 | Sol | 51 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.86 | 25.86 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.75 | 26.76 | Sol | 66 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.81 | 26.81 | Sol | 16 | altı | sağ alt yuvarlak köşe | 26.81 sn dönüş başladı (okuma 16), 58° / 266 ms |
| 26.84 | 26.85 | Sol | 29 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.00 | 27.01 | Sol | 17 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.04 | 27.05 | Sol | 14 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.25 | 27.28 | Sağ | 9 | altı | sağ alt yuvarlak köşe | 27.26 sn dönüş başladı (okuma 19), 0° / 5 ms |
| 27.26 | 27.29 | Sol | 11 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 2.8, 8 R90C 3.5, 7 L90C 4.8, 6 GAP 5.3, 5 L90C 6.0, 4 L60S 6.7, 3 R60S 7.5, 2 R90S 8.3, 1 L90S 9.0, 34 L90S 10.3, 33 L45S 10.6, 32 R90S 11.3, 31 L90S 12.1, 30 R90S 12.9, 29 L45S 13.8, 28 L90S 14.4, 27 X 15.3, 26 L90C 15.7, 25 L90C 16.4, 24 L90C 17.1, 23 X 17.8, 22 R90C 18.4, 21 L90C 19.1, 20 L90C 19.7, 19 L90S 20.8, 18 R90S 21.7, 17 X 22.4, 16 L90S 22.8, 15 L90S 23.5, 14 L90S 24.3, 13 X 25.0, 12 L90S 25.6, 11 L90C 26.8

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v22_vs_v23_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v22_vs_v23_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v22_vs_v23_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v22_vs_v23_yon.png
