# Kosu analizi: 2026-11-28-kuzeyking-ccw-kosu3

Kaynak: YOGUN bellek kaydi (2178 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 24.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: 24.08 sn.
Son durum: DUR. Donus 34 (kose 29, duzlukte duzeltme 2, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.7 sn. Ani teker komut degisimi 183 (7.4/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.1 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 15.4 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 19.1 sn: K algisi yok, donus [('SOL', 2)], yon degisimi +15 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 21.6 sn: K algisi yok, donus -, yon degisimi +8 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  783 |  5.3 /  1.9 |  0.0 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  818 |  3.4 /  1.2 |  0.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  744 | 10.0 /  3.0 |  0.0 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  710 |  3.6 /  0.8 |  6.8 | 1 |  84% | 1
 1 L90S  -> 34 L90S  |  616 |  826 |  5.3 /  1.3 |  0.0 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  769 |  6.7 /  2.0 |  0.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  743 |  5.7 /  1.5 |  7.4 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  686 | 16.7 /  5.7 |  6.5 | 0 |  81% | 1
30 R90S  -> 29 L45S  |  324 |  735 |  8.3 /  2.8 |  5.2 | 3 | 100% | 0
28 L90S  -> 27 X     |  344 |  735 |  9.4 /  3.6 |  0.0 | 3 |  93% | 1
24 L90C  -> 23 X     |  280 |  783 |  5.4 /  1.7 |  6.8 | 2 |  88% | 1
23 X     -> 22 R90C  |  452 |  828 |  1.5 /  0.5 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  809 |  2.7 /  0.7 |  3.9 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  757 |  6.5 /  2.5 |  4.7 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  805 |  1.6 /  0.6 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  716 | 14.0 /  5.0 |  6.5 | 1 |  85% | 1
13 X     -> 12 L90S  |  388 |  802 |  5.0 /  1.6 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  768 | 17.3 /  4.8 |  2.6 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  768 | 17.3 /  5.4 |  4.1 | 2 |  85% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.09 | SAG |   +0 |    4 | - | duzeltme | 30/29/40/28
  1.11 | SOL |  +60 |  277 | 10 L90C (+14) | kose | 21/75/77/81
  2.24 | SAG |  -75 |  311 | 9 R90C (-6) | kose | 93/87/71/0
  2.84 | SAG |  -77 |  328 | 8 R90C (-7) | kose | 97/90/68/0
  3.91 | SOL |  +71 |  294 | 7 L90C (-17) | kose | 0/92/99/90
  4.94 | SOL |  +79 |  351 | 5 L90C (-11) | kose | 26/48/96/84
  5.56 | SOL |  +53 |  263 | 4 L60S (-30) | kose | 18/37/77/88
  6.30 | SAG |  -53 |  254 | 3 R60S (-29) | kose | 92/82/66/19
  6.94 | SAG |  -93 |  415 | 2 R90S (-20) | kose | 92/84/33/3
  7.59 | SOL |  +76 |  343 | 1 L90S (-123) | kose | 6/22/90/89
  8.65 | SOL | +126 |  518 | 34 L90S (-42) | kose | 20/81/80/83
  9.59 | SAG |  -96 |  426 | 32 R90S (-42) | kose | 94/78/61/5
 10.33 | SOL |  +98 |  446 | 31 L90S (-36) | kose | 0/60/86/84
 11.03 | SAG |  -96 |  378 | 30 R90S (-121) | kose | 93/91/46/29
 11.82 | SOL |  +36 |  175 | 29 L45S (-23) | kose | 19/77/89/94
 12.38 | SOL |  +91 |  389 | 28 L90S (-33) | kose | 6/78/92/87
 12.98 | SOL |   -1 |    7 | 28 L90S (+224) | kose | 25/65/75/83
 13.49 | SOL |  +75 |  330 | 26 L90C (-8) | kose | 7/64/79/90
 14.11 | SOL |  +74 |  308 | 25 L90C (-14) | kose | 0/66/83/89
 14.70 | SOL |  +71 |  306 | 24 L90C (-24) | kose | 25/92/95/91
 15.33 | SOL |   +0 |    6 | 23 X (-95) | kavsakta | 3/56/80/34
 15.79 | SAG |  -73 |  299 | 22 R90C (-5) | kose | 96/90/81/1
 16.33 | SOL |  +57 |  232 | 21 L90C (+4) | kose | 21/71/86/88
 16.79 | SOL |  +68 |  286 | 20 L90C (-86) | kose | 21/79/91/85
 17.74 | SOL |  +98 |  464 | 19 L90S (-49) | kose | 8/41/87/87
 18.54 | SAG | -105 |  448 | 18 R90S (-59) | kose | 98/96/75/5
 19.17 | SOL |   +2 |   20 | 17 X (-54) | kavsakta | 15/4/89/88
 19.66 | SOL | +103 |  494 | 16 L90S (-24) | kose | 5/66/82/87
 20.40 | SOL |  +72 |  332 | 15 L90S (+24) | kose | 0/0/61/93
 20.94 | SOL |  +90 |  403 | 14 L90S (-50) | kose | 9/49/66/89
 21.57 | SAG |   -1 |    4 | 13 X (-123) | kavsakta | 30/71/58/16
 22.19 | SOL |  +93 |  420 | 12 L90S (-34) | kose | 0/9/83/85
 23.37 | SOL |  +49 |  201 | 11 L90C (-2) | kose | 15/80/99/91
 24.54 | SAG |   +2 |   17 | - | duzeltme | 93/59/33/25

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.09 | Sağ | 28 | 40 | Keskin | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 2 | 1.11 | Sol | 21 | 75 | Yay | S viraj sonu |
| 3 | 2.24 | Sağ | 0 | 71 | Yay | S viraj 2 |
| 4 | 2.84 | Sağ | 0 | 68 | Yay | S viraj 1 |
| 5 | 3.91 | Sol | 0 | 92 | Yay | kesikli bölümün alt köşesi |
| 6 | 4.94 | Sol | 26 | 48 | Keskin | sağ üst yuvarlak köşe |
| 7 | 5.56 | Sol | 18 | 37 | Keskin | çapraz sonu |
| 8 | 6.30 | Sağ | 19 | 66 | Yay | çapraz başlangıcı |
| 9 | 6.94 | Sağ | 3 | 33 | Keskin | iç basamak |
| 10 | 7.59 | Sol | 6 | 22 | Keskin | üst kenar sonu köşesi |
| 11 | 8.65 | Sol | 20 | 81 | Yay | sol üst köşe (bitişten önce) |
| 12 | 9.59 | Sağ | 5 | 61 | Yay | zikzak 3. köşe |
| 13 | 10.33 | Sol | 0 | 60 | Yay | zikzak 2. köşe |
| 14 | 11.03 | Sağ | 29 | 46 | Keskin | zikzak 1. köşe |
| 15 | 11.82 | Sol | 19 | 77 | Yay | zikzak girişi |
| 16 | 12.38 | Sol | 6 | 78 | Yay | sol kenar köşesi |
| 17 | 12.98 | Sol | 25 | 65 | Yay | sol kenar köşesi |
| 18 | 13.49 | Sol | 7 | 64 | Yay | yuvarlak kare 3. köşe |
| 19 | 14.11 | Sol | 0 | 66 | Yay | yuvarlak kare 2. köşe |
| 20 | 14.70 | Sol | 25 | 92 | Yay | yuvarlak kare 1. köşe |
| 21 | 15.33 | Sol | 3 | 56 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 15.79 | Sağ | 1 | 81 | Yay | yuvarlak kare girişi |
| 23 | 16.33 | Sol | 21 | 71 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 16.79 | Sol | 21 | 79 | Yay | sol alt yuvarlak köşe |
| 25 | 17.74 | Sol | 8 | 41 | Keskin | alt basamak |
| 26 | 18.54 | Sağ | 5 | 75 | Yay | kare çıkışı |
| 27 | 19.17 | Sol | 15 | 4 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 19.66 | Sol | 5 | 66 | Yay | sağ kare 3. köşe |
| 29 | 20.40 | Sol | 0 | 0 | Keskin | sağ kare 2. köşe |
| 30 | 20.94 | Sol | 9 | 49 | Keskin | sağ kare 1. köşe |
| 31 | 21.57 | Sağ | 16 | 58 | Yay | sağ kare kavşağı (1. geçiş) |
| 32 | 22.19 | Sol | 0 | 9 | Keskin | sağ kare girişi |
| 33 | 23.37 | Sol | 15 | 80 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.20 | Sağ | 22 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 0.09 sn dönüş başladı (okuma 28), 0° / 4 ms |
| 0.07 | 0.20 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |
| 1.02 | 1.03 | Sol | 57 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.06 | 1.06 | Sağ | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.09 | 1.11 | Sol | 21 | altı | S viraj sonu | 1.11 sn dönüş başladı (okuma 21), 60° / 277 ms |
| 1.12 | 1.13 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.15 | 1.17 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.28 | 1.31 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.34 | 1.35 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.54 | 1.63 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.16 | 2.19 | Sağ | 61 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.24 | 2.24 | Sağ | 31 | altı | S viraj 2 | Yeni dönüş yok |
| 2.26 | 2.26 | Sağ | 50 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.30 | 2.30 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.48 | 2.49 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.51 | 2.51 | Sağ | 44 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.77 | 2.81 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.83 | 2.83 | Sağ | 37 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.86 | 2.86 | Sağ | 54 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.13 | 3.13 | Sağ | 28 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.92 | 3.93 | Sol | 10 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.12 | 4.13 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.16 | 4.16 | Sol | 65 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.94 | 4.94 | Sol | 26 | altı | sağ üst yuvarlak köşe | 4.94 sn dönüş başladı (okuma 26), 79° / 351 ms |
| 4.96 | 4.96 | Sol | 29 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.21 | 5.21 | Sol | 36 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.24 | 5.24 | Sol | 45 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.56 | 5.56 | Sol | 18 | altı | çapraz sonu | 5.56 sn dönüş başladı (okuma 18), 53° / 263 ms, keskin köşe |
| 5.59 | 5.59 | Sol | 48 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.72 | 5.73 | Sol | 35 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.77 | 5.78 | Sol | 27 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.29 | 6.30 | Sağ | 19 | altı | çapraz başlangıcı | 6.30 sn dönüş başladı (okuma 19), 53° / 254 ms, keskin köşe |
| 6.33 | 6.33 | Sağ | 48 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.45 | 6.47 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.50 | 6.50 | Sağ | 23 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.96 | 6.96 | Sağ | 60 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.28 | 7.28 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.30 | 7.30 | Sağ | 9 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.55 | 7.56 | Sol | 70 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.61 | 7.61 | Sol | 37 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.87 | 7.88 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.91 | 7.91 | Sol | 48 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.60 | 8.62 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.65 | 8.65 | Sol | 20 | altı | sol üst köşe (bitişten önce) | 8.65 sn dönüş başladı (okuma 20), 126° / 518 ms, keskin köşe |
| 8.67 | 8.67 | Sol | 37 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.98 | 8.99 | Sol | 63 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.09 | 9.10 | Sol | 15 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.12 | 9.13 | Sol | 12 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.51 | 9.54 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.61 | 9.61 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.94 | 9.94 | Sağ | 29 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.96 | 9.97 | Sağ | 18 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.34 | 10.34 | Sol | 15 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 10.70 | 10.73 | Sol | 13 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.03 | 11.03 | Sağ | 29 | altı | zikzak 1. köşe | 11.03 sn dönüş başladı (okuma 29), 96° / 378 ms, keskin köşe |
| 11.06 | 11.06 | Sağ | 51 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.32 | 11.33 | Sağ | 13 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.36 | 11.36 | Sağ | 27 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.50 | 11.50 | Sol | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 11.69 | 11.75 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 11.70 | 11.75 | Sol | 53 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 11.81 | 11.82 | Sol | 19 | altı | zikzak girişi | 11.82 sn dönüş başladı (okuma 19), 36° / 175 ms, keskin köşe |
| 11.94 | 11.96 | Sol | 27 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.33 | 12.35 | Sol | 65 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.40 | 12.40 | Sol | 64 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.69 | 12.70 | Sol | 15 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.72 | 12.72 | Sol | 46 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.98 | 12.98 | Sol | 25 | altı | sol kenar köşesi | 12.98 sn dönüş başladı (okuma 25), 1° / 7 ms, keskin köşe |
| 12.98 | 13.01 | Sağ | 8 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.00 | 13.00 | Sol | 33 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.48 | 13.48 | Sol | 59 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 13.51 | 13.51 | Sol | 55 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 13.74 | 13.76 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.11 | 14.11 | Sol | 31 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.12 | 14.13 | Sol | 17 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.16 | 14.16 | Sağ | 61 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.19 | 14.19 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.21 | 14.21 | Sol | 73 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.23 | 14.24 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.27 | 14.28 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.36 | 14.36 | Sol | 68 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.38 | 14.38 | Sol | 53 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.70 | 14.70 | Sol | 25 | altı | yuvarlak kare 1. köşe | 14.70 sn dönüş başladı (okuma 25), 71° / 306 ms |
| 14.73 | 14.74 | Sol | 33 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 14.78 | 14.79 | Sağ | 66 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 14.92 | 14.93 | Sol | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 14.96 | 14.97 | Sol | 25 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.32 | 15.32 | Sol | 61 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.33 | 15.33 | Sağ | 34 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.35 | 15.35 | Sağ | 40 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.72 | 15.75 | Sağ | 52 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 15.78 | 15.78 | Sağ | 40 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 15.81 | 15.82 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.01 | 16.01 | Sağ | 60 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.04 | 16.05 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.25 | 16.27 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.33 | 16.33 | Sol | 21 | altı | sol alt yuvarlak köşe 2 | 16.33 sn dönüş başladı (okuma 21), 57° / 232 ms |
| 16.36 | 16.37 | Sol | 34 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 16.48 | 16.50 | Sol | 14 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.52 | 16.53 | Sol | 16 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.78 | 16.79 | Sol | 21 | altı | sol alt yuvarlak köşe | 16.79 sn dönüş başladı (okuma 21), 68° / 286 ms |
| 16.82 | 16.84 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.99 | 17.01 | Sol | 20 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.74 | 17.74 | Sol | 8 | altı | alt basamak | 17.74 sn dönüş başladı (okuma 8), 98° / 464 ms, keskin köşe |
| 17.76 | 17.76 | Sol | 51 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.14 | 18.14 | Sol | 16 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.16 | 18.16 | Sol | 41 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 18.50 | 18.53 | Sağ | 43 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 18.56 | 18.56 | Sağ | 52 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 18.92 | 18.92 | Sağ | 23 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.94 | 18.94 | Sağ | 29 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 19.17 | 19.17 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) | 19.17 sn dönüş başladı (okuma 15), 2° / 20 ms |
| 19.19 | 19.19 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.19 | 19.20 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.21 | 19.21 | Sağ | 25 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.29 | 19.29 | Sağ | 74 | üstü veya eşit | sağ kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 19.64 | 19.64 | Sol | 68 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 20.08 | 20.08 | Sol | 68 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.10 | 20.10 | Sol | 46 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 20.35 | 20.37 | Sağ | 58 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.39 | 20.39 | Sol | 43 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.41 | 20.41 | Sol | 25 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.67 | 20.67 | Sol | 18 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.69 | 20.69 | Sol | 39 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.93 | 20.94 | Sol | 9 | altı | sağ kare 1. köşe | 20.94 sn dönüş başladı (okuma 9), 90° / 403 ms, keskin köşe |
| 20.96 | 20.96 | Sol | 56 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 21.29 | 21.29 | Sol | 14 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.31 | 21.31 | Sol | 37 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.56 | 21.57 | Sağ | 16 | altı | sağ kare kavşağı (1. geçiş) | 21.57 sn dönüş başladı (okuma 16), 1° / 4 ms |
| 21.57 | 21.57 | Sol | 30 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.60 | 21.60 | Sağ | 60 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.63 | 21.63 | Sol | 65 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.18 | 22.18 | Sol | 40 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.20 | 22.20 | Sol | 36 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.54 | 22.54 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.57 | 22.57 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.30 | 23.31 | Sol | 65 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 23.36 | 23.37 | Sol | 15 | altı | sağ alt yuvarlak köşe | 23.37 sn dönüş başladı (okuma 15), 49° / 201 ms |
| 23.40 | 23.42 | Sol | 18 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 23.47 | 23.49 | Sol | 19 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 23.54 | 23.55 | Sol | 13 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.33 | 24.39 | Sağ | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 24.33 | 24.39 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 24.52 | 24.56 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 24.54 sn dönüş başladı (okuma 25), 2° / 17 ms |
| 24.55 | 24.59 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.1, 9 R90C 2.3, 8 R90C 2.9, 7 L90C 3.9, 6 GAP 4.5, 5 L90C 5.0, 4 L60S 5.6, 3 R60S 6.3, 2 R90S 7.0, 1 L90S 7.7, 34 L90S 8.7, 33 L45S 9.1, 32 R90S 9.7, 31 L90S 10.4, 30 R90S 11.1, 29 L45S 11.9, 28 L90S 12.4, 27 X 13.2, 26 L90C 13.5, 25 L90C 14.1, 24 L90C 14.7, 23 X 15.5, 22 R90C 15.8, 21 L90C 16.3, 20 L90C 16.9, 19 L90S 17.8, 18 R90S 18.7, 17 X 19.3, 16 L90S 19.7, 15 L90S 20.1, 14 L90S 21.0, 13 X 21.7, 12 L90S 22.2, 11 L90C 23.4

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu3_kart.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu3_donusler.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu3_genel.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu3_yon.png
