# Kosu analizi: 2026-11-28-pyb2-yay-64mm-080-kosu1

Kaynak: YOGUN bellek kaydi (2429 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 28.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 98, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 4.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +8 derece (duzeltildi).
TUR SURESI: 27.45 sn.
Son durum: DUR. Donus 33 (kose 30, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 11.4 sn. Ani teker komut degisimi 97 (3.4/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 15.0 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 17.7 sn: K algisi VAR, donus [('SAG', 0)], yon degisimi -4 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 22.2 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi -0 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 24.8 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  747 |  1.2 /  0.4 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  742 |  2.7 /  0.8 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  636 | 17.6 /  4.5 |  5.2 | 0 |  96% | 1
 2 R90S  ->  1 L90S  |  316 |  607 | 11.0 /  2.9 |  7.4 | 0 |  79% | 1
 1 L90S  -> 34 L90S  |  616 |  707 |  6.7 /  1.8 |  2.1 | 1 |  98% | 1
33 L45S  -> 32 R90S  |  324 |  640 | 11.4 /  3.2 |  5.1 | 3 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  604 | 15.2 /  3.8 |  5.9 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  512 | 16.9 /  5.6 | 11.6 | 1 |  93% | 1
30 R90S  -> 29 L45S  |  324 |  616 | 16.2 /  4.3 |  5.1 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  639 |  8.8 /  2.0 |  4.7 | 0 |  89% | 1
24 L90C  -> 23 X     |  280 |  600 | 17.0 /  4.9 |  6.4 | 1 |  87% | 1
23 X     -> 22 R90C  |  452 |  768 |  2.3 /  0.6 |  4.3 | 1 |  96% | 1
20 L90C  -> 19 L90S  |  540 |  685 | 12.5 /  2.6 |  5.2 | 3 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  632 | 12.6 /  3.4 |  5.0 | 0 |  96% | 1
17 X     -> 16 L90S  |  292 |  683 |  0.4 /  0.1 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  621 |  9.9 /  2.6 |  0.0 | 3 |  91% | 1
13 X     -> 12 L90S  |  388 |  760 |  1.1 /  0.3 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  684 | 18.0 /  4.5 |  0.0 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  717 | 16.0 /  2.8 |  1.0 | 1 |  95% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.32 | SOL |  +93 |  443 | 10 L90C (+0) | kose | 4/95/96/98
  2.61 | SAG | -100 |  453 | 9 R90C (-24) | kose | 100/100/100/1
  3.40 | SAG |  -87 |  407 | 8 R90C (+20) | kose | 100/100/81/0
  4.64 | SOL |  +97 |  445 | 7 L90C (-57) | kose | 32/100/100/96
  5.87 | SOL |  +97 |  420 | 5 L90C (-36) | kose | 0/100/100/100
  6.68 | SOL |  +55 |  289 | 4 L60S (+5) | kose | 0/98/100/100
  7.40 | SAG |  -62 |  316 | 3 R60S (-66) | kose | 100/81/100/34
  8.11 | SAG |  -89 |  391 | 2 R90S (-4) | kose | 97/38/0/0
  8.83 | SOL |  +84 |  349 | 1 L90S (-136) | kose | 2/21/94/94
 10.02 | SOL | +139 |  540 | 34 L90S (-67) | kose | 35/69/99/93
 11.06 | SAG |  -91 |  387 | 32 R90S (-30) | kose | 100/81/56/3
 11.88 | SOL |  +90 |  385 | 31 L90S (-50) | kose | 1/4/96/100
 12.60 | SAG | -104 |  427 | 30 R90S (-68) | kose | 95/100/50/23
 13.54 | SOL |  +58 |  322 | 29 L45S (-28) | kose | 19/100/100/100
 14.21 | SOL |  +80 |  353 | 28 L90S (+16) | kose | 4/0/47/100
 14.82 | SOL |   +0 |    6 | 28 L90S (+204) | kose | 37/66/26/41
 15.38 | SOL |  +96 |  434 | 26 L90C (-52) | kose | 20/100/100/100
 16.17 | SOL |  +91 |  421 | 25 L90C (+0) | kose | 0/100/100/100
 16.93 | SOL |  +92 |  435 | 24 L90C (+12) | kose | 13/100/100/100
 17.70 | SAG |   -0 |    8 | 23 X (-83) | kavsakta | 86/99/27/34
 18.20 | SAG |  -99 |  448 | 22 R90C (-66) | kose | 100/100/100/35
 18.86 | SOL | +101 |  502 | 21 L90C (-73) | kose | 7/93/92/89
 19.57 | SOL |  +90 |  455 | 20 L90C (-8) | kose | 9/96/94/92
 20.71 | SOL |  +89 |  387 | 19 L90S (-64) | kose | 18/47/76/96
 21.56 | SAG |  -85 |  371 | 18 R90S (-66) | kose | 97/98/10/7
 22.17 | SOL |   -0 |    6 | 17 X (-85) | kavsakta | 9/13/30/44
 22.68 | SOL |  +91 |  388 | 16 L90S (-37) | kose | 23/71/90/89
 23.37 | SOL |  +86 |  390 | 15 L90S (-76) | kose | 28/65/57/84
 24.08 | SOL |  +90 |  384 | 14 L90S (-62) | kose | 34/33/97/100
 24.78 | SOL |   +0 |    9 | 13 X (-110) | kavsakta | 3/23/39/51
 25.43 | SOL |  +89 |  371 | 12 L90S (-19) | kose | 9/17/100/96
 26.65 | SOL |  +93 |  430 | 11 L90C (+0) | kose | 1/100/100/90
 28.56 | SOL |   -2 |   28 | 10 L90C (-101) | kose | 31/100/100/100

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.32 | Sol | 4 | 95 | Yay | S viraj sonu |
| 2 | 2.61 | Sağ | 1 | 100 | Yay | S viraj 2 |
| 3 | 3.40 | Sağ | 0 | 81 | Yay | S viraj 1 |
| 4 | 4.64 | Sol | 32 | 100 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.87 | Sol | 0 | 100 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.68 | Sol | 0 | 98 | Yay | çapraz sonu |
| 7 | 7.40 | Sağ | 34 | 100 | Yay | çapraz başlangıcı |
| 8 | 8.11 | Sağ | 0 | 0 | Keskin | iç basamak |
| 9 | 8.83 | Sol | 2 | 21 | Keskin | üst kenar sonu köşesi |
| 10 | 10.02 | Sol | 35 | 69 | Yay | sol üst köşe (bitişten önce) |
| 11 | 11.06 | Sağ | 3 | 56 | Yay | zikzak 3. köşe |
| 12 | 11.88 | Sol | 1 | 4 | Keskin | zikzak 2. köşe |
| 13 | 12.60 | Sağ | 23 | 50 | Yay | zikzak 1. köşe |
| 14 | 13.54 | Sol | 19 | 100 | Yay | zikzak girişi |
| 15 | 14.21 | Sol | 4 | 0 | Keskin | sol kenar köşesi |
| 16 | 14.82 | Sol | 37 | 66 | Yay | sol kenar köşesi |
| 17 | 15.38 | Sol | 20 | 100 | Yay | yuvarlak kare 3. köşe |
| 18 | 16.17 | Sol | 0 | 100 | Yay | yuvarlak kare 2. köşe |
| 19 | 16.93 | Sol | 13 | 100 | Yay | yuvarlak kare 1. köşe |
| 20 | 17.70 | Sağ | 34 | 27 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 18.20 | Sağ | 35 | 100 | Yay | yuvarlak kare girişi |
| 22 | 18.86 | Sol | 7 | 93 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 19.57 | Sol | 9 | 96 | Yay | sol alt yuvarlak köşe |
| 24 | 20.71 | Sol | 18 | 47 | Keskin | alt basamak |
| 25 | 21.56 | Sağ | 7 | 10 | Keskin | kare çıkışı |
| 26 | 22.17 | Sol | 9 | 13 | Keskin | sağ kare kavşağı (2. geçiş) |
| 27 | 22.68 | Sol | 23 | 71 | Yay | sağ kare 3. köşe |
| 28 | 23.37 | Sol | 28 | 65 | Yay | sağ kare 2. köşe |
| 29 | 24.08 | Sol | 34 | 33 | Keskin | sağ kare 1. köşe |
| 30 | 24.78 | Sol | 3 | 23 | Keskin | sağ kare kavşağı (1. geçiş) |
| 31 | 25.43 | Sol | 9 | 17 | Keskin | sağ kare girişi |
| 32 | 26.65 | Sol | 1 | 100 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.25 | 1.25 | Sol | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.31 | 1.31 | Sol | 44 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.35 | 1.35 | Sol | 24 | altı | S viraj sonu | Yeni dönüş yok |
| 1.46 | 1.49 | Sağ | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.53 | 1.54 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.66 | 1.66 | Sol | 46 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.69 | 1.70 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.63 | 2.63 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.71 | 2.72 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.00 | 3.00 | Sağ | 26 | altı | S viraj 1 | Yeni dönüş yok |
| 3.40 | 3.40 | Sağ | 42 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.43 | 3.43 | Sağ | 54 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.71 | 3.71 | Sağ | 22 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.75 | 3.75 | Sağ | 39 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.60 | 4.60 | Sol | 73 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.64 | 4.64 | Sol | 32 | altı | kesikli bölümün alt köşesi | 4.64 sn dönüş başladı (okuma 32), 97° / 445 ms |
| 4.67 | 4.67 | Sol | 18 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.98 | 5.00 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.36 | 5.39 | Sol | 47 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 70 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.87 | 5.87 | Sol | 44 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.88 | 5.88 | Sol | 13 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.23 | 6.23 | Sol | 47 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 6.59 | 6.60 | Sağ | 59 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.67 | 6.67 | Sol | 38 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.71 | 6.71 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.89 | 6.89 | Sol | 49 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.40 | 7.40 | Sağ | 34 | altı | çapraz başlangıcı | 7.40 sn dönüş başladı (okuma 34), 62° / 316 ms, keskin köşe |
| 7.44 | 7.44 | Sağ | 66 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.63 | 7.63 | Sağ | 61 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.65 | 7.65 | Sağ | 43 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.10 | 8.10 | Sağ | 46 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.12 | 8.12 | Sağ | 14 | altı | iç basamak | Yeni dönüş yok |
| 8.40 | 8.40 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.43 | 8.44 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.83 | 8.83 | Sol | 53 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.85 | 8.85 | Sol | 38 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.09 | 9.09 | Sol | 14 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.12 | 9.13 | Sol | 15 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.95 | 9.98 | Sol | 60 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.02 | 10.02 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) | 10.02 sn dönüş başladı (okuma 35), 139° / 540 ms, keskin köşe |
| 10.04 | 10.04 | Sol | 21 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.49 | 10.49 | Sol | 17 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.09 | 11.09 | Sağ | 74 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.34 | 11.34 | Sağ | 51 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.38 | 11.38 | Sağ | 29 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.87 | 11.87 | Sol | 62 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.90 | 11.90 | Sol | 61 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.16 | 12.20 | Sol | 10 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.52 | 12.54 | Sağ | 61 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.60 | 12.60 | Sağ | 23 | altı | zikzak 1. köşe | 12.60 sn dönüş başladı (okuma 23), 104° / 427 ms, keskin köşe |
| 12.63 | 12.63 | Sağ | 17 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.93 | 12.93 | Sağ | 36 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.96 | 12.96 | Sağ | 20 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.20 | 13.21 | Sol | 67 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.53 | 13.54 | Sol | 19 | altı | zikzak girişi | 13.54 sn dönüş başladı (okuma 19), 58° / 322 ms, keskin köşe |
| 13.58 | 13.58 | Sol | 58 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.62 | 13.65 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.65 | 13.65 | Sol | 69 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.78 | 13.78 | Sol | 35 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.20 | 14.20 | Sol | 63 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.23 | 14.23 | Sol | 73 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.47 | 14.47 | Sol | 71 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.49 | 14.49 | Sol | 45 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.82 | 14.82 | Sağ | 41 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.82 | 14.83 | Sol | 37 | üstü veya eşit | sol kenar köşesi | 14.82 sn dönüş başladı (okuma 37), 0° / 6 ms, keskin köşe |
| 14.85 | 14.85 | Sağ | 46 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.85 | 14.85 | Sol | 47 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.38 | 15.38 | Sol | 20 | altı | yuvarlak kare 3. köşe | 15.38 sn dönüş başladı (okuma 20), 96° / 434 ms |
| 15.41 | 15.41 | Sol | 57 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.63 | 15.63 | Sağ | 72 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.73 | 15.73 | Sol | 53 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.75 | 15.75 | Sol | 35 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.09 | 16.09 | Sol | 72 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.17 | 16.17 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.20 | 16.20 | Sol | 61 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.22 | 16.22 | Sağ | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.23 | 16.23 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.43 | 16.44 | Sol | 68 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.48 | 16.49 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.66 | 16.68 | Sağ | 68 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.70 | 16.72 | Sağ | 65 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.84 | 16.88 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.93 | 16.93 | Sol | 13 | altı | yuvarlak kare 1. köşe | 16.93 sn dönüş başladı (okuma 13), 92° / 435 ms |
| 16.96 | 16.96 | Sol | 19 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.04 | 17.04 | Sağ | 70 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.30 | 17.31 | Sol | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.70 | 17.70 | Sağ | 34 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.70 sn dönüş başladı (okuma 34), 0° / 8 ms |
| 17.71 | 17.71 | Sol | 27 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.72 | 17.72 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 17.73 | 17.73 | Sol | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.20 | 18.20 | Sağ | 35 | üstü veya eşit | yuvarlak kare girişi | 18.20 sn dönüş başladı (okuma 35), 99° / 448 ms |
| 18.22 | 18.22 | Sağ | 9 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 18.54 | 18.54 | Sağ | 23 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.57 | 18.57 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.85 | 18.85 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.88 | 18.89 | Sol | 11 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.26 | 19.26 | Sol | 14 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.30 | 19.30 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.56 | 19.57 | Sol | 9 | altı | sol alt yuvarlak köşe | 19.57 sn dönüş başladı (okuma 9), 90° / 455 ms |
| 19.60 | 19.60 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.92 | 19.92 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.95 | 19.95 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 20.71 | 20.71 | Sol | 18 | altı | alt basamak | 20.71 sn dönüş başladı (okuma 18), 89° / 387 ms, keskin köşe |
| 20.74 | 20.74 | Sol | 36 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 21.00 | 21.00 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.04 | 21.04 | Sol | 32 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.55 | 21.55 | Sağ | 64 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.59 | 21.59 | Sağ | 49 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.84 | 21.84 | Sağ | 43 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.87 | 21.87 | Sağ | 47 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.16 | 22.17 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.16 | 22.20 | Sol | 9 | altı | sağ kare kavşağı (2. geçiş) | 22.17 sn dönüş başladı (okuma 9), 0° / 6 ms |
| 22.20 | 22.20 | Sağ | 16 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.68 | 22.68 | Sol | 23 | altı | sağ kare 3. köşe | 22.68 sn dönüş başladı (okuma 23), 91° / 388 ms, keskin köşe |
| 22.70 | 22.70 | Sol | 37 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 22.97 | 22.97 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.00 | 23.00 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.37 | 23.37 | Sol | 28 | altı | sağ kare 2. köşe | 23.37 sn dönüş başladı (okuma 28), 86° / 390 ms, keskin köşe |
| 23.40 | 23.40 | Sol | 19 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 23.70 | 23.70 | Sol | 30 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.08 | 24.08 | Sol | 34 | altı | sağ kare 1. köşe | 24.08 sn dönüş başladı (okuma 34), 90° / 384 ms, keskin köşe |
| 24.10 | 24.11 | Sol | 9 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 24.36 | 24.36 | Sol | 38 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.78 | 24.78 | Sağ | 51 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.80 | 24.80 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.82 | 24.82 | Sağ | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.84 | 24.87 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.42 | 25.43 | Sol | 9 | altı | sağ kare girişi | 25.43 sn dönüş başladı (okuma 9), 89° / 371 ms, keskin köşe |
| 25.71 | 25.73 | Sol | 12 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.59 | 26.61 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.64 | 26.64 | Sol | 51 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.68 | 26.68 | Sol | 36 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.01 | 27.01 | Sol | 29 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 28.43 | 28.46 | Sol | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 28.56 | 28.56 | Sol | 31 | altı | S viraj sonu | 28.56 sn dönüş başladı (okuma 31), 2° / 28 ms |
| 28.59 | 28.61 | Sağ | 10 | altı | S viraj sonu | Kavşak |
| 28.60 | 28.61 | Sol | 9 | altı | S viraj sonu | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.7, 8 R90C 3.3, 7 L90C 4.7, 6 GAP 5.3, 5 L90C 5.9, 4 L60S 6.7, 3 R60S 7.5, 2 R90S 8.2, 1 L90S 8.9, 34 L90S 10.1, 33 L45S 10.4, 32 R90S 11.2, 31 L90S 12.0, 30 R90S 12.7, 29 L45S 13.7, 28 L90S 14.1, 27 X 15.1, 26 L90C 15.5, 25 L90C 16.2, 24 L90C 16.8, 23 X 17.8, 22 R90C 18.3, 21 L90C 19.0, 20 L90C 19.7, 19 L90S 20.8, 18 R90S 21.7, 17 X 22.3, 16 L90S 22.7, 15 L90S 23.5, 14 L90S 24.2, 13 X 24.9, 12 L90S 25.5, 11 L90C 26.7

Gorseller:
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-080-kosu1_kart.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-080-kosu1_donusler.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-080-kosu1_genel.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-080-kosu1_yon.png
