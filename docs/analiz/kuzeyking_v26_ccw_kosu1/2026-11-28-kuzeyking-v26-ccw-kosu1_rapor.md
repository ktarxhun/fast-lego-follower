# Kosu analizi: 2026-11-28-kuzeyking-v26-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2459 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +5 derece (duzeltildi).
TUR SURESI: 26.19 sn.
Son durum: DUR. Donus 36 (kose 31, duzlukte duzeltme 3, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.6 sn. Ani teker komut degisimi 136 (5.1/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 14.3 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 16.7 sn: K algisi VAR, donus -, yon degisimi -1 -> duz gecti
- eleman 17 X, 20.9 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 13 X, 23.5 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  790 |  2.0 /  0.6 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  794 |  2.0 /  0.5 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  734 |  5.7 /  2.1 |  4.3 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  636 | 10.9 /  3.3 | 11.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  758 |  8.5 /  2.3 |  2.1 | 4 |  98% | 1
33 L45S  -> 32 R90S  |  324 |  686 | 11.0 /  3.3 |  5.2 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  720 |  5.1 /  1.5 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  644 | 11.9 /  2.9 |  6.0 | 0 |  68% | 1
30 R90S  -> 29 L45S  |  324 |  664 | 12.8 /  4.0 |  5.2 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  705 |  8.6 /  2.1 |  0.0 | 2 |  93% | 1
24 L90C  -> 23 X     |  280 |  715 |  6.9 /  2.8 |  6.8 | 1 |  89% | 0
23 X     -> 22 R90C  |  452 |  789 |  1.6 /  0.5 |  0.0 | 0 |  96% | 1
20 L90C  -> 19 L90S  |  540 |  714 | 10.9 /  3.7 |  4.0 | 1 |  97% | 1
19 L90S  -> 18 R90S  |  340 |  673 | 14.1 /  4.7 |  5.6 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  802 |  1.1 /  0.3 |  0.0 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  705 |  7.1 /  2.1 |  6.5 | 1 |  86% | 1
13 X     -> 12 L90S  |  388 |  803 |  1.5 /  0.4 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  759 |  8.5 /  2.0 |  2.6 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  764 | 29.6 /  6.5 |  1.6 | 1 |  82% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.08 | SAG |   +0 |    4 | - | duzeltme | 43/30/32/32
  1.16 | SOL |  +65 |  299 | 10 L90C (-2) | kose | 12/66/64/79
  2.32 | SAG |  -69 |  276 | 9 R90C (-12) | kose | 96/98/82/2
  2.97 | SAG |  -70 |  305 | 8 R90C (-4) | kose | 94/93/32/29
  4.11 | SOL |  +70 |  297 | 7 L90C (-23) | kose | 6/59/82/85
  4.82 | SOL |  +49 |  280 | 6 GAP (+87) | duzeltme | 31/97/98/90
  5.49 | SOL |  +78 |  361 | 5 L90C (-17) | kose | 23/0/88/91
  6.11 | SOL |  +51 |  244 | 4 L60S (-36) | kose | 11/28/77/88
  6.87 | SAG |  -48 |  234 | 3 R60S (-23) | kose | 94/72/38/14
  7.49 | SAG |  -95 |  428 | 2 R90S (-12) | kose | 96/84/57/23
  8.22 | SOL |  +80 |  359 | 1 L90S (-39) | kose | 22/84/77/89
  9.37 | SOL | +142 |  607 | 34 L90S (-73) | kose | 18/73/78/84
 10.44 | SAG |  -94 |  414 | 32 R90S (-18) | kose | 92/85/61/22
 11.23 | SOL |  +95 |  430 | 31 L90S (-36) | kose | 29/82/92/88
 11.96 | SAG | -109 |  453 | 30 R90S (-125) | kose | 94/79/72/0
 12.88 | SOL |  +37 |  188 | 29 L45S (-27) | kose | 15/69/81/92
 13.46 | SOL |  +93 |  419 | 28 L90S (-41) | kose | 10/80/81/88
 14.13 | SOL |   -0 |    7 | 28 L90S (+223) | kose | 18/78/86/54
 14.67 | SOL |  +77 |  333 | 26 L90C (-11) | kose | 12/72/86/88
 15.36 | SOL |  +68 |  284 | 25 L90C (+8) | kose | 20/35/85/91
 16.02 | SOL |  +79 |  362 | 24 L90C (-14) | kose | 5/93/97/88
 17.20 | SAG |  -65 |  265 | 22 R90C (-133) | kose | 95/84/72/2
 17.80 | SOL |  +71 |  315 | 21 L90C (-7) | kose | 5/72/82/89
 18.32 | SOL |  +61 |  271 | 20 L90C (-23) | kose | 19/78/85/91
 18.83 | SOL |  +28 |  175 | 20 L90C (+128) | kose | 27/89/88/90
 19.46 | SOL |  +97 |  451 | 19 L90S (-62) | kose | 0/45/87/86
 20.31 | SAG |  -89 |  394 | 18 R90S (-48) | kose | 89/77/35/17
 20.90 | SOL |   +0 |    8 | 17 X (-98) | kavsakta | 6/83/87/88
 21.38 | SOL |  +91 |  413 | 16 L90S (-24) | kose | 6/35/92/88
 22.07 | SOL |  +90 |  404 | 15 L90S (-44) | kose | 7/51/77/70
 22.76 | SOL |  +91 |  412 | 14 L90S (-44) | kose | 0/38/83/90
 23.44 | SOL |   +0 |    5 | 13 X (-124) | kavsakta | 1/57/79/39
 24.03 | SOL |  +92 |  429 | 12 L90S (-43) | kose | 11/61/79/87
 25.25 | SOL |  +56 |  247 | 11 L90C (-4) | kose | 25/88/96/90
 25.81 | SOL |  +27 |  186 | 11 L90C (+144) | kose | 25/98/94/88
 26.80 | SOL |   -0 |    5 | - | duzeltme | 33/37/52/47

## Numaralı dış sensör dönüşleri
İlk tur: 35 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.08 | Sağ | 32 | 32 | Keskin | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 2 | 1.16 | Sol | 12 | 66 | Yay | S viraj sonu |
| 3 | 2.32 | Sağ | 2 | 82 | Yay | S viraj 2 |
| 4 | 2.97 | Sağ | 29 | 32 | Keskin | S viraj 1 |
| 5 | 4.11 | Sol | 6 | 59 | Yay | kesikli bölümün alt köşesi |
| 6 | 4.82 | Sol | 31 | 97 | Yay | kesikli bölüm |
| 7 | 5.49 | Sol | 23 | 0 | Keskin | sağ üst yuvarlak köşe |
| 8 | 6.11 | Sol | 11 | 28 | Keskin | çapraz sonu |
| 9 | 6.87 | Sağ | 14 | 38 | Keskin | çapraz başlangıcı |
| 10 | 7.49 | Sağ | 23 | 57 | Yay | iç basamak |
| 11 | 8.22 | Sol | 22 | 84 | Yay | üst kenar sonu köşesi |
| 12 | 9.37 | Sol | 18 | 73 | Yay | sol üst köşe (bitişten önce) |
| 13 | 10.44 | Sağ | 22 | 61 | Yay | zikzak 3. köşe |
| 14 | 11.23 | Sol | 29 | 82 | Yay | zikzak 2. köşe |
| 15 | 11.96 | Sağ | 0 | 72 | Yay | zikzak 1. köşe |
| 16 | 12.88 | Sol | 15 | 69 | Yay | zikzak girişi |
| 17 | 13.46 | Sol | 10 | 80 | Yay | sol kenar köşesi |
| 18 | 14.13 | Sol | 18 | 78 | Yay | sol kenar köşesi |
| 19 | 14.67 | Sol | 12 | 72 | Yay | yuvarlak kare 3. köşe |
| 20 | 15.36 | Sol | 20 | 35 | Keskin | yuvarlak kare 2. köşe |
| 21 | 16.02 | Sol | 5 | 93 | Yay | yuvarlak kare 1. köşe |
| 22 | 17.20 | Sağ | 2 | 72 | Yay | yuvarlak kare girişi |
| 23 | 17.80 | Sol | 5 | 72 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 18.32 | Sol | 19 | 78 | Yay | sol alt yuvarlak köşe |
| 25 | 18.83 | Sol | 27 | 89 | Yay | sol alt yuvarlak köşe |
| 26 | 19.46 | Sol | 0 | 45 | Keskin | alt basamak |
| 27 | 20.31 | Sağ | 17 | 35 | Keskin | kare çıkışı |
| 28 | 20.90 | Sol | 6 | 83 | Yay | sağ kare kavşağı (2. geçiş) |
| 29 | 21.38 | Sol | 6 | 35 | Keskin | sağ kare 3. köşe |
| 30 | 22.07 | Sol | 7 | 51 | Yay | sağ kare 2. köşe |
| 31 | 22.76 | Sol | 0 | 38 | Keskin | sağ kare 1. köşe |
| 32 | 23.44 | Sol | 1 | 57 | Yay | sağ kare kavşağı (1. geçiş) |
| 33 | 24.03 | Sol | 11 | 61 | Yay | sağ kare girişi |
| 34 | 25.25 | Sol | 25 | 88 | Yay | sağ alt yuvarlak köşe |
| 35 | 25.81 | Sol | 25 | 98 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.19 | Sağ | 18 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 0.08 sn dönüş başladı (okuma 32), 0° / 4 ms |
| 0.07 | 0.19 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |
| 1.08 | 1.09 | Sol | 64 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.10 | 1.13 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.15 | 1.16 | Sol | 12 | altı | S viraj sonu | 1.16 sn dönüş başladı (okuma 12), 65° / 299 ms |
| 1.20 | 1.21 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.20 | 1.23 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.38 | 1.39 | Sol | 32 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.42 | 1.43 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.61 | 1.73 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.24 | 2.27 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.31 | 2.31 | Sağ | 41 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.34 | 2.34 | Sağ | 45 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.37 | 2.37 | Sol | 64 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.52 | 2.53 | Sağ | 9 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.55 | 2.56 | Sağ | 12 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.90 | 2.92 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.97 | 2.97 | Sağ | 29 | altı | S viraj 1 | 2.97 sn dönüş başladı (okuma 29), 70° / 305 ms |
| 3.00 | 3.02 | Sağ | 27 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.19 | 3.21 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.24 | 3.24 | Sağ | 38 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.10 | 4.10 | Sol | 50 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.13 | 4.13 | Sol | 44 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.33 | 4.33 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.35 | 4.37 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.80 | 4.84 | Sol | 12 | altı | kesikli bölüm | 4.82 sn dönüş başladı (okuma 31), 49° / 280 ms |
| 4.89 | 4.92 | Sol | 11 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.08 | 5.08 | Sağ | 33 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.11 | 5.12 | Sağ | 18 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.25 | 5.26 | Sağ | 24 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.29 | 5.29 | Sağ | 39 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.49 | 5.49 | Sol | 23 | altı | sağ üst yuvarlak köşe | 5.49 sn dönüş başladı (okuma 23), 78° / 361 ms |
| 5.51 | 5.51 | Sol | 41 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.77 | 5.78 | Sol | 13 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.80 | 5.80 | Sol | 28 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.10 | 6.11 | Sol | 11 | altı | çapraz sonu | 6.11 sn dönüş başladı (okuma 11), 51° / 244 ms, keskin köşe |
| 6.13 | 6.14 | Sol | 9 | altı | çapraz sonu | Yeni dönüş yok |
| 6.26 | 6.27 | Sol | 16 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.30 | 6.31 | Sol | 13 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.87 | 6.87 | Sağ | 14 | altı | çapraz başlangıcı | 6.87 sn dönüş başladı (okuma 14), 48° / 234 ms, keskin köşe |
| 6.90 | 6.91 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.05 | 7.06 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.49 | 7.49 | Sağ | 23 | altı | iç basamak | 7.49 sn dönüş başladı (okuma 23), 95° / 428 ms, keskin köşe |
| 7.51 | 7.51 | Sağ | 42 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.84 | 7.84 | Sağ | 56 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.87 | 7.87 | Sağ | 49 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.15 | 8.17 | Sol | 68 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.22 | 8.22 | Sol | 22 | altı | üst kenar sonu köşesi | 8.22 sn dönüş başladı (okuma 22), 80° / 359 ms, keskin köşe |
| 8.25 | 8.25 | Sol | 27 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.52 | 8.52 | Sol | 45 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.54 | 8.54 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.31 | 9.33 | Sol | 55 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.37 | 9.37 | Sol | 18 | altı | sol üst köşe (bitişten önce) | 9.37 sn dönüş başladı (okuma 18), 142° / 607 ms, keskin köşe |
| 9.39 | 9.39 | Sol | 36 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.90 | 9.90 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.93 | 9.93 | Sol | 40 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.37 | 10.40 | Sağ | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.44 | 10.44 | Sağ | 22 | altı | zikzak 3. köşe | 10.44 sn dönüş başladı (okuma 22), 94° / 414 ms, keskin köşe |
| 10.77 | 10.78 | Sağ | 24 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.80 | 10.80 | Sağ | 72 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.23 | 11.23 | Sol | 29 | altı | zikzak 2. köşe | 11.23 sn dönüş başladı (okuma 29), 95° / 430 ms, keskin köşe |
| 11.25 | 11.25 | Sol | 40 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.59 | 11.59 | Sol | 62 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.62 | 11.62 | Sol | 43 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.87 | 11.91 | Sağ | 60 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.95 | 11.95 | Sağ | 48 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.97 | 11.98 | Sağ | 8 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.35 | 12.35 | Sağ | 39 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.37 | 12.37 | Sağ | 57 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.72 | 12.80 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.74 | 12.81 | Sol | 58 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.86 | 12.88 | Sol | 15 | altı | zikzak girişi | 12.88 sn dönüş başladı (okuma 15), 37° / 188 ms, keskin köşe |
| 12.93 | 12.97 | Sol | 11 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.03 | 13.03 | Sol | 31 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.42 | 13.44 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.46 | 13.46 | Sol | 10 | altı | sol kenar köşesi | 13.46 sn dönüş başladı (okuma 10), 93° / 419 ms, keskin köşe |
| 13.49 | 13.49 | Sol | 64 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.81 | 13.82 | Sol | 18 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.84 | 13.84 | Sol | 39 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.13 | 14.13 | Sağ | 54 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.13 | 14.13 | Sol | 18 | altı | sol kenar köşesi | 14.13 sn dönüş başladı (okuma 18), 0° / 7 ms, keskin köşe |
| 14.15 | 14.15 | Sol | 41 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.16 | 14.16 | Sağ | 57 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.66 | 14.67 | Sol | 12 | altı | yuvarlak kare 3. köşe | 14.67 sn dönüş başladı (okuma 12), 77° / 333 ms |
| 14.69 | 14.69 | Sol | 48 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.92 | 14.92 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.95 | 14.95 | Sol | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.35 | 15.36 | Sol | 20 | altı | yuvarlak kare 2. köşe | 15.36 sn dönüş başladı (okuma 20), 68° / 284 ms |
| 15.38 | 15.39 | Sol | 16 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.41 | 15.43 | Sağ | 63 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.46 | 15.51 | Sol | 63 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.58 | 15.58 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.62 | 15.62 | Sol | 32 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.00 | 16.01 | Sol | 39 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.04 | 16.05 | Sol | 25 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.05 | 16.08 | Sağ | 65 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.31 | 16.31 | Sol | 41 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.34 | 16.34 | Sol | 46 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.73 | 16.73 | Sol | 59 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.73 | 16.73 | Sağ | 13 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 16.75 | 16.76 | Sol | 15 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 16.76 | 16.76 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.14 | 17.16 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 17.22 | 17.23 | Sağ | 24 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 17.39 | 17.40 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.43 | 17.43 | Sağ | 37 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.79 | 17.79 | Sol | 56 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.82 | 17.82 | Sol | 46 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 18.04 | 18.04 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.07 | 18.08 | Sol | 11 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.32 | 18.32 | Sol | 19 | altı | sol alt yuvarlak köşe | 18.32 sn dönüş başladı (okuma 19), 61° / 271 ms |
| 18.36 | 18.38 | Sol | 28 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.49 | 18.53 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.57 | 18.58 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.82 | 18.84 | Sol | 8 | altı | sol alt yuvarlak köşe | 18.83 sn dönüş başladı (okuma 27), 28° / 175 ms |
| 18.93 | 18.94 | Sol | 24 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 19.45 | 19.45 | Sol | 38 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.47 | 19.47 | Sol | 14 | altı | alt basamak | Yeni dönüş yok |
| 19.84 | 19.84 | Sol | 47 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.30 | 20.31 | Sağ | 17 | altı | kare çıkışı | 20.31 sn dönüş başladı (okuma 17), 89° / 394 ms, keskin köşe |
| 20.33 | 20.33 | Sağ | 45 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.63 | 20.63 | Sağ | 40 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.66 | 20.66 | Sağ | 54 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.89 | 20.89 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.91 | 20.91 | Sağ | 51 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.91 | 20.91 | Sol | 43 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.94 | 20.94 | Sağ | 58 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.98 | 21.01 | Sağ | 64 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.37 | 21.37 | Sol | 71 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.39 | 21.40 | Sol | 8 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 21.72 | 21.72 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.74 | 21.75 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.05 | 22.07 | Sağ | 67 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.06 | 22.06 | Sol | 66 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.09 | 22.09 | Sol | 57 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.41 | 22.41 | Sol | 53 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.75 | 22.75 | Sol | 43 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 22.77 | 22.77 | Sol | 22 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 23.10 | 23.10 | Sol | 39 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.12 | 23.13 | Sol | 8 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.43 | 23.43 | Sol | 51 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.44 | 23.44 | Sağ | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.46 | 23.47 | Sağ | 18 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 23.46 | 23.47 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 23.50 | 23.52 | Sol | 59 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.03 | 24.03 | Sol | 11 | altı | sağ kare girişi | 24.03 sn dönüş başladı (okuma 11), 92° / 429 ms, keskin köşe |
| 24.05 | 24.05 | Sol | 60 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 24.40 | 24.41 | Sol | 17 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.20 | 25.20 | Sol | 63 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.25 | 25.25 | Sol | 25 | altı | sağ alt yuvarlak köşe | 25.25 sn dönüş başladı (okuma 25), 56° / 247 ms |
| 25.29 | 25.30 | Sol | 28 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.41 | 25.42 | Sol | 39 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.47 | 25.48 | Sol | 13 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.79 | 25.82 | Sol | 11 | altı | sağ alt yuvarlak köşe | 25.81 sn dönüş başladı (okuma 25), 27° / 186 ms |
| 25.92 | 25.95 | Sol | 17 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.78 | 26.82 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 26.80 sn dönüş başladı (okuma 33), 0° / 5 ms |
| 26.78 | 26.85 | Sağ | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.3, 8 R90C 3.0, 7 L90C 4.1, 6 GAP 4.7, 5 L90C 5.5, 4 L60S 6.2, 3 R60S 6.9, 2 R90S 7.6, 1 L90S 8.3, 34 L90S 9.5, 33 L45S 9.8, 32 R90S 10.6, 31 L90S 11.3, 30 R90S 12.1, 29 L45S 12.9, 28 L90S 13.5, 27 X 14.4, 26 L90C 14.7, 25 L90C 15.4, 24 L90C 16.0, 23 X 16.8, 22 R90C 17.2, 21 L90C 17.8, 20 L90C 18.4, 19 L90S 19.6, 18 R90S 20.4, 17 X 21.0, 16 L90S 21.4, 15 L90S 22.2, 14 L90S 22.9, 13 X 23.6, 12 L90S 24.1, 11 L90C 25.3

Gorseller:
- docs/analiz/kuzeyking_v26_ccw_kosu1/2026-11-28-kuzeyking-v26-ccw-kosu1_kart.png
- docs/analiz/kuzeyking_v26_ccw_kosu1/2026-11-28-kuzeyking-v26-ccw-kosu1_donusler.png
- docs/analiz/kuzeyking_v26_ccw_kosu1/2026-11-28-kuzeyking-v26-ccw-kosu1_genel.png
- docs/analiz/kuzeyking_v26_ccw_kosu1/2026-11-28-kuzeyking-v26-ccw-kosu1_yon.png
