# Kosu analizi: pb_v1_vs_r2_550

Kaynak: YOGUN bellek kaydi (3737 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 42.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 95, siyah 21.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 41.62 sn.
Son durum: SOL_BIT. Donus 33 (kose 30, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 14.1 sn. Ani teker komut degisimi 51 (1.2/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 22.8 sn: K algisi yok, donus [('SAG', -22)], yon degisimi -35 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X, 27.0 sn: K algisi VAR, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 33.5 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 13 X, 37.4 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  420 | 10.1 /  3.4 | 12.7 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  426 | 10.7 /  3.3 | 12.9 | 4 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  433 | 14.5 /  4.7 |  8.3 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  437 | 14.0 /  4.9 | 12.3 | 2 |  91% | 1
 1 L90S  -> 34 L90S  |  616 |  426 | 16.6 /  4.5 |  8.2 | 4 |  98% | 1
33 L45S  -> 32 R90S  |  324 |  426 | 16.3 /  5.9 |  5.2 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  430 | 17.6 /  6.3 |  7.4 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  421 | 13.5 /  4.9 |  9.9 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  432 | 17.6 /  6.5 |  5.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  360 | 27.3 /  9.7 |  5.1 | 2 |  71% | 2
24 L90C  -> 23 X     |  280 |  419 | 18.7 /  7.0 |  6.4 | 1 |  91% | 0
23 X     -> 22 R90C  |  452 |  420 | 11.8 /  4.0 | 11.4 | 2 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  425 |  3.8 /  0.8 |  3.5 | 0 |  39% | 0
19 L90S  -> 18 R90S  |  340 |  425 | 14.9 /  5.5 |  5.5 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  428 | 10.3 /  3.0 | 12.3 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  421 | 13.9 /  5.2 |  6.2 | 2 |  91% | 0
13 X     -> 12 L90S  |  388 |  427 |  9.2 /  2.9 | 11.5 | 2 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  424 | 14.8 /  4.4 | 10.3 | 3 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  417 | 11.8 /  3.2 |  7.7 | 3 |  91% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  2.46 | SOL |  +57 |  448 | 10 L90C (+8) | kose | 20/84/96/95
  4.39 | SAG |  -65 |  512 | 9 R90C (-29) | kose | 96/94/97/33
  5.50 | SAG |  -62 |  487 | 8 R90C (-13) | kose | 95/90/90/21
  7.44 | SOL |  +52 |  411 | 7 L90C (-25) | kose | 27/91/91/98
  9.34 | SOL |  +46 |  377 | 5 L90C (+11) | kose | 29/49/90/97
 10.24 | SOL |  +37 |  315 | 4 L60S (-32) | kose | 24/67/90/96
 11.45 | SAG |  -34 |  312 | 3 R60S (-28) | kose | 96/96/96/24
 12.43 | SAG |  -76 |  609 | 2 R90S (-51) | kose | 95/93/74/21
 13.52 | SOL |  +69 |  576 | 1 L90S (-81) | kose | 13/41/72/96
 15.47 | SOL | +120 |  835 | 34 L90S (-70) | kose | 21/55/88/94
 17.00 | SAG |  -67 |  522 | 32 R90S (-34) | kose | 98/96/80/18
 18.17 | SOL |  +65 |  454 | 31 L90S (-13) | kose | 16/29/98/98
 19.17 | SAG |  -86 |  652 | 30 R90S (-38) | kose | 98/94/51/29
 21.08 | SOL |  +19 |  234 | 29 L45S (+44) | kose | 33/93/95/98
 21.58 | SOL |  +60 |  526 | 28 L90S (-25) | kose | 22/29/49/98
 22.48 | SOL |  +12 |  113 | 28 L90S (+259) | kose | 21/22/97/97
 22.78 | SAG |  -22 |  235 | 27 X (-68) | kavsakta | 95/95/95/16
 23.49 | SOL |  +22 |  246 | 26 L90C (-49) | kose | 27/90/92/97
 23.99 | SOL |  +38 |  334 | 26 L90C (+64) | kose | 32/91/90/97
 24.89 | SOL |  +48 |  367 | 25 L90C (+10) | kose | 16/47/94/95
 25.88 | SOL |  +55 |  444 | 24 L90C (+5) | kose | 23/89/89/94
 27.81 | SAG |  -63 |  488 | 22 R90C (-22) | kose | 98/92/92/13
 28.80 | SOL |  +51 |  411 | 21 L90C (-1) | kose | 18/91/87/93
 29.55 | SOL |  +58 |  459 | 20 L90C (-40) | kose | 29/97/95/94
 31.24 | SOL |  +69 |  546 | 19 L90S (-38) | kose | 26/41/93/97
 32.51 | SAG |  -64 |  500 | 18 R90S (-27) | kose | 94/89/45/14
 33.34 | SAG |   -6 |   92 | 17 X (-119) | kavsakta | 95/97/29/28
 34.29 | SOL |  +69 |  565 | 16 L90S (-31) | kose | 34/48/26/97
 35.29 | SOL |  +65 |  480 | 15 L90S (-27) | kose | 28/56/96/95
 36.28 | SOL |  +69 |  531 | 14 L90S (-56) | kose | 16/67/95/95
 38.39 | SOL |  +74 |  575 | 12 L90S (-42) | kose | 19/27/91/95
 40.48 | SOL |  +41 |  344 | 11 L90C (+40) | kose | 19/97/97/96
 42.60 | SOL |   +4 |   92 | - | duzeltme | 29/24/15/61

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 2.46 | Sol | 20 | 84 | Yay | S viraj sonu |
| 2 | 4.39 | Sağ | 33 | 97 | Yay | S viraj 2 |
| 3 | 5.50 | Sağ | 21 | 90 | Yay | S viraj 1 |
| 4 | 7.44 | Sol | 27 | 91 | Yay | kesikli bölümün alt köşesi |
| 5 | 9.34 | Sol | 29 | 49 | Keskin | sağ üst yuvarlak köşe |
| 6 | 10.24 | Sol | 24 | 67 | Yay | çapraz sonu |
| 7 | 11.45 | Sağ | 24 | 96 | Yay | çapraz başlangıcı |
| 8 | 12.43 | Sağ | 21 | 74 | Yay | iç basamak |
| 9 | 13.52 | Sol | 13 | 41 | Keskin | üst kenar sonu köşesi |
| 10 | 15.47 | Sol | 21 | 55 | Yay | sol üst köşe (bitişten önce) |
| 11 | 17.00 | Sağ | 18 | 80 | Yay | zikzak 3. köşe |
| 12 | 18.17 | Sol | 16 | 29 | Keskin | zikzak 2. köşe |
| 13 | 19.17 | Sağ | 29 | 51 | Yay | zikzak 1. köşe |
| 14 | 21.08 | Sol | 33 | 93 | Yay | zikzak girişi |
| 15 | 21.58 | Sol | 22 | 29 | Keskin | sol kenar köşesi |
| 16 | 22.48 | Sol | 21 | 22 | Keskin | sol kenar köşesi |
| 17 | 22.78 | Sağ | 16 | 95 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 23.49 | Sol | 27 | 90 | Yay | yuvarlak kare 3. köşe |
| 19 | 23.99 | Sol | 32 | 91 | Yay | yuvarlak kare 3. köşe |
| 20 | 24.89 | Sol | 16 | 47 | Keskin | yuvarlak kare 2. köşe |
| 21 | 25.88 | Sol | 23 | 89 | Yay | yuvarlak kare 1. köşe |
| 22 | 27.81 | Sağ | 13 | 92 | Yay | yuvarlak kare girişi |
| 23 | 28.80 | Sol | 18 | 91 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 29.55 | Sol | 29 | 97 | Yay | sol alt yuvarlak köşe |
| 25 | 31.24 | Sol | 26 | 41 | Keskin | alt basamak |
| 26 | 32.51 | Sağ | 14 | 45 | Keskin | kare çıkışı |
| 27 | 33.34 | Sağ | 28 | 29 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 34.29 | Sol | 34 | 48 | Keskin | sağ kare 3. köşe |
| 29 | 35.29 | Sol | 28 | 56 | Yay | sağ kare 2. köşe |
| 30 | 36.28 | Sol | 16 | 67 | Yay | sağ kare 1. köşe |
| 31 | 38.39 | Sol | 19 | 27 | Keskin | sağ kare girişi |
| 32 | 40.48 | Sol | 19 | 97 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 2.35 | 2.35 | Sol | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.35 | 2.36 | Sağ | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 2.44 | 2.50 | Sol | 15 | altı | S viraj sonu | 2.46 sn dönüş başladı (okuma 20), 57° / 448 ms |
| 2.77 | 2.84 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 4.39 | 4.44 | Sağ | 12 | altı | S viraj 2 | 4.39 sn dönüş başladı (okuma 33), 65° / 512 ms |
| 4.75 | 4.83 | Sağ | 12 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 5.47 | 5.53 | Sağ | 13 | altı | S viraj 1 | 5.50 sn dönüş başladı (okuma 21), 62° / 487 ms |
| 5.85 | 5.93 | Sağ | 12 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 7.41 | 7.49 | Sol | 17 | altı | kesikli bölümün alt köşesi | 7.44 sn dönüş başladı (okuma 27), 52° / 411 ms |
| 7.68 | 7.80 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 9.33 | 9.38 | Sol | 15 | altı | sağ üst yuvarlak köşe | 9.34 sn dönüş başladı (okuma 29), 46° / 377 ms |
| 9.57 | 9.66 | Sol | 18 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 10.21 | 10.30 | Sol | 12 | altı | çapraz sonu | 10.24 sn dönüş başladı (okuma 24), 37° / 315 ms, keskin köşe |
| 10.41 | 10.48 | Sol | 13 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 11.42 | 11.52 | Sağ | 11 | altı | çapraz başlangıcı | 11.45 sn dönüş başladı (okuma 24), 34° / 312 ms, keskin köşe |
| 11.61 | 11.69 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 12.41 | 12.45 | Sağ | 21 | altı | iç basamak | 12.43 sn dönüş başladı (okuma 21), 76° / 609 ms, keskin köşe |
| 12.89 | 12.95 | Sağ | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 13.51 | 13.53 | Sol | 13 | altı | üst kenar sonu köşesi | 13.52 sn dönüş başladı (okuma 13), 69° / 576 ms, keskin köşe |
| 13.97 | 14.03 | Sol | 13 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 15.46 | 15.50 | Sol | 16 | altı | sol üst köşe (bitişten önce) | 15.47 sn dönüş başladı (okuma 21), 120° / 835 ms, keskin köşe |
| 16.17 | 16.23 | Sol | 14 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 16.99 | 17.03 | Sağ | 13 | altı | zikzak 3. köşe | 17.00 sn dönüş başladı (okuma 18), 67° / 522 ms, keskin köşe |
| 17.37 | 17.44 | Sağ | 15 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 18.17 | 18.20 | Sol | 15 | altı | zikzak 2. köşe | 18.17 sn dönüş başladı (okuma 16), 65° / 454 ms, keskin köşe |
| 18.48 | 18.56 | Sol | 14 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 19.16 | 19.19 | Sağ | 14 | altı | zikzak 1. köşe | 19.17 sn dönüş başladı (okuma 29), 86° / 652 ms, keskin köşe |
| 19.68 | 19.74 | Sağ | 14 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 20.49 | 20.49 | Sağ | 74 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 20.95 | 21.24 | Sol | 12 | altı | zikzak girişi | 21.08 sn dönüş başladı (okuma 33), 19° / 234 ms, keskin köşe |
| 21.58 | 21.60 | Sol | 17 | altı | sol kenar köşesi | 21.58 sn dönüş başladı (okuma 22), 60° / 526 ms, keskin köşe |
| 21.97 | 22.03 | Sol | 16 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.47 | 22.51 | Sol | 16 | altı | sol kenar köşesi | 22.48 sn dönüş başladı (okuma 21), 12° / 113 ms, keskin köşe |
| 22.50 | 22.53 | Sağ | 14 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.71 | 22.93 | Sağ | 15 | altı | yuvarlak kare kavşağı (2. geçiş) | 22.78 sn dönüş başladı (okuma 16), 22° / 235 ms |
| 23.44 | 23.67 | Sol | 15 | altı | yuvarlak kare 3. köşe | 23.49 sn dönüş başladı (okuma 27), 22° / 246 ms |
| 23.97 | 24.03 | Sol | 16 | altı | yuvarlak kare 3. köşe | 23.99 sn dönüş başladı (okuma 32), 38° / 334 ms |
| 24.18 | 24.23 | Sol | 24 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 24.86 | 24.93 | Sol | 14 | altı | yuvarlak kare 2. köşe | 24.89 sn dönüş başladı (okuma 16), 48° / 367 ms |
| 25.09 | 25.19 | Sol | 14 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 25.86 | 25.92 | Sol | 13 | altı | yuvarlak kare 1. köşe | 25.88 sn dönüş başladı (okuma 23), 55° / 444 ms |
| 26.19 | 26.26 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.91 | 26.95 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 26.91 | 26.95 | Sol | 17 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 27.80 | 27.85 | Sağ | 11 | altı | yuvarlak kare girişi | 27.81 sn dönüş başladı (okuma 13), 63° / 488 ms |
| 28.14 | 28.23 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 28.78 | 28.84 | Sol | 16 | altı | sol alt yuvarlak köşe 2 | 28.80 sn dönüş başladı (okuma 18), 51° / 411 ms |
| 29.07 | 29.15 | Sol | 14 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 29.54 | 29.61 | Sol | 16 | altı | sol alt yuvarlak köşe | 29.55 sn dönüş başladı (okuma 29), 58° / 459 ms |
| 29.81 | 29.98 | Sol | 14 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 31.23 | 31.27 | Sol | 15 | altı | alt basamak | 31.24 sn dönüş başladı (okuma 26), 69° / 546 ms, keskin köşe |
| 31.65 | 31.71 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 32.49 | 32.53 | Sağ | 14 | altı | kare çıkışı | 32.51 sn dönüş başladı (okuma 14), 64° / 500 ms, keskin köşe |
| 32.85 | 32.93 | Sağ | 16 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 33.32 | 33.36 | Sağ | 18 | altı | sağ kare kavşağı (2. geçiş) | 33.34 sn dönüş başladı (okuma 28), 6° / 92 ms |
| 33.37 | 33.40 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 34.28 | 34.31 | Sol | 16 | altı | sağ kare 3. köşe | 34.29 sn dönüş başladı (okuma 34), 69° / 565 ms, keskin köşe |
| 34.71 | 34.77 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 35.27 | 35.33 | Sol | 13 | altı | sağ kare 2. köşe | 35.29 sn dönüş başladı (okuma 28), 65° / 480 ms, keskin köşe |
| 35.63 | 35.71 | Sol | 15 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 36.25 | 36.30 | Sol | 15 | altı | sağ kare 1. köşe | 36.28 sn dönüş başladı (okuma 16), 69° / 531 ms, keskin köşe |
| 36.67 | 36.74 | Sol | 14 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 37.25 | 37.30 | Sol | 19 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 37.26 | 37.30 | Sağ | 26 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 38.38 | 38.40 | Sol | 19 | altı | sağ kare girişi | 38.39 sn dönüş başladı (okuma 19), 74° / 575 ms, keskin köşe |
| 38.83 | 38.88 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 40.45 | 40.55 | Sol | 14 | altı | sağ alt yuvarlak köşe | 40.48 sn dönüş başladı (okuma 19), 41° / 344 ms |
| 40.68 | 40.74 | Sol | 15 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 42.55 | 42.64 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 42.60 sn dönüş başladı (okuma 29), 4° / 92 ms |
| 42.60 | 42.67 | Sağ | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 2.4, 9 R90C 4.5, 8 R90C 5.5, 7 L90C 7.5, 6 GAP 8.7, 5 L90C 9.3, 4 L60S 10.3, 3 R60S 11.5, 2 R90S 12.6, 1 L90S 13.7, 34 L90S 15.6, 33 L45S 16.2, 32 R90S 17.1, 31 L90S 18.2, 30 R90S 19.3, 29 L45S 20.6, 28 L90S 21.6, 27 X 23.0, 26 L90C 23.7, 25 L90C 24.9, 24 L90C 25.9, 23 X 27.1, 22 R90C 27.9, 21 L90C 28.8, 20 L90C 29.7, 19 L90S 31.4, 18 R90S 32.6, 17 X 33.7, 16 L90S 34.4, 15 L90S 35.4, 14 L90S 36.4, 13 X 37.6, 12 L90S 38.5, 11 L90C 40.3

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v1_vs_r2_550_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v1_vs_r2_550_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/pb_v1_vs_r2_550_yon.png
