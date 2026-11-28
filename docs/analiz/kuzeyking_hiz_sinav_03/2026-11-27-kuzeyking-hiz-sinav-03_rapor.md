# Kosu analizi: 2026-11-27-kuzeyking-hiz-sinav-03

Kaynak: YOGUN bellek kaydi (2011 ornek, eksik parca 67). Yon: saat yonu tersi (CCW). Sure 26.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 89, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 25.55 sn.
Son durum: DUR. Donus 33 (kose 28, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.6 sn. Ani teker komut degisimi 216 (8.1/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.9 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 16.3 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi +1 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 20.5 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +8 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 23.1 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  729 |  6.7 /  2.2 |  7.3 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  801 |  2.8 /  1.1 |  3.5 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  720 |  8.8 /  2.4 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  644 | 10.6 /  3.7 |  9.5 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  770 | 10.0 /  3.6 |  0.0 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  745 |  2.2 /  0.4 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  716 |  4.8 /  1.7 |  0.0 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  682 |  8.4 /  2.4 | 13.7 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  724 |  7.2 /  2.5 |  5.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  685 | 15.1 /  5.5 |  4.7 | 3 |  83% | 1
24 L90C  -> 23 X     |  280 |  616 |  7.3 /  2.7 |  7.2 | 1 | 100% | 0
23 X     -> 22 R90C  |  452 |  791 |  1.5 /  0.5 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  738 |  6.2 /  2.0 |  5.7 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  709 | 10.7 /  3.3 |  5.4 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  748 |  5.9 /  1.8 |  5.7 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  702 |  2.7 /  0.9 | 12.7 | 2 |  80% | 1
13 X     -> 12 L90S  |  388 |  795 |  1.6 /  0.6 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  723 | 15.6 /  4.3 |  2.7 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  810 |  7.9 /  1.8 |  1.2 | 1 |  84% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.26 | SOL |  +66 |  315 | 10 L90C (+3) | kose | 29/69/71/84
  2.47 | SAG |  -73 |  314 | 9 R90C (-5) | kose | 93/94/53/11
  3.08 | SAG |  -74 |  322 | 8 R90C (-7) | kose | 94/91/69/2
  4.16 | SOL |  +70 |  300 | 7 L90C (-9) | kose | 21/56/89/86
  5.27 | SOL |  +80 |  363 | 5 L90C (-10) | kose | 28/72/84/87
  5.89 | SOL |  +57 |  295 | 4 L60S (-39) | kose | 17/18/84/86
  6.68 | SAG |  -59 |  303 | 3 R60S (-34) | kose | 88/56/75/2
  7.37 | SAG |  -94 |  431 | 2 R90S (-20) | kose | 90/90/41/0
  8.07 | SOL |  +70 |  319 | 1 L90S (-14) | kose | 7/59/81/85
  9.19 | SOL | +139 |  628 | 34 L90S (-41) | kose | 9/79/82/87
 10.24 | SAG |  -95 |  465 | 32 R90S (-15) | kose | 92/84/72/9
 11.00 | SOL |  +90 |  403 | 31 L90S (-34) | kose | 5/47/85/85
 11.68 | SAG |  -97 |  414 | 30 R90S (-34) | kose | 92/85/88/0
 12.50 | SOL |  +40 |  209 | 29 L45S (-28) | kose | 17/36/84/90
 13.09 | SOL |  +94 |  450 | 28 L90S (-30) | kose | 1/53/86/87
 13.74 | SAG |   -1 |   15 | 28 L90S (+217) | ters_kipirti | 91/66/2/10
 14.33 | SOL |  +79 |  358 | 26 L90C (+12) | kose | 91/80/88/89
 15.01 | SOL |  +83 |  371 | 25 L90C (+3) | kose | 4/36/92/89
 15.74 | SOL |  +82 |  397 | 24 L90C (+20) | kose | 0/0/91/91
 16.38 | SOL |   +0 |    4 | 23 X (-54) | kavsakta | 24/62/72/44
 16.90 | SAG |  -69 |  269 | 22 R90C (+21) | kose | 91/90/89/76
 17.48 | SOL |  +67 |  299 | 21 L90C (+0) | kose | 0/78/94/84
 17.99 | SOL |  +81 |  395 | 20 L90C (-18) | kose | 0/88/99/90
 19.05 | SOL |  +95 |  463 | 19 L90S (-52) | kose | 0/37/83/85
 19.92 | SAG | -104 |  477 | 18 R90S (-21) | kose | 96/92/94/85
 20.50 | SOL |   +0 |    4 | 17 X (-84) | kavsakta | 49/1/63/77
 21.02 | SOL |  +94 |  467 | 16 L90S (-38) | kose | 17/79/88/88
 21.71 | SOL |  +85 |  419 | 15 L90S (-40) | kose | 5/66/46/80
 22.37 | SOL |  +87 |  433 | 14 L90S (-57) | kose | 25/87/85/89
 23.05 | SAG |   -0 |    7 | 13 X (-123) | kavsakta | 76/81/52/0
 23.66 | SOL |  +94 |  450 | 12 L90S (-34) | kose | 0/19/86/85
 24.88 | SOL |  +55 |  251 | 11 L90C (+6) | kose | 24/74/96/85
 26.44 | SAG |   -0 |    7 | - | duzeltme | 52/2/70/29

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.26 | Sol | 29 | 69 | Yay | S viraj sonu |
| 2 | 2.47 | Sağ | 11 | 53 | Yay | S viraj 2 |
| 3 | 3.08 | Sağ | 2 | 69 | Yay | S viraj 1 |
| 4 | 4.16 | Sol | 21 | 56 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.27 | Sol | 28 | 72 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.89 | Sol | 17 | 18 | Keskin | çapraz sonu |
| 7 | 6.68 | Sağ | 2 | 75 | Yay | çapraz başlangıcı |
| 8 | 7.37 | Sağ | 0 | 41 | Keskin | iç basamak |
| 9 | 8.07 | Sol | 7 | 59 | Yay | üst kenar sonu köşesi |
| 10 | 9.19 | Sol | 9 | 79 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.24 | Sağ | 9 | 72 | Yay | zikzak 3. köşe |
| 12 | 11.00 | Sol | 5 | 47 | Keskin | zikzak 2. köşe |
| 13 | 11.68 | Sağ | 0 | 88 | Yay | zikzak 1. köşe |
| 14 | 12.50 | Sol | 17 | 36 | Keskin | zikzak girişi |
| 15 | 13.09 | Sol | 1 | 53 | Yay | sol kenar köşesi |
| 16 | 13.74 | Sağ | 10 | 2 | Keskin | sol kenar köşesi |
| 17 | 14.33 | Sol | 91 | 80 | Yay | yuvarlak kare 3. köşe |
| 18 | 15.01 | Sol | 4 | 36 | Keskin | yuvarlak kare 2. köşe |
| 19 | 15.74 | Sol | 0 | 0 | Keskin | yuvarlak kare 1. köşe |
| 20 | 16.38 | Sol | 24 | 62 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.90 | Sağ | 76 | 89 | Yay | yuvarlak kare girişi |
| 22 | 17.48 | Sol | 0 | 78 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.99 | Sol | 0 | 88 | Yay | sol alt yuvarlak köşe |
| 24 | 19.05 | Sol | 0 | 37 | Keskin | alt basamak |
| 25 | 19.92 | Sağ | 85 | 94 | Yay | kare çıkışı |
| 26 | 20.50 | Sol | 49 | 1 | Keskin | sağ kare kavşağı (2. geçiş) |
| 27 | 21.02 | Sol | 17 | 79 | Yay | sağ kare 3. köşe |
| 28 | 21.71 | Sol | 5 | 66 | Yay | sağ kare 2. köşe |
| 29 | 22.37 | Sol | 25 | 87 | Yay | sağ kare 1. köşe |
| 30 | 23.05 | Sağ | 0 | 52 | Yay | sağ kare kavşağı (1. geçiş) |
| 31 | 23.66 | Sol | 0 | 19 | Keskin | sağ kare girişi |
| 32 | 24.88 | Sol | 24 | 74 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.17 | Sol | 38 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.16 | Sağ | 30 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.18 | 1.19 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.20 | 1.24 | Sağ | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.25 | 1.26 | Sol | 29 | altı | S viraj sonu | 1.26 sn dönüş başladı (okuma 29), 66° / 315 ms |
| 1.29 | 1.29 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.29 | 1.34 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.31 | 1.31 | Sağ | 73 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.48 | 1.50 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.73 | 1.82 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.39 | 2.43 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.46 | 2.47 | Sağ | 11 | altı | S viraj 2 | 2.47 sn dönüş başladı (okuma 11), 73° / 314 ms |
| 2.49 | 2.50 | Sağ | 22 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.52 | 2.53 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.71 | 2.72 | Sağ | 11 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.74 | 2.75 | Sağ | 14 | altı | S viraj 1 | Yeni dönüş yok |
| 3.02 | 3.04 | Sağ | 54 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.08 | 3.08 | Sağ | 40 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.10 | 3.11 | Sağ | 26 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.36 | 3.36 | Sağ | 46 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.16 | 4.16 | Sol | 21 | altı | kesikli bölümün alt köşesi | 4.16 sn dönüş başladı (okuma 21), 70° / 300 ms |
| 4.18 | 4.20 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.37 | 4.42 | Sol | 8 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.22 | 5.23 | Sol | 64 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.27 | 5.27 | Sol | 28 | altı | sağ üst yuvarlak köşe | 5.27 sn dönüş başladı (okuma 28), 80° / 363 ms |
| 5.29 | 5.29 | Sol | 30 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.56 | 5.57 | Sol | 13 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.59 | 5.61 | Sol | 20 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.88 | 5.89 | Sol | 17 | altı | çapraz sonu | 5.89 sn dönüş başladı (okuma 17), 57° / 295 ms, keskin köşe |
| 5.91 | 5.92 | Sol | 17 | altı | çapraz sonu | Yeni dönüş yok |
| 6.09 | 6.10 | Sol | 35 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.13 | 6.13 | Sol | 45 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.67 | 6.67 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.70 | 6.71 | Sağ | 14 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.88 | 6.90 | Sağ | 8 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.36 | 7.36 | Sağ | 40 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.38 | 7.39 | Sağ | 19 | altı | iç basamak | Yeni dönüş yok |
| 7.72 | 7.74 | Sağ | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.76 | 7.76 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.00 | 8.02 | Sol | 57 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.06 | 8.06 | Sol | 45 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.10 | 8.11 | Sol | 38 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.29 | 8.31 | Sol | 20 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.13 | 9.15 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.19 | 9.19 | Sol | 9 | altı | sol üst köşe (bitişten önce) | 9.19 sn dönüş başladı (okuma 9), 139° / 628 ms, keskin köşe |
| 9.21 | 9.21 | Sol | 53 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.16 | 10.20 | Sağ | 57 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.23 | 10.24 | Sağ | 9 | altı | zikzak 3. köşe | 10.24 sn dönüş başladı (okuma 9), 95° / 465 ms, keskin köşe |
| 10.58 | 10.58 | Sağ | 28 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.60 | 10.61 | Sağ | 15 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.99 | 10.99 | Sol | 65 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.02 | 11.02 | Sol | 57 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.34 | 11.34 | Sol | 48 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.37 | 11.37 | Sol | 55 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.60 | 11.62 | Sağ | 65 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.66 | 11.66 | Sağ | 34 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.70 | 11.70 | Sağ | 48 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.02 | 12.02 | Sağ | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.04 | 12.05 | Sağ | 19 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.20 | 12.21 | Sol | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.36 | 12.42 | Sağ | 40 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.38 | 12.44 | Sol | 53 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.49 | 12.50 | Sol | 17 | altı | zikzak girişi | 12.50 sn dönüş başladı (okuma 17), 40° / 209 ms, keskin köşe |
| 12.57 | 12.60 | Sol | 13 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.66 | 12.66 | Sol | 32 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.03 | 13.06 | Sol | 63 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.08 | 13.08 | Sol | 54 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.10 | 13.11 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.47 | 13.48 | Sol | 8 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.51 | 13.51 | Sol | 56 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.74 | 13.74 | Sağ | 10 | altı | sol kenar köşesi | 13.74 sn dönüş başladı (okuma 10), 1° / 15 ms, keskin köşe |
| 13.76 | 13.76 | Sol | 40 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.77 | 13.78 | Sağ | 28 | altı | sol kenar köşesi sonrası | Kavşak |
| 13.78 | 13.78 | Sol | 21 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.92 | 14.94 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.99 | 14.99 | Sol | 51 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.03 | 15.03 | Sol | 43 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.05 | 15.05 | Sağ | 64 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.21 | 15.23 | Sol | 69 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.28 | 15.29 | Sol | 26 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.42 | 15.42 | Sağ | 69 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.75 | 15.75 | Sol | 23 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.03 | 16.03 | Sol | 54 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.07 | 16.07 | Sol | 35 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.38 | 16.38 | Sol | 24 | altı | yuvarlak kare kavşağı (1. geçiş) | 16.38 sn dönüş başladı (okuma 24), 0° / 4 ms |
| 16.38 | 16.41 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 16.79 | 16.81 | Sağ | 52 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 17.07 | 17.08 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.11 | 17.11 | Sağ | 44 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.48 | 17.48 | Sol | 30 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.49 | 17.49 | Sol | 15 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.70 | 17.70 | Sol | 70 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.01 | 18.02 | Sol | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.33 | 18.33 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.04 | 19.04 | Sol | 45 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.06 | 19.07 | Sol | 8 | altı | alt basamak | Yeni dönüş yok |
| 19.43 | 19.45 | Sol | 10 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.86 | 19.86 | Sağ | 65 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.26 | 20.27 | Sağ | 17 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.29 | 20.29 | Sağ | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 20.50 | 20.51 | Sol | 49 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | 20.50 sn dönüş başladı (okuma 49), 0° / 4 ms |
| 20.51 | 20.51 | Sağ | 22 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.53 | 20.54 | Sağ | 25 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.59 | 20.61 | Sağ | 72 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.02 | 21.02 | Sol | 17 | altı | sağ kare 3. köşe | 21.02 sn dönüş başladı (okuma 17), 94° / 467 ms, keskin köşe |
| 21.04 | 21.04 | Sol | 50 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.41 | 21.42 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.67 | 21.70 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.70 | 21.70 | Sol | 62 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 22.37 | 22.37 | Sol | 25 | altı | sağ kare 1. köşe | 22.37 sn dönüş başladı (okuma 25), 87° / 433 ms, keskin köşe |
| 22.39 | 22.39 | Sol | 32 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 22.73 | 22.73 | Sol | 15 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.75 | 22.76 | Sol | 14 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 23.06 | 23.06 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.07 | 23.07 | Sağ | 15 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 23.08 | 23.08 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.12 | 23.13 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.61 | 23.61 | Sol | 74 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.66 | 23.66 | Sol | 48 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.67 | 23.67 | Sol | 23 | altı | sağ kare girişi | Yeni dönüş yok |
| 24.88 | 24.88 | Sol | 24 | altı | sağ alt yuvarlak köşe | 24.88 sn dönüş başladı (okuma 24), 55° / 251 ms |
| 24.91 | 24.93 | Sol | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.02 | 25.05 | Sol | 26 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.44 | 26.57 | Sağ | 21 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 26.44 sn dönüş başladı (okuma 29), 0° / 7 ms |
| 26.44 | 26.49 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.1, 7 L90C 4.2, 6 GAP 4.8, 5 L90C 5.3, 4 L60S 6.0, 3 R60S 6.7, 2 R90S 7.5, 1 L90S 8.1, 34 L90S 9.3, 33 L45S 9.7, 32 R90S 10.3, 31 L90S 11.1, 30 R90S 11.7, 29 L45S 12.6, 28 L90S 13.2, 27 X 14.1, 26 L90C 14.3, 25 L90C 15.0, 24 L90C 15.6, 23 X 16.4, 22 R90C 16.9, 21 L90C 17.5, 20 L90C 18.0, 19 L90S 19.2, 18 R90S 20.0, 17 X 20.7, 16 L90S 21.1, 15 L90S 21.8, 14 L90S 22.5, 13 X 23.2, 12 L90S 23.7, 11 L90C 24.9

Gorseller:
- docs/analiz/kuzeyking_hiz_sinav_03/2026-11-27-kuzeyking-hiz-sinav-03_kart.png
- docs/analiz/kuzeyking_hiz_sinav_03/2026-11-27-kuzeyking-hiz-sinav-03_donusler.png
- docs/analiz/kuzeyking_hiz_sinav_03/2026-11-27-kuzeyking-hiz-sinav-03_genel.png
- docs/analiz/kuzeyking_hiz_sinav_03/2026-11-27-kuzeyking-hiz-sinav-03_yon.png
