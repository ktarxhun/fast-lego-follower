# Kosu analizi: 2026-11-27-sim-kuzeyking-hiz-ccw-8400

Kaynak: YOGUN bellek kaydi (2199 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 21.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: 21.33 sn.
Son durum: T. Donus 33 (kose 33, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 6.7 sn. Ani teker komut degisimi 146 (6.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 11.6 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 23 X, 13.7 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 17 X, 17.4 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 13 X, 19.4 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  815 |  6.9 /  2.4 |  3.7 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  780 |  3.6 /  1.1 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  784 | 10.2 /  3.4 |  5.1 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  723 |  2.0 /  0.7 |  0.0 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  768 | 12.2 /  4.1 |  2.3 | 2 |  93% | 1
33 L45S  -> 32 R90S  |  324 |  753 |  9.4 /  3.1 |  8.6 | 1 |  88% | 1
32 R90S  -> 31 L90S  |  316 |  699 |  5.6 /  1.7 |  6.6 | 2 |  91% | 1
31 L90S  -> 30 R90S  |  316 |  708 |  5.6 /  1.8 |  0.0 | 2 |  87% | 1
30 R90S  -> 29 L45S  |  324 |  722 |  8.7 /  3.0 |  5.6 | 1 |  96% | 1
28 L90S  -> 27 X     |  344 |  698 | 12.9 /  4.0 |  8.3 | 1 |  79% | 1
24 L90C  -> 23 X     |  280 |  745 |  4.7 /  1.5 |  6.8 | 1 |  86% | 1
23 X     -> 22 R90C  |  452 |  810 |  5.3 /  1.6 |  8.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  757 |  8.5 /  2.6 |  8.8 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  718 |  8.0 /  2.7 |  6.3 | 1 |  87% | 1
17 X     -> 16 L90S  |  292 |  840 |  0.0 /  0.0 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  692 |  3.4 /  1.2 |  0.0 | 2 |  83% | 1
13 X     -> 12 L90S  |  388 |  818 |  4.4 /  1.4 |  7.2 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  737 | 13.7 /  5.3 |  3.2 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  826 |  6.6 /  2.1 |  0.0 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.30 | SOL |  +59 |  260 | 10 L90C (-8) | kose | 14/55/90/90
  2.16 | SAG |  -56 |  250 | 9 R90C (-37) | kose | 90/90/72/9
  2.60 | SAG |  -47 |  194 | 8 R90C (-86) | kose | 90/90/10/17
  3.48 | SOL |  +38 |  168 | 7 L90C (-4) | kose | 18/44/90/90
  4.51 | SOL |  +58 |  264 | 5 L90C (-23) | kose | 14/68/90/90
  5.06 | SOL |  +30 |  148 | 4 L60S (-108) | kose | 14/0/90/90
  5.74 | SAG |  -30 |  150 | 3 R60S (-33) | kose | 90/90/0/21
  6.15 | SAG |  -65 |  270 | 2 R90S (-102) | kose | 90/90/61/6
  6.76 | SOL |  +48 |  232 | 1 L90S (-31) | kose | 10/36/0/90
  7.75 | SOL |  +58 |  248 | 34 L90S (-108) | kose | 9/49/90/90
  8.15 | SOL |  +23 |  118 | 33 L45S (-94) | kose | 15/23/90/90
  8.68 | SAG |  -58 |  260 | 32 R90S (-149) | kose | 90/90/89/15
  9.33 | SOL |  +51 |  250 | 31 L90S (-109) | kose | 5/47/0/90
  9.95 | SAG |  -51 |  250 | 30 R90S (-115) | kose | 90/0/59/11
 10.65 | SOL |  +24 |  146 | 29 L45S (-68) | kose | 10/90/90/90
 10.97 | SOL |  +53 |  232 | 28 L90S (-94) | kose | 14/90/61/90
 11.54 | SOL |   +1 |   14 | 28 L90S (+211) | kose | 6/10/90/90
 12.00 | SOL |  +51 |  226 | 26 L90C (-19) | kose | 12/82/90/90
 12.55 | SOL |  +42 |  176 | 25 L90C (-95) | kose | 20/36/90/90
 12.98 | SOL |  +67 |  282 | 25 L90C (+138) | kose | 7/56/90/90
 13.57 | SOL |   +0 |    8 | 24 L90C (+243) | kose | 10/90/90/90
 14.27 | SAG |  -51 |  226 | 22 R90C (-3) | kose | 90/90/54/19
 14.82 | SOL |  +49 |  230 | 21 L90C (+0) | kose | 20/69/90/90
 15.19 | SOL |  +50 |  202 | 20 L90C (-88) | kose | 21/10/90/90
 16.15 | SOL |  +60 |  256 | 19 L90S (-35) | kose | 14/36/90/90
 16.81 | SAG |  -54 |  260 | 18 R90S (-131) | kose | 90/28/86/14
 17.21 | SAG |   -2 |   32 | 18 R90S (+81) | kose | 90/10/90/10
 17.69 | SOL |  +79 |  376 | 16 L90S (-35) | kose | 10/90/90/90
 18.22 | SOL |  +49 |  208 | 15 L90S (-12) | kose | 10/79/54/90
 18.68 | SOL |  +67 |  274 | 14 L90S (-146) | kose | 14/54/90/90
 19.18 | SOL |   +0 |   14 | 14 L90S (+167) | kose | 10/90/79/90
 19.74 | SOL |  +57 |  252 | 12 L90S (-28) | kose | 10/90/54/90
 20.69 | SOL |  +59 |  272 | 11 L90C (-13) | kose | 9/52/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.30 | Sol | 14 | 55 | Yay | S viraj sonu |
| 2 | 2.16 | Sağ | 9 | 72 | Yay | S viraj 2 |
| 3 | 2.60 | Sağ | 17 | 10 | Keskin | S viraj 1 |
| 4 | 3.48 | Sol | 18 | 44 | Keskin | kesikli bölümün alt köşesi |
| 5 | 4.51 | Sol | 14 | 68 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.06 | Sol | 14 | 0 | Keskin | çapraz sonu |
| 7 | 5.74 | Sağ | 21 | 0 | Keskin | çapraz başlangıcı |
| 8 | 6.15 | Sağ | 6 | 61 | Yay | iç basamak |
| 9 | 6.76 | Sol | 10 | 36 | Keskin | üst kenar sonu köşesi |
| 10 | 7.75 | Sol | 9 | 49 | Keskin | sol üst köşe (bitişten önce) |
| 11 | 8.15 | Sol | 15 | 23 | Keskin | zikzak çıkışı |
| 12 | 8.68 | Sağ | 15 | 89 | Yay | zikzak 3. köşe |
| 13 | 9.33 | Sol | 5 | 47 | Keskin | zikzak 2. köşe |
| 14 | 9.95 | Sağ | 11 | 59 | Yay | zikzak 1. köşe |
| 15 | 10.65 | Sol | 10 | 90 | Yay | zikzak girişi |
| 16 | 10.97 | Sol | 14 | 90 | Yay | sol kenar köşesi |
| 17 | 11.54 | Sol | 6 | 10 | Keskin | sol kenar köşesi |
| 18 | 12.00 | Sol | 12 | 82 | Yay | yuvarlak kare 3. köşe |
| 19 | 12.55 | Sol | 20 | 36 | Keskin | yuvarlak kare 2. köşe |
| 20 | 12.98 | Sol | 7 | 56 | Yay | yuvarlak kare 2. köşe |
| 21 | 13.57 | Sol | 10 | 90 | Yay | yuvarlak kare 1. köşe |
| 22 | 14.27 | Sağ | 19 | 54 | Yay | yuvarlak kare girişi |
| 23 | 14.82 | Sol | 20 | 69 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 15.19 | Sol | 21 | 10 | Keskin | sol alt yuvarlak köşe |
| 25 | 16.15 | Sol | 14 | 36 | Keskin | alt basamak |
| 26 | 16.81 | Sağ | 14 | 86 | Yay | kare çıkışı |
| 27 | 17.21 | Sağ | 10 | 90 | Yay | kare çıkışı |
| 28 | 17.69 | Sol | 10 | 90 | Yay | sağ kare 3. köşe |
| 29 | 18.22 | Sol | 10 | 79 | Yay | sağ kare 2. köşe |
| 30 | 18.68 | Sol | 14 | 54 | Yay | sağ kare 1. köşe |
| 31 | 19.18 | Sol | 10 | 90 | Yay | sağ kare 1. köşe |
| 32 | 19.74 | Sol | 10 | 90 | Yay | sağ kare girişi |
| 33 | 20.69 | Sol | 9 | 52 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.30 | 1.30 | Sol | 14 | altı | S viraj sonu | 1.30 sn dönüş başladı (okuma 14), 59° / 260 ms |
| 1.34 | 1.37 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.45 | 1.47 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.53 | 1.53 | Sol | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.15 | 2.16 | Sağ | 9 | altı | S viraj 2 | 2.16 sn dönüş başladı (okuma 9), 56° / 250 ms |
| 2.20 | 2.31 | Sağ | 13 | altı | S viraj 2 | Yeni dönüş yok |
| 2.38 | 2.38 | Sağ | 32 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.59 | 2.60 | Sağ | 17 | altı | S viraj 1 | 2.60 sn dönüş başladı (okuma 17), 47° / 194 ms |
| 2.78 | 2.78 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.48 | 3.48 | Sol | 18 | altı | kesikli bölümün alt köşesi | 3.48 sn dönüş başladı (okuma 18), 38° / 168 ms |
| 3.53 | 3.56 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.64 | 3.64 | Sol | 45 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.51 | 4.51 | Sol | 14 | altı | sağ üst yuvarlak köşe | 4.51 sn dönüş başladı (okuma 14), 58° / 264 ms |
| 4.55 | 4.68 | Sol | 13 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.74 | 4.75 | Sol | 16 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.06 | 5.06 | Sol | 14 | altı | çapraz sonu | 5.06 sn dönüş başladı (okuma 14), 30° / 148 ms, keskin köşe |
| 5.10 | 5.13 | Sol | 10 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.18 | 5.19 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.74 | 5.74 | Sağ | 21 | altı | çapraz başlangıcı | 5.74 sn dönüş başladı (okuma 21), 30° / 150 ms, keskin köşe |
| 5.78 | 5.81 | Sağ | 9 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 5.86 | 5.86 | Sağ | 28 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.18 | 6.18 | Sağ | 62 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 6.36 | 6.36 | Sağ | 27 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.40 | 6.40 | Sağ | 62 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.76 | 6.76 | Sol | 10 | altı | üst kenar sonu köşesi | 6.76 sn dönüş başladı (okuma 10), 48° / 232 ms, keskin köşe |
| 6.79 | 6.79 | Sol | 58 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 6.92 | 6.93 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 6.97 | 6.97 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.75 | 7.75 | Sol | 9 | altı | sol üst köşe (bitişten önce) | 7.75 sn dönüş başladı (okuma 9), 58° / 248 ms, keskin köşe |
| 7.78 | 7.78 | Sol | 61 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 7.93 | 7.94 | Sol | 10 | altı | zikzak çıkışı | Yeni dönüş yok |
| 7.98 | 7.98 | Sol | 61 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 8.14 | 8.15 | Sol | 15 | altı | zikzak çıkışı | 8.15 sn dönüş başladı (okuma 15), 23° / 118 ms, keskin köşe |
| 8.22 | 8.23 | Sol | 22 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.68 | 8.68 | Sağ | 15 | altı | zikzak 3. köşe | 8.68 sn dönüş başladı (okuma 15), 58° / 260 ms, keskin köşe |
| 8.70 | 8.71 | Sağ | 8 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 8.88 | 8.88 | Sağ | 15 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 8.92 | 8.92 | Sağ | 71 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.32 | 9.32 | Sol | 67 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 9.36 | 9.36 | Sol | 70 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 9.51 | 9.52 | Sol | 18 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.56 | 9.56 | Sol | 60 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.95 | 9.95 | Sağ | 11 | altı | zikzak 1. köşe | 9.95 sn dönüş başladı (okuma 11), 51° / 250 ms, keskin köşe |
| 9.98 | 9.98 | Sağ | 67 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 10.13 | 10.14 | Sağ | 15 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.18 | 10.18 | Sağ | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.65 | 10.65 | Sol | 10 | altı | zikzak girişi | 10.65 sn dönüş başladı (okuma 10), 24° / 146 ms, keskin köşe |
| 10.75 | 10.75 | Sol | 36 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 10.97 | 10.97 | Sol | 14 | altı | sol kenar köşesi | 10.97 sn dönüş başladı (okuma 14), 53° / 232 ms, keskin köşe |
| 11.00 | 11.00 | Sol | 28 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.14 | 11.14 | Sol | 36 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 11.18 | 11.18 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.53 | 11.53 | Sol | 72 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.55 | 11.55 | Sağ | 45 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.57 | 11.57 | Sol | 69 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.99 | 12.00 | Sol | 12 | altı | yuvarlak kare 3. köşe | 12.00 sn dönüş başladı (okuma 12), 51° / 226 ms |
| 12.20 | 12.21 | Sol | 21 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.55 | 12.55 | Sol | 20 | altı | yuvarlak kare 2. köşe | 12.55 sn dönüş başladı (okuma 20), 42° / 176 ms |
| 12.71 | 12.72 | Sol | 12 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 12.97 | 12.97 | Sol | 43 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 13.09 | 13.16 | Sol | 13 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.24 | 13.24 | Sol | 39 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 13.57 | 13.57 | Sol | 10 | altı | yuvarlak kare 1. köşe | 13.57 sn dönüş başladı (okuma 10), 0° / 8 ms |
| 13.57 | 13.57 | Sağ | 10 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 13.59 | 13.59 | Sağ | 9 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 14.26 | 14.27 | Sağ | 19 | altı | yuvarlak kare girişi | 14.27 sn dönüş başladı (okuma 19), 51° / 226 ms |
| 14.33 | 14.40 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.47 | 14.47 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.81 | 14.82 | Sol | 20 | altı | sol alt yuvarlak köşe 2 | 14.82 sn dönüş başladı (okuma 20), 49° / 230 ms |
| 14.86 | 14.95 | Sol | 8 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 15.02 | 15.02 | Sol | 28 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 15.18 | 15.19 | Sol | 21 | altı | sol alt yuvarlak köşe | 15.19 sn dönüş başladı (okuma 21), 50° / 202 ms |
| 15.38 | 15.38 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.15 | 16.15 | Sol | 14 | altı | alt basamak | 16.15 sn dönüş başladı (okuma 14), 60° / 256 ms, keskin köşe |
| 16.18 | 16.18 | Sol | 54 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 16.34 | 16.35 | Sol | 10 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 16.38 | 16.38 | Sol | 10 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 16.81 | 16.81 | Sağ | 14 | altı | kare çıkışı | 16.81 sn dönüş başladı (okuma 14), 54° / 260 ms, keskin köşe |
| 16.84 | 16.84 | Sağ | 61 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 17.01 | 17.01 | Sağ | 21 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.05 | 17.05 | Sağ | 52 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.20 | 17.21 | Sağ | 10 | altı | kare çıkışı | 17.21 sn dönüş başladı (okuma 10), 2° / 32 ms, keskin köşe |
| 17.24 | 17.24 | Sol | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 17.24 | 17.25 | Sağ | 10 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 17.27 | 17.27 | Sol | 28 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 17.69 | 17.69 | Sol | 10 | altı | sağ kare 3. köşe | 17.69 sn dönüş başladı (okuma 10), 79° / 376 ms, keskin köşe |
| 17.71 | 17.71 | Sol | 10 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 17.95 | 17.95 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.00 | 18.00 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.22 | 18.22 | Sol | 10 | altı | sağ kare 2. köşe | 18.22 sn dönüş başladı (okuma 10), 49° / 208 ms, keskin köşe |
| 18.25 | 18.25 | Sol | 36 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.36 | 18.37 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.41 | 18.41 | Sol | 54 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.68 | 18.68 | Sol | 14 | altı | sağ kare 1. köşe | 18.68 sn dönüş başladı (okuma 14), 67° / 274 ms, keskin köşe |
| 18.71 | 18.71 | Sol | 54 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 18.89 | 18.89 | Sol | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.93 | 18.93 | Sol | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.18 | 19.18 | Sol | 10 | altı | sağ kare 1. köşe | 19.18 sn dönüş başladı (okuma 10), 0° / 14 ms, keskin köşe |
| 19.19 | 19.19 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 19.20 | 19.20 | Sol | 10 | altı | sağ kare 1. köşe sonrası | Kavşak |
| 19.22 | 19.22 | Sağ | 45 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 19.74 | 19.74 | Sol | 10 | altı | sağ kare girişi | 19.74 sn dönüş başladı (okuma 10), 57° / 252 ms, keskin köşe |
| 19.76 | 19.76 | Sol | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 19.93 | 19.93 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 19.97 | 19.97 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.68 | 20.69 | Sol | 9 | altı | sağ alt yuvarlak köşe | 20.69 sn dönüş başladı (okuma 9), 59° / 272 ms |
| 20.73 | 20.77 | Sol | 27 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 20.85 | 20.87 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 20.93 | 20.93 | Sol | 36 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.2, 8 R90C 2.7, 7 L90C 3.5, 6 GAP 4.0, 5 L90C 4.6, 4 L60S 5.1, 3 R60S 5.8, 2 R90S 6.2, 1 L90S 6.8, 34 L90S 7.8, 33 L45S 8.2, 32 R90S 8.7, 31 L90S 9.4, 30 R90S 10.0, 29 L45S 10.7, 28 L90S 11.0, 27 X 11.7, 26 L90C 12.0, 25 L90C 12.6, 24 L90C 13.1, 23 X 13.8, 22 R90C 14.3, 21 L90C 14.8, 20 L90C 15.3, 19 L90S 16.2, 18 R90S 16.9, 17 X 17.5, 16 L90S 17.7, 15 L90S 18.2, 14 L90S 18.8, 13 X 19.4, 12 L90S 19.8, 11 L90C 20.7

Gorseller:
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8400_kart.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8400_donusler.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8400_genel.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8400_yon.png
