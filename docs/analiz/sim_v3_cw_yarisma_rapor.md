# Kosu analizi: sim_v3_cw_yarisma

Kaynak: YOGUN bellek kaydi (2257 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 22.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 85 mm, ic +-12, dis +-36. Beyaz 90, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 2.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: 21.85 sn.
Son durum: T. Donus 16 (kose 16, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 3.6 sn. Ani teker komut degisimi 267 (11.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 2.0 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 17 X, 4.1 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 7.8 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 27 X, 9.8 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  841 |  3.8 /  0.9 |  0.0 | 1 | 100% | 0
12 R90S  -> 13 X     |  388 |  744 |  8.6 /  2.6 |  4.0 | 2 |  97% | 0
13 X     -> 14 R90S  |  288 |  826 |  3.9 /  1.3 |  6.4 | 1 | 100% | 0
16 R90S  -> 17 X     |  292 |  661 |  7.5 /  2.4 |  8.4 | 2 |  95% | 0
18 L90S  -> 19 R90S  |  340 |  727 |  6.7 /  2.1 |  5.3 | 0 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  785 | 12.5 /  3.8 |  2.5 | 0 | 100% | 0
22 L90C  -> 23 X     |  452 |  792 |  3.8 /  1.3 |  3.2 | 1 |  98% | 0
23 X     -> 24 R90C  |  280 |  865 |  0.4 /  0.2 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  831 |  0.7 /  0.2 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  757 |  6.0 /  1.9 |  5.7 | 0 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  695 |  7.0 /  2.0 |  6.8 | 0 | 100% | 0
31 R90S  -> 32 L90S  |  316 |  745 |  5.3 /  1.7 |  6.7 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  726 |  6.9 /  1.9 |  6.0 | 0 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  784 | 13.1 /  4.1 |  2.3 | 1 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  716 |  6.4 /  1.8 | 11.2 | 1 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  762 |  7.3 /  2.4 |  4.1 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  830 |  3.9 /  1.1 |  3.6 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  832 |  4.3 /  1.2 |  3.5 | 1 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  841 |  3.6 /  1.0 |  0.0 | 4 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.25 | SAG |  -75 |  268 | 12 R90S (-13) | kose | 90/86/79/90
  2.36 | SAG |  -78 |  274 | 14 R90S (-13) | kose | 90/83/68/90
  2.92 | SAG |  -58 |  208 | 15 R90S (-3) | kose | 90/90/68/90
  3.48 | SAG |  -74 |  274 | 16 R90S (-10) | kose | 90/86/79/90
  4.37 | SOL |  +73 |  268 | 18 L90S (-14) | kose | 90/79/86/90
  5.05 | SAG |  -75 |  264 | 19 R90S (-13) | kose | 90/90/76/90
  6.08 | SAG |  -27 |   92 | 20 R90C (+14) | kose | 90/90/90/66
 10.31 | SAG |  -75 |  268 | 28 R90S (-15) | kose | 90/79/76/90
 11.37 | SOL |  +65 |  230 | 30 L90S (-6) | kose | 90/71/90/90
 12.05 | SAG |  -56 |  188 | 31 R90S (+5) | kose | 90/90/68/90
 12.70 | SOL |  +66 |  230 | 32 L90S (-8) | kose | 90/78/90/90
 13.72 | SAG |  -74 |  278 | 34 R90S (+0) | kose | 90/79/79/90
 14.75 | SAG |  -78 |  274 | 1 R90S (-11) | kose | 90/85/81/90
 15.41 | SOL |  +76 |  268 | 2 L90S (-14) | kose | 90/76/90/90
 16.68 | SAG |  -29 |  112 | 4 R60S (+1) | kose | 90/90/90/78
 17.22 | SAG |  -33 |  116 | 5 R90C (+21) | kose | 90/90/90/66

## Numaralı dış sensör dönüşleri
İlk tur: 16 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.25 | Sağ | 90 | 79 | Yay | sağ kare girişi |
| 2 | 2.36 | Sağ | 90 | 68 | Yay | sağ kare 1. köşe |
| 3 | 2.92 | Sağ | 90 | 68 | Yay | sağ kare 2. köşe |
| 4 | 3.48 | Sağ | 90 | 79 | Yay | sağ kare 3. köşe |
| 5 | 4.37 | Sol | 90 | 79 | Yay | kare çıkışı |
| 6 | 5.05 | Sağ | 90 | 76 | Yay | alt basamak |
| 7 | 6.08 | Sağ | 66 | 90 | Yay | sol alt yuvarlak köşe |
| 8 | 10.31 | Sağ | 90 | 76 | Yay | sol kenar köşesi |
| 9 | 11.37 | Sol | 90 | 71 | Yay | zikzak 1. köşe |
| 10 | 12.05 | Sağ | 90 | 68 | Yay | zikzak 2. köşe |
| 11 | 12.70 | Sol | 90 | 78 | Yay | zikzak 3. köşe |
| 12 | 13.72 | Sağ | 90 | 79 | Yay | sol üst köşe (bitişten önce) |
| 13 | 14.75 | Sağ | 90 | 81 | Yay | üst kenar sonu köşesi |
| 14 | 15.41 | Sol | 90 | 76 | Yay | iç basamak |
| 15 | 16.68 | Sağ | 78 | 90 | Yay | çapraz sonu |
| 16 | 17.22 | Sağ | 66 | 90 | Yay | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.31 | 0.32 | Sağ | 9 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.49 | 0.52 | Sağ | 11 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.21 | 1.21 | Sağ | 29 | altı | sağ kare girişi | Yeni dönüş yok |
| 1.44 | 1.44 | Sağ | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.50 | 1.51 | Sağ | 11 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.89 | 1.89 | Sol | 9 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 1.90 | 1.90 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 1.92 | 1.92 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 1.92 | 1.92 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.31 | 2.31 | Sağ | 11 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 2.34 | 2.34 | Sağ | 61 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 2.55 | 2.55 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.61 | 2.63 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.88 | 2.88 | Sağ | 14 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 2.91 | 2.91 | Sağ | 54 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 3.07 | 3.08 | Sağ | 11 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.13 | 3.13 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.46 | 3.46 | Sağ | 68 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 3.66 | 3.67 | Sağ | 29 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.73 | 3.75 | Sağ | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.98 | 3.98 | Sol | 11 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 3.99 | 3.99 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 4.01 | 4.01 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 4.32 | 4.32 | Sol | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 4.35 | 4.35 | Sol | 61 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 4.55 | 4.56 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.62 | 4.64 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.03 | 5.04 | Sağ | 9 | altı | alt basamak | Yeni dönüş yok |
| 5.23 | 5.24 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.30 | 5.32 | Sağ | 29 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.00 | 6.00 | Sağ | 38 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 6.04 | 6.13 | Sağ | 11 | altı | sol alt yuvarlak köşe | 6.08 sn dönüş başladı (okuma 66), 27° / 92 ms |
| 6.22 | 6.23 | Sağ | 29 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.41 | 6.42 | Sağ | 11 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.58 | 6.62 | Sağ | 9 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.98 | 6.98 | Sol | 37 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 7.03 | 7.07 | Sol | 14 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.22 | 7.23 | Sol | 27 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.79 | 7.79 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 7.79 | 7.79 | Sol | 26 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 7.81 | 7.81 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 7.81 | 7.81 | Sol | 29 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.22 | 8.22 | Sağ | 24 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 8.42 | 8.44 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.69 | 8.70 | Sağ | 12 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 8.84 | 8.90 | Sağ | 8 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.22 | 9.22 | Sağ | 31 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 9.33 | 9.35 | Sağ | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.44 | 9.49 | Sağ | 29 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.77 | 9.77 | Sağ | 63 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.78 | 9.78 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 9.80 | 9.80 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 10.27 | 10.27 | Sağ | 14 | altı | sol kenar köşesi | Yeni dönüş yok |
| 10.50 | 10.50 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.56 | 10.57 | Sağ | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.78 | 10.79 | Sağ | 15 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 10.85 | 10.86 | Sağ | 15 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.33 | 11.33 | Sol | 16 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.36 | 11.36 | Sol | 63 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.53 | 11.54 | Sol | 8 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.59 | 11.60 | Sol | 16 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.87 | 11.93 | Sağ | 57 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.03 | 12.03 | Sağ | 26 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.18 | 12.18 | Sağ | 42 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.24 | 12.25 | Sağ | 25 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.65 | 12.65 | Sol | 52 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.68 | 12.68 | Sol | 32 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 12.85 | 12.86 | Sol | 36 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 12.92 | 12.93 | Sol | 14 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.24 | 13.30 | Sağ | 58 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 13.32 | 13.33 | Sağ | 17 | altı | zikzak çıkışı | Yeni dönüş yok |
| 13.41 | 13.42 | Sağ | 9 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.67 | 13.67 | Sağ | 9 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.70 | 13.70 | Sağ | 36 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.90 | 13.91 | Sağ | 11 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.98 | 14.00 | Sağ | 13 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.70 | 14.70 | Sağ | 27 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 14.73 | 14.73 | Sağ | 45 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 14.94 | 14.95 | Sağ | 17 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.01 | 15.03 | Sağ | 27 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.39 | 15.39 | Sol | 13 | altı | iç basamak | Yeni dönüş yok |
| 15.59 | 15.60 | Sol | 9 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.66 | 15.68 | Sol | 11 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.93 | 15.93 | Sol | 60 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 15.98 | 16.02 | Sol | 11 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 16.08 | 16.08 | Sol | 35 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 16.63 | 16.63 | Sağ | 9 | altı | çapraz sonu | Yeni dönüş yok |
| 16.66 | 16.67 | Sağ | 11 | altı | çapraz sonu | Yeni dönüş yok |
| 16.73 | 16.74 | Sağ | 33 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 16.79 | 16.79 | Sağ | 54 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 17.17 | 17.17 | Sağ | 11 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 17.21 | 17.22 | Sağ | 33 | altı | sağ üst yuvarlak köşe | 17.22 sn dönüş başladı (okuma 66), 33° / 116 ms |
| 17.29 | 17.31 | Sağ | 13 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 17.38 | 17.40 | Sağ | 20 | altı | kesikli bölüm | Yeni dönüş yok |
| 18.24 | 18.24 | Sağ | 56 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 18.41 | 18.45 | Sağ | 9 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 19.09 | 19.09 | Sol | 39 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 19.29 | 19.31 | Sol | 9 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.54 | 19.55 | Sol | 8 | altı | S viraj 2 | Yeni dönüş yok |
| 19.74 | 19.77 | Sol | 20 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 20.40 | 20.40 | Sağ | 21 | altı | S viraj sonu | Yeni dönüş yok |
| 20.60 | 20.62 | Sağ | 11 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.01 | 22.01 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 22.22 | 22.24 | Sağ | 11 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.3, 12 R90S 1.3, 13 X 2.0, 14 R90S 2.4, 15 R90S 2.9, 16 R90S 3.5, 17 X 4.1, 18 L90S 4.4, 19 R90S 5.1, 20 R90C 6.1, 21 R90C 6.5, 22 L90C 7.0, 23 X 7.9, 24 R90C 8.2, 25 R90C 8.7, 26 R90C 9.3, 27 X 9.9, 28 R90S 10.3, 29 R45S 10.8, 30 L90S 11.4, 31 R90S 12.0, 32 L90S 12.7, 33 R45S 13.4, 34 R90S 13.7, 1 R90S 14.8, 2 L90S 15.4, 3 L60S 16.0, 4 R60S 16.7, 5 R90C 17.2, 6 GAP 17.6, 7 R90C 18.2, 8 L90C 19.1, 9 L90C 19.6, 10 R90C 20.4

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_cw_yarisma_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_cw_yarisma_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_cw_yarisma_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/sim_v3_cw_yarisma_yon.png
