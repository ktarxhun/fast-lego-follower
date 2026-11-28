# Kosu analizi: 2026-11-28-kuzeyking-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2439 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 27.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 87, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 26.29 sn.
Son durum: DUR. Donus 35 (kose 31, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 11.6 sn. Ani teker komut degisimi 212 (7.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 14.2 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 16.8 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 20.9 sn: K algisi yok, donus [('SOL', 5)], yon degisimi +16 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 23.6 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  724 |  6.4 /  2.1 |  6.6 | 3 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  792 |  3.1 /  1.0 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  708 |  9.0 /  2.6 |  4.2 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  626 | 10.8 /  3.3 | 10.3 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  785 |  1.7 /  0.5 |  0.0 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  766 |  4.0 /  1.3 |  5.3 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  667 |  9.8 /  3.3 | 11.1 | 1 |  96% | 0
31 L90S  -> 30 R90S  |  316 |  661 | 14.2 /  5.5 |  6.0 | 2 |  87% | 1
30 R90S  -> 29 L45S  |  324 |  693 |  8.5 /  2.6 |  5.1 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  703 | 11.9 /  4.5 |  4.6 | 3 |  89% | 1
24 L90C  -> 23 X     |  280 |  756 |  3.2 /  0.9 |  0.0 | 0 |  89% | 0
23 X     -> 22 R90C  |  452 |  801 |  1.7 /  0.6 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  585 | 19.8 /  6.3 |  8.7 | 1 |  86% | 0
19 L90S  -> 18 R90S  |  340 |  726 |  7.1 /  2.8 |  5.1 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  786 |  1.0 /  0.3 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  672 | 15.8 /  5.5 |  6.0 | 3 |  91% | 1
13 X     -> 12 L90S  |  388 |  806 |  0.5 /  0.2 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  588 | 40.7 / 14.1 |  4.6 | 1 |  70% | 1
11 L90C  -> 10 L90C  | 1072 |  804 |  2.6 /  0.5 |  0.0 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.31 | SOL |  +71 |  359 | 10 L90C (+11) | kose | 5/65/62/76
  2.52 | SAG |  -84 |  387 | 9 R90C (-12) | kose | 94/88/61/10
  3.20 | SAG |  -74 |  335 | 8 R90C (+12) | kose | 97/87/48/6
  4.30 | SOL |  +77 |  359 | 7 L90C (-23) | kose | 25/62/91/85
  5.45 | SOL |  +80 |  390 | 5 L90C (-15) | kose | 1/64/82/87
  6.12 | SOL |  +50 |  263 | 4 L60S (-24) | kose | 23/48/81/84
  6.90 | SAG |  -59 |  312 | 3 R60S (-31) | kose | 90/63/30/11
  7.60 | SAG | -100 |  484 | 2 R90S (-20) | kose | 91/69/87/9
  8.35 | SOL |  +79 |  376 | 1 L90S (-32) | kose | 7/65/84/84
  9.46 | SOL | +125 |  524 | 34 L90S (-29) | kose | 28/79/83/83
 10.38 | SAG | -101 |  489 | 32 R90S (-44) | kose | 88/75/46/3
 11.19 | SOL |  +96 |  438 | 31 L90S (-31) | kose | 19/23/86/87
 11.92 | SAG | -105 |  505 | 30 R90S (-101) | kose | 89/10/85/9
 12.85 | SOL |  +30 |  154 | 29 L45S (-16) | kose | 23/58/87/89
 13.41 | SOL |  +91 |  422 | 28 L90S (-23) | kose | 1/38/82/84
 14.04 | SAG |   -1 |    8 | 28 L90S (+217) | ters_kipirti | 88/64/3/26
 14.59 | SOL |  +83 |  419 | 26 L90C (-17) | kose | 24/47/77/87
 15.33 | SOL |  +73 |  333 | 25 L90C (+8) | kose | 3/35/83/85
 15.97 | SOL |  +61 |  266 | 24 L90C (-10) | kose | 15/87/91/89
 17.12 | SAG |  -79 |  381 | 22 R90C (-13) | kose | 93/82/73/7
 17.76 | SOL |  +63 |  288 | 21 L90C (-12) | kose | 12/66/81/83
 18.29 | SOL |  +75 |  357 | 20 L90C (-43) | kose | 22/83/93/88
 18.91 | SOL |  +23 |  154 | 20 L90C (+144) | kose | 28/90/99/87
 19.46 | SOL |  +85 |  419 | 19 L90S (-41) | kose | 3/54/87/86
 20.26 | SAG | -104 |  520 | 18 R90S (-51) | kose | 86/68/51/0
 20.93 | SOL |   +5 |   49 | 17 X (-90) | kavsakta | 0/5/84/84
 21.47 | SOL |  +90 |  436 | 16 L90S (-32) | kose | 13/74/69/87
 22.15 | SOL |  +90 |  477 | 15 L90S (-58) | kose | 0/62/56/68
 22.89 | SOL |  +93 |  470 | 14 L90S (-49) | kose | 10/63/59/87
 23.58 | SAG |   -1 |    7 | 13 X (-119) | kavsakta | 81/91/0/0
 24.20 | SOL | +103 |  523 | 12 L90S (-34) | kose | 13/63/74/85
 24.90 | SAG |  -28 |  195 | 12 L90S (+221) | ters_kipirti | 90/90/93/29
 25.64 | SOL |  +58 |  266 | 11 L90C (+14) | kose | 18/75/82/85
 27.28 | SOL |  +20 |  188 | 10 L90C (-20) | kose | 20/74/79/84
 27.48 | SOL |   -0 |    5 | 10 L90C (+40) | kose | 28/28/29/40

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.31 | Sol | 5 | 65 | Yay | S viraj sonu |
| 2 | 2.52 | Sağ | 10 | 61 | Yay | S viraj 2 |
| 3 | 3.20 | Sağ | 6 | 48 | Keskin | S viraj 1 |
| 4 | 4.30 | Sol | 25 | 62 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.45 | Sol | 1 | 64 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.12 | Sol | 23 | 48 | Keskin | çapraz sonu |
| 7 | 6.90 | Sağ | 11 | 30 | Keskin | çapraz başlangıcı |
| 8 | 7.60 | Sağ | 9 | 87 | Yay | iç basamak |
| 9 | 8.35 | Sol | 7 | 65 | Yay | üst kenar sonu köşesi |
| 10 | 9.46 | Sol | 28 | 79 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.38 | Sağ | 3 | 46 | Keskin | zikzak 3. köşe |
| 12 | 11.19 | Sol | 19 | 23 | Keskin | zikzak 2. köşe |
| 13 | 11.92 | Sağ | 9 | 85 | Yay | zikzak 1. köşe |
| 14 | 12.85 | Sol | 23 | 58 | Yay | zikzak girişi |
| 15 | 13.41 | Sol | 1 | 38 | Keskin | sol kenar köşesi |
| 16 | 14.04 | Sağ | 26 | 3 | Keskin | sol kenar köşesi |
| 17 | 14.59 | Sol | 24 | 47 | Keskin | yuvarlak kare 3. köşe |
| 18 | 15.33 | Sol | 3 | 35 | Keskin | yuvarlak kare 2. köşe |
| 19 | 15.97 | Sol | 15 | 87 | Yay | yuvarlak kare 1. köşe |
| 20 | 17.12 | Sağ | 7 | 73 | Yay | yuvarlak kare girişi |
| 21 | 17.76 | Sol | 12 | 66 | Yay | sol alt yuvarlak köşe 2 |
| 22 | 18.29 | Sol | 22 | 83 | Yay | sol alt yuvarlak köşe |
| 23 | 18.91 | Sol | 28 | 90 | Yay | sol alt yuvarlak köşe |
| 24 | 19.46 | Sol | 3 | 54 | Yay | alt basamak |
| 25 | 20.26 | Sağ | 0 | 51 | Yay | kare çıkışı |
| 26 | 20.93 | Sol | 0 | 5 | Keskin | sağ kare kavşağı (2. geçiş) |
| 27 | 21.47 | Sol | 13 | 74 | Yay | sağ kare 3. köşe |
| 28 | 22.15 | Sol | 0 | 62 | Yay | sağ kare 2. köşe |
| 29 | 22.89 | Sol | 10 | 63 | Yay | sağ kare 1. köşe |
| 30 | 23.58 | Sağ | 0 | 0 | Keskin | sağ kare kavşağı (1. geçiş) |
| 31 | 24.20 | Sol | 13 | 63 | Yay | sağ kare girişi |
| 32 | 24.90 | Sağ | 29 | 93 | Yay | sağ kare girişi |
| 33 | 25.64 | Sol | 18 | 75 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.16 | Sağ | 43 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.16 | Sol | 47 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.23 | 1.25 | Sol | 58 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.23 | 1.28 | Sağ | 69 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.29 | 1.31 | Sol | 30 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.33 | 1.38 | Sağ | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.33 | 1.38 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.40 | 1.40 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.58 | 1.60 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.62 | 1.64 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.69 | 1.71 | Sol | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.95 | 2.01 | Sol | 59 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.44 | 2.48 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.51 | 2.52 | Sağ | 10 | altı | S viraj 2 | 2.52 sn dönüş başladı (okuma 10), 84° / 387 ms |
| 2.54 | 2.55 | Sağ | 21 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.57 | 2.58 | Sol | 67 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.81 | 2.81 | Sağ | 40 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.85 | 2.85 | Sağ | 22 | altı | S viraj 1 | Yeni dönüş yok |
| 3.14 | 3.15 | Sağ | 56 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.19 | 3.19 | Sağ | 40 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.22 | 3.23 | Sağ | 17 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.44 | 3.45 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.48 | 3.49 | Sağ | 11 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.29 | 4.30 | Sol | 25 | altı | kesikli bölümün alt köşesi | 4.30 sn dönüş başladı (okuma 25), 77° / 359 ms |
| 4.32 | 4.33 | Sol | 11 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.57 | 4.58 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.61 | 4.61 | Sol | 65 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.37 | 5.41 | Sol | 54 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.45 | 5.45 | Sol | 46 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.46 | 5.47 | Sol | 9 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.76 | 5.76 | Sol | 35 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.79 | 5.80 | Sol | 34 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 23 | altı | çapraz sonu | 6.12 sn dönüş başladı (okuma 23), 50° / 263 ms, keskin köşe |
| 6.16 | 6.16 | Sol | 31 | altı | çapraz sonu | Yeni dönüş yok |
| 6.28 | 6.30 | Sol | 18 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.33 | 6.33 | Sol | 34 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.89 | 6.90 | Sağ | 11 | altı | çapraz başlangıcı | 6.90 sn dönüş başladı (okuma 11), 59° / 312 ms, keskin köşe |
| 6.93 | 6.94 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.10 | 7.12 | Sağ | 8 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.15 | 7.16 | Sağ | 25 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.59 | 7.60 | Sağ | 9 | altı | iç basamak | 7.60 sn dönüş başladı (okuma 9), 100° / 484 ms, keskin köşe |
| 7.62 | 7.62 | Sağ | 48 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.01 | 8.01 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.03 | 8.03 | Sağ | 64 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.28 | 8.30 | Sol | 68 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.37 | 8.38 | Sol | 24 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.66 | 8.66 | Sol | 43 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.69 | 8.69 | Sol | 29 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.40 | 9.43 | Sol | 55 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.46 | 9.46 | Sol | 28 | altı | sol üst köşe (bitişten önce) | 9.46 sn dönüş başladı (okuma 28), 125° / 524 ms, keskin köşe |
| 9.48 | 9.49 | Sol | 18 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.78 | 9.81 | Sol | 63 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.90 | 9.90 | Sol | 40 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.94 | 9.94 | Sol | 33 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.29 | 10.33 | Sağ | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.38 | 10.38 | Sağ | 48 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.40 | 10.40 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.79 | 10.80 | Sağ | 8 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.82 | 10.82 | Sağ | 50 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.19 | 11.19 | Sol | 19 | altı | zikzak 2. köşe | 11.19 sn dönüş başladı (okuma 19), 96° / 438 ms, keskin köşe |
| 11.21 | 11.21 | Sol | 28 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.23 | 11.24 | Sağ | 62 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.54 | 11.58 | Sol | 12 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.83 | 11.87 | Sağ | 58 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.92 | 11.92 | Sağ | 9 | altı | zikzak 1. köşe | 11.92 sn dönüş başladı (okuma 9), 105° / 505 ms, keskin köşe |
| 11.94 | 11.94 | Sağ | 33 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 12.35 | 12.36 | Sağ | 12 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.38 | 12.38 | Sağ | 29 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.50 | 12.52 | Sol | 64 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.69 | 12.77 | Sağ | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.70 | 12.77 | Sol | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.83 | 12.86 | Sol | 13 | altı | zikzak girişi | 12.85 sn dönüş başladı (okuma 23), 30° / 154 ms, keskin köşe |
| 12.93 | 12.95 | Sol | 19 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.36 | 13.37 | Sol | 64 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.40 | 13.40 | Sol | 57 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.42 | 13.43 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.76 | 13.76 | Sol | 48 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.80 | 13.80 | Sol | 49 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 14.04 | 14.04 | Sağ | 26 | altı | sol kenar köşesi | 14.04 sn dönüş başladı (okuma 26), 1° / 8 ms, keskin köşe |
| 14.05 | 14.05 | Sol | 45 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.06 | 14.07 | Sağ | 12 | altı | sol kenar köşesi sonrası | Kavşak |
| 14.07 | 14.08 | Sol | 11 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.59 | 14.59 | Sol | 24 | altı | yuvarlak kare 3. köşe | 14.59 sn dönüş başladı (okuma 24), 83° / 419 ms |
| 14.61 | 14.62 | Sol | 27 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.92 | 14.92 | Sol | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.94 | 14.95 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.25 | 15.27 | Sol | 66 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.35 | 15.35 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.37 | 15.38 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.43 | 15.50 | Sol | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.58 | 15.58 | Sol | 44 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.61 | 15.62 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.97 | 15.97 | Sol | 15 | altı | yuvarlak kare 1. köşe | 15.97 sn dönüş başladı (okuma 15), 61° / 266 ms |
| 16.00 | 16.02 | Sol | 28 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.04 | 16.05 | Sağ | 65 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.16 | 16.17 | Sol | 43 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.20 | 16.21 | Sol | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.64 | 16.64 | Sağ | 57 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.64 | 16.64 | Sol | 60 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.66 | 16.67 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 16.67 | 16.67 | Sol | 62 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.05 | 17.08 | Sağ | 51 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.12 | 17.12 | Sağ | 47 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.14 | 17.16 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.40 | 17.41 | Sağ | 23 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.44 | 17.45 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.67 | 17.71 | Sol | 46 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.76 | 17.76 | Sol | 12 | altı | sol alt yuvarlak köşe 2 | 17.76 sn dönüş başladı (okuma 12), 63° / 288 ms |
| 17.79 | 17.80 | Sol | 30 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.97 | 17.98 | Sol | 13 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.01 | 18.03 | Sol | 11 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.29 | 18.29 | Sol | 22 | altı | sol alt yuvarlak köşe | 18.29 sn dönüş başladı (okuma 22), 75° / 357 ms |
| 18.34 | 18.34 | Sol | 33 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.55 | 18.57 | Sol | 29 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.61 | 18.61 | Sol | 12 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.89 | 18.94 | Sol | 9 | altı | sol alt yuvarlak köşe | 18.91 sn dönüş başladı (okuma 28), 23° / 154 ms |
| 18.98 | 19.00 | Sol | 19 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 19.45 | 19.45 | Sol | 58 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.48 | 19.48 | Sol | 47 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.80 | 19.80 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.83 | 19.83 | Sol | 34 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.23 | 20.23 | Sol | 70 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.25 | 20.25 | Sağ | 35 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.27 | 20.28 | Sağ | 23 | altı | kare çıkışı | Yeni dönüş yok |
| 20.71 | 20.71 | Sağ | 38 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 20.73 | 20.74 | Sağ | 16 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 20.91 | 20.92 | Sol | 35 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.95 | 20.96 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.97 | 20.97 | Sağ | 61 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.00 | 21.00 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.06 | 21.09 | Sağ | 72 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.47 | 21.47 | Sol | 13 | altı | sağ kare 3. köşe | 21.47 sn dönüş başladı (okuma 13), 90° / 436 ms, keskin köşe |
| 21.49 | 21.49 | Sol | 54 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.86 | 21.86 | Sol | 35 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.11 | 22.15 | Sağ | 63 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.14 | 22.14 | Sol | 39 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.16 | 22.17 | Sol | 11 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 22.57 | 22.57 | Sol | 33 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.88 | 22.89 | Sol | 10 | altı | sağ kare 1. köşe | 22.89 sn dönüş başladı (okuma 10), 93° / 470 ms, keskin köşe |
| 22.91 | 22.91 | Sol | 52 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 23.28 | 23.28 | Sol | 15 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.30 | 23.30 | Sol | 33 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.57 | 23.57 | Sağ | 31 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.59 | 23.59 | Sol | 21 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.60 | 23.60 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.62 | 23.62 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.65 | 23.67 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.19 | 24.20 | Sol | 13 | altı | sağ kare girişi | 24.20 sn dönüş başladı (okuma 13), 103° / 523 ms, keskin köşe |
| 24.22 | 24.22 | Sol | 53 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 24.68 | 24.68 | Sol | 46 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 24.87 | 24.92 | Sağ | 8 | altı | sağ kare girişi | 24.90 sn dönüş başladı (okuma 29), 28° / 195 ms, keskin köşe |
| 25.00 | 25.03 | Sağ | 12 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 25.55 | 25.58 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.63 | 25.64 | Sol | 18 | altı | sağ alt yuvarlak köşe | 25.64 sn dönüş başladı (okuma 18), 58° / 266 ms |
| 25.66 | 25.68 | Sol | 29 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.79 | 25.81 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.85 | 25.87 | Sol | 14 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.20 | 27.21 | Sol | 60 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 27.22 | 27.25 | Sağ | 69 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 27.27 | 27.28 | Sol | 20 | altı | S viraj sonu | 27.28 sn dönüş başladı (okuma 20), 20° / 188 ms |
| 27.32 | 27.33 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 27.32 | 27.37 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 27.36 | 27.36 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 27.40 | 27.52 | Sağ | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Kavşak |
| 27.44 | 27.51 | Sol | 11 | altı | S viraj sonu | 27.48 sn dönüş başladı (okuma 28), 0° / 5 ms |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.1, 7 L90C 4.3, 6 GAP 4.9, 5 L90C 5.5, 4 L60S 6.2, 3 R60S 7.0, 2 R90S 7.7, 1 L90S 8.4, 34 L90S 9.5, 33 L45S 9.9, 32 R90S 10.5, 31 L90S 11.3, 30 R90S 12.0, 29 L45S 12.9, 28 L90S 13.4, 27 X 14.3, 26 L90C 14.6, 25 L90C 15.3, 24 L90C 16.0, 23 X 16.9, 22 R90C 17.1, 21 L90C 17.8, 20 L90C 18.4, 19 L90S 19.5, 18 R90S 20.4, 17 X 21.1, 16 L90S 21.5, 15 L90S 22.3, 14 L90S 23.0, 13 X 23.8, 12 L90S 24.3, 11 L90C 25.6

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu1_kart.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu1_donusler.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu1_genel.png
- docs/analiz/2026-11-28-kuzeyking-ccw-kosu1_yon.png
