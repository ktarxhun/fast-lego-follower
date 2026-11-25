# Kosu analizi: sim_v3_ccw_yarisma

Kaynak: YOGUN bellek kaydi (2235 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 22.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 85 mm, ic +-12, dis +-36. Beyaz 90, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 2.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 21.84 sn.
Son durum: T. Donus 15 (kose 15, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 3.6 sn. Ani teker komut degisimi 250 (11.3/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 12.0 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 23 X, 14.0 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 17.7 sn: K algisi yok, donus -, yon degisimi +9 -> duz gecti
- eleman 13 X, 19.8 sn: K algisi VAR, donus -, yon degisimi -10 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  805 |  3.4 /  1.3 |  3.4 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  824 |  2.6 /  0.9 |  3.6 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  760 |  6.7 /  2.1 |  3.8 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  710 |  5.5 /  1.7 |  6.7 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  783 | 13.1 /  4.3 |  2.2 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  742 |  4.1 /  1.3 |  0.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  695 |  6.9 /  1.8 | 13.1 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  704 |  7.0 /  1.8 | 12.3 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  704 |  7.0 /  1.8 | 11.4 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  712 |  7.7 /  2.3 |  5.1 | 2 |  97% | 0
24 L90C  -> 23 X     |  280 |  791 |  2.5 /  0.7 |  6.9 | 0 |  95% | 0
23 X     -> 22 R90C  |  452 |  854 |  0.5 /  0.2 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  848 |  4.4 /  1.1 |  0.0 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  715 |  7.1 /  1.9 | 10.8 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  806 |  2.6 /  0.8 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  649 |  4.7 /  1.3 | 15.3 | 0 |  95% | 0
13 X     -> 12 L90S  |  388 |  812 |  5.9 /  1.9 |  3.8 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  743 | 17.9 /  6.0 |  2.7 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  815 |  4.4 /  1.6 |  3.6 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  5.16 | SOL |  +28 |   98 | 4 L60S (+6) | kose | 67/90/90/90
  5.87 | SAG |  -31 |  116 | 3 R60S (+0) | kose | 90/90/90/73
  6.35 | SAG |  -70 |  258 | 2 R90S (-8) | kose | 90/83/70/90
  6.98 | SOL |  +74 |  262 | 1 L90S (-5) | kose | 90/71/90/90
  8.03 | SOL |  +72 |  254 | 34 L90S (-7) | kose | 90/66/84/90
  8.98 | SAG |  -72 |  264 | 32 R90S (+0) | kose | 90/89/67/90
  9.63 | SOL |  +75 |  268 | 31 L90S (-5) | kose | 90/67/90/90
 10.29 | SAG |  -75 |  266 | 30 R90S (-5) | kose | 90/90/69/90
 11.38 | SOL |  +72 |  270 | 28 L90S (-1) | kose | 90/68/79/90
 16.54 | SOL |  +77 |  272 | 19 L90S (-15) | kose | 90/79/86/90
 17.23 | SAG |  -78 |  276 | 18 R90S (-4) | kose | 90/90/68/90
 18.16 | SOL |  +74 |  264 | 16 L90S (-3) | kose | 90/79/83/90
 18.74 | SOL |  +62 |  224 | 15 L90S (-2) | kose | 90/79/90/90
 19.30 | SOL |  +62 |  220 | 14 L90S (+0) | kose | 90/79/90/90
 20.39 | SOL |  +73 |  258 | 12 L90S (-8) | kose | 90/79/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 15 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 5.16 | Sol | 67 | 90 | Yay | çapraz sonu |
| 2 | 5.87 | Sağ | 73 | 90 | Yay | çapraz başlangıcı |
| 3 | 6.35 | Sağ | 90 | 70 | Yay | iç basamak |
| 4 | 6.98 | Sol | 90 | 71 | Yay | üst kenar sonu köşesi |
| 5 | 8.03 | Sol | 90 | 66 | Yay | sol üst köşe (bitişten önce) |
| 6 | 8.98 | Sağ | 90 | 67 | Yay | zikzak 3. köşe |
| 7 | 9.63 | Sol | 90 | 67 | Yay | zikzak 2. köşe |
| 8 | 10.29 | Sağ | 90 | 69 | Yay | zikzak 1. köşe |
| 9 | 11.38 | Sol | 90 | 68 | Yay | sol kenar köşesi |
| 10 | 16.54 | Sol | 90 | 79 | Yay | alt basamak |
| 11 | 17.23 | Sağ | 90 | 68 | Yay | kare çıkışı |
| 12 | 18.16 | Sol | 90 | 79 | Yay | sağ kare 3. köşe |
| 13 | 18.74 | Sol | 90 | 79 | Yay | sağ kare 2. köşe |
| 14 | 19.30 | Sol | 90 | 79 | Yay | sağ kare 1. köşe |
| 15 | 20.39 | Sol | 90 | 79 | Yay | sağ kare girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.29 | 1.29 | Sol | 11 | altı | S viraj sonu | Yeni dönüş yok |
| 1.35 | 1.35 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.49 | 1.51 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.16 | 2.16 | Sağ | 27 | altı | S viraj 2 | Yeni dönüş yok |
| 2.35 | 2.38 | Sağ | 9 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.61 | 2.61 | Sağ | 18 | altı | S viraj 1 | Yeni dönüş yok |
| 2.81 | 2.83 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.47 | 3.47 | Sol | 43 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 3.67 | 3.69 | Sol | 22 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.53 | 4.53 | Sol | 40 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.73 | 4.75 | Sol | 20 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.09 | 5.09 | Sol | 67 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.13 | 5.21 | Sol | 12 | altı | çapraz sonu | 5.16 sn dönüş başladı (okuma 67), 28° / 98 ms, keskin köşe |
| 5.25 | 5.25 | Sol | 39 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.82 | 5.82 | Sağ | 54 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 5.86 | 5.87 | Sağ | 33 | altı | çapraz başlangıcı | 5.87 sn dönüş başladı (okuma 73), 31° / 116 ms, keskin köşe |
| 5.93 | 5.94 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 5.99 | 5.99 | Sağ | 61 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.30 | 6.30 | Sağ | 27 | altı | iç basamak | Yeni dönüş yok |
| 6.33 | 6.33 | Sağ | 45 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 6.52 | 6.53 | Sağ | 9 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.59 | 6.61 | Sağ | 17 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.94 | 6.94 | Sol | 11 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 6.97 | 6.97 | Sol | 51 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.15 | 7.16 | Sol | 26 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.22 | 7.25 | Sol | 11 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.98 | 7.98 | Sol | 70 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.01 | 8.01 | Sol | 20 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.20 | 8.20 | Sol | 38 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 8.27 | 8.28 | Sol | 10 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.39 | 8.42 | Sol | 14 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 8.44 | 8.46 | Sol | 8 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 8.93 | 8.93 | Sağ | 19 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 8.96 | 8.96 | Sağ | 68 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.15 | 9.16 | Sağ | 35 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.22 | 9.24 | Sağ | 8 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.61 | 9.61 | Sol | 61 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 9.80 | 9.81 | Sol | 28 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.88 | 9.89 | Sol | 15 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.24 | 10.24 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 10.27 | 10.27 | Sağ | 63 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 10.47 | 10.47 | Sağ | 39 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.54 | 10.56 | Sağ | 18 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.93 | 10.93 | Sol | 11 | altı | zikzak girişi | Yeni dönüş yok |
| 11.04 | 11.05 | Sol | 11 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 11.34 | 11.34 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.37 | 11.37 | Sol | 54 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 11.56 | 11.57 | Sol | 11 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.63 | 11.65 | Sol | 11 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.96 | 11.96 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.97 | 11.97 | Sol | 27 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 11.99 | 11.99 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.35 | 12.35 | Sol | 12 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 12.53 | 12.56 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.90 | 12.90 | Sol | 45 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 12.97 | 12.97 | Sol | 9 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 13.10 | 13.12 | Sol | 20 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.38 | 13.38 | Sol | 34 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 13.57 | 13.60 | Sol | 8 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.97 | 13.97 | Sol | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 13.97 | 13.97 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 13.99 | 13.99 | Sağ | 26 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 13.99 | 13.99 | Sol | 33 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 14.60 | 14.60 | Sağ | 13 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 14.67 | 14.67 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.80 | 14.82 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.17 | 15.18 | Sol | 16 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 15.33 | 15.36 | Sol | 11 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 15.54 | 15.54 | Sol | 39 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 15.65 | 15.69 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 15.73 | 15.78 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.52 | 16.52 | Sol | 36 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 16.74 | 16.74 | Sol | 29 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 16.79 | 16.80 | Sol | 11 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 17.20 | 17.20 | Sağ | 22 | altı | kare çıkışı | Yeni dönüş yok |
| 17.42 | 17.43 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.49 | 17.49 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.64 | 17.64 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.66 | 17.67 | Sağ | 11 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 17.68 | 17.68 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 17.70 | 17.70 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 18.12 | 18.12 | Sol | 11 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 18.14 | 18.14 | Sol | 11 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 18.34 | 18.35 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.41 | 18.43 | Sol | 22 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.72 | 18.72 | Sol | 11 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 18.90 | 18.91 | Sol | 11 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.95 | 18.96 | Sol | 11 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 19.25 | 19.25 | Sol | 22 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 19.28 | 19.28 | Sol | 54 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 19.46 | 19.46 | Sol | 29 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.51 | 19.52 | Sol | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.80 | 19.80 | Sağ | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.81 | 19.81 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 19.83 | 19.83 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.83 | 19.83 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.37 | 20.37 | Sol | 36 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 20.57 | 20.58 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.63 | 20.64 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.99 | 21.04 | Sağ | 51 | üstü veya eşit | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 21.28 | 21.28 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 21.42 | 21.48 | Sol | 16 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.60 | 21.64 | Sol | 54 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.2, 8 R90C 2.7, 7 L90C 3.5, 6 GAP 4.0, 5 L90C 4.5, 4 L60S 5.2, 3 R60S 5.9, 2 R90S 6.4, 1 L90S 7.0, 34 L90S 8.1, 33 L45S 8.4, 32 R90S 9.0, 31 L90S 9.6, 30 R90S 10.3, 29 L45S 11.0, 28 L90S 11.4, 27 X 12.1, 26 L90C 12.4, 25 L90C 12.9, 24 L90C 13.4, 23 X 14.1, 22 R90C 14.6, 21 L90C 15.2, 20 L90C 15.6, 19 L90S 16.6, 18 R90S 17.2, 17 X 17.8, 16 L90S 18.2, 15 L90S 18.7, 14 L90S 19.3, 13 X 19.9, 12 L90S 20.4, 11 L90C 21.4

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_yarisma_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_yarisma_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_yarisma_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_ccw_yarisma_yon.png
