# Kosu analizi: 2026-11-28-kuzeyking-pil-ccw-kosu3

Kaynak: YOGUN bellek kaydi (2368 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 26.02 sn.
Son durum: DUR. Donus 36 (kose 30, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 11.1 sn. Ani teker komut degisimi 218 (8.2/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.7 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 23 X, 16.8 sn: K algisi yok, donus [('SOL', -1)], yon degisimi +1 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 21.0 sn: K algisi yok, donus -, yon degisimi +12 -> duz gecti
- eleman 13 X, 23.6 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  713 |  7.8 /  2.6 |  6.6 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  799 |  1.2 /  0.4 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  732 |  9.4 /  2.7 |  0.0 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  619 | 11.4 /  3.5 |  6.8 | 1 |  81% | 1
 1 L90S  -> 34 L90S  |  616 |  781 |  6.4 /  1.6 |  2.2 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  729 |  6.2 /  1.8 |  0.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  725 |  2.1 /  0.8 |  0.0 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  701 |  8.6 /  3.1 |  7.4 | 2 |  89% | 1
30 R90S  -> 29 L45S  |  324 |  708 |  3.0 /  0.9 |  5.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  693 | 10.0 /  3.6 |  4.7 | 3 |  93% | 1
24 L90C  -> 23 X     |  280 |  369 | 38.0 / 12.8 | 12.9 | 3 |  32% | 2
23 X     -> 22 R90C  |  452 |  748 |  8.6 /  3.0 |  4.4 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  763 |  8.8 /  2.3 |  0.0 | 2 |  89% | 1
19 L90S  -> 18 R90S  |  340 |  677 | 16.7 /  5.6 |  5.3 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  791 |  1.4 /  0.4 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  725 |  3.1 /  0.7 |  0.0 | 3 |  90% | 1
13 X     -> 12 L90S  |  388 |  775 |  1.9 /  0.5 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  764 | 12.2 /  3.1 |  2.6 | 3 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  809 |  5.8 /  1.4 |  5.7 | 2 |  79% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.14 | SOL |  +60 |  271 | 10 L90C (-13) | kose | 25/67/70/85
  2.33 | SAG |  -77 |  332 | 9 R90C (+1) | kose | 95/97/47/8
  2.96 | SAG |  -69 |  296 | 8 R90C (+12) | kose | 96/85/25/23
  4.11 | SOL |  +78 |  362 | 7 L90C (-25) | kose | 13/85/90/90
  5.19 | SOL |  +86 |  396 | 5 L90C (-37) | kose | 0/91/94/89
  5.82 | SOL |  +57 |  307 | 4 L60S (-44) | kose | 7/45/76/90
  6.63 | SAG |  -52 |  270 | 3 R60S (-33) | kose | 95/79/60/18
  7.29 | SAG |  -97 |  448 | 2 R90S (-4) | kose | 97/84/30/0
  7.98 | SOL |  +74 |  343 | 1 L90S (-126) | kose | 21/23/88/85
  9.09 | SOL | +128 |  550 | 34 L90S (-41) | kose | 0/81/82/85
 10.09 | SAG |  -90 |  414 | 32 R90S (-31) | kose | 93/83/76/12
 10.82 | SOL |  +90 |  403 | 31 L90S (-37) | kose | 16/32/84/86
 11.50 | SAG |  -99 |  447 | 30 R90S (-108) | kose | 98/40/91/5
 12.35 | SOL |  +34 |  170 | 29 L45S (-27) | kose | 12/58/90/92
 12.93 | SOL |  +89 |  404 | 28 L90S (-42) | kose | 3/80/93/87
 13.56 | SOL |   -0 |    5 | 28 L90S (+222) | kose | 20/70/69/47
 14.11 | SOL |  +76 |  358 | 26 L90C (-14) | kose | 24/39/76/89
 14.82 | SOL | +109 |  450 | 25 L90C (-7) | kose | 0/53/94/89
 15.52 | SAG |  -23 |  114 | 24 L90C (-80) | ters_kipirti | 94/83/87/10
 15.67 | SOL | +120 |  503 | 24 L90C (-50) | kose | 8/72/68/93
 16.38 | SAG |  -23 |   83 | 24 L90C (+227) | ters_kipirti | 97/93/94/0
 16.51 | SOL |  +30 |  201 | 24 L90C (+272) | kose | 19/73/83/89
 16.80 | SOL |   -1 |   26 | 23 X (-67) | kavsakta | 18/90/33/91
 17.38 | SAG |  -71 |  311 | 22 R90C (+1) | kose | 96/89/68/7
 17.95 | SOL |  +77 |  385 | 21 L90C (-11) | kose | 16/54/86/89
 18.54 | SOL |  +68 |  315 | 20 L90C (+4) | kose | 18/66/87/87
 19.53 | SOL |  +95 |  458 | 19 L90S (-105) | kose | 14/59/82/84
 20.38 | SAG |  -91 |  443 | 18 R90S (-39) | kose | 93/68/41/22
 20.95 | SOL |   +3 |   31 | 17 X (-98) | kavsakta | 0/17/87/90
 21.47 | SOL |  +94 |  457 | 16 L90S (-24) | kose | 24/73/86/89
 22.18 | SOL |  +80 |  408 | 15 L90S (-58) | kose | 0/64/23/74
 22.85 | SOL |  +89 |  427 | 14 L90S (-43) | kose | 23/78/74/88
 23.50 | SAG |   -0 |    7 | 13 X (-127) | kavsakta | 64/86/78/14
 24.10 | SOL |  +89 |  417 | 12 L90S (-38) | kose | 0/10/90/87
 25.27 | SOL |  +59 |  258 | 11 L90C (-9) | kose | 13/82/86/90
 26.49 | SAG |   -0 |    5 | - | duzeltme | 33/27/26/23

## Numaralı dış sensör dönüşleri
İlk tur: 35 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.14 | Sol | 25 | 67 | Yay | S viraj sonu |
| 2 | 2.33 | Sağ | 8 | 47 | Keskin | S viraj 2 |
| 3 | 2.96 | Sağ | 23 | 25 | Keskin | S viraj 1 |
| 4 | 4.11 | Sol | 13 | 85 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.19 | Sol | 0 | 91 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.82 | Sol | 7 | 45 | Keskin | çapraz sonu |
| 7 | 6.63 | Sağ | 18 | 60 | Yay | çapraz başlangıcı |
| 8 | 7.29 | Sağ | 0 | 30 | Keskin | iç basamak |
| 9 | 7.98 | Sol | 21 | 23 | Keskin | üst kenar sonu köşesi |
| 10 | 9.09 | Sol | 0 | 81 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.09 | Sağ | 12 | 76 | Yay | zikzak 3. köşe |
| 12 | 10.82 | Sol | 16 | 32 | Keskin | zikzak 2. köşe |
| 13 | 11.50 | Sağ | 5 | 91 | Yay | zikzak 1. köşe |
| 14 | 12.35 | Sol | 12 | 58 | Yay | zikzak girişi |
| 15 | 12.93 | Sol | 3 | 80 | Yay | sol kenar köşesi |
| 16 | 13.56 | Sol | 20 | 70 | Yay | sol kenar köşesi |
| 17 | 14.11 | Sol | 24 | 39 | Keskin | yuvarlak kare 3. köşe |
| 18 | 14.82 | Sol | 0 | 53 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.52 | Sağ | 10 | 87 | Yay | yuvarlak kare 1. köşe |
| 20 | 15.67 | Sol | 8 | 72 | Yay | yuvarlak kare 1. köşe |
| 21 | 16.38 | Sağ | 0 | 94 | Yay | yuvarlak kare 1. köşe |
| 22 | 16.51 | Sol | 19 | 73 | Yay | yuvarlak kare 1. köşe |
| 23 | 16.80 | Sol | 18 | 90 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 24 | 17.38 | Sağ | 7 | 68 | Yay | yuvarlak kare girişi |
| 25 | 17.95 | Sol | 16 | 54 | Yay | sol alt yuvarlak köşe 2 |
| 26 | 18.54 | Sol | 18 | 66 | Yay | sol alt yuvarlak köşe |
| 27 | 19.53 | Sol | 14 | 59 | Yay | alt basamak |
| 28 | 20.38 | Sağ | 22 | 41 | Keskin | kare çıkışı |
| 29 | 20.95 | Sol | 0 | 17 | Keskin | sağ kare kavşağı (2. geçiş) |
| 30 | 21.47 | Sol | 24 | 73 | Yay | sağ kare 3. köşe |
| 31 | 22.18 | Sol | 0 | 64 | Yay | sağ kare 2. köşe |
| 32 | 22.85 | Sol | 23 | 78 | Yay | sağ kare 1. köşe |
| 33 | 23.50 | Sağ | 14 | 78 | Yay | sağ kare kavşağı (1. geçiş) |
| 34 | 24.10 | Sol | 0 | 10 | Keskin | sağ kare girişi |
| 35 | 25.27 | Sol | 13 | 82 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.10 | 0.11 | Sol | 68 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.10 | 0.13 | Sağ | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.06 | 1.08 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.11 | 1.11 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.13 | 1.14 | Sol | 25 | altı | S viraj sonu | 1.14 sn dönüş başladı (okuma 25), 60° / 271 ms |
| 1.17 | 1.21 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.31 | 1.33 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.36 | 1.36 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.67 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.93 | 1.96 | Sol | 69 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.26 | 2.29 | Sağ | 63 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.33 | 2.33 | Sağ | 8 | altı | S viraj 2 | 2.33 sn dönüş başladı (okuma 8), 77° / 332 ms |
| 2.35 | 2.36 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.37 | 2.38 | Sol | 64 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.57 | 2.58 | Sağ | 38 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.60 | 2.61 | Sağ | 22 | altı | S viraj 1 | Yeni dönüş yok |
| 2.89 | 2.91 | Sağ | 56 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.96 | 2.96 | Sağ | 23 | altı | S viraj 1 | 2.96 sn dönüş başladı (okuma 23), 69° / 296 ms |
| 3.00 | 3.02 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.16 | 3.18 | Sağ | 28 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.21 | 3.21 | Sağ | 41 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.10 | 4.11 | Sol | 13 | altı | kesikli bölümün alt köşesi | 4.11 sn dönüş başladı (okuma 13), 78° / 362 ms |
| 4.13 | 4.13 | Sol | 35 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.42 | 4.43 | Sol | 25 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.20 | 5.20 | Sol | 28 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.50 | 5.50 | Sol | 41 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.53 | 5.53 | Sol | 50 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 5.84 | 5.86 | Sol | 25 | altı | çapraz sonu | Yeni dönüş yok |
| 6.04 | 6.05 | Sol | 17 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.07 | 6.08 | Sol | 23 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.63 | 6.63 | Sağ | 18 | altı | çapraz başlangıcı | 6.63 sn dönüş başladı (okuma 18), 52° / 270 ms, keskin köşe |
| 6.66 | 6.66 | Sağ | 48 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.80 | 6.81 | Sağ | 31 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.85 | 6.85 | Sağ | 37 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.29 | 7.29 | Sağ | 36 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.30 | 7.30 | Sağ | 26 | altı | iç basamak | Yeni dönüş yok |
| 7.67 | 7.69 | Sağ | 17 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.92 | 7.98 | Sol | 21 | altı | üst kenar sonu köşesi | 7.98 sn dönüş başladı (okuma 21), 74° / 343 ms, keskin köşe |
| 8.00 | 8.01 | Sol | 11 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.26 | 8.26 | Sol | 41 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.28 | 8.29 | Sol | 18 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.03 | 9.04 | Sol | 61 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.09 | 9.09 | Sol | 36 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.10 | 9.10 | Sol | 21 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.44 | 9.44 | Sol | 74 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.57 | 9.57 | Sol | 39 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.61 | 9.61 | Sol | 40 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.00 | 10.04 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.08 | 10.09 | Sağ | 12 | altı | zikzak 3. köşe | 10.09 sn dönüş başladı (okuma 12), 90° / 414 ms, keskin köşe |
| 10.11 | 10.11 | Sağ | 33 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.42 | 10.42 | Sağ | 16 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.44 | 10.45 | Sağ | 23 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.82 | 10.82 | Sol | 16 | altı | zikzak 2. köşe | 10.82 sn dönüş başladı (okuma 16), 90° / 403 ms, keskin köşe |
| 10.84 | 10.84 | Sol | 41 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.15 | 11.15 | Sol | 45 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.18 | 11.19 | Sol | 8 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.41 | 11.44 | Sağ | 58 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.49 | 11.49 | Sağ | 53 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.52 | 11.52 | Sağ | 42 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.87 | 11.87 | Sağ | 18 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.89 | 11.90 | Sağ | 20 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.03 | 12.03 | Sol | 68 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.22 | 12.28 | Sol | 57 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.22 | 12.29 | Sağ | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.34 | 12.35 | Sol | 12 | altı | zikzak girişi | 12.35 sn dönüş başladı (okuma 12), 34° / 170 ms, keskin köşe |
| 12.48 | 12.48 | Sol | 62 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.89 | 12.89 | Sol | 65 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.93 | 12.93 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.94 | 12.95 | Sol | 10 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.27 | 13.27 | Sol | 43 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.29 | 13.29 | Sol | 17 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.56 | 13.56 | Sağ | 47 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.56 | 13.58 | Sol | 20 | altı | sol kenar köşesi | 13.56 sn dönüş başladı (okuma 20), 0° / 5 ms, keskin köşe |
| 13.59 | 13.59 | Sağ | 39 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.11 | 14.11 | Sol | 24 | altı | yuvarlak kare 3. köşe | 14.11 sn dönüş başladı (okuma 24), 76° / 358 ms |
| 14.13 | 14.13 | Sol | 33 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.39 | 14.40 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.42 | 14.42 | Sol | 46 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.74 | 14.74 | Sol | 72 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.82 | 14.82 | Sol | 33 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.83 | 14.84 | Sol | 12 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.87 | 14.87 | Sağ | 62 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.89 | 14.91 | Sol | 72 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.01 | 15.02 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 44 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.11 | 15.11 | Sol | 34 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.23 | 15.23 | Sağ | 67 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.25 | 15.25 | Sağ | 56 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.27 | 15.27 | Sağ | 30 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.51 | 15.52 | Sağ | 10 | altı | yuvarlak kare 1. köşe | 15.52 sn dönüş başladı (okuma 10), 23° / 114 ms |
| 15.54 | 15.55 | Sağ | 14 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.60 | 15.60 | Sağ | 65 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.61 | 15.63 | Sol | 63 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.67 | 15.67 | Sol | 8 | altı | yuvarlak kare 1. köşe | 15.67 sn dönüş başladı (okuma 8), 120° / 503 ms |
| 15.69 | 15.70 | Sol | 33 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.82 | 15.87 | Sol | 11 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.88 | 15.89 | Sağ | 67 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.97 | 16.00 | Sol | 12 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.15 | 16.16 | Sağ | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.18 | 16.18 | Sağ | 36 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.37 | 16.38 | Sağ | 11 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.39 | 16.41 | Sağ | 20 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.51 | 16.51 | Sol | 19 | altı | yuvarlak kare 1. köşe | 16.51 sn dönüş başladı (okuma 19), 30° / 201 ms |
| 16.54 | 16.60 | Sol | 15 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.65 | 16.66 | Sol | 18 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.80 | 16.80 | Sol | 18 | altı | yuvarlak kare kavşağı (1. geçiş) | 16.80 sn dönüş başladı (okuma 18), 1° / 26 ms |
| 16.82 | 16.83 | Sağ | 30 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.83 | 16.84 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.86 | 16.86 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.31 | 17.33 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 17.37 | 17.37 | Sağ | 41 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.41 | 17.42 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.59 | 17.61 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.64 | 17.64 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.85 | 17.89 | Sol | 54 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.95 | 17.95 | Sol | 16 | altı | sol alt yuvarlak köşe 2 | 17.95 sn dönüş başladı (okuma 16), 77° / 385 ms |
| 17.97 | 17.98 | Sol | 12 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 18.24 | 18.25 | Sol | 20 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.27 | 18.28 | Sol | 21 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.53 | 18.54 | Sol | 18 | altı | sol alt yuvarlak köşe | 18.54 sn dönüş başladı (okuma 18), 68° / 315 ms |
| 18.57 | 18.58 | Sol | 16 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.76 | 18.78 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.81 | 18.81 | Sol | 12 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.53 | 19.53 | Sol | 14 | altı | alt basamak | 19.53 sn dönüş başladı (okuma 14), 95° / 458 ms, keskin köşe |
| 19.55 | 19.55 | Sol | 44 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.93 | 19.93 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.95 | 19.95 | Sol | 38 | üstü veya eşit | alt basamak sonrası | Yeni dönüş yok |
| 20.37 | 20.38 | Sağ | 22 | altı | kare çıkışı | 20.38 sn dönüş başladı (okuma 22), 91° / 443 ms, keskin köşe |
| 20.39 | 20.39 | Sağ | 32 | altı | kare çıkışı | Yeni dönüş yok |
| 20.74 | 20.74 | Sağ | 49 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.77 | 20.77 | Sağ | 46 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.97 | 20.97 | Sol | 55 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.98 | 20.98 | Sağ | 33 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.00 | 21.00 | Sağ | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.08 | 21.10 | Sağ | 67 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.47 | 21.47 | Sol | 24 | altı | sağ kare 3. köşe | 21.47 sn dönüş başladı (okuma 24), 94° / 457 ms, keskin köşe |
| 21.50 | 21.50 | Sol | 43 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.86 | 21.86 | Sol | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.89 | 21.89 | Sol | 24 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 22.13 | 22.18 | Sağ | 67 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.19 | 22.20 | Sol | 9 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 22.50 | 22.51 | Sol | 16 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.53 | 22.53 | Sol | 28 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.85 | 22.85 | Sol | 23 | altı | sağ kare 1. köşe | 22.85 sn dönüş başladı (okuma 23), 89° / 427 ms, keskin köşe |
| 22.87 | 22.87 | Sol | 39 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 23.19 | 23.19 | Sol | 33 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.21 | 23.21 | Sol | 72 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.49 | 23.50 | Sağ | 14 | altı | sağ kare kavşağı (1. geçiş) | 23.50 sn dönüş başladı (okuma 14), 0° / 7 ms |
| 23.49 | 23.50 | Sol | 64 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.51 | 23.51 | Sağ | 49 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.51 | 23.53 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.55 | 23.59 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 24.09 | 24.09 | Sol | 37 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 24.11 | 24.11 | Sol | 35 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 24.44 | 24.44 | Sol | 55 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.21 | 25.23 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.26 | 25.27 | Sol | 13 | altı | sağ alt yuvarlak köşe | 25.27 sn dönüş başladı (okuma 13), 59° / 258 ms |
| 25.30 | 25.31 | Sol | 34 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.41 | 25.43 | Sol | 19 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.48 | 25.48 | Sol | 61 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.47 | 26.53 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |
| 26.48 | 26.52 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 26.49 sn dönüş başladı (okuma 23), 0° / 5 ms |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.3, 8 R90C 2.9, 7 L90C 4.2, 6 GAP 4.7, 5 L90C 5.3, 4 L60S 5.9, 3 R60S 6.7, 2 R90S 7.4, 1 L90S 8.1, 34 L90S 9.2, 33 L45S 9.5, 32 R90S 10.1, 31 L90S 10.9, 30 R90S 11.6, 29 L45S 12.4, 28 L90S 13.0, 27 X 13.8, 26 L90C 14.1, 25 L90C 14.8, 24 L90C 15.8, 23 X 16.9, 22 R90C 17.4, 21 L90C 18.0, 20 L90C 18.5, 19 L90S 19.6, 18 R90S 20.4, 17 X 21.1, 16 L90S 21.6, 15 L90S 22.3, 14 L90S 22.9, 13 X 23.7, 12 L90S 24.2, 11 L90C 25.3

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu3_kart.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu3_donusler.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu3_genel.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu3_yon.png
