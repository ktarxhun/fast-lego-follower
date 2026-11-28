# Kosu analizi: 2026-11-27-kuzeyking-hiz-sinav-01

Kaynak: YOGUN bellek kaydi (1773 ornek, eksik parca 105). Yon: saat yonu tersi (CCW). Sure 26.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 89, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 25.27 sn.
Son durum: DUR. Donus 35 (kose 30, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.7 sn. Ani teker komut degisimi 185 (7.1/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.6 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 23 X, 16.0 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 20.0 sn: K algisi yok, donus -, yon degisimi +24 -> duz gecti
- eleman 13 X, 22.6 sn: K algisi VAR, donus -, yon degisimi +6 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  730 |  7.6 /  2.4 |  6.7 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  812 |  2.7 /  0.8 |  3.3 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  748 |  7.9 /  2.6 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  659 | 11.4 /  4.1 |  9.3 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  765 | 16.1 /  3.9 |  2.1 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  760 |  5.4 /  2.0 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  664 |  3.3 /  0.8 | 11.8 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  597 |  6.6 /  2.3 |  0.0 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  717 |  7.3 /  2.6 |  5.3 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  753 |  1.7 /  0.6 |  0.0 | 3 |  88% | 1
24 L90C  -> 23 X     |  280 |  753 |  4.2 /  1.4 |  0.0 | 2 | 100% | 0
23 X     -> 22 R90C  |  452 |  798 |  1.1 /  0.3 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  778 |  3.9 /  1.0 |  3.9 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  810 |  1.5 /  0.4 |  0.0 | 2 |  87% | 1
17 X     -> 16 L90S  |  292 |  764 |  3.3 /  1.1 | 12.3 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  704 |  9.4 /  3.9 |  0.0 | 0 |  73% | 1
13 X     -> 12 L90S  |  388 |  732 |  5.6 /  2.2 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  590 | 38.3 / 14.2 |  3.0 | 1 |  68% | 1
11 L90C  -> 10 L90C  | 1072 |  743 | 19.2 /  4.3 |  1.6 | 0 |  85% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.21 | SOL |  +58 |  266 | 10 L90C (-3) | kose | 8/77/75/78
  2.37 | SAG |  -77 |  330 | 9 R90C (-8) | kose | 92/85/60/13
  2.98 | SAG |  -80 |  348 | 8 R90C (-8) | kose | 97/93/83/4
  4.05 | SOL |  +68 |  288 | 7 L90C (-12) | kose | 1/88/93/86
  5.09 | SOL |  +79 |  351 | 5 L90C (-10) | kose | 0/76/89/87
  5.72 | SOL |  +52 |  266 | 4 L60S (-28) | kose | 0/49/75/84
  6.47 | SAG |  -56 |  279 | 3 R60S (-20) | kose | 87/74/73/2
  7.13 | SAG |  -94 |  431 | 2 R90S (-19) | kose | 91/81/34/0
  7.83 | SOL |  +62 |  260 | 1 L90S (-16) | kose | 15/38/91/85
  8.92 | SOL | +134 |  589 | 34 L90S (-36) | kose | 0/60/58/88
  9.92 | SAG |  -94 |  438 | 32 R90S (-16) | kose | 89/47/73/7
 10.66 | SOL |  +87 |  401 | 31 L90S (-37) | kose | 29/19/90/84
 11.36 | SAG |  -98 |  409 | 30 R90S (-41) | kose | 93/80/38/4
 12.23 | SOL |  +28 |  139 | 29 L45S (-7) | kose | 18/81/93/90
 12.77 | SOL |  +94 |  439 | 28 L90S (-38) | kose | 1/61/86/82
 13.41 | SAG |   +0 |    4 | 28 L90S (+214) | ters_kipirti | 76/72/76/18
 13.94 | SOL |  +84 |  412 | 26 L90C (-15) | kose | 1/86/84/89
 14.60 | SOL |  +47 |  215 | 25 L90C (-3) | kose | 0/69/95/88
 14.82 | SOL |  +30 |  113 | 25 L90C (+92) | kose | 14/55/86/86
 15.29 | SOL |  +81 |  386 | 24 L90C (-26) | kose | 15/83/84/90
 16.48 | SAG |  -73 |  319 | 22 R90C (+5) | kose | 97/95/82/5
 17.03 | SOL |  +59 |  260 | 21 L90C (+7) | kose | 17/78/92/86
 17.52 | SOL |  +70 |  315 | 20 L90C (-71) | kose | 20/81/93/91
 18.53 | SOL |  +77 |  336 | 19 L90S (-24) | kose | 18/0/81/83
 19.24 | SAG | -108 |  514 | 18 R90S (-72) | kose | 88/66/78/3
 19.87 | SOL |  +28 |  174 | 17 X (-113) | kavsakta | 16/89/96/88
 20.54 | SOL |  +87 |  400 | 16 L90S (-12) | kose | 15/57/75/87
 21.18 | SOL |  +87 |  422 | 15 L90S (-48) | kose | 0/42/79/67
 21.84 | SOL |  +87 |  404 | 14 L90S (-43) | kose | 0/50/78/89
 22.48 | SAG |   -0 |    4 | 13 X (-124) | kavsakta | 46/69/57/11
 23.11 | SOL |  +95 |  445 | 12 L90S (-38) | kose | 0/5/89/85
 23.93 | SAG |  -24 |  177 | - | duzeltme | 94/86/85/11
 24.33 | SOL |  +68 |  314 | 11 L90C (-48) | kose | 1/85/88/87
 24.87 | SOL |  +35 |  211 | 11 L90C (+120) | kose | 21/87/88/89
 25.92 | SAG |   -0 |    5 | - | duzeltme | 50/22/49/25

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.21 | Sol | 8 | 77 | Yay | S viraj sonu |
| 2 | 2.37 | Sağ | 13 | 60 | Yay | S viraj 2 |
| 3 | 2.98 | Sağ | 4 | 83 | Yay | S viraj 1 |
| 4 | 4.05 | Sol | 1 | 88 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.09 | Sol | 0 | 76 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.72 | Sol | 0 | 49 | Keskin | çapraz sonu |
| 7 | 6.47 | Sağ | 2 | 73 | Yay | çapraz başlangıcı |
| 8 | 7.13 | Sağ | 0 | 34 | Keskin | iç basamak |
| 9 | 7.83 | Sol | 15 | 38 | Keskin | üst kenar sonu köşesi |
| 10 | 8.92 | Sol | 0 | 60 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.92 | Sağ | 7 | 73 | Yay | zikzak 3. köşe |
| 12 | 10.66 | Sol | 29 | 19 | Keskin | zikzak 2. köşe |
| 13 | 11.36 | Sağ | 4 | 38 | Keskin | zikzak 1. köşe |
| 14 | 12.23 | Sol | 18 | 81 | Yay | zikzak girişi |
| 15 | 12.77 | Sol | 1 | 61 | Yay | sol kenar köşesi |
| 16 | 13.41 | Sağ | 18 | 76 | Yay | sol kenar köşesi |
| 17 | 13.94 | Sol | 1 | 86 | Yay | yuvarlak kare 3. köşe |
| 18 | 14.60 | Sol | 0 | 69 | Yay | yuvarlak kare 2. köşe |
| 19 | 14.82 | Sol | 14 | 55 | Yay | yuvarlak kare 2. köşe |
| 20 | 15.29 | Sol | 15 | 83 | Yay | yuvarlak kare 1. köşe |
| 21 | 16.48 | Sağ | 5 | 82 | Yay | yuvarlak kare girişi |
| 22 | 17.03 | Sol | 17 | 78 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.52 | Sol | 20 | 81 | Yay | sol alt yuvarlak köşe |
| 24 | 18.53 | Sol | 18 | 0 | Keskin | alt basamak |
| 25 | 19.24 | Sağ | 3 | 78 | Yay | kare çıkışı |
| 26 | 19.87 | Sol | 16 | 89 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 20.54 | Sol | 15 | 57 | Yay | sağ kare 3. köşe |
| 28 | 21.18 | Sol | 0 | 42 | Keskin | sağ kare 2. köşe |
| 29 | 21.84 | Sol | 0 | 50 | Yay | sağ kare 1. köşe |
| 30 | 22.48 | Sağ | 11 | 57 | Yay | sağ kare kavşağı (1. geçiş) |
| 31 | 23.11 | Sol | 0 | 5 | Keskin | sağ kare girişi |
| 32 | 23.93 | Sağ | 11 | 85 | Yay | sağ kare girişi ile sağ alt yuvarlak köşe arası |
| 33 | 24.33 | Sol | 1 | 85 | Yay | sağ alt yuvarlak köşe |
| 34 | 24.87 | Sol | 21 | 87 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.08 | 0.14 | Sağ | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.09 | 0.14 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.12 | 1.14 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.14 | 1.17 | Sağ | 68 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.19 | 1.21 | Sol | 8 | altı | S viraj sonu | 1.21 sn dönüş başladı (okuma 8), 58° / 266 ms |
| 1.22 | 1.27 | Sağ | 68 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.24 | 1.27 | Sol | 25 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.29 | 1.29 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.40 | 1.41 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.43 | 1.44 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.48 | 1.48 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.63 | 1.69 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.36 | 2.37 | Sağ | 13 | altı | S viraj 2 | 2.37 sn dönüş başladı (okuma 13), 77° / 330 ms |
| 2.39 | 2.40 | Sağ | 26 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.41 | 2.42 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.61 | 2.63 | Sağ | 70 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.65 | 2.65 | Sağ | 40 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.92 | 2.94 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.98 | 2.98 | Sağ | 43 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.00 | 3.02 | Sağ | 25 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.20 | 3.21 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.23 | 3.23 | Sağ | 35 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.04 | 4.04 | Sol | 36 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.07 | 4.07 | Sol | 44 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.27 | 4.28 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.30 | 4.30 | Sol | 47 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.08 | 5.08 | Sol | 37 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.10 | 5.10 | Sol | 26 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.37 | 5.40 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.72 | 5.72 | Sol | 38 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.74 | 5.75 | Sol | 28 | altı | çapraz sonu | Yeni dönüş yok |
| 6.46 | 6.46 | Sağ | 40 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.66 | 6.66 | Sağ | 38 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.70 | 6.70 | Sağ | 50 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.13 | 7.13 | Sağ | 35 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.49 | 7.49 | Sağ | 50 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.52 | 7.52 | Sağ | 59 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.74 | 7.79 | Sol | 57 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 7.82 | 7.83 | Sol | 15 | altı | üst kenar sonu köşesi | 7.83 sn dönüş başladı (okuma 15), 62° / 260 ms, keskin köşe |
| 7.86 | 7.87 | Sol | 29 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.98 | 8.01 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.86 | 8.87 | Sol | 56 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.92 | 8.92 | Sol | 45 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.93 | 8.94 | Sol | 10 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.44 | 9.44 | Sol | 44 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.47 | 9.47 | Sol | 43 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.83 | 9.86 | Sağ | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.94 | 9.94 | Sağ | 51 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.66 | 10.66 | Sol | 29 | altı | zikzak 2. köşe | 10.66 sn dönüş başladı (okuma 29), 87° / 401 ms, keskin köşe |
| 10.69 | 10.70 | Sol | 17 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 10.99 | 10.99 | Sol | 35 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.03 | 11.03 | Sol | 56 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.28 | 11.36 | Sağ | 52 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.39 | 11.39 | Sağ | 43 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.87 | 11.89 | Sol | 67 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.07 | 12.14 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.07 | 12.14 | Sol | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.20 | 12.23 | Sol | 18 | altı | zikzak girişi | 12.23 sn dönüş başladı (okuma 18), 28° / 139 ms, keskin köşe |
| 12.31 | 12.31 | Sol | 30 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.73 | 12.75 | Sol | 62 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.78 | 12.79 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.12 | 13.12 | Sol | 36 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.14 | 13.14 | Sol | 21 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.41 | 13.42 | Sağ | 18 | altı | sol kenar köşesi | 13.41 sn dönüş başladı (okuma 18), 0° / 4 ms, keskin köşe |
| 13.41 | 13.41 | Sol | 22 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.44 | 13.44 | Sol | 38 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.93 | 13.93 | Sol | 47 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 13.96 | 13.96 | Sol | 14 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.23 | 14.24 | Sol | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.26 | 14.26 | Sol | 43 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.52 | 14.54 | Sol | 70 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.60 | 14.60 | Sol | 43 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.62 | 14.62 | Sol | 52 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.64 | 14.64 | Sağ | 63 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.74 | 14.74 | Sol | 72 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.82 | 14.82 | Sol | 14 | altı | yuvarlak kare 2. köşe | 14.82 sn dönüş başladı (okuma 14), 30° / 113 ms |
| 14.86 | 14.86 | Sol | 33 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.29 | 15.29 | Sol | 15 | altı | yuvarlak kare 1. köşe | 15.29 sn dönüş başladı (okuma 15), 81° / 386 ms |
| 15.37 | 15.39 | Sağ | 62 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.59 | 15.59 | Sol | 34 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.99 | 15.99 | Sağ | 69 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.99 | 15.99 | Sol | 40 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.47 | 16.47 | Sağ | 43 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.50 | 16.52 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.74 | 16.75 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.94 | 17.03 | Sol | 17 | altı | sol alt yuvarlak köşe 2 | 17.03 sn dönüş başladı (okuma 17), 59° / 260 ms |
| 17.06 | 17.06 | Sol | 21 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.18 | 17.21 | Sol | 26 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.24 | 17.25 | Sol | 19 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.52 | 17.52 | Sol | 20 | altı | sol alt yuvarlak köşe | 17.52 sn dönüş başladı (okuma 20), 70° / 315 ms |
| 17.56 | 17.57 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.74 | 17.75 | Sol | 23 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.53 | 18.54 | Sol | 18 | altı | alt basamak | 18.53 sn dönüş başladı (okuma 18), 77° / 336 ms, keskin köşe |
| 18.83 | 18.83 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.21 | 19.22 | Sol | 71 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.23 | 19.23 | Sağ | 48 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.25 | 19.26 | Sağ | 14 | altı | kare çıkışı | Yeni dönüş yok |
| 19.67 | 19.70 | Sağ | 51 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 19.84 | 19.87 | Sol | 16 | altı | sağ kare kavşağı (2. geçiş) | 19.87 sn dönüş başladı (okuma 16), 28° / 174 ms |
| 19.95 | 19.96 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.08 | 20.12 | Sağ | 59 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.54 | 20.54 | Sol | 15 | altı | sağ kare 3. köşe | 20.54 sn dönüş başladı (okuma 15), 87° / 400 ms, keskin köşe |
| 21.13 | 21.18 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.17 | 21.17 | Sol | 34 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 21.18 | 21.18 | Sol | 28 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 21.53 | 21.53 | Sol | 27 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.55 | 21.55 | Sol | 20 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.85 | 21.85 | Sol | 19 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 22.17 | 22.17 | Sol | 42 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.20 | 22.20 | Sol | 48 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.48 | 22.48 | Sol | 46 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.48 | 22.48 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) | 22.48 sn dönüş başladı (okuma 11), 0° / 4 ms |
| 22.49 | 22.50 | Sol | 17 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.50 | 22.50 | Sağ | 27 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.06 | 23.08 | Sol | 70 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.11 | 23.11 | Sol | 50 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.12 | 23.13 | Sol | 15 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.49 | 23.51 | Sol | 16 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.93 | 23.93 | Sağ | 11 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | 23.93 sn dönüş başladı (okuma 11), 24° / 177 ms |
| 24.32 | 24.32 | Sol | 30 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.35 | 24.36 | Sol | 27 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.54 | 24.56 | Sol | 22 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.86 | 24.87 | Sol | 21 | altı | sağ alt yuvarlak köşe | 24.87 sn dönüş başladı (okuma 21), 35° / 211 ms |
| 24.95 | 24.98 | Sol | 13 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.91 | 25.95 | Sağ | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 25.92 sn dönüş başladı (okuma 25), 0° / 5 ms |
| 25.91 | 25.95 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.1, 6 GAP 4.6, 5 L90C 5.1, 4 L60S 5.8, 3 R60S 6.5, 2 R90S 7.2, 1 L90S 7.9, 34 L90S 9.0, 33 L45S 9.4, 32 R90S 10.0, 31 L90S 10.7, 30 R90S 11.5, 29 L45S 12.2, 28 L90S 12.8, 27 X 13.7, 26 L90C 14.0, 25 L90C 14.6, 24 L90C 15.3, 23 X 16.1, 22 R90C 16.5, 21 L90C 17.0, 20 L90C 17.7, 19 L90S 18.6, 18 R90S 19.4, 17 X 20.1, 16 L90S 20.6, 15 L90S 21.3, 14 L90S 21.9, 13 X 22.7, 12 L90S 23.2, 11 L90C 24.4

Gorseller:
- docs/analiz/kuzeyking_hiz_sinav_01/2026-11-27-kuzeyking-hiz-sinav-01_kart.png
- docs/analiz/kuzeyking_hiz_sinav_01/2026-11-27-kuzeyking-hiz-sinav-01_donusler.png
- docs/analiz/kuzeyking_hiz_sinav_01/2026-11-27-kuzeyking-hiz-sinav-01_genel.png
- docs/analiz/kuzeyking_hiz_sinav_01/2026-11-27-kuzeyking-hiz-sinav-01_yon.png
