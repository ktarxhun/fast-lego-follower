# Kosu analizi: 2026-11-28-pyb2-yay-64mm-070-kosu2

Kaynak: YOGUN bellek kaydi (2622 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 31.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 100, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 29.90 sn.
Son durum: DUR. Donus 33 (kose 28, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 12.4 sn. Ani teker komut degisimi 95 (3.1/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 16.5 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 19.4 sn: K algisi yok, donus -, yon degisimi -5 -> duz gecti
- eleman 17 X, 24.2 sn: K algisi VAR, donus -, yon degisimi +4 -> duz gecti
- eleman 13 X, 27.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  627 |  7.1 /  1.9 |  3.4 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  609 |  5.0 /  1.7 |  2.6 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  562 | 14.4 /  3.2 |  4.4 | 0 |  97% | 1
 2 R90S  ->  1 L90S  |  316 |  506 | 12.2 /  3.7 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  607 |  5.1 /  1.1 |  4.2 | 1 |  98% | 1
33 L45S  -> 32 R90S  |  324 |  560 | 10.0 /  2.4 |  5.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  538 |  6.6 /  1.8 |  6.5 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  536 | 10.0 /  2.1 |  5.5 | 0 |  71% | 1
30 R90S  -> 29 L45S  |  324 |  561 | 13.3 /  3.5 |  5.1 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  557 |  5.4 /  1.2 |  4.8 | 3 |  91% | 1
24 L90C  -> 23 X     |  280 |  526 | 19.2 /  5.1 |  6.5 | 2 |  89% | 1
23 X     -> 22 R90C  |  452 |  650 |  2.4 /  0.8 |  0.0 | 1 |  96% | 1
20 L90C  -> 19 L90S  |  540 |  590 | 13.4 /  2.6 |  2.7 | 1 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  561 |  7.3 /  2.0 |  5.4 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  647 |  1.4 /  0.5 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  550 |  6.1 /  1.4 |  6.2 | 1 |  93% | 0
13 X     -> 12 L90S  |  388 |  658 |  2.1 /  0.5 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  614 |  6.4 /  2.1 |  0.0 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  618 | 15.5 /  2.8 |  1.2 | 1 |  91% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.55 | SOL |  +92 |  478 | 10 L90C (+0) | kose | 21/100/99/100
  2.96 | SAG |  -98 |  487 | 9 R90C (-15) | kose | 100/100/100/0
  3.78 | SAG |  -83 |  430 | 8 R90C (+28) | kose | 100/100/100/26
  5.15 | SOL | +108 |  533 | 7 L90C (-28) | kose | 36/100/100/100
  5.73 | SAG |  -25 |  150 | 6 GAP (-62) | duzeltme | 100/100/100/24
  6.62 | SOL |  +98 |  489 | 5 L90C (-39) | kose | 0/100/100/100
  7.42 | SOL |  +52 |  314 | 4 L60S (-40) | kose | 15/100/100/100
  8.25 | SAG |  -62 |  342 | 3 R60S (-62) | kose | 100/84/100/3
  9.00 | SAG |  -82 |  383 | 2 R90S (+0) | kose | 100/73/5/7
  9.75 | SOL |  +84 |  383 | 1 L90S (-60) | kose | 6/11/100/100
 11.08 | SOL | +139 |  579 | 34 L90S (-61) | kose | 1/3/100/100
 12.18 | SAG |  -92 |  409 | 32 R90S (-41) | kose | 100/100/54/24
 13.04 | SOL |  +91 |  393 | 31 L90S (-54) | kose | 2/40/100/100
 13.83 | SAG | -101 |  448 | 30 R90S (-120) | kose | 100/100/100/25
 14.84 | SOL |  +54 |  320 | 29 L45S (-28) | kose | 30/100/100/100
 15.54 | SOL |  +85 |  399 | 28 L90S (+8) | kose | 4/11/25/100
 16.24 | SAG |   +0 |    5 | 28 L90S (+210) | ters_kipirti | 72/50/52/30
 16.89 | SOL |  +98 |  499 | 26 L90C (-26) | kose | 33/100/100/100
 17.73 | SOL |  +86 |  440 | 25 L90C (+10) | kose | 15/94/100/100
 18.53 | SOL |  +94 |  487 | 24 L90C (+12) | kose | 0/100/100/100
 19.34 | SAG |   -1 |   19 | 23 X (-94) | kavsakta | 100/100/0/10
 19.94 | SAG | -102 |  499 | 22 R90C (-62) | kose | 100/100/100/0
 20.63 | SOL | +110 |  581 | 21 L90C (-74) | kose | 6/100/100/95
 21.38 | SOL |  +84 |  477 | 20 L90C (+16) | kose | 15/100/100/96
 22.59 | SOL |  +86 |  397 | 19 L90S (-64) | kose | 5/12/90/100
 23.49 | SAG |  -84 |  382 | 18 R90S (-55) | kose | 100/95/8/5
 24.11 | SOL |   +0 |   12 | 17 X (-100) | kavsakta | 13/6/74/90
 24.73 | SOL |  +93 |  418 | 16 L90S (-42) | kose | 2/33/69/100
 25.48 | SOL |  +79 |  387 | 15 L90S (-47) | kose | 34/3/0/99
 26.20 | SOL |  +87 |  397 | 14 L90S (-57) | kose | 0/2/100/99
 27.66 | SOL |  +85 |  384 | 12 L90S (-51) | kose | 24/3/100/100
 29.02 | SOL |  +92 |  475 | 11 L90C (+3) | kose | 13/100/100/100
 30.82 | SAG |   +0 |    5 | - | duzeltme | 44/0/45/37

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.55 | Sol | 21 | 100 | Yay | S viraj sonu |
| 2 | 2.96 | Sağ | 0 | 100 | Yay | S viraj 2 |
| 3 | 3.78 | Sağ | 26 | 100 | Yay | S viraj 1 |
| 4 | 5.15 | Sol | 36 | 100 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.73 | Sağ | 24 | 100 | Yay | kesikli bölüm |
| 6 | 6.62 | Sol | 0 | 100 | Yay | sağ üst yuvarlak köşe |
| 7 | 7.42 | Sol | 15 | 100 | Yay | çapraz sonu |
| 8 | 8.25 | Sağ | 3 | 100 | Yay | çapraz başlangıcı |
| 9 | 9.00 | Sağ | 7 | 5 | Keskin | iç basamak |
| 10 | 9.75 | Sol | 6 | 11 | Keskin | üst kenar sonu köşesi |
| 11 | 11.08 | Sol | 1 | 3 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 12.18 | Sağ | 24 | 54 | Yay | zikzak 3. köşe |
| 13 | 13.04 | Sol | 2 | 40 | Keskin | zikzak 2. köşe |
| 14 | 13.83 | Sağ | 25 | 100 | Yay | zikzak 1. köşe |
| 15 | 14.84 | Sol | 30 | 100 | Yay | zikzak girişi |
| 16 | 15.54 | Sol | 4 | 11 | Keskin | sol kenar köşesi |
| 17 | 16.24 | Sağ | 30 | 52 | Yay | sol kenar köşesi |
| 18 | 16.89 | Sol | 33 | 100 | Yay | yuvarlak kare 3. köşe |
| 19 | 17.73 | Sol | 15 | 94 | Yay | yuvarlak kare 2. köşe |
| 20 | 18.53 | Sol | 0 | 100 | Yay | yuvarlak kare 1. köşe |
| 21 | 19.34 | Sağ | 10 | 0 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 19.94 | Sağ | 0 | 100 | Yay | yuvarlak kare girişi |
| 23 | 20.63 | Sol | 6 | 100 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 21.38 | Sol | 15 | 100 | Yay | sol alt yuvarlak köşe |
| 25 | 22.59 | Sol | 5 | 12 | Keskin | alt basamak |
| 26 | 23.49 | Sağ | 5 | 8 | Keskin | kare çıkışı |
| 27 | 24.11 | Sol | 13 | 6 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 24.73 | Sol | 2 | 33 | Keskin | sağ kare 3. köşe |
| 29 | 25.48 | Sol | 34 | 3 | Keskin | sağ kare 2. köşe |
| 30 | 26.20 | Sol | 0 | 2 | Keskin | sağ kare 1. köşe |
| 31 | 27.66 | Sol | 24 | 3 | Keskin | sağ kare girişi |
| 32 | 29.02 | Sol | 13 | 100 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.54 | 1.55 | Sol | 21 | altı | S viraj sonu | 1.55 sn dönüş başladı (okuma 21), 92° / 478 ms |
| 1.69 | 1.70 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.73 | 1.73 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.91 | 1.91 | Sol | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.95 | 1.96 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.96 | 2.96 | Sağ | 45 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.99 | 2.99 | Sağ | 44 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.35 | 3.35 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.38 | 3.38 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 3.68 | 3.71 | Sağ | 60 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.78 | 3.78 | Sağ | 26 | altı | S viraj 1 | 3.78 sn dönüş başladı (okuma 26), 83° / 430 ms |
| 3.81 | 3.81 | Sağ | 23 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.12 | 4.12 | Sağ | 28 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.14 | 4.14 | Sağ | 29 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.15 | 5.15 | Sol | 36 | üstü veya eşit | kesikli bölümün alt köşesi | 5.15 sn dönüş başladı (okuma 36), 108° / 533 ms |
| 5.18 | 5.18 | Sol | 52 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.73 | 5.73 | Sağ | 24 | altı | kesikli bölüm | 5.73 sn dönüş başladı (okuma 24), 25° / 150 ms |
| 5.77 | 5.79 | Sağ | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.82 | 5.82 | Sağ | 33 | altı | kesikli bölüm | Yeni dönüş yok |
| 6.61 | 6.61 | Sol | 51 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.64 | 6.64 | Sol | 65 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 7.00 | 7.00 | Sol | 15 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.02 | 7.03 | Sol | 8 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 7.41 | 7.42 | Sol | 15 | altı | çapraz sonu | 7.42 sn dönüş başladı (okuma 15), 52° / 314 ms, keskin köşe |
| 7.45 | 7.45 | Sol | 46 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.67 | 7.67 | Sol | 32 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.24 | 8.24 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.28 | 8.28 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.50 | 8.50 | Sağ | 45 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.52 | 8.52 | Sağ | 37 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.99 | 8.99 | Sağ | 59 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.02 | 9.02 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.29 | 9.29 | Sağ | 30 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.31 | 9.31 | Sağ | 54 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.77 | 9.77 | Sol | 20 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.03 | 10.03 | Sol | 52 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.00 | 11.02 | Sol | 67 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.07 | 11.07 | Sol | 45 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.10 | 11.10 | Sol | 69 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.57 | 11.57 | Sol | 40 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.18 | 12.18 | Sağ | 24 | altı | zikzak 3. köşe | 12.18 sn dönüş başladı (okuma 24), 92° / 409 ms, keskin köşe |
| 12.21 | 12.21 | Sağ | 25 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 12.48 | 12.49 | Sağ | 9 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.52 | 12.52 | Sağ | 21 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.07 | 13.07 | Sol | 50 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 13.08 | 13.10 | Sağ | 66 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 13.34 | 13.34 | Sol | 23 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.37 | 13.37 | Sol | 48 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.74 | 13.76 | Sağ | 64 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 13.83 | 13.83 | Sağ | 25 | altı | zikzak 1. köşe | 13.83 sn dönüş başladı (okuma 25), 101° / 448 ms, keskin köşe |
| 13.86 | 13.86 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.18 | 14.19 | Sağ | 8 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.21 | 14.21 | Sağ | 13 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.83 | 14.84 | Sol | 30 | altı | zikzak girişi | 14.84 sn dönüş başladı (okuma 30), 54° / 320 ms, keskin köşe |
| 14.87 | 14.87 | Sol | 44 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.95 | 14.96 | Sağ | 62 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.96 | 14.96 | Sol | 71 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.05 | 15.06 | Sol | 25 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.10 | 15.10 | Sol | 48 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.53 | 15.53 | Sol | 60 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 15.56 | 15.56 | Sol | 67 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 15.86 | 15.86 | Sol | 33 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.23 | 16.24 | Sol | 19 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.24 | 16.24 | Sağ | 30 | altı | sol kenar köşesi | 16.24 sn dönüş başladı (okuma 30), 0° / 5 ms, keskin köşe |
| 16.26 | 16.26 | Sağ | 55 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.26 | 16.27 | Sol | 13 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.89 | 16.89 | Sol | 33 | altı | yuvarlak kare 3. köşe | 16.89 sn dönüş başladı (okuma 33), 98° / 499 ms |
| 16.91 | 16.91 | Sol | 19 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 17.28 | 17.28 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.30 | 17.32 | Sol | 12 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.63 | 17.65 | Sol | 66 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 17.73 | 17.73 | Sol | 15 | altı | yuvarlak kare 2. köşe | 17.73 sn dönüş başladı (okuma 15), 86° / 440 ms |
| 17.76 | 17.76 | Sol | 17 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 17.78 | 17.78 | Sağ | 73 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 18.09 | 18.10 | Sol | 13 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.42 | 18.42 | Sol | 74 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.46 | 18.46 | Sol | 72 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.53 | 18.53 | Sol | 40 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.55 | 18.55 | Sol | 35 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.91 | 18.91 | Sol | 21 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.94 | 18.94 | Sol | 40 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.33 | 19.34 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | 19.34 sn dönüş başladı (okuma 10), 1° / 19 ms |
| 19.36 | 19.36 | Sol | 19 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.36 | 19.37 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.93 | 19.93 | Sağ | 40 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 19.97 | 19.97 | Sağ | 40 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 20.34 | 20.34 | Sağ | 33 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.36 | 20.38 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.47 | 20.48 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.53 | 20.62 | Sol | 14 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.66 | 20.67 | Sol | 23 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 21.09 | 21.10 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.13 | 21.13 | Sol | 32 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.37 | 21.38 | Sol | 15 | altı | sol alt yuvarlak köşe | 21.38 sn dönüş başladı (okuma 15), 84° / 477 ms |
| 21.41 | 21.41 | Sol | 39 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.74 | 21.74 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.77 | 21.77 | Sol | 33 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 22.61 | 22.61 | Sol | 33 | altı | alt basamak | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 29 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.48 | 23.48 | Sağ | 58 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 23.51 | 23.51 | Sağ | 43 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 23.79 | 23.79 | Sağ | 23 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 24.11 | 24.11 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) | 24.11 sn dönüş başladı (okuma 13), 0° / 12 ms |
| 24.12 | 24.12 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.14 | 24.14 | Sol | 32 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 24.15 | 24.15 | Sağ | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.70 | 24.70 | Sol | 70 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 25.06 | 25.06 | Sol | 30 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 25.08 | 25.08 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 25.41 | 25.43 | Sağ | 67 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.48 | 25.48 | Sol | 34 | altı | sağ kare 2. köşe | 25.48 sn dönüş başladı (okuma 34), 79° / 387 ms, keskin köşe |
| 25.50 | 25.50 | Sol | 16 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 25.75 | 25.76 | Sol | 15 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.79 | 25.79 | Sol | 50 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.19 | 26.19 | Sol | 42 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 26.23 | 26.23 | Sol | 53 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 26.49 | 26.49 | Sol | 52 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.54 | 26.54 | Sol | 49 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.93 | 26.93 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.93 | 26.93 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.96 | 26.96 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.96 | 26.96 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 27.00 | 27.02 | Sol | 66 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 27.66 | 27.66 | Sol | 24 | altı | sağ kare girişi | 27.66 sn dönüş başladı (okuma 24), 85° / 384 ms, keskin köşe |
| 27.94 | 27.94 | Sol | 34 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.97 | 27.97 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 28.96 | 28.98 | Sol | 71 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 29.02 | 29.02 | Sol | 13 | altı | sağ alt yuvarlak köşe | 29.02 sn dönüş başladı (okuma 13), 92° / 475 ms |
| 29.04 | 29.04 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.38 | 29.38 | Sol | 37 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.41 | 29.42 | Sol | 19 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 30.79 | 30.86 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 30.82 sn dönüş başladı (okuma 37), 0° / 5 ms |
| 30.80 | 30.86 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.5, 9 R90C 3.0, 8 R90C 3.6, 7 L90C 5.2, 6 GAP 5.9, 5 L90C 6.7, 4 L60S 7.5, 3 R60S 8.4, 2 R90S 9.0, 1 L90S 9.9, 34 L90S 11.2, 33 L45S 11.5, 32 R90S 12.3, 31 L90S 13.2, 30 R90S 14.0, 29 L45S 15.0, 28 L90S 15.5, 27 X 16.6, 26 L90C 16.9, 25 L90C 17.7, 24 L90C 18.5, 23 X 19.5, 22 R90C 20.1, 21 L90C 20.8, 20 L90C 21.3, 19 L90S 22.7, 18 R90S 23.6, 17 X 24.3, 16 L90S 24.8, 15 L90S 25.6, 14 L90S 26.3, 13 X 27.1, 12 L90S 27.8, 11 L90C 29.0

Gorseller:
- docs/analiz/pyb2_yay_64mm_080_kosu1/2026-11-28-pyb2-yay-64mm-070-kosu2_kart.png
- docs/analiz/pyb2_yay_64mm_080_kosu1/2026-11-28-pyb2-yay-64mm-070-kosu2_donusler.png
- docs/analiz/pyb2_yay_64mm_080_kosu1/2026-11-28-pyb2-yay-64mm-070-kosu2_genel.png
- docs/analiz/pyb2_yay_64mm_080_kosu1/2026-11-28-pyb2-yay-64mm-070-kosu2_yon.png
