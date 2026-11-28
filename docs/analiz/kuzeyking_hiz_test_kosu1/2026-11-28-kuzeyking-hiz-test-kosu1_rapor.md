# Kosu analizi: 2026-11-28-kuzeyking-hiz-test-kosu1

Kaynak: YOGUN bellek kaydi (2333 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 24.77 sn.
Son durum: SOL_BIT. Donus 33 (kose 29, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.0 sn. Ani teker komut degisimi 189 (7.2/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.6 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 16.0 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +2 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 19.9 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti
- eleman 13 X, 22.4 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  741 |  7.0 /  2.4 |  3.3 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  785 |  2.6 /  1.0 |  3.3 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  713 |  9.7 /  2.9 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  639 | 11.5 /  3.8 | 10.6 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  769 |  4.9 /  1.7 |  0.0 | 4 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  767 |  1.6 /  0.6 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  738 |  2.4 /  0.8 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  624 | 14.9 /  4.3 | 13.1 | 2 |  83% | 0
30 R90S  -> 29 L45S  |  324 |  698 |  8.6 /  2.5 |  5.2 | 3 | 100% | 0
28 L90S  -> 27 X     |  344 |  708 |  6.5 /  1.8 |  9.6 | 1 |  93% | 0
24 L90C  -> 23 X     |  280 |  772 |  5.2 /  1.6 |  6.7 | 1 |  89% | 1
23 X     -> 22 R90C  |  452 |  782 |  1.7 /  0.4 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  778 |  5.7 /  1.4 |  3.0 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  680 | 10.5 /  4.1 |  5.3 | 2 |  96% | 1
17 X     -> 16 L90S  |  292 |  762 |  2.5 /  0.9 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  660 | 13.5 /  4.9 |  6.4 | 1 |  86% | 1
13 X     -> 12 L90S  |  388 |  743 |  4.6 /  1.2 |  4.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  733 | 11.4 /  2.9 |  7.9 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  775 |  4.0 /  1.0 |  0.0 | 4 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.09 | SAG |   -0 |    6 | - | duzeltme | 36/45/32/29
  1.27 | SOL |  +62 |  288 | 10 L90C (-9) | kose | 28/64/70/83
  2.46 | SAG |  -66 |  269 | 9 R90C (-6) | kose | 93/94/63/15
  3.12 | SAG |  -54 |  235 | 8 R90C (+14) | kose | 91/89/37/20
  4.22 | SOL |  +67 |  278 | 7 L90C (-10) | kose | 0/78/88/90
  5.27 | SOL |  +74 |  341 | 5 L90C (-22) | kose | 0/81/90/88
  5.89 | SOL |  +58 |  301 | 4 L60S (-30) | kose | 21/11/86/85
  6.66 | SAG |  -47 |  233 | 3 R60S (-29) | kose | 92/58/18/27
  7.32 | SAG |  -92 |  414 | 2 R90S (-21) | kose | 94/88/17/0
  8.01 | SOL |  +73 |  327 | 1 L90S (-22) | kose | 0/54/25/82
  9.08 | SOL | +132 |  553 | 34 L90S (-38) | kose | 13/76/63/80
 10.03 | SAG |  -85 |  374 | 32 R90S (-31) | kose | 91/68/30/3
 10.71 | SOL |  +97 |  464 | 31 L90S (-39) | kose | 27/79/88/84
 11.43 | SAG |  -95 |  411 | 30 R90S (-41) | kose | 92/84/40/12
 12.30 | SOL |  +27 |  137 | 29 L45S (-15) | kose | 25/74/94/91
 12.86 | SOL |  +84 |  377 | 28 L90S (-33) | kose | 2/33/96/89
 14.02 | SOL |  +72 |  321 | 26 L90C (-11) | kose | 17/33/88/87
 14.65 | SOL |  +76 |  335 | 25 L90C (-11) | kose | 0/55/91/88
 15.36 | SOL |  +71 |  322 | 24 L90C (-11) | kose | 23/77/93/90
 15.99 | SOL |   +0 |    9 | 23 X (-93) | kavsakta | 2/75/75/74
 16.48 | SAG |  -56 |  230 | 22 R90C (-5) | kose | 92/83/74/22
 17.06 | SOL |  +72 |  330 | 21 L90C (-59) | kose | 7/22/90/87
 17.58 | SOL |  +69 |  310 | 20 L90C (+0) | kose | 15/54/94/86
 18.51 | SOL |  +88 |  399 | 19 L90S (-40) | kose | 0/67/59/87
 19.28 | SAG |  -82 |  392 | 18 R90S (-68) | kose | 85/71/46/6
 19.86 | SOL |   -0 |    4 | 17 X (-106) | kavsakta | 0/78/53/44
 20.37 | SOL |  +88 |  415 | 16 L90S (-39) | kose | 18/75/76/85
 21.01 | SOL |  +79 |  390 | 15 L90S (-69) | kose | 3/69/41/69
 21.65 | SOL |  +91 |  420 | 14 L90S (-36) | kose | 1/76/91/90
 22.29 | SAG |   -1 |   10 | 13 X (-133) | kavsakta | 48/81/4/15
 22.96 | SOL |  +89 |  406 | 12 L90S (-39) | kose | 0/64/88/84
 24.14 | SOL |  +50 |  225 | 11 L90C (+16) | kose | 20/65/90/89
 25.81 | SOL |  +26 |  494 | 10 L90C (-14) | kose | 8/70/68/78

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.09 | Sağ | 29 | 32 | Keskin | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 2 | 1.27 | Sol | 28 | 64 | Yay | S viraj sonu |
| 3 | 2.46 | Sağ | 15 | 63 | Yay | S viraj 2 |
| 4 | 3.12 | Sağ | 20 | 37 | Keskin | S viraj 1 |
| 5 | 4.22 | Sol | 0 | 78 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.27 | Sol | 0 | 81 | Yay | sağ üst yuvarlak köşe |
| 7 | 5.89 | Sol | 21 | 11 | Keskin | çapraz sonu |
| 8 | 6.66 | Sağ | 27 | 18 | Keskin | çapraz başlangıcı |
| 9 | 7.32 | Sağ | 0 | 17 | Keskin | iç basamak |
| 10 | 8.01 | Sol | 0 | 54 | Yay | üst kenar sonu köşesi |
| 11 | 9.08 | Sol | 13 | 76 | Yay | sol üst köşe (bitişten önce) |
| 12 | 10.03 | Sağ | 3 | 30 | Keskin | zikzak 3. köşe |
| 13 | 10.71 | Sol | 27 | 79 | Yay | zikzak 2. köşe |
| 14 | 11.43 | Sağ | 12 | 40 | Keskin | zikzak 1. köşe |
| 15 | 12.30 | Sol | 25 | 74 | Yay | zikzak girişi |
| 16 | 12.86 | Sol | 2 | 33 | Keskin | sol kenar köşesi |
| 17 | 14.02 | Sol | 17 | 33 | Keskin | yuvarlak kare 3. köşe |
| 18 | 14.65 | Sol | 0 | 55 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.36 | Sol | 23 | 77 | Yay | yuvarlak kare 1. köşe |
| 20 | 15.99 | Sol | 2 | 75 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.48 | Sağ | 22 | 74 | Yay | yuvarlak kare girişi |
| 22 | 17.06 | Sol | 7 | 22 | Keskin | sol alt yuvarlak köşe 2 |
| 23 | 17.58 | Sol | 15 | 54 | Yay | sol alt yuvarlak köşe |
| 24 | 18.51 | Sol | 0 | 67 | Yay | alt basamak |
| 25 | 19.28 | Sağ | 6 | 46 | Keskin | kare çıkışı |
| 26 | 19.86 | Sol | 0 | 78 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 20.37 | Sol | 18 | 75 | Yay | sağ kare 3. köşe |
| 28 | 21.01 | Sol | 3 | 69 | Yay | sağ kare 2. köşe |
| 29 | 21.65 | Sol | 1 | 76 | Yay | sağ kare 1. köşe |
| 30 | 22.29 | Sağ | 15 | 4 | Keskin | sağ kare kavşağı (1. geçiş) |
| 31 | 22.96 | Sol | 0 | 64 | Yay | sağ kare girişi |
| 32 | 24.14 | Sol | 20 | 65 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.18 | Sağ | 24 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 0.09 sn dönüş başladı (okuma 29), 0° / 6 ms |
| 0.08 | 0.17 | Sol | 31 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.20 | 1.21 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.22 | 1.25 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.27 | 1.27 | Sol | 28 | altı | S viraj sonu | 1.27 sn dönüş başladı (okuma 28), 62° / 288 ms |
| 1.30 | 1.34 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.31 | 1.32 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.46 | 1.48 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.51 | 1.53 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.70 | 1.78 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.39 | 2.42 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.46 | 2.46 | Sağ | 15 | altı | S viraj 2 | 2.46 sn dönüş başladı (okuma 15), 66° / 269 ms |
| 2.49 | 2.49 | Sağ | 44 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.50 | 2.51 | Sol | 63 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.65 | 2.66 | Sağ | 29 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.69 | 2.70 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.03 | 3.07 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.11 | 3.12 | Sağ | 20 | altı | S viraj 1 | 3.12 sn dönüş başladı (okuma 20), 54° / 235 ms |
| 3.16 | 3.19 | Sağ | 23 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.23 | 3.27 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.31 | 3.32 | Sağ | 22 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.21 | 4.21 | Sol | 30 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.23 | 4.24 | Sol | 11 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.42 | 4.44 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.46 | 4.46 | Sol | 12 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.26 | 5.26 | Sol | 31 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.28 | 5.29 | Sol | 9 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.54 | 5.56 | Sol | 24 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.58 | 5.58 | Sol | 61 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.89 | 5.89 | Sol | 21 | altı | çapraz sonu | 5.89 sn dönüş başladı (okuma 21), 58° / 301 ms, keskin köşe |
| 5.92 | 5.92 | Sol | 52 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.11 | 6.12 | Sol | 19 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.14 | 6.17 | Sol | 11 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.66 | 6.66 | Sağ | 27 | altı | çapraz başlangıcı | 6.66 sn dönüş başladı (okuma 27), 47° / 233 ms, keskin köşe |
| 6.69 | 6.70 | Sağ | 29 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.80 | 6.83 | Sağ | 8 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.84 | 6.86 | Sağ | 22 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.31 | 7.31 | Sağ | 38 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.33 | 7.33 | Sağ | 25 | altı | iç basamak | Yeni dönüş yok |
| 7.66 | 7.66 | Sağ | 52 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.68 | 7.68 | Sağ | 46 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.92 | 7.95 | Sol | 62 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.00 | 8.00 | Sol | 31 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.03 | 8.04 | Sol | 28 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.29 | 8.29 | Sol | 43 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.01 | 9.04 | Sol | 56 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.07 | 9.08 | Sol | 13 | altı | sol üst köşe (bitişten önce) | 9.08 sn dönüş başladı (okuma 13), 132° / 553 ms, keskin köşe |
| 9.10 | 9.10 | Sol | 34 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.55 | 9.56 | Sol | 17 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.59 | 9.59 | Sol | 24 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.94 | 9.98 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.05 | 10.05 | Sağ | 53 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.33 | 10.33 | Sağ | 52 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.35 | 10.35 | Sağ | 35 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.71 | 10.71 | Sol | 27 | altı | zikzak 2. köşe | 10.71 sn dönüş başladı (okuma 27), 97° / 464 ms, keskin köşe |
| 10.74 | 10.74 | Sol | 34 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.11 | 11.11 | Sol | 49 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.13 | 11.13 | Sol | 59 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.43 | 11.43 | Sağ | 12 | altı | zikzak 1. köşe | 11.43 sn dönüş başladı (okuma 12), 95° / 411 ms, keskin köşe |
| 11.45 | 11.46 | Sağ | 22 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.79 | 11.80 | Sağ | 27 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.95 | 11.95 | Sol | 67 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.15 | 12.21 | Sağ | 50 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.16 | 12.22 | Sol | 46 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.27 | 12.33 | Sol | 10 | altı | zikzak girişi | 12.30 sn dönüş başladı (okuma 25), 27° / 137 ms, keskin köşe |
| 12.36 | 12.39 | Sol | 11 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.81 | 12.82 | Sol | 62 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.85 | 12.85 | Sol | 49 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.87 | 12.88 | Sol | 15 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.16 | 13.16 | Sol | 22 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.18 | 13.19 | Sol | 19 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.47 | 13.47 | Sol | 61 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.47 | 13.48 | Sağ | 13 | altı | sol kenar köşesi sonrası | Kavşak |
| 13.50 | 13.50 | Sağ | 54 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.50 | 13.50 | Sol | 53 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 17 | altı | yuvarlak kare 3. köşe | 14.02 sn dönüş başladı (okuma 17), 72° / 321 ms |
| 14.04 | 14.04 | Sol | 39 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.27 | 14.30 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.57 | 14.59 | Sol | 73 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.67 | 14.67 | Sol | 47 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.71 | 14.71 | Sağ | 59 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.74 | 14.82 | Sol | 63 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.89 | 14.90 | Sol | 18 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.93 | 14.93 | Sol | 41 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.07 | 15.07 | Sağ | 71 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.35 | 15.36 | Sol | 23 | altı | yuvarlak kare 1. köşe | 15.36 sn dönüş başladı (okuma 23), 71° / 322 ms |
| 15.39 | 15.41 | Sol | 9 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.42 | 15.43 | Sağ | 65 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.59 | 15.59 | Sol | 55 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.62 | 15.63 | Sol | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.98 | 15.98 | Sol | 50 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.99 | 16.00 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.03 | 16.03 | Sağ | 61 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.42 | 16.43 | Sağ | 53 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.47 | 16.48 | Sağ | 22 | altı | yuvarlak kare girişi | 16.48 sn dönüş başladı (okuma 22), 56° / 230 ms |
| 16.51 | 16.53 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.62 | 16.63 | Sağ | 48 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.68 | 16.69 | Sağ | 30 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.06 | 17.06 | Sol | 55 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.08 | 17.08 | Sol | 47 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.33 | 17.35 | Sol | 8 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.57 | 17.58 | Sol | 15 | altı | sol alt yuvarlak köşe | 17.58 sn dönüş başladı (okuma 15), 69° / 310 ms |
| 17.61 | 17.61 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.81 | 17.82 | Sol | 26 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.87 | 17.87 | Sol | 52 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.50 | 18.50 | Sol | 46 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.53 | 18.53 | Sol | 63 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.84 | 18.84 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.87 | 18.87 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.24 | 19.25 | Sol | 71 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.27 | 19.27 | Sağ | 52 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.30 | 19.30 | Sağ | 60 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.58 | 19.60 | Sağ | 20 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.62 | 19.63 | Sağ | 14 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.86 | 19.87 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.88 | 19.89 | Sol | 17 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 19.90 | 19.90 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.37 | 20.37 | Sol | 18 | altı | sağ kare 3. köşe | 20.37 sn dönüş başladı (okuma 18), 88° / 415 ms, keskin köşe |
| 20.39 | 20.39 | Sol | 51 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 20.71 | 20.71 | Sol | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.73 | 20.74 | Sol | 8 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.98 | 21.01 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.00 | 21.00 | Sol | 53 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.04 | 21.04 | Sol | 56 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.33 | 21.34 | Sol | 24 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.36 | 21.36 | Sol | 25 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.65 | 21.65 | Sol | 54 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 21.66 | 21.67 | Sol | 8 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 22.00 | 22.01 | Sol | 8 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.03 | 22.03 | Sol | 31 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.29 | 22.29 | Sağ | 15 | altı | sağ kare kavşağı (1. geçiş) | 22.29 sn dönüş başladı (okuma 15), 1° / 10 ms |
| 22.29 | 22.29 | Sol | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.31 | 22.33 | Sağ | 15 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.31 | 22.33 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.36 | 22.38 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.97 | 22.97 | Sol | 29 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.30 | 23.30 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.33 | 23.33 | Sol | 49 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.07 | 24.09 | Sol | 65 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.12 | 24.14 | Sol | 20 | altı | sağ alt yuvarlak köşe | 24.14 sn dönüş başladı (okuma 20), 50° / 225 ms |
| 24.18 | 24.21 | Sol | 28 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.24 | 24.27 | Sol | 38 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.32 | 24.34 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.74 | 25.74 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.75 | 25.79 | Sağ | 66 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.80 | 25.81 | Sol | 8 | altı | S viraj sonu | 25.81 sn dönüş başladı (okuma 8), 26° / 494 ms |
| 25.83 | 25.87 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 25.83 | 25.88 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 25.89 | 25.89 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.13 | 26.19 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.20 | 26.25 | Sağ | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.1, 7 L90C 4.2, 6 GAP 4.8, 5 L90C 5.3, 4 L60S 6.0, 3 R60S 6.7, 2 R90S 7.4, 1 L90S 8.1, 34 L90S 9.2, 33 L45S 9.5, 32 R90S 10.1, 31 L90S 10.8, 30 R90S 11.5, 29 L45S 12.3, 28 L90S 12.9, 27 X 13.7, 26 L90C 14.0, 25 L90C 14.7, 24 L90C 15.4, 23 X 16.1, 22 R90C 16.5, 21 L90C 17.1, 20 L90C 17.6, 19 L90S 18.6, 18 R90S 19.4, 17 X 20.0, 16 L90S 20.4, 15 L90S 21.1, 14 L90S 21.7, 13 X 22.5, 12 L90S 23.0, 11 L90C 24.1

Gorseller:
- docs/analiz/kuzeyking_hiz_test_kosu1/2026-11-28-kuzeyking-hiz-test-kosu1_kart.png
- docs/analiz/kuzeyking_hiz_test_kosu1/2026-11-28-kuzeyking-hiz-test-kosu1_donusler.png
- docs/analiz/kuzeyking_hiz_test_kosu1/2026-11-28-kuzeyking-hiz-test-kosu1_genel.png
- docs/analiz/kuzeyking_hiz_test_kosu1/2026-11-28-kuzeyking-hiz-test-kosu1_yon.png
