# Kosu analizi: 2026-11-27-sim-disli-20sn-cw

Kaynak: YOGUN bellek kaydi (2059 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 20.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-16, dis +-48. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: 19.92 sn.
Son durum: T. Donus 32 (kose 28, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 8.8 sn. Ani teker komut degisimi 132 (6.5/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 2.2 sn: K algisi VAR, donus -, yon degisimi +4 -> duz gecti
- eleman 17 X, 4.2 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 7.7 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 27 X, 9.5 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 | 1043 |  4.8 /  1.7 |  2.6 | 2 |  97% | 1
12 R90S  -> 13 X     |  388 |  881 | 17.0 /  5.2 |  5.4 | 0 |  87% | 1
13 X     -> 14 R90S  |  288 | 1038 |  8.8 /  3.0 |  6.0 | 1 | 100% | 0
16 R90S  -> 17 X     |  292 |  890 |  5.6 /  1.8 |  6.5 | 2 |  84% | 1
18 L90S  -> 19 R90S  |  340 |  870 | 14.1 /  4.4 |  5.7 | 0 |  90% | 1
19 R90S  -> 20 R90C  |  540 | 1028 |  6.6 /  2.5 |  2.7 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 | 1022 |  6.3 /  2.2 |  3.1 | 1 |  94% | 0
23 X     -> 24 R90C  |  280 | 1138 |  2.6 /  0.9 |  0.0 | 1 | 100% | 0
27 X     -> 28 R90S  |  344 | 1089 |  3.7 /  1.1 |  0.0 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 | 1005 |  0.5 /  0.1 |  0.0 | 0 |  95% | 1
30 L90S  -> 31 R90S  |  316 |  846 | 13.1 /  3.9 |  6.5 | 0 |  80% | 1
31 R90S  -> 32 L90S  |  316 |  929 |  1.8 /  0.4 |  0.0 | 0 |  78% | 1
32 L90S  -> 33 R45S  |  324 |  906 |  9.9 /  3.1 |  6.1 | 0 | 100% | 0
34 R90S  ->  1 R90S  |  616 | 1045 |  5.4 /  2.1 |  2.1 | 2 |  93% | 1
 1 R90S  ->  2 L90S  |  316 |  867 | 11.0 /  3.4 |  6.9 | 0 |  89% | 1
 3 L60S  ->  4 R60S  |  396 |  992 |  6.5 /  1.9 |  8.1 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 | 1020 |  5.1 /  1.6 |  6.5 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 | 1013 | 14.9 /  4.6 |  6.6 | 1 | 100% | 0
10 R90C  -> 11 R90C  | 1072 | 1084 |  7.8 /  2.3 |  5.0 | 3 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.67 | SAG |  -82 |  314 | 11 R90C (-24) | kose | 90/90/80/15
  1.49 | SAG | -100 |  390 | 12 R90S (-63) | kose | 90/90/14/10
  2.16 | SOL |   +0 |    4 | - | duzeltme | 27/9/79/90
  2.50 | SAG |  -90 |  374 | 14 R90S (-45) | kose | 90/0/0/10
  3.06 | SAG |  -78 |  336 | 15 R90S (-33) | kose | 90/0/0/28
  3.59 | SAG |  -84 |  344 | 16 R90S (-38) | kose | 90/36/0/28
  4.12 | SOL |   +0 |   10 | 16 R90S (+191) | ters_kipirti | 28/61/90/90
  4.37 | SOL |  +97 |  380 | 17 X (+149) | kavsakta | 28/28/90/90
  5.03 | SAG |  -88 |  326 | 19 R90S (-113) | kose | 90/90/14/10
  5.87 | SAG |  -80 |  306 | 20 R90C (-27) | kose | 90/90/74/26
  6.31 | SAG |  -66 |  276 | 21 R90C (-17) | kose | 90/90/88/13
  6.89 | SOL |  +86 |  348 | 22 L90C (-48) | kose | 12/30/90/90
  7.96 | SAG |  -82 |  314 | 24 R90C (-28) | kose | 90/90/81/14
  8.47 | SAG |  -66 |  260 | 25 R90C (-8) | kose | 90/90/84/25
  9.01 | SAG |  -68 |  256 | 26 R90C (-3) | kose | 90/90/86/16
  9.50 | SOL |   -0 |    2 | 27 X (-112) | kavsakta | 17/19/19/32
  9.87 | SAG |  -93 |  354 | 28 R90S (-47) | kose | 90/90/7/10
 10.39 | SAG |  -23 |  120 | 29 R45S (-5) | kose | 90/90/90/18
 10.82 | SOL |  +96 |  378 | 30 L90S (-69) | kose | 18/28/90/90
 11.45 | SAG |  -89 |  328 | 31 R90S (-121) | kose | 90/90/5/14
 12.05 | SOL |  +97 |  374 | 32 L90S (-119) | kose | 14/23/90/90
 12.72 | SAG |  -32 |  136 | 33 R45S (-53) | kose | 90/90/88/25
 12.97 | SAG |  -83 |  336 | 34 R90S (-72) | kose | 90/90/7/9
 13.87 | SAG |  -97 |  372 | 1 R90S (-101) | kose | 90/90/27/27
 14.49 | SOL |  +90 |  332 | 2 L90S (-116) | kose | 21/16/90/90
 15.01 | SOL |  +39 |  172 | 3 L60S (-25) | kose | 19/49/90/90
 15.61 | SAG |  -45 |  186 | 4 R60S (-32) | kose | 90/90/28/25
 16.05 | SAG |  -72 |  276 | 5 R90C (-9) | kose | 90/90/80/18
 16.96 | SAG |  -83 |  322 | 7 R90C (-25) | kose | 90/90/74/26
 17.78 | SOL |  +79 |  302 | 8 L90C (-6) | kose | 16/78/90/90
 18.25 | SOL |  +62 |  250 | 9 L90C (-1) | kose | 29/87/90/90
 19.03 | SAG |  -72 |  274 | 10 R90C (-54) | kose | 90/90/89/25

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 18 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.67 | Sağ | 15 | 80 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.49 | Sağ | 10 | 14 | Keskin | sağ kare girişi |
| 3 | 2.16 | Sol | 27 | 9 | Keskin | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası |
| 4 | 2.50 | Sağ | 10 | 0 | Keskin | sağ kare 1. köşe |
| 5 | 3.06 | Sağ | 28 | 0 | Keskin | sağ kare 2. köşe |
| 6 | 3.59 | Sağ | 28 | 0 | Keskin | sağ kare 3. köşe |
| 7 | 4.12 | Sol | 28 | 61 | Yay | sağ kare 3. köşe |
| 8 | 4.37 | Sol | 28 | 28 | Keskin | sağ kare kavşağı (2. geçiş) |
| 9 | 5.03 | Sağ | 10 | 14 | Keskin | alt basamak |
| 10 | 5.87 | Sağ | 26 | 74 | Yay | sol alt yuvarlak köşe |
| 11 | 6.31 | Sağ | 13 | 88 | Yay | sol alt yuvarlak köşe 2 |
| 12 | 6.89 | Sol | 12 | 30 | Keskin | yuvarlak kare girişi |
| 13 | 7.96 | Sağ | 14 | 81 | Yay | yuvarlak kare 1. köşe |
| 14 | 8.47 | Sağ | 25 | 84 | Yay | yuvarlak kare 2. köşe |
| 15 | 9.01 | Sağ | 16 | 86 | Yay | yuvarlak kare 3. köşe |
| 16 | 9.50 | Sol | 17 | 19 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 17 | 9.87 | Sağ | 10 | 7 | Keskin | sol kenar köşesi |
| 18 | 10.39 | Sağ | 18 | 90 | Yay | zikzak girişi |
| 19 | 10.82 | Sol | 18 | 28 | Keskin | zikzak 1. köşe |
| 20 | 11.45 | Sağ | 14 | 5 | Keskin | zikzak 2. köşe |
| 21 | 12.05 | Sol | 14 | 23 | Keskin | zikzak 3. köşe |
| 22 | 12.72 | Sağ | 25 | 88 | Yay | zikzak çıkışı |
| 23 | 12.97 | Sağ | 9 | 7 | Keskin | sol üst köşe (bitişten önce) |
| 24 | 13.87 | Sağ | 27 | 27 | Keskin | üst kenar sonu köşesi |
| 25 | 14.49 | Sol | 21 | 16 | Keskin | iç basamak |
| 26 | 15.01 | Sol | 19 | 49 | Keskin | çapraz başlangıcı |
| 27 | 15.61 | Sağ | 25 | 28 | Keskin | çapraz sonu |
| 28 | 16.05 | Sağ | 18 | 80 | Yay | sağ üst yuvarlak köşe |
| 29 | 16.96 | Sağ | 26 | 74 | Yay | kesikli bölümün alt köşesi |
| 30 | 17.78 | Sol | 16 | 78 | Yay | S viraj 1 |
| 31 | 18.25 | Sol | 29 | 87 | Yay | S viraj 2 |
| 32 | 19.03 | Sağ | 25 | 89 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.67 | 0.67 | Sağ | 15 | altı | sağ alt yuvarlak köşe | 0.67 sn dönüş başladı (okuma 15), 82° / 314 ms |
| 0.70 | 0.70 | Sağ | 69 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.90 | 0.90 | Sağ | 32 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.95 | 0.95 | Sağ | 36 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.49 | 1.49 | Sağ | 10 | altı | sağ kare girişi | 1.49 sn dönüş başladı (okuma 10), 100° / 390 ms, keskin köşe |
| 1.81 | 1.81 | Sağ | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.85 | 1.85 | Sağ | 53 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.16 | 2.16 | Sol | 27 | altı | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | 2.16 sn dönüş başladı (okuma 27), 0° / 4 ms |
| 2.16 | 2.16 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.18 | 2.18 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.18 | 2.18 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.50 | 2.50 | Sağ | 10 | altı | sağ kare 1. köşe | 2.50 sn dönüş başladı (okuma 10), 90° / 374 ms, keskin köşe |
| 2.52 | 2.52 | Sağ | 53 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 2.80 | 2.80 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.84 | 2.84 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 3.05 | 3.06 | Sağ | 28 | altı | sağ kare 2. köşe | 3.06 sn dönüş başladı (okuma 28), 78° / 336 ms, keskin köşe |
| 3.08 | 3.08 | Sağ | 10 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 3.31 | 3.32 | Sağ | 10 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.36 | 3.36 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.59 | 3.59 | Sağ | 28 | altı | sağ kare 3. köşe | 3.59 sn dönüş başladı (okuma 28), 84° / 344 ms, keskin köşe |
| 3.61 | 3.61 | Sağ | 28 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 3.85 | 3.86 | Sağ | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.90 | 3.90 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.12 | 4.12 | Sol | 28 | altı | sağ kare 3. köşe | 4.12 sn dönüş başladı (okuma 28), 0° / 10 ms, keskin köşe |
| 4.13 | 4.13 | Sağ | 36 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.14 | 4.14 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 4.15 | 4.15 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 4.37 | 4.37 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) | 4.37 sn dönüş başladı (okuma 28), 97° / 380 ms |
| 4.39 | 4.39 | Sol | 54 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 4.68 | 4.68 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.72 | 4.72 | Sol | 61 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 5.03 | 5.03 | Sağ | 10 | altı | alt basamak | 5.03 sn dönüş başladı (okuma 10), 88° / 326 ms, keskin köşe |
| 5.05 | 5.05 | Sağ | 25 | altı | alt basamak | Yeni dönüş yok |
| 5.27 | 5.28 | Sağ | 25 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.32 | 5.32 | Sağ | 28 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.87 | 5.87 | Sağ | 26 | altı | sol alt yuvarlak köşe | 5.87 sn dönüş başladı (okuma 26), 80° / 306 ms |
| 5.90 | 5.91 | Sağ | 31 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 6.08 | 6.09 | Sağ | 12 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.14 | 6.14 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.30 | 6.31 | Sağ | 13 | altı | sol alt yuvarlak köşe 2 | 6.31 sn dönüş başladı (okuma 13), 66° / 276 ms |
| 6.43 | 6.43 | Sağ | 8 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.55 | 6.55 | Sağ | 32 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.88 | 6.89 | Sol | 12 | altı | yuvarlak kare girişi | 6.89 sn dönüş başladı (okuma 12), 86° / 348 ms |
| 6.91 | 6.91 | Sol | 19 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 7.15 | 7.16 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.20 | 7.21 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.62 | 7.63 | Sol | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 7.63 | 7.63 | Sağ | 25 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 7.96 | 7.96 | Sağ | 14 | altı | yuvarlak kare 1. köşe | 7.96 sn dönüş başladı (okuma 14), 82° / 314 ms |
| 7.99 | 7.99 | Sağ | 47 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 8.18 | 8.19 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.24 | 8.24 | Sağ | 53 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 8.46 | 8.47 | Sağ | 25 | altı | yuvarlak kare 2. köşe | 8.47 sn dönüş başladı (okuma 25), 66° / 260 ms |
| 8.53 | 8.62 | Sağ | 9 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 8.69 | 8.70 | Sağ | 21 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 9.01 | 9.01 | Sağ | 16 | altı | yuvarlak kare 3. köşe | 9.01 sn dönüş başladı (okuma 16), 68° / 256 ms |
| 9.05 | 9.17 | Sağ | 9 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.23 | 9.23 | Sağ | 36 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.50 | 9.50 | Sol | 17 | altı | yuvarlak kare kavşağı (2. geçiş) | 9.50 sn dönüş başladı (okuma 17), 0° / 2 ms |
| 9.50 | 9.50 | Sağ | 12 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.52 | 9.52 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.87 | 9.87 | Sağ | 10 | altı | sol kenar köşesi | 9.87 sn dönüş başladı (okuma 10), 93° / 354 ms, keskin köşe |
| 9.89 | 9.89 | Sağ | 61 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 10.15 | 10.15 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.19 | 10.19 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.38 | 10.39 | Sağ | 18 | altı | zikzak girişi | 10.39 sn dönüş başladı (okuma 18), 23° / 120 ms, keskin köşe |
| 10.46 | 10.47 | Sağ | 25 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 10.82 | 10.82 | Sol | 18 | altı | zikzak 1. köşe | 10.82 sn dönüş başladı (okuma 18), 96° / 378 ms, keskin köşe |
| 10.84 | 10.84 | Sol | 49 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.12 | 11.13 | Sol | 18 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.17 | 11.17 | Sol | 60 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 11.45 | 11.45 | Sağ | 14 | altı | zikzak 2. köşe | 11.45 sn dönüş başladı (okuma 14), 89° / 328 ms, keskin köşe |
| 11.47 | 11.47 | Sağ | 11 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.69 | 11.70 | Sağ | 32 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 11.74 | 11.74 | Sağ | 14 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.05 | 12.05 | Sol | 14 | altı | zikzak 3. köşe | 12.05 sn dönüş başladı (okuma 14), 97° / 374 ms, keskin köşe |
| 12.07 | 12.07 | Sol | 36 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.35 | 12.35 | Sol | 36 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 12.39 | 12.39 | Sol | 27 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 12.72 | 12.72 | Sağ | 25 | altı | zikzak çıkışı | 12.72 sn dönüş başladı (okuma 25), 32° / 136 ms, keskin köşe |
| 12.82 | 12.82 | Sağ | 30 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 12.97 | 12.97 | Sağ | 9 | altı | sol üst köşe (bitişten önce) | 12.97 sn dönüş başladı (okuma 9), 83° / 336 ms, keskin köşe |
| 13.00 | 13.00 | Sağ | 36 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.22 | 13.22 | Sağ | 36 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.27 | 13.27 | Sağ | 32 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.87 | 13.87 | Sağ | 27 | altı | üst kenar sonu köşesi | 13.87 sn dönüş başladı (okuma 27), 97° / 372 ms, keskin köşe |
| 13.89 | 13.89 | Sağ | 44 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 14.17 | 14.17 | Sağ | 37 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 14.21 | 14.21 | Sağ | 52 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 14.49 | 14.49 | Sol | 21 | altı | iç basamak | 14.49 sn dönüş başladı (okuma 21), 90° / 332 ms, keskin köşe |
| 14.51 | 14.51 | Sol | 9 | altı | iç basamak | Yeni dönüş yok |
| 14.74 | 14.74 | Sol | 50 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 14.79 | 14.79 | Sol | 54 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.01 | 15.01 | Sol | 19 | altı | çapraz başlangıcı | 15.01 sn dönüş başladı (okuma 19), 39° / 172 ms, keskin köşe |
| 15.05 | 15.07 | Sol | 9 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 15.14 | 15.15 | Sol | 14 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 15.60 | 15.61 | Sağ | 25 | altı | çapraz sonu | 15.61 sn dönüş başladı (okuma 25), 45° / 186 ms, keskin köşe |
| 15.64 | 15.71 | Sağ | 9 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 15.76 | 15.76 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 16.05 | 16.05 | Sağ | 18 | altı | sağ üst yuvarlak köşe | 16.05 sn dönüş başladı (okuma 18), 72° / 276 ms |
| 16.08 | 16.09 | Sağ | 17 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 16.21 | 16.23 | Sağ | 19 | altı | kesikli bölüm | Yeni dönüş yok |
| 16.29 | 16.29 | Sağ | 42 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 16.96 | 16.96 | Sağ | 26 | altı | kesikli bölümün alt köşesi | 16.96 sn dönüş başladı (okuma 26), 83° / 322 ms |
| 16.99 | 16.99 | Sağ | 42 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 17.19 | 17.20 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 17.24 | 17.25 | Sağ | 9 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 17.78 | 17.78 | Sol | 16 | altı | S viraj 1 | 17.78 sn dönüş başladı (okuma 16), 79° / 302 ms |
| 17.81 | 17.81 | Sol | 56 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 17.99 | 18.00 | Sol | 10 | altı | S viraj 2 | Yeni dönüş yok |
| 18.04 | 18.05 | Sol | 9 | altı | S viraj 2 | Yeni dönüş yok |
| 18.25 | 18.25 | Sol | 29 | altı | S viraj 2 | 18.25 sn dönüş başladı (okuma 29), 62° / 250 ms |
| 18.35 | 18.35 | Sol | 8 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 18.46 | 18.47 | Sol | 10 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 19.03 | 19.03 | Sağ | 25 | altı | S viraj sonu | 19.03 sn dönüş başladı (okuma 25), 72° / 274 ms |
| 19.07 | 19.20 | Sağ | 9 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 19.27 | 19.27 | Sağ | 36 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.7, 12 R90S 1.6, 13 X 2.3, 14 R90S 2.6, 15 R90S 3.1, 16 R90S 3.7, 17 X 4.3, 18 L90S 4.4, 19 R90S 5.1, 20 R90C 5.9, 21 R90C 6.3, 22 L90C 6.9, 23 X 7.7, 24 R90C 8.0, 25 R90C 8.5, 26 R90C 9.0, 27 X 9.6, 28 R90S 9.9, 29 R45S 10.4, 30 L90S 10.9, 31 R90S 11.5, 32 L90S 12.1, 33 R45S 12.8, 34 R90S 13.0, 1 R90S 13.9, 2 L90S 14.5, 3 L60S 15.1, 4 R60S 15.6, 5 R90C 16.1, 6 GAP 16.5, 7 R90C 17.0, 8 L90C 17.8, 9 L90C 18.3, 10 R90C 19.1

Gorseller:
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-cw_kart.png
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-cw_donusler.png
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-cw_genel.png
- docs/analiz/sim_disli_20sn/2026-11-27-sim-disli-20sn-cw_yon.png
