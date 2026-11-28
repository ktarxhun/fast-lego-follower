# Kosu analizi: 2026-11-27-kuzeyking-hiz-yumusak-01

Kaynak: YOGUN bellek kaydi (1681 ornek, eksik parca 119). Yon: saat yonu tersi (CCW). Sure 25.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 91, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 24.78 sn.
Son durum: DUR. Donus 33 (kose 30, duzlukte duzeltme 1, kavsakta 1, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.0 sn. Ani teker komut degisimi 160 (6.2/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.6 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 16.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 20.0 sn: K algisi yok, donus -, yon degisimi +12 -> duz gecti
- eleman 13 X, 22.4 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  727 |  7.0 /  2.4 |  6.6 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  791 |  1.8 /  0.6 |  0.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  766 |  2.9 /  0.7 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  615 | 16.1 /  5.6 |  7.6 | 0 |  50% | 1
 1 L90S  -> 34 L90S  |  616 |  784 |  7.6 /  1.6 |  2.2 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  777 |  3.1 /  1.0 |  0.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  689 |  7.7 /  2.8 |  8.2 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  703 |  8.8 /  3.2 |  7.7 | 1 |  92% | 0
30 R90S  -> 29 L45S  |  324 |  765 |  5.0 /  1.3 |  5.3 | 4 | 100% | 0
28 L90S  -> 27 X     |  344 |  675 | 11.0 /  4.0 |  4.8 | 1 |  82% | 1
24 L90C  -> 23 X     |  280 |  712 |  6.3 /  2.5 |  0.0 | 2 | 100% | 0
23 X     -> 22 R90C  |  452 |  805 |  1.2 /  0.5 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  712 | 16.3 /  4.3 |  4.5 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  693 | 12.3 /  4.1 |  9.4 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  778 |  2.5 /  1.0 |  6.2 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  726 |  8.1 /  3.2 |  7.7 | 1 | 100% | 0
13 X     -> 12 L90S  |  388 |  812 |  1.2 /  0.4 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  762 | 14.3 /  4.7 |  2.9 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  796 | 15.9 /  4.0 |  1.4 | 0 |  85% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.32 | SOL |  +65 |  291 | 10 L90C (+12) | kose | 8/66/68/81
  2.49 | SAG |  -67 |  272 | 9 R90C (+0) | kose | 92/96/75/14
  3.17 | SAG |  -68 |  265 | 8 R90C (+25) | kose | 90/83/87/9
  4.29 | SOL |  +67 |  269 | 7 L90C (+2) | kose | 86/83/86/91
  5.31 | SOL |  +73 |  330 | 5 L90C (-15) | kose | 0/72/87/92
  5.91 | SOL |  +47 |  238 | 4 L60S (-21) | kose | 1/63/86/92
  6.66 | SAG |  -62 |  272 | 3 R60S (-12) | kose | 95/82/85/49
  7.33 | SAG |  -96 |  416 | 2 R90S (+0) | kose | 91/82/87/81
  7.96 | SOL |  +82 |  358 | 1 L90S (-143) | kose | 7/20/97/91
  9.06 | SOL | +127 |  526 | 34 L90S (-27) | kose | 0/59/67/89
  9.98 | SAG |  -95 |  431 | 32 R90S (-45) | kose | 95/70/73/10
 10.71 | SOL |  +92 |  426 | 31 L90S (-37) | kose | 10/79/89/88
 11.42 | SAG |  -88 |  336 | 30 R90S (-7) | kose | 96/85/23/90
 12.16 | SOL |  +36 |  182 | 29 L45S (-23) | kose | 10/84/91/96
 12.75 | SOL |  +93 |  440 | 28 L90S (-31) | kose | 0/38/91/91
 13.36 | SAG |   -6 |   78 | 28 L90S (+211) | ters_kipirti | 93/58/0/20
 13.93 | SOL |  +76 |  381 | 26 L90C (-13) | kose | 0/82/82/92
 14.50 | SOL |  +76 |  370 | 25 L90C (-52) | kose | 17/91/88/95
 15.07 | SOL |  +37 |  202 | 25 L90C (+136) | kose | 10/65/91/88
 15.42 | SOL |  +48 |  224 | 24 L90C (+68) | kose | 4/78/88/92
 16.51 | SAG |  -64 |  250 | 22 R90C (+29) | kose | 93/91/91/78
 17.00 | SOL |  +63 |  258 | 21 L90C (+5) | kose | 7/86/87/90
 17.47 | SOL |  +71 |  307 | 20 L90C (-74) | kose | 1/93/91/92
 18.03 | SOL |  +26 |  116 | 20 L90C (+142) | kose | 0/98/96/95
 18.56 | SOL |  +91 |  447 | 19 L90S (-54) | kose | 3/76/90/87
 19.35 | SAG |  -88 |  436 | 18 R90S (-37) | kose | 76/54/76/17
 19.91 | SOL |   -0 |   18 | 17 X (-108) | kavsakta | 0/16/88/87
 20.46 | SOL |  +91 |  391 | 16 L90S (-14) | kose | 91/44/91/89
 21.06 | SOL |  +75 |  391 | 15 L90S (-74) | kose | 1/68/33/74
 21.70 | SOL |  +86 |  410 | 14 L90S (-44) | kose | 11/78/57/91
 22.94 | SOL |  +95 |  485 | 12 L90S (-39) | kose | 0/20/89/88
 24.11 | SOL |  +51 |  218 | 11 L90C (+11) | kose | 2/86/91/91
 25.55 | SAG |   -0 |    5 | - | duzeltme | 37/0/26/21

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.32 | Sol | 8 | 66 | Yay | S viraj sonu |
| 2 | 2.49 | Sağ | 14 | 75 | Yay | S viraj 2 |
| 3 | 3.17 | Sağ | 9 | 87 | Yay | S viraj 1 |
| 4 | 4.29 | Sol | 86 | 83 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.31 | Sol | 0 | 72 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.91 | Sol | 1 | 63 | Yay | çapraz sonu |
| 7 | 6.66 | Sağ | 49 | 85 | Yay | çapraz başlangıcı |
| 8 | 7.33 | Sağ | 81 | 87 | Yay | iç basamak |
| 9 | 7.96 | Sol | 7 | 20 | Keskin | üst kenar sonu köşesi |
| 10 | 9.06 | Sol | 0 | 59 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.98 | Sağ | 10 | 73 | Yay | zikzak 3. köşe |
| 12 | 10.71 | Sol | 10 | 79 | Yay | zikzak 2. köşe |
| 13 | 11.42 | Sağ | 90 | 23 | Keskin | zikzak 1. köşe |
| 14 | 12.16 | Sol | 10 | 84 | Yay | zikzak girişi |
| 15 | 12.75 | Sol | 0 | 38 | Keskin | sol kenar köşesi |
| 16 | 13.36 | Sağ | 20 | 0 | Keskin | sol kenar köşesi |
| 17 | 13.93 | Sol | 0 | 82 | Yay | yuvarlak kare 3. köşe |
| 18 | 14.50 | Sol | 17 | 91 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.07 | Sol | 10 | 65 | Yay | yuvarlak kare 2. köşe |
| 20 | 15.42 | Sol | 4 | 78 | Yay | yuvarlak kare 1. köşe |
| 21 | 16.51 | Sağ | 78 | 91 | Yay | yuvarlak kare girişi |
| 22 | 17.00 | Sol | 7 | 86 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.47 | Sol | 1 | 93 | Yay | sol alt yuvarlak köşe |
| 24 | 18.03 | Sol | 0 | 98 | Yay | sol alt yuvarlak köşe |
| 25 | 18.56 | Sol | 3 | 76 | Yay | alt basamak |
| 26 | 19.35 | Sağ | 17 | 76 | Yay | kare çıkışı |
| 27 | 19.91 | Sol | 0 | 16 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 20.46 | Sol | 91 | 44 | Keskin | sağ kare 3. köşe |
| 29 | 21.06 | Sol | 1 | 68 | Yay | sağ kare 2. köşe |
| 30 | 21.70 | Sol | 11 | 78 | Yay | sağ kare 1. köşe |
| 31 | 22.94 | Sol | 0 | 20 | Keskin | sağ kare girişi |
| 32 | 24.11 | Sol | 2 | 86 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.17 | Sağ | 37 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.17 | Sol | 38 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.24 | 1.25 | Sol | 62 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.26 | 1.27 | Sağ | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.31 | 1.32 | Sol | 8 | altı | S viraj sonu | 1.32 sn dönüş başladı (okuma 8), 65° / 291 ms |
| 1.35 | 1.38 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.56 | 1.57 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.63 | 1.63 | Sol | 68 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.76 | 1.84 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.41 | 2.43 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.48 | 2.49 | Sağ | 14 | altı | S viraj 2 | 2.49 sn dönüş başladı (okuma 14), 67° / 272 ms |
| 2.51 | 2.52 | Sağ | 19 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.52 | 2.53 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.68 | 2.68 | Sağ | 60 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.72 | 2.73 | Sağ | 26 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.05 | 3.08 | Sağ | 58 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.17 | 3.19 | Sağ | 9 | altı | S viraj 1 | 3.17 sn dönüş başladı (okuma 9), 68° / 265 ms |
| 3.33 | 3.34 | Sağ | 17 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.37 | 3.37 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.49 | 4.49 | Sol | 56 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.30 | 5.30 | Sol | 55 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.32 | 5.33 | Sol | 18 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.56 | 5.57 | Sol | 25 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.60 | 5.60 | Sol | 50 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.91 | 5.91 | Sol | 38 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.93 | 5.95 | Sol | 9 | altı | çapraz sonu | Yeni dönüş yok |
| 6.10 | 6.10 | Sol | 68 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.66 | 6.66 | Sağ | 49 | üstü veya eşit | çapraz başlangıcı | 6.66 sn dönüş başladı (okuma 49), 62° / 272 ms, keskin köşe |
| 6.78 | 6.79 | Sağ | 15 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.83 | 6.83 | Sağ | 15 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.27 | 7.27 | Sağ | 72 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.67 | 7.68 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.70 | 7.70 | Sağ | 37 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 7.95 | 7.95 | Sol | 50 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.98 | 7.99 | Sol | 25 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.24 | 8.24 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.00 | 9.03 | Sol | 59 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.06 | 9.06 | Sol | 30 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.07 | 9.07 | Sol | 25 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.40 | 9.40 | Sol | 69 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.51 | 9.53 | Sol | 9 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.97 | 9.98 | Sağ | 10 | altı | zikzak 3. köşe | 9.98 sn dönüş başladı (okuma 10), 95° / 431 ms, keskin köşe |
| 10.00 | 10.00 | Sağ | 48 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.33 | 10.33 | Sağ | 54 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.37 | 10.37 | Sağ | 56 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.71 | 10.71 | Sol | 10 | altı | zikzak 2. köşe | 10.71 sn dönüş başladı (okuma 10), 92° / 426 ms, keskin köşe |
| 10.73 | 10.73 | Sol | 52 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.07 | 11.08 | Sol | 21 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.30 | 11.30 | Sağ | 67 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.68 | 11.68 | Sağ | 65 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.70 | 11.71 | Sağ | 16 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.86 | 11.86 | Sol | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.04 | 12.08 | Sağ | 50 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.04 | 12.16 | Sol | 10 | altı | zikzak girişi | 12.16 sn dönüş başladı (okuma 10), 36° / 182 ms, keskin köşe |
| 12.20 | 12.21 | Sol | 8 | altı | zikzak girişi | Yeni dönüş yok |
| 12.27 | 12.29 | Sol | 11 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.71 | 12.71 | Sol | 69 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.75 | 12.75 | Sol | 35 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.77 | 12.77 | Sol | 32 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.36 | 13.36 | Sağ | 20 | altı | sol kenar köşesi | 13.36 sn dönüş başladı (okuma 20), 6° / 78 ms, keskin köşe |
| 13.37 | 13.37 | Sol | 73 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.92 | 13.92 | Sol | 26 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 13.94 | 13.94 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.21 | 14.23 | Sol | 44 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.49 | 14.50 | Sol | 17 | altı | yuvarlak kare 2. köşe | 14.50 sn dönüş başladı (okuma 17), 76° / 370 ms |
| 14.52 | 14.53 | Sol | 17 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.61 | 14.61 | Sağ | 70 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.65 | 14.71 | Sol | 65 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.78 | 14.79 | Sol | 19 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.03 | 15.07 | Sol | 10 | altı | yuvarlak kare 2. köşe | 15.07 sn dönüş başladı (okuma 10), 37° / 202 ms |
| 15.11 | 15.16 | Sol | 12 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.21 | 15.28 | Sol | 19 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.27 | 15.28 | Sağ | 70 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.42 | 15.42 | Sol | 37 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.45 | 15.47 | Sol | 13 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.52 | 15.53 | Sol | 51 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.58 | 15.59 | Sol | 31 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.98 | 15.98 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.39 | 16.41 | Sağ | 54 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.67 | 16.68 | Sağ | 27 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.70 | 16.71 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.92 | 16.93 | Sol | 56 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.02 | 17.03 | Sol | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.17 | 17.18 | Sol | 17 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.20 | 17.20 | Sol | 23 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.45 | 17.46 | Sol | 24 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.50 | 17.51 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.74 | 17.75 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.96 | 17.96 | Sol | 52 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.06 | 18.08 | Sol | 15 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 18.58 | 18.58 | Sol | 51 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.95 | 18.96 | Sol | 8 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.33 | 19.33 | Sol | 74 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.34 | 19.35 | Sağ | 17 | altı | kare çıkışı | 19.35 sn dönüş başladı (okuma 17), 88° / 436 ms, keskin köşe |
| 19.37 | 19.37 | Sağ | 46 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.71 | 19.71 | Sağ | 39 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.90 | 19.90 | Sol | 24 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.92 | 19.92 | Sol | 32 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.93 | 19.93 | Sağ | 30 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.95 | 19.95 | Sağ | 22 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.77 | 20.77 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.02 | 21.06 | Sağ | 69 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.05 | 21.05 | Sol | 55 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.08 | 21.08 | Sol | 65 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.38 | 21.38 | Sol | 18 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.40 | 21.41 | Sol | 20 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.69 | 21.70 | Sol | 11 | altı | sağ kare 1. köşe | 21.70 sn dönüş başladı (okuma 11), 86° / 410 ms, keskin köşe |
| 21.72 | 21.72 | Sol | 57 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 22.06 | 22.07 | Sol | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.34 | 22.34 | Sağ | 24 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.38 | 22.39 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 74 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.93 | 22.93 | Sol | 41 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.95 | 22.95 | Sol | 28 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.33 | 23.33 | Sol | 25 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.04 | 24.05 | Sol | 63 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.09 | 24.11 | Sol | 27 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.23 | 24.25 | Sol | 26 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.29 | 24.30 | Sol | 26 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.52 | 25.57 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 25.55 sn dönüş başladı (okuma 21), 0° / 5 ms |
| 25.53 | 25.57 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.3, 6 GAP 4.8, 5 L90C 5.3, 4 L60S 5.9, 3 R60S 6.7, 2 R90S 7.3, 1 L90S 8.0, 34 L90S 9.1, 33 L45S 9.5, 32 R90S 10.1, 31 L90S 10.8, 30 R90S 11.4, 29 L45S 12.2, 28 L90S 12.8, 27 X 13.7, 26 L90C 13.9, 25 L90C 14.6, 24 L90C 15.2, 23 X 16.1, 22 R90C 16.5, 21 L90C 17.0, 20 L90C 17.6, 19 L90S 18.7, 18 R90S 19.4, 17 X 20.1, 16 L90S 20.5, 15 L90S 21.2, 14 L90S 21.8, 13 X 22.5, 12 L90S 23.0, 11 L90C 24.1

Gorseller:
- docs/analiz/kuzeyking_hiz_yumusak_01/2026-11-27-kuzeyking-hiz-yumusak-01_kart.png
- docs/analiz/kuzeyking_hiz_yumusak_01/2026-11-27-kuzeyking-hiz-yumusak-01_donusler.png
- docs/analiz/kuzeyking_hiz_yumusak_01/2026-11-27-kuzeyking-hiz-yumusak-01_genel.png
- docs/analiz/kuzeyking_hiz_yumusak_01/2026-11-27-kuzeyking-hiz-yumusak-01_yon.png
