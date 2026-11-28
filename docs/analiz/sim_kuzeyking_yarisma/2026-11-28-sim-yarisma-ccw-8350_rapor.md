# Kosu analizi: 2026-11-28-sim-yarisma-ccw-8350

Kaynak: YOGUN bellek kaydi (2250 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 22.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 21.87 sn.
Son durum: T. Donus 33 (kose 32, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 8.2 sn. Ani teker komut degisimi 130 (5.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 11.9 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 14.0 sn: K algisi yok, donus -, yon degisimi -4 -> duz gecti
- eleman 17 X, 17.7 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti
- eleman 13 X, 19.9 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  825 |  5.9 /  1.8 |  3.8 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  808 |  2.9 /  0.8 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  800 |  6.3 /  1.9 |  0.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  718 |  1.5 /  0.5 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  798 |  5.2 /  1.9 |  2.6 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  625 |  7.1 /  2.3 | 13.3 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  756 |  4.3 /  1.3 |  8.3 | 1 |  88% | 1
31 L90S  -> 30 R90S  |  316 |  682 |  2.7 /  0.9 |  0.0 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  765 |  1.0 /  0.3 |  0.0 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  756 |  4.4 /  1.4 |  5.4 | 1 |  88% | 1
24 L90C  -> 23 X     |  280 |  695 |  7.0 /  2.1 | 13.1 | 1 |  91% | 0
23 X     -> 22 R90C  |  452 |  759 |  7.9 /  2.4 |  9.8 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  828 |  4.5 /  0.9 |  3.0 | 0 |  90% | 1
19 L90S  -> 18 R90S  |  340 |  686 |  5.2 /  1.7 | 10.4 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  726 |  6.9 /  2.3 | 13.0 | 1 |  92% | 1
14 L90S  -> 13 X     |  288 |  708 |  2.7 /  0.9 |  6.2 | 2 |  88% | 1
13 X     -> 12 L90S  |  388 |  817 |  4.6 /  1.5 |  6.8 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  735 |  7.3 /  2.4 |  6.3 | 2 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  847 |  3.4 /  1.0 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.31 | SOL |  +61 |  272 | 10 L90C (-8) | kose | 20/46/90/90
  2.18 | SAG |  -59 |  268 | 9 R90C (-26) | kose | 90/90/43/27
  2.62 | SAG |  -64 |  282 | 8 R90C (-93) | kose | 90/90/12/31
  3.53 | SOL |  +55 |  250 | 7 L90C (-13) | kose | 30/50/90/90
  4.60 | SOL |  +58 |  260 | 5 L90C (-21) | kose | 31/55/90/90
  5.17 | SOL |  +33 |  168 | 4 L60S (-116) | kose | 21/0/90/90
  5.86 | SAG |  -35 |  180 | 3 R60S (-36) | kose | 90/90/3/10
  6.26 | SAG |  -78 |  344 | 2 R90S (-117) | kose | 90/90/54/27
  6.90 | SOL |  +67 |  312 | 1 L90S (-37) | kose | 10/79/82/90
  7.90 | SOL |  +88 |  396 | 34 L90S (-39) | kose | 10/86/61/90
  8.47 | SOL |  +23 |  132 | 33 L45S (+28) | kose | 28/90/90/90
  8.92 | SAG |  -59 |  270 | 32 R90S (-20) | kose | 90/71/75/19
  9.51 | SOL |  +70 |  342 | 31 L90S (-137) | kose | 31/88/42/90
 10.15 | SAG |  -65 |  304 | 30 R90S (-23) | kose | 90/49/83/18
 10.83 | SOL |  +23 |  134 | 29 L45S (-21) | kose | 21/90/90/90
 11.13 | SOL |  +73 |  332 | 28 L90S (-95) | kose | 28/90/90/90
 11.74 | SOL |   +0 |   10 | 28 L90S (+220) | kose | 22/90/90/86
 12.14 | SOL |  +59 |  264 | 26 L90C (-28) | kose | 22/54/90/90
 12.71 | SOL |  +59 |  258 | 25 L90C (-86) | kose | 28/27/90/90
 13.18 | SOL |  +63 |  276 | 24 L90C (-118) | kose | 29/19/90/90
 13.78 | SOL |   +1 |   10 | 24 L90C (+226) | kose | 28/67/90/90
 14.54 | SAG |  -52 |  232 | 22 R90C (+0) | kose | 90/90/35/24
 15.10 | SOL |  +52 |  250 | 21 L90C (-18) | kose | 13/66/90/90
 15.49 | SOL |  +72 |  318 | 20 L90C (-99) | kose | 18/19/90/90
 16.47 | SOL |  +77 |  346 | - | duzeltme | 28/79/90/90
 17.15 | SAG |  -66 |  318 | 18 R90S (-30) | kose | 90/10/86/28
 17.53 | SAG |   -3 |   26 | 18 R90S (+78) | kose | 90/90/70/28
 18.04 | SOL |  +76 |  372 | 16 L90S (-88) | kose | 28/90/86/90
 18.61 | SOL |  +71 |  350 | 15 L90S (-84) | kose | 28/90/36/90
 19.15 | SOL |  +73 |  340 | 15 L90S (+164) | kose | 28/90/79/90
 19.69 | SOL |   +0 |   10 | 14 L90S (+165) | kose | 28/90/79/90
 20.24 | SOL |  +73 |  338 | 12 L90S (-39) | kose | 10/90/61/90
 21.21 | SOL |  +59 |  272 | 11 L90C (-12) | kose | 24/27/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.31 | Sol | 20 | 46 | Keskin | S viraj sonu |
| 2 | 2.18 | Sağ | 27 | 43 | Keskin | S viraj 2 |
| 3 | 2.62 | Sağ | 31 | 12 | Keskin | S viraj 1 |
| 4 | 3.53 | Sol | 30 | 50 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.60 | Sol | 31 | 55 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.17 | Sol | 21 | 0 | Keskin | çapraz sonu |
| 7 | 5.86 | Sağ | 10 | 3 | Keskin | çapraz başlangıcı |
| 8 | 6.26 | Sağ | 27 | 54 | Yay | iç basamak |
| 9 | 6.90 | Sol | 10 | 79 | Yay | üst kenar sonu köşesi |
| 10 | 7.90 | Sol | 10 | 86 | Yay | sol üst köşe (bitişten önce) |
| 11 | 8.47 | Sol | 28 | 90 | Yay | zikzak çıkışı |
| 12 | 8.92 | Sağ | 19 | 75 | Yay | zikzak 3. köşe |
| 13 | 9.51 | Sol | 31 | 88 | Yay | zikzak 2. köşe |
| 14 | 10.15 | Sağ | 18 | 83 | Yay | zikzak 1. köşe |
| 15 | 10.83 | Sol | 21 | 90 | Yay | zikzak girişi |
| 16 | 11.13 | Sol | 28 | 90 | Yay | sol kenar köşesi |
| 17 | 11.74 | Sol | 22 | 90 | Yay | sol kenar köşesi |
| 18 | 12.14 | Sol | 22 | 54 | Yay | yuvarlak kare 3. köşe |
| 19 | 12.71 | Sol | 28 | 27 | Keskin | yuvarlak kare 2. köşe |
| 20 | 13.18 | Sol | 29 | 19 | Keskin | yuvarlak kare 1. köşe |
| 21 | 13.78 | Sol | 28 | 67 | Yay | yuvarlak kare 1. köşe |
| 22 | 14.54 | Sağ | 24 | 35 | Keskin | yuvarlak kare girişi |
| 23 | 15.10 | Sol | 13 | 66 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 15.49 | Sol | 18 | 19 | Keskin | sol alt yuvarlak köşe |
| 25 | 16.47 | Sol | 28 | 79 | Yay | sol alt yuvarlak köşe ile alt basamak arası |
| 26 | 17.15 | Sağ | 28 | 86 | Yay | kare çıkışı |
| 27 | 17.53 | Sağ | 28 | 70 | Yay | kare çıkışı |
| 28 | 18.04 | Sol | 28 | 90 | Yay | sağ kare 3. köşe |
| 29 | 18.61 | Sol | 28 | 90 | Yay | sağ kare 2. köşe |
| 30 | 19.15 | Sol | 28 | 90 | Yay | sağ kare 2. köşe |
| 31 | 19.69 | Sol | 28 | 90 | Yay | sağ kare 1. köşe |
| 32 | 20.24 | Sol | 10 | 90 | Yay | sağ kare girişi |
| 33 | 21.21 | Sol | 24 | 27 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.31 | 1.31 | Sol | 20 | altı | S viraj sonu | 1.31 sn dönüş başladı (okuma 20), 61° / 272 ms |
| 1.35 | 1.36 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.48 | 1.49 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.55 | 1.55 | Sol | 28 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.18 | 2.18 | Sağ | 27 | altı | S viraj 2 | 2.18 sn dönüş başladı (okuma 27), 59° / 268 ms |
| 2.22 | 2.25 | Sağ | 23 | altı | S viraj 2 | Yeni dönüş yok |
| 2.34 | 2.36 | Sağ | 10 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.41 | 2.42 | Sağ | 9 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.62 | 2.62 | Sağ | 31 | altı | S viraj 1 | 2.62 sn dönüş başladı (okuma 31), 64° / 282 ms |
| 2.70 | 2.81 | Sağ | 9 | altı | S viraj 1 | Yeni dönüş yok |
| 2.87 | 2.88 | Sağ | 21 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.53 | 3.53 | Sol | 30 | altı | kesikli bölümün alt köşesi | 3.53 sn dönüş başladı (okuma 30), 55° / 250 ms |
| 3.58 | 3.68 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.75 | 3.75 | Sol | 45 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.60 | 4.60 | Sol | 31 | altı | sağ üst yuvarlak köşe | 4.60 sn dönüş başladı (okuma 31), 58° / 260 ms |
| 4.65 | 4.77 | Sol | 9 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.83 | 4.83 | Sol | 32 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.17 | 5.17 | Sol | 21 | altı | çapraz sonu | 5.17 sn dönüş başladı (okuma 21), 33° / 168 ms, keskin köşe |
| 5.30 | 5.31 | Sol | 21 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.85 | 5.86 | Sağ | 10 | altı | çapraz başlangıcı | 5.86 sn dönüş başladı (okuma 10), 35° / 180 ms, keskin köşe |
| 5.90 | 5.94 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.00 | 6.00 | Sağ | 36 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.26 | 6.26 | Sağ | 27 | altı | iç basamak | 6.26 sn dönüş başladı (okuma 27), 78° / 344 ms, keskin köşe |
| 6.29 | 6.29 | Sağ | 37 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 6.52 | 6.52 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.57 | 6.57 | Sağ | 62 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.90 | 6.90 | Sol | 10 | altı | üst kenar sonu köşesi | 6.90 sn dönüş başladı (okuma 10), 67° / 312 ms, keskin köşe |
| 6.93 | 6.93 | Sol | 58 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.13 | 7.13 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.17 | 7.17 | Sol | 10 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.89 | 7.90 | Sol | 10 | altı | sol üst köşe (bitişten önce) | 7.90 sn dönüş başladı (okuma 10), 88° / 396 ms, keskin köşe |
| 7.92 | 7.92 | Sol | 9 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.16 | 8.16 | Sol | 52 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 8.28 | 8.28 | Sol | 32 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.45 | 8.47 | Sol | 28 | altı | zikzak çıkışı | 8.47 sn dönüş başladı (okuma 28), 23° / 132 ms, keskin köşe |
| 8.51 | 8.52 | Sol | 11 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 8.91 | 8.92 | Sağ | 19 | altı | zikzak 3. köşe | 8.92 sn dönüş başladı (okuma 19), 59° / 270 ms, keskin köşe |
| 8.95 | 8.96 | Sağ | 14 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 9.09 | 9.10 | Sağ | 27 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.15 | 9.15 | Sağ | 18 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.51 | 9.51 | Sol | 31 | altı | zikzak 2. köşe | 9.51 sn dönüş başladı (okuma 31), 70° / 342 ms, keskin köşe |
| 9.54 | 9.54 | Sol | 62 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 9.76 | 9.77 | Sol | 31 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.81 | 9.81 | Sol | 18 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.15 | 10.15 | Sağ | 18 | altı | zikzak 1. köşe | 10.15 sn dönüş başladı (okuma 18), 65° / 304 ms, keskin köşe |
| 10.18 | 10.18 | Sağ | 42 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 10.36 | 10.37 | Sağ | 31 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.42 | 10.42 | Sağ | 51 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.82 | 10.83 | Sol | 21 | altı | zikzak girişi | 10.83 sn dönüş başladı (okuma 21), 23° / 134 ms, keskin köşe |
| 10.91 | 10.92 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 11.13 | 11.13 | Sol | 28 | altı | sol kenar köşesi | 11.13 sn dönüş başladı (okuma 28), 73° / 332 ms, keskin köşe |
| 11.16 | 11.16 | Sol | 28 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.37 | 11.38 | Sol | 28 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.42 | 11.43 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.74 | 11.74 | Sol | 22 | altı | sol kenar köşesi | 11.74 sn dönüş başladı (okuma 22), 0° / 10 ms, keskin köşe |
| 11.77 | 11.77 | Sağ | 21 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.14 | 12.14 | Sol | 22 | altı | yuvarlak kare 3. köşe | 12.14 sn dönüş başladı (okuma 22), 59° / 264 ms |
| 12.19 | 12.24 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.28 | 12.31 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.37 | 12.37 | Sol | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.71 | 12.71 | Sol | 28 | altı | yuvarlak kare 2. köşe | 12.71 sn dönüş başladı (okuma 28), 59° / 258 ms |
| 12.77 | 12.87 | Sol | 11 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 12.94 | 12.94 | Sol | 36 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.17 | 13.18 | Sol | 29 | altı | yuvarlak kare 1. köşe | 13.18 sn dönüş başladı (okuma 29), 63° / 276 ms |
| 13.28 | 13.35 | Sol | 11 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.43 | 13.43 | Sol | 31 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 13.78 | 13.78 | Sol | 28 | altı | yuvarlak kare 1. köşe | 13.78 sn dönüş başladı (okuma 28), 1° / 10 ms |
| 13.79 | 13.79 | Sağ | 10 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 13.81 | 13.81 | Sağ | 32 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 13.81 | 13.81 | Sol | 49 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 14.53 | 14.54 | Sağ | 24 | altı | yuvarlak kare girişi | 14.54 sn dönüş başladı (okuma 24), 52° / 232 ms |
| 14.60 | 14.67 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.74 | 14.74 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.10 | 15.10 | Sol | 13 | altı | sol alt yuvarlak köşe 2 | 15.10 sn dönüş başladı (okuma 13), 52° / 250 ms |
| 15.14 | 15.26 | Sol | 9 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 15.32 | 15.32 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 15.48 | 15.49 | Sol | 18 | altı | sol alt yuvarlak köşe | 15.49 sn dönüş başladı (okuma 18), 72° / 318 ms |
| 15.58 | 15.63 | Sol | 10 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 15.68 | 15.72 | Sol | 9 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 15.78 | 15.78 | Sol | 54 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.46 | 16.47 | Sol | 28 | altı | sol alt yuvarlak köşe ile alt basamak arası | 16.47 sn dönüş başladı (okuma 28), 77° / 346 ms |
| 16.73 | 16.74 | Sol | 10 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 16.78 | 16.78 | Sol | 61 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 17.15 | 17.15 | Sağ | 28 | altı | kare çıkışı | 17.15 sn dönüş başladı (okuma 28), 66° / 318 ms, keskin köşe |
| 17.18 | 17.18 | Sağ | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 17.38 | 17.39 | Sağ | 10 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.43 | 17.43 | Sağ | 27 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.52 | 17.53 | Sağ | 28 | altı | kare çıkışı | 17.53 sn dönüş başladı (okuma 28), 3° / 26 ms, keskin köşe |
| 17.55 | 17.55 | Sol | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 17.57 | 17.57 | Sağ | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 17.58 | 17.58 | Sol | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 18.04 | 18.04 | Sol | 28 | altı | sağ kare 3. köşe | 18.04 sn dönüş başladı (okuma 28), 76° / 372 ms, keskin köşe |
| 18.07 | 18.07 | Sol | 61 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 18.33 | 18.33 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.37 | 18.37 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.61 | 18.61 | Sol | 28 | altı | sağ kare 2. köşe | 18.61 sn dönüş başladı (okuma 28), 71° / 350 ms, keskin köşe |
| 18.64 | 18.64 | Sol | 28 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 18.87 | 18.88 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.92 | 18.92 | Sol | 28 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 19.15 | 19.15 | Sol | 28 | altı | sağ kare 2. köşe | 19.15 sn dönüş başladı (okuma 28), 73° / 340 ms, keskin köşe |
| 19.18 | 19.18 | Sol | 28 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 19.40 | 19.41 | Sol | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.45 | 19.45 | Sol | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.69 | 19.69 | Sol | 28 | altı | sağ kare 1. köşe | 19.69 sn dönüş başladı (okuma 28), 0° / 10 ms, keskin köşe |
| 19.70 | 19.70 | Sağ | 10 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 19.72 | 19.72 | Sol | 61 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 20.24 | 20.24 | Sol | 10 | altı | sağ kare girişi | 20.24 sn dönüş başladı (okuma 10), 73° / 338 ms, keskin köşe |
| 20.26 | 20.26 | Sol | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 20.49 | 20.50 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.54 | 20.54 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 21.21 | 21.21 | Sol | 24 | altı | sağ alt yuvarlak köşe | 21.21 sn dönüş başladı (okuma 24), 59° / 272 ms |
| 21.24 | 21.26 | Sol | 8 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.38 | 21.39 | Sol | 26 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.45 | 21.45 | Sol | 54 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.2, 8 R90C 2.7, 7 L90C 3.5, 6 GAP 4.1, 5 L90C 4.6, 4 L60S 5.2, 3 R60S 5.9, 2 R90S 6.4, 1 L90S 7.0, 34 L90S 8.0, 33 L45S 8.4, 32 R90S 9.0, 31 L90S 9.6, 30 R90S 10.2, 29 L45S 10.9, 28 L90S 11.2, 27 X 11.9, 26 L90C 12.2, 25 L90C 12.8, 24 L90C 13.3, 23 X 14.1, 22 R90C 14.5, 21 L90C 15.1, 20 L90C 15.6, 19 L90S 16.5, 18 R90S 17.2, 17 X 17.8, 16 L90S 18.1, 15 L90S 18.7, 14 L90S 19.2, 13 X 20.0, 12 L90S 20.3, 11 L90C 21.2

Gorseller:
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8350_kart.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8350_donusler.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8350_genel.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-ccw-8350_yon.png
