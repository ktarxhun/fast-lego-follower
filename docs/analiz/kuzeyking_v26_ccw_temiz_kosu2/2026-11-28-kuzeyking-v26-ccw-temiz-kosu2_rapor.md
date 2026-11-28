# Kosu analizi: 2026-11-28-kuzeyking-v26-ccw-temiz-kosu2

Kaynak: YOGUN bellek kaydi (2385 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 26.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 25.11 sn.
Son durum: DUR. Donus 32 (kose 30, duzlukte duzeltme 1, kavsakta 1, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 8.9 sn. Ani teker komut degisimi 124 (4.8/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.9 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 16.4 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 17 X, 20.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 13 X, 22.7 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  772 |  3.3 /  1.0 |  6.6 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  764 |  2.5 /  0.8 |  2.9 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  707 |  6.3 /  1.9 |  8.7 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  597 |  8.9 /  3.2 |  6.9 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  744 |  4.3 /  1.3 |  0.0 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  727 |  6.5 /  2.5 |  5.2 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  654 |  8.4 /  3.0 |  7.4 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  679 |  7.3 /  2.8 |  9.4 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  689 |  7.7 /  2.8 |  5.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  725 |  3.4 /  1.1 |  4.6 | 4 |  89% | 1
24 L90C  -> 23 X     |  280 |  745 |  4.5 /  1.3 |  6.5 | 2 |  90% | 1
23 X     -> 22 R90C  |  452 |  740 |  2.0 /  0.6 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  733 |  5.4 /  1.4 |  7.8 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  716 |  5.4 /  1.8 |  5.2 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  771 |  1.2 /  0.4 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  725 |  3.5 /  1.2 |  6.8 | 2 |  89% | 0
13 X     -> 12 L90S  |  388 |  746 |  2.1 /  0.7 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  738 |  7.1 /  1.7 |  5.2 | 0 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  746 | 11.6 /  2.5 |  1.3 | 0 |  84% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.28 | SOL |  +66 |  303 | 10 L90C (+0) | kose | 24/79/78/84
  2.44 | SAG |  -66 |  276 | 9 R90C (-17) | kose | 96/90/65/18
  3.08 | SAG |  -84 |  385 | 8 R90C (-49) | kose | 98/88/84/30
  4.33 | SOL |  +70 |  278 | 7 L90C (-17) | kose | 1/86/93/89
  5.42 | SOL |  +74 |  305 | 5 L90C (-25) | kose | 19/19/80/84
  6.03 | SOL |  +46 |  215 | 4 L60S (-69) | kose | 24/31/74/88
  6.78 | SAG |  -46 |  239 | 3 R60S (-24) | kose | 89/66/74/10
  7.42 | SAG |  -86 |  390 | 2 R90S (-42) | kose | 98/88/59/9
  8.12 | SOL |  +85 |  364 | 1 L90S (-44) | kose | 0/54/86/88
  9.28 | SOL | +130 |  496 | 34 L90S (-39) | kose | 2/80/70/87
 10.21 | SAG |  -87 |  388 | 32 R90S (-49) | kose | 94/85/47/6
 11.00 | SOL |  +82 |  337 | 31 L90S (-27) | kose | 10/59/92/89
 11.67 | SAG |  -96 |  434 | 30 R90S (-50) | kose | 98/86/46/2
 12.58 | SOL |  +30 |  155 | 29 L45S (-22) | kose | 33/59/86/90
 13.15 | SOL |  +86 |  365 | 28 L90S (-34) | kose | 1/78/81/88
 13.77 | SOL |   +0 |    7 | 28 L90S (+215) | kose | 30/79/79/72
 14.33 | SOL |  +72 |  291 | 26 L90C (-7) | kose | 0/63/96/91
 14.98 | SOL |  +64 |  264 | 25 L90C (+1) | kose | 6/18/90/91
 15.62 | SOL |  +61 |  240 | 24 L90C (-2) | kose | 4/70/84/85
 16.26 | SOL |   +0 |    5 | 24 L90C (+283) | kose | 3/57/55/39
 16.77 | SAG |  -65 |  282 | 22 R90C (-16) | kose | 91/95/91/2
 17.39 | SOL |  +62 |  261 | 21 L90C (-24) | kose | 16/35/90/90
 17.88 | SOL |  +60 |  245 | 20 L90C (-47) | kose | 18/80/90/87
 18.87 | SOL |  +81 |  342 | 19 L90S (-42) | kose | 27/77/70/85
 19.63 | SAG |  -84 |  376 | 18 R90S (-46) | kose | 92/92/39/9
 20.22 | SOL |   -0 |    5 | 17 X (-98) | kavsakta | 1/77/35/48
 20.70 | SOL |  +84 |  362 | 16 L90S (-28) | kose | 20/82/72/91
 21.34 | SOL |  +80 |  348 | 15 L90S (-32) | kose | 14/76/67/66
 21.99 | SOL |  +83 |  351 | 14 L90S (-39) | kose | 10/81/88/89
 23.23 | SOL |  +85 |  373 | 12 L90S (-38) | kose | 3/29/68/85
 24.42 | SOL |  +51 |  210 | 11 L90C (+8) | kose | 30/59/94/87
 25.87 | SAG |   -1 |   49 | - | duzeltme | 89/83/80/25

## Numaralı dış sensör dönüşleri
İlk tur: 31 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.28 | Sol | 24 | 79 | Yay | S viraj sonu |
| 2 | 2.44 | Sağ | 18 | 65 | Yay | S viraj 2 |
| 3 | 3.08 | Sağ | 30 | 84 | Yay | S viraj 1 |
| 4 | 4.33 | Sol | 1 | 86 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.42 | Sol | 19 | 19 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.03 | Sol | 24 | 31 | Keskin | çapraz sonu |
| 7 | 6.78 | Sağ | 10 | 74 | Yay | çapraz başlangıcı |
| 8 | 7.42 | Sağ | 9 | 59 | Yay | iç basamak |
| 9 | 8.12 | Sol | 0 | 54 | Yay | üst kenar sonu köşesi |
| 10 | 9.28 | Sol | 2 | 80 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.21 | Sağ | 6 | 47 | Keskin | zikzak 3. köşe |
| 12 | 11.00 | Sol | 10 | 59 | Yay | zikzak 2. köşe |
| 13 | 11.67 | Sağ | 2 | 46 | Keskin | zikzak 1. köşe |
| 14 | 12.58 | Sol | 33 | 59 | Yay | zikzak girişi |
| 15 | 13.15 | Sol | 1 | 78 | Yay | sol kenar köşesi |
| 16 | 13.77 | Sol | 30 | 79 | Yay | sol kenar köşesi |
| 17 | 14.33 | Sol | 0 | 63 | Yay | yuvarlak kare 3. köşe |
| 18 | 14.98 | Sol | 6 | 18 | Keskin | yuvarlak kare 2. köşe |
| 19 | 15.62 | Sol | 4 | 70 | Yay | yuvarlak kare 1. köşe |
| 20 | 16.26 | Sol | 3 | 57 | Yay | yuvarlak kare 1. köşe |
| 21 | 16.77 | Sağ | 2 | 91 | Yay | yuvarlak kare girişi |
| 22 | 17.39 | Sol | 16 | 35 | Keskin | sol alt yuvarlak köşe 2 |
| 23 | 17.88 | Sol | 18 | 80 | Yay | sol alt yuvarlak köşe |
| 24 | 18.87 | Sol | 27 | 77 | Yay | alt basamak |
| 25 | 19.63 | Sağ | 9 | 39 | Keskin | kare çıkışı |
| 26 | 20.22 | Sol | 1 | 77 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 20.70 | Sol | 20 | 82 | Yay | sağ kare 3. köşe |
| 28 | 21.34 | Sol | 14 | 76 | Yay | sağ kare 2. köşe |
| 29 | 21.99 | Sol | 10 | 81 | Yay | sağ kare 1. köşe |
| 30 | 23.23 | Sol | 3 | 29 | Keskin | sağ kare girişi |
| 31 | 24.42 | Sol | 30 | 59 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.14 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.06 | 0.15 | Sağ | 43 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.21 | 1.23 | Sol | 60 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.25 | 1.27 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.27 | 1.28 | Sol | 24 | altı | S viraj sonu | 1.28 sn dönüş başladı (okuma 24), 66° / 303 ms |
| 1.31 | 1.36 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.33 | 1.33 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.54 | 1.54 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.73 | 1.83 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.38 | 2.40 | Sağ | 65 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.44 | 2.44 | Sağ | 18 | altı | S viraj 2 | 2.44 sn dönüş başladı (okuma 18), 66° / 276 ms |
| 2.46 | 2.47 | Sağ | 14 | altı | S viraj 2 | Yeni dönüş yok |
| 2.51 | 2.51 | Sol | 66 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.64 | 2.65 | Sağ | 17 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.68 | 2.69 | Sağ | 27 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.08 | 3.08 | Sağ | 30 | altı | S viraj 1 | 3.08 sn dönüş başladı (okuma 30), 84° / 385 ms |
| 3.10 | 3.11 | Sağ | 18 | altı | S viraj 1 | Yeni dönüş yok |
| 3.40 | 3.40 | Sağ | 19 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.42 | 3.43 | Sağ | 9 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.33 | 4.33 | Sol | 37 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.34 | 4.35 | Sol | 11 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.53 | 4.54 | Sol | 36 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.57 | 4.57 | Sol | 28 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.35 | 5.39 | Sol | 62 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.41 | 5.42 | Sol | 19 | altı | sağ üst yuvarlak köşe | 5.42 sn dönüş başladı (okuma 19), 74° / 305 ms |
| 5.44 | 5.44 | Sol | 34 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.66 | 5.66 | Sol | 43 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.69 | 5.69 | Sol | 31 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.02 | 6.03 | Sol | 24 | altı | çapraz sonu | 6.03 sn dönüş başladı (okuma 24), 46° / 215 ms, keskin köşe |
| 6.06 | 6.08 | Sol | 12 | altı | çapraz sonu | Yeni dönüş yok |
| 6.14 | 6.17 | Sol | 11 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.20 | 6.20 | Sol | 42 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.78 | 6.78 | Sağ | 10 | altı | çapraz başlangıcı | 6.78 sn dönüş başladı (okuma 10), 46° / 239 ms, keskin köşe |
| 6.81 | 6.84 | Sağ | 33 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.93 | 6.93 | Sağ | 53 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.96 | 6.97 | Sağ | 18 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.42 | 7.42 | Sağ | 9 | altı | iç basamak | 7.42 sn dönüş başladı (okuma 9), 86° / 390 ms, keskin köşe |
| 7.45 | 7.45 | Sağ | 57 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.73 | 7.74 | Sağ | 24 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.76 | 7.78 | Sağ | 15 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.14 | 8.15 | Sol | 13 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.42 | 8.42 | Sol | 45 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.45 | 8.45 | Sol | 53 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.21 | 9.22 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.27 | 9.27 | Sol | 56 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.29 | 9.29 | Sol | 59 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.57 | 9.57 | Sol | 74 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.70 | 9.71 | Sol | 9 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.74 | 9.74 | Sol | 33 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.13 | 10.16 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.23 | 10.23 | Sağ | 55 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.52 | 10.52 | Sağ | 49 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.55 | 10.55 | Sağ | 36 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.99 | 11.00 | Sol | 10 | altı | zikzak 2. köşe | 11.00 sn dönüş başladı (okuma 10), 82° / 337 ms, keskin köşe |
| 11.02 | 11.02 | Sol | 47 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.30 | 11.30 | Sol | 58 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.58 | 11.61 | Sağ | 55 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.66 | 11.66 | Sağ | 50 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.69 | 11.69 | Sağ | 57 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.01 | 12.01 | Sağ | 32 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.04 | 12.04 | Sağ | 48 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.22 | 12.22 | Sol | 65 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.34 | 12.35 | Sağ | 73 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.42 | 12.49 | Sağ | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.42 | 12.50 | Sol | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.56 | 12.59 | Sol | 18 | altı | zikzak girişi | 12.58 sn dönüş başladı (okuma 33), 30° / 155 ms, keskin köşe |
| 12.67 | 12.69 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.09 | 13.11 | Sol | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.14 | 13.14 | Sol | 46 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.16 | 13.16 | Sol | 23 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.46 | 13.46 | Sol | 36 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.76 | 13.77 | Sağ | 10 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.77 | 13.77 | Sol | 30 | altı | sol kenar köşesi | 13.77 sn dönüş başladı (okuma 30), 0° / 7 ms, keskin köşe |
| 13.79 | 13.79 | Sol | 32 | altı | sol kenar köşesi sonrası | Kavşak |
| 13.80 | 13.80 | Sağ | 58 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.32 | 14.32 | Sol | 42 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.34 | 14.34 | Sol | 22 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.55 | 14.58 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.90 | 14.91 | Sol | 72 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.98 | 14.98 | Sol | 56 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.00 | 15.00 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.04 | 15.04 | Sağ | 62 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.18 | 15.18 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.20 | 15.21 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.55 | 15.59 | Sol | 66 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.62 | 15.62 | Sol | 40 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.64 | 15.65 | Sol | 18 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.65 | 15.68 | Sağ | 60 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.78 | 15.80 | Sol | 17 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.83 | 15.83 | Sol | 69 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.26 | 16.26 | Sol | 50 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.26 | 16.26 | Sağ | 39 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 16.28 | 16.28 | Sağ | 25 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.28 | 16.28 | Sol | 70 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.70 | 16.73 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 16.76 | 16.76 | Sağ | 37 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.79 | 16.80 | Sağ | 35 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.98 | 16.99 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.02 | 17.02 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.38 | 17.39 | Sol | 16 | altı | sol alt yuvarlak köşe 2 | 17.39 sn dönüş başladı (okuma 16), 62° / 261 ms |
| 17.41 | 17.42 | Sol | 28 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.57 | 17.58 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.86 | 17.88 | Sol | 18 | altı | sol alt yuvarlak köşe | 17.88 sn dönüş başladı (okuma 18), 60° / 245 ms |
| 17.92 | 17.93 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.04 | 18.06 | Sol | 22 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.10 | 18.11 | Sol | 29 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.87 | 18.87 | Sol | 27 | altı | alt basamak | 18.87 sn dönüş başladı (okuma 27), 81° / 342 ms, keskin köşe |
| 18.89 | 18.89 | Sol | 19 | altı | alt basamak | Yeni dönüş yok |
| 19.14 | 19.15 | Sol | 13 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.17 | 19.17 | Sol | 22 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.63 | 19.63 | Sağ | 9 | altı | kare çıkışı | 19.63 sn dönüş başladı (okuma 9), 84° / 376 ms, keskin köşe |
| 19.65 | 19.65 | Sağ | 57 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.94 | 19.94 | Sağ | 25 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.96 | 19.97 | Sağ | 13 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.21 | 20.21 | Sol | 49 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.21 | 20.22 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.23 | 20.23 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.25 | 20.25 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.29 | 20.32 | Sağ | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.70 | 20.70 | Sol | 20 | altı | sağ kare 3. köşe | 20.70 sn dönüş başladı (okuma 20), 84° / 362 ms, keskin köşe |
| 20.73 | 20.73 | Sol | 44 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.00 | 21.00 | Sol | 31 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.03 | 21.03 | Sol | 68 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.32 | 21.35 | Sağ | 66 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.34 | 21.34 | Sol | 14 | altı | sağ kare 2. köşe | 21.34 sn dönüş başladı (okuma 14), 80° / 348 ms, keskin köşe |
| 21.36 | 21.36 | Sol | 41 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.65 | 21.65 | Sol | 36 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.98 | 21.99 | Sol | 10 | altı | sağ kare 1. köşe | 21.99 sn dönüş başladı (okuma 10), 83° / 351 ms, keskin köşe |
| 22.01 | 22.01 | Sol | 45 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 22.28 | 22.28 | Sol | 53 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.61 | 22.62 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.62 | 22.62 | Sağ | 30 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.64 | 22.64 | Sağ | 34 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.64 | 22.64 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.68 | 22.70 | Sol | 51 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.22 | 23.22 | Sol | 57 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.24 | 23.25 | Sol | 11 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.54 | 23.54 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.37 | 24.38 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.41 | 24.42 | Sol | 30 | altı | sağ alt yuvarlak köşe | 24.42 sn dönüş başladı (okuma 30), 51° / 210 ms |
| 24.45 | 24.48 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.53 | 24.56 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.59 | 24.61 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.77 | 24.77 | Sağ | 74 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.85 | 26.05 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 25.87 sn dönüş başladı (okuma 25), 1° / 49 ms |
| 25.90 | 25.95 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.4, 6 GAP 4.9, 5 L90C 5.5, 4 L60S 6.1, 3 R60S 6.8, 2 R90S 7.5, 1 L90S 8.2, 34 L90S 9.3, 33 L45S 9.7, 32 R90S 10.3, 31 L90S 11.0, 30 R90S 11.8, 29 L45S 12.6, 28 L90S 13.2, 27 X 14.0, 26 L90C 14.3, 25 L90C 15.0, 24 L90C 15.6, 23 X 16.5, 22 R90C 16.8, 21 L90C 17.4, 20 L90C 18.0, 19 L90S 18.9, 18 R90S 19.7, 17 X 20.4, 16 L90S 20.7, 15 L90S 21.4, 14 L90S 22.1, 13 X 22.8, 12 L90S 23.3, 11 L90C 24.4

Gorseller:
- docs/analiz/kuzeyking_v26_ccw_temiz_kosu2/2026-11-28-kuzeyking-v26-ccw-temiz-kosu2_kart.png
- docs/analiz/kuzeyking_v26_ccw_temiz_kosu2/2026-11-28-kuzeyking-v26-ccw-temiz-kosu2_donusler.png
- docs/analiz/kuzeyking_v26_ccw_temiz_kosu2/2026-11-28-kuzeyking-v26-ccw-temiz-kosu2_genel.png
- docs/analiz/kuzeyking_v26_ccw_temiz_kosu2/2026-11-28-kuzeyking-v26-ccw-temiz-kosu2_yon.png
