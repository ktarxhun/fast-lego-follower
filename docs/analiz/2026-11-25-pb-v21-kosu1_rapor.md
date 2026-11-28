# Kosu analizi: 2026-11-25-pb-v21-kosu1

Kaynak: YOGUN bellek kaydi (2512 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 88, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: ~27.10 sn (Hub BITIS_ADAY; DTW 14011 / 14096 mm, erken kaldirma).
Son durum: DUR. Donus 32 (kose 29, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.5 sn. Ani teker komut degisimi 103 (3.8/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 15.1 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 17.6 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +5 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 22.1 sn: K algisi yok, donus [('SOL', 18)], yon degisimi +21 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 24.9 sn: K algisi VAR, donus -, yon degisimi +3 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  708 |  1.1 /  0.3 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  704 |  3.0 /  1.1 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  658 |  6.5 /  1.7 |  3.8 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  605 | 11.9 /  3.8 | 11.2 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  691 |  7.4 /  1.3 |  2.2 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  663 |  5.4 /  2.0 | 10.2 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  650 |  7.9 /  2.4 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  559 | 14.8 /  4.8 | 12.5 | 2 |  96% | 0
30 R90S  -> 29 L45S  |  324 |  569 | 19.2 /  4.3 | 10.2 | 1 |  82% | 1
28 L90S  -> 27 X     |  344 |  652 |  8.5 /  2.0 |  4.9 | 2 |  93% | 1
24 L90C  -> 23 X     |  280 |  526 |  8.0 /  3.2 |  9.9 | 1 | 100% | 0
23 X     -> 22 R90C  |  452 |  708 |  3.3 /  1.1 |  0.0 | 2 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  690 |  5.2 /  1.5 |  2.7 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  643 | 10.3 /  3.3 |  4.6 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  665 |  8.3 /  2.6 |  6.2 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  661 |  4.7 /  1.3 | 13.7 | 1 |  89% | 0
13 X     -> 12 L90S  |  388 |  708 |  1.6 /  0.5 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  702 | 10.9 /  2.4 |  2.6 | 3 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  595 |  5.3 /  1.8 | 20.0 | 0 |  29% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.56 | SOL |  +83 |  384 | 10 L90C (-1) | kose | 2/62/87/79
  2.85 | SAG |  -72 |  314 | 9 R90C (-3) | kose | 89/89/42/22
  3.54 | SAG |  -75 |  332 | 8 R90C (-5) | kose | 90/82/58/2
  4.78 | SOL |  +65 |  295 | 7 L90C (-9) | kose | 17/62/94/87
  5.96 | SOL |  +72 |  314 | 5 L90C (-9) | kose | 0/66/81/85
  6.63 | SOL |  +50 |  255 | 4 L60S (-20) | kose | 23/31/78/85
  7.42 | SAG |  -53 |  279 | 3 R60S (-18) | kose | 91/70/56/21
  8.11 | SAG |  -90 |  421 | 2 R90S (-20) | kose | 98/87/52/2
  8.85 | SOL |  +86 |  405 | 1 L90S (-23) | kose | 0/32/70/83
 10.09 | SOL | +132 |  567 | 34 L90S (-23) | kose | 31/74/76/84
 11.13 | SAG |  -88 |  410 | 32 R90S (-34) | kose | 92/80/76/28
 11.94 | SOL |  +89 |  420 | 31 L90S (-20) | kose | 21/76/83/83
 12.69 | SAG | -105 |  474 | 30 R90S (-42) | kose | 92/50/88/2
 13.47 | SOL |  +36 |  280 | 29 L45S (-76) | kose | 30/80/86/92
 14.29 | SOL |  +86 |  410 | 28 L90S (-31) | kose | 26/71/85/83
 14.98 | SOL |   +0 |    8 | 28 L90S (+235) | kose | 9/65/83/76
 15.58 | SOL |  +71 |  322 | 26 L90C (+5) | kose | 1/74/94/91
 16.29 | SOL |  +73 |  342 | 25 L90C (+3) | kose | 28/27/84/88
 17.03 | SOL |  +76 |  360 | 24 L90C (+20) | kose | 31/70/93/84
 17.77 | SOL |   -0 |    4 | 23 X (+43) | kavsakta | 4/57/73/39
 18.30 | SAG |  -65 |  280 | 22 R90C (-8) | kose | 93/91/65/25
 18.90 | SOL |  +57 |  255 | 21 L90C (+0) | kose | 21/57/95/88
 19.47 | SOL |  +87 |  383 | 20 L90C (-27) | kose | 9/69/87/87
 20.57 | SOL |  +94 |  455 | 19 L90S (-35) | kose | 0/27/80/84
 21.46 | SAG |  -97 |  442 | 18 R90S (-44) | kose | 95/60/82/1
 22.13 | SOL |  +18 |  143 | 17 X (-64) | kavsakta | 6/93/95/91
 22.78 | SOL |  +90 |  424 | 16 L90S (+0) | kose | 0/49/63/87
 23.49 | SOL |  +86 |  421 | 15 L90S (-25) | kose | 0/54/17/88
 24.19 | SOL |  +84 |  389 | 14 L90S (-28) | kose | 0/53/82/89
 25.54 | SOL |  +86 |  410 | 12 L90S (-26) | kose | 34/76/78/85
 26.82 | SOL |  +65 |  300 | 11 L90C (+16) | kose | 8/67/93/89
 27.35 | SAG |   +0 |    6 | 11 L90C (+219) | ters_kipirti | 45/28/7/32

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 32 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.56 | Sol | 2 | 62 | Yay | S viraj sonu |
| 2 | 2.85 | Sağ | 22 | 42 | Keskin | S viraj 2 |
| 3 | 3.54 | Sağ | 2 | 58 | Yay | S viraj 1 |
| 4 | 4.78 | Sol | 17 | 62 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.96 | Sol | 0 | 66 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.63 | Sol | 23 | 31 | Keskin | çapraz sonu |
| 7 | 7.42 | Sağ | 21 | 56 | Yay | çapraz başlangıcı |
| 8 | 8.11 | Sağ | 2 | 52 | Yay | iç basamak |
| 9 | 8.85 | Sol | 0 | 32 | Keskin | üst kenar sonu köşesi |
| 10 | 10.09 | Sol | 31 | 74 | Yay | sol üst köşe (bitişten önce) |
| 11 | 11.13 | Sağ | 28 | 76 | Yay | zikzak 3. köşe |
| 12 | 11.94 | Sol | 21 | 76 | Yay | zikzak 2. köşe |
| 13 | 12.69 | Sağ | 2 | 88 | Yay | zikzak 1. köşe |
| 14 | 13.47 | Sol | 30 | 80 | Yay | zikzak girişi |
| 15 | 14.29 | Sol | 26 | 71 | Yay | sol kenar köşesi |
| 16 | 14.98 | Sol | 9 | 65 | Yay | sol kenar köşesi |
| 17 | 15.58 | Sol | 1 | 74 | Yay | yuvarlak kare 3. köşe |
| 18 | 16.29 | Sol | 28 | 27 | Keskin | yuvarlak kare 2. köşe |
| 19 | 17.03 | Sol | 31 | 70 | Yay | yuvarlak kare 1. köşe |
| 20 | 17.77 | Sol | 4 | 57 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 18.30 | Sağ | 25 | 65 | Yay | yuvarlak kare girişi |
| 22 | 18.90 | Sol | 21 | 57 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 19.47 | Sol | 9 | 69 | Yay | sol alt yuvarlak köşe |
| 24 | 20.57 | Sol | 0 | 27 | Keskin | alt basamak |
| 25 | 21.46 | Sağ | 1 | 82 | Yay | kare çıkışı |
| 26 | 22.13 | Sol | 6 | 93 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 22.78 | Sol | 0 | 49 | Keskin | sağ kare 3. köşe |
| 28 | 23.49 | Sol | 0 | 54 | Yay | sağ kare 2. köşe |
| 29 | 24.19 | Sol | 0 | 53 | Yay | sağ kare 1. köşe |
| 30 | 25.54 | Sol | 34 | 76 | Yay | sağ kare girişi |
| 31 | 26.82 | Sol | 8 | 67 | Yay | sağ alt yuvarlak köşe |
| 32 | 27.35 | Sağ | 32 | 7 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.10 | Sağ | 63 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.10 | Sol | 68 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.47 | 1.48 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.50 | 1.51 | Sağ | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 52 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.54 | 1.54 | Sol | 35 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.57 | 1.57 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.58 | 1.59 | Sol | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.86 | 1.87 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.89 | 1.90 | Sol | 18 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.95 | 1.96 | Sol | 62 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.76 | 2.80 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.84 | 2.85 | Sağ | 22 | altı | S viraj 2 | 2.85 sn dönüş başladı (okuma 22), 72° / 314 ms |
| 2.88 | 2.88 | Sağ | 47 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.89 | 2.90 | Sol | 63 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.06 | 3.08 | Sağ | 14 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.11 | 3.12 | Sağ | 16 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.46 | 3.49 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.53 | 3.53 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.56 | 3.57 | Sağ | 33 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.78 | 3.79 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.82 | 3.83 | Sağ | 17 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.76 | 4.78 | Sol | 17 | altı | kesikli bölümün alt köşesi | 4.78 sn dönüş başladı (okuma 17), 65° / 295 ms |
| 4.80 | 4.80 | Sol | 48 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.97 | 5.00 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.03 | 5.04 | Sol | 28 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.96 | 5.96 | Sol | 40 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.97 | 5.99 | Sol | 9 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.19 | 6.20 | Sol | 16 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.23 | 6.24 | Sol | 27 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.62 | 6.63 | Sol | 23 | altı | çapraz sonu | 6.63 sn dönüş başladı (okuma 23), 50° / 255 ms, keskin köşe |
| 6.67 | 6.68 | Sol | 32 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.78 | 6.79 | Sol | 33 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.82 | 6.83 | Sol | 17 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.42 | 7.42 | Sağ | 21 | altı | çapraz başlangıcı | 7.42 sn dönüş başladı (okuma 21), 53° / 279 ms, keskin köşe |
| 7.46 | 7.48 | Sağ | 12 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.59 | 7.61 | Sağ | 17 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.65 | 7.66 | Sağ | 30 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.10 | 8.10 | Sağ | 45 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.13 | 8.13 | Sağ | 55 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.45 | 8.45 | Sağ | 51 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.48 | 8.48 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.84 | 8.84 | Sol | 50 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.87 | 8.87 | Sol | 50 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.21 | 9.21 | Sol | 42 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.04 | 10.07 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.09 | 10.09 | Sol | 31 | altı | sol üst köşe (bitişten önce) | 10.09 sn dönüş başladı (okuma 31), 132° / 567 ms, keskin köşe |
| 10.12 | 10.13 | Sol | 19 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.59 | 10.59 | Sol | 52 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.62 | 10.62 | Sol | 31 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.05 | 11.09 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.13 | 11.13 | Sağ | 28 | altı | zikzak 3. köşe | 11.13 sn dönüş başladı (okuma 28), 88° / 410 ms, keskin köşe |
| 11.15 | 11.16 | Sağ | 20 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.47 | 11.47 | Sağ | 55 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.49 | 11.49 | Sağ | 34 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.94 | 11.94 | Sol | 21 | altı | zikzak 2. köşe | 11.94 sn dönüş başladı (okuma 21), 89° / 420 ms, keskin köşe |
| 11.98 | 11.98 | Sol | 33 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.29 | 12.29 | Sol | 29 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.31 | 12.33 | Sol | 17 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.60 | 12.63 | Sağ | 62 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.71 | 12.71 | Sağ | 55 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.09 | 13.09 | Sağ | 44 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.11 | 13.11 | Sağ | 47 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.45 | 13.48 | Sol | 15 | altı | zikzak girişi | 13.47 sn dönüş başladı (okuma 30), 36° / 280 ms, keskin köşe |
| 13.58 | 13.61 | Sağ | 61 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.63 | 13.64 | Sağ | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.70 | 13.72 | Sol | 16 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.25 | 14.26 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.29 | 14.29 | Sol | 26 | altı | sol kenar köşesi | 14.29 sn dönüş başladı (okuma 26), 86° / 410 ms, keskin köşe |
| 14.31 | 14.31 | Sol | 29 | altı | sol kenar köşesi | Yeni dönüş yok |
| 14.65 | 14.66 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.98 | 14.98 | Sol | 9 | altı | sol kenar köşesi | 14.98 sn dönüş başladı (okuma 9), 0° / 8 ms, keskin köşe |
| 14.99 | 14.99 | Sağ | 24 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.00 | 15.00 | Sol | 43 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.01 | 15.01 | Sağ | 31 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.57 | 15.57 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.59 | 15.60 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.79 | 15.81 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.84 | 15.85 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.22 | 16.23 | Sol | 72 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.29 | 16.29 | Sol | 28 | altı | yuvarlak kare 2. köşe | 16.29 sn dönüş başladı (okuma 28), 73° / 342 ms |
| 16.31 | 16.32 | Sol | 11 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.36 | 16.37 | Sağ | 60 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.41 | 16.48 | Sol | 62 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.55 | 16.56 | Sol | 39 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.59 | 16.60 | Sol | 13 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.98 | 16.98 | Sol | 72 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.02 | 17.03 | Sol | 31 | altı | yuvarlak kare 1. köşe | 17.03 sn dönüş başladı (okuma 31), 76° / 360 ms |
| 17.04 | 17.07 | Sağ | 61 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.06 | 17.06 | Sol | 20 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.28 | 17.30 | Sol | 12 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.33 | 17.34 | Sol | 40 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.76 | 17.76 | Sol | 52 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.77 | 17.80 | Sağ | 18 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.79 | 17.79 | Sol | 68 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 18.22 | 18.25 | Sağ | 59 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.29 | 18.30 | Sağ | 25 | altı | yuvarlak kare girişi | 18.30 sn dönüş başladı (okuma 25), 65° / 280 ms |
| 18.33 | 18.35 | Sağ | 17 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.48 | 18.50 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.83 | 18.85 | Sol | 66 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.89 | 18.90 | Sol | 21 | altı | sol alt yuvarlak köşe 2 | 18.90 sn dönüş başladı (okuma 21), 57° / 255 ms |
| 18.93 | 18.95 | Sol | 27 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 19.06 | 19.07 | Sol | 43 | üstü veya eşit | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 19.12 | 19.13 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.44 | 19.48 | Sol | 9 | altı | sol alt yuvarlak köşe | 19.47 sn dönüş başladı (okuma 9), 87° / 383 ms |
| 19.78 | 19.78 | Sol | 43 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.81 | 19.81 | Sol | 29 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.57 | 20.57 | Sol | 47 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 20.59 | 20.59 | Sol | 46 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 20.94 | 20.95 | Sol | 21 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.97 | 20.98 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.45 | 21.45 | Sağ | 38 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 21.47 | 21.48 | Sağ | 18 | altı | kare çıkışı | Yeni dönüş yok |
| 21.82 | 21.83 | Sağ | 11 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.85 | 21.85 | Sağ | 37 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.12 | 22.12 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.15 | 22.15 | Sol | 34 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.17 | 22.17 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.19 | 22.20 | Sağ | 11 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.77 | 22.77 | Sol | 40 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 22.79 | 22.80 | Sol | 15 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 23.11 | 23.12 | Sol | 16 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.14 | 23.14 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.48 | 23.48 | Sol | 49 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 23.50 | 23.51 | Sol | 12 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 23.84 | 23.84 | Sol | 26 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 23.86 | 23.87 | Sol | 18 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.19 | 24.19 | Sol | 39 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 24.20 | 24.21 | Sol | 10 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 24.52 | 24.52 | Sol | 22 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.54 | 24.55 | Sol | 12 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 24.87 | 24.87 | Sol | 47 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.87 | 24.88 | Sağ | 23 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 24.89 | 24.90 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 24.90 | 24.90 | Sağ | 32 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.94 | 24.96 | Sol | 59 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.54 | 25.54 | Sol | 34 | altı | sağ kare girişi | 25.54 sn dönüş başladı (okuma 34), 86° / 410 ms, keskin köşe |
| 25.56 | 25.57 | Sol | 21 | altı | sağ kare girişi | Yeni dönüş yok |
| 25.87 | 25.87 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.90 | 25.90 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.75 | 26.77 | Sol | 67 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.81 | 26.82 | Sol | 8 | altı | sağ alt yuvarlak köşe | 26.82 sn dönüş başladı (okuma 8), 65° / 300 ms |
| 26.84 | 26.86 | Sol | 8 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.03 | 27.05 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.07 | 27.08 | Sol | 18 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.34 | 27.37 | Sol | 15 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |
| 27.35 | 27.37 | Sağ | 12 | altı | sağ alt yuvarlak köşe | 27.35 sn dönüş başladı (okuma 32), 0° / 6 ms |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 2.9, 8 R90C 3.5, 7 L90C 4.8, 6 GAP 5.4, 5 L90C 6.0, 4 L60S 6.7, 3 R60S 7.5, 2 R90S 8.2, 1 L90S 8.9, 34 L90S 10.1, 33 L45S 10.5, 32 R90S 11.2, 31 L90S 12.0, 30 R90S 12.8, 29 L45S 13.7, 28 L90S 14.3, 27 X 15.2, 26 L90C 15.6, 25 L90C 16.3, 24 L90C 17.0, 23 X 17.7, 22 R90C 18.3, 21 L90C 18.9, 20 L90C 19.5, 19 L90S 20.7, 18 R90S 21.6, 17 X 22.3, 16 L90S 22.8, 15 L90S 23.5, 14 L90S 24.2, 13 X 25.0, 12 L90S 25.6, 11 L90C 26.8

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu1_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu1_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v21-kosu1_yon.png
