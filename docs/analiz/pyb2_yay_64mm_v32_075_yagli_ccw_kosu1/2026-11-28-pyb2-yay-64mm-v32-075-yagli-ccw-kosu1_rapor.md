# Kosu analizi: 2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2746 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 99, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 4.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: 28.31 sn.
Son durum: SOL_BIT. Donus 33 (kose 29, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 12.5 sn. Ani teker komut degisimi 94 (3.2/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 15.7 sn: K algisi yok, donus -, yon degisimi -7 -> duz gecti
- eleman 23 X, 18.3 sn: K algisi VAR, donus -, yon degisimi -5 -> duz gecti
- eleman 17 X, 22.9 sn: K algisi VAR, donus -, yon degisimi +0 -> duz gecti
- eleman 13 X, 25.7 sn: K algisi yok, donus -, yon degisimi -7 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  674 | 10.4 /  2.9 |  3.3 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  659 | 13.2 /  3.8 |  3.4 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  642 | 17.5 /  4.7 |  3.9 | 0 |  97% | 1
 2 R90S  ->  1 L90S  |  316 |  576 |  9.8 /  2.7 |  8.5 | 2 |  95% | 1
 1 L90S  -> 34 L90S  |  616 |  698 |  4.5 /  1.7 |  2.1 | 1 |  98% | 1
33 L45S  -> 32 R90S  |  324 |  630 |  4.4 /  1.0 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  599 | 18.3 /  5.0 |  5.3 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  542 | 13.6 /  4.2 |  5.4 | 0 |  84% | 1
30 R90S  -> 29 L45S  |  324 |  564 | 11.3 /  3.8 |  5.1 | 2 |  76% | 1
28 L90S  -> 27 X     |  344 |  630 | 14.9 /  4.0 |  4.7 | 2 |  85% | 1
24 L90C  -> 23 X     |  280 |  513 | 17.5 /  5.7 | 14.8 | 1 |  92% | 0
23 X     -> 22 R90C  |  452 |  727 |  2.6 /  0.8 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  676 |  8.6 /  2.8 |  2.7 | 1 |  96% | 1
19 L90S  -> 18 R90S  |  340 |  617 |  9.9 /  2.4 |  4.7 | 0 |  94% | 1
17 X     -> 16 L90S  |  292 |  726 |  0.8 /  0.3 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  574 | 12.5 /  2.8 |  6.4 | 2 |  84% | 1
13 X     -> 12 L90S  |  388 |  716 |  7.9 /  2.4 |  3.9 | 1 |  97% | 1
12 L90S  -> 11 L90C  |  516 |  674 |  4.8 /  0.9 |  2.3 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  709 |  9.1 /  1.4 |  3.2 | 3 |  95% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.44 | SOL |  +91 |  437 | 10 L90C (+0) | kose | 29/98/93/100
  2.75 | SAG |  -90 |  436 | 9 R90C (+16) | kose | 100/100/100/0
  3.51 | SAG |  -85 |  411 | 8 R90C (+20) | kose | 97/100/84/0
  4.75 | SOL | +109 |  510 | 7 L90C (-8) | kose | 9/100/100/100
  5.31 | SAG |  -31 |  191 | 6 GAP (-75) | duzeltme | 99/100/100/0
  6.12 | SOL |  +90 |  406 | 5 L90C (-43) | kose | 1/100/100/100
  6.82 | SOL |  +62 |  324 | 4 L60S (-63) | kose | 32/100/71/100
  7.67 | SAG |  -60 |  313 | 3 R60S (-63) | kose | 100/100/100/3
  8.37 | SAG |  -87 |  401 | 2 R90S (+4) | kose | 98/2/0/0
  9.13 | SOL |  +84 |  368 | 1 L90S (-63) | kose | 4/56/100/95
 10.34 | SOL | +138 |  549 | 34 L90S (-64) | kose | 24/43/100/100
 11.37 | SAG | -110 |  516 | 32 R90S (-48) | kose | 98/100/100/35
 12.30 | SOL |  +96 |  405 | 31 L90S (-52) | kose | 0/2/100/98
 13.04 | SAG | -123 |  560 | 30 R90S (-91) | kose | 94/100/87/30
 13.92 | SOL |  +55 |  297 | 29 L45S (-110) | kose | 31/80/93/84
 14.73 | SOL | +112 |  517 | 28 L90S (-98) | kose | 30/100/100/99
 15.51 | SAG |   -0 |   34 | 28 L90S (+207) | ters_kipirti | 96/72/31/16
 16.11 | SOL |  +99 |  486 | 26 L90C (-25) | kose | 1/100/100/100
 16.93 | SOL |  +86 |  423 | 25 L90C (+14) | kose | 18/60/97/94
 17.67 | SOL |  +89 |  433 | 24 L90C (+12) | kose | 21/100/100/97
 18.95 | SAG |  -98 |  454 | 22 R90C (-57) | kose | 100/100/100/0
 19.64 | SOL | +100 |  504 | 21 L90C (-59) | kose | 10/93/92/86
 20.34 | SOL |  +81 |  424 | 20 L90C (+8) | kose | 37/91/85/82
 21.45 | SOL |  +85 |  378 | 19 L90S (-70) | kose | 14/37/94/95
 22.30 | SAG |  -85 |  384 | 18 R90S (-73) | kose | 97/62/12/0
 22.89 | SOL |   +0 |   18 | 17 X (-98) | kavsakta | 24/47/71/81
 23.43 | SOL |  +88 |  387 | 16 L90S (-27) | kose | 0/25/99/98
 24.14 | SOL |  +87 |  398 | 15 L90S (-80) | kose | 9/27/62/87
 24.87 | SOL |  +90 |  409 | 14 L90S (-68) | kose | 0/16/6/99
 25.55 | SAG |   -0 |   32 | 13 X (-143) | kavsakta | 94/100/70/10
 26.23 | SOL |  +86 |  368 | 12 L90S (-66) | kose | 14/1/100/97
 27.50 | SOL |  +88 |  433 | 11 L90C (+0) | kose | 23/100/100/95
 29.37 | SOL |  +15 |  285 | 10 L90C (-101) | kose | 12/100/100/100

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.44 | Sol | 29 | 98 | Yay | S viraj sonu |
| 2 | 2.75 | Sağ | 0 | 100 | Yay | S viraj 2 |
| 3 | 3.51 | Sağ | 0 | 84 | Yay | S viraj 1 |
| 4 | 4.75 | Sol | 9 | 100 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.31 | Sağ | 0 | 100 | Yay | kesikli bölüm |
| 6 | 6.12 | Sol | 1 | 100 | Yay | sağ üst yuvarlak köşe |
| 7 | 6.82 | Sol | 32 | 100 | Yay | çapraz sonu |
| 8 | 7.67 | Sağ | 3 | 100 | Yay | çapraz başlangıcı |
| 9 | 8.37 | Sağ | 0 | 0 | Keskin | iç basamak |
| 10 | 9.13 | Sol | 4 | 56 | Yay | üst kenar sonu köşesi |
| 11 | 10.34 | Sol | 24 | 43 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 11.37 | Sağ | 35 | 100 | Yay | zikzak 3. köşe |
| 13 | 12.30 | Sol | 0 | 2 | Keskin | zikzak 2. köşe |
| 14 | 13.04 | Sağ | 30 | 87 | Yay | zikzak 1. köşe |
| 15 | 13.92 | Sol | 31 | 80 | Yay | zikzak girişi |
| 16 | 14.73 | Sol | 30 | 100 | Yay | sol kenar köşesi |
| 17 | 15.51 | Sağ | 16 | 31 | Keskin | sol kenar köşesi |
| 18 | 16.11 | Sol | 1 | 100 | Yay | yuvarlak kare 3. köşe |
| 19 | 16.93 | Sol | 18 | 60 | Yay | yuvarlak kare 2. köşe |
| 20 | 17.67 | Sol | 21 | 100 | Yay | yuvarlak kare 1. köşe |
| 21 | 18.95 | Sağ | 0 | 100 | Yay | yuvarlak kare girişi |
| 22 | 19.64 | Sol | 10 | 93 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 20.34 | Sol | 37 | 91 | Yay | sol alt yuvarlak köşe |
| 24 | 21.45 | Sol | 14 | 37 | Keskin | alt basamak |
| 25 | 22.30 | Sağ | 0 | 12 | Keskin | kare çıkışı |
| 26 | 22.89 | Sol | 24 | 47 | Keskin | sağ kare kavşağı (2. geçiş) |
| 27 | 23.43 | Sol | 0 | 25 | Keskin | sağ kare 3. köşe |
| 28 | 24.14 | Sol | 9 | 27 | Keskin | sağ kare 2. köşe |
| 29 | 24.87 | Sol | 0 | 16 | Keskin | sağ kare 1. köşe |
| 30 | 25.55 | Sağ | 10 | 70 | Yay | sağ kare kavşağı (1. geçiş) |
| 31 | 26.23 | Sol | 14 | 1 | Keskin | sağ kare girişi |
| 32 | 27.50 | Sol | 23 | 100 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.36 | 1.36 | Sol | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.44 | 1.44 | Sol | 29 | altı | S viraj sonu | 1.44 sn dönüş başladı (okuma 29), 91° / 437 ms |
| 1.77 | 1.78 | Sol | 19 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.80 | 1.80 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.74 | 2.74 | Sağ | 57 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.77 | 2.77 | Sağ | 69 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.81 | 2.83 | Sol | 67 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.12 | 3.12 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.50 | 3.50 | Sağ | 44 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.53 | 3.53 | Sağ | 44 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.80 | 3.81 | Sağ | 22 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.84 | 3.84 | Sağ | 28 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.70 | 4.71 | Sol | 67 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.75 | 4.75 | Sol | 9 | altı | kesikli bölümün alt köşesi | 4.75 sn dönüş başladı (okuma 9), 109° / 510 ms |
| 4.78 | 4.78 | Sol | 49 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.09 | 5.10 | Sol | 73 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.31 | 5.31 | Sağ | 54 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.32 | 5.33 | Sağ | 11 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.39 | 5.40 | Sağ | 28 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.44 | 5.44 | Sağ | 38 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.51 | 5.52 | Sol | 53 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 58 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.14 | 6.14 | Sol | 62 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.42 | 6.43 | Sol | 13 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.46 | 6.46 | Sol | 35 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.81 | 6.82 | Sol | 32 | altı | çapraz sonu | 6.82 sn dönüş başladı (okuma 32), 62° / 324 ms, keskin köşe |
| 6.87 | 6.88 | Sol | 34 | altı | çapraz sonu | Yeni dönüş yok |
| 7.05 | 7.05 | Sol | 28 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.09 | 7.09 | Sol | 63 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.66 | 7.66 | Sağ | 50 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.69 | 7.70 | Sağ | 18 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.89 | 7.89 | Sağ | 37 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.92 | 7.92 | Sağ | 60 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.38 | 8.38 | Sağ | 11 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.66 | 8.67 | Sağ | 22 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.70 | 8.70 | Sağ | 8 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.15 | 9.15 | Sol | 45 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.39 | 9.39 | Sol | 38 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.42 | 9.42 | Sol | 31 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.28 | 10.29 | Sol | 62 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.34 | 10.34 | Sol | 24 | altı | sol üst köşe (bitişten önce) | 10.34 sn dönüş başladı (okuma 24), 138° / 549 ms, keskin köşe |
| 10.36 | 10.36 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.81 | 10.81 | Sol | 54 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.84 | 10.84 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.37 | 11.37 | Sağ | 35 | üstü veya eşit | zikzak 3. köşe | 11.37 sn dönüş başladı (okuma 35), 110° / 516 ms, keskin köşe |
| 11.39 | 11.40 | Sağ | 14 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.79 | 11.79 | Sağ | 43 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.81 | 11.81 | Sağ | 40 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.29 | 12.29 | Sol | 53 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.32 | 12.32 | Sol | 59 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.35 | 12.35 | Sağ | 71 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.60 | 12.63 | Sol | 8 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.04 | 13.04 | Sağ | 30 | altı | zikzak 1. köşe | 13.04 sn dönüş başladı (okuma 30), 123° / 560 ms, keskin köşe |
| 13.07 | 13.07 | Sağ | 64 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.47 | 13.47 | Sol | 73 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.51 | 13.51 | Sağ | 40 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.63 | 13.64 | Sol | 74 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.90 | 13.93 | Sol | 14 | altı | zikzak girişi | 13.92 sn dönüş başladı (okuma 31), 55° / 297 ms, keskin köşe |
| 13.99 | 14.02 | Sol | 11 | altı | zikzak girişi | Yeni dönüş yok |
| 14.11 | 14.13 | Sol | 8 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.16 | 14.16 | Sol | 43 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.22 | 14.39 | Sağ | 48 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.22 | 14.39 | Sol | 48 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.43 | 14.44 | Sağ | 69 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.71 | 14.74 | Sol | 8 | altı | sol kenar köşesi | 14.73 sn dönüş başladı (okuma 30), 112° / 517 ms, keskin köşe |
| 15.14 | 15.14 | Sol | 40 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.17 | 15.17 | Sol | 35 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.50 | 15.51 | Sağ | 16 | altı | sol kenar köşesi | 15.51 sn dönüş başladı (okuma 16), 0° / 34 ms, keskin köşe |
| 15.53 | 15.53 | Sağ | 23 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.54 | 15.54 | Sol | 40 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.56 | 15.56 | Sol | 64 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.10 | 16.10 | Sol | 39 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.49 | 16.49 | Sol | 39 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.52 | 16.52 | Sol | 48 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.93 | 16.93 | Sol | 18 | altı | yuvarlak kare 2. köşe | 16.93 sn dönüş başladı (okuma 18), 86° / 423 ms |
| 16.95 | 16.95 | Sol | 31 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.96 | 16.98 | Sağ | 60 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.99 | 16.99 | Sol | 74 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 17.23 | 17.23 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.27 | 17.28 | Sol | 20 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.67 | 17.67 | Sol | 21 | altı | yuvarlak kare 1. köşe | 17.67 sn dönüş başladı (okuma 21), 89° / 433 ms |
| 17.69 | 17.69 | Sol | 14 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.74 | 17.77 | Sağ | 69 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.00 | 18.00 | Sol | 44 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.03 | 18.04 | Sol | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.42 | 18.42 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.43 | 18.43 | Sol | 30 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.44 | 18.45 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.45 | 18.45 | Sol | 30 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.94 | 18.94 | Sağ | 45 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.97 | 18.97 | Sağ | 58 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 19.29 | 19.29 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.32 | 19.33 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.63 | 19.64 | Sol | 10 | altı | sol alt yuvarlak köşe 2 | 19.64 sn dönüş başladı (okuma 10), 100° / 504 ms |
| 19.66 | 19.68 | Sol | 10 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.05 | 20.05 | Sol | 39 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.07 | 20.07 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.34 | 20.34 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe | 20.34 sn dönüş başladı (okuma 37), 81° / 424 ms |
| 20.37 | 20.37 | Sol | 22 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.64 | 20.66 | Sol | 32 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.69 | 20.70 | Sol | 29 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.45 | 21.45 | Sol | 14 | altı | alt basamak | 21.45 sn dönüş başladı (okuma 14), 85° / 378 ms, keskin köşe |
| 21.47 | 21.47 | Sol | 32 | altı | alt basamak | Yeni dönüş yok |
| 21.73 | 21.73 | Sol | 15 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.77 | 21.77 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.29 | 22.29 | Sağ | 38 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 22.30 | 22.30 | Sağ | 14 | altı | kare çıkışı | Yeni dönüş yok |
| 22.59 | 22.59 | Sağ | 28 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.63 | 22.63 | Sağ | 47 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 24 | altı | sağ kare kavşağı (2. geçiş) | 22.89 sn dönüş başladı (okuma 24), 0° / 18 ms |
| 22.91 | 22.91 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.93 | 22.93 | Sol | 29 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 22.93 | 22.95 | Sağ | 24 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.43 | 23.43 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.45 | 23.45 | Sol | 66 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.72 | 23.72 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.75 | 23.76 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.13 | 24.14 | Sol | 9 | altı | sağ kare 2. köşe | 24.14 sn dönüş başladı (okuma 9), 87° / 398 ms, keskin köşe |
| 24.16 | 24.16 | Sol | 44 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.43 | 24.43 | Sol | 39 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.46 | 24.47 | Sol | 25 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.87 | 24.87 | Sol | 64 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 24.88 | 24.88 | Sol | 60 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 25.18 | 25.18 | Sol | 47 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 25.21 | 25.22 | Sol | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 25.54 | 25.55 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) | 25.55 sn dönüş başladı (okuma 10), 0° / 32 ms |
| 25.57 | 25.58 | Sağ | 22 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.58 | 25.58 | Sol | 25 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.61 | 25.61 | Sol | 23 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.18 | 26.19 | Sol | 69 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 26.23 | 26.23 | Sol | 14 | altı | sağ kare girişi | 26.23 sn dönüş başladı (okuma 14), 86° / 368 ms, keskin köşe |
| 26.25 | 26.25 | Sol | 40 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 26.51 | 26.51 | Sol | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.54 | 26.54 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.44 | 27.46 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 27.49 | 27.50 | Sol | 23 | altı | sağ alt yuvarlak köşe | 27.50 sn dönüş başladı (okuma 23), 88° / 433 ms |
| 27.52 | 27.53 | Sol | 8 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.82 | 27.82 | Sol | 41 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.85 | 27.86 | Sol | 13 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.30 | 29.30 | Sol | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 29.37 | 29.37 | Sol | 12 | altı | S viraj sonu | 29.37 sn dönüş başladı (okuma 12), 15° / 285 ms |
| 29.39 | 29.39 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 29.43 | 29.43 | Sol | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 29.46 | 29.59 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 29.50 | 29.56 | Sağ | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.6, 8 R90C 3.4, 7 L90C 4.8, 6 GAP 5.5, 5 L90C 6.2, 4 L60S 6.9, 3 R60S 7.8, 2 R90S 8.4, 1 L90S 9.2, 34 L90S 10.4, 33 L45S 10.8, 32 R90S 11.5, 31 L90S 12.4, 30 R90S 13.2, 29 L45S 14.1, 28 L90S 14.9, 27 X 15.8, 26 L90C 16.1, 25 L90C 16.9, 24 L90C 17.6, 23 X 18.5, 22 R90C 19.0, 21 L90C 19.8, 20 L90C 20.3, 19 L90S 21.6, 18 R90S 22.4, 17 X 23.1, 16 L90S 23.5, 15 L90S 24.2, 14 L90S 25.0, 13 X 25.8, 12 L90S 26.3, 11 L90C 27.5

Gorseller:
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_kart.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_donusler.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_genel.png
- docs/analiz/pyb2_yay_64mm_v32_075_yagli_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_yon.png
