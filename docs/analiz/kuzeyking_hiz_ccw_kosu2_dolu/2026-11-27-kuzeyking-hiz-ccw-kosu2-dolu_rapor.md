# Kosu analizi: 2026-11-27-kuzeyking-hiz-ccw-kosu2-dolu

Kaynak: YOGUN bellek kaydi (2186 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 24.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 91, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 23.80 sn.
Son durum: DUR. Donus 33 (kose 29, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.5 sn. Ani teker komut degisimi 136 (5.5/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.1 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 15.3 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +4 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 19.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 13 X, 21.4 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  771 |  7.6 /  2.5 |  6.8 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  844 |  2.7 /  0.9 |  3.1 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  765 |  5.9 /  1.4 |  4.4 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  658 | 11.6 /  3.9 | 10.4 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  780 | 11.0 /  3.8 |  2.1 | 5 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  823 |  3.7 /  1.0 |  5.2 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  715 |  8.3 /  2.2 | 11.7 | 1 |  95% | 0
31 L90S  -> 30 R90S  |  316 |  738 | 10.1 /  3.4 |  7.9 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  785 |  3.0 /  0.9 |  5.2 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  741 |  8.9 /  3.2 |  4.7 | 3 |  93% | 1
24 L90C  -> 23 X     |  280 |  826 |  2.9 /  0.8 |  6.8 | 1 |  88% | 1
23 X     -> 22 R90C  |  452 |  829 |  2.1 /  0.6 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  801 |  4.8 /  1.6 |  5.8 | 3 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  721 | 13.3 /  4.3 |  6.0 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  842 |  0.5 /  0.2 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  710 | 14.9 /  4.8 |  6.4 | 3 |  89% | 1
13 X     -> 12 L90S  |  388 |  836 |  1.8 /  0.4 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  757 | 22.5 /  7.0 |  2.2 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  806 |  7.4 /  1.8 |  4.6 | 2 |  83% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.31 | SOL |  +55 |  245 | 10 L90C (+40) | kose | 13/46/71/80
  2.38 | SAG |  -72 |  295 | 9 R90C (-8) | kose | 89/85/54/9
  2.96 | SAG |  -73 |  300 | 8 R90C (-8) | kose | 99/85/86/0
  3.99 | SOL |  +73 |  308 | 7 L90C (-19) | kose | 1/75/91/93
  5.02 | SOL |  +81 |  358 | 5 L90C (-18) | kose | 0/64/95/91
  5.62 | SOL |  +51 |  248 | 4 L60S (-23) | kose | 0/85/95/89
  6.34 | SAG |  -54 |  259 | 3 R60S (-34) | kose | 95/59/77/7
  6.96 | SAG |  -93 |  413 | 2 R90S (-20) | kose | 97/91/46/9
  7.66 | SOL |  +67 |  285 | 1 L90S (-13) | kose | 1/33/73/88
  8.74 | SOL | +122 |  467 | 34 L90S (-34) | kose | 5/52/66/91
  9.60 | SAG | -105 |  455 | 32 R90S (-42) | kose | 90/75/41/0
 10.31 | SOL |  +89 |  391 | 31 L90S (-56) | kose | 16/93/91/93
 11.01 | SAG |  -95 |  380 | 30 R90S (-43) | kose | 93/82/39/1
 11.79 | SOL |  +40 |  197 | 29 L45S (-26) | kose | 7/72/90/97
 12.33 | SOL |  +89 |  378 | 28 L90S (-8) | kose | 4/79/93/92
 12.93 | SOL |   -0 |    5 | 28 L90S (+225) | kose | 1/58/82/82
 13.44 | SOL |  +80 |  347 | 26 L90C (-5) | kose | 9/42/96/91
 14.07 | SOL |  +74 |  316 | 25 L90C (-14) | kose | 3/65/86/91
 14.67 | SOL |  +71 |  302 | 24 L90C (-8) | kose | 3/89/91/97
 15.26 | SOL |   +0 |    7 | 23 X (-93) | kavsakta | 7/74/80/74
 15.73 | SAG |  -70 |  288 | 22 R90C (+5) | kose | 92/96/81/7
 16.32 | SOL |  +74 |  342 | 21 L90C (-4) | kose | 0/85/95/90
 16.81 | SOL |  +73 |  334 | 20 L90C (-3) | kose | 2/90/97/91
 17.73 | SOL |  +95 |  410 | 19 L90S (-49) | kose | 9/71/83/92
 18.50 | SAG |  -76 |  326 | 18 R90S (-19) | kose | 95/83/19/2
 18.98 | SOL |   +0 |   10 | 17 X (-115) | kavsakta | 0/63/83/88
 19.44 | SOL |  +96 |  410 | 16 L90S (-43) | kose | 0/47/72/92
 20.09 | SOL |  +79 |  361 | 15 L90S (-66) | kose | 0/45/0/90
 20.68 | SOL |  +99 |  433 | 14 L90S (-44) | kose | 0/26/94/97
 21.34 | SAG |   -1 |   10 | 13 X (-117) | kavsakta | 98/89/0/7
 21.93 | SOL |  +95 |  419 | 12 L90S (-26) | kose | 0/26/81/88
 23.09 | SOL |  +57 |  238 | 11 L90C (-5) | kose | 9/89/100/97
 24.43 | SAG |   +0 |    5 | - | duzeltme | 30/8/27/19

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.31 | Sol | 13 | 46 | Keskin | S viraj sonu |
| 2 | 2.38 | Sağ | 9 | 54 | Yay | S viraj 2 |
| 3 | 2.96 | Sağ | 0 | 86 | Yay | S viraj 1 |
| 4 | 3.99 | Sol | 1 | 75 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.02 | Sol | 0 | 64 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.62 | Sol | 0 | 85 | Yay | çapraz sonu |
| 7 | 6.34 | Sağ | 7 | 77 | Yay | çapraz başlangıcı |
| 8 | 6.96 | Sağ | 9 | 46 | Keskin | iç basamak |
| 9 | 7.66 | Sol | 1 | 33 | Keskin | üst kenar sonu köşesi |
| 10 | 8.74 | Sol | 5 | 52 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.60 | Sağ | 0 | 41 | Keskin | zikzak 3. köşe |
| 12 | 10.31 | Sol | 16 | 93 | Yay | zikzak 2. köşe |
| 13 | 11.01 | Sağ | 1 | 39 | Keskin | zikzak 1. köşe |
| 14 | 11.79 | Sol | 7 | 72 | Yay | zikzak girişi |
| 15 | 12.33 | Sol | 4 | 79 | Yay | sol kenar köşesi |
| 16 | 12.93 | Sol | 1 | 58 | Yay | sol kenar köşesi |
| 17 | 13.44 | Sol | 9 | 42 | Keskin | yuvarlak kare 3. köşe |
| 18 | 14.07 | Sol | 3 | 65 | Yay | yuvarlak kare 2. köşe |
| 19 | 14.67 | Sol | 3 | 89 | Yay | yuvarlak kare 1. köşe |
| 20 | 15.26 | Sol | 7 | 74 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 15.73 | Sağ | 7 | 81 | Yay | yuvarlak kare girişi |
| 22 | 16.32 | Sol | 0 | 85 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 16.81 | Sol | 2 | 90 | Yay | sol alt yuvarlak köşe |
| 24 | 17.73 | Sol | 9 | 71 | Yay | alt basamak |
| 25 | 18.50 | Sağ | 2 | 19 | Keskin | kare çıkışı |
| 26 | 18.98 | Sol | 0 | 63 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 19.44 | Sol | 0 | 47 | Keskin | sağ kare 3. köşe |
| 28 | 20.09 | Sol | 0 | 45 | Keskin | sağ kare 2. köşe |
| 29 | 20.68 | Sol | 0 | 26 | Keskin | sağ kare 1. köşe |
| 30 | 21.34 | Sağ | 7 | 0 | Keskin | sağ kare kavşağı (1. geçiş) |
| 31 | 21.93 | Sol | 0 | 26 | Keskin | sağ kare girişi |
| 32 | 23.09 | Sol | 9 | 89 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 47 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.15 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.17 | 1.19 | Sol | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.27 | 1.31 | Sol | 13 | altı | S viraj sonu | 1.31 sn dönüş başladı (okuma 13), 55° / 245 ms |
| 1.33 | 1.33 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.34 | 1.35 | Sol | 16 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.47 | 1.48 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.51 | 1.51 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.58 | Sol | 51 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.75 | 1.82 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.31 | 2.34 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.38 | 2.38 | Sağ | 9 | altı | S viraj 2 | 2.38 sn dönüş başladı (okuma 9), 72° / 295 ms |
| 2.40 | 2.42 | Sağ | 20 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.42 | 2.44 | Sol | 63 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.60 | 2.61 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.63 | 2.63 | Sağ | 43 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.89 | 2.90 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.94 | 2.95 | Sağ | 28 | altı | S viraj 1 | Yeni dönüş yok |
| 2.96 | 2.98 | Sağ | 12 | altı | S viraj 1 | Yeni dönüş yok |
| 3.18 | 3.19 | Sağ | 17 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.22 | 3.22 | Sağ | 50 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.98 | 3.98 | Sol | 42 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.01 | 4.01 | Sol | 48 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.23 | 4.24 | Sol | 14 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.26 | 4.27 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.01 | 5.01 | Sol | 41 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.03 | 5.04 | Sol | 21 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.30 | 5.31 | Sol | 12 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.34 | 5.34 | Sol | 27 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.61 | 5.61 | Sol | 24 | altı | çapraz sonu | Yeni dönüş yok |
| 5.63 | 5.64 | Sol | 9 | altı | çapraz sonu | Yeni dönüş yok |
| 5.78 | 5.79 | Sol | 15 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.82 | 5.83 | Sol | 24 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.33 | 6.33 | Sağ | 51 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.36 | 6.37 | Sağ | 12 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.50 | 6.51 | Sağ | 34 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.55 | 6.55 | Sağ | 45 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.95 | 6.96 | Sağ | 9 | altı | iç basamak | 6.96 sn dönüş başladı (okuma 9), 93° / 413 ms, keskin köşe |
| 6.98 | 6.98 | Sağ | 60 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.31 | 7.31 | Sağ | 57 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.58 | 7.61 | Sol | 58 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 7.64 | 7.65 | Sol | 36 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.68 | 7.69 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.85 | 7.86 | Sol | 35 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.90 | 7.91 | Sol | 19 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.67 | 8.70 | Sol | 59 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.73 | 8.73 | Sol | 54 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.76 | 8.76 | Sol | 56 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.04 | 9.05 | Sol | 70 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.15 | 9.15 | Sol | 27 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.17 | 9.17 | Sol | 28 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.54 | 9.55 | Sağ | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.60 | 9.60 | Sağ | 44 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.61 | 9.61 | Sağ | 21 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 9.99 | 9.99 | Sağ | 61 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.01 | 10.01 | Sağ | 13 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 10.29 | 10.31 | Sol | 16 | altı | zikzak 2. köşe | 10.31 sn dönüş başladı (okuma 16), 89° / 391 ms, keskin köşe |
| 10.39 | 10.39 | Sol | 25 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 10.43 | 10.45 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.67 | 10.67 | Sol | 28 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.94 | 10.97 | Sağ | 59 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.00 | 11.00 | Sağ | 50 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.02 | 11.03 | Sağ | 8 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.32 | 11.32 | Sağ | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.35 | 11.35 | Sağ | 54 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.52 | 11.52 | Sol | 73 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 11.66 | 11.70 | Sağ | 45 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 11.66 | 11.72 | Sol | 51 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 11.77 | 11.78 | Sol | 41 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 11.83 | 11.89 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 11.93 | 11.93 | Sol | 34 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.29 | 12.32 | Sol | 58 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.34 | 12.36 | Sol | 14 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.65 | 12.65 | Sol | 54 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.67 | 12.67 | Sol | 16 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.92 | 12.92 | Sol | 49 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.93 | 12.93 | Sağ | 33 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.94 | 12.94 | Sol | 71 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.43 | 13.44 | Sol | 9 | altı | yuvarlak kare 3. köşe | 13.44 sn dönüş başladı (okuma 9), 80° / 347 ms |
| 13.46 | 13.46 | Sol | 54 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 13.73 | 13.74 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.00 | 14.01 | Sol | 72 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.07 | 14.07 | Sol | 56 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.09 | 14.09 | Sol | 59 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.12 | 14.12 | Sağ | 63 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.14 | 14.14 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.24 | 14.25 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.31 | 14.35 | Sol | 11 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.60 | 14.60 | Sol | 73 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 14.66 | 14.66 | Sol | 39 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 14.69 | 14.70 | Sol | 27 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 14.73 | 14.73 | Sağ | 68 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 14.89 | 14.90 | Sol | 36 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 14.94 | 14.94 | Sol | 57 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.25 | 15.25 | Sol | 68 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.26 | 15.28 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.28 | 15.28 | Sol | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.66 | 15.68 | Sağ | 55 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 15.73 | 15.73 | Sağ | 43 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.76 | 15.77 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.93 | 15.95 | Sağ | 15 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.22 | 16.25 | Sol | 69 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.31 | 16.31 | Sol | 25 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.33 | 16.34 | Sol | 28 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 16.59 | 16.59 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.61 | 16.61 | Sol | 31 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.80 | 16.80 | Sol | 67 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.84 | 16.85 | Sol | 16 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.09 | 17.09 | Sol | 33 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.11 | 17.11 | Sol | 40 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.72 | 17.73 | Sol | 9 | altı | alt basamak | 17.73 sn dönüş başladı (okuma 9), 95° / 410 ms, keskin köşe |
| 17.75 | 17.75 | Sol | 54 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.07 | 18.07 | Sol | 65 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.50 | 18.50 | Sağ | 37 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 18.53 | 18.53 | Sağ | 52 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 18.75 | 18.77 | Sağ | 22 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.79 | 18.80 | Sağ | 25 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.00 | 19.01 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.02 | 19.02 | Sağ | 69 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.44 | 19.44 | Sol | 41 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 19.45 | 19.45 | Sol | 37 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 19.78 | 19.78 | Sol | 64 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 19.81 | 19.81 | Sol | 19 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.10 | 20.10 | Sol | 30 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 20.40 | 20.40 | Sol | 8 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.67 | 20.67 | Sol | 28 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 20.69 | 20.69 | Sol | 40 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 21.05 | 21.05 | Sol | 68 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.08 | 21.08 | Sol | 66 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.33 | 21.33 | Sağ | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.35 | 21.37 | Sol | 9 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.36 | 21.36 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.41 | 21.43 | Sol | 58 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 21.93 | 21.93 | Sol | 41 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 21.94 | 21.94 | Sol | 40 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.29 | 22.29 | Sol | 21 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.31 | 22.31 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.04 | 23.06 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 23.09 | 23.09 | Sol | 9 | altı | sağ alt yuvarlak köşe | 23.09 sn dönüş başladı (okuma 9), 57° / 238 ms |
| 23.11 | 23.12 | Sol | 13 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 23.24 | 23.26 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 23.30 | 23.30 | Sol | 22 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.39 | 24.46 | Sağ | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 24.43 sn dönüş başladı (okuma 19), 0° / 5 ms |
| 24.41 | 24.49 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.0, 6 GAP 4.7, 5 L90C 5.0, 4 L60S 5.7, 3 R60S 6.4, 2 R90S 7.0, 1 L90S 7.7, 34 L90S 8.8, 33 L45S 9.1, 32 R90S 9.7, 31 L90S 10.4, 30 R90S 11.1, 29 L45S 11.8, 28 L90S 12.4, 27 X 13.2, 26 L90C 13.5, 25 L90C 14.1, 24 L90C 14.7, 23 X 15.4, 22 R90C 15.7, 21 L90C 16.3, 20 L90C 16.8, 19 L90S 17.8, 18 R90S 18.5, 17 X 19.1, 16 L90S 19.5, 15 L90S 20.2, 14 L90S 20.8, 13 X 21.5, 12 L90S 22.0, 11 L90C 23.1

Gorseller:
- docs/analiz/kuzeyking_hiz_ccw_kosu2_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu2-dolu_kart.png
- docs/analiz/kuzeyking_hiz_ccw_kosu2_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu2-dolu_donusler.png
- docs/analiz/kuzeyking_hiz_ccw_kosu2_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu2-dolu_genel.png
- docs/analiz/kuzeyking_hiz_ccw_kosu2_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu2-dolu_yon.png
