# Kosu analizi: 2026-11-25-pb-v1-fix-kosu1

Kaynak: YOGUN bellek kaydi (2776 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 90, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 13900 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 33 (kose 31, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.4 sn. Ani teker komut degisimi 79 (2.6/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 16.5 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 19.4 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 24.0 sn: K algisi yok, donus -, yon degisimi -7 -> duz gecti
- eleman 13 X, 26.9 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  585 | 11.9 /  3.9 |  9.9 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  597 | 11.6 /  3.5 | 12.7 | 4 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  606 |  8.4 /  2.8 | 12.2 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  550 | 13.3 /  4.6 | 13.4 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  590 | 20.6 /  5.8 | 10.3 | 5 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  593 | 17.8 /  5.0 |  5.0 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  577 | 12.6 /  4.4 | 11.9 | 2 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  575 | 18.2 /  6.4 |  9.0 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  580 | 17.3 /  6.7 |  5.4 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  571 | 21.2 /  6.5 |  9.4 | 2 |  92% | 1
24 L90C  -> 23 X     |  280 |  587 |  7.1 /  2.4 |  6.7 | 3 |  88% | 1
23 X     -> 22 R90C  |  452 |  606 |  1.6 /  0.5 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  603 |  6.5 /  1.5 |  3.3 | 0 |  98% | 1
19 L90S  -> 18 R90S  |  340 |  575 | 16.0 /  5.5 |  4.7 | 3 | 100% | 0
17 X     -> 16 L90S  |  292 |  602 |  5.0 /  1.4 |  6.2 | 2 | 100% | 0
14 L90S  -> 13 X     |  288 |  563 | 14.1 /  4.7 | 12.1 | 2 |  85% | 1
13 X     -> 12 L90S  |  388 |  598 |  9.3 /  3.0 | 15.3 | 4 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  606 |  7.3 /  2.4 | 11.0 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.61 | SOL |  +60 |  310 | 10 L90C (-2) | kose | 17/43/87/78
  3.08 | SAG |  -64 |  307 | 9 R90C (+1) | kose | 77/90/25/32
  3.84 | SAG |  -66 |  325 | 8 R90C (+9) | kose | 95/92/17/5
  5.25 | SOL |  +57 |  279 | 7 L90C (-2) | kose | 28/68/87/90
  6.55 | SOL |  +71 |  366 | 5 L90C (+0) | kose | 27/20/80/92
  7.32 | SOL |  +36 |  188 | 4 L60S (-10) | kose | 31/41/86/87
  8.14 | SAG |  -46 |  252 | 3 R60S (-22) | kose | 92/64/27/9
  8.92 | SAG |  -82 |  397 | 2 R90S (-47) | kose | 94/82/8/2
  9.71 | SOL |  +73 |  365 | 1 L90S (-31) | kose | 6/11/87/89
 11.14 | SOL | +118 |  542 | 34 L90S (-43) | kose | 22/64/84/89
 12.27 | SAG |  -82 |  421 | 32 R90S (-46) | kose | 89/54/57/4
 13.18 | SOL |  +69 |  315 | 31 L90S (-10) | kose | 1/25/82/84
 13.94 | SAG |  -88 |  391 | 30 R90S (-21) | kose | 93/85/18/0
 15.06 | SOL |  +28 |  186 | 29 L45S (+28) | kose | 20/86/87/92
 15.59 | SOL |  +73 |  345 | 28 L90S (-16) | kose | 20/19/91/91
 16.31 | SOL |   +0 |    4 | 28 L90S (+218) | kose | 24/66/58/48
 17.03 | SOL |  +59 |  289 | 26 L90C (-2) | kose | 22/19/90/91
 17.79 | SOL |  +54 |  259 | 25 L90C (-27) | kose | 10/21/85/88
 18.52 | SOL |  +56 |  268 | 24 L90C (-10) | kose | 19/81/93/87
 19.25 | SOL |   +0 |   16 | 24 L90C (+287) | kose | 2/47/66/86
 19.89 | SAG |  -58 |  281 | 22 R90C (+9) | kose | 91/90/27/19
 20.54 | SOL |  +60 |  319 | 21 L90C (-17) | kose | 20/61/94/91
 21.15 | SOL |  +48 |  231 | 20 L90C (-55) | kose | 33/70/83/89
 22.26 | SOL |  +75 |  386 | 19 L90S (-94) | kose | 9/67/86/90
 23.23 | SAG |  -74 |  407 | 18 R90S (-37) | kose | 95/12/31/5
 23.90 | SAG |   -1 |   28 | 17 X (-99) | kavsakta | 91/82/0/13
 24.55 | SOL |  +78 |  414 | 16 L90S (-25) | kose | 6/52/81/89
 25.35 | SOL |  +68 |  355 | 15 L90S (-30) | kose | 25/78/1/71
 26.08 | SOL |  +77 |  409 | 14 L90S (-32) | kose | 21/88/29/93
 26.83 | SOL |   +1 |    5 | 13 X (-116) | kavsakta | 28/50/86/85
 27.65 | SOL |  +66 |  303 | 12 L90S (-20) | kose | 10/6/88/87
 29.06 | SOL |  +50 |  258 | 11 L90C (+10) | kose | 19/65/92/93
 29.72 | SOL |   +8 |  167 | 11 L90C (+152) | kose | 26/94/87/87

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 33 tetik, 18 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.61 | Sol | 17 | 43 | Keskin | S viraj sonu |
| 2 | 3.08 | Sağ | 32 | 25 | Keskin | S viraj 2 |
| 3 | 3.84 | Sağ | 5 | 17 | Keskin | S viraj 1 |
| 4 | 5.25 | Sol | 28 | 68 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.55 | Sol | 27 | 20 | Keskin | sağ üst yuvarlak köşe |
| 6 | 7.32 | Sol | 31 | 41 | Keskin | çapraz sonu |
| 7 | 8.14 | Sağ | 9 | 27 | Keskin | çapraz başlangıcı |
| 8 | 8.92 | Sağ | 2 | 8 | Keskin | iç basamak |
| 9 | 9.71 | Sol | 6 | 11 | Keskin | üst kenar sonu köşesi |
| 10 | 11.14 | Sol | 22 | 64 | Yay | sol üst köşe (bitişten önce) |
| 11 | 12.27 | Sağ | 4 | 57 | Yay | zikzak 3. köşe |
| 12 | 13.18 | Sol | 1 | 25 | Keskin | zikzak 2. köşe |
| 13 | 13.94 | Sağ | 0 | 18 | Keskin | zikzak 1. köşe |
| 14 | 15.06 | Sol | 20 | 86 | Yay | zikzak girişi |
| 15 | 15.59 | Sol | 20 | 19 | Keskin | sol kenar köşesi |
| 16 | 16.31 | Sol | 24 | 66 | Yay | sol kenar köşesi |
| 17 | 17.03 | Sol | 22 | 19 | Keskin | yuvarlak kare 3. köşe |
| 18 | 17.79 | Sol | 10 | 21 | Keskin | yuvarlak kare 2. köşe |
| 19 | 18.52 | Sol | 19 | 81 | Yay | yuvarlak kare 1. köşe |
| 20 | 19.25 | Sol | 2 | 47 | Keskin | yuvarlak kare 1. köşe |
| 21 | 19.89 | Sağ | 19 | 27 | Keskin | yuvarlak kare girişi |
| 22 | 20.54 | Sol | 20 | 61 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 21.15 | Sol | 33 | 70 | Yay | sol alt yuvarlak köşe |
| 24 | 22.26 | Sol | 9 | 67 | Yay | alt basamak |
| 25 | 23.23 | Sağ | 5 | 31 | Keskin | kare çıkışı |
| 26 | 23.90 | Sağ | 13 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 27 | 24.55 | Sol | 6 | 52 | Yay | sağ kare 3. köşe |
| 28 | 25.35 | Sol | 25 | 78 | Yay | sağ kare 2. köşe |
| 29 | 26.08 | Sol | 21 | 88 | Yay | sağ kare 1. köşe |
| 30 | 26.83 | Sol | 28 | 50 | Yay | sağ kare kavşağı (1. geçiş) |
| 31 | 27.65 | Sol | 10 | 6 | Keskin | sağ kare girişi |
| 32 | 29.06 | Sol | 19 | 65 | Yay | sağ alt yuvarlak köşe |
| 33 | 29.72 | Sol | 26 | 94 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.51 | 1.53 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.55 | 1.56 | Sağ | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.55 | 1.56 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.61 | 1.61 | Sol | 17 | altı | S viraj sonu | 1.61 sn dönüş başladı (okuma 17), 60° / 310 ms |
| 1.63 | 1.63 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.66 | 1.66 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.80 | 1.83 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.86 | 1.88 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.95 | 1.98 | Sol | 53 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.10 | 2.14 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.16 | 2.21 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.42 | 2.48 | Sol | 62 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.73 | 2.77 | Sol | 59 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.99 | 2.99 | Sağ | 73 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.08 | 3.08 | Sağ | 32 | altı | S viraj 2 | 3.08 sn dönüş başladı (okuma 32), 64° / 307 ms |
| 3.09 | 3.12 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.11 | 3.11 | Sağ | 26 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.30 | 3.31 | Sağ | 24 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.34 | 3.35 | Sağ | 23 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.73 | 3.77 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.81 | 3.83 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.87 | 3.88 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.06 | 4.07 | Sağ | 38 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.11 | 4.11 | Sağ | 22 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.24 | 5.25 | Sol | 28 | altı | kesikli bölümün alt köşesi | 5.25 sn dönüş başladı (okuma 28), 57° / 279 ms |
| 5.29 | 5.31 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.42 | 5.45 | Sol | 31 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.48 | 5.50 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.47 | 6.51 | Sol | 64 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.55 | 6.55 | Sol | 27 | altı | sağ üst yuvarlak köşe | 6.55 sn dönüş başladı (okuma 27), 71° / 366 ms |
| 6.57 | 6.58 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.80 | 6.81 | Sol | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.84 | 6.85 | Sol | 12 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.30 | 7.33 | Sol | 12 | altı | çapraz sonu | 7.32 sn dönüş başladı (okuma 31), 36° / 188 ms, keskin köşe |
| 7.43 | 7.45 | Sol | 11 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.13 | 8.14 | Sağ | 9 | altı | çapraz başlangıcı | 8.14 sn dönüş başladı (okuma 9), 46° / 252 ms, keskin köşe |
| 8.17 | 8.19 | Sağ | 21 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.28 | 8.29 | Sağ | 38 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.33 | 8.34 | Sağ | 23 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.94 | 8.94 | Sağ | 34 | altı | iç basamak | Yeni dönüş yok |
| 9.24 | 9.24 | Sağ | 38 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.27 | 9.27 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.70 | 9.70 | Sol | 50 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.73 | 9.74 | Sol | 27 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.00 | 10.00 | Sol | 41 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.03 | 10.03 | Sol | 10 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.07 | 11.09 | Sol | 65 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.13 | 11.14 | Sol | 22 | altı | sol üst köşe (bitişten önce) | 11.14 sn dönüş başladı (okuma 22), 118° / 542 ms, keskin köşe |
| 11.16 | 11.18 | Sol | 8 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.52 | 11.52 | Sol | 72 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.60 | 11.61 | Sol | 32 | altı | zikzak çıkışı | Yeni dönüş yok |
| 11.64 | 11.65 | Sol | 9 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.16 | 12.21 | Sağ | 64 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.27 | 12.27 | Sağ | 42 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.29 | 12.29 | Sağ | 48 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.61 | 12.62 | Sağ | 22 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.64 | 12.65 | Sağ | 20 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.17 | 13.17 | Sol | 36 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 13.20 | 13.21 | Sol | 24 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.42 | 13.42 | Sol | 15 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.45 | 13.46 | Sol | 33 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.82 | 13.86 | Sağ | 61 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.93 | 13.93 | Sağ | 52 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.95 | 13.95 | Sağ | 17 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.24 | 14.24 | Sağ | 72 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.27 | 14.28 | Sağ | 10 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.51 | 14.51 | Sol | 68 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.76 | 14.76 | Sağ | 70 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.78 | 14.78 | Sağ | 74 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.80 | 14.84 | Sol | 62 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.81 | 14.84 | Sağ | 57 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 15.04 | 15.06 | Sol | 20 | altı | zikzak girişi | 15.06 sn dönüş başladı (okuma 20), 28° / 186 ms, keskin köşe |
| 15.19 | 15.19 | Sol | 18 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.53 | 15.55 | Sol | 63 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.58 | 15.59 | Sol | 20 | altı | sol kenar köşesi | 15.59 sn dönüş başladı (okuma 20), 73° / 345 ms, keskin köşe |
| 15.61 | 15.62 | Sol | 10 | altı | sol kenar köşesi | Yeni dönüş yok |
| 15.84 | 15.85 | Sol | 30 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.88 | 15.89 | Sol | 28 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.26 | 16.26 | Sol | 72 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.31 | 16.31 | Sağ | 48 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.31 | 16.32 | Sol | 24 | altı | sol kenar köşesi | 16.31 sn dönüş başladı (okuma 24), 0° / 4 ms, keskin köşe |
| 16.34 | 16.34 | Sağ | 52 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.34 | 16.34 | Sol | 39 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.03 | 17.03 | Sol | 22 | altı | yuvarlak kare 3. köşe | 17.03 sn dönüş başladı (okuma 22), 59° / 289 ms |
| 17.06 | 17.07 | Sol | 15 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.25 | 17.25 | Sol | 45 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.27 | 17.28 | Sol | 14 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.69 | 17.71 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 17.78 | 17.79 | Sol | 10 | altı | yuvarlak kare 2. köşe | 17.79 sn dönüş başladı (okuma 10), 54° / 259 ms |
| 17.81 | 17.82 | Sol | 14 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 17.86 | 17.88 | Sağ | 63 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 17.96 | 17.98 | Sol | 22 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.02 | 18.03 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.44 | 18.44 | Sol | 74 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.51 | 18.52 | Sol | 19 | altı | yuvarlak kare 1. köşe | 18.52 sn dönüş başladı (okuma 19), 56° / 268 ms |
| 18.56 | 18.58 | Sol | 23 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.57 | 18.58 | Sağ | 63 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.68 | 18.73 | Sol | 8 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.76 | 18.76 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.23 | 19.23 | Sol | 39 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 19.25 | 19.26 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.25 | 19.26 | Sol | 8 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.28 | 19.28 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.80 | 19.83 | Sağ | 59 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 19.88 | 19.89 | Sağ | 19 | altı | yuvarlak kare girişi | 19.89 sn dönüş başladı (okuma 19), 58° / 281 ms |
| 19.93 | 19.96 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.05 | 20.08 | Sağ | 14 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.12 | 20.13 | Sağ | 27 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.49 | 20.49 | Sol | 71 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.53 | 20.54 | Sol | 20 | altı | sol alt yuvarlak köşe 2 | 20.54 sn dönüş başladı (okuma 20), 60° / 319 ms |
| 20.57 | 20.59 | Sol | 21 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 20.75 | 20.78 | Sol | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.81 | 20.83 | Sol | 10 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.14 | 21.16 | Sol | 12 | altı | sol alt yuvarlak köşe | 21.15 sn dönüş başladı (okuma 33), 48° / 231 ms |
| 21.20 | 21.29 | Sol | 12 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.36 | 21.38 | Sol | 18 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.26 | 22.26 | Sol | 9 | altı | alt basamak | 22.26 sn dönüş başladı (okuma 9), 75° / 386 ms, keskin köşe |
| 22.29 | 22.30 | Sol | 12 | altı | alt basamak | Yeni dönüş yok |
| 22.57 | 22.58 | Sol | 25 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.61 | 22.61 | Sol | 34 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.19 | 23.21 | Sol | 67 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 23.26 | 23.26 | Sağ | 51 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 23.57 | 23.60 | Sağ | 11 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.89 | 23.90 | Sağ | 13 | altı | sağ kare kavşağı (2. geçiş) | 23.90 sn dönüş başladı (okuma 13), 1° / 28 ms |
| 23.93 | 23.93 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.93 | 23.93 | Sağ | 18 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.95 | 23.95 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.01 | 24.02 | Sağ | 72 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.57 | 24.57 | Sol | 37 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 24.89 | 24.89 | Sol | 9 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.91 | 24.91 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 25.31 | 25.35 | Sağ | 66 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.34 | 25.35 | Sol | 25 | altı | sağ kare 2. köşe | 25.35 sn dönüş başladı (okuma 25), 68° / 355 ms, keskin köşe |
| 25.37 | 25.37 | Sol | 10 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 25.64 | 25.64 | Sol | 37 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.67 | 25.67 | Sol | 45 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.08 | 26.08 | Sol | 21 | altı | sağ kare 1. köşe | 26.08 sn dönüş başladı (okuma 21), 77° / 409 ms, keskin köşe |
| 26.10 | 26.11 | Sol | 13 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 26.41 | 26.42 | Sol | 31 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.44 | 26.44 | Sol | 39 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.83 | 26.84 | Sol | 28 | altı | sağ kare kavşağı (1. geçiş) | 26.83 sn dönüş başladı (okuma 28), 1° / 5 ms |
| 26.84 | 26.84 | Sağ | 46 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.86 | 26.89 | Sol | 31 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 26.87 | 26.87 | Sağ | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.93 | 26.93 | Sol | 74 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 27.59 | 27.62 | Sol | 68 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 27.64 | 27.68 | Sol | 10 | altı | sağ kare girişi | 27.65 sn dönüş başladı (okuma 10), 66° / 303 ms, keskin köşe |
| 27.88 | 27.89 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.91 | 27.92 | Sol | 9 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 28.96 | 28.99 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 29.05 | 29.06 | Sol | 19 | altı | sağ alt yuvarlak köşe | 29.06 sn dönüş başladı (okuma 19), 50° / 258 ms |
| 29.11 | 29.20 | Sol | 8 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.25 | 29.28 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.71 | 29.72 | Sol | 26 | altı | sağ alt yuvarlak köşe | 29.72 sn dönüş başladı (okuma 26), 8° / 167 ms |
| 29.75 | 29.75 | Sol | 53 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.75 | 29.78 | Sağ | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.78 | 29.80 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 3.0, 8 R90C 3.8, 7 L90C 5.3, 6 GAP 6.1, 5 L90C 6.6, 4 L60S 7.3, 3 R60S 8.2, 2 R90S 9.0, 1 L90S 9.8, 34 L90S 11.3, 33 L45S 11.6, 32 R90S 12.4, 31 L90S 13.2, 30 R90S 14.0, 29 L45S 14.9, 28 L90S 15.6, 27 X 16.7, 26 L90C 17.0, 25 L90C 17.8, 24 L90C 18.5, 23 X 19.5, 22 R90C 19.9, 21 L90C 20.6, 20 L90C 21.2, 19 L90S 22.3, 18 R90S 23.3, 17 X 24.1, 16 L90S 24.6, 15 L90S 25.4, 14 L90S 26.2, 13 X 27.0, 12 L90S 27.7, 11 L90C 29.0

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-fix-kosu1_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-fix-kosu1_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-fix-kosu1_yon.png
