# Kosu analizi: 2026-11-27-sim-kuzeyking-hiz-cw-8400

Kaynak: YOGUN bellek kaydi (2203 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 21.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 21.38 sn.
Son durum: T. Donus 32 (kose 30, duzlukte duzeltme 2, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 6.6 sn. Ani teker komut degisimi 149 (6.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 2.6 sn: K algisi yok, donus -, yon degisimi +9 -> duz gecti
- eleman 17 X, 4.5 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 8.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 27 X, 10.3 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  816 |  8.1 /  2.9 |  3.3 | 1 | 100% | 0
12 R90S  -> 13 X     |  388 |  689 | 15.6 /  5.9 |  3.9 | 2 |  90% | 1
13 X     -> 14 R90S  |  288 |  744 |  2.6 /  0.9 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  594 |  9.2 /  3.7 |  8.8 | 1 |  76% | 1
18 L90S  -> 19 R90S  |  340 |  706 |  7.8 /  2.7 |  6.2 | 1 |  83% | 1
19 R90S  -> 20 R90C  |  540 |  750 | 13.5 /  5.1 |  2.8 | 2 | 100% | 0
22 L90C  -> 23 X     |  452 |  816 |  4.8 /  1.3 |  0.0 | 1 |  88% | 0
23 X     -> 24 R90C  |  280 |  856 |  1.5 /  0.5 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  757 |  4.2 /  1.4 | 18.9 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  759 |  8.7 /  2.8 |  7.8 | 0 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  708 |  5.3 /  1.7 |  0.0 | 1 |  91% | 1
31 R90S  -> 32 L90S  |  316 |  721 |  5.1 /  1.7 |  0.0 | 1 |  86% | 1
32 L90S  -> 33 R45S  |  324 |  723 |  8.7 /  3.1 |  5.8 | 1 |  96% | 1
34 R90S  ->  1 R90S  |  616 |  839 |  6.9 /  1.7 |  0.0 | 0 |  93% | 1
 1 R90S  ->  2 L90S  |  316 |  689 |  4.5 /  1.3 | 14.1 | 2 |  91% | 1
 3 L60S  ->  4 R60S  |  396 |  810 |  6.8 /  2.1 |  5.9 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  831 |  5.7 /  1.5 |  3.8 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  795 |  4.1 /  1.1 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  860 |  5.3 /  1.2 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.86 | SAG |  -58 |  256 | 11 R90C (+5) | kose | 90/90/57/9
  1.75 | SAG |  -59 |  256 | 12 R90S (-40) | kose | 90/61/90/10
  2.40 | SAG |   -1 |   10 | - | duzeltme | 90/90/0/10
  2.87 | SAG |  -52 |  214 | 14 R90S (-26) | kose | 90/90/79/10
  3.35 | SAG |  -66 |  268 | 14 R90S (+165) | kose | 90/90/10/10
  3.84 | SAG |  -62 |  264 | 15 R90S (+152) | kose | 90/79/90/10
  4.34 | SAG |   -1 |   32 | 16 R90S (+155) | kose | 90/90/54/10
  4.73 | SOL |  +54 |  252 | 18 L90S (-38) | kose | 10/79/28/90
  5.39 | SAG |  -53 |  258 | 19 R90S (-134) | kose | 90/10/79/21
  6.38 | SAG |  -58 |  264 | 20 R90C (-31) | kose | 90/90/66/13
  6.77 | SAG |  -49 |  200 | 21 R90C (-74) | kose | 90/90/7/9
  7.35 | SOL |  +41 |  200 | 22 L90C (-103) | kose | 10/23/90/90
  8.55 | SAG |  -60 |  264 | 24 R90C (-14) | kose | 90/90/57/14
  9.02 | SAG |  -47 |  198 | 25 R90C (-67) | kose | 90/90/10/20
  9.55 | SAG |  -44 |  182 | 26 R90C (-138) | kose | 90/90/43/18
 10.02 | SAG |   -4 |   32 | 26 R90C (+146) | kose | 90/90/0/19
 10.62 | SAG |  -52 |  228 | 28 R90S (-28) | kose | 90/36/86/10
 11.05 | SAG |  -23 |  124 | 29 R45S (-115) | kose | 90/90/25/15
 11.59 | SOL |  +57 |  256 | 30 L90S (-44) | kose | 15/90/90/90
 12.23 | SAG |  -51 |  250 | 31 R90S (-116) | kose | 90/0/62/11
 12.85 | SOL |  +51 |  250 | 32 L90S (-121) | kose | 10/57/2/90
 13.55 | SAG |  -25 |  150 | 33 R45S (-68) | kose | 90/90/90/6
 13.80 | SAG |  -49 |  214 | 33 R45S (+82) | kose | 90/87/90/12
 14.75 | SAG |  -62 |  262 | - | duzeltme | 90/90/88/6
 15.40 | SOL |  +50 |  246 | 2 L90S (-116) | kose | 10/54/0/90
 15.88 | SOL |  +32 |  164 | 3 L60S (-130) | kose | 19/0/90/90
 16.57 | SAG |  -29 |  148 | 4 R60S (-47) | kose | 90/90/0/9
 17.04 | SAG |  -59 |  260 | 5 R90C (-50) | kose | 90/90/55/19
 18.12 | SAG |  -56 |  252 | 7 R90C (-19) | kose | 90/90/73/17
 18.99 | SOL |  +59 |  264 | 8 L90C (-8) | kose | 20/47/90/90
 19.43 | SOL |  +46 |  192 | 9 L90C (-64) | kose | 15/7/90/90
 20.30 | SAG |  -52 |  232 | 10 R90C (-5) | kose | 90/90/55/11

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.86 | Sağ | 9 | 57 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.75 | Sağ | 10 | 90 | Yay | sağ kare girişi |
| 3 | 2.40 | Sağ | 10 | 0 | Keskin | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası |
| 4 | 2.87 | Sağ | 10 | 79 | Yay | sağ kare 1. köşe |
| 5 | 3.35 | Sağ | 10 | 10 | Keskin | sağ kare 1. köşe |
| 6 | 3.84 | Sağ | 10 | 90 | Yay | sağ kare 2. köşe |
| 7 | 4.34 | Sağ | 10 | 54 | Yay | sağ kare 3. köşe |
| 8 | 4.73 | Sol | 10 | 79 | Yay | kare çıkışı |
| 9 | 5.39 | Sağ | 21 | 79 | Yay | alt basamak |
| 10 | 6.38 | Sağ | 13 | 66 | Yay | sol alt yuvarlak köşe |
| 11 | 6.77 | Sağ | 9 | 7 | Keskin | sol alt yuvarlak köşe 2 |
| 12 | 7.35 | Sol | 10 | 23 | Keskin | yuvarlak kare girişi |
| 13 | 8.55 | Sağ | 14 | 57 | Yay | yuvarlak kare 1. köşe |
| 14 | 9.02 | Sağ | 20 | 10 | Keskin | yuvarlak kare 2. köşe |
| 15 | 9.55 | Sağ | 18 | 43 | Keskin | yuvarlak kare 3. köşe |
| 16 | 10.02 | Sağ | 19 | 0 | Keskin | yuvarlak kare 3. köşe |
| 17 | 10.62 | Sağ | 10 | 86 | Yay | sol kenar köşesi |
| 18 | 11.05 | Sağ | 15 | 25 | Keskin | zikzak girişi |
| 19 | 11.59 | Sol | 15 | 90 | Yay | zikzak 1. köşe |
| 20 | 12.23 | Sağ | 11 | 62 | Yay | zikzak 2. köşe |
| 21 | 12.85 | Sol | 10 | 57 | Yay | zikzak 3. köşe |
| 22 | 13.55 | Sağ | 6 | 90 | Yay | zikzak çıkışı |
| 23 | 13.80 | Sağ | 12 | 90 | Yay | zikzak çıkışı |
| 24 | 14.75 | Sağ | 6 | 88 | Yay | sol üst köşe (bitişten önce) ile üst kenar sonu köşesi arası |
| 25 | 15.40 | Sol | 10 | 54 | Yay | iç basamak |
| 26 | 15.88 | Sol | 19 | 0 | Keskin | çapraz başlangıcı |
| 27 | 16.57 | Sağ | 9 | 0 | Keskin | çapraz sonu |
| 28 | 17.04 | Sağ | 19 | 55 | Yay | sağ üst yuvarlak köşe |
| 29 | 18.12 | Sağ | 17 | 73 | Yay | kesikli bölümün alt köşesi |
| 30 | 18.99 | Sol | 20 | 47 | Keskin | S viraj 1 |
| 31 | 19.43 | Sol | 15 | 7 | Keskin | S viraj 2 |
| 32 | 20.30 | Sağ | 11 | 55 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.86 | 0.86 | Sağ | 9 | altı | sağ alt yuvarlak köşe | 0.86 sn dönüş başladı (okuma 9), 58° / 256 ms |
| 0.90 | 0.94 | Sağ | 17 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.00 | 1.02 | Sağ | 25 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.08 | 1.09 | Sağ | 10 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.74 | 1.75 | Sağ | 10 | altı | sağ kare girişi | 1.75 sn dönüş başladı (okuma 10), 59° / 256 ms, keskin köşe |
| 1.77 | 1.77 | Sağ | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 1.94 | 1.94 | Sağ | 53 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.98 | 1.98 | Sağ | 28 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.39 | 2.40 | Sağ | 10 | altı | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | 2.40 sn dönüş başladı (okuma 10), 1° / 10 ms |
| 2.41 | 2.41 | Sol | 47 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.43 | 2.43 | Sağ | 36 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.44 | 2.44 | Sol | 68 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.87 | 2.87 | Sağ | 10 | altı | sağ kare 1. köşe | 2.87 sn dönüş başladı (okuma 10), 52° / 214 ms, keskin köşe |
| 2.90 | 2.90 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.02 | 3.02 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.07 | 3.07 | Sağ | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.35 | 3.35 | Sağ | 10 | altı | sağ kare 1. köşe | 3.35 sn dönüş başladı (okuma 10), 66° / 268 ms, keskin köşe |
| 3.38 | 3.38 | Sağ | 53 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 3.55 | 3.56 | Sağ | 10 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.59 | 3.59 | Sağ | 10 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.83 | 3.84 | Sağ | 10 | altı | sağ kare 2. köşe | 3.84 sn dönüş başladı (okuma 10), 62° / 264 ms, keskin köşe |
| 3.87 | 3.87 | Sağ | 53 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.04 | 4.04 | Sağ | 53 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.08 | 4.08 | Sağ | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.34 | 4.34 | Sağ | 10 | altı | sağ kare 3. köşe | 4.34 sn dönüş başladı (okuma 10), 1° / 32 ms, keskin köşe |
| 4.37 | 4.37 | Sağ | 36 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.37 | 4.37 | Sol | 28 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.40 | 4.40 | Sol | 54 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.73 | 4.73 | Sol | 10 | altı | kare çıkışı | 4.73 sn dönüş başladı (okuma 10), 54° / 252 ms, keskin köşe |
| 4.75 | 4.75 | Sol | 10 | altı | kare çıkışı | Yeni dönüş yok |
| 4.92 | 4.92 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.96 | 4.96 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.39 | 5.39 | Sağ | 21 | altı | alt basamak | 5.39 sn dönüş başladı (okuma 21), 53° / 258 ms, keskin köşe |
| 5.42 | 5.42 | Sağ | 58 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 5.58 | 5.59 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.62 | 5.62 | Sağ | 10 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.38 | 6.38 | Sağ | 13 | altı | sol alt yuvarlak köşe | 6.38 sn dönüş başladı (okuma 13), 58° / 264 ms |
| 6.42 | 6.55 | Sağ | 9 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 6.61 | 6.62 | Sağ | 10 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.76 | 6.77 | Sağ | 9 | altı | sol alt yuvarlak köşe 2 | 6.77 sn dönüş başladı (okuma 9), 49° / 200 ms |
| 6.95 | 6.96 | Sağ | 9 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.35 | 7.35 | Sol | 10 | altı | yuvarlak kare girişi | 7.35 sn dönüş başladı (okuma 10), 41° / 200 ms |
| 7.38 | 7.39 | Sol | 20 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 7.47 | 7.48 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.53 | 7.53 | Sol | 22 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.10 | 8.10 | Sol | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 8.12 | 8.12 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.12 | 8.12 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.55 | 8.55 | Sağ | 14 | altı | yuvarlak kare 1. köşe | 8.55 sn dönüş başladı (okuma 14), 60° / 264 ms |
| 8.58 | 8.62 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.71 | 8.72 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.78 | 8.78 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.02 | 9.02 | Sağ | 20 | altı | yuvarlak kare 2. köşe | 9.02 sn dönüş başladı (okuma 20), 47° / 198 ms |
| 9.08 | 9.14 | Sağ | 9 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.20 | 9.20 | Sağ | 10 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.54 | 9.55 | Sağ | 18 | altı | yuvarlak kare 3. köşe | 9.55 sn dönüş başladı (okuma 18), 44° / 182 ms |
| 9.72 | 9.72 | Sağ | 36 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.01 | 10.02 | Sağ | 19 | altı | yuvarlak kare 3. köşe | 10.02 sn dönüş başladı (okuma 19), 4° / 32 ms |
| 10.05 | 10.05 | Sağ | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.05 | 10.05 | Sol | 44 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.08 | 10.08 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 10.62 | 10.62 | Sağ | 10 | altı | sol kenar köşesi | 10.62 sn dönüş başladı (okuma 10), 52° / 228 ms, keskin köşe |
| 10.65 | 10.65 | Sağ | 53 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 10.78 | 10.79 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.83 | 10.83 | Sağ | 61 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.05 | 11.05 | Sağ | 15 | altı | zikzak girişi | 11.05 sn dönüş başladı (okuma 15), 23° / 124 ms, keskin köşe |
| 11.14 | 11.14 | Sağ | 31 | altı | zikzak girişi | Yeni dönüş yok |
| 11.59 | 11.59 | Sol | 15 | altı | zikzak 1. köşe | 11.59 sn dönüş başladı (okuma 15), 57° / 256 ms, keskin köşe |
| 11.62 | 11.62 | Sol | 63 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.78 | 11.78 | Sol | 63 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.82 | 11.82 | Sol | 15 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.23 | 12.23 | Sağ | 11 | altı | zikzak 2. köşe | 12.23 sn dönüş başladı (okuma 11), 51° / 250 ms, keskin köşe |
| 12.25 | 12.25 | Sağ | 11 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.41 | 12.42 | Sağ | 25 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.46 | 12.46 | Sağ | 62 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.85 | 12.85 | Sol | 10 | altı | zikzak 3. köşe | 12.85 sn dönüş başladı (okuma 10), 51° / 250 ms, keskin köşe |
| 12.88 | 12.88 | Sol | 71 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 13.03 | 13.04 | Sol | 18 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.08 | 13.08 | Sol | 59 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.54 | 13.54 | Sağ | 70 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 13.65 | 13.66 | Sağ | 10 | altı | zikzak 3. köşe ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 13.80 | 13.80 | Sağ | 12 | altı | zikzak çıkışı | 13.80 sn dönüş başladı (okuma 12), 49° / 214 ms, keskin köşe |
| 13.84 | 13.85 | Sağ | 10 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.94 | 13.95 | Sağ | 28 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.00 | 14.01 | Sağ | 25 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.77 | 14.77 | Sağ | 19 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 14.95 | 14.95 | Sağ | 37 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 14.99 | 14.99 | Sağ | 70 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.40 | 15.40 | Sol | 10 | altı | iç basamak | 15.40 sn dönüş başladı (okuma 10), 50° / 246 ms, keskin köşe |
| 15.43 | 15.43 | Sol | 64 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 15.58 | 15.58 | Sol | 32 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.62 | 15.62 | Sol | 28 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.87 | 15.88 | Sol | 19 | altı | çapraz başlangıcı | 15.88 sn dönüş başladı (okuma 19), 32° / 164 ms, keskin köşe |
| 15.92 | 15.97 | Sol | 9 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 16.02 | 16.02 | Sol | 18 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 16.57 | 16.57 | Sağ | 9 | altı | çapraz sonu | 16.57 sn dönüş başladı (okuma 9), 29° / 148 ms, keskin köşe |
| 16.61 | 16.63 | Sağ | 9 | altı | çapraz sonu | Yeni dönüş yok |
| 16.69 | 16.69 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 17.04 | 17.04 | Sağ | 19 | altı | sağ üst yuvarlak köşe | 17.04 sn dönüş başladı (okuma 19), 59° / 260 ms |
| 17.10 | 17.20 | Sağ | 12 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 17.27 | 17.28 | Sağ | 22 | altı | kesikli bölüm | Yeni dönüş yok |
| 18.12 | 18.12 | Sağ | 17 | altı | kesikli bölümün alt köşesi | 18.12 sn dönüş başladı (okuma 17), 56° / 252 ms |
| 18.17 | 18.27 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 18.34 | 18.35 | Sağ | 9 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 18.98 | 18.99 | Sol | 20 | altı | S viraj 1 | 18.99 sn dönüş başladı (okuma 20), 59° / 264 ms |
| 19.03 | 19.06 | Sol | 25 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.14 | 19.16 | Sol | 28 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.22 | 19.22 | Sol | 25 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.42 | 19.43 | Sol | 15 | altı | S viraj 2 | 19.43 sn dönüş başladı (okuma 15), 46° / 192 ms |
| 19.50 | 19.54 | Sol | 9 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 19.61 | 19.61 | Sol | 36 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 20.30 | 20.30 | Sağ | 11 | altı | S viraj sonu | 20.30 sn dönüş başladı (okuma 11), 52° / 232 ms |
| 20.35 | 20.44 | Sağ | 8 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.50 | 20.50 | Sağ | 28 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.7, 12 R90S 1.8, 13 X 2.7, 14 R90S 2.9, 15 R90S 3.4, 16 R90S 3.9, 17 X 4.5, 18 L90S 4.8, 19 R90S 5.5, 20 R90C 6.4, 21 R90C 6.8, 22 L90C 7.4, 23 X 8.2, 24 R90C 8.6, 25 R90C 9.1, 26 R90C 9.6, 27 X 10.4, 28 R90S 10.7, 29 R45S 11.2, 30 L90S 11.7, 31 R90S 12.3, 32 L90S 12.9, 33 R45S 13.6, 34 R90S 13.9, 1 R90S 14.8, 2 L90S 15.5, 3 L60S 16.0, 4 R60S 16.6, 5 R90C 17.1, 6 GAP 17.6, 7 R90C 18.2, 8 L90C 19.0, 9 L90C 19.5, 10 R90C 20.3

Gorseller:
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8400_kart.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8400_donusler.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8400_genel.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-cw-8400_yon.png
