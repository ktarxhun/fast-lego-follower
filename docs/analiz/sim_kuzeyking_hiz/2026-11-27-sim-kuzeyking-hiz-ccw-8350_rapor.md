# Kosu analizi: 2026-11-27-sim-kuzeyking-hiz-ccw-8350

Kaynak: YOGUN bellek kaydi (2221 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 21.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: 21.52 sn.
Son durum: T. Donus 32 (kose 32, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 7.7 sn. Ani teker komut degisimi 146 (6.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 11.7 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 13.8 sn: K algisi yok, donus -, yon degisimi -4 -> duz gecti
- eleman 17 X, 17.4 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 13 X, 19.5 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  794 |  4.2 /  1.3 |  0.0 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  800 |  2.5 /  0.8 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  804 |  7.4 /  2.3 |  5.0 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  757 |  2.7 /  0.9 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  800 |  7.9 /  3.0 |  2.6 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  757 |  5.7 /  1.9 | 18.9 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  743 |  2.8 /  0.9 |  0.0 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  773 |  3.1 /  0.9 |  0.0 | 1 |  89% | 1
30 R90S  -> 29 L45S  |  324 |  715 |  2.5 /  0.9 |  0.0 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  737 |  7.6 /  2.5 |  5.7 | 1 |  85% | 1
24 L90C  -> 23 X     |  280 |  704 |  7.9 /  2.4 | 13.2 | 1 |  83% | 1
23 X     -> 22 R90C  |  452 |  764 |  7.1 /  2.1 |  9.3 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  761 |  7.5 /  2.5 |  8.5 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  742 |  1.6 /  0.5 |  0.0 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  757 |  7.1 /  2.5 |  6.3 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  694 |  4.7 /  1.7 |  6.2 | 1 |  84% | 1
13 X     -> 12 L90S  |  388 |  811 |  4.9 /  1.6 |  6.8 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  729 | 10.1 /  3.5 |  3.3 | 2 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  846 |  4.8 /  1.5 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.31 | SOL |  +64 |  302 | 10 L90C (-8) | kose | 20/46/90/90
  2.20 | SAG |  -64 |  304 | 9 R90C (-44) | kose | 90/90/52/19
  2.67 | SAG |  -51 |  230 | 8 R90C (-68) | kose | 90/90/2/19
  3.55 | SOL |  +59 |  278 | 7 L90C (-15) | kose | 19/48/90/90
  4.60 | SOL |  +52 |  244 | 5 L90C (-13) | kose | 15/38/90/90
  5.15 | SOL |  +33 |  166 | 4 L60S (-111) | kose | 7/0/90/90
  5.83 | SAG |  -32 |  170 | 3 R60S (-32) | kose | 90/90/0/10
  6.24 | SAG |  -73 |  338 | 2 R90S (-120) | kose | 90/89/90/19
  6.83 | SOL |  +61 |  282 | 1 L90S (-32) | kose | 14/22/90/90
  7.83 | SOL |  +89 |  408 | 34 L90S (-32) | kose | 13/90/79/90
  8.73 | SAG |  -71 |  342 | 32 R90S (-38) | kose | 90/90/61/7
  9.34 | SOL |  +57 |  260 | 31 L90S (-22) | kose | 11/50/90/90
  9.94 | SAG |  -60 |  288 | 30 R90S (-124) | kose | 90/42/74/14
 10.65 | SOL |  +22 |  140 | 29 L45S (-18) | kose | 10/90/90/90
 10.96 | SOL |  +59 |  278 | 28 L90S (-97) | kose | 10/90/54/90
 11.54 | SOL |   +0 |   14 | 28 L90S (+217) | kose | 19/54/90/90
 11.96 | SOL |  +64 |  302 | 26 L90C (-19) | kose | 14/63/90/90
 12.53 | SOL |  +53 |  246 | 25 L90C (-63) | kose | 20/18/90/90
 13.00 | SOL |  +55 |  242 | 24 L90C (-105) | kose | 20/23/90/90
 13.58 | SOL |   +0 |    6 | 24 L90C (+229) | kose | 10/44/90/90
 14.33 | SAG |  -57 |  266 | 22 R90C (-3) | kose | 90/90/47/17
 14.90 | SOL |  +53 |  258 | 21 L90C (-3) | kose | 12/73/90/90
 15.28 | SOL |  +55 |  242 | 20 L90C (-80) | kose | 18/12/90/90
 16.26 | SOL |  +68 |  306 | 19 L90S (-33) | kose | 10/10/90/90
 16.90 | SAG |  -59 |  274 | 18 R90S (-22) | kose | 90/86/79/10
 17.27 | SAG |   -3 |   24 | 18 R90S (+82) | kose | 90/79/90/10
 17.76 | SOL |  +60 |  280 | 16 L90S (-22) | kose | 10/79/90/90
 18.32 | SOL |  +76 |  360 | 15 L90S (-108) | kose | 10/86/90/90
 18.82 | SOL |  +63 |  274 | 15 L90S (+154) | kose | 10/86/90/90
 19.32 | SOL |   +0 |   14 | 14 L90S (+168) | kose | 10/90/86/90
 19.89 | SOL |  +65 |  306 | 12 L90S (-34) | kose | 10/90/54/90
 20.86 | SOL |  +51 |  242 | 11 L90C (-3) | kose | 13/39/90/90

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 14 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.31 | Sol | 20 | 46 | Keskin | S viraj sonu |
| 2 | 2.20 | Sağ | 19 | 52 | Yay | S viraj 2 |
| 3 | 2.67 | Sağ | 19 | 2 | Keskin | S viraj 1 |
| 4 | 3.55 | Sol | 19 | 48 | Keskin | kesikli bölümün alt köşesi |
| 5 | 4.60 | Sol | 15 | 38 | Keskin | sağ üst yuvarlak köşe |
| 6 | 5.15 | Sol | 7 | 0 | Keskin | çapraz sonu |
| 7 | 5.83 | Sağ | 10 | 0 | Keskin | çapraz başlangıcı |
| 8 | 6.24 | Sağ | 19 | 90 | Yay | iç basamak |
| 9 | 6.83 | Sol | 14 | 22 | Keskin | üst kenar sonu köşesi |
| 10 | 7.83 | Sol | 13 | 90 | Yay | sol üst köşe (bitişten önce) |
| 11 | 8.73 | Sağ | 7 | 61 | Yay | zikzak 3. köşe |
| 12 | 9.34 | Sol | 11 | 50 | Yay | zikzak 2. köşe |
| 13 | 9.94 | Sağ | 14 | 74 | Yay | zikzak 1. köşe |
| 14 | 10.65 | Sol | 10 | 90 | Yay | zikzak girişi |
| 15 | 10.96 | Sol | 10 | 90 | Yay | sol kenar köşesi |
| 16 | 11.54 | Sol | 19 | 54 | Yay | sol kenar köşesi |
| 17 | 11.96 | Sol | 14 | 63 | Yay | yuvarlak kare 3. köşe |
| 18 | 12.53 | Sol | 20 | 18 | Keskin | yuvarlak kare 2. köşe |
| 19 | 13.00 | Sol | 20 | 23 | Keskin | yuvarlak kare 1. köşe |
| 20 | 13.58 | Sol | 10 | 44 | Keskin | yuvarlak kare 1. köşe |
| 21 | 14.33 | Sağ | 17 | 47 | Keskin | yuvarlak kare girişi |
| 22 | 14.90 | Sol | 12 | 73 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 15.28 | Sol | 18 | 12 | Keskin | sol alt yuvarlak köşe |
| 24 | 16.26 | Sol | 10 | 10 | Keskin | alt basamak |
| 25 | 16.90 | Sağ | 10 | 79 | Yay | kare çıkışı |
| 26 | 17.27 | Sağ | 10 | 90 | Yay | kare çıkışı |
| 27 | 17.76 | Sol | 10 | 79 | Yay | sağ kare 3. köşe |
| 28 | 18.32 | Sol | 10 | 86 | Yay | sağ kare 2. köşe |
| 29 | 18.82 | Sol | 10 | 86 | Yay | sağ kare 2. köşe |
| 30 | 19.32 | Sol | 10 | 90 | Yay | sağ kare 1. köşe |
| 31 | 19.89 | Sol | 10 | 90 | Yay | sağ kare girişi |
| 32 | 20.86 | Sol | 13 | 39 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.31 | 1.31 | Sol | 20 | altı | S viraj sonu | 1.31 sn dönüş başladı (okuma 20), 64° / 302 ms |
| 1.35 | 1.37 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.50 | 1.51 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.58 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.20 | 2.20 | Sağ | 19 | altı | S viraj 2 | 2.20 sn dönüş başladı (okuma 19), 64° / 304 ms |
| 2.24 | 2.28 | Sağ | 15 | altı | S viraj 2 | Yeni dönüş yok |
| 2.38 | 2.40 | Sağ | 28 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.46 | 2.47 | Sağ | 9 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.66 | 2.67 | Sağ | 19 | altı | S viraj 1 | 2.67 sn dönüş başladı (okuma 19), 51° / 230 ms |
| 2.75 | 2.81 | Sağ | 10 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 2.88 | 2.89 | Sağ | 21 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.55 | 3.55 | Sol | 19 | altı | kesikli bölümün alt köşesi | 3.55 sn dönüş başladı (okuma 19), 59° / 278 ms |
| 3.59 | 3.64 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.68 | 3.72 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.79 | 3.79 | Sol | 45 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.60 | 4.60 | Sol | 15 | altı | sağ üst yuvarlak köşe | 4.60 sn dönüş başladı (okuma 15), 52° / 244 ms |
| 4.64 | 4.66 | Sol | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.73 | 4.75 | Sol | 27 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.82 | 4.82 | Sol | 42 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.19 | 5.22 | Sol | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 5.29 | 5.29 | Sol | 49 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.83 | 5.83 | Sağ | 10 | altı | çapraz başlangıcı | 5.83 sn dönüş başladı (okuma 10), 32° / 170 ms, keskin köşe |
| 5.87 | 5.91 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 5.96 | 5.97 | Sağ | 10 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.24 | 6.24 | Sağ | 19 | altı | iç basamak | 6.24 sn dönüş başladı (okuma 19), 73° / 338 ms, keskin köşe |
| 6.27 | 6.27 | Sağ | 44 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 6.47 | 6.48 | Sağ | 40 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.53 | 6.53 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.83 | 6.83 | Sol | 14 | altı | üst kenar sonu köşesi | 6.83 sn dönüş başladı (okuma 14), 61° / 282 ms, keskin köşe |
| 6.86 | 6.86 | Sol | 32 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.02 | 7.03 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.08 | 7.08 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.83 | 7.83 | Sol | 13 | altı | sol üst köşe (bitişten önce) | 7.83 sn dönüş başladı (okuma 13), 89° / 408 ms, keskin köşe |
| 8.06 | 8.06 | Sol | 32 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.10 | 8.20 | Sol | 8 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.72 | 8.72 | Sağ | 71 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 8.75 | 8.76 | Sağ | 11 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 8.97 | 8.98 | Sağ | 38 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.03 | 9.03 | Sağ | 47 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.34 | 9.34 | Sol | 11 | altı | zikzak 2. köşe | 9.34 sn dönüş başladı (okuma 11), 57° / 260 ms, keskin köşe |
| 9.37 | 9.38 | Sol | 25 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 9.50 | 9.52 | Sol | 12 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.57 | 9.57 | Sol | 31 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 9.94 | 9.94 | Sağ | 14 | altı | zikzak 1. köşe | 9.94 sn dönüş başladı (okuma 14), 60° / 288 ms, keskin köşe |
| 9.97 | 9.97 | Sağ | 60 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 10.14 | 10.15 | Sağ | 9 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.19 | 10.20 | Sağ | 14 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.65 | 10.65 | Sol | 10 | altı | zikzak girişi | 10.65 sn dönüş başladı (okuma 10), 22° / 140 ms, keskin köşe |
| 10.74 | 10.74 | Sol | 36 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 10.95 | 10.96 | Sol | 10 | altı | sol kenar köşesi | 10.96 sn dönüş başladı (okuma 10), 59° / 278 ms, keskin köşe |
| 10.99 | 11.00 | Sol | 28 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.15 | 11.16 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.21 | 11.21 | Sol | 36 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.54 | 11.54 | Sol | 19 | altı | sol kenar köşesi | 11.54 sn dönüş başladı (okuma 19), 0° / 14 ms, keskin köşe |
| 11.55 | 11.55 | Sağ | 40 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.56 | 11.56 | Sol | 19 | altı | sol kenar köşesi sonrası | Kavşak |
| 11.95 | 11.96 | Sol | 14 | altı | yuvarlak kare 3. köşe | 11.96 sn dönüş başladı (okuma 14), 64° / 302 ms |
| 12.00 | 12.04 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.14 | 12.16 | Sol | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.22 | 12.23 | Sol | 14 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.53 | 12.53 | Sol | 20 | altı | yuvarlak kare 2. köşe | 12.53 sn dönüş başladı (okuma 20), 53° / 246 ms |
| 12.57 | 12.68 | Sol | 9 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 12.75 | 12.76 | Sol | 10 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.00 | 13.00 | Sol | 20 | altı | yuvarlak kare 1. köşe | 13.00 sn dönüş başladı (okuma 20), 55° / 242 ms |
| 13.09 | 13.13 | Sol | 9 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.22 | 13.23 | Sol | 9 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.58 | 13.58 | Sol | 10 | altı | yuvarlak kare 1. köşe | 13.58 sn dönüş başladı (okuma 10), 0° / 6 ms |
| 13.59 | 13.59 | Sağ | 36 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 13.61 | 13.61 | Sol | 26 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 14.33 | 14.33 | Sağ | 17 | altı | yuvarlak kare girişi | 14.33 sn dönüş başladı (okuma 17), 57° / 266 ms |
| 14.38 | 14.49 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.55 | 14.56 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 14.89 | 14.90 | Sol | 12 | altı | sol alt yuvarlak köşe 2 | 14.90 sn dönüş başladı (okuma 12), 53° / 258 ms |
| 14.95 | 15.05 | Sol | 9 | altı | yuvarlak kare girişi ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 15.12 | 15.13 | Sol | 21 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 15.28 | 15.28 | Sol | 18 | altı | sol alt yuvarlak köşe | 15.28 sn dönüş başladı (okuma 18), 55° / 242 ms |
| 15.50 | 15.51 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.26 | 16.26 | Sol | 10 | altı | alt basamak | 16.26 sn dönüş başladı (okuma 10), 68° / 306 ms, keskin köşe |
| 16.29 | 16.29 | Sol | 54 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 16.47 | 16.48 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 16.53 | 16.53 | Sol | 54 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 16.90 | 16.90 | Sağ | 10 | altı | kare çıkışı | 16.90 sn dönüş başladı (okuma 10), 59° / 274 ms, keskin köşe |
| 16.93 | 16.93 | Sağ | 53 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 17.08 | 17.09 | Sağ | 28 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.14 | 17.14 | Sağ | 27 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 17.27 | 17.27 | Sağ | 10 | altı | kare çıkışı | 17.27 sn dönüş başladı (okuma 10), 3° / 24 ms, keskin köşe |
| 17.30 | 17.30 | Sol | 36 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 17.31 | 17.32 | Sağ | 10 | altı | kare çıkışı sonrası | Kavşak |
| 17.33 | 17.33 | Sol | 54 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 17.54 | 17.62 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 17.76 | 17.76 | Sol | 10 | altı | sağ kare 3. köşe | 17.76 sn dönüş başladı (okuma 10), 60° / 280 ms, keskin köşe |
| 17.79 | 17.79 | Sol | 61 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 17.95 | 17.96 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.00 | 18.01 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 18.31 | 18.32 | Sol | 10 | altı | sağ kare 2. köşe | 18.32 sn dönüş başladı (okuma 10), 76° / 360 ms, keskin köşe |
| 18.35 | 18.35 | Sol | 61 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 18.57 | 18.58 | Sol | 10 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.62 | 18.63 | Sol | 21 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 18.82 | 18.82 | Sol | 10 | altı | sağ kare 2. köşe | 18.82 sn dönüş başladı (okuma 10), 63° / 274 ms, keskin köşe |
| 18.85 | 18.86 | Sol | 28 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 19.00 | 19.01 | Sol | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.06 | 19.06 | Sol | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.32 | 19.32 | Sol | 10 | altı | sağ kare 1. köşe | 19.32 sn dönüş başladı (okuma 10), 0° / 14 ms, keskin köşe |
| 19.33 | 19.34 | Sağ | 28 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 19.35 | 19.35 | Sol | 10 | altı | sağ kare 1. köşe sonrası | Kavşak |
| 19.37 | 19.37 | Sağ | 70 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 19.89 | 19.89 | Sol | 10 | altı | sağ kare girişi | 19.89 sn dönüş başladı (okuma 10), 65° / 306 ms, keskin köşe |
| 19.91 | 19.91 | Sol | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 20.11 | 20.12 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.16 | 20.16 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.86 | 20.86 | Sol | 13 | altı | sağ alt yuvarlak köşe | 20.86 sn dönüş başladı (okuma 13), 51° / 242 ms |
| 20.90 | 20.92 | Sol | 31 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 20.99 | 21.02 | Sol | 9 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.08 | 21.08 | Sol | 54 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.2, 8 R90C 2.7, 7 L90C 3.6, 6 GAP 4.1, 5 L90C 4.6, 4 L60S 5.2, 3 R60S 5.9, 2 R90S 6.3, 1 L90S 6.9, 34 L90S 7.9, 33 L45S 8.3, 32 R90S 8.8, 31 L90S 9.4, 30 R90S 10.0, 29 L45S 10.7, 28 L90S 11.0, 27 X 11.8, 26 L90C 12.0, 25 L90C 12.6, 24 L90C 13.1, 23 X 13.9, 22 R90C 14.3, 21 L90C 14.9, 20 L90C 15.4, 19 L90S 16.3, 18 R90S 16.9, 17 X 17.4, 16 L90S 17.8, 15 L90S 18.4, 14 L90S 18.9, 13 X 19.6, 12 L90S 20.0, 11 L90C 20.9

Gorseller:
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8350_kart.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8350_donusler.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8350_genel.png
- docs/analiz/sim_kuzeyking_hiz/2026-11-27-sim-kuzeyking-hiz-ccw-8350_yon.png
