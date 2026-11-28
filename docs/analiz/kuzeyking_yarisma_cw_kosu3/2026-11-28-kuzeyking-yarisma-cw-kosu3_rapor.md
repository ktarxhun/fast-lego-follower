# Kosu analizi: 2026-11-28-kuzeyking-yarisma-cw-kosu3

Kaynak: YOGUN bellek kaydi (2462 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 26.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 86, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 25.15 sn.
Son durum: DUR. Donus 34 (kose 30, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.0 sn. Ani teker komut degisimi 134 (5.0/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 3.0 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 17 X, 5.5 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 9.6 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 27 X, 11.8 sn: K algisi VAR, donus -, yon degisimi -2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  692 | 17.8 /  6.1 |  3.5 | 1 |  85% | 1
12 R90S  -> 13 X     |  388 |  772 |  4.7 /  1.5 |  3.8 | 1 |  91% | 1
13 X     -> 14 R90S  |  288 |  710 |  4.3 /  1.6 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  734 |  1.1 /  0.3 |  0.0 | 1 |  86% | 1
18 L90S  -> 19 R90S  |  340 |  726 | 12.3 /  4.2 |  5.0 | 2 |  96% | 1
19 R90S  -> 20 R90C  |  540 |  785 |  7.0 /  2.0 |  2.7 | 1 |  98% | 1
22 L90C  -> 23 X     |  452 |  740 |  9.3 /  3.2 |  6.2 | 1 |  95% | 0
23 X     -> 24 R90C  |  280 |  759 |  1.4 /  0.5 |  0.0 | 0 |  85% | 1
27 X     -> 28 R90S  |  344 |  817 |  0.8 /  0.2 |  0.0 | 2 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  768 |  3.2 /  0.9 |  5.0 | 4 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  645 |  8.8 /  1.7 |  6.0 | 2 |  60% | 1
31 R90S  -> 32 L90S  |  316 |  723 |  6.3 /  2.1 |  0.0 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  756 |  4.1 /  1.1 |  0.0 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  795 |  3.7 /  1.2 |  0.0 | 0 |  98% | 1
 1 R90S  ->  2 L90S  |  316 |  715 |  2.8 /  0.9 |  0.0 | 0 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  729 |  6.4 /  2.4 |  3.8 | 2 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  806 |  1.2 /  0.4 |  0.0 | 0 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  789 |  3.5 /  0.8 |  3.3 | 2 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  794 |  6.9 /  1.5 |  2.6 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.95 | SAG |  -55 |  231 | 11 R90C (+1) | kose | 93/92/85/19
  1.57 | SAG |  -24 |  159 | 11 R90C (+144) | kose | 91/94/96/28
  2.17 | SAG |  -80 |  341 | - | duzeltme | 88/76/73/24
  2.92 | SAG |   -0 |    5 | 13 X (-130) | kavsakta | 77/67/84/19
  3.40 | SAG |  -92 |  400 | 14 R90S (-57) | kose | 88/85/41/0
  4.10 | SAG |  -85 |  367 | 15 R90S (-54) | kose | 98/81/63/0
  4.75 | SAG |  -89 |  378 | 16 R90S (-57) | kose | 93/85/54/4
  5.42 | SAG |   +0 |    4 | 17 X (-127) | kavsakta | 38/46/59/11
  5.80 | SOL |  +94 |  423 | 18 L90S (-23) | kose | 0/34/77/86
  6.62 | SAG |  -88 |  389 | 19 R90S (-66) | kose | 91/54/61/10
  7.62 | SAG |  -64 |  267 | 20 R90C (-94) | kose | 93/82/55/2
  8.14 | SAG |  -69 |  274 | 21 R90C (-76) | kose | 95/86/78/20
  8.75 | SOL |  +71 |  317 | 22 L90C (-30) | kose | 30/13/96/86
  9.89 | SAG |  -61 |  251 | 24 R90C (-85) | kose | 89/81/67/12
 10.53 | SAG |  -83 |  343 | 25 R90C (-47) | kose | 90/77/74/19
 11.22 | SAG |  -71 |  289 | 26 R90C (-17) | kose | 91/94/92/3
 12.31 | SAG |  -92 |  401 | 28 R90S (-51) | kose | 88/78/64/0
 13.08 | SAG |  -46 |  233 | 29 R45S (-24) | kose | 96/92/82/13
 13.74 | SOL | +101 |  428 | 30 L90S (-54) | kose | 20/76/83/82
 14.46 | SAG |  -94 |  415 | 31 R90S (-132) | kose | 95/74/60/2
 15.23 | SOL |  +91 |  395 | 32 L90S (-45) | kose | 21/54/83/77
 16.05 | SAG | -134 |  512 | 33 R45S (-52) | kose | 88/89/60/14
 17.33 | SAG |  -85 |  372 | 1 R90S (-66) | kose | 90/79/57/11
 18.00 | SOL |  +86 |  374 | 2 L90S (-39) | kose | 19/77/88/83
 18.75 | SOL |  +47 |  227 | 3 L60S (+4) | kose | 7/68/79/82
 19.47 | SAG |  -52 |  250 | 4 R60S (-39) | kose | 95/91/48/30
 20.02 | SAG | -103 |  360 | 5 R90C (-24) | kose | 94/89/82/13
 21.09 | SAG |  -32 |  191 | 7 R90C (-128) | kose | 96/84/83/28
 21.46 | SAG |  -48 |  216 | 7 R90C (+68) | kose | 100/96/67/10
 22.49 | SOL |  +73 |  314 | 8 L90C (-2) | kose | 11/29/88/84
 23.14 | SOL |  +70 |  290 | 9 L90C (+3) | kose | 10/25/86/83
 24.24 | SAG |  -61 |  271 | 10 R90C (-19) | kose | 86/76/77/8
 25.94 | SAG |  -62 |  259 | 11 R90C (-25) | kose | 92/78/82/8
 26.82 | SOL |   +1 |   39 | - | duzeltme | 29/28/52/100

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 6 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.95 | Sağ | 19 | 85 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.57 | Sağ | 28 | 96 | Yay | sağ alt yuvarlak köşe |
| 3 | 2.17 | Sağ | 24 | 73 | Yay | sağ alt yuvarlak köşe ile sağ kare girişi arası |
| 4 | 2.92 | Sağ | 19 | 84 | Yay | sağ kare kavşağı (1. geçiş) |
| 5 | 3.40 | Sağ | 0 | 41 | Keskin | sağ kare 1. köşe |
| 6 | 4.10 | Sağ | 0 | 63 | Yay | sağ kare 2. köşe |
| 7 | 4.75 | Sağ | 4 | 54 | Yay | sağ kare 3. köşe |
| 8 | 5.42 | Sağ | 11 | 59 | Yay | sağ kare kavşağı (2. geçiş) |
| 9 | 5.80 | Sol | 0 | 34 | Keskin | kare çıkışı |
| 10 | 6.62 | Sağ | 10 | 61 | Yay | alt basamak |
| 11 | 7.62 | Sağ | 2 | 55 | Yay | sol alt yuvarlak köşe |
| 12 | 8.14 | Sağ | 20 | 78 | Yay | sol alt yuvarlak köşe 2 |
| 13 | 8.75 | Sol | 30 | 13 | Keskin | yuvarlak kare girişi |
| 14 | 9.89 | Sağ | 12 | 67 | Yay | yuvarlak kare 1. köşe |
| 15 | 10.53 | Sağ | 19 | 74 | Yay | yuvarlak kare 2. köşe |
| 16 | 11.22 | Sağ | 3 | 92 | Yay | yuvarlak kare 3. köşe |
| 17 | 12.31 | Sağ | 0 | 64 | Yay | sol kenar köşesi |
| 18 | 13.08 | Sağ | 13 | 82 | Yay | zikzak girişi |
| 19 | 13.74 | Sol | 20 | 76 | Yay | zikzak 1. köşe |
| 20 | 14.46 | Sağ | 2 | 60 | Yay | zikzak 2. köşe |
| 21 | 15.23 | Sol | 21 | 54 | Yay | zikzak 3. köşe |
| 22 | 16.05 | Sağ | 14 | 60 | Yay | zikzak çıkışı |
| 23 | 17.33 | Sağ | 11 | 57 | Yay | üst kenar sonu köşesi |
| 24 | 18.00 | Sol | 19 | 77 | Yay | iç basamak |
| 25 | 18.75 | Sol | 7 | 68 | Yay | çapraz başlangıcı |
| 26 | 19.47 | Sağ | 30 | 48 | Keskin | çapraz sonu |
| 27 | 20.02 | Sağ | 13 | 82 | Yay | sağ üst yuvarlak köşe |
| 28 | 21.09 | Sağ | 28 | 83 | Yay | kesikli bölümün alt köşesi |
| 29 | 21.46 | Sağ | 10 | 67 | Yay | kesikli bölümün alt köşesi |
| 30 | 22.49 | Sol | 11 | 29 | Keskin | S viraj 1 |
| 31 | 23.14 | Sol | 10 | 25 | Keskin | S viraj 2 |
| 32 | 24.24 | Sağ | 8 | 77 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 53 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.14 | Sol | 53 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.88 | 0.91 | Sağ | 51 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.93 | 0.95 | Sağ | 19 | altı | sağ alt yuvarlak köşe | 0.95 sn dönüş başladı (okuma 19), 55° / 231 ms |
| 0.98 | 0.99 | Sağ | 20 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.10 | 1.12 | Sağ | 17 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.14 | 1.15 | Sağ | 25 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.31 | 1.31 | Sağ | 73 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.52 | 1.59 | Sağ | 10 | altı | sağ alt yuvarlak köşe | 1.57 sn dönüş başladı (okuma 28), 24° / 159 ms |
| 1.64 | 1.66 | Sağ | 11 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.83 | 1.89 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.84 | 1.88 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 2.12 | 2.13 | Sağ | 68 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare girişi arası | Yeni dönüş yok |
| 2.16 | 2.17 | Sağ | 24 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | 2.17 sn dönüş başladı (okuma 24), 80° / 341 ms |
| 2.19 | 2.20 | Sağ | 25 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | Yeni dönüş yok |
| 2.44 | 2.45 | Sağ | 11 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.47 | 2.47 | Sağ | 27 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.86 | 2.88 | Sağ | 52 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.91 | 2.93 | Sağ | 19 | altı | sağ kare kavşağı (1. geçiş) | 2.92 sn dönüş başladı (okuma 19), 0° / 5 ms |
| 2.93 | 2.93 | Sol | 17 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.95 | 2.95 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.41 | 3.42 | Sağ | 17 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 3.73 | 3.73 | Sağ | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.76 | 3.76 | Sağ | 42 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.94 | 3.95 | Sağ | 69 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 4.09 | 4.09 | Sağ | 32 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.11 | 4.12 | Sağ | 20 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.39 | 4.39 | Sağ | 43 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.42 | 4.42 | Sağ | 35 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.54 | 4.54 | Sağ | 73 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 4.59 | 4.61 | Sağ | 69 | üstü veya eşit | sağ kare 2. köşe sonrası | Yeni dönüş yok |
| 4.74 | 4.74 | Sağ | 54 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.76 | 4.77 | Sağ | 9 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 5.05 | 5.05 | Sağ | 48 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.08 | 5.08 | Sağ | 44 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.34 | 5.36 | Sol | 68 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.41 | 5.42 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.41 | 5.42 | Sağ | 11 | altı | sağ kare kavşağı (2. geçiş) | 5.42 sn dönüş başladı (okuma 11), 0° / 4 ms |
| 5.43 | 5.43 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 5.81 | 5.81 | Sol | 27 | altı | kare çıkışı | Yeni dönüş yok |
| 6.16 | 6.16 | Sol | 26 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.18 | 6.18 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.62 | 6.62 | Sağ | 10 | altı | alt basamak | 6.62 sn dönüş başladı (okuma 10), 88° / 389 ms, keskin köşe |
| 6.64 | 6.64 | Sağ | 42 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 6.98 | 6.98 | Sağ | 49 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.62 | 7.62 | Sağ | 37 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.65 | 7.66 | Sağ | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.80 | 7.82 | Sağ | 14 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.84 | 7.85 | Sağ | 16 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.03 | 8.03 | Sağ | 72 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.14 | 8.14 | Sağ | 20 | altı | sol alt yuvarlak köşe 2 | 8.14 sn dönüş başladı (okuma 20), 69° / 274 ms |
| 8.18 | 8.19 | Sağ | 32 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.34 | 8.35 | Sağ | 37 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.38 | 8.40 | Sağ | 28 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.54 | 8.55 | Sağ | 71 | üstü veya eşit | sol alt yuvarlak köşe ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 8.75 | 8.75 | Sol | 30 | altı | yuvarlak kare girişi | 8.75 sn dönüş başladı (okuma 30), 71° / 317 ms |
| 8.77 | 8.78 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.00 | 9.02 | Sol | 8 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.38 | 9.38 | Sol | 22 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.39 | 9.40 | Sağ | 9 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.40 | 9.40 | Sol | 34 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.83 | 9.85 | Sağ | 53 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 9.89 | 9.89 | Sağ | 12 | altı | yuvarlak kare 1. köşe | 9.89 sn dönüş başladı (okuma 12), 61° / 251 ms |
| 9.92 | 9.93 | Sağ | 19 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 9.97 | 9.98 | Sol | 66 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.07 | 10.08 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.11 | 10.12 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.52 | 10.53 | Sağ | 19 | altı | yuvarlak kare 2. köşe | 10.53 sn dönüş başladı (okuma 19), 83° / 343 ms |
| 10.54 | 10.55 | Sağ | 11 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.65 | 10.66 | Sol | 60 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.79 | 10.80 | Sağ | 17 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.82 | 10.83 | Sağ | 24 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.21 | 11.21 | Sağ | 37 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 11.26 | 11.26 | Sağ | 48 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 11.43 | 11.44 | Sağ | 37 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.47 | 11.47 | Sağ | 31 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.87 | 11.88 | Sağ | 9 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 11.88 | 11.88 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 11.90 | 11.90 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.90 | 11.90 | Sol | 54 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.29 | 12.29 | Sağ | 39 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.32 | 12.33 | Sağ | 16 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.64 | 12.64 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.67 | 12.68 | Sağ | 20 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.78 | 12.78 | Sağ | 72 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.80 | 12.80 | Sağ | 72 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.99 | 13.01 | Sağ | 61 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.07 | 13.08 | Sağ | 13 | altı | zikzak girişi | 13.08 sn dönüş başladı (okuma 13), 46° / 233 ms, keskin köşe |
| 13.11 | 13.19 | Sağ | 32 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.12 | 13.13 | Sol | 63 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.19 | 13.19 | Sol | 68 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.22 | 13.23 | Sağ | 39 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.26 | 13.28 | Sağ | 10 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.32 | 13.33 | Sağ | 65 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.42 | 13.44 | Sağ | 58 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.66 | 13.70 | Sol | 59 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.74 | 13.74 | Sol | 20 | altı | zikzak 1. köşe | 13.74 sn dönüş başladı (okuma 20), 101° / 428 ms, keskin köşe |
| 13.76 | 13.76 | Sol | 39 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.10 | 14.10 | Sol | 30 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.12 | 14.13 | Sol | 16 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.45 | 14.45 | Sağ | 52 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.47 | 14.48 | Sağ | 14 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.58 | 14.60 | Sol | 59 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.79 | 14.80 | Sağ | 8 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.82 | 14.82 | Sağ | 41 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.16 | 15.19 | Sol | 62 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.23 | 15.23 | Sol | 21 | altı | zikzak 3. köşe | 15.23 sn dönüş başladı (okuma 21), 91° / 395 ms, keskin köşe |
| 15.26 | 15.26 | Sol | 38 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.58 | 15.58 | Sol | 21 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.96 | 15.96 | Sol | 74 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 15.99 | 16.00 | Sağ | 68 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 16.05 | 16.05 | Sağ | 14 | altı | zikzak çıkışı | 16.05 sn dönüş başladı (okuma 14), 134° / 512 ms, keskin köşe |
| 16.07 | 16.09 | Sağ | 12 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.50 | 16.50 | Sağ | 36 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.28 | 17.30 | Sağ | 64 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.32 | 17.33 | Sağ | 11 | altı | üst kenar sonu köşesi | 17.33 sn dönüş başladı (okuma 11), 85° / 372 ms, keskin köşe |
| 17.35 | 17.35 | Sağ | 35 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.63 | 17.63 | Sağ | 42 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.66 | 17.66 | Sağ | 51 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.00 | 18.00 | Sol | 19 | altı | iç basamak | 18.00 sn dönüş başladı (okuma 19), 86° / 374 ms, keskin köşe |
| 18.02 | 18.02 | Sol | 51 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 18.30 | 18.31 | Sol | 8 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.38 | 18.41 | Sağ | 72 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 18.72 | 18.73 | Sağ | 72 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 18.75 | 18.75 | Sol | 49 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.77 | 18.78 | Sol | 10 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.88 | 18.89 | Sol | 27 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.93 | 18.94 | Sol | 10 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.47 | 19.47 | Sağ | 30 | altı | çapraz sonu | 19.47 sn dönüş başladı (okuma 30), 52° / 250 ms, keskin köşe |
| 19.65 | 19.65 | Sağ | 22 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.67 | 19.68 | Sağ | 8 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.91 | 19.93 | Sağ | 58 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 19.99 | 20.03 | Sağ | 13 | altı | sağ üst yuvarlak köşe | 20.02 sn dönüş başladı (okuma 13), 103° / 360 ms |
| 20.18 | 20.19 | Sağ | 66 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.36 | 20.36 | Sol | 55 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.38 | 20.38 | Sol | 18 | altı | kesikli bölüm | Yeni dönüş yok |
| 20.66 | 20.67 | Sol | 39 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 20.67 | 20.67 | Sağ | 73 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 20.73 | 20.77 | Sağ | 56 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.06 | 21.10 | Sağ | 13 | altı | kesikli bölümün alt köşesi | 21.09 sn dönüş başladı (okuma 28), 32° / 191 ms |
| 21.21 | 21.23 | Sağ | 19 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 21.39 | 21.46 | Sağ | 10 | altı | kesikli bölümün alt köşesi | 21.46 sn dönüş başladı (okuma 10), 48° / 216 ms |
| 21.41 | 21.44 | Sol | 52 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.48 | 21.50 | Sağ | 9 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.60 | 21.61 | Sağ | 22 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.64 | 21.64 | Sağ | 30 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.42 | 22.45 | Sol | 66 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.48 | 22.49 | Sol | 11 | altı | S viraj 1 | 22.49 sn dönüş başladı (okuma 11), 73° / 314 ms |
| 22.52 | 22.52 | Sol | 30 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 22.74 | 22.74 | Sol | 9 | altı | S viraj 2 | Yeni dönüş yok |
| 22.76 | 22.77 | Sol | 19 | altı | S viraj 2 | Yeni dönüş yok |
| 23.07 | 23.08 | Sol | 66 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.14 | 23.14 | Sol | 10 | altı | S viraj 2 | 23.14 sn dönüş başladı (okuma 10), 70° / 290 ms |
| 23.17 | 23.18 | Sol | 19 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 23.21 | 23.21 | Sağ | 66 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 23.36 | 23.36 | Sol | 40 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 23.39 | 23.39 | Sol | 31 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 24.16 | 24.24 | Sağ | 8 | altı | S viraj sonu | 24.24 sn dönüş başladı (okuma 8), 61° / 271 ms |
| 24.20 | 24.20 | Sol | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 24.26 | 24.34 | Sağ | 22 | altı | S viraj sonu | Yeni dönüş yok |
| 24.36 | 24.45 | Sağ | 12 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.43 | 24.46 | Sol | 66 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.49 | 24.49 | Sağ | 32 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.86 | 25.89 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 25.93 | 25.94 | Sağ | 8 | altı | sağ alt yuvarlak köşe | 25.94 sn dönüş başladı (okuma 8), 62° / 259 ms |
| 25.96 | 25.97 | Sağ | 16 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 26.10 | 26.12 | Sağ | 18 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 26.15 | 26.16 | Sağ | 22 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 26.25 | 26.27 | Sağ | 72 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 26.80 | 26.85 | Sol | 11 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | 26.82 sn dönüş başladı (okuma 29), 1° / 39 ms |
| 26.84 | 26.89 | Sağ | 8 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.9, 12 R90S 2.3, 13 X 3.1, 14 R90S 3.5, 15 R90S 4.2, 16 R90S 4.9, 17 X 5.6, 18 L90S 5.8, 19 R90S 6.7, 20 R90C 7.7, 21 R90C 8.2, 22 L90C 8.8, 23 X 9.7, 24 R90C 9.9, 25 R90C 10.6, 26 R90C 11.3, 27 X 11.9, 28 R90S 12.4, 29 R45S 13.1, 30 L90S 13.9, 31 R90S 14.6, 32 L90S 15.3, 33 R45S 16.2, 34 R90S 16.3, 1 R90S 17.4, 2 L90S 18.1, 3 L60S 18.7, 4 R60S 19.5, 5 R90C 20.0, 6 GAP 20.4, 7 R90C 21.2, 8 L90C 22.5, 9 L90C 23.1, 10 R90C 24.3

Gorseller:
- docs/analiz/kuzeyking_yarisma_cw_kosu3/2026-11-28-kuzeyking-yarisma-cw-kosu3_kart.png
- docs/analiz/kuzeyking_yarisma_cw_kosu3/2026-11-28-kuzeyking-yarisma-cw-kosu3_donusler.png
- docs/analiz/kuzeyking_yarisma_cw_kosu3/2026-11-28-kuzeyking-yarisma-cw-kosu3_genel.png
- docs/analiz/kuzeyking_yarisma_cw_kosu3/2026-11-28-kuzeyking-yarisma-cw-kosu3_yon.png
