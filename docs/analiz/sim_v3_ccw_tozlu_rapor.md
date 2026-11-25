# Kosu analizi: sim_v3_ccw_tozlu

Kaynak: YOGUN bellek kaydi (2455 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 24.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 85 mm, ic +-12, dis +-36. Beyaz 90, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 23.98 sn.
Son durum: T. Donus 15 (kose 15, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 5.4 sn. Ani teker komut degisimi 290 (11.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.3 sn: K algisi yok, donus -, yon degisimi +13 -> duz gecti
- eleman 23 X, 15.5 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti
- eleman 17 X, 19.6 sn: K algisi yok, donus -, yon degisimi +7 -> duz gecti
- eleman 13 X, 21.9 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  803 |  9.1 /  2.6 |  3.7 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  775 |  5.2 /  1.9 |  3.6 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  729 |  8.7 /  2.7 |  3.9 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  667 |  8.6 /  2.4 | 12.2 | 1 |  96% | 1
 1 L90S  -> 34 L90S  |  616 |  639 | 29.4 /  9.8 |  4.5 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  726 |  6.5 /  2.1 |  5.1 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  668 | 13.4 /  4.6 |  7.9 | 1 |  86% | 0
31 L90S  -> 30 R90S  |  316 |  712 |  5.4 /  1.8 |  5.4 | 2 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  623 | 14.0 /  4.0 | 12.3 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  588 | 28.8 /  9.9 |  4.7 | 2 |  97% | 0
24 L90C  -> 23 X     |  280 |  772 |  7.2 /  2.1 |  6.4 | 2 |  95% | 0
23 X     -> 22 R90C  |  452 |  797 |  5.8 /  1.9 |  3.7 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  772 |  5.7 /  2.1 |  2.6 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  574 | 17.6 /  5.5 | 12.3 | 1 |  83% | 0
17 X     -> 16 L90S  |  292 |  792 |  3.1 /  1.0 | 10.5 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  568 | 20.1 /  6.8 |  6.3 | 3 |  97% | 0
13 X     -> 12 L90S  |  388 |  783 |  5.8 /  1.8 |  5.6 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  663 | 24.1 /  9.4 |  3.0 | 2 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  778 |  3.4 /  1.3 |  0.0 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  5.64 | SOL |  +46 |  204 | 4 L60S (-45) | kose | 72/90/90/90
  6.45 | SAG |  -32 |  138 | 3 R60S (+13) | kose | 90/90/90/73
  6.92 | SAG |  -86 |  402 | 2 R90S (-11) | kose | 90/83/67/90
  7.62 | SOL | +105 |  468 | 1 L90S (-83) | kose | 90/76/90/90
  8.90 | SOL |  +83 |  382 | 34 L90S (+2) | kose | 90/69/90/90
  9.95 | SAG |  -89 |  410 | 32 R90S (+12) | kose | 90/90/68/90
 11.38 | SAG |  -90 |  414 | 30 R90S (-8) | kose | 90/89/79/90
 12.51 | SOL |  +93 |  422 | 28 L90S (-2) | kose | 90/79/83/90
 16.77 | SOL |  +89 |  418 | 21 L90C (+23) | kose | 72/90/90/90
 18.24 | SOL |  +95 |  432 | 19 L90S (-13) | kose | 90/79/86/90
 19.10 | SAG |  -59 |  268 | 18 R90S (+26) | kose | 90/90/68/79
 19.98 | SOL |  +85 |  390 | 16 L90S (-1) | kose | 90/79/90/90
 20.60 | SOL |  +70 |  338 | 15 L90S (+15) | kose | 90/79/90/90
 21.17 | SOL |  +75 |  364 | 14 L90S (+9) | kose | 90/79/90/90
 22.40 | SOL |  +86 |  396 | 12 L90S (-3) | kose | 90/79/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 15 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 5.64 | Sol | 72 | 90 | Yay | çapraz sonu |
| 2 | 6.45 | Sağ | 73 | 90 | Yay | çapraz başlangıcı |
| 3 | 6.92 | Sağ | 90 | 67 | Yay | iç basamak |
| 4 | 7.62 | Sol | 90 | 76 | Yay | üst kenar sonu köşesi |
| 5 | 8.90 | Sol | 90 | 69 | Yay | sol üst köşe (bitişten önce) |
| 6 | 9.95 | Sağ | 90 | 68 | Yay | zikzak 3. köşe |
| 7 | 11.38 | Sağ | 90 | 79 | Yay | zikzak 1. köşe |
| 8 | 12.51 | Sol | 90 | 79 | Yay | sol kenar köşesi |
| 9 | 16.77 | Sol | 72 | 90 | Yay | sol alt yuvarlak köşe 2 |
| 10 | 18.24 | Sol | 90 | 79 | Yay | alt basamak |
| 11 | 19.10 | Sağ | 79 | 68 | Yay | kare çıkışı |
| 12 | 19.98 | Sol | 90 | 79 | Yay | sağ kare 3. köşe |
| 13 | 20.60 | Sol | 90 | 79 | Yay | sağ kare 2. köşe |
| 14 | 21.17 | Sol | 90 | 79 | Yay | sağ kare 1. köşe |
| 15 | 22.40 | Sol | 90 | 79 | Yay | sağ kare girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.34 | 1.34 | Sol | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.41 | 1.41 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.52 | 1.53 | Sol | 34 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.24 | 2.24 | Sağ | 37 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.30 | 2.33 | Sağ | 8 | altı | S viraj 2 | Yeni dönüş yok |
| 2.42 | 2.44 | Sağ | 13 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.67 | 2.68 | Sağ | 37 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.78 | 2.80 | Sağ | 8 | altı | S viraj 1 | Yeni dönüş yok |
| 2.91 | 2.93 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 2.97 | 2.99 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.67 | 3.67 | Sol | 52 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 3.84 | 3.86 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.17 | 4.23 | Sol | 14 | altı | kesikli bölüm | Yeni dönüş yok |
| 4.44 | 4.51 | Sağ | 11 | altı | kesikli bölüm | Yeni dönüş yok |
| 4.73 | 4.80 | Sol | 27 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.04 | 5.05 | Sol | 9 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.18 | 5.20 | Sol | 8 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.59 | 5.59 | Sol | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 5.62 | 5.64 | Sol | 12 | altı | çapraz sonu | 5.64 sn dönüş başladı (okuma 72), 46° / 204 ms, keskin köşe |
| 5.73 | 5.76 | Sol | 12 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 19 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.37 | 6.37 | Sağ | 29 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.41 | 6.45 | Sağ | 9 | altı | çapraz başlangıcı | 6.45 sn dönüş başladı (okuma 73), 32° / 138 ms, keskin köşe |
| 6.47 | 6.51 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.57 | 6.58 | Sağ | 29 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.87 | 6.87 | Sağ | 27 | altı | iç basamak | Yeni dönüş yok |
| 6.90 | 6.90 | Sağ | 45 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.22 | 7.23 | Sağ | 22 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.29 | 7.30 | Sağ | 17 | altı | iç basamak sonrası | Yeni dönüş yok |
| 7.59 | 7.59 | Sol | 51 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.01 | 8.02 | Sol | 9 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 8.06 | 8.07 | Sol | 11 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 8.20 | 8.27 | Sağ | 9 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 8.85 | 8.85 | Sol | 70 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.88 | 8.88 | Sol | 16 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.18 | 9.19 | Sol | 33 | altı | zikzak çıkışı | Yeni dönüş yok |
| 9.36 | 9.37 | Sol | 32 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.90 | 9.90 | Sağ | 68 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.93 | 9.93 | Sağ | 35 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.27 | 10.28 | Sağ | 12 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.33 | 10.34 | Sağ | 15 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 10.56 | 10.62 | Sol | 39 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 10.69 | 10.77 | Sol | 15 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.85 | 10.87 | Sol | 11 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.70 | 11.71 | Sağ | 28 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.77 | 11.78 | Sağ | 32 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 11.97 | 12.03 | Sol | 43 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.07 | 12.14 | Sol | 11 | altı | zikzak girişi | Yeni dönüş yok |
| 12.45 | 12.45 | Sol | 29 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.48 | 12.48 | Sol | 29 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.84 | 12.85 | Sol | 29 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.91 | 12.91 | Sol | 36 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.11 | 13.19 | Sağ | 27 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.20 | 13.21 | Sol | 27 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 13.24 | 13.24 | Sol | 28 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.24 | 13.25 | Sağ | 20 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.38 | 13.44 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.74 | 13.74 | Sol | 56 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 13.90 | 13.91 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.28 | 14.28 | Sol | 54 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.43 | 14.44 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.61 | 14.66 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.84 | 14.85 | Sol | 10 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.00 | 15.01 | Sol | 31 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.44 | 15.44 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 15.46 | 15.46 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.46 | 15.46 | Sol | 51 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.11 | 16.11 | Sağ | 49 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.28 | 16.30 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.75 | 16.77 | Sol | 8 | altı | sol alt yuvarlak köşe 2 | 16.77 sn dönüş başladı (okuma 72), 89° / 418 ms |
| 16.96 | 16.99 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.20 | 17.22 | Sol | 19 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.33 | 17.35 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.40 | 17.42 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.19 | 18.19 | Sol | 36 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.22 | 18.22 | Sol | 54 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.59 | 18.60 | Sol | 11 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.65 | 18.65 | Sol | 36 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 18.81 | 18.87 | Sağ | 14 | altı | kare çıkışı | Yeni dönüş yok |
| 19.02 | 19.02 | Sağ | 68 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.07 | 19.08 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.23 | 19.26 | Sağ | 11 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.35 | 19.37 | Sağ | 22 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.47 | 19.47 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.48 | 19.49 | Sağ | 11 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 19.51 | 19.51 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.52 | 19.52 | Sağ | 29 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.94 | 19.94 | Sol | 11 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 19.97 | 19.97 | Sol | 61 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 20.28 | 20.28 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.34 | 20.35 | Sol | 11 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 20.59 | 20.59 | Sol | 54 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.81 | 20.83 | Sol | 11 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.91 | 20.93 | Sol | 22 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.12 | 21.12 | Sol | 54 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 21.16 | 21.16 | Sol | 54 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.39 | 21.41 | Sol | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.50 | 21.53 | Sol | 11 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 21.72 | 21.72 | Sağ | 54 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 21.76 | 21.76 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 21.77 | 21.77 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.79 | 21.79 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.36 | 22.36 | Sol | 11 | altı | sağ kare girişi | Yeni dönüş yok |
| 22.39 | 22.39 | Sol | 61 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.70 | 22.71 | Sol | 29 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.77 | 22.78 | Sol | 29 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 23.02 | 23.08 | Sağ | 36 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 23.38 | 23.39 | Sol | 30 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 23.51 | 23.52 | Sol | 29 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 23.65 | 23.71 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.3, 8 R90C 2.8, 7 L90C 3.7, 6 GAP 4.6, 5 L90C 5.0, 4 L60S 5.7, 3 R60S 6.4, 2 R90S 7.0, 1 L90S 7.7, 34 L90S 8.9, 33 L45S 9.3, 32 R90S 9.9, 31 L90S 10.7, 30 R90S 11.4, 29 L45S 12.1, 28 L90S 12.5, 27 X 13.5, 26 L90C 13.7, 25 L90C 14.3, 24 L90C 14.8, 23 X 15.6, 22 R90C 16.1, 21 L90C 16.7, 20 L90C 17.2, 19 L90S 18.3, 18 R90S 19.0, 17 X 19.7, 16 L90S 20.0, 15 L90S 20.6, 14 L90S 21.2, 13 X 22.0, 12 L90S 22.4, 11 L90C 23.5

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_tozlu_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_tozlu_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_tozlu_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_tozlu_yon.png
