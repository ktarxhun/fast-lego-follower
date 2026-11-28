# Kosu analizi: 2026-11-28-kuzeyking-v26-cw-kosu2

Kaynak: YOGUN bellek kaydi (2391 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 26.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: 25.92 sn.
Son durum: DUR. Donus 32 (kose 30, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.1 sn. Ani teker komut degisimi 124 (4.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 1.6 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 4.2 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 8.3 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 27 X, 10.7 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +1 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
12 R90S  -> 13 X     |  388 |  743 |  4.6 /  1.1 |  0.0 | 2 |  91% | 1
13 X     -> 14 R90S  |  288 |  797 |  1.1 /  0.3 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  726 |  6.9 /  2.2 |  0.0 | 1 |  91% | 0
18 L90S  -> 19 R90S  |  340 |  728 |  3.2 /  1.1 |  0.0 | 2 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  769 |  2.2 /  0.5 |  2.9 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  722 | 11.6 /  3.8 |  7.7 | 1 |  94% | 1
23 X     -> 24 R90C  |  280 |  725 |  0.4 /  0.1 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  784 |  2.6 /  1.0 |  4.7 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  773 |  1.1 /  0.2 |  0.0 | 2 |  96% | 1
30 L90S  -> 31 R90S  |  316 |  633 | 17.8 /  4.4 |  5.9 | 0 |  62% | 1
31 R90S  -> 32 L90S  |  316 |  727 |  3.1 /  0.8 |  0.0 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  738 |  3.6 /  1.4 |  5.0 | 1 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  778 |  5.5 /  1.1 |  2.0 | 1 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  653 | 10.0 /  3.3 | 10.2 | 0 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  724 |  4.5 /  1.5 |  8.7 | 2 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  732 |  6.6 /  2.4 |  6.7 | 2 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  788 |  1.2 /  0.4 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  770 | 11.3 /  2.7 |  1.2 | 0 | 100% | 0
11 R90C  -> 12 R90S  |  516 |  757 |  8.0 /  2.3 |  5.3 | 0 |  48% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.73 | SAG |  -88 |  403 | 12 R90S (-33) | kose | 93/88/17/0
  1.56 | SOL |   -0 |    5 | 13 X (-119) | kavsakta | 0/67/61/52
  2.01 | SAG |  -92 |  411 | 14 R90S (-47) | kose | 92/81/60/1
  2.73 | SAG |  -87 |  377 | 15 R90S (-50) | kose | 85/84/36/2
  3.39 | SAG |  -92 |  406 | 16 R90S (-52) | kose | 93/82/32/5
  4.47 | SOL |  +87 |  383 | 18 L90S (-29) | kose | 2/75/69/90
  5.24 | SAG |  -88 |  390 | 19 R90S (-52) | kose | 89/87/64/18
  6.27 | SAG |  -71 |  307 | 20 R90C (-29) | kose | 91/87/63/30
  6.83 | SAG |  -77 |  319 | 21 R90C (-34) | kose | 96/83/82/16
  7.47 | SOL |  +70 |  314 | 22 L90C (-9) | kose | 0/76/83/87
  8.12 | SOL |   +0 |    5 | 22 L90C (+344) | kose | 2/53/71/36
  8.65 | SAG |  -73 |  312 | 24 R90C (-32) | kose | 96/93/95/0
  9.35 | SAG |  -76 |  319 | 25 R90C (-12) | kose | 89/81/58/17
 10.02 | SAG |  -72 |  295 | 26 R90C (-10) | kose | 97/95/88/5
 10.72 | SOL |   +0 |    4 | 27 X (-52) | kavsakta | 0/64/67/43
 11.17 | SAG |  -99 |  439 | 28 R90S (-52) | kose | 94/81/26/1
 11.97 | SAG |  -48 |  244 | 29 R45S (-28) | kose | 91/94/92/4
 12.66 | SOL | +110 |  481 | 30 L90S (-64) | kose | 0/81/70/86
 13.42 | SAG |  -93 |  401 | 31 R90S (-132) | kose | 94/91/88/0
 14.19 | SOL |  +90 |  403 | 32 L90S (-41) | kose | 30/51/84/87
 15.03 | SAG | -139 |  556 | 33 R45S (-56) | kose | 91/84/86/2
 16.38 | SAG |  -94 |  419 | 1 R90S (-54) | kose | 95/79/73/0
 17.11 | SOL |  +90 |  416 | 2 L90S (-44) | kose | 0/70/81/90
 17.89 | SOL |  +49 |  252 | 3 L60S (-30) | kose | 23/37/97/88
 18.63 | SAG |  -52 |  256 | 4 R60S (-33) | kose | 92/85/32/19
 19.19 | SAG | -105 |  412 | 5 R90C (-26) | kose | 89/89/69/18
 20.41 | SAG |  -74 |  358 | 7 R90C (-49) | kose | 94/87/92/10
 21.74 | SOL |  +69 |  284 | 8 L90C (+6) | kose | 0/92/93/87
 22.38 | SOL |  +77 |  341 | 9 L90C (-5) | kose | 0/21/86/89
 23.53 | SAG |  -72 |  344 | 10 R90C (-15) | kose | 87/71/71/21
 25.27 | SAG |  -64 |  282 | 11 R90C (-1) | kose | 94/85/82/18
 26.00 | SAG |   -0 |    5 | 11 R90C (+299) | kose | 36/18/37/32

## Numaralı dış sensör dönüşleri
İlk tur: 31 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.73 | Sağ | 0 | 17 | Keskin | sağ kare girişi |
| 2 | 1.56 | Sol | 0 | 67 | Yay | sağ kare kavşağı (1. geçiş) |
| 3 | 2.01 | Sağ | 1 | 60 | Yay | sağ kare 1. köşe |
| 4 | 2.73 | Sağ | 2 | 36 | Keskin | sağ kare 2. köşe |
| 5 | 3.39 | Sağ | 5 | 32 | Keskin | sağ kare 3. köşe |
| 6 | 4.47 | Sol | 2 | 75 | Yay | kare çıkışı |
| 7 | 5.24 | Sağ | 18 | 64 | Yay | alt basamak |
| 8 | 6.27 | Sağ | 30 | 63 | Yay | sol alt yuvarlak köşe |
| 9 | 6.83 | Sağ | 16 | 82 | Yay | sol alt yuvarlak köşe 2 |
| 10 | 7.47 | Sol | 0 | 76 | Yay | yuvarlak kare girişi |
| 11 | 8.12 | Sol | 2 | 53 | Yay | yuvarlak kare girişi |
| 12 | 8.65 | Sağ | 0 | 95 | Yay | yuvarlak kare 1. köşe |
| 13 | 9.35 | Sağ | 17 | 58 | Yay | yuvarlak kare 2. köşe |
| 14 | 10.02 | Sağ | 5 | 88 | Yay | yuvarlak kare 3. köşe |
| 15 | 10.72 | Sol | 0 | 64 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 16 | 11.17 | Sağ | 1 | 26 | Keskin | sol kenar köşesi |
| 17 | 11.97 | Sağ | 4 | 92 | Yay | zikzak girişi |
| 18 | 12.66 | Sol | 0 | 81 | Yay | zikzak 1. köşe |
| 19 | 13.42 | Sağ | 0 | 88 | Yay | zikzak 2. köşe |
| 20 | 14.19 | Sol | 30 | 51 | Yay | zikzak 3. köşe |
| 21 | 15.03 | Sağ | 2 | 86 | Yay | zikzak çıkışı |
| 22 | 16.38 | Sağ | 0 | 73 | Yay | üst kenar sonu köşesi |
| 23 | 17.11 | Sol | 0 | 70 | Yay | iç basamak |
| 24 | 17.89 | Sol | 23 | 37 | Keskin | çapraz başlangıcı |
| 25 | 18.63 | Sağ | 19 | 32 | Keskin | çapraz sonu |
| 26 | 19.19 | Sağ | 18 | 69 | Yay | sağ üst yuvarlak köşe |
| 27 | 20.41 | Sağ | 10 | 92 | Yay | kesikli bölümün alt köşesi |
| 28 | 21.74 | Sol | 0 | 92 | Yay | S viraj 1 |
| 29 | 22.38 | Sol | 0 | 21 | Keskin | S viraj 2 |
| 30 | 23.53 | Sağ | 21 | 71 | Yay | S viraj sonu |
| 31 | 25.27 | Sağ | 18 | 82 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.17 | Sağ | 36 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.07 | 0.17 | Sol | 35 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.72 | 0.72 | Sağ | 51 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 0.74 | 0.76 | Sağ | 9 | altı | sağ kare girişi | Yeni dönüş yok |
| 1.06 | 1.07 | Sağ | 17 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.09 | 1.09 | Sağ | 22 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.50 | 1.52 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 1.56 | 1.56 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 1.56 | 1.56 | Sağ | 52 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 1.58 | 1.58 | Sol | 22 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 1.58 | 1.59 | Sağ | 14 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 2.01 | 2.01 | Sağ | 50 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 2.02 | 2.04 | Sağ | 13 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 2.36 | 2.37 | Sağ | 9 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.39 | 2.39 | Sağ | 40 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.73 | 2.73 | Sağ | 56 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 2.75 | 2.75 | Sağ | 60 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 3.04 | 3.04 | Sağ | 38 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.06 | 3.07 | Sağ | 8 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.38 | 3.38 | Sağ | 54 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 3.40 | 3.41 | Sağ | 10 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 3.72 | 3.72 | Sağ | 52 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.75 | 3.75 | Sağ | 47 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.00 | 4.02 | Sol | 58 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.09 | 4.09 | Sağ | 16 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 4.10 | 4.10 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 4.11 | 4.11 | Sağ | 43 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 4.46 | 4.46 | Sol | 52 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 4.48 | 4.49 | Sol | 10 | altı | kare çıkışı | Yeni dönüş yok |
| 4.78 | 4.78 | Sol | 47 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.80 | 4.80 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.24 | 5.24 | Sağ | 18 | altı | alt basamak | 5.24 sn dönüş başladı (okuma 18), 88° / 390 ms, keskin köşe |
| 5.26 | 5.26 | Sağ | 32 | altı | alt basamak | Yeni dönüş yok |
| 5.57 | 5.57 | Sağ | 36 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.59 | 5.59 | Sağ | 48 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.27 | 6.27 | Sağ | 30 | altı | sol alt yuvarlak köşe | 6.27 sn dönüş başladı (okuma 30), 71° / 307 ms |
| 6.30 | 6.31 | Sağ | 35 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 6.48 | 6.49 | Sağ | 42 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.52 | 6.53 | Sağ | 22 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.83 | 6.83 | Sağ | 16 | altı | sol alt yuvarlak köşe 2 | 6.83 sn dönüş başladı (okuma 16), 77° / 319 ms |
| 6.86 | 6.88 | Sağ | 41 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.06 | 7.08 | Sağ | 24 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.11 | 7.12 | Sağ | 17 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.46 | 7.46 | Sol | 47 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 7.49 | 7.49 | Sol | 48 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 7.72 | 7.72 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.75 | 7.75 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.11 | 8.11 | Sol | 42 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 8.11 | 8.12 | Sağ | 36 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 8.13 | 8.13 | Sağ | 27 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 8.13 | 8.13 | Sol | 60 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 8.57 | 8.59 | Sağ | 60 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 8.64 | 8.64 | Sağ | 68 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 8.66 | 8.66 | Sağ | 72 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 8.70 | 8.70 | Sol | 67 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.73 | 8.82 | Sağ | 63 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.89 | 8.89 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.92 | 8.93 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.27 | 9.28 | Sağ | 70 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 9.34 | 9.35 | Sağ | 17 | altı | yuvarlak kare 2. köşe | 9.35 sn dönüş başladı (okuma 17), 76° / 319 ms |
| 9.37 | 9.38 | Sağ | 18 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.41 | 9.43 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.59 | 9.59 | Sağ | 49 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 9.62 | 9.62 | Sağ | 38 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.02 | 10.02 | Sağ | 38 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 10.04 | 10.04 | Sağ | 46 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 10.23 | 10.24 | Sağ | 21 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.28 | 10.28 | Sağ | 47 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.71 | 10.71 | Sol | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 10.72 | 10.72 | Sağ | 43 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 10.74 | 10.75 | Sağ | 12 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.16 | 11.16 | Sağ | 48 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 11.18 | 11.19 | Sağ | 14 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.53 | 11.53 | Sağ | 54 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.56 | 11.56 | Sağ | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.89 | 11.91 | Sağ | 63 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 11.97 | 11.97 | Sağ | 37 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.00 | 12.10 | Sağ | 27 | altı | zikzak girişi | Yeni dönüş yok |
| 12.02 | 12.03 | Sol | 66 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.05 | 12.05 | Sol | 74 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.08 | 12.10 | Sol | 71 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.13 | 12.14 | Sağ | 34 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.18 | 12.19 | Sağ | 24 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.23 | 12.24 | Sağ | 68 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 12.34 | 12.34 | Sağ | 60 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 12.58 | 12.61 | Sol | 58 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.66 | 12.66 | Sol | 41 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.67 | 12.67 | Sol | 19 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.08 | 13.09 | Sol | 12 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.11 | 13.11 | Sol | 42 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.41 | 13.41 | Sağ | 44 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 13.43 | 13.43 | Sağ | 22 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 13.55 | 13.58 | Sol | 59 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 13.75 | 13.75 | Sağ | 56 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 13.79 | 13.79 | Sağ | 43 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.11 | 14.14 | Sol | 63 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 14.19 | 14.19 | Sol | 30 | altı | zikzak 3. köşe | 14.19 sn dönüş başladı (okuma 30), 90° / 403 ms, keskin köşe |
| 14.21 | 14.21 | Sol | 36 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 14.52 | 14.52 | Sol | 31 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 14.54 | 14.55 | Sol | 11 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 14.94 | 14.94 | Sol | 70 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 15.02 | 15.02 | Sağ | 38 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 15.05 | 15.06 | Sağ | 30 | altı | zikzak çıkışı | Yeni dönüş yok |
| 15.52 | 15.52 | Sağ | 34 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 15.54 | 15.54 | Sağ | 46 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 16.33 | 16.35 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.37 | 16.37 | Sağ | 51 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.40 | 16.40 | Sağ | 65 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.73 | 16.73 | Sağ | 57 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 16.76 | 16.76 | Sağ | 51 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.09 | 17.09 | Sol | 41 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 17.12 | 17.12 | Sol | 18 | altı | iç basamak | Yeni dönüş yok |
| 17.46 | 17.46 | Sol | 30 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 17.49 | 17.49 | Sol | 60 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 17.87 | 17.88 | Sağ | 65 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 17.89 | 17.89 | Sol | 23 | altı | çapraz başlangıcı | 17.89 sn dönüş başladı (okuma 23), 49° / 252 ms, keskin köşe |
| 17.93 | 17.93 | Sol | 41 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 18.07 | 18.08 | Sol | 20 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.11 | 18.11 | Sol | 28 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.63 | 18.63 | Sağ | 19 | altı | çapraz sonu | 18.63 sn dönüş başladı (okuma 19), 52° / 256 ms, keskin köşe |
| 18.66 | 18.66 | Sağ | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 18.80 | 18.81 | Sağ | 14 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 18.84 | 18.85 | Sağ | 35 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.10 | 19.13 | Sağ | 56 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 19.19 | 19.19 | Sağ | 18 | altı | sağ üst yuvarlak köşe | 19.19 sn dönüş başladı (okuma 18), 105° / 412 ms |
| 19.21 | 19.22 | Sağ | 21 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 19.40 | 19.42 | Sağ | 38 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 19.58 | 19.59 | Sol | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 19.61 | 19.61 | Sol | 64 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 19.80 | 19.80 | Sol | 54 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 19.96 | 19.99 | Sağ | 58 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 20.39 | 20.41 | Sağ | 10 | altı | kesikli bölümün alt köşesi | 20.41 sn dönüş başladı (okuma 10), 74° / 358 ms |
| 20.43 | 20.44 | Sağ | 19 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 20.68 | 20.69 | Sağ | 23 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 20.72 | 20.73 | Sağ | 19 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.65 | 21.69 | Sol | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 21.74 | 21.74 | Sol | 71 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 21.75 | 21.75 | Sol | 59 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 21.95 | 21.95 | Sol | 42 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 21.99 | 22.00 | Sol | 21 | altı | S viraj 2 | Yeni dönüş yok |
| 22.30 | 22.33 | Sol | 67 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 22.38 | 22.38 | Sol | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 22.40 | 22.40 | Sol | 47 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 22.45 | 22.46 | Sağ | 70 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 22.49 | 22.57 | Sol | 64 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 22.65 | 22.66 | Sol | 27 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 22.78 | 22.82 | Sağ | 64 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 23.42 | 23.42 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 23.47 | 23.53 | Sağ | 21 | altı | S viraj sonu | 23.53 sn dönüş başladı (okuma 21), 72° / 344 ms |
| 23.55 | 23.60 | Sağ | 14 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.63 | 23.63 | Sağ | 70 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.65 | 23.67 | Sağ | 70 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.69 | 23.69 | Sağ | 69 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.71 | 23.73 | Sağ | 67 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.75 | 23.75 | Sol | 71 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.80 | 23.80 | Sağ | 16 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.83 | 23.83 | Sağ | 41 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.20 | 25.23 | Sağ | 54 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.26 | 25.27 | Sağ | 18 | altı | sağ alt yuvarlak köşe | 25.27 sn dönüş başladı (okuma 18), 64° / 282 ms |
| 25.30 | 25.30 | Sağ | 43 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 25.47 | 25.48 | Sağ | 35 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 25.51 | 25.52 | Sağ | 14 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 25.95 | 26.04 | Sağ | 9 | altı | sağ alt yuvarlak köşe | 26.00 sn dönüş başladı (okuma 32), 0° / 5 ms |
| 25.95 | 26.06 | Sol | 8 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
12 R90S 0.8, 13 X 1.7, 14 R90S 2.1, 15 R90S 2.8, 16 R90S 3.5, 17 X 4.3, 18 L90S 4.5, 19 R90S 5.3, 20 R90C 6.3, 21 R90C 6.9, 22 L90C 7.5, 23 X 8.4, 24 R90C 8.7, 25 R90C 9.4, 26 R90C 10.0, 27 X 10.8, 28 R90S 11.3, 29 R45S 12.0, 30 L90S 12.8, 31 R90S 13.6, 32 L90S 14.3, 33 R45S 15.1, 34 R90S 15.3, 1 R90S 16.5, 2 L90S 17.2, 3 L60S 18.0, 4 R60S 18.7, 5 R90C 19.2, 6 GAP 19.6, 7 R90C 20.5, 8 L90C 21.7, 9 L90C 22.4, 10 R90C 23.6, 11 R90C 25.3

Gorseller:
- docs/analiz/kuzeyking_v26_cw_kosu2/2026-11-28-kuzeyking-v26-cw-kosu2_kart.png
- docs/analiz/kuzeyking_v26_cw_kosu2/2026-11-28-kuzeyking-v26-cw-kosu2_donusler.png
- docs/analiz/kuzeyking_v26_cw_kosu2/2026-11-28-kuzeyking-v26-cw-kosu2_genel.png
- docs/analiz/kuzeyking_v26_cw_kosu2/2026-11-28-kuzeyking-v26-cw-kosu2_yon.png
