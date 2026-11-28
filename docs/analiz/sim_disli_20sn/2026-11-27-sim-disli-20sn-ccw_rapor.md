# Kosu analizi: 2026-11-27-sim-disli-20sn-ccw

Kaynak: YOGUN bellek kaydi (2055 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 20.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-16, dis +-48. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 19.82 sn.
Son durum: T. Donus 32 (kose 29, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 8.8 sn. Ani teker komut degisimi 132 (6.5/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 10.8 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 23 X, 12.7 sn: K algisi yok, donus -, yon degisimi -9 -> duz gecti
- eleman 17 X, 16.1 sn: K algisi VAR, donus -, yon degisimi +3 -> duz gecti
- eleman 13 X, 18.2 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 | 1027 |  5.7 /  1.9 |  3.2 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 | 1000 | 10.4 /  3.1 |  6.9 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 | 1004 |  4.0 /  1.2 |  0.0 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  809 |  2.7 /  0.7 |  5.2 | 1 |  92% | 1
 1 L90S  -> 34 L90S  |  616 | 1014 | 11.1 /  3.9 |  2.3 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  950 |  4.9 /  1.7 |  5.8 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  839 | 12.2 /  3.8 |  6.2 | 0 |  86% | 1
31 L90S  -> 30 R90S  |  316 |  786 |  1.1 /  0.2 |  0.0 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  895 |  9.8 /  3.0 |  5.9 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  941 |  4.1 /  1.1 |  0.0 | 2 |  88% | 1
24 L90C  -> 23 X     |  280 |  973 |  7.6 /  2.4 |  6.8 | 3 |  82% | 1
23 X     -> 22 R90C  |  452 | 1078 |  7.4 /  2.9 |  3.4 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 | 1014 | 11.5 /  3.9 |  5.5 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  883 | 10.6 /  3.3 |  6.3 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 | 1080 |  2.5 /  0.8 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  904 |  2.0 /  0.6 |  0.0 | 1 |  82% | 1
13 X     -> 12 L90S  |  388 | 1135 |  2.2 /  0.8 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  950 | 19.6 /  6.9 |  2.9 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 | 1080 |  3.5 /  1.4 |  4.6 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.01 | SOL |  +82 |  314 | 10 L90C (-23) | kose | 27/72/90/90
  1.81 | SAG |  -77 |  298 | 9 R90C (-18) | kose | 90/90/78/16
  2.27 | SAG |  -66 |  264 | 8 R90C (-11) | kose | 90/90/86/18
  3.07 | SOL |  +72 |  276 | 7 L90C (-11) | kose | 30/75/90/90
  3.96 | SOL |  +84 |  324 | 5 L90C (-28) | kose | 13/84/90/90
  4.54 | SOL |  +42 |  182 | 4 L60S (-34) | kose | 26/38/90/90
  5.12 | SAG |  -49 |  202 | 3 R60S (-45) | kose | 90/90/9/28
  5.51 | SAG |  -86 |  342 | 2 R90S (-43) | kose | 90/90/27/27
  6.12 | SOL |  +94 |  360 | 1 L90S (-73) | kose | 10/16/90/90
  7.03 | SOL |  +97 |  376 | 34 L90S (-40) | kose | 9/5/90/90
  7.52 | SOL |  +23 |  134 | 33 L45S (+28) | kose | 19/90/90/90
  7.96 | SAG |  -95 |  372 | 32 R90S (-39) | kose | 90/90/19/19
  8.59 | SOL |  +88 |  328 | 31 L90S (-110) | kose | 31/18/90/90
  9.18 | SAG |  -96 |  372 | 30 R90S (-43) | kose | 90/90/16/14
  9.85 | SOL |  +31 |  134 | 29 L45S (-60) | kose | 21/90/90/90
 10.15 | SOL |  +87 |  342 | 28 L90S (-54) | kose | 28/36/90/90
 10.75 | SAG |   -0 |    6 | 27 X (-145) | kavsakta | 88/77/29/27
 11.04 | SOL |  +79 |  300 | 26 L90C (-20) | kose | 22/79/90/90
 11.61 | SOL |  +70 |  270 | 25 L90C (-12) | kose | 19/76/90/90
 12.08 | SOL |  +67 |  262 | 24 L90C (-18) | kose | 17/84/90/90
 12.64 | SAG |   +0 |    4 | 23 X (-146) | kavsakta | 79/61/36/10
 13.15 | SAG |  -80 |  306 | 22 R90C (-31) | kose | 90/90/87/18
 13.72 | SOL |  +76 |  298 | 21 L90C (-21) | kose | 25/72/90/90
 14.15 | SOL |  +71 |  292 | 20 L90C (-33) | kose | 20/87/90/90
 15.03 | SOL |  +99 |  380 | 19 L90S (-49) | kose | 10/7/90/90
 15.69 | SAG |  -88 |  330 | 18 R90S (-40) | kose | 90/90/25/28
 16.45 | SOL |  +94 |  362 | 16 L90S (-46) | kose | 10/10/90/90
 17.01 | SOL |  +80 |  344 | 15 L90S (-32) | kose | 28/0/0/90
 17.55 | SOL |  +81 |  324 | 14 L90S (-28) | kose | 10/0/79/90
 18.08 | SAG |   -0 |    6 | 14 L90S (+206) | ters_kipirti | 90/79/54/28
 18.47 | SOL |  +98 |  386 | 12 L90S (-50) | kose | 28/36/90/90
 19.34 | SOL |  +74 |  282 | 11 L90C (-27) | kose | 26/83/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 17 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.01 | Sol | 27 | 72 | Yay | S viraj sonu |
| 2 | 1.81 | Sağ | 16 | 78 | Yay | S viraj 2 |
| 3 | 2.27 | Sağ | 18 | 86 | Yay | S viraj 1 |
| 4 | 3.07 | Sol | 30 | 75 | Yay | kesikli bölümün alt köşesi |
| 5 | 3.96 | Sol | 13 | 84 | Yay | sağ üst yuvarlak köşe |
| 6 | 4.54 | Sol | 26 | 38 | Keskin | çapraz sonu |
| 7 | 5.12 | Sağ | 28 | 9 | Keskin | çapraz başlangıcı |
| 8 | 5.51 | Sağ | 27 | 27 | Keskin | iç basamak |
| 9 | 6.12 | Sol | 10 | 16 | Keskin | üst kenar sonu köşesi |
| 10 | 7.03 | Sol | 9 | 5 | Keskin | sol üst köşe (bitişten önce) |
| 11 | 7.52 | Sol | 19 | 90 | Yay | zikzak çıkışı |
| 12 | 7.96 | Sağ | 19 | 19 | Keskin | zikzak 3. köşe |
| 13 | 8.59 | Sol | 31 | 18 | Keskin | zikzak 2. köşe |
| 14 | 9.18 | Sağ | 14 | 16 | Keskin | zikzak 1. köşe |
| 15 | 9.85 | Sol | 21 | 90 | Yay | zikzak girişi |
| 16 | 10.15 | Sol | 28 | 36 | Keskin | sol kenar köşesi |
| 17 | 10.75 | Sağ | 27 | 29 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 11.04 | Sol | 22 | 79 | Yay | yuvarlak kare 3. köşe |
| 19 | 11.61 | Sol | 19 | 76 | Yay | yuvarlak kare 2. köşe |
| 20 | 12.08 | Sol | 17 | 84 | Yay | yuvarlak kare 1. köşe |
| 21 | 12.64 | Sağ | 10 | 36 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 13.15 | Sağ | 18 | 87 | Yay | yuvarlak kare girişi |
| 23 | 13.72 | Sol | 25 | 72 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 14.15 | Sol | 20 | 87 | Yay | sol alt yuvarlak köşe |
| 25 | 15.03 | Sol | 10 | 7 | Keskin | alt basamak |
| 26 | 15.69 | Sağ | 28 | 25 | Keskin | kare çıkışı |
| 27 | 16.45 | Sol | 10 | 10 | Keskin | sağ kare 3. köşe |
| 28 | 17.01 | Sol | 28 | 0 | Keskin | sağ kare 2. köşe |
| 29 | 17.55 | Sol | 10 | 0 | Keskin | sağ kare 1. köşe |
| 30 | 18.08 | Sağ | 28 | 54 | Yay | sağ kare 1. köşe |
| 31 | 18.47 | Sol | 28 | 36 | Keskin | sağ kare girişi |
| 32 | 19.34 | Sol | 26 | 83 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.01 | 1.01 | Sol | 27 | altı | S viraj sonu | 1.01 sn dönüş başladı (okuma 27), 82° / 314 ms |
| 1.04 | 1.04 | Sol | 46 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.23 | 1.24 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.29 | 1.29 | Sol | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.81 | 1.81 | Sağ | 16 | altı | S viraj 2 | 1.81 sn dönüş başladı (okuma 16), 77° / 298 ms |
| 1.84 | 1.84 | Sağ | 48 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.02 | 2.02 | Sağ | 36 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.07 | 2.07 | Sağ | 25 | altı | S viraj 1 | Yeni dönüş yok |
| 2.27 | 2.27 | Sağ | 18 | altı | S viraj 1 | 2.27 sn dönüş başladı (okuma 18), 66° / 264 ms |
| 2.33 | 2.42 | Sağ | 10 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 2.50 | 2.50 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.07 | 3.07 | Sol | 30 | altı | kesikli bölümün alt köşesi | 3.07 sn dönüş başladı (okuma 30), 72° / 276 ms |
| 3.10 | 3.11 | Sol | 15 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.24 | 3.26 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.31 | 3.31 | Sol | 40 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.96 | 3.96 | Sol | 13 | altı | sağ üst yuvarlak köşe | 3.96 sn dönüş başladı (okuma 13), 84° / 324 ms |
| 4.20 | 4.20 | Sol | 45 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.25 | 4.25 | Sol | 42 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.53 | 4.54 | Sol | 26 | altı | çapraz sonu | 4.54 sn dönüş başladı (okuma 26), 42° / 182 ms, keskin köşe |
| 4.57 | 4.62 | Sol | 13 | altı | çapraz sonu | Yeni dönüş yok |
| 4.68 | 4.69 | Sol | 8 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.12 | 5.12 | Sağ | 28 | altı | çapraz başlangıcı | 5.12 sn dönüş başladı (okuma 28), 49° / 202 ms, keskin köşe |
| 5.15 | 5.15 | Sağ | 32 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 5.22 | 5.23 | Sağ | 25 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 5.28 | 5.29 | Sağ | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 5.51 | 5.51 | Sağ | 27 | altı | iç basamak | 5.51 sn dönüş başladı (okuma 27), 86° / 342 ms, keskin köşe |
| 5.53 | 5.53 | Sağ | 12 | altı | iç basamak | Yeni dönüş yok |
| 5.77 | 5.78 | Sağ | 9 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 5.82 | 5.82 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 10 | altı | üst kenar sonu köşesi | 6.12 sn dönüş başladı (okuma 10), 94° / 360 ms, keskin köşe |
| 6.14 | 6.14 | Sol | 26 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 6.40 | 6.41 | Sol | 9 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 6.45 | 6.45 | Sol | 54 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.03 | 7.03 | Sol | 9 | altı | sol üst köşe (bitişten önce) | 7.03 sn dönüş başladı (okuma 9), 97° / 376 ms, keskin köşe |
| 7.05 | 7.05 | Sol | 61 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 7.31 | 7.31 | Sol | 52 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 7.37 | 7.39 | Sol | 15 | altı | zikzak çıkışı | Yeni dönüş yok |
| 7.51 | 7.52 | Sol | 19 | altı | zikzak çıkışı | 7.52 sn dönüş başladı (okuma 19), 23° / 134 ms, keskin köşe |
| 7.59 | 7.60 | Sol | 22 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 7.96 | 7.96 | Sağ | 19 | altı | zikzak 3. köşe | 7.96 sn dönüş başladı (okuma 19), 95° / 372 ms, keskin köşe |
| 7.98 | 7.98 | Sağ | 47 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 8.25 | 8.26 | Sağ | 18 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 8.30 | 8.30 | Sağ | 47 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 8.58 | 8.59 | Sol | 31 | altı | zikzak 2. köşe | 8.59 sn dönüş başladı (okuma 31), 88° / 328 ms, keskin köşe |
| 8.62 | 8.62 | Sol | 67 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 8.84 | 8.84 | Sol | 28 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 8.88 | 8.89 | Sol | 15 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.18 | 9.18 | Sağ | 14 | altı | zikzak 1. köşe | 9.18 sn dönüş başladı (okuma 14), 96° / 372 ms, keskin köşe |
| 9.20 | 9.20 | Sağ | 43 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 9.48 | 9.48 | Sağ | 27 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 9.52 | 9.52 | Sağ | 34 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 9.85 | 9.85 | Sol | 21 | altı | zikzak girişi | 9.85 sn dönüş başladı (okuma 21), 31° / 134 ms, keskin köşe |
| 9.94 | 9.95 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 10.15 | 10.15 | Sol | 28 | altı | sol kenar köşesi | 10.15 sn dönüş başladı (okuma 28), 87° / 342 ms, keskin köşe |
| 10.41 | 10.41 | Sol | 54 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.46 | 10.46 | Sol | 54 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.75 | 10.75 | Sağ | 27 | altı | yuvarlak kare kavşağı (2. geçiş) | 10.75 sn dönüş başladı (okuma 27), 0° / 6 ms |
| 10.75 | 10.75 | Sol | 27 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 10.77 | 10.77 | Sol | 62 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.04 | 11.04 | Sol | 22 | altı | yuvarlak kare 3. köşe | 11.04 sn dönüş başladı (okuma 22), 79° / 300 ms |
| 11.07 | 11.08 | Sol | 33 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.24 | 11.25 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.30 | 11.30 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.61 | 11.61 | Sol | 19 | altı | yuvarlak kare 2. köşe | 11.61 sn dönüş başladı (okuma 19), 70° / 270 ms |
| 11.64 | 11.66 | Sol | 10 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 11.76 | 11.79 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 11.84 | 11.85 | Sol | 10 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 12.07 | 12.08 | Sol | 17 | altı | yuvarlak kare 1. köşe | 12.08 sn dönüş başladı (okuma 17), 67° / 262 ms |
| 12.13 | 12.23 | Sol | 11 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 12.30 | 12.31 | Sol | 12 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 12.64 | 12.64 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | 12.64 sn dönüş başladı (okuma 10), 0° / 4 ms |
| 12.64 | 12.64 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 12.65 | 12.65 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 12.66 | 12.66 | Sol | 26 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 13.15 | 13.15 | Sağ | 18 | altı | yuvarlak kare girişi | 13.15 sn dönüş başladı (okuma 18), 80° / 306 ms |
| 13.18 | 13.19 | Sağ | 28 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 13.36 | 13.37 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 13.42 | 13.42 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 13.71 | 13.72 | Sol | 25 | altı | sol alt yuvarlak köşe 2 | 13.72 sn dönüş başladı (okuma 25), 76° / 298 ms |
| 13.76 | 13.77 | Sol | 48 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 13.91 | 13.93 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 13.98 | 13.99 | Sol | 14 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 14.15 | 14.15 | Sol | 20 | altı | sol alt yuvarlak köşe | 14.15 sn dönüş başladı (okuma 20), 71° / 292 ms |
| 14.23 | 14.24 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 14.26 | 14.32 | Sol | 9 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 14.40 | 14.41 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 15.03 | 15.03 | Sol | 10 | altı | alt basamak | 15.03 sn dönüş başladı (okuma 10), 99° / 380 ms, keskin köşe |
| 15.05 | 15.05 | Sol | 54 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 15.34 | 15.34 | Sol | 21 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 15.38 | 15.38 | Sol | 61 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 15.69 | 15.69 | Sağ | 28 | altı | kare çıkışı | 15.69 sn dönüş başladı (okuma 28), 88° / 330 ms, keskin köşe |
| 15.71 | 15.71 | Sağ | 10 | altı | kare çıkışı | Yeni dönüş yok |
| 15.94 | 15.94 | Sağ | 36 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.99 | 15.99 | Sağ | 56 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.12 | 16.12 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 16.13 | 16.13 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 16.45 | 16.45 | Sol | 10 | altı | sağ kare 3. köşe | 16.45 sn dönüş başladı (okuma 10), 94° / 362 ms, keskin köşe |
| 16.47 | 16.47 | Sol | 61 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 16.74 | 16.74 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 16.78 | 16.78 | Sol | 54 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 17.01 | 17.01 | Sol | 28 | altı | sağ kare 2. köşe | 17.01 sn dönüş başladı (okuma 28), 80° / 344 ms, keskin köşe |
| 17.03 | 17.03 | Sol | 10 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 17.27 | 17.28 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 17.32 | 17.32 | Sol | 36 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 17.55 | 17.55 | Sol | 10 | altı | sağ kare 1. köşe | 17.55 sn dönüş başladı (okuma 10), 81° / 324 ms, keskin köşe |
| 17.57 | 17.57 | Sol | 28 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 17.79 | 17.80 | Sol | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.84 | 17.84 | Sol | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.08 | 18.08 | Sağ | 28 | altı | sağ kare 1. köşe | 18.08 sn dönüş başladı (okuma 28), 0° / 6 ms, keskin köşe |
| 18.08 | 18.08 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.10 | 18.10 | Sol | 28 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.47 | 18.47 | Sol | 28 | altı | sağ kare girişi | 18.47 sn dönüş başladı (okuma 28), 98° / 386 ms, keskin köşe |
| 18.49 | 18.49 | Sol | 54 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 18.79 | 18.79 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 18.82 | 18.82 | Sol | 10 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 19.34 | 19.34 | Sol | 26 | altı | sağ alt yuvarlak köşe | 19.34 sn dönüş başladı (okuma 26), 74° / 282 ms |
| 19.38 | 19.40 | Sol | 40 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 19.51 | 19.53 | Sol | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 19.58 | 19.59 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.0, 9 R90C 1.8, 8 R90C 2.3, 7 L90C 3.1, 6 GAP 3.6, 5 L90C 4.0, 4 L60S 4.6, 3 R60S 5.2, 2 R90S 5.6, 1 L90S 6.2, 34 L90S 7.1, 33 L45S 7.4, 32 R90S 8.0, 31 L90S 8.6, 30 R90S 9.2, 29 L45S 9.9, 28 L90S 10.2, 27 X 10.9, 26 L90C 11.1, 25 L90C 11.6, 24 L90C 12.1, 23 X 12.8, 22 R90C 13.2, 21 L90C 13.7, 20 L90C 14.2, 19 L90S 15.1, 18 R90S 15.7, 17 X 16.2, 16 L90S 16.5, 15 L90S 17.1, 14 L90S 17.6, 13 X 18.2, 12 L90S 18.5, 11 L90C 19.4

Gorseller:
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-ccw_kart.png
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-ccw_donusler.png
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-ccw_genel.png
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-ccw_yon.png
