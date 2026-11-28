# Kosu analizi: 2026-11-26-pb-v25-kosu2

Kaynak: YOGUN bellek kaydi (2508 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 26.69 sn.
Son durum: DUR. Donus 34 (kose 30, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.5 sn. Ani teker komut degisimi 119 (4.4/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 14.6 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 17.1 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +6 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 21.4 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti
- eleman 13 X, 24.1 sn: K algisi yok, donus -, yon degisimi -17 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  761 |  4.1 /  1.0 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  772 |  1.7 /  0.5 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  706 |  6.2 /  2.3 |  4.1 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  556 | 13.5 /  3.1 |  7.8 | 3 |  87% | 1
 1 L90S  -> 34 L90S  |  616 |  740 | 11.6 /  3.5 |  0.0 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  681 |  8.2 /  2.9 |  5.1 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  697 |  7.7 /  2.4 |  6.6 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  555 | 18.8 /  5.3 |  7.0 | 1 |  72% | 1
30 R90S  -> 29 L45S  |  324 |  709 |  2.7 /  0.9 |  0.0 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  668 | 11.0 /  3.3 |  4.7 | 3 |  93% | 1
24 L90C  -> 23 X     |  280 |  662 | 12.7 /  4.1 |  9.6 | 0 | 100% | 0
23 X     -> 22 R90C  |  452 |  763 |  0.8 /  0.1 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  593 | 19.6 /  5.8 |  8.0 | 1 |  89% | 0
19 L90S  -> 18 R90S  |  340 |  718 |  4.3 /  1.4 | 10.5 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  767 |  0.7 /  0.3 |  0.0 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  533 | 18.0 /  4.7 |  6.2 | 1 |  45% | 1
13 X     -> 12 L90S  |  388 |  742 | 10.1 /  3.3 |  3.8 | 2 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  721 | 14.3 /  3.7 |  2.6 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  784 |  5.8 /  1.8 |  2.2 | 0 |  87% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.51 | SOL |  +89 |  412 | 10 L90C (-16) | kose | 25/42/81/77
  2.77 | SAG |  -76 |  324 | 9 R90C (-16) | kose | 90/90/41/18
  3.46 | SAG |  -76 |  338 | 8 R90C (-22) | kose | 91/82/66/31
  4.64 | SOL |  +79 |  346 | 7 L90C (-17) | kose | 25/73/93/80
  5.81 | SOL |  +76 |  336 | 5 L90C (-17) | kose | 24/30/83/86
  6.46 | SOL |  +49 |  244 | 4 L60S (-32) | kose | 13/12/91/85
  7.24 | SAG |  -52 |  268 | 3 R60S (-28) | kose | 89/67/54/14
  7.90 | SAG |  -96 |  438 | 2 R90S (-20) | kose | 93/87/68/6
  8.56 | SOL |  +86 |  387 | 1 L90S (-75) | kose | 31/82/84/87
  9.81 | SOL | +132 |  525 | 34 L90S (-40) | kose | 24/81/86/81
 10.78 | SAG |  -91 |  404 | 32 R90S (-50) | kose | 92/86/69/28
 11.58 | SOL |  +94 |  409 | 31 L90S (-38) | kose | 0/87/85/81
 12.20 | SAG | -100 |  476 | 30 R90S (-83) | kose | 96/90/94/33
 13.20 | SOL |  +33 |  178 | 29 L45S (-20) | kose | 21/59/83/85
 13.78 | SOL |  +90 |  402 | 28 L90S (-34) | kose | 5/73/78/85
 14.44 | SOL |   -0 |   10 | 28 L90S (+220) | kose | 4/76/72/84
 15.00 | SOL |  +72 |  299 | 26 L90C (-12) | kose | 9/32/92/85
 15.70 | SOL |  +75 |  343 | 25 L90C (+0) | kose | 18/39/83/83
 16.40 | SOL |  +68 |  297 | 24 L90C (-9) | kose | 15/87/93/85
 17.09 | SOL |   +0 |    8 | 23 X (+38) | kavsakta | 27/66/64/53
 17.59 | SAG |  -83 |  378 | 22 R90C (-41) | kose | 91/81/63/29
 18.26 | SOL |  +66 |  298 | 21 L90C (+3) | kose | 23/46/95/85
 18.78 | SOL |  +56 |  250 | 20 L90C (-27) | kose | 32/79/91/80
 19.32 | SOL |  +28 |  195 | 20 L90C (+136) | kose | 33/81/87/86
 19.92 | SOL |  +81 |  376 | 19 L90S (-49) | kose | 26/75/77/84
 20.72 | SAG |  -93 |  422 | 18 R90S (-50) | kose | 89/82/38/2
 21.33 | SOL |   +1 |   30 | 17 X (-95) | kavsakta | 0/69/84/86
 21.83 | SOL |  +89 |  398 | 16 L90S (-31) | kose | 33/85/83/83
 22.57 | SOL |  +90 |  411 | 15 L90S (-40) | kose | 11/69/88/74
 23.27 | SOL | +100 |  464 | 14 L90S (-56) | kose | 0/57/83/85
 23.97 | SAG |  -24 |  203 | 13 X (-135) | kavsakta | 97/91/96/23
 24.74 | SOL |  +87 |  394 | 12 L90S (-35) | kose | 16/64/84/82
 25.97 | SOL |  +58 |  251 | 11 L90C (+16) | kose | 25/55/85/87
 27.11 | SAG |   +0 |    8 | - | duzeltme | 54/39/31/22

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.51 | Sol | 25 | 42 | Keskin | S viraj sonu |
| 2 | 2.77 | Sağ | 18 | 41 | Keskin | S viraj 2 |
| 3 | 3.46 | Sağ | 31 | 66 | Yay | S viraj 1 |
| 4 | 4.64 | Sol | 25 | 73 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.81 | Sol | 24 | 30 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.46 | Sol | 13 | 12 | Keskin | çapraz sonu |
| 7 | 7.24 | Sağ | 14 | 54 | Yay | çapraz başlangıcı |
| 8 | 7.90 | Sağ | 6 | 68 | Yay | iç basamak |
| 9 | 8.56 | Sol | 31 | 82 | Yay | üst kenar sonu köşesi |
| 10 | 9.81 | Sol | 24 | 81 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.78 | Sağ | 28 | 69 | Yay | zikzak 3. köşe |
| 12 | 11.58 | Sol | 0 | 87 | Yay | zikzak 2. köşe |
| 13 | 12.20 | Sağ | 33 | 94 | Yay | zikzak 1. köşe |
| 14 | 13.20 | Sol | 21 | 59 | Yay | zikzak girişi |
| 15 | 13.78 | Sol | 5 | 73 | Yay | sol kenar köşesi |
| 16 | 14.44 | Sol | 4 | 76 | Yay | sol kenar köşesi |
| 17 | 15.00 | Sol | 9 | 32 | Keskin | yuvarlak kare 3. köşe |
| 18 | 15.70 | Sol | 18 | 39 | Keskin | yuvarlak kare 2. köşe |
| 19 | 16.40 | Sol | 15 | 87 | Yay | yuvarlak kare 1. köşe |
| 20 | 17.09 | Sol | 27 | 66 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 17.59 | Sağ | 29 | 63 | Yay | yuvarlak kare girişi |
| 22 | 18.26 | Sol | 23 | 46 | Keskin | sol alt yuvarlak köşe 2 |
| 23 | 18.78 | Sol | 32 | 79 | Yay | sol alt yuvarlak köşe |
| 24 | 19.32 | Sol | 33 | 81 | Yay | sol alt yuvarlak köşe |
| 25 | 19.92 | Sol | 26 | 75 | Yay | alt basamak |
| 26 | 20.72 | Sağ | 2 | 38 | Keskin | kare çıkışı |
| 27 | 21.33 | Sol | 0 | 69 | Yay | sağ kare kavşağı (2. geçiş) |
| 28 | 21.83 | Sol | 33 | 85 | Yay | sağ kare 3. köşe |
| 29 | 22.57 | Sol | 11 | 69 | Yay | sağ kare 2. köşe |
| 30 | 23.27 | Sol | 0 | 57 | Yay | sağ kare 1. köşe |
| 31 | 23.97 | Sağ | 23 | 96 | Yay | sağ kare kavşağı (1. geçiş) |
| 32 | 24.74 | Sol | 16 | 64 | Yay | sağ kare girişi |
| 33 | 25.97 | Sol | 25 | 55 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.06 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.09 | 0.09 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.43 | 1.44 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.46 | 1.47 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.47 | 1.48 | Sağ | 45 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 25 | altı | S viraj sonu | 1.51 sn dönüş başladı (okuma 25), 89° / 412 ms |
| 1.52 | 1.53 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.53 | 1.54 | Sol | 21 | altı | S viraj sonu | Yeni dönüş yok |
| 1.55 | 1.55 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.57 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.85 | 1.85 | Sol | 49 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.88 | 1.88 | Sol | 49 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.93 | 1.94 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.70 | 2.73 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.77 | 2.77 | Sağ | 18 | altı | S viraj 2 | 2.77 sn dönüş başladı (okuma 18), 76° / 324 ms |
| 2.79 | 2.81 | Sağ | 15 | altı | S viraj 2 | Yeni dönüş yok |
| 2.83 | 2.84 | Sol | 72 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.01 | 3.01 | Sağ | 41 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.04 | 3.06 | Sağ | 17 | altı | S viraj 1 | Yeni dönüş yok |
| 3.40 | 3.42 | Sağ | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.45 | 3.46 | Sağ | 31 | altı | S viraj 1 | 3.46 sn dönüş başladı (okuma 31), 76° / 338 ms |
| 3.49 | 3.50 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 3.72 | 3.73 | Sağ | 15 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.76 | 3.76 | Sağ | 43 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.64 | 4.64 | Sol | 25 | altı | kesikli bölümün alt köşesi | 4.64 sn dönüş başladı (okuma 25), 79° / 346 ms |
| 4.66 | 4.67 | Sol | 15 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.91 | 4.92 | Sol | 12 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.94 | 4.95 | Sol | 23 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.75 | 5.75 | Sol | 70 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.81 | 5.81 | Sol | 24 | altı | sağ üst yuvarlak köşe | 5.81 sn dönüş başladı (okuma 24), 76° / 336 ms |
| 5.83 | 5.84 | Sol | 22 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.08 | 6.08 | Sol | 42 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.45 | 6.46 | Sol | 13 | altı | çapraz sonu | 6.46 sn dönüş başladı (okuma 13), 49° / 244 ms, keskin köşe |
| 6.49 | 6.51 | Sol | 13 | altı | çapraz sonu | Yeni dönüş yok |
| 6.60 | 6.61 | Sol | 29 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.65 | 6.66 | Sol | 24 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.23 | 7.24 | Sağ | 14 | altı | çapraz başlangıcı | 7.24 sn dönüş başladı (okuma 14), 52° / 268 ms, keskin köşe |
| 7.27 | 7.28 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.41 | 7.42 | Sağ | 23 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.46 | 7.46 | Sağ | 15 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.90 | 7.90 | Sağ | 58 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.92 | 7.92 | Sağ | 52 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.27 | 8.27 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.30 | 8.30 | Sağ | 56 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.55 | 8.57 | Sol | 15 | altı | üst kenar sonu köşesi | 8.56 sn dönüş başladı (okuma 31), 86° / 387 ms, keskin köşe |
| 8.64 | 8.65 | Sol | 23 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.88 | 8.89 | Sol | 34 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.92 | 8.93 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.76 | 9.77 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.81 | 9.81 | Sol | 24 | altı | sol üst köşe (bitişten önce) | 9.81 sn dönüş başladı (okuma 24), 132° / 525 ms, keskin köşe |
| 9.83 | 9.83 | Sol | 28 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.10 | 10.10 | Sol | 74 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 10.26 | 10.27 | Sol | 16 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.29 | 10.30 | Sol | 17 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.70 | 10.74 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.78 | 10.78 | Sağ | 28 | altı | zikzak 3. köşe | 10.78 sn dönüş başladı (okuma 28), 91° / 404 ms, keskin köşe |
| 10.80 | 10.81 | Sağ | 15 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 11.11 | 11.11 | Sağ | 66 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.13 | 11.14 | Sağ | 15 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.57 | 11.57 | Sol | 41 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.59 | 11.59 | Sol | 21 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.92 | 11.92 | Sol | 37 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.94 | 11.94 | Sol | 15 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.18 | 12.21 | Sağ | 17 | altı | zikzak 1. köşe | 12.20 sn dönüş başladı (okuma 33), 100° / 476 ms, keskin köşe |
| 12.32 | 12.32 | Sağ | 26 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.62 | 12.63 | Sağ | 40 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.66 | 12.67 | Sağ | 22 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.89 | 12.89 | Sol | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.04 | 13.11 | Sağ | 52 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.04 | 13.12 | Sol | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.18 | 13.20 | Sol | 21 | altı | zikzak girişi | 13.20 sn dönüş başladı (okuma 21), 33° / 178 ms, keskin köşe |
| 13.25 | 13.27 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.33 | 13.33 | Sol | 13 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.39 | 13.39 | Sağ | 73 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.73 | 13.74 | Sol | 71 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.78 | 13.78 | Sol | 56 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.79 | 13.80 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 14.12 | 14.15 | Sol | 20 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.43 | 14.43 | Sol | 56 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.45 | 14.45 | Sağ | 9 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.46 | 14.46 | Sol | 54 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.47 | 14.47 | Sağ | 43 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.98 | 15.00 | Sol | 9 | altı | yuvarlak kare 3. köşe | 15.00 sn dönüş başladı (okuma 9), 72° / 299 ms |
| 15.23 | 15.23 | Sol | 71 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.25 | 15.25 | Sol | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.69 | 15.70 | Sol | 18 | altı | yuvarlak kare 2. köşe | 15.70 sn dönüş başladı (okuma 18), 75° / 343 ms |
| 15.71 | 15.72 | Sol | 11 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.76 | 15.76 | Sağ | 59 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.79 | 15.81 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.88 | 15.91 | Sol | 63 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.97 | 15.98 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.98 | 15.99 | Sağ | 72 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.00 | 16.00 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.39 | 16.40 | Sol | 15 | altı | yuvarlak kare 1. köşe | 16.40 sn dönüş başladı (okuma 15), 68° / 297 ms |
| 16.43 | 16.44 | Sol | 23 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.47 | 16.48 | Sağ | 61 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.61 | 16.61 | Sol | 70 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.64 | 16.66 | Sol | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.09 | 17.09 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.09 | 17.09 | Sol | 27 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.09 sn dönüş başladı (okuma 27), 0° / 8 ms |
| 17.11 | 17.11 | Sol | 34 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.11 | 17.13 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 17.53 | 17.55 | Sağ | 58 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.59 | 17.59 | Sağ | 29 | altı | yuvarlak kare girişi | 17.59 sn dönüş başladı (okuma 29), 83° / 378 ms |
| 17.62 | 17.63 | Sağ | 34 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 17.88 | 17.88 | Sağ | 43 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.91 | 17.92 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.17 | 18.20 | Sol | 63 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.25 | 18.26 | Sol | 23 | altı | sol alt yuvarlak köşe 2 | 18.26 sn dönüş başladı (okuma 23), 66° / 298 ms |
| 18.28 | 18.29 | Sol | 14 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 18.48 | 18.49 | Sol | 12 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.52 | 18.52 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.77 | 18.78 | Sol | 32 | altı | sol alt yuvarlak köşe | 18.78 sn dönüş başladı (okuma 32), 56° / 250 ms |
| 18.82 | 18.86 | Sol | 14 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.88 | 18.95 | Sol | 9 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.94 | 18.94 | Sağ | 74 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.00 | 19.02 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.31 | 19.33 | Sol | 15 | altı | sol alt yuvarlak köşe | 19.32 sn dönüş başladı (okuma 33), 28° / 195 ms |
| 19.43 | 19.45 | Sol | 12 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 19.92 | 19.92 | Sol | 26 | altı | alt basamak | 19.92 sn dönüş başladı (okuma 26), 81° / 376 ms, keskin köşe |
| 19.94 | 19.94 | Sol | 21 | altı | alt basamak | Yeni dönüş yok |
| 20.24 | 20.24 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.27 | 20.27 | Sol | 51 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.72 | 20.72 | Sağ | 51 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.73 | 20.75 | Sağ | 8 | altı | kare çıkışı | Yeni dönüş yok |
| 21.07 | 21.07 | Sağ | 41 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.10 | 21.10 | Sağ | 53 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.32 | 21.32 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.35 | 21.35 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.36 | 21.36 | Sağ | 46 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.39 | 21.39 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.77 | 21.83 | Sol | 33 | altı | sağ kare 3. köşe | 21.83 sn dönüş başladı (okuma 33), 89° / 398 ms, keskin köşe |
| 21.86 | 21.86 | Sol | 55 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.89 | 21.92 | Sol | 66 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 22.16 | 22.16 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.18 | 22.18 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.56 | 22.57 | Sol | 11 | altı | sağ kare 2. köşe | 22.57 sn dönüş başladı (okuma 11), 90° / 411 ms, keskin köşe |
| 22.57 | 22.58 | Sağ | 72 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.59 | 22.59 | Sol | 43 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.91 | 22.91 | Sol | 58 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 23.27 | 23.27 | Sol | 42 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 23.28 | 23.29 | Sol | 15 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 23.68 | 23.68 | Sol | 17 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 23.94 | 23.98 | Sağ | 9 | altı | sağ kare kavşağı (1. geçiş) | 23.97 sn dönüş başladı (okuma 23), 24° / 203 ms |
| 24.03 | 24.03 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.07 | 24.10 | Sağ | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.70 | 24.70 | Sol | 73 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 24.74 | 24.74 | Sol | 16 | altı | sağ kare girişi | 24.74 sn dönüş başladı (okuma 16), 87° / 394 ms, keskin köşe |
| 24.76 | 24.76 | Sol | 49 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 25.06 | 25.06 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.10 | 25.10 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.91 | 25.92 | Sol | 66 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.96 | 25.97 | Sol | 25 | altı | sağ alt yuvarlak köşe | 25.97 sn dönüş başladı (okuma 25), 58° / 251 ms |
| 26.00 | 26.02 | Sol | 14 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.12 | 26.14 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.17 | 26.18 | Sol | 8 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.09 | 27.13 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 27.11 sn dönüş başladı (okuma 22), 0° / 8 ms |
| 27.11 | 27.15 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 2.8, 8 R90C 3.5, 7 L90C 4.7, 6 GAP 5.3, 5 L90C 5.8, 4 L60S 6.5, 3 R60S 7.3, 2 R90S 8.0, 1 L90S 8.7, 34 L90S 9.9, 33 L45S 10.2, 32 R90S 10.9, 31 L90S 11.6, 30 R90S 12.4, 29 L45S 13.2, 28 L90S 13.8, 27 X 14.7, 26 L90C 15.0, 25 L90C 15.7, 24 L90C 16.4, 23 X 17.1, 22 R90C 17.7, 21 L90C 18.3, 20 L90C 18.8, 19 L90S 20.0, 18 R90S 20.8, 17 X 21.5, 16 L90S 21.9, 15 L90S 22.6, 14 L90S 23.4, 13 X 24.2, 12 L90S 24.8, 11 L90C 25.9

Gorseller:
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-kosu2_kart.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-kosu2_donusler.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-kosu2_genel.png
- docs/analiz/pb_v25_sarjli_kosu3/2026-11-26-pb-v25-kosu2_yon.png
