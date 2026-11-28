# Kosu analizi: 2026-11-27-kuzeyking-r3-kosu2

Kaynak: YOGUN bellek kaydi (2335 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 25.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +5 derece (duzeltildi).
TUR SURESI: ~24.93 sn (Hub BITIS_ADAY; DTW 14028 / 14096 mm, erken kaldirma).
Son durum: DUR. Donus 32 (kose 29, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.4 sn. Ani teker komut degisimi 110 (4.3/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 14.0 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 16.4 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +0 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 20.4 sn: K algisi VAR, donus -, yon degisimi -2 -> duz gecti
- eleman 13 X, 22.9 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  782 |  1.7 /  0.5 |  0.0 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  776 |  3.3 /  1.0 |  6.6 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  708 |  8.4 /  3.0 |  4.3 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  618 |  8.2 /  2.9 | 13.0 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  751 |  9.3 /  1.7 |  2.1 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  703 |  5.6 /  2.1 |  5.2 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  610 | 16.1 /  5.7 |  5.4 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  595 |  9.6 /  3.5 |  6.2 | 4 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  688 | 10.3 /  2.9 |  5.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  705 |  6.1 /  1.4 |  9.2 | 2 |  86% | 1
24 L90C  -> 23 X     |  280 |  688 | 12.7 /  4.8 |  6.5 | 3 |  91% | 1
23 X     -> 22 R90C  |  452 |  772 |  4.2 /  1.0 |  4.3 | 0 |  93% | 1
20 L90C  -> 19 L90S  |  540 |  762 |  2.4 /  0.4 |  0.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  695 | 13.7 /  4.4 |  4.9 | 2 |  96% | 1
17 X     -> 16 L90S  |  292 |  769 |  1.4 /  0.4 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  657 | 12.6 /  4.4 |  6.2 | 1 |  83% | 1
13 X     -> 12 L90S  |  388 |  739 |  6.6 /  1.9 |  7.8 | 2 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  728 | 15.3 /  4.4 |  2.6 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  721 |  0.3 /  0.1 |  0.0 | 0 |  20% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.33 | SOL |  +78 |  334 | 10 L90C (-8) | kose | 11/50/74/76
  2.52 | SAG |  -76 |  321 | 9 R90C (-13) | kose | 88/94/54/19
  3.21 | SAG |  -69 |  296 | 8 R90C (+9) | kose | 94/82/37/4
  4.34 | SOL |  +69 |  284 | 7 L90C (-16) | kose | 0/86/86/87
  5.47 | SOL |  +63 |  266 | 5 L90C (+19) | kose | 2/63/95/92
  6.05 | SOL |  +44 |  207 | 4 L60S (-25) | kose | 17/51/74/88
  6.79 | SAG |  -50 |  234 | 3 R60S (-21) | kose | 87/77/48/9
  7.43 | SAG |  -81 |  342 | 2 R90S (-18) | kose | 91/90/45/1
  8.10 | SOL |  +89 |  395 | 1 L90S (-48) | kose | 0/26/87/90
  9.27 | SOL | +136 |  534 | 34 L90S (-51) | kose | 12/80/84/84
 10.24 | SAG |  -98 |  437 | 32 R90S (-38) | kose | 94/76/82/0
 11.04 | SOL |  +89 |  385 | 31 L90S (-38) | kose | 0/75/86/88
 11.72 | SAG | -105 |  447 | 30 R90S (-53) | kose | 95/73/91/7
 12.62 | SOL |  +40 |  215 | 29 L45S (-28) | kose | 28/61/83/90
 13.21 | SOL |  +90 |  389 | 28 L90S (-40) | kose | 7/80/87/89
 13.83 | SOL |   +0 |    4 | 28 L90S (+219) | kose | 32/70/93/88
 14.38 | SOL |  +74 |  314 | 26 L90C (-10) | kose | 0/66/82/90
 15.05 | SOL |  +67 |  274 | 25 L90C (-16) | kose | 16/35/84/88
 15.69 | SOL |  +74 |  314 | 24 L90C (-12) | kose | 22/88/97/89
 16.38 | SOL |   +0 |    5 | 23 X (-78) | kavsakta | 19/78/67/36
 16.86 | SAG |  -68 |  276 | 22 R90C (-133) | kose | 93/84/52/31
 17.44 | SOL |  +65 |  283 | 21 L90C (-39) | kose | 25/38/86/86
 17.95 | SOL |  +72 |  307 | 20 L90C (-36) | kose | 9/85/86/87
 18.98 | SOL |  +92 |  413 | 19 L90S (-47) | kose | 1/48/84/88
 19.81 | SAG |  -84 |  385 | 18 R90S (-70) | kose | 84/53/70/23
 20.40 | SOL |   +0 |    4 | 17 X (-95) | kavsakta | 10/68/72/40
 20.87 | SOL |  +87 |  389 | 16 L90S (-24) | kose | 4/79/79/88
 21.53 | SOL |  +86 |  372 | 15 L90S (-37) | kose | 17/64/91/78
 22.19 | SOL |  +80 |  343 | 14 L90S (-34) | kose | 32/64/89/89
 22.82 | SOL |   +1 |   15 | 13 X (-124) | kavsakta | 28/42/83/84
 23.48 | SOL |  +89 |  390 | 12 L90S (-36) | kose | 0/41/87/85
 24.69 | SOL |  +54 |  226 | 11 L90C (+16) | kose | 8/74/85/87

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 32 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.33 | Sol | 11 | 50 | Yay | S viraj sonu |
| 2 | 2.52 | Sağ | 19 | 54 | Yay | S viraj 2 |
| 3 | 3.21 | Sağ | 4 | 37 | Keskin | S viraj 1 |
| 4 | 4.34 | Sol | 0 | 86 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.47 | Sol | 2 | 63 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.05 | Sol | 17 | 51 | Yay | çapraz sonu |
| 7 | 6.79 | Sağ | 9 | 48 | Keskin | çapraz başlangıcı |
| 8 | 7.43 | Sağ | 1 | 45 | Keskin | iç basamak |
| 9 | 8.10 | Sol | 0 | 26 | Keskin | üst kenar sonu köşesi |
| 10 | 9.27 | Sol | 12 | 80 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.24 | Sağ | 0 | 82 | Yay | zikzak 3. köşe |
| 12 | 11.04 | Sol | 0 | 75 | Yay | zikzak 2. köşe |
| 13 | 11.72 | Sağ | 7 | 91 | Yay | zikzak 1. köşe |
| 14 | 12.62 | Sol | 28 | 61 | Yay | zikzak girişi |
| 15 | 13.21 | Sol | 7 | 80 | Yay | sol kenar köşesi |
| 16 | 13.83 | Sol | 32 | 70 | Yay | sol kenar köşesi |
| 17 | 14.38 | Sol | 0 | 66 | Yay | yuvarlak kare 3. köşe |
| 18 | 15.05 | Sol | 16 | 35 | Keskin | yuvarlak kare 2. köşe |
| 19 | 15.69 | Sol | 22 | 88 | Yay | yuvarlak kare 1. köşe |
| 20 | 16.38 | Sol | 19 | 78 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.86 | Sağ | 31 | 52 | Yay | yuvarlak kare girişi |
| 22 | 17.44 | Sol | 25 | 38 | Keskin | sol alt yuvarlak köşe 2 |
| 23 | 17.95 | Sol | 9 | 85 | Yay | sol alt yuvarlak köşe |
| 24 | 18.98 | Sol | 1 | 48 | Keskin | alt basamak |
| 25 | 19.81 | Sağ | 23 | 70 | Yay | kare çıkışı |
| 26 | 20.40 | Sol | 10 | 68 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 20.87 | Sol | 4 | 79 | Yay | sağ kare 3. köşe |
| 28 | 21.53 | Sol | 17 | 64 | Yay | sağ kare 2. köşe |
| 29 | 22.19 | Sol | 32 | 64 | Yay | sağ kare 1. köşe |
| 30 | 22.82 | Sol | 28 | 42 | Keskin | sağ kare kavşağı (1. geçiş) |
| 31 | 23.48 | Sol | 0 | 41 | Keskin | sağ kare girişi |
| 32 | 24.69 | Sol | 8 | 74 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sol | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sağ | 46 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.25 | 1.27 | Sol | 65 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.29 | 1.30 | Sağ | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.29 | 1.30 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.33 | 1.33 | Sol | 11 | altı | S viraj sonu | 1.33 sn dönüş başladı (okuma 11), 78° / 334 ms |
| 1.35 | 1.35 | Sağ | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.36 | 1.36 | Sol | 31 | altı | S viraj sonu | Yeni dönüş yok |
| 1.38 | 1.38 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.60 | 1.60 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.62 | 1.63 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.68 | 1.69 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.83 | 1.93 | Sol | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.45 | 2.49 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.52 | 2.52 | Sağ | 19 | altı | S viraj 2 | 2.52 sn dönüş başladı (okuma 19), 76° / 321 ms |
| 2.54 | 2.56 | Sağ | 20 | altı | S viraj 2 | Yeni dönüş yok |
| 2.58 | 2.60 | Sol | 59 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.76 | 2.77 | Sağ | 36 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.80 | 2.80 | Sağ | 31 | altı | S viraj 1 | Yeni dönüş yok |
| 3.13 | 3.16 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.20 | 3.20 | Sağ | 35 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.23 | 3.24 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.42 | 3.43 | Sağ | 29 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.35 | 4.36 | Sol | 16 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.56 | 4.57 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.59 | 4.59 | Sol | 11 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.39 | 5.44 | Sol | 57 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.46 | 5.46 | Sol | 47 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.49 | 5.49 | Sol | 49 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.66 | 5.66 | Sol | 61 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.69 | 5.69 | Sol | 47 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.04 | 6.05 | Sol | 17 | altı | çapraz sonu | 6.05 sn dönüş başladı (okuma 17), 44° / 207 ms, keskin köşe |
| 6.08 | 6.10 | Sol | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 6.16 | 6.18 | Sol | 17 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.22 | 6.22 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.79 | 6.79 | Sağ | 9 | altı | çapraz başlangıcı | 6.79 sn dönüş başladı (okuma 9), 50° / 234 ms, keskin köşe |
| 6.82 | 6.82 | Sağ | 46 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.93 | 6.94 | Sağ | 24 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.97 | 6.98 | Sağ | 21 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.45 | 7.45 | Sağ | 50 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.70 | 7.70 | Sağ | 32 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.73 | 7.73 | Sağ | 54 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.11 | 8.12 | Sol | 13 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.42 | 8.43 | Sol | 21 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.45 | 8.45 | Sol | 18 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.21 | 9.23 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.27 | 9.27 | Sol | 12 | altı | sol üst köşe (bitişten önce) | 9.27 sn dönüş başladı (okuma 12), 136° / 534 ms, keskin köşe |
| 9.29 | 9.29 | Sol | 41 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.73 | 9.73 | Sol | 48 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.76 | 9.76 | Sol | 39 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.16 | 10.19 | Sağ | 60 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.25 | 10.26 | Sağ | 18 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 10.61 | 10.61 | Sağ | 40 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.63 | 10.63 | Sağ | 13 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.03 | 11.03 | Sol | 43 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.05 | 11.05 | Sol | 17 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.37 | 11.37 | Sol | 33 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.39 | 11.40 | Sol | 13 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.64 | 11.68 | Sağ | 55 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.72 | 11.72 | Sağ | 62 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.74 | 11.74 | Sağ | 49 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.09 | 12.10 | Sağ | 8 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.12 | 12.12 | Sağ | 34 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.33 | 12.33 | Sol | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.47 | 12.52 | Sağ | 49 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.47 | 12.55 | Sol | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.62 | 12.62 | Sol | 28 | altı | zikzak girişi | 12.62 sn dönüş başladı (okuma 28), 40° / 215 ms, keskin köşe |
| 12.66 | 12.75 | Sol | 8 | altı | zikzak girişi | Yeni dönüş yok |
| 12.79 | 12.79 | Sol | 32 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.16 | 13.18 | Sol | 64 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.20 | 13.20 | Sol | 63 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.23 | 13.23 | Sol | 59 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.53 | 13.53 | Sol | 42 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.55 | 13.56 | Sol | 10 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.83 | 13.84 | Sol | 32 | altı | sol kenar köşesi | 13.83 sn dönüş başladı (okuma 32), 0° / 4 ms, keskin köşe |
| 13.84 | 13.84 | Sağ | 50 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.86 | 13.86 | Sol | 15 | altı | sol kenar köşesi sonrası | Kavşak |
| 13.86 | 13.87 | Sağ | 13 | altı | sol kenar köşesi sonrası | Kavşak |
| 14.37 | 14.37 | Sol | 42 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.39 | 14.40 | Sol | 14 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.62 | 14.63 | Sol | 23 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.98 | 14.99 | Sol | 71 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.04 | 15.05 | Sol | 16 | altı | yuvarlak kare 2. köşe | 15.05 sn dönüş başladı (okuma 16), 67° / 274 ms |
| 15.09 | 15.09 | Sol | 22 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.11 | 15.12 | Sağ | 65 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.15 | 15.19 | Sol | 69 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.25 | 15.26 | Sol | 27 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.29 | 15.29 | Sol | 41 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.69 | 15.69 | Sol | 22 | altı | yuvarlak kare 1. köşe | 15.69 sn dönüş başladı (okuma 22), 74° / 314 ms |
| 15.73 | 15.73 | Sol | 34 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.77 | 15.78 | Sağ | 67 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.93 | 15.93 | Sol | 36 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.96 | 15.96 | Sol | 32 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.37 | 16.40 | Sol | 19 | altı | yuvarlak kare kavşağı (1. geçiş) | 16.38 sn dönüş başladı (okuma 19), 0° / 5 ms |
| 16.38 | 16.38 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.80 | 16.84 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 16.86 | 16.86 | Sağ | 31 | altı | yuvarlak kare girişi | 16.86 sn dönüş başladı (okuma 31), 68° / 276 ms |
| 16.89 | 16.90 | Sağ | 27 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.06 | 17.06 | Sağ | 59 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.09 | 17.10 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.44 | 17.44 | Sol | 25 | altı | sol alt yuvarlak köşe 2 | 17.44 sn dönüş başladı (okuma 25), 65° / 283 ms |
| 17.46 | 17.47 | Sol | 19 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.66 | 17.66 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.68 | 17.69 | Sol | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.93 | 17.95 | Sol | 9 | altı | sol alt yuvarlak köşe | 17.95 sn dönüş başladı (okuma 9), 72° / 307 ms |
| 17.98 | 17.99 | Sol | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.17 | 18.19 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.22 | 18.22 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.98 | 18.98 | Sol | 56 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.00 | 19.00 | Sol | 57 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 19.32 | 19.32 | Sol | 24 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.34 | 19.34 | Sol | 18 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.78 | 19.80 | Sol | 67 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.81 | 19.81 | Sağ | 23 | altı | kare çıkışı | 19.81 sn dönüş başladı (okuma 23), 84° / 385 ms, keskin köşe |
| 19.83 | 19.83 | Sağ | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.12 | 20.12 | Sağ | 46 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.15 | 20.15 | Sağ | 36 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.39 | 20.40 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | 20.40 sn dönüş başladı (okuma 10), 0° / 4 ms |
| 20.40 | 20.40 | Sağ | 40 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.41 | 20.43 | Sağ | 8 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 20.43 | 20.43 | Sol | 42 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.47 | 20.50 | Sağ | 56 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.88 | 20.89 | Sol | 9 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 21.20 | 21.20 | Sol | 17 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.22 | 21.22 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.53 | 21.53 | Sol | 17 | altı | sağ kare 2. köşe | 21.53 sn dönüş başladı (okuma 17), 86° / 372 ms, keskin köşe |
| 21.55 | 21.55 | Sol | 38 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.83 | 21.84 | Sol | 26 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.86 | 21.87 | Sol | 17 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.19 | 22.19 | Sol | 32 | altı | sağ kare 1. köşe | 22.19 sn dönüş başladı (okuma 32), 80° / 343 ms, keskin köşe |
| 22.21 | 22.22 | Sol | 11 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 22.46 | 22.47 | Sol | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.82 | 22.82 | Sol | 28 | altı | sağ kare kavşağı (1. geçiş) | 22.82 sn dönüş başladı (okuma 28), 1° / 15 ms |
| 22.83 | 22.83 | Sağ | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.84 | 22.84 | Sol | 12 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.86 | 22.86 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.90 | 22.91 | Sol | 62 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.43 | 23.45 | Sol | 67 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.50 | 23.50 | Sol | 19 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.80 | 23.80 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.84 | 23.84 | Sol | 49 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.62 | 24.65 | Sol | 60 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.68 | 24.69 | Sol | 8 | altı | sağ alt yuvarlak köşe | 24.69 sn dönüş başladı (okuma 8), 54° / 226 ms |
| 24.71 | 24.72 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.82 | 24.84 | Sol | 45 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.88 | 24.89 | Sol | 22 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.11 | 25.25 | Sağ | 8 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |
| 25.12 | 25.23 | Sol | 9 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.5, 8 R90C 3.2, 7 L90C 4.4, 6 GAP 4.9, 5 L90C 5.4, 4 L60S 6.1, 3 R60S 6.8, 2 R90S 7.5, 1 L90S 8.2, 34 L90S 9.4, 33 L45S 9.7, 32 R90S 10.3, 31 L90S 11.1, 30 R90S 11.8, 29 L45S 12.7, 28 L90S 13.3, 27 X 14.1, 26 L90C 14.4, 25 L90C 15.1, 24 L90C 15.7, 23 X 16.5, 22 R90C 16.9, 21 L90C 17.5, 20 L90C 18.0, 19 L90S 19.1, 18 R90S 19.9, 17 X 20.5, 16 L90S 20.9, 15 L90S 21.6, 14 L90S 22.3, 13 X 23.0, 12 L90S 23.5, 11 L90C 24.6

Gorseller:
- docs/analiz/kuzeyking_r3_kosu2/2026-11-27-kuzeyking-r3-kosu2_kart.png
- docs/analiz/kuzeyking_r3_kosu2/2026-11-27-kuzeyking-r3-kosu2_donusler.png
- docs/analiz/kuzeyking_r3_kosu2/2026-11-27-kuzeyking-r3-kosu2_genel.png
- docs/analiz/kuzeyking_r3_kosu2/2026-11-27-kuzeyking-r3-kosu2_yon.png
