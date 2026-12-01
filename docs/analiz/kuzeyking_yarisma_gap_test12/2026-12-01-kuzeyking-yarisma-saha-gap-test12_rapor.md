# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test12

Kaynak: YOGUN bellek kaydi (2770 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 32.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 95, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: 32.04 sn.
Son durum: DUR. Donus 34 (kose 31, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 11.7 sn. Ani teker komut degisimi 182 (5.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 17.3 sn: K algisi VAR, donus -, yon degisimi -0 -> duz gecti
- eleman 23 X, 20.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 25.7 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti
- eleman 13 X, 29.0 sn: K algisi yok, donus -, yon degisimi +11 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  653 |  4.9 /  1.6 | 13.1 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  677 |  3.7 /  1.0 |  6.9 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  652 |  9.2 /  2.2 | 10.6 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  574 |  7.4 /  2.4 | 16.4 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  645 |  5.5 /  1.7 | 14.1 | 5 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  609 | 10.1 /  2.5 | 18.0 | 3 |  88% | 1
32 R90S  -> 31 L90S  |  316 |  460 | 15.9 /  4.4 | 15.7 | 2 |  84% | 0
31 L90S  -> 30 R90S  |  316 |  474 | 11.0 /  3.5 | 17.1 | 1 |  95% | 0
30 R90S  -> 29 L45S  |  324 |  549 | 20.3 /  5.3 |  6.2 | 2 |  73% | 1
28 L90S  -> 27 X     |  344 |  624 | 13.4 /  4.1 |  4.7 | 0 | 100% | 0
24 L90C  -> 23 X     |  280 |  596 |  9.0 /  3.0 | 14.0 | 3 | 100% | 0
23 X     -> 22 R90C  |  452 |  634 |  8.4 /  2.7 | 12.2 | 4 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  624 |  7.7 /  2.4 | 12.0 | 5 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  614 |  6.9 /  2.2 |  9.4 | 3 | 100% | 0
17 X     -> 16 L90S  |  292 |  585 |  7.9 /  2.8 | 12.6 | 2 | 100% | 0
14 L90S  -> 13 X     |  288 |  374 | 38.0 / 13.8 |  6.1 | 3 |  41% | 1
13 X     -> 12 L90S  |  388 |  701 |  2.7 /  0.7 |  7.6 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  621 |  9.4 /  2.6 | 12.8 | 4 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  583 | 14.6 /  4.7 |  6.3 | 1 |  72% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.81 | SOL |  +50 |  249 | 10 L90C (-4) | kose | 20/59/88/88
  3.09 | SAG |  -52 |  296 | 9 R90C (-16) | kose | 92/83/85/25
  3.59 | SAG |  -78 |  428 | 9 R90C (+123) | kose | 92/82/48/20
  5.05 | SOL |  +51 |  253 | 7 L90C (-8) | kose | 27/71/83/85
  6.54 | SOL |  +55 |  268 | 5 L90C (-28) | kose | 15/71/100/100
  7.33 | SOL |  +57 |  336 | 4 L60S (-38) | kose | 23/0/82/93
  8.35 | SAG |  -51 |  303 | 3 R60S (-25) | kose | 100/82/16/0
  9.05 | SAG |  -92 |  505 | 2 R90S (-20) | kose | 94/94/22/9
 10.09 | SOL |  +89 |  443 | 1 L90S (-34) | kose | 8/68/89/90
 11.71 | SOL |  +82 |  393 | 34 L90S (-12) | kose | 18/46/88/88
 12.30 | SOL |  +28 |  156 | 33 L45S (-40) | kose | 12/76/96/77
 12.90 | SAG |  -94 |  585 | 32 R90S (-106) | kose | 94/48/51/20
 13.75 | SOL |  +95 |  464 | 31 L90S (-49) | kose | 32/66/92/93
 14.49 | SAG | -106 |  622 | 30 R90S (-51) | kose | 92/91/64/3
 15.47 | SOL |  +46 |  278 | 29 L45S (-119) | kose | 26/85/100/100
 16.32 | SOL |  +95 |  488 | 28 L90S (+0) | kose | 6/73/100/100
 17.80 | SOL |  +66 |  324 | 26 L90C (+24) | kose | 33/45/92/88
 18.29 | SOL |  +38 |  202 | 25 L90C (-31) | kose | 27/27/100/97
 18.69 | SOL |  +63 |  346 | 25 L90C (+104) | kose | 26/88/100/100
 19.21 | SOL |  +34 |  211 | 24 L90C (+92) | kose | 24/81/94/88
 19.53 | SOL |   -0 |    5 | 24 L90C (+191) | kose | 6/59/40/42
 20.99 | SAG |  -66 |  388 | 22 R90C (+24) | kose | 100/93/50/18
 21.90 | SOL |  +63 |  296 | 21 L90C (+7) | kose | 33/64/91/91
 22.34 | SOL |  +53 |  250 | 20 L90C (-54) | kose | 13/32/99/93
 23.78 | SOL |  +82 |  463 | 19 L90S (-34) | kose | 28/86/1/100
 24.80 | SAG | -100 |  619 | 18 R90S (-49) | kose | 100/96/83/1
 25.66 | SOL |   +0 |   14 | 17 X (-134) | kavsakta | 1/70/81/91
 26.31 | SOL |  +86 |  489 | 16 L90S (-44) | kose | 3/64/6/96
 27.11 | SOL | +100 |  510 | 15 L90S (-45) | kose | 0/46/79/89
 27.96 | SOL | +103 |  544 | 14 L90S (-64) | kose | 1/57/44/96
 28.68 | SAG |  -26 |  241 | 14 L90S (+175) | ters_kipirti | 81/81/81/26
 29.68 | SOL |  +90 |  441 | 12 L90S (-18) | kose | 12/56/95/89
 31.17 | SOL |  +57 |  282 | 11 L90C (+2) | kose | 30/64/95/90
 32.02 | SAG |   -0 |    5 | 11 L90C (+332) | ters_kipirti | 74/57/16/24

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.81 | Sol | 20 | 59 | Yay | S viraj sonu |
| 2 | 3.09 | Sağ | 25 | 85 | Yay | S viraj 2 |
| 3 | 3.59 | Sağ | 20 | 48 | Keskin | S viraj 2 |
| 4 | 5.05 | Sol | 27 | 71 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.54 | Sol | 15 | 71 | Yay | sağ üst yuvarlak köşe |
| 6 | 7.33 | Sol | 23 | 0 | Keskin | çapraz sonu |
| 7 | 8.35 | Sağ | 0 | 16 | Keskin | çapraz başlangıcı |
| 8 | 9.05 | Sağ | 9 | 22 | Keskin | iç basamak |
| 9 | 10.09 | Sol | 8 | 68 | Yay | üst kenar sonu köşesi |
| 10 | 11.71 | Sol | 18 | 46 | Keskin | sol üst köşe (bitişten önce) |
| 11 | 12.30 | Sol | 12 | 76 | Yay | zikzak çıkışı |
| 12 | 12.90 | Sağ | 20 | 51 | Yay | zikzak 3. köşe |
| 13 | 13.75 | Sol | 32 | 66 | Yay | zikzak 2. köşe |
| 14 | 14.49 | Sağ | 3 | 64 | Yay | zikzak 1. köşe |
| 15 | 15.47 | Sol | 26 | 85 | Yay | zikzak girişi |
| 16 | 16.32 | Sol | 6 | 73 | Yay | sol kenar köşesi |
| 17 | 17.80 | Sol | 33 | 45 | Keskin | yuvarlak kare 3. köşe |
| 18 | 18.29 | Sol | 27 | 27 | Keskin | yuvarlak kare 2. köşe |
| 19 | 18.69 | Sol | 26 | 88 | Yay | yuvarlak kare 2. köşe |
| 20 | 19.21 | Sol | 24 | 81 | Yay | yuvarlak kare 1. köşe |
| 21 | 19.53 | Sol | 6 | 59 | Yay | yuvarlak kare 1. köşe |
| 22 | 20.99 | Sağ | 18 | 50 | Yay | yuvarlak kare girişi |
| 23 | 21.90 | Sol | 33 | 64 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 22.34 | Sol | 13 | 32 | Keskin | sol alt yuvarlak köşe |
| 25 | 23.78 | Sol | 28 | 86 | Yay | alt basamak |
| 26 | 24.80 | Sağ | 1 | 83 | Yay | kare çıkışı |
| 27 | 25.66 | Sol | 1 | 70 | Yay | sağ kare kavşağı (2. geçiş) |
| 28 | 26.31 | Sol | 3 | 64 | Yay | sağ kare 3. köşe |
| 29 | 27.11 | Sol | 0 | 46 | Keskin | sağ kare 2. köşe |
| 30 | 27.96 | Sol | 1 | 57 | Yay | sağ kare 1. köşe |
| 31 | 28.68 | Sağ | 26 | 81 | Yay | sağ kare 1. köşe |
| 32 | 29.68 | Sol | 12 | 56 | Yay | sağ kare girişi |
| 33 | 31.17 | Sol | 30 | 64 | Yay | sağ alt yuvarlak köşe |
| 34 | 32.02 | Sağ | 24 | 16 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.08 | 0.12 | Sağ | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.12 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.17 | 0.17 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.81 | 1.81 | Sol | 20 | altı | S viraj sonu | 1.81 sn dönüş başladı (okuma 20), 50° / 249 ms |
| 1.87 | 1.96 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.02 | 2.03 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.09 | 3.09 | Sağ | 25 | altı | S viraj 2 | 3.09 sn dönüş başladı (okuma 25), 52° / 296 ms |
| 3.15 | 3.16 | Sağ | 18 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.28 | 3.30 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.35 | 3.38 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.57 | 3.59 | Sağ | 20 | altı | S viraj 2 | 3.59 sn dönüş başladı (okuma 20), 78° / 428 ms |
| 3.63 | 3.63 | Sağ | 31 | altı | S viraj 1 | Yeni dönüş yok |
| 3.90 | 3.92 | Sağ | 33 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.97 | 3.98 | Sağ | 18 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.04 | 5.06 | Sol | 8 | altı | kesikli bölümün alt köşesi | 5.05 sn dönüş başladı (okuma 27), 51° / 253 ms |
| 5.11 | 5.22 | Sol | 14 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.27 | 5.29 | Sol | 26 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.53 | 6.54 | Sol | 15 | altı | sağ üst yuvarlak köşe | 6.54 sn dönüş başladı (okuma 15), 55° / 268 ms |
| 6.60 | 6.72 | Sol | 13 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.73 | 6.82 | Sağ | 64 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.77 | 6.82 | Sol | 12 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.94 | 6.96 | Sağ | 72 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.26 | 7.30 | Sağ | 68 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.32 | 7.33 | Sol | 23 | altı | çapraz sonu | 7.33 sn dönüş başladı (okuma 23), 57° / 336 ms, keskin köşe |
| 7.36 | 7.37 | Sol | 19 | altı | çapraz sonu | Yeni dönüş yok |
| 7.58 | 7.58 | Sol | 24 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.62 | 7.63 | Sol | 22 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.34 | 8.34 | Sağ | 38 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.38 | 8.38 | Sağ | 48 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 8.56 | 8.57 | Sağ | 16 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.60 | 8.61 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.05 | 9.05 | Sağ | 9 | altı | iç basamak | 9.05 sn dönüş başladı (okuma 9), 92° / 505 ms, keskin köşe |
| 9.07 | 9.08 | Sağ | 16 | altı | iç basamak | Yeni dönüş yok |
| 9.46 | 9.47 | Sağ | 27 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.50 | 9.51 | Sağ | 14 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 10.09 | 10.09 | Sol | 8 | altı | üst kenar sonu köşesi | 10.09 sn dönüş başladı (okuma 8), 89° / 443 ms, keskin köşe |
| 10.12 | 10.12 | Sol | 48 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.46 | 10.46 | Sol | 40 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.48 | 10.49 | Sol | 10 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.71 | 10.72 | Sağ | 68 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.78 | 10.78 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.90 | 10.98 | Sağ | 65 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.31 | 11.33 | Sağ | 73 | üstü veya eşit | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.49 | 11.49 | Sol | 73 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.52 | 11.56 | Sol | 71 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.54 | 11.57 | Sağ | 72 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.70 | 11.71 | Sol | 18 | altı | sol üst köşe (bitişten önce) | 11.71 sn dönüş başladı (okuma 18), 82° / 393 ms, keskin köşe |
| 11.74 | 11.74 | Sol | 32 | altı | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 12.03 | 12.03 | Sol | 31 | altı | zikzak çıkışı | Yeni dönüş yok |
| 12.05 | 12.06 | Sol | 14 | altı | zikzak çıkışı | Yeni dönüş yok |
| 12.22 | 12.26 | Sağ | 71 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 12.29 | 12.30 | Sol | 12 | altı | zikzak çıkışı | 12.30 sn dönüş başladı (okuma 12), 28° / 156 ms, keskin köşe |
| 12.39 | 12.41 | Sol | 9 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.90 | 12.90 | Sağ | 20 | altı | zikzak 3. köşe | 12.90 sn dönüş başladı (okuma 20), 94° / 585 ms, keskin köşe |
| 12.92 | 12.93 | Sağ | 14 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 13.39 | 13.40 | Sağ | 29 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.44 | 13.44 | Sağ | 53 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 13.75 | 13.75 | Sol | 32 | altı | zikzak 2. köşe | 13.75 sn dönüş başladı (okuma 32), 95° / 464 ms, keskin köşe |
| 13.78 | 13.78 | Sol | 14 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.14 | 14.15 | Sol | 9 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.17 | 14.17 | Sol | 9 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.48 | 14.48 | Sağ | 52 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.51 | 14.52 | Sağ | 27 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 15.01 | 15.02 | Sağ | 22 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 15.04 | 15.04 | Sağ | 23 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.28 | 15.30 | Sağ | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.29 | 15.30 | Sol | 74 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.46 | 15.47 | Sol | 26 | altı | zikzak girişi | 15.47 sn dönüş başladı (okuma 26), 46° / 278 ms, keskin köşe |
| 15.51 | 15.54 | Sol | 10 | altı | zikzak girişi | Yeni dönüş yok |
| 15.63 | 15.64 | Sol | 47 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.69 | 15.70 | Sol | 27 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.97 | 16.00 | Sağ | 70 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 16.34 | 16.35 | Sol | 14 | altı | sol kenar köşesi | Yeni dönüş yok |
| 16.74 | 16.74 | Sol | 45 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.77 | 16.77 | Sol | 25 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.32 | 17.33 | Sağ | 16 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 17.32 | 17.33 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 17.35 | 17.36 | Sol | 18 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 17.36 | 17.36 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.80 | 17.80 | Sol | 33 | altı | yuvarlak kare 3. köşe | 17.80 sn dönüş başladı (okuma 33), 66° / 324 ms |
| 17.85 | 17.86 | Sol | 31 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.03 | 18.04 | Sol | 18 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.08 | 18.09 | Sol | 24 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 18.28 | 18.29 | Sol | 27 | altı | yuvarlak kare 2. köşe | 18.29 sn dönüş başladı (okuma 27), 38° / 202 ms |
| 18.46 | 18.48 | Sol | 15 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.66 | 18.69 | Sol | 26 | altı | yuvarlak kare 2. köşe | 18.69 sn dönüş başladı (okuma 26), 63° / 346 ms |
| 18.75 | 18.76 | Sol | 44 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.92 | 18.95 | Sol | 8 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 19.02 | 19.03 | Sol | 49 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 19.18 | 19.22 | Sol | 13 | altı | yuvarlak kare 1. köşe | 19.21 sn dönüş başladı (okuma 24), 34° / 211 ms |
| 19.35 | 19.36 | Sol | 27 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.52 | 19.52 | Sol | 38 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 19.52 | 19.54 | Sağ | 42 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 19.56 | 19.57 | Sol | 18 | altı | yuvarlak kare 1. köşe sonrası | Kavşak |
| 19.58 | 19.58 | Sağ | 12 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 20.98 | 20.99 | Sağ | 18 | altı | yuvarlak kare girişi | 20.99 sn dönüş başladı (okuma 18), 66° / 388 ms |
| 21.03 | 21.04 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.28 | 21.29 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.32 | 21.34 | Sağ | 33 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 21.90 | 21.91 | Sol | 10 | altı | sol alt yuvarlak köşe 2 | 21.90 sn dönüş başladı (okuma 33), 63° / 296 ms |
| 21.95 | 21.98 | Sol | 9 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.08 | 22.11 | Sol | 8 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.16 | 22.18 | Sol | 26 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 22.32 | 22.34 | Sol | 13 | altı | sol alt yuvarlak köşe | 22.34 sn dönüş başladı (okuma 13), 53° / 250 ms |
| 22.41 | 22.48 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.56 | 22.58 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 23.78 | 23.78 | Sol | 28 | altı | alt basamak | 23.78 sn dönüş başladı (okuma 28), 82° / 463 ms, keskin köşe |
| 23.81 | 23.81 | Sol | 47 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 24.16 | 24.16 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.18 | 24.20 | Sol | 10 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 24.79 | 24.79 | Sağ | 49 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 24.82 | 24.82 | Sağ | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 25.33 | 25.33 | Sağ | 50 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 25.36 | 25.36 | Sağ | 29 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 25.65 | 25.65 | Sol | 47 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.67 | 25.67 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 25.68 | 25.70 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 25.70 | 25.70 | Sağ | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 26.30 | 26.30 | Sol | 64 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 26.33 | 26.33 | Sol | 22 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 27.10 | 27.10 | Sol | 40 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 27.13 | 27.13 | Sol | 34 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 27.57 | 27.58 | Sol | 29 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 27.95 | 27.95 | Sol | 42 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 27.98 | 27.98 | Sol | 42 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 28.42 | 28.42 | Sol | 66 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 28.44 | 28.45 | Sol | 11 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 28.64 | 28.69 | Sağ | 12 | altı | sağ kare 1. köşe | 28.68 sn dönüş başladı (okuma 26), 26° / 241 ms, keskin köşe |
| 28.69 | 28.71 | Sol | 67 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 28.83 | 28.83 | Sol | 42 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.83 | 28.85 | Sağ | 15 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 28.87 | 28.87 | Sol | 17 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 29.68 | 29.68 | Sol | 12 | altı | sağ kare girişi | 29.68 sn dönüş başladı (okuma 12), 90° / 441 ms, keskin köşe |
| 29.71 | 29.71 | Sol | 50 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 30.02 | 30.03 | Sol | 30 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 30.06 | 30.07 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 31.16 | 31.17 | Sol | 30 | altı | sağ alt yuvarlak köşe | 31.17 sn dönüş başladı (okuma 30), 57° / 282 ms |
| 31.22 | 31.26 | Sağ | 67 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.24 | 31.35 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.30 | 31.32 | Sağ | 65 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 31.41 | 31.42 | Sol | 18 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 32.00 | 32.03 | Sağ | 8 | altı | sağ alt yuvarlak köşe | 32.02 sn dönüş başladı (okuma 24), 0° / 5 ms |
| 32.01 | 32.04 | Sol | 11 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.1, 8 R90C 3.8, 7 L90C 5.1, 6 GAP 5.9, 5 L90C 6.6, 4 L60S 7.4, 3 R60S 8.4, 2 R90S 9.1, 1 L90S 10.2, 34 L90S 11.7, 33 L45S 12.4, 32 R90S 13.0, 31 L90S 13.9, 30 R90S 14.6, 29 L45S 15.6, 28 L90S 16.2, 27 X 17.4, 26 L90C 17.7, 25 L90C 18.4, 24 L90C 19.0, 23 X 20.1, 22 R90C 20.9, 21 L90C 21.9, 20 L90C 22.4, 19 L90S 23.9, 18 R90S 24.9, 17 X 25.9, 16 L90S 26.4, 15 L90S 27.2, 14 L90S 28.1, 13 X 29.1, 12 L90S 29.7, 11 L90C 31.2

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test12/2026-12-01-kuzeyking-yarisma-saha-gap-test12_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test12/2026-12-01-kuzeyking-yarisma-saha-gap-test12_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test12/2026-12-01-kuzeyking-yarisma-saha-gap-test12_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test12/2026-12-01-kuzeyking-yarisma-saha-gap-test12_yon.png
