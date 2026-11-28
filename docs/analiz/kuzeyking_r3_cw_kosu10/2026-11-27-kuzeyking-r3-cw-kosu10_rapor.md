# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu10

Kaynak: YOGUN bellek kaydi (2522 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 27.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: 26.72 sn.
Son durum: DUR. Donus 33 (kose 29, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.3 sn. Ani teker komut degisimi 128 (4.6/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 3.3 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 5.9 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 10.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 27 X, 12.7 sn: K algisi VAR, donus [('SAG', 0)], yon degisimi -1 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  744 |  3.4 /  1.0 |  5.3 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  721 |  7.8 /  2.0 |  0.0 | 2 |  94% | 0
13 X     -> 14 R90S  |  288 |  746 |  0.9 /  0.3 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  681 |  6.4 /  1.8 |  0.0 | 1 |  91% | 1
18 L90S  -> 19 R90S  |  340 |  693 |  7.1 /  2.0 |  5.4 | 0 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  724 |  6.0 /  1.1 |  2.9 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  713 |  2.1 /  0.7 |  0.0 | 1 |  77% | 1
23 X     -> 24 R90C  |  280 |  757 |  0.9 /  0.3 |  0.0 | 1 | 100% | 0
27 X     -> 28 R90S  |  344 |  757 |  1.3 /  0.4 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  716 |  4.7 /  1.4 |  5.2 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  606 |  4.8 /  1.5 | 18.4 | 2 |  62% | 1
31 R90S  -> 32 L90S  |  316 |  684 |  9.5 /  3.1 |  6.9 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  698 |  2.9 /  1.0 |  0.0 | 4 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  742 |  6.6 /  1.8 |  2.2 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  675 |  5.0 /  1.4 |  0.0 | 0 |  83% | 1
 3 L60S  ->  4 R60S  |  396 |  700 |  8.5 /  2.8 |  0.0 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  752 |  1.8 /  0.6 |  0.0 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  764 |  2.1 /  0.6 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  727 |  6.3 /  1.1 |  0.0 | 2 |  96% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.18 | SAG |  -61 |  272 | 11 R90C (+0) | kose | 95/85/87/6
  2.35 | SAG |  -89 |  429 | 12 R90S (-60) | kose | 94/81/75/29
  3.69 | SAG |  -91 |  413 | 14 R90S (-53) | kose | 90/83/52/14
  4.39 | SAG |  -91 |  414 | 15 R90S (-60) | kose | 87/78/59/10
  5.11 | SAG |  -92 |  413 | 16 R90S (-49) | kose | 90/88/1/0
  5.82 | SOL |   +0 |    7 | 17 X (-129) | kavsakta | 20/81/77/59
  6.23 | SOL |  +88 |  431 | 18 L90S (-23) | kose | 3/50/70/89
  7.09 | SAG |  -91 |  425 | 19 R90S (-56) | kose | 89/84/42/15
  8.16 | SAG |  -69 |  315 | 20 R90C (-34) | kose | 94/83/63/18
  8.75 | SAG |  -80 |  359 | 21 R90C (-48) | kose | 92/92/86/21
  9.43 | SOL |  +61 |  273 | 22 L90C (-5) | kose | 2/57/90/87
 10.08 | SOL |   +0 |    4 | - | duzeltme | 10/77/79/49
 10.62 | SAG |  -65 |  285 | 24 R90C (-17) | kose | 94/94/73/25
 11.31 | SAG |  -70 |  306 | 25 R90C (-4) | kose | 97/86/38/16
 11.98 | SAG |  -74 |  339 | 26 R90C (-15) | kose | 96/93/66/30
 12.71 | SAG |   +0 |    5 | 27 X (-35) | kavsakta | 42/77/52/6
 13.17 | SAG |  -91 |  423 | 28 R90S (-42) | kose | 96/80/72/12
 13.97 | SAG |  -48 |  275 | 29 R45S (+4) | kose | 93/93/90/7
 14.69 | SOL |  +99 |  434 | 30 L90S (-57) | kose | 30/79/80/88
 15.44 | SAG |  -97 |  452 | 31 R90S (-133) | kose | 96/76/73/16
 16.28 | SOL |  +87 |  387 | 32 L90S (-42) | kose | 0/66/81/82
 17.11 | SAG | -130 |  523 | 33 R45S (-42) | kose | 90/89/42/33
 18.44 | SAG |  -91 |  435 | 1 R90S (-57) | kose | 95/84/69/28
 19.18 | SOL |  +82 |  374 | 2 L90S (-133) | kose | 9/73/87/88
 19.96 | SOL |  +42 |  202 | 3 L60S (-5) | kose | 6/49/93/89
 20.70 | SAG |  -51 |  251 | 4 R60S (-26) | kose | 93/85/64/18
 21.26 | SAG | -106 |  430 | 5 R90C (-27) | kose | 91/89/78/31
 22.63 | SAG |  -69 |  313 | 7 R90C (+36) | kose | 90/86/74/13
 23.79 | SOL |  +70 |  310 | 8 L90C (-9) | kose | 18/36/91/88
 24.48 | SOL |  +42 |  218 | 9 L90C (-14) | kose | 16/30/91/87
 24.74 | SOL |  +31 |  185 | 9 L90C (+101) | kose | 25/79/89/85
 25.74 | SAG |  -70 |  351 | 10 R90C (-18) | kose | 87/67/70/6
 27.62 | SAG |   +0 |    4 | - | duzeltme | 42/28/0/19

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.18 | Sağ | 6 | 87 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.35 | Sağ | 29 | 75 | Yay | sağ kare girişi |
| 3 | 3.69 | Sağ | 14 | 52 | Yay | sağ kare 1. köşe |
| 4 | 4.39 | Sağ | 10 | 59 | Yay | sağ kare 2. köşe |
| 5 | 5.11 | Sağ | 0 | 1 | Keskin | sağ kare 3. köşe |
| 6 | 5.82 | Sol | 20 | 81 | Yay | sağ kare kavşağı (2. geçiş) |
| 7 | 6.23 | Sol | 3 | 50 | Yay | kare çıkışı |
| 8 | 7.09 | Sağ | 15 | 42 | Keskin | alt basamak |
| 9 | 8.16 | Sağ | 18 | 63 | Yay | sol alt yuvarlak köşe |
| 10 | 8.75 | Sağ | 21 | 86 | Yay | sol alt yuvarlak köşe 2 |
| 11 | 9.43 | Sol | 2 | 57 | Yay | yuvarlak kare girişi |
| 12 | 10.08 | Sol | 10 | 77 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 13 | 10.62 | Sağ | 25 | 73 | Yay | yuvarlak kare 1. köşe |
| 14 | 11.31 | Sağ | 16 | 38 | Keskin | yuvarlak kare 2. köşe |
| 15 | 11.98 | Sağ | 30 | 66 | Yay | yuvarlak kare 3. köşe |
| 16 | 12.71 | Sağ | 6 | 52 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 17 | 13.17 | Sağ | 12 | 72 | Yay | sol kenar köşesi |
| 18 | 13.97 | Sağ | 7 | 90 | Yay | zikzak girişi |
| 19 | 14.69 | Sol | 30 | 79 | Yay | zikzak 1. köşe |
| 20 | 15.44 | Sağ | 16 | 73 | Yay | zikzak 2. köşe |
| 21 | 16.28 | Sol | 0 | 66 | Yay | zikzak 3. köşe |
| 22 | 17.11 | Sağ | 33 | 42 | Keskin | zikzak çıkışı |
| 23 | 18.44 | Sağ | 28 | 69 | Yay | üst kenar sonu köşesi |
| 24 | 19.18 | Sol | 9 | 73 | Yay | iç basamak |
| 25 | 19.96 | Sol | 6 | 49 | Keskin | çapraz başlangıcı |
| 26 | 20.70 | Sağ | 18 | 64 | Yay | çapraz sonu |
| 27 | 21.26 | Sağ | 31 | 78 | Yay | sağ üst yuvarlak köşe |
| 28 | 22.63 | Sağ | 13 | 74 | Yay | kesikli bölümün alt köşesi |
| 29 | 23.79 | Sol | 18 | 36 | Keskin | S viraj 1 |
| 30 | 24.48 | Sol | 16 | 30 | Keskin | S viraj 2 |
| 31 | 24.74 | Sol | 25 | 79 | Yay | S viraj 2 |
| 32 | 25.74 | Sağ | 6 | 70 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.12 | Sol | 61 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.12 | Sağ | 58 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 1.11 | 1.13 | Sağ | 56 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.16 | 1.18 | Sağ | 35 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.20 | 1.21 | Sağ | 14 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.36 | 1.38 | Sağ | 23 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.40 | 1.41 | Sağ | 14 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.35 | 2.35 | Sağ | 29 | altı | sağ kare girişi | 2.35 sn dönüş başladı (okuma 29), 89° / 429 ms, keskin köşe |
| 2.37 | 2.37 | Sağ | 27 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.71 | 2.71 | Sağ | 42 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.74 | 2.74 | Sağ | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.15 | 3.18 | Sağ | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.21 | 3.21 | Sağ | 32 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.21 | 3.21 | Sol | 20 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.23 | 3.23 | Sağ | 29 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.23 | 3.23 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.68 | 3.69 | Sağ | 14 | altı | sağ kare 1. köşe | 3.69 sn dönüş başladı (okuma 14), 91° / 413 ms, keskin köşe |
| 3.71 | 3.71 | Sağ | 42 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 4.03 | 4.03 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.06 | 4.06 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.38 | 4.39 | Sağ | 10 | altı | sağ kare 2. köşe | 4.39 sn dönüş başladı (okuma 10), 91° / 414 ms, keskin köşe |
| 4.41 | 4.41 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.73 | 4.73 | Sağ | 38 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.75 | 4.75 | Sağ | 52 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.08 | 5.10 | Sağ | 71 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.12 | 5.12 | Sağ | 42 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.44 | 5.45 | Sağ | 26 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.47 | 5.48 | Sağ | 17 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.73 | 5.75 | Sol | 71 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.82 | 5.82 | Sağ | 59 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.82 | 5.82 | Sol | 20 | altı | sağ kare kavşağı (2. geçiş) | 5.82 sn dönüş başladı (okuma 20), 0° / 7 ms |
| 5.83 | 5.83 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.85 | 5.85 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.24 | 6.25 | Sol | 8 | altı | kare çıkışı | Yeni dönüş yok |
| 6.60 | 6.60 | Sol | 29 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.62 | 6.63 | Sol | 16 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 7.09 | 7.09 | Sağ | 15 | altı | alt basamak | 7.09 sn dönüş başladı (okuma 15), 91° / 425 ms, keskin köşe |
| 7.11 | 7.11 | Sağ | 33 | altı | alt basamak | Yeni dönüş yok |
| 7.43 | 7.44 | Sağ | 25 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.46 | 7.47 | Sağ | 8 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 8.16 | 8.16 | Sağ | 18 | altı | sol alt yuvarlak köşe | 8.16 sn dönüş başladı (okuma 18), 69° / 315 ms |
| 8.19 | 8.20 | Sağ | 26 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.38 | 8.39 | Sağ | 18 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.43 | 8.43 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.74 | 8.75 | Sağ | 21 | altı | sol alt yuvarlak köşe 2 | 8.75 sn dönüş başladı (okuma 21), 80° / 359 ms |
| 8.78 | 8.78 | Sağ | 29 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 9.03 | 9.03 | Sağ | 40 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.07 | 9.07 | Sağ | 42 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.25 | 9.25 | Sağ | 71 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.37 | 9.40 | Sol | 57 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.45 | 9.46 | Sol | 22 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.62 | 9.63 | Sol | 23 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.67 | 9.67 | Sol | 21 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.07 | 10.08 | Sol | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | 10.08 sn dönüş başladı (okuma 10), 0° / 4 ms |
| 10.08 | 10.11 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 10.55 | 10.58 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.62 | 10.62 | Sağ | 25 | altı | yuvarlak kare 1. köşe | 10.62 sn dönüş başladı (okuma 25), 65° / 285 ms |
| 10.66 | 10.67 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.70 | 10.70 | Sol | 68 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.82 | 10.84 | Sağ | 34 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.87 | 10.88 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.22 | 11.24 | Sağ | 61 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.30 | 11.31 | Sağ | 16 | altı | yuvarlak kare 2. köşe | 11.31 sn dönüş başladı (okuma 16), 70° / 306 ms |
| 11.33 | 11.34 | Sağ | 15 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.36 | 11.37 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.54 | 11.55 | Sağ | 28 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.57 | 11.57 | Sağ | 42 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.98 | 11.98 | Sağ | 30 | altı | yuvarlak kare 3. köşe | 11.98 sn dönüş başladı (okuma 30), 74° / 339 ms |
| 12.02 | 12.02 | Sağ | 47 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 12.24 | 12.25 | Sağ | 38 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.27 | 12.28 | Sağ | 28 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.71 | 12.71 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.73 | 12.73 | Sol | 22 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.74 | 12.74 | Sağ | 55 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.16 | 13.17 | Sağ | 12 | altı | sol kenar köşesi | 13.17 sn dönüş başladı (okuma 12), 91° / 423 ms, keskin köşe |
| 13.19 | 13.19 | Sağ | 42 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.52 | 13.52 | Sağ | 44 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.55 | 13.55 | Sağ | 27 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.89 | 13.91 | Sağ | 65 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.96 | 13.96 | Sağ | 38 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.99 | 14.09 | Sağ | 8 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 63 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.09 | 14.09 | Sol | 69 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.13 | 14.15 | Sağ | 11 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.19 | 14.20 | Sağ | 30 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.27 | 14.28 | Sağ | 66 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.30 | 14.30 | Sağ | 72 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.33 | 14.35 | Sağ | 59 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.39 | 14.39 | Sağ | 74 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.61 | 14.64 | Sol | 61 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.69 | 14.69 | Sol | 30 | altı | zikzak 1. köşe | 14.69 sn dönüş başladı (okuma 30), 99° / 434 ms, keskin köşe |
| 14.71 | 14.71 | Sol | 26 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 15.05 | 15.06 | Sol | 8 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.08 | 15.08 | Sol | 34 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.44 | 15.44 | Sağ | 16 | altı | zikzak 2. köşe | 15.44 sn dönüş başladı (okuma 16), 97° / 452 ms, keskin köşe |
| 15.46 | 15.46 | Sağ | 49 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.59 | 15.61 | Sol | 58 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.81 | 15.82 | Sağ | 22 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.84 | 15.84 | Sağ | 25 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.19 | 16.22 | Sol | 60 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.27 | 16.27 | Sol | 40 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.29 | 16.30 | Sol | 14 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.60 | 16.60 | Sol | 29 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.62 | 16.63 | Sol | 12 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 17.10 | 17.11 | Sağ | 33 | altı | zikzak çıkışı | 17.11 sn dönüş başladı (okuma 33), 130° / 523 ms, keskin köşe |
| 17.14 | 17.16 | Sağ | 16 | altı | zikzak çıkışı | Yeni dönüş yok |
| 17.56 | 17.57 | Sağ | 28 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.60 | 17.60 | Sağ | 44 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.40 | 18.41 | Sağ | 71 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.44 | 18.44 | Sağ | 28 | altı | üst kenar sonu köşesi | 18.44 sn dönüş başladı (okuma 28), 91° / 435 ms, keskin köşe |
| 18.46 | 18.47 | Sağ | 17 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.80 | 18.81 | Sağ | 25 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.83 | 18.84 | Sağ | 19 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 19.18 | 19.18 | Sol | 9 | altı | iç basamak | 19.18 sn dönüş başladı (okuma 9), 82° / 374 ms, keskin köşe |
| 19.20 | 19.20 | Sol | 50 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 19.49 | 19.50 | Sol | 11 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.52 | 19.53 | Sol | 11 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.95 | 19.95 | Sol | 49 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.98 | 19.99 | Sol | 10 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 20.07 | 20.09 | Sol | 15 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.11 | 20.13 | Sol | 16 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.69 | 20.70 | Sağ | 18 | altı | çapraz sonu | 20.70 sn dönüş başladı (okuma 18), 51° / 251 ms, keskin köşe |
| 20.72 | 20.74 | Sağ | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 20.86 | 20.87 | Sağ | 11 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.90 | 20.91 | Sağ | 28 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 21.17 | 21.19 | Sağ | 58 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.26 | 21.26 | Sağ | 31 | altı | sağ üst yuvarlak köşe | 21.26 sn dönüş başladı (okuma 31), 106° / 430 ms |
| 21.30 | 21.30 | Sağ | 43 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 21.46 | 21.48 | Sağ | 42 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.66 | 21.66 | Sol | 51 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.69 | 21.69 | Sol | 16 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.89 | 21.89 | Sol | 31 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.91 | 21.91 | Sol | 50 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 22.04 | 22.07 | Sağ | 53 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 22.49 | 22.54 | Sağ | 52 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 22.62 | 22.63 | Sağ | 13 | altı | kesikli bölümün alt köşesi | 22.63 sn dönüş başladı (okuma 13), 69° / 313 ms |
| 22.65 | 22.66 | Sağ | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.85 | 22.86 | Sağ | 40 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.89 | 22.90 | Sağ | 11 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 23.72 | 23.76 | Sol | 66 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.78 | 23.79 | Sol | 18 | altı | S viraj 1 | 23.79 sn dönüş başladı (okuma 18), 70° / 310 ms |
| 23.81 | 23.82 | Sol | 18 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 24.02 | 24.03 | Sol | 25 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 24.40 | 24.43 | Sol | 67 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 24.48 | 24.48 | Sol | 16 | altı | S viraj 2 | 24.48 sn dönüş başladı (okuma 16), 42° / 218 ms |
| 24.50 | 24.51 | Sol | 9 | altı | S viraj 2 | Yeni dönüş yok |
| 24.55 | 24.57 | Sağ | 61 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.73 | 24.83 | Sol | 9 | altı | S viraj 2 | 24.74 sn dönüş başladı (okuma 25), 31° / 185 ms |
| 24.86 | 24.88 | Sol | 10 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 24.99 | 25.00 | Sağ | 66 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 25.67 | 25.68 | Sağ | 68 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.70 | 25.73 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.76 | 25.82 | Sağ | 28 | altı | S viraj sonu | Yeni dönüş yok |
| 25.93 | 25.93 | Sağ | 73 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.95 | 25.98 | Sağ | 73 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.96 | 25.99 | Sol | 69 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.00 | 26.01 | Sağ | 32 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.03 | 26.05 | Sağ | 13 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.24 | 26.24 | Sağ | 73 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.49 | 27.55 | Sağ | 50 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.61 | 27.63 | Sağ | 19 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 27.62 sn dönüş başladı (okuma 19), 0° / 4 ms |
| 27.61 | 27.65 | Sol | 11 | altı | sağ alt yuvarlak köşe | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.2, 12 R90S 2.5, 13 X 3.4, 14 R90S 3.8, 15 R90S 4.5, 16 R90S 5.2, 17 X 6.0, 18 L90S 6.3, 19 R90S 7.2, 20 R90C 8.2, 21 R90C 8.9, 22 L90C 9.4, 23 X 10.3, 24 R90C 10.7, 25 R90C 11.3, 26 R90C 12.0, 27 X 12.8, 28 R90S 13.2, 29 R45S 14.0, 30 L90S 14.8, 31 R90S 15.6, 32 L90S 16.4, 33 R45S 17.2, 34 R90S 17.4, 1 R90S 18.6, 2 L90S 19.3, 3 L60S 20.0, 4 R60S 20.7, 5 R90C 21.3, 6 GAP 21.7, 7 R90C 22.6, 8 L90C 23.8, 9 L90C 24.5, 10 R90C 25.8

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu10/2026-11-27-kuzeyking-r3-cw-kosu10_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu10/2026-11-27-kuzeyking-r3-cw-kosu10_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu10/2026-11-27-kuzeyking-r3-cw-kosu10_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu10/2026-11-27-kuzeyking-r3-cw-kosu10_yon.png
