# Kosu analizi: 2026-11-28-pyb2-yay-64mm-v34-080-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2637 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 28.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 97, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: 27.53 sn.
Son durum: DUR. Donus 34 (kose 29, duzlukte duzeltme 2, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 11.7 sn. Ani teker komut degisimi 97 (3.4/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 15.2 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 23 X, 17.9 sn: K algisi VAR, donus [('SAG', 0)], yon degisimi -1 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 22.3 sn: K algisi yok, donus -, yon degisimi +7 -> duz gecti
- eleman 13 X, 25.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  780 |  0.9 /  0.2 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  702 | 12.0 /  3.1 |  3.3 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  697 | 15.9 /  3.4 |  4.0 | 0 |  97% | 1
 2 R90S  ->  1 L90S  |  316 |  597 |  7.9 /  2.4 |  0.0 | 0 |  89% | 1
 1 L90S  -> 34 L90S  |  616 |  715 |  8.9 /  1.9 |  4.1 | 1 |  98% | 1
33 L45S  -> 32 R90S  |  324 |  660 | 14.5 /  3.8 |  5.1 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  640 |  6.3 /  1.4 |  5.5 | 0 |  96% | 1
31 L90S  -> 30 R90S  |  316 |  601 | 15.2 /  3.6 |  5.8 | 0 |  71% | 1
30 R90S  -> 29 L45S  |  324 |  630 | 15.0 /  3.7 |  5.2 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  646 |  7.8 /  1.7 |  4.5 | 2 |  91% | 1
24 L90C  -> 23 X     |  280 |  634 | 14.9 /  4.5 |  0.0 | 2 |  91% | 1
23 X     -> 22 R90C  |  452 |  776 |  4.1 /  1.2 |  8.5 | 1 |  97% | 1
20 L90C  -> 19 L90S  |  540 |  704 | 11.6 /  2.5 |  4.9 | 3 |  91% | 1
19 L90S  -> 18 R90S  |  340 |  657 |  7.3 /  1.6 |  4.8 | 2 |  93% | 1
17 X     -> 16 L90S  |  292 |  752 |  0.6 /  0.2 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  625 | 10.3 /  2.8 |  0.0 | 3 |  87% | 1
13 X     -> 12 L90S  |  388 |  772 |  2.1 /  0.7 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  719 |  3.9 /  0.8 |  0.0 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  735 | 24.8 /  4.7 |  1.1 | 2 |  94% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.39 | SOL |  +90 |  426 | 10 L90C (+0) | kose | 32/97/93/100
  2.65 | SAG | -102 |  474 | 9 R90C (-59) | kose | 100/100/100/0
  3.44 | SAG |  -88 |  403 | 8 R90C (+20) | kose | 96/100/92/1
  4.65 | SOL | +113 |  508 | 7 L90C (-16) | kose | 6/100/100/97
  5.21 | SAG |  -33 |  170 | 6 GAP (-68) | duzeltme | 96/100/100/14
  6.01 | SOL |  +93 |  419 | 5 L90C (-46) | kose | 20/100/100/98
  6.72 | SOL |  +62 |  325 | 4 L60S (-47) | kose | 11/95/64/87
  7.55 | SAG |  -62 |  315 | 3 R60S (-67) | kose | 98/100/100/3
  8.24 | SAG |  -85 |  379 | 2 R90S (+4) | kose | 93/52/22/35
  8.96 | SOL |  +86 |  374 | 1 L90S (-68) | kose | 35/44/99/94
 10.16 | SOL | +139 |  544 | 34 L90S (-64) | kose | 28/76/97/89
 11.21 | SAG |  -86 |  373 | 32 R90S (-23) | kose | 95/99/13/27
 12.01 | SOL |  +94 |  405 | 31 L90S (-61) | kose | 18/57/99/91
 12.75 | SAG | -106 |  432 | 30 R90S (-123) | kose | 98/100/27/0
 13.70 | SOL |  +61 |  333 | 29 L45S (-28) | kose | 3/100/100/100
 14.37 | SOL |  +81 |  365 | 28 L90S (+8) | kose | 25/7/0/100
 15.00 | SOL |   +0 |   10 | 28 L90S (+206) | kose | 11/38/55/85
 15.55 | SOL |  +98 |  446 | 26 L90C (-42) | kose | 32/100/100/100
 16.33 | SOL |  +89 |  421 | 25 L90C (+0) | kose | 30/64/94/93
 17.08 | SOL |  +94 |  452 | 24 L90C (-18) | kose | 21/100/100/95
 17.87 | SAG |   +0 |   12 | 23 X (-73) | kavsakta | 90/77/82/27
 18.37 | SAG |  -98 |  445 | 22 R90C (-63) | kose | 100/100/100/1
 19.05 | SOL |  +97 |  473 | 21 L90C (-54) | kose | 31/72/97/83
 19.70 | SOL |  +86 |  464 | 20 L90C (+0) | kose | 27/88/90/85
 20.83 | SOL |  +88 |  379 | 19 L90S (-100) | kose | 15/2/92/96
 21.67 | SAG |  -92 |  396 | 18 R90S (-72) | kose | 97/62/71/9
 22.27 | SOL |   +2 |   29 | 17 X (-95) | kavsakta | 14/0/98/88
 22.81 | SOL |  +89 |  384 | 16 L90S (-11) | kose | 1/0/81/96
 23.50 | SOL |  +85 |  368 | 15 L90S (-53) | kose | 28/53/98/94
 24.20 | SOL |  +90 |  381 | 14 L90S (-59) | kose | 15/2/100/93
 24.90 | SAG |   +0 |    4 | 13 X (-115) | kavsakta | 70/52/70/29
 25.52 | SOL |  +87 |  366 | 12 L90S (-34) | kose | 0/2/100/91
 26.75 | SOL |  +94 |  426 | 11 L90C (-22) | kose | 0/100/100/100
 28.42 | SAG |   -0 |   17 | - | duzeltme | 51/51/40/34

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.39 | Sol | 32 | 97 | Yay | S viraj sonu |
| 2 | 2.65 | Sağ | 0 | 100 | Yay | S viraj 2 |
| 3 | 3.44 | Sağ | 1 | 92 | Yay | S viraj 1 |
| 4 | 4.65 | Sol | 6 | 100 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.21 | Sağ | 14 | 100 | Yay | kesikli bölüm |
| 6 | 6.01 | Sol | 20 | 100 | Yay | sağ üst yuvarlak köşe |
| 7 | 6.72 | Sol | 11 | 95 | Yay | çapraz sonu |
| 8 | 7.55 | Sağ | 3 | 100 | Yay | çapraz başlangıcı |
| 9 | 8.24 | Sağ | 35 | 22 | Keskin | iç basamak |
| 10 | 8.96 | Sol | 35 | 44 | Keskin | üst kenar sonu köşesi |
| 11 | 10.16 | Sol | 28 | 76 | Yay | sol üst köşe (bitişten önce) |
| 12 | 11.21 | Sağ | 27 | 13 | Keskin | zikzak 3. köşe |
| 13 | 12.01 | Sol | 18 | 57 | Yay | zikzak 2. köşe |
| 14 | 12.75 | Sağ | 0 | 27 | Keskin | zikzak 1. köşe |
| 15 | 13.70 | Sol | 3 | 100 | Yay | zikzak girişi |
| 16 | 14.37 | Sol | 25 | 7 | Keskin | sol kenar köşesi |
| 17 | 15.00 | Sol | 11 | 38 | Keskin | sol kenar köşesi |
| 18 | 15.55 | Sol | 32 | 100 | Yay | yuvarlak kare 3. köşe |
| 19 | 16.33 | Sol | 30 | 64 | Yay | yuvarlak kare 2. köşe |
| 20 | 17.08 | Sol | 21 | 100 | Yay | yuvarlak kare 1. köşe |
| 21 | 17.87 | Sağ | 27 | 82 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 18.37 | Sağ | 1 | 100 | Yay | yuvarlak kare girişi |
| 23 | 19.05 | Sol | 31 | 72 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 19.70 | Sol | 27 | 88 | Yay | sol alt yuvarlak köşe |
| 25 | 20.83 | Sol | 15 | 2 | Keskin | alt basamak |
| 26 | 21.67 | Sağ | 9 | 71 | Yay | kare çıkışı |
| 27 | 22.27 | Sol | 14 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 22.81 | Sol | 1 | 0 | Keskin | sağ kare 3. köşe |
| 29 | 23.50 | Sol | 28 | 53 | Yay | sağ kare 2. köşe |
| 30 | 24.20 | Sol | 15 | 2 | Keskin | sağ kare 1. köşe |
| 31 | 24.90 | Sağ | 29 | 70 | Yay | sağ kare kavşağı (1. geçiş) |
| 32 | 25.52 | Sol | 0 | 2 | Keskin | sağ kare girişi |
| 33 | 26.75 | Sol | 0 | 100 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.32 | 1.32 | Sol | 66 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.39 | 1.39 | Sol | 32 | altı | S viraj sonu | 1.39 sn dönüş başladı (okuma 32), 90° / 426 ms |
| 1.42 | 1.42 | Sol | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.54 | 1.55 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.57 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.71 | 1.72 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.64 | 2.64 | Sağ | 44 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.66 | 2.66 | Sağ | 14 | altı | S viraj 2 | Yeni dönüş yok |
| 2.77 | 2.78 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.00 | 3.01 | Sağ | 26 | altı | S viraj 1 | Yeni dönüş yok |
| 3.03 | 3.03 | Sağ | 44 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.43 | 3.43 | Sağ | 51 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.46 | 3.46 | Sağ | 38 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.73 | 3.73 | Sağ | 13 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.77 | 3.77 | Sağ | 51 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.58 | 4.60 | Sol | 69 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.64 | 4.64 | Sol | 71 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.68 | 4.68 | Sol | 59 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.99 | 4.99 | Sol | 69 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.18 | 5.18 | Sağ | 52 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.20 | 5.22 | Sağ | 14 | altı | kesikli bölüm | 5.21 sn dönüş başladı (okuma 14), 33° / 170 ms |
| 5.29 | 5.30 | Sağ | 14 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.32 | 5.32 | Sağ | 70 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.40 | 5.41 | Sol | 55 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.00 | 6.01 | Sol | 20 | altı | sağ üst yuvarlak köşe | 6.01 sn dönüş başladı (okuma 20), 93° / 419 ms |
| 6.03 | 6.03 | Sol | 35 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.33 | 6.33 | Sol | 19 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.36 | 6.36 | Sol | 44 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 6.72 | 6.72 | Sol | 11 | altı | çapraz sonu | 6.72 sn dönüş başladı (okuma 11), 62° / 325 ms, keskin köşe |
| 6.75 | 6.76 | Sol | 24 | altı | çapraz sonu | Yeni dönüş yok |
| 6.96 | 6.96 | Sol | 29 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.98 | 6.99 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.54 | 7.54 | Sağ | 48 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.57 | 7.58 | Sağ | 12 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.78 | 7.79 | Sağ | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.24 | 8.24 | Sağ | 35 | üstü veya eşit | iç basamak | 8.24 sn dönüş başladı (okuma 35), 85° / 379 ms, keskin köşe |
| 8.27 | 8.27 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.52 | 8.52 | Sağ | 51 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.55 | 8.55 | Sağ | 33 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.96 | 8.96 | Sol | 35 | üstü veya eşit | üst kenar sonu köşesi | 8.96 sn dönüş başladı (okuma 35), 86° / 374 ms, keskin köşe |
| 8.99 | 8.99 | Sol | 64 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.24 | 9.24 | Sol | 46 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.27 | 9.27 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.10 | 10.12 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.16 | 10.16 | Sol | 28 | altı | sol üst köşe (bitişten önce) | 10.16 sn dönüş başladı (okuma 28), 139° / 544 ms, keskin köşe |
| 10.19 | 10.19 | Sol | 26 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.63 | 10.63 | Sol | 50 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.65 | 10.65 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.13 | 11.15 | Sağ | 67 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.21 | 11.21 | Sağ | 27 | altı | zikzak 3. köşe | 11.21 sn dönüş başladı (okuma 27), 86° / 373 ms, keskin köşe |
| 11.23 | 11.23 | Sağ | 35 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.49 | 11.49 | Sağ | 34 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.52 | 11.52 | Sağ | 52 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.01 | 12.01 | Sol | 18 | altı | zikzak 2. köşe | 12.01 sn dönüş başladı (okuma 18), 94° / 405 ms, keskin köşe |
| 12.03 | 12.03 | Sol | 37 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.35 | 12.35 | Sol | 43 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.64 | 12.69 | Sağ | 56 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.74 | 12.74 | Sağ | 47 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.77 | 12.77 | Sağ | 56 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.09 | 13.09 | Sağ | 67 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.12 | 13.12 | Sağ | 52 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.35 | 13.36 | Sol | 66 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.60 | 13.61 | Sol | 63 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.62 | 13.62 | Sağ | 69 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.69 | 13.69 | Sol | 39 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.72 | 13.73 | Sol | 15 | altı | zikzak girişi | Yeni dönüş yok |
| 13.80 | 13.81 | Sağ | 52 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.81 | 13.81 | Sol | 69 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.93 | 13.95 | Sol | 9 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.97 | 13.98 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.37 | 14.37 | Sol | 25 | altı | sol kenar köşesi | 14.37 sn dönüş başladı (okuma 25), 81° / 365 ms, keskin köşe |
| 14.39 | 14.39 | Sol | 41 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.64 | 14.64 | Sol | 55 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.98 | 15.00 | Sol | 11 | altı | sol kenar köşesi | 15.00 sn dönüş başladı (okuma 11), 0° / 10 ms, keskin köşe |
| 15.02 | 15.03 | Sol | 18 | altı | sol kenar köşesi sonrası | Kavşak |
| 15.03 | 15.03 | Sağ | 54 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.55 | 15.55 | Sol | 32 | altı | yuvarlak kare 3. köşe | 15.55 sn dönüş başladı (okuma 32), 98° / 446 ms |
| 15.57 | 15.57 | Sol | 37 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.89 | 15.89 | Sol | 49 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.92 | 15.92 | Sol | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.23 | 16.27 | Sol | 63 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.33 | 16.33 | Sol | 30 | altı | yuvarlak kare 2. köşe | 16.33 sn dönüş başladı (okuma 30), 89° / 421 ms |
| 16.35 | 16.36 | Sol | 13 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.38 | 16.38 | Sağ | 62 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.64 | 16.65 | Sol | 9 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.67 | 16.68 | Sol | 11 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.86 | 16.86 | Sağ | 73 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.01 | 17.04 | Sol | 63 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.07 | 17.08 | Sol | 21 | altı | yuvarlak kare 1. köşe | 17.08 sn dönüş başladı (okuma 21), 94° / 452 ms |
| 17.23 | 17.23 | Sağ | 70 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.43 | 17.44 | Sol | 8 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.46 | 17.47 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.87 | 17.87 | Sağ | 27 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.87 sn dönüş başladı (okuma 27), 0° / 12 ms |
| 17.89 | 17.89 | Sağ | 31 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 17.89 | 17.90 | Sol | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.31 | 18.31 | Sağ | 73 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.36 | 18.36 | Sağ | 62 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.39 | 18.39 | Sağ | 50 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.71 | 18.72 | Sağ | 30 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.75 | 18.75 | Sağ | 73 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.94 | 18.95 | Sol | 65 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.05 | 19.05 | Sol | 31 | altı | sol alt yuvarlak köşe 2 | 19.05 sn dönüş başladı (okuma 31), 97° / 473 ms |
| 19.09 | 19.09 | Sol | 29 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.42 | 19.42 | Sol | 33 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.45 | 19.48 | Sol | 10 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.70 | 19.70 | Sol | 27 | altı | sol alt yuvarlak köşe | 19.70 sn dönüş başladı (okuma 27), 86° / 464 ms |
| 19.73 | 19.73 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.06 | 20.06 | Sol | 19 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.09 | 20.10 | Sol | 14 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.83 | 20.83 | Sol | 15 | altı | alt basamak | 20.83 sn dönüş başladı (okuma 15), 88° / 379 ms, keskin köşe |
| 20.85 | 20.85 | Sol | 42 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 21.11 | 21.11 | Sol | 46 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.14 | 21.14 | Sol | 24 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.67 | 21.67 | Sağ | 9 | altı | kare çıkışı | 21.67 sn dönüş başladı (okuma 9), 92° / 396 ms, keskin köşe |
| 21.69 | 21.69 | Sağ | 58 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.97 | 21.97 | Sağ | 47 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.99 | 21.99 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.26 | 22.27 | Sol | 14 | altı | sağ kare kavşağı (2. geçiş) | 22.27 sn dönüş başladı (okuma 14), 2° / 29 ms |
| 22.29 | 22.30 | Sağ | 24 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.30 | 22.31 | Sol | 16 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.34 | 22.34 | Sağ | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.80 | 22.80 | Sol | 65 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 22.83 | 22.83 | Sol | 68 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.10 | 23.10 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.13 | 23.14 | Sol | 25 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.50 | 23.50 | Sol | 28 | altı | sağ kare 2. köşe | 23.50 sn dönüş başladı (okuma 28), 85° / 368 ms, keskin köşe |
| 23.52 | 23.53 | Sol | 8 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 23.78 | 23.80 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.20 | 24.20 | Sol | 15 | altı | sağ kare 1. köşe | 24.20 sn dönüş başladı (okuma 15), 90° / 381 ms, keskin köşe |
| 24.23 | 24.23 | Sol | 28 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 24.49 | 24.49 | Sol | 50 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.52 | 24.52 | Sol | 27 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.89 | 24.91 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.90 | 24.92 | Sağ | 20 | altı | sağ kare kavşağı (1. geçiş) | 24.90 sn dönüş başladı (okuma 29), 0° / 4 ms |
| 24.93 | 24.93 | Sol | 43 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.96 | 24.98 | Sol | 60 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.52 | 25.52 | Sol | 59 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 25.54 | 25.54 | Sol | 12 | altı | sağ kare girişi | Yeni dönüş yok |
| 25.80 | 25.80 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.83 | 25.83 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.69 | 26.71 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.74 | 26.74 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.77 | 26.77 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 27.08 | 27.08 | Sol | 22 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.10 | 27.11 | Sol | 8 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 28.40 | 28.44 | Sağ | 14 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 28.42 sn dönüş başladı (okuma 34), 0° / 17 ms |
| 28.41 | 28.45 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.7, 8 R90C 3.3, 7 L90C 4.7, 6 GAP 5.4, 5 L90C 6.1, 4 L60S 6.8, 3 R60S 7.7, 2 R90S 8.2, 1 L90S 9.1, 34 L90S 10.3, 33 L45S 10.6, 32 R90S 11.3, 31 L90S 12.1, 30 R90S 12.9, 29 L45S 13.8, 28 L90S 14.3, 27 X 15.3, 26 L90C 15.6, 25 L90C 16.3, 24 L90C 17.1, 23 X 18.0, 22 R90C 18.5, 21 L90C 19.2, 20 L90C 19.7, 19 L90S 20.9, 18 R90S 21.8, 17 X 22.4, 16 L90S 22.8, 15 L90S 23.6, 14 L90S 24.3, 13 X 25.1, 12 L90S 25.6, 11 L90C 26.8

Gorseller:
- docs/analiz/pyb2_yay_64mm_v34_080_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v34-080-ccw-kosu1_kart.png
- docs/analiz/pyb2_yay_64mm_v34_080_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v34-080-ccw-kosu1_donusler.png
- docs/analiz/pyb2_yay_64mm_v34_080_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v34-080-ccw-kosu1_genel.png
- docs/analiz/pyb2_yay_64mm_v34_080_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v34-080-ccw-kosu1_yon.png
