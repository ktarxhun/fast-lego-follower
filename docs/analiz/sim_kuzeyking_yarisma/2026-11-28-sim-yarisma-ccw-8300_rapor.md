# Kosu analizi: 2026-11-28-sim-yarisma-ccw-8300

Kaynak: YOGUN bellek kaydi (2294 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 22.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 2.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 22.26 sn.
Son durum: T. Donus 32 (kose 32, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.3 sn. Ani teker komut degisimi 127 (5.6/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 12.2 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 14.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 17 X, 17.9 sn: K algisi VAR, donus -, yon degisimi -6 -> duz gecti
- eleman 13 X, 20.3 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  806 |  4.9 /  1.6 |  3.5 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  823 |  5.0 /  1.5 |  4.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  804 |  4.8 /  1.3 |  4.8 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  667 |  1.7 /  0.6 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  776 |  5.4 /  1.9 |  2.5 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  794 |  4.7 /  1.4 |  0.0 | 0 |  95% | 1
32 R90S  -> 31 L90S  |  316 |  650 |  3.1 /  1.1 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  718 |  0.6 /  0.2 |  0.0 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  700 |  3.8 /  1.3 |  7.9 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  736 |  2.4 /  0.7 |  0.0 | 2 |  90% | 1
24 L90C  -> 23 X     |  280 |  746 |  5.3 /  1.6 | 10.6 | 1 |  73% | 1
23 X     -> 22 R90C  |  452 |  802 |  5.6 /  2.1 |  3.1 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  824 |  5.8 /  1.8 |  3.3 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  654 |  5.9 /  1.9 | 11.8 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  805 |  1.7 /  0.5 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  745 |  0.9 /  0.3 |  0.0 | 2 |  83% | 1
13 X     -> 12 L90S  |  388 |  833 |  2.8 /  0.9 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  732 |  7.2 /  2.4 |  6.7 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  824 |  5.5 /  1.9 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.32 | SOL |  +67 |  316 | 10 L90C (-8) | kose | 17/50/90/90
  2.22 | SAG |  -65 |  312 | 9 R90C (-42) | kose | 90/90/56/16
  2.69 | SAG |  -68 |  318 | 8 R90C (-67) | kose | 90/90/13/22
  3.59 | SOL |  +66 |  316 | 7 L90C (-24) | kose | 20/47/90/90
  4.68 | SOL |  +66 |  318 | 5 L90C (-17) | kose | 29/35/90/90
  5.27 | SOL |  +38 |  204 | 4 L60S (-95) | kose | 28/0/90/90
  5.96 | SAG |  -37 |  206 | 3 R60S (-34) | kose | 90/90/3/10
  6.38 | SAG |  -81 |  388 | 2 R90S (-122) | kose | 90/90/86/22
  7.05 | SOL |  +72 |  346 | 1 L90S (-34) | kose | 10/90/90/90
  8.08 | SOL | +104 |  492 | 34 L90S (-43) | kose | 10/86/61/90
  9.02 | SAG |  -78 |  380 | 32 R90S (-98) | kose | 90/90/79/18
  9.68 | SOL |  +70 |  336 | 31 L90S (-23) | kose | 28/90/89/90
 10.31 | SAG |  -72 |  354 | 30 R90S (-36) | kose | 90/90/90/27
 11.05 | SOL |  +23 |  136 | 29 L45S (-12) | kose | 28/90/90/90
 11.34 | SOL |  +77 |  372 | 28 L90S (-100) | kose | 14/90/90/90
 11.98 | SOL |   -0 |   10 | 28 L90S (+217) | kose | 27/90/88/86
 12.39 | SOL |  +66 |  316 | 26 L90C (-20) | kose | 30/37/90/90
 12.97 | SOL |  +66 |  314 | 25 L90C (-66) | kose | 25/34/90/90
 13.47 | SOL |  +68 |  320 | 24 L90C (-77) | kose | 25/14/90/90
 14.08 | SOL |   +0 |   12 | 24 L90C (+268) | kose | 28/82/90/90
 14.78 | SAG |  -61 |  290 | 22 R90C (-11) | kose | 90/90/61/22
 15.38 | SOL |  +57 |  282 | 21 L90C (-8) | kose | 18/65/90/90
 15.77 | SOL |  +74 |  350 | 20 L90C (-78) | kose | 24/11/90/90
 16.76 | SOL |  +81 |  388 | 19 L90S (-42) | kose | 10/90/90/90
 17.47 | SAG |  -70 |  342 | 18 R90S (-27) | kose | 90/54/86/10
 17.85 | SAG |   -4 |   30 | 18 R90S (+75) | kose | 90/90/2/28
 18.33 | SOL |  +84 |  402 | 16 L90S (-43) | kose | 21/90/90/90
 18.96 | SOL |  +76 |  396 | 15 L90S (-124) | kose | 10/90/36/90
 19.54 | SOL |  +71 |  368 | 14 L90S (-30) | kose | 28/90/10/90
 20.10 | SOL |   +0 |    2 | 14 L90S (+162) | kose | 10/90/54/53
 20.63 | SOL |  +79 |  380 | 12 L90S (-45) | kose | 10/90/90/90
 21.62 | SOL |  +63 |  300 | 11 L90C (-11) | kose | 29/20/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.32 | Sol | 17 | 50 | Yay | S viraj sonu |
| 2 | 2.22 | Sağ | 16 | 56 | Yay | S viraj 2 |
| 3 | 2.69 | Sağ | 22 | 13 | Keskin | S viraj 1 |
| 4 | 3.59 | Sol | 20 | 47 | Keskin | kesikli bölümün alt köşesi |
| 5 | 4.68 | Sol | 29 | 35 | Keskin | sağ üst yuvarlak köşe |
| 6 | 5.27 | Sol | 28 | 0 | Keskin | çapraz sonu |
| 7 | 5.96 | Sağ | 10 | 3 | Keskin | çapraz başlangıcı |
| 8 | 6.38 | Sağ | 22 | 86 | Yay | iç basamak |
| 9 | 7.05 | Sol | 10 | 90 | Yay | üst kenar sonu köşesi |
| 10 | 8.08 | Sol | 10 | 86 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.02 | Sağ | 18 | 79 | Yay | zikzak 3. köşe |
| 12 | 9.68 | Sol | 28 | 90 | Yay | zikzak 2. köşe |
| 13 | 10.31 | Sağ | 27 | 90 | Yay | zikzak 1. köşe |
| 14 | 11.05 | Sol | 28 | 90 | Yay | zikzak girişi |
| 15 | 11.34 | Sol | 14 | 90 | Yay | sol kenar köşesi |
| 16 | 11.98 | Sol | 27 | 90 | Yay | sol kenar köşesi |
| 17 | 12.39 | Sol | 30 | 37 | Keskin | yuvarlak kare 3. köşe |
| 18 | 12.97 | Sol | 25 | 34 | Keskin | yuvarlak kare 2. köşe |
| 19 | 13.47 | Sol | 25 | 14 | Keskin | yuvarlak kare 1. köşe |
| 20 | 14.08 | Sol | 28 | 82 | Yay | yuvarlak kare 1. köşe |
| 21 | 14.78 | Sağ | 22 | 61 | Yay | yuvarlak kare girişi |
| 22 | 15.38 | Sol | 18 | 65 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 15.77 | Sol | 24 | 11 | Keskin | sol alt yuvarlak köşe |
| 24 | 16.76 | Sol | 10 | 90 | Yay | alt basamak |
| 25 | 17.47 | Sağ | 10 | 86 | Yay | kare çıkışı |
| 26 | 17.85 | Sağ | 28 | 2 | Keskin | kare çıkışı |
| 27 | 18.33 | Sol | 21 | 90 | Yay | sağ kare 3. köşe |
| 28 | 18.96 | Sol | 10 | 90 | Yay | sağ kare 2. köşe |
| 29 | 19.54 | Sol | 28 | 90 | Yay | sağ kare 1. köşe |
| 30 | 20.10 | Sol | 10 | 90 | Yay | sağ kare 1. köşe |
| 31 | 20.63 | Sol | 10 | 90 | Yay | sağ kare girişi |
| 32 | 21.62 | Sol | 29 | 20 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.32 | 1.32 | Sol | 17 | altı | S viraj sonu | 1.32 sn dönüş başladı (okuma 17), 67° / 316 ms |
| 1.36 | 1.37 | Sol | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.52 | 1.54 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.59 | 1.60 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.21 | 2.22 | Sağ | 16 | altı | S viraj 2 | 2.22 sn dönüş başladı (okuma 16), 65° / 312 ms |
| 2.26 | 2.28 | Sağ | 18 | altı | S viraj 2 | Yeni dönüş yok |
| 2.42 | 2.43 | Sağ | 28 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.49 | 2.49 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.69 | 2.69 | Sağ | 22 | altı | S viraj 1 | 2.69 sn dönüş başladı (okuma 22), 68° / 318 ms |
| 2.76 | 2.80 | Sağ | 9 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 2.88 | 2.91 | Sağ | 10 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 2.97 | 2.97 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.59 | 3.59 | Sol | 20 | altı | kesikli bölümün alt köşesi | 3.59 sn dönüş başladı (okuma 20), 66° / 316 ms |
| 3.63 | 3.64 | Sol | 31 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.79 | 3.81 | Sol | 12 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.86 | 3.87 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.68 | 4.68 | Sol | 29 | altı | sağ üst yuvarlak köşe | 4.68 sn dönüş başladı (okuma 29), 66° / 318 ms |
| 4.72 | 4.73 | Sol | 28 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.89 | 4.90 | Sol | 27 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.96 | 4.96 | Sol | 44 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.26 | 5.27 | Sol | 28 | altı | çapraz sonu | 5.27 sn dönüş başladı (okuma 28), 38° / 204 ms, keskin köşe |
| 5.31 | 5.36 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.43 | 5.44 | Sol | 27 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.96 | 5.96 | Sağ | 10 | altı | çapraz başlangıcı | 5.96 sn dönüş başladı (okuma 10), 37° / 206 ms, keskin köşe |
| 5.99 | 6.06 | Sağ | 9 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.12 | 6.12 | Sağ | 28 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.38 | 6.38 | Sağ | 22 | altı | iç basamak | 6.38 sn dönüş başladı (okuma 22), 81° / 388 ms, keskin köşe |
| 6.41 | 6.41 | Sağ | 44 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 6.68 | 6.68 | Sağ | 27 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.72 | 6.73 | Sağ | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.05 | 7.05 | Sol | 10 | altı | üst kenar sonu köşesi | 7.05 sn dönüş başladı (okuma 10), 72° / 346 ms, keskin köşe |
| 7.08 | 7.08 | Sol | 49 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.30 | 7.31 | Sol | 9 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.35 | 7.35 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.08 | 8.08 | Sol | 10 | altı | sol üst köşe (bitişten önce) | 8.08 sn dönüş başladı (okuma 10), 104° / 492 ms, keskin köşe |
| 8.10 | 8.10 | Sol | 9 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.38 | 8.40 | Sol | 68 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 8.44 | 8.47 | Sol | 12 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.54 | 8.54 | Sol | 42 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.01 | 9.02 | Sağ | 18 | altı | zikzak 3. köşe | 9.02 sn dönüş başladı (okuma 18), 78° / 380 ms, keskin köşe |
| 9.05 | 9.05 | Sağ | 67 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.31 | 9.31 | Sağ | 46 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.36 | 9.36 | Sağ | 58 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.68 | 9.68 | Sol | 28 | altı | zikzak 2. köşe | 9.68 sn dönüş başladı (okuma 28), 70° / 336 ms, keskin köşe |
| 9.71 | 9.72 | Sol | 25 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 9.91 | 9.92 | Sol | 40 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.97 | 9.98 | Sol | 14 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.31 | 10.31 | Sağ | 27 | altı | zikzak 1. köşe | 10.31 sn dönüş başladı (okuma 27), 72° / 354 ms, keskin köşe |
| 10.34 | 10.34 | Sağ | 39 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 10.57 | 10.57 | Sağ | 46 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.62 | 10.62 | Sağ | 28 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.05 | 11.05 | Sol | 28 | altı | zikzak girişi | 11.05 sn dönüş başladı (okuma 28), 23° / 136 ms, keskin köşe |
| 11.13 | 11.13 | Sol | 28 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 11.34 | 11.34 | Sol | 14 | altı | sol kenar köşesi | 11.34 sn dönüş başladı (okuma 14), 77° / 372 ms, keskin köşe |
| 11.37 | 11.37 | Sol | 28 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.62 | 11.62 | Sol | 28 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.67 | 11.67 | Sol | 54 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.98 | 11.98 | Sol | 27 | altı | sol kenar köşesi | 11.98 sn dönüş başladı (okuma 27), 0° / 10 ms, keskin köşe |
| 12.01 | 12.01 | Sağ | 17 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.01 | 12.01 | Sol | 69 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.38 | 12.39 | Sol | 30 | altı | yuvarlak kare 3. köşe | 12.39 sn dönüş başladı (okuma 30), 66° / 316 ms |
| 12.43 | 12.45 | Sol | 21 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.60 | 12.61 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.66 | 12.67 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.96 | 12.97 | Sol | 25 | altı | yuvarlak kare 2. köşe | 12.97 sn dönüş başladı (okuma 25), 66° / 314 ms |
| 13.02 | 13.06 | Sol | 16 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 13.15 | 13.18 | Sol | 28 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.24 | 13.25 | Sol | 10 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.47 | 13.47 | Sol | 25 | altı | yuvarlak kare 1. köşe | 13.47 sn dönüş başladı (okuma 25), 68° / 320 ms |
| 13.54 | 13.58 | Sol | 12 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 13.66 | 13.69 | Sol | 18 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.75 | 13.76 | Sol | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 14.08 | 14.08 | Sol | 28 | altı | yuvarlak kare 1. köşe | 14.08 sn dönüş başladı (okuma 28), 0° / 12 ms |
| 14.09 | 14.09 | Sağ | 10 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 14.11 | 14.11 | Sağ | 18 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 14.78 | 14.78 | Sağ | 22 | altı | yuvarlak kare girişi | 14.78 sn dönüş başladı (okuma 22), 61° / 290 ms |
| 14.83 | 14.87 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.94 | 14.97 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.03 | 15.03 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.37 | 15.38 | Sol | 18 | altı | sol alt yuvarlak köşe 2 | 15.38 sn dönüş başladı (okuma 18), 57° / 282 ms |
| 15.42 | 15.45 | Sol | 21 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 15.54 | 15.56 | Sol | 18 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 15.62 | 15.63 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 15.77 | 15.77 | Sol | 24 | altı | sol alt yuvarlak köşe | 15.77 sn dönüş başladı (okuma 24), 74° / 350 ms |
| 15.86 | 15.90 | Sol | 12 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.00 | 16.02 | Sol | 9 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.08 | 16.08 | Sol | 28 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.76 | 16.76 | Sol | 10 | altı | alt basamak | 16.76 sn dönüş başladı (okuma 10), 81° / 388 ms, keskin köşe |
| 16.78 | 16.78 | Sol | 10 | altı | alt basamak | Yeni dönüş yok |
| 17.06 | 17.06 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 17.10 | 17.10 | Sol | 21 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 17.47 | 17.47 | Sağ | 10 | altı | kare çıkışı | 17.47 sn dönüş başladı (okuma 10), 70° / 342 ms, keskin köşe |
| 17.50 | 17.50 | Sağ | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 17.71 | 17.72 | Sağ | 28 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.77 | 17.77 | Sağ | 27 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.84 | 17.85 | Sağ | 28 | altı | kare çıkışı | 17.85 sn dönüş başladı (okuma 28), 4° / 30 ms, keskin köşe |
| 17.88 | 17.88 | Sol | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 17.90 | 17.91 | Sağ | 10 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 17.91 | 17.91 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.33 | 18.33 | Sol | 21 | altı | sağ kare 3. köşe | 18.33 sn dönüş başladı (okuma 21), 84° / 402 ms, keskin köşe |
| 18.64 | 18.65 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.69 | 18.69 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.96 | 18.96 | Sol | 10 | altı | sağ kare 2. köşe | 18.96 sn dönüş başladı (okuma 10), 76° / 396 ms, keskin köşe |
| 18.99 | 18.99 | Sol | 54 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 19.26 | 19.27 | Sol | 14 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 19.31 | 19.31 | Sol | 28 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 19.54 | 19.54 | Sol | 28 | altı | sağ kare 1. köşe | 19.54 sn dönüş başladı (okuma 28), 71° / 368 ms, keskin köşe |
| 19.57 | 19.57 | Sol | 21 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 19.81 | 19.82 | Sol | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.86 | 19.87 | Sol | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.10 | 20.10 | Sol | 10 | altı | sağ kare 1. köşe | 20.10 sn dönüş başladı (okuma 10), 0° / 2 ms, keskin köşe |
| 20.10 | 20.10 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 20.12 | 20.12 | Sol | 10 | altı | sağ kare 1. köşe sonrası | Kavşak |
| 20.13 | 20.13 | Sağ | 70 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 20.63 | 20.63 | Sol | 10 | altı | sağ kare girişi | 20.63 sn dönüş başladı (okuma 10), 79° / 380 ms, keskin köşe |
| 20.65 | 20.65 | Sol | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 20.92 | 20.92 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.97 | 20.97 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 21.62 | 21.62 | Sol | 29 | altı | sağ alt yuvarlak köşe | 21.62 sn dönüş başladı (okuma 29), 63° / 300 ms |
| 21.66 | 21.68 | Sol | 26 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.81 | 21.82 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.88 | 21.88 | Sol | 36 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.3, 8 R90C 2.8, 7 L90C 3.6, 6 GAP 4.2, 5 L90C 4.7, 4 L60S 5.3, 3 R60S 6.0, 2 R90S 6.5, 1 L90S 7.1, 34 L90S 8.2, 33 L45S 8.5, 32 R90S 9.1, 31 L90S 9.7, 30 R90S 10.4, 29 L45S 11.1, 28 L90S 11.4, 27 X 12.2, 26 L90C 12.4, 25 L90C 13.0, 24 L90C 13.5, 23 X 14.2, 22 R90C 14.8, 21 L90C 15.4, 20 L90C 15.9, 19 L90S 16.8, 18 R90S 17.5, 17 X 18.0, 16 L90S 18.4, 15 L90S 19.0, 14 L90S 19.6, 13 X 20.4, 12 L90S 20.7, 11 L90C 21.6

Gorseller:
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8300_kart.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8300_donusler.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8300_genel.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8300_yon.png
