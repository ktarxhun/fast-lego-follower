# Kosu analizi: 2026-11-27-kuzeyking-hiz-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2370 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 26.01 sn.
Son durum: DUR. Donus 35 (kose 31, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.7 sn. Ani teker komut degisimi 158 (5.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 14.2 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 16.8 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 17 X, 20.9 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 13 X, 23.5 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  717 |  6.1 /  2.3 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  738 |  3.2 /  0.9 |  3.3 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  697 |  4.4 /  1.7 |  4.4 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  696 |  1.8 /  0.6 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  725 |  2.6 /  0.4 |  0.0 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  671 | 14.8 /  5.0 |  6.3 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  709 |  3.6 /  1.1 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  657 |  7.2 /  2.1 | 14.3 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  489 | 30.7 / 12.6 |  5.1 | 4 |  59% | 1
28 L90S  -> 27 X     |  344 |  646 |  8.2 /  2.9 |  4.8 | 2 |  93% | 1
24 L90C  -> 23 X     |  280 |  652 |  1.8 /  0.4 |  0.0 | 3 |  95% | 0
23 X     -> 22 R90C  |  452 |  722 |  2.0 /  0.5 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  692 |  8.2 /  2.1 |  3.5 | 1 |  95% | 1
19 L90S  -> 18 R90S  |  340 |  685 |  5.8 /  2.0 |  4.7 | 4 |  90% | 1
17 X     -> 16 L90S  |  292 |  710 |  4.0 /  1.3 |  0.0 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  689 |  3.9 /  1.3 |  6.5 | 3 |  90% | 1
13 X     -> 12 L90S  |  388 |  723 |  3.3 /  0.9 |  3.9 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  741 |  2.9 /  0.9 |  0.0 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  656 | 15.4 /  5.0 |  3.9 | 3 |  86% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.27 | SOL |  +56 |  279 | 10 L90C (+2) | kose | 15/76/79/79
  2.52 | SAG |  -64 |  283 | 9 R90C (-1) | kose | 94/91/56/2
  3.18 | SAG |  -56 |  259 | 8 R90C (+8) | kose | 99/94/50/16
  4.36 | SOL |  +67 |  293 | 7 L90C (-9) | kose | 0/82/84/84
  5.47 | SOL |  +77 |  388 | 5 L90C (-13) | kose | 7/53/91/86
  6.15 | SOL |  +36 |  173 | 4 L60S (+2) | kose | 0/77/83/84
  6.88 | SAG |  -44 |  224 | 3 R60S (-20) | kose | 89/80/86/1
  7.53 | SAG |  -82 |  405 | 2 R90S (-20) | kose | 92/78/53/5
  8.20 | SOL |  +77 |  365 | 1 L90S (-37) | kose | 9/69/82/86
  9.36 | SOL | +112 |  461 | 34 L90S (-33) | kose | 0/57/72/84
 10.29 | SAG |  -74 |  354 | 32 R90S (-35) | kose | 89/85/55/13
 11.04 | SOL |  +86 |  396 | 31 L90S (-36) | kose | 0/65/86/85
 11.72 | SAG |  -85 |  393 | 30 R90S (-32) | kose | 90/84/76/16
 12.30 | SAG |  -23 |  154 | 30 R90S (+197) | kose | 100/93/90/15
 12.64 | SOL |  +46 |  259 | 29 L45S (-47) | kose | 19/18/96/92
 13.36 | SOL |  +87 |  418 | 28 L90S (-40) | kose | 1/68/61/86
 14.01 | SOL |   -0 |    8 | 28 L90S (+222) | kose | 10/71/78/59
 14.59 | SOL |  +74 |  374 | 26 L90C (-11) | kose | 15/57/92/90
 15.28 | SOL |  +63 |  284 | 25 L90C (-11) | kose | 5/42/83/86
 16.00 | SOL |  +63 |  296 | 24 L90C (-8) | kose | 16/86/94/85
 17.24 | SAG |  -61 |  281 | 22 R90C (+5) | kose | 92/89/70/17
 17.85 | SOL |  +65 |  314 | 21 L90C (-20) | kose | 10/87/95/84
 18.40 | SOL |  +51 |  223 | 20 L90C (-23) | kose | 15/84/97/87
 18.82 | SOL |  +28 |  173 | 20 L90C (+112) | kose | 19/92/98/89
 19.54 | SOL |  +82 |  404 | - | duzeltme | 0/52/69/84
 20.35 | SAG |  -85 |  397 | 18 R90S (-73) | kose | 88/78/71/1
 20.92 | SOL |   +0 |    8 | 17 X (-95) | kavsakta | 0/36/84/84
 21.46 | SOL |  +84 |  402 | 16 L90S (-17) | kose | 2/50/64/87
 22.12 | SOL |  +78 |  371 | 15 L90S (-73) | kose | 0/53/72/66
 22.77 | SOL |  +84 |  390 | 14 L90S (-56) | kose | 0/61/88/87
 23.40 | SAG |   +0 |    4 | 13 X (-115) | kavsakta | 34/68/69/13
 24.06 | SOL |  +74 |  346 | 12 L90S (-31) | kose | 0/43/87/83
 25.24 | SOL |  +35 |  156 | 11 L90C (+17) | kose | 8/64/83/83
 25.60 | SOL |  +29 |  177 | 11 L90C (+112) | kose | 8/86/95/85
 26.65 | SAG |   +0 |    5 | - | duzeltme | 23/18/11/17

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 4 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.27 | Sol | 15 | 76 | Yay | S viraj sonu |
| 2 | 2.52 | Sağ | 2 | 56 | Yay | S viraj 2 |
| 3 | 3.18 | Sağ | 16 | 50 | Yay | S viraj 1 |
| 4 | 4.36 | Sol | 0 | 82 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.47 | Sol | 7 | 53 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.15 | Sol | 0 | 77 | Yay | çapraz sonu |
| 7 | 6.88 | Sağ | 1 | 86 | Yay | çapraz başlangıcı |
| 8 | 7.53 | Sağ | 5 | 53 | Yay | iç basamak |
| 9 | 8.20 | Sol | 9 | 69 | Yay | üst kenar sonu köşesi |
| 10 | 9.36 | Sol | 0 | 57 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.29 | Sağ | 13 | 55 | Yay | zikzak 3. köşe |
| 12 | 11.04 | Sol | 0 | 65 | Yay | zikzak 2. köşe |
| 13 | 11.72 | Sağ | 16 | 76 | Yay | zikzak 1. köşe |
| 14 | 12.30 | Sağ | 15 | 90 | Yay | zikzak 1. köşe |
| 15 | 12.64 | Sol | 19 | 18 | Keskin | zikzak girişi |
| 16 | 13.36 | Sol | 1 | 68 | Yay | sol kenar köşesi |
| 17 | 14.01 | Sol | 10 | 71 | Yay | sol kenar köşesi |
| 18 | 14.59 | Sol | 15 | 57 | Yay | yuvarlak kare 3. köşe |
| 19 | 15.28 | Sol | 5 | 42 | Keskin | yuvarlak kare 2. köşe |
| 20 | 16.00 | Sol | 16 | 86 | Yay | yuvarlak kare 1. köşe |
| 21 | 17.24 | Sağ | 17 | 70 | Yay | yuvarlak kare girişi |
| 22 | 17.85 | Sol | 10 | 87 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 18.40 | Sol | 15 | 84 | Yay | sol alt yuvarlak köşe |
| 24 | 18.82 | Sol | 19 | 92 | Yay | sol alt yuvarlak köşe |
| 25 | 19.54 | Sol | 0 | 52 | Yay | alt basamak |
| 26 | 20.35 | Sağ | 1 | 71 | Yay | kare çıkışı |
| 27 | 20.92 | Sol | 0 | 36 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 21.46 | Sol | 2 | 50 | Yay | sağ kare 3. köşe |
| 29 | 22.12 | Sol | 0 | 53 | Yay | sağ kare 2. köşe |
| 30 | 22.77 | Sol | 0 | 61 | Yay | sağ kare 1. köşe |
| 31 | 23.40 | Sağ | 13 | 69 | Yay | sağ kare kavşağı (1. geçiş) |
| 32 | 24.06 | Sol | 0 | 43 | Keskin | sağ kare girişi |
| 33 | 25.24 | Sol | 8 | 64 | Yay | sağ alt yuvarlak köşe |
| 34 | 25.60 | Sol | 8 | 86 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.09 | 0.14 | Sağ | 47 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.09 | 0.14 | Sol | 52 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.19 | 1.20 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.22 | 1.25 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.26 | 1.27 | Sol | 15 | altı | S viraj sonu | 1.27 sn dönüş başladı (okuma 15), 56° / 279 ms |
| 1.29 | 1.33 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.31 | 1.35 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.40 | 1.40 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.42 | 1.42 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.45 | 1.47 | Sol | 26 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.51 | 1.51 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.58 | 1.60 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.64 | 1.64 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.68 | 1.78 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.43 | 2.45 | Sağ | 61 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.50 | 2.51 | Sağ | 31 | altı | S viraj 2 | Yeni dönüş yok |
| 2.54 | 2.55 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.54 | 2.56 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.70 | 2.71 | Sağ | 38 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.75 | 2.76 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.10 | 3.12 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.17 | 3.18 | Sağ | 16 | altı | S viraj 1 | 3.18 sn dönüş başladı (okuma 16), 56° / 259 ms |
| 3.22 | 3.36 | Sağ | 9 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.39 | 3.40 | Sağ | 19 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.36 | 4.36 | Sol | 71 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.37 | 4.37 | Sol | 45 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.58 | 4.59 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.62 | 4.62 | Sol | 36 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.47 | 5.47 | Sol | 50 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.49 | 5.49 | Sol | 44 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.78 | 5.78 | Sol | 44 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.80 | 5.82 | Sol | 25 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.13 | 6.15 | Sol | 25 | altı | çapraz sonu | Yeni dönüş yok |
| 6.16 | 6.24 | Sol | 10 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.27 | 6.28 | Sol | 8 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.87 | 6.88 | Sağ | 28 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.91 | 6.93 | Sağ | 9 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.00 | 7.02 | Sağ | 13 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.06 | 7.06 | Sağ | 38 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.53 | 7.53 | Sağ | 54 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.55 | 7.55 | Sağ | 51 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.85 | 7.85 | Sağ | 49 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.88 | 7.88 | Sağ | 56 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.19 | 8.20 | Sol | 9 | altı | üst kenar sonu köşesi | 8.20 sn dönüş başladı (okuma 9), 77° / 365 ms, keskin köşe |
| 8.22 | 8.22 | Sol | 32 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.50 | 8.50 | Sol | 33 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.28 | 9.30 | Sol | 56 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.35 | 9.35 | Sol | 32 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.38 | 9.38 | Sol | 55 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.65 | 9.67 | Sol | 68 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.75 | 9.76 | Sol | 28 | altı | zikzak çıkışı | Yeni dönüş yok |
| 9.79 | 9.79 | Sol | 43 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.21 | 10.23 | Sağ | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.29 | 10.29 | Sağ | 13 | altı | zikzak 3. köşe | 10.29 sn dönüş başladı (okuma 13), 74° / 354 ms, keskin köşe |
| 10.31 | 10.32 | Sağ | 18 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.56 | 10.61 | Sağ | 19 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.03 | 11.03 | Sol | 24 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.05 | 11.05 | Sol | 26 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.38 | 11.38 | Sol | 47 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.64 | 11.66 | Sağ | 62 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.71 | 11.72 | Sağ | 16 | altı | zikzak 1. köşe | 11.72 sn dönüş başladı (okuma 16), 85° / 393 ms, keskin köşe |
| 11.74 | 11.75 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.03 | 12.03 | Sağ | 46 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.06 | 12.07 | Sağ | 29 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.19 | 12.19 | Sol | 66 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.27 | 12.30 | Sağ | 15 | altı | zikzak 1. köşe | 12.30 sn dönüş başladı (okuma 15), 23° / 154 ms, keskin köşe |
| 12.33 | 12.35 | Sol | 57 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.36 | 12.39 | Sağ | 32 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.43 | 12.60 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.46 | 12.46 | Sol | 74 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.50 | 12.57 | Sol | 58 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.64 | 12.64 | Sol | 19 | altı | zikzak girişi | 12.64 sn dönüş başladı (okuma 19), 46° / 259 ms, keskin köşe |
| 12.67 | 12.79 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.85 | 12.86 | Sol | 17 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.30 | 13.30 | Sol | 74 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.35 | 13.35 | Sol | 43 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.37 | 13.38 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.71 | 13.71 | Sol | 52 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.73 | 13.74 | Sol | 8 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.01 | 14.01 | Sol | 10 | altı | sol kenar köşesi | 14.01 sn dönüş başladı (okuma 10), 0° / 8 ms, keskin köşe |
| 14.01 | 14.02 | Sağ | 16 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.03 | 14.03 | Sol | 32 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.05 | 14.06 | Sağ | 24 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.59 | 14.59 | Sol | 15 | altı | yuvarlak kare 3. köşe | 14.59 sn dönüş başladı (okuma 15), 74° / 374 ms |
| 14.61 | 14.61 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.88 | 14.89 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.91 | 14.91 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.20 | 15.21 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.30 | 15.30 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.33 | 15.34 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.37 | 15.44 | Sol | 63 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.51 | 15.51 | Sol | 14 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.53 | 15.54 | Sol | 18 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.99 | 16.00 | Sol | 16 | altı | yuvarlak kare 1. köşe | 16.00 sn dönüş başladı (okuma 16), 63° / 296 ms |
| 16.03 | 16.04 | Sol | 34 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.05 | 16.08 | Sağ | 61 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.22 | 16.22 | Sol | 55 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.25 | 16.26 | Sol | 20 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.70 | 16.70 | Sol | 30 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.70 | 16.71 | Sağ | 21 | altı | yuvarlak kare 1. köşe sonrası | Kavşak |
| 16.72 | 16.72 | Sol | 29 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.73 | 16.73 | Sağ | 37 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.17 | 17.20 | Sağ | 51 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.23 | 17.24 | Sağ | 17 | altı | yuvarlak kare girişi | 17.24 sn dönüş başladı (okuma 17), 61° / 281 ms |
| 17.27 | 17.29 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.42 | 17.43 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.48 | 17.48 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.85 | 17.85 | Sol | 10 | altı | sol alt yuvarlak köşe 2 | 17.85 sn dönüş başladı (okuma 10), 65° / 314 ms |
| 17.87 | 17.88 | Sol | 23 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 18.09 | 18.10 | Sol | 30 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.13 | 18.14 | Sol | 20 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.39 | 18.40 | Sol | 15 | altı | sol alt yuvarlak köşe | 18.40 sn dönüş başladı (okuma 15), 51° / 223 ms |
| 18.45 | 18.55 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.59 | 18.61 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.81 | 18.82 | Sol | 19 | altı | sol alt yuvarlak köşe | 18.82 sn dönüş başladı (okuma 19), 28° / 173 ms |
| 18.93 | 18.93 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 19.53 | 19.53 | Sol | 27 | altı | sol alt yuvarlak köşe ile alt basamak arası | Yeni dönüş yok |
| 19.55 | 19.55 | Sol | 14 | altı | alt basamak | Yeni dönüş yok |
| 19.88 | 19.88 | Sol | 49 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.91 | 19.91 | Sol | 57 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.34 | 20.34 | Sağ | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.36 | 20.37 | Sağ | 15 | altı | kare çıkışı | Yeni dönüş yok |
| 20.67 | 20.67 | Sağ | 52 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.71 | 20.71 | Sağ | 52 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.93 | 20.93 | Sağ | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.94 | 20.94 | Sol | 47 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.95 | 20.96 | Sağ | 8 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.01 | 21.04 | Sağ | 56 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.47 | 21.48 | Sol | 10 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 21.80 | 21.80 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.83 | 21.83 | Sol | 63 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.08 | 22.12 | Sağ | 62 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.12 | 22.12 | Sol | 35 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.13 | 22.14 | Sol | 15 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 22.43 | 22.43 | Sol | 53 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.46 | 22.46 | Sol | 57 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.76 | 22.76 | Sol | 37 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 22.78 | 22.79 | Sol | 15 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 23.08 | 23.09 | Sol | 12 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.11 | 23.11 | Sol | 34 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.39 | 23.40 | Sol | 34 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.39 | 23.40 | Sağ | 13 | altı | sağ kare kavşağı (1. geçiş) | 23.40 sn dönüş başladı (okuma 13), 0° / 4 ms |
| 23.41 | 23.41 | Sol | 28 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.43 | 23.43 | Sağ | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.45 | 23.49 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.05 | 24.05 | Sol | 32 | altı | sağ kare girişi | Yeni dönüş yok |
| 24.07 | 24.07 | Sol | 30 | altı | sağ kare girişi | Yeni dönüş yok |
| 24.34 | 24.35 | Sol | 20 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.37 | 24.37 | Sol | 33 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.16 | 25.18 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.23 | 25.24 | Sol | 8 | altı | sağ alt yuvarlak köşe | 25.24 sn dönüş başladı (okuma 8), 35° / 156 ms |
| 25.28 | 25.32 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.37 | 25.39 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.57 | 25.60 | Sol | 8 | altı | sağ alt yuvarlak köşe | 25.60 sn dönüş başladı (okuma 8), 29° / 177 ms |
| 25.70 | 25.72 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.61 | 26.65 | Sağ | 17 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 26.65 sn dönüş başladı (okuma 17), 0° / 5 ms |
| 26.61 | 26.65 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.4, 6 GAP 4.9, 5 L90C 5.5, 4 L60S 6.2, 3 R60S 6.9, 2 R90S 7.6, 1 L90S 8.3, 34 L90S 9.4, 33 L45S 9.8, 32 R90S 10.4, 31 L90S 11.1, 30 R90S 11.8, 29 L45S 12.8, 28 L90S 13.4, 27 X 14.3, 26 L90C 14.6, 25 L90C 15.3, 24 L90C 16.0, 23 X 16.9, 22 R90C 17.2, 21 L90C 17.9, 20 L90C 18.5, 19 L90S 19.6, 18 R90S 20.4, 17 X 21.1, 16 L90S 21.5, 15 L90S 22.2, 14 L90S 22.8, 13 X 23.6, 12 L90S 24.1, 11 L90C 25.2

Gorseller:
- docs/analiz/kuzeyking_hiz_ccw_kosu1/2026-11-27-kuzeyking-hiz-ccw-kosu1_kart.png
- docs/analiz/kuzeyking_hiz_ccw_kosu1/2026-11-27-kuzeyking-hiz-ccw-kosu1_donusler.png
- docs/analiz/kuzeyking_hiz_ccw_kosu1/2026-11-27-kuzeyking-hiz-ccw-kosu1_genel.png
- docs/analiz/kuzeyking_hiz_ccw_kosu1/2026-11-27-kuzeyking-hiz-ccw-kosu1_yon.png
