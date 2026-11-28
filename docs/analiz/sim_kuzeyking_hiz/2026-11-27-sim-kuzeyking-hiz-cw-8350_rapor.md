# Kosu analizi: 2026-11-27-sim-kuzeyking-hiz-cw-8350

Kaynak: YOGUN bellek kaydi (2208 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 21.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 21.37 sn.
Son durum: T. Donus 33 (kose 32, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 7.6 sn. Ani teker komut degisimi 149 (6.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 2.6 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 17 X, 4.6 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 8.2 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 27 X, 10.3 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  800 |  5.1 /  1.7 |  0.0 | 1 | 100% | 0
12 R90S  -> 13 X     |  388 |  696 |  5.6 /  1.9 |  8.7 | 3 |  89% | 1
13 X     -> 14 R90S  |  288 |  832 |  0.8 /  0.2 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  686 |  7.8 /  2.3 | 13.2 | 0 |  91% | 0
18 L90S  -> 19 R90S  |  340 |  785 |  2.2 /  0.6 |  0.0 | 1 |  90% | 1
19 R90S  -> 20 R90C  |  540 |  749 |  9.7 /  3.5 |  2.7 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  806 |  7.9 /  2.4 |  3.3 | 2 |  92% | 1
23 X     -> 24 R90C  |  280 |  827 |  1.5 /  0.4 |  0.0 | 0 |  94% | 1
27 X     -> 28 R90S  |  344 |  740 |  6.4 /  2.1 | 13.5 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  794 |  2.8 /  0.8 |  0.0 | 0 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  685 |  3.4 /  1.2 | 11.2 | 1 | 100% | 0
31 R90S  -> 32 L90S  |  316 |  764 |  1.2 /  0.3 |  0.0 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  730 |  2.3 /  0.8 |  0.0 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  834 |  7.6 /  2.5 |  2.9 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  700 |  1.8 /  0.6 |  0.0 | 0 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  814 |  7.8 /  2.4 |  4.4 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  807 |  1.8 /  0.6 |  0.0 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  804 |  3.9 /  1.0 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  844 |  5.5 /  1.7 |  1.3 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.86 | SAG |  -64 |  298 | 11 R90C (+4) | kose | 90/90/67/10
  1.78 | SAG |  -66 |  306 | 12 R90S (-38) | kose | 90/79/90/10
  2.41 | SAG |   +0 |   14 | 12 R90S (+259) | kose | 90/90/36/14
  2.85 | SAG |  -69 |  322 | 14 R90S (-43) | kose | 90/79/90/10
  3.34 | SAG |  -59 |  284 | 15 R90S (-33) | kose | 90/0/90/10
  3.85 | SAG |  -74 |  342 | 15 R90S (+149) | kose | 90/90/90/10
  4.34 | SAG |   -1 |   10 | 16 R90S (+126) | kose | 90/90/86/10
  4.71 | SOL |  +52 |  258 | 18 L90S (-28) | kose | 10/54/0/90
  5.33 | SAG |  -60 |  290 | 19 R90S (-135) | kose | 90/36/79/21
  6.32 | SAG |  -66 |  316 | 20 R90C (-24) | kose | 90/90/59/7
  6.70 | SAG |  -56 |  236 | 21 R90C (-80) | kose | 90/90/40/10
  7.30 | SOL |  +49 |  246 | 22 L90C (-93) | kose | 7/26/90/90
  8.06 | SAG |   +0 |    6 | - | duzeltme | 32/90/82/9
  8.53 | SAG |  -64 |  300 | 24 R90C (-76) | kose | 90/90/64/15
  9.02 | SAG |  -52 |  238 | 25 R90C (-65) | kose | 90/90/7/19
  9.58 | SAG |  -50 |  222 | 26 R90C (-114) | kose | 90/90/37/19
 10.05 | SAG |   -3 |   24 | 26 R90C (+167) | kose | 90/90/0/19
 10.65 | SAG |  -59 |  276 | 28 R90S (-32) | kose | 90/36/79/10
 11.11 | SAG |  -22 |  128 | 29 R45S (-104) | kose | 90/90/64/15
 11.62 | SOL |  +64 |  298 | 30 L90S (-40) | kose | 14/86/78/90
 12.26 | SAG |  -54 |  270 | 31 R90S (-31) | kose | 90/0/51/8
 12.86 | SOL |  +59 |  280 | 32 L90S (-38) | kose | 16/79/53/90
 13.56 | SAG |  -23 |  144 | 33 R45S (-33) | kose | 90/90/90/19
 13.80 | SAG |  -57 |  262 | 33 R45S (+75) | kose | 90/90/90/9
 14.76 | SAG |  -70 |  322 | 1 R90S (-37) | kose | 90/88/90/13
 15.37 | SOL |  +56 |  256 | 2 L90S (-19) | kose | 10/88/90/90
 15.84 | SOL |  +31 |  164 | 3 L60S (-130) | kose | 18/0/90/90
 16.52 | SAG |  -31 |  168 | 4 R60S (-52) | kose | 90/90/0/20
 17.00 | SAG |  -54 |  246 | 5 R90C (-52) | kose | 90/90/39/14
 18.10 | SAG |  -65 |  314 | 7 R90C (-32) | kose | 90/90/77/17
 18.99 | SOL |  +52 |  242 | 8 L90C (-4) | kose | 13/42/90/90
 19.42 | SOL |  +56 |  248 | 9 L90C (-80) | kose | 14/9/90/90
 20.32 | SAG |  -60 |  280 | 10 R90C (-10) | kose | 90/90/47/21

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.86 | Sağ | 10 | 67 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.78 | Sağ | 10 | 90 | Yay | sağ kare girişi |
| 3 | 2.41 | Sağ | 14 | 36 | Keskin | sağ kare girişi |
| 4 | 2.85 | Sağ | 10 | 90 | Yay | sağ kare 1. köşe |
| 5 | 3.34 | Sağ | 10 | 90 | Yay | sağ kare 2. köşe |
| 6 | 3.85 | Sağ | 10 | 90 | Yay | sağ kare 2. köşe |
| 7 | 4.34 | Sağ | 10 | 86 | Yay | sağ kare 3. köşe |
| 8 | 4.71 | Sol | 10 | 54 | Yay | kare çıkışı |
| 9 | 5.33 | Sağ | 21 | 79 | Yay | alt basamak |
| 10 | 6.32 | Sağ | 7 | 59 | Yay | sol alt yuvarlak köşe |
| 11 | 6.70 | Sağ | 10 | 40 | Keskin | sol alt yuvarlak köşe 2 |
| 12 | 7.30 | Sol | 7 | 26 | Keskin | yuvarlak kare girişi |
| 13 | 8.06 | Sağ | 9 | 82 | Yay | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası |
| 14 | 8.53 | Sağ | 15 | 64 | Yay | yuvarlak kare 1. köşe |
| 15 | 9.02 | Sağ | 19 | 7 | Keskin | yuvarlak kare 2. köşe |
| 16 | 9.58 | Sağ | 19 | 37 | Keskin | yuvarlak kare 3. köşe |
| 17 | 10.05 | Sağ | 19 | 0 | Keskin | yuvarlak kare 3. köşe |
| 18 | 10.65 | Sağ | 10 | 79 | Yay | sol kenar köşesi |
| 19 | 11.11 | Sağ | 15 | 64 | Yay | zikzak girişi |
| 20 | 11.62 | Sol | 14 | 86 | Yay | zikzak 1. köşe |
| 21 | 12.26 | Sağ | 8 | 51 | Yay | zikzak 2. köşe |
| 22 | 12.86 | Sol | 16 | 79 | Yay | zikzak 3. köşe |
| 23 | 13.56 | Sağ | 19 | 90 | Yay | zikzak çıkışı |
| 24 | 13.80 | Sağ | 9 | 90 | Yay | zikzak çıkışı |
| 25 | 14.76 | Sağ | 13 | 90 | Yay | üst kenar sonu köşesi |
| 26 | 15.37 | Sol | 10 | 88 | Yay | iç basamak |
| 27 | 15.84 | Sol | 18 | 0 | Keskin | çapraz başlangıcı |
| 28 | 16.52 | Sağ | 20 | 0 | Keskin | çapraz sonu |
| 29 | 17.00 | Sağ | 14 | 39 | Keskin | sağ üst yuvarlak köşe |
| 30 | 18.10 | Sağ | 17 | 77 | Yay | kesikli bölümün alt köşesi |
| 31 | 18.99 | Sol | 13 | 42 | Keskin | S viraj 1 |
| 32 | 19.42 | Sol | 14 | 9 | Keskin | S viraj 2 |
| 33 | 20.32 | Sağ | 21 | 47 | Keskin | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.86 | 0.86 | Sağ | 10 | altı | sağ alt yuvarlak köşe | 0.86 sn dönüş başladı (okuma 10), 64° / 298 ms |
| 0.90 | 0.92 | Sağ | 31 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.04 | 1.06 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.12 | 1.12 | Sağ | 36 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.78 | 1.78 | Sağ | 10 | altı | sağ kare girişi | 1.78 sn dönüş başladı (okuma 10), 66° / 306 ms, keskin köşe |
| 1.80 | 1.80 | Sağ | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.00 | 2.00 | Sağ | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.05 | 2.05 | Sağ | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.41 | 2.41 | Sağ | 14 | altı | sağ kare girişi | 2.41 sn dönüş başladı (okuma 14), 0° / 14 ms, keskin köşe |
| 2.42 | 2.42 | Sol | 42 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.43 | 2.43 | Sağ | 10 | altı | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Kavşak |
| 2.45 | 2.45 | Sol | 54 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.85 | 2.85 | Sağ | 10 | altı | sağ kare 1. köşe | 2.85 sn dönüş başladı (okuma 10), 69° / 322 ms, keskin köşe |
| 2.87 | 2.87 | Sağ | 10 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 3.08 | 3.09 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.13 | 3.13 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.34 | 3.34 | Sağ | 10 | altı | sağ kare 2. köşe | 3.34 sn dönüş başladı (okuma 10), 59° / 284 ms, keskin köşe |
| 3.37 | 3.37 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 3.53 | 3.54 | Sağ | 28 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.59 | 3.59 | Sağ | 28 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.85 | 3.85 | Sağ | 10 | altı | sağ kare 2. köşe | 3.85 sn dönüş başladı (okuma 10), 74° / 342 ms, keskin köşe |
| 3.88 | 3.88 | Sağ | 53 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.09 | 4.09 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.14 | 4.14 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.33 | 4.34 | Sağ | 10 | altı | sağ kare 3. köşe | 4.34 sn dönüş başladı (okuma 10), 1° / 10 ms, keskin köşe |
| 4.37 | 4.37 | Sağ | 53 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.37 | 4.37 | Sol | 36 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.70 | 4.71 | Sol | 10 | altı | kare çıkışı | 4.71 sn dönüş başladı (okuma 10), 52° / 258 ms, keskin köşe |
| 4.74 | 4.74 | Sol | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 4.88 | 4.89 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.94 | 4.94 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.33 | 5.33 | Sağ | 21 | altı | alt basamak | 5.33 sn dönüş başladı (okuma 21), 60° / 290 ms, keskin köşe |
| 5.36 | 5.36 | Sağ | 58 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 5.53 | 5.54 | Sağ | 18 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.58 | 5.59 | Sağ | 10 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.31 | 6.31 | Sağ | 71 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 6.36 | 6.38 | Sağ | 27 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 6.52 | 6.53 | Sağ | 25 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.59 | 6.60 | Sağ | 20 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.68 | 6.70 | Sağ | 10 | altı | sol alt yuvarlak köşe 2 | 6.70 sn dönüş başladı (okuma 10), 56° / 236 ms |
| 6.92 | 6.93 | Sağ | 26 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.30 | 7.30 | Sol | 23 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 7.33 | 7.34 | Sol | 25 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 7.45 | 7.46 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.52 | 7.52 | Sol | 45 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.06 | 8.06 | Sağ | 9 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | 8.06 sn dönüş başladı (okuma 9), 0° / 6 ms |
| 8.06 | 8.06 | Sol | 32 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.09 | 8.09 | Sol | 61 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.52 | 8.53 | Sağ | 15 | altı | yuvarlak kare 1. köşe | 8.53 sn dönüş başladı (okuma 15), 64° / 300 ms |
| 8.57 | 8.61 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.71 | 8.73 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.79 | 8.79 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.02 | 9.02 | Sağ | 19 | altı | yuvarlak kare 2. köşe | 9.02 sn dönüş başladı (okuma 19), 52° / 238 ms |
| 9.08 | 9.17 | Sağ | 9 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.24 | 9.24 | Sağ | 36 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.57 | 9.58 | Sağ | 19 | altı | yuvarlak kare 3. köşe | 9.58 sn dönüş başladı (okuma 19), 50° / 222 ms |
| 9.66 | 9.70 | Sağ | 9 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.78 | 9.79 | Sağ | 10 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.05 | 10.05 | Sağ | 19 | altı | yuvarlak kare 3. köşe | 10.05 sn dönüş başladı (okuma 19), 3° / 24 ms |
| 10.08 | 10.08 | Sol | 44 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 10.09 | 10.09 | Sağ | 42 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 10.11 | 10.11 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 10.65 | 10.65 | Sağ | 10 | altı | sol kenar köşesi | 10.65 sn dönüş başladı (okuma 10), 59° / 276 ms, keskin köşe |
| 10.68 | 10.68 | Sağ | 53 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 10.84 | 10.84 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.89 | 10.89 | Sağ | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.11 | 11.11 | Sağ | 15 | altı | zikzak girişi | 11.11 sn dönüş başladı (okuma 15), 22° / 128 ms, keskin köşe |
| 11.19 | 11.20 | Sağ | 27 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.62 | 11.62 | Sol | 14 | altı | zikzak 1. köşe | 11.62 sn dönüş başladı (okuma 14), 64° / 298 ms, keskin köşe |
| 11.65 | 11.65 | Sol | 71 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.83 | 11.84 | Sol | 15 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.88 | 11.89 | Sol | 12 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.26 | 12.26 | Sağ | 8 | altı | zikzak 2. köşe | 12.26 sn dönüş başladı (okuma 8), 54° / 270 ms, keskin köşe |
| 12.29 | 12.29 | Sağ | 51 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.44 | 12.45 | Sağ | 22 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.50 | 12.50 | Sağ | 46 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.86 | 12.86 | Sol | 16 | altı | zikzak 3. köşe | 12.86 sn dönüş başladı (okuma 16), 59° / 280 ms, keskin köşe |
| 12.89 | 12.89 | Sol | 51 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 13.05 | 13.06 | Sol | 15 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.10 | 13.11 | Sol | 9 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.56 | 13.56 | Sağ | 19 | altı | zikzak çıkışı | 13.56 sn dönüş başladı (okuma 19), 23° / 144 ms, keskin köşe |
| 13.65 | 13.66 | Sağ | 14 | altı | zikzak 3. köşe ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 13.80 | 13.80 | Sağ | 9 | altı | zikzak çıkışı | 13.80 sn dönüş başladı (okuma 9), 57° / 262 ms, keskin köşe |
| 13.84 | 13.86 | Sağ | 10 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.96 | 13.98 | Sağ | 10 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.03 | 14.04 | Sağ | 9 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.76 | 14.76 | Sağ | 13 | altı | üst kenar sonu köşesi | 14.76 sn dönüş başladı (okuma 13), 70° / 322 ms, keskin köşe |
| 14.78 | 14.78 | Sağ | 12 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 14.99 | 14.99 | Sağ | 44 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.04 | 15.04 | Sağ | 45 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.37 | 15.37 | Sol | 10 | altı | iç basamak | 15.37 sn dönüş başladı (okuma 10), 56° / 256 ms, keskin köşe |
| 15.40 | 15.41 | Sol | 25 | altı | iç basamak | Yeni dönüş yok |
| 15.53 | 15.54 | Sol | 25 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.59 | 15.60 | Sol | 10 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.84 | 15.84 | Sol | 18 | altı | çapraz başlangıcı | 15.84 sn dönüş başladı (okuma 18), 31° / 164 ms, keskin köşe |
| 15.89 | 15.91 | Sol | 11 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 15.97 | 15.98 | Sol | 12 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 16.52 | 16.52 | Sağ | 20 | altı | çapraz sonu | 16.52 sn dönüş başladı (okuma 20), 31° / 168 ms, keskin köşe |
| 16.56 | 16.59 | Sağ | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 16.65 | 16.65 | Sağ | 29 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 17.00 | 17.00 | Sağ | 14 | altı | sağ üst yuvarlak köşe | 17.00 sn dönüş başladı (okuma 14), 54° / 246 ms |
| 17.04 | 17.15 | Sağ | 11 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 17.22 | 17.23 | Sağ | 19 | altı | kesikli bölüm | Yeni dönüş yok |
| 18.10 | 18.10 | Sağ | 17 | altı | kesikli bölümün alt köşesi | 18.10 sn dönüş başladı (okuma 17), 65° / 314 ms |
| 18.15 | 18.22 | Sağ | 23 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 18.27 | 18.31 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 18.37 | 18.38 | Sağ | 25 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 18.98 | 18.99 | Sol | 13 | altı | S viraj 1 | 18.99 sn dönüş başladı (okuma 13), 52° / 242 ms |
| 19.03 | 19.05 | Sol | 30 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.12 | 19.14 | Sol | 28 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.20 | 19.21 | Sol | 9 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.42 | 19.42 | Sol | 14 | altı | S viraj 2 | 19.42 sn dönüş başladı (okuma 14), 56° / 248 ms |
| 19.49 | 19.57 | Sol | 10 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 19.65 | 19.66 | Sol | 36 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 20.31 | 20.32 | Sağ | 21 | altı | S viraj sonu | 20.32 sn dönüş başladı (okuma 21), 60° / 280 ms |
| 20.37 | 20.40 | Sağ | 20 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.46 | 20.50 | Sağ | 9 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.56 | 20.56 | Sağ | 28 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.9, 12 R90S 1.9, 13 X 2.6, 14 R90S 2.9, 15 R90S 3.4, 16 R90S 4.0, 17 X 4.6, 18 L90S 4.8, 19 R90S 5.4, 20 R90C 6.3, 21 R90C 6.8, 22 L90C 7.3, 23 X 8.3, 24 R90C 8.6, 25 R90C 9.1, 26 R90C 9.6, 27 X 10.4, 28 R90S 10.7, 29 R45S 11.2, 30 L90S 11.7, 31 R90S 12.3, 32 L90S 12.9, 33 R45S 13.6, 34 R90S 13.9, 1 R90S 14.8, 2 L90S 15.4, 3 L60S 15.9, 4 R60S 16.6, 5 R90C 17.1, 6 GAP 17.6, 7 R90C 18.2, 8 L90C 19.0, 9 L90C 19.5, 10 R90C 20.3

Gorseller:
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8350_kart.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8350_donusler.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8350_genel.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8350_yon.png
