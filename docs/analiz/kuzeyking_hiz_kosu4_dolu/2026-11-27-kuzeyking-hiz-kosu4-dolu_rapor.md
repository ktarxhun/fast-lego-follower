# Kosu analizi: 2026-11-27-kuzeyking-hiz-kosu4-dolu

Kaynak: YOGUN bellek kaydi (2289 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 25.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 24.95 sn.
Son durum: DUR. Donus 32 (kose 29, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.6 sn. Ani teker komut degisimi 139 (5.4/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.7 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 23 X, 15.9 sn: K algisi yok, donus [('SAG', 0)], yon degisimi +2 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 19.8 sn: K algisi yok, donus [('SOL', 2)], yon degisimi +8 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X, 22.2 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  804 |  4.8 /  1.3 |  3.3 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  836 |  2.1 /  0.5 |  0.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  700 | 11.2 /  3.8 |  3.7 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  707 | 10.8 /  3.6 |  8.6 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  744 | 22.1 /  6.7 |  2.1 | 4 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  784 |  5.0 /  1.9 |  0.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  739 |  8.2 /  3.1 |  5.3 | 0 |  95% | 1
31 L90S  -> 30 R90S  |  316 |  705 | 13.7 /  3.8 | 10.8 | 1 |  84% | 0
30 R90S  -> 29 L45S  |  324 |  775 |  4.4 /  1.6 |  5.2 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  744 | 12.0 /  4.7 |  4.6 | 1 |  93% | 0
24 L90C  -> 23 X     |  280 |  741 |  9.2 /  2.9 | 10.0 | 1 | 100% | 0
23 X     -> 22 R90C  |  452 |  814 |  2.9 /  1.0 |  3.1 | 4 |  94% | 1
20 L90C  -> 19 L90S  |  540 |  784 |  7.9 /  2.1 |  5.6 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  717 | 15.8 /  5.9 |  4.9 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  821 |  0.9 /  0.2 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  726 | 11.2 /  3.9 |  6.5 | 1 |  89% | 0
13 X     -> 12 L90S  |  388 |  818 |  4.5 /  1.5 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  620 | 43.6 / 16.3 |  2.3 | 1 |  69% | 1
11 L90C  -> 10 L90C  | 1072 |  749 | 25.8 /  7.1 |  4.6 | 0 |  87% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.23 | SOL |  +62 |  289 | 10 L90C (+8) | kose | 17/75/72/84
  2.35 | SAG |  -79 |  374 | 9 R90C (-20) | kose | 95/100/78/12
  3.01 | SAG |  -64 |  256 | 8 R90C (+28) | kose | 95/83/72/5
  4.08 | SOL |  +74 |  339 | 7 L90C (-25) | kose | 0/80/84/88
  5.14 | SOL |  +90 |  417 | 5 L90C (-33) | kose | 0/38/87/92
  5.81 | SOL |  +53 |  260 | 4 L60S (-34) | kose | 0/53/85/85
  6.54 | SAG |  -56 |  256 | 3 R60S (-27) | kose | 93/54/47/0
  7.19 | SAG |  -93 |  405 | 2 R90S (-20) | kose | 92/91/38/0
  7.87 | SOL |  +94 |  452 | 1 L90S (-45) | kose | 8/76/38/88
  9.06 | SOL | +138 |  576 | 34 L90S (-51) | kose | 0/61/80/87
 10.06 | SAG | -101 |  443 | 32 R90S (-12) | kose | 91/79/82/10
 10.82 | SOL | +108 |  466 | 31 L90S (-64) | kose | 10/87/92/90
 11.57 | SAG | -100 |  374 | 30 R90S (-41) | kose | 95/93/0/0
 12.36 | SOL |  +40 |  192 | 29 L45S (-28) | kose | 8/74/83/92
 12.93 | SOL |  +90 |  393 | 28 L90S (-34) | kose | 0/29/80/85
 14.06 | SOL |  +84 |  382 | 26 L90C (-4) | kose | 3/78/87/87
 14.70 | SOL |  +79 |  370 | 25 L90C (+8) | kose | 3/45/94/86
 15.34 | SOL |  +62 |  261 | 24 L90C (+20) | kose | 18/65/88/71
 15.97 | SAG |   +0 |    5 | 23 X (+62) | kavsakta | 30/73/60/8
 16.43 | SAG |  -71 |  295 | 22 R90C (-6) | kose | 95/89/83/0
 16.97 | SOL |  +73 |  326 | 21 L90C (+2) | kose | 0/95/88/86
 17.48 | SOL |  +74 |  342 | 20 L90C (-2) | kose | 20/59/89/87
 18.42 | SOL |  +94 |  416 | 19 L90S (-58) | kose | 0/7/85/88
 19.21 | SAG |  -87 |  384 | 18 R90S (-60) | kose | 89/60/31/0
 19.75 | SOL |   +2 |   19 | 17 X (-85) | kavsakta | 19/0/85/91
 20.25 | SOL |  +94 |  399 | 16 L90S (-29) | kose | 0/54/75/89
 20.89 | SOL |  +79 |  354 | 15 L90S (-56) | kose | 0/12/47/82
 21.50 | SOL |  +90 |  394 | 14 L90S (-50) | kose | 10/64/94/88
 22.73 | SOL | +101 |  475 | 12 L90S (-29) | kose | 0/42/82/84
 23.42 | SAG |  -30 |  187 | 12 L90S (+259) | ters_kipirti | 94/95/96/17
 23.97 | SOL |  +64 |  306 | 11 L90C (-49) | kose | 8/97/98/92
 24.59 | SOL |  +30 |  196 | 11 L90C (+136) | kose | 15/84/91/91

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.23 | Sol | 17 | 75 | Yay | S viraj sonu |
| 2 | 2.35 | Sağ | 12 | 78 | Yay | S viraj 2 |
| 3 | 3.01 | Sağ | 5 | 72 | Yay | S viraj 1 |
| 4 | 4.08 | Sol | 0 | 80 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.14 | Sol | 0 | 38 | Keskin | sağ üst yuvarlak köşe |
| 6 | 5.81 | Sol | 0 | 53 | Yay | çapraz sonu |
| 7 | 6.54 | Sağ | 0 | 47 | Keskin | çapraz başlangıcı |
| 8 | 7.19 | Sağ | 0 | 38 | Keskin | iç basamak |
| 9 | 7.87 | Sol | 8 | 76 | Yay | üst kenar sonu köşesi |
| 10 | 9.06 | Sol | 0 | 61 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.06 | Sağ | 10 | 82 | Yay | zikzak 3. köşe |
| 12 | 10.82 | Sol | 10 | 87 | Yay | zikzak 2. köşe |
| 13 | 11.57 | Sağ | 0 | 0 | Keskin | zikzak 1. köşe |
| 14 | 12.36 | Sol | 8 | 74 | Yay | zikzak girişi |
| 15 | 12.93 | Sol | 0 | 29 | Keskin | sol kenar köşesi |
| 16 | 14.06 | Sol | 3 | 78 | Yay | yuvarlak kare 3. köşe |
| 17 | 14.70 | Sol | 3 | 45 | Keskin | yuvarlak kare 2. köşe |
| 18 | 15.34 | Sol | 18 | 65 | Yay | yuvarlak kare 1. köşe |
| 19 | 15.97 | Sağ | 8 | 60 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 20 | 16.43 | Sağ | 0 | 83 | Yay | yuvarlak kare girişi |
| 21 | 16.97 | Sol | 0 | 95 | Yay | sol alt yuvarlak köşe 2 |
| 22 | 17.48 | Sol | 20 | 59 | Yay | sol alt yuvarlak köşe |
| 23 | 18.42 | Sol | 0 | 7 | Keskin | alt basamak |
| 24 | 19.21 | Sağ | 0 | 31 | Keskin | kare çıkışı |
| 25 | 19.75 | Sol | 19 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 26 | 20.25 | Sol | 0 | 54 | Yay | sağ kare 3. köşe |
| 27 | 20.89 | Sol | 0 | 12 | Keskin | sağ kare 2. köşe |
| 28 | 21.50 | Sol | 10 | 64 | Yay | sağ kare 1. köşe |
| 29 | 22.73 | Sol | 0 | 42 | Keskin | sağ kare girişi |
| 30 | 23.42 | Sağ | 17 | 96 | Yay | sağ kare girişi |
| 31 | 23.97 | Sol | 8 | 97 | Yay | sağ alt yuvarlak köşe |
| 32 | 24.59 | Sol | 15 | 84 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.08 | 0.15 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.15 | 1.16 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.19 | 1.19 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.22 | 1.23 | Sol | 17 | altı | S viraj sonu | 1.23 sn dönüş başladı (okuma 17), 62° / 289 ms |
| 1.25 | 1.25 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.26 | 1.30 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.43 | 1.45 | Sol | 21 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.48 | 1.49 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.54 | 1.55 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.70 | 1.78 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.28 | 2.31 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.35 | 2.35 | Sağ | 12 | altı | S viraj 2 | 2.35 sn dönüş başladı (okuma 12), 79° / 374 ms |
| 2.37 | 2.37 | Sağ | 29 | altı | S viraj 2 | Yeni dönüş yok |
| 2.42 | 2.44 | Sol | 63 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 21 | altı | S viraj 1 | Yeni dönüş yok |
| 2.92 | 2.96 | Sağ | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.99 | 3.00 | Sağ | 35 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.04 | 3.05 | Sağ | 29 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.16 | 3.18 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.21 | 3.23 | Sağ | 14 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.08 | 4.08 | Sol | 38 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.09 | 4.11 | Sol | 15 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.34 | 4.34 | Sol | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.36 | 4.37 | Sol | 25 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.08 | 5.10 | Sol | 72 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.14 | 5.14 | Sol | 41 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.16 | 5.16 | Sol | 37 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.49 | 5.50 | Sol | 16 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.52 | 5.52 | Sol | 32 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 42 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.99 | 6.00 | Sol | 30 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.02 | 6.03 | Sol | 25 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.57 | 6.58 | Sağ | 32 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.69 | 6.71 | Sağ | 19 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.74 | 6.75 | Sağ | 12 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.18 | 7.18 | Sağ | 42 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.20 | 7.20 | Sağ | 20 | altı | iç basamak | Yeni dönüş yok |
| 7.55 | 7.55 | Sağ | 46 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.87 | 7.87 | Sol | 8 | altı | üst kenar sonu köşesi | 7.87 sn dönüş başladı (okuma 8), 94° / 452 ms, keskin köşe |
| 7.89 | 7.89 | Sol | 47 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.25 | 8.25 | Sol | 63 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.28 | 8.28 | Sol | 50 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 8.99 | 9.02 | Sol | 56 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.06 | 9.06 | Sol | 35 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.07 | 9.07 | Sol | 17 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.57 | 9.57 | Sol | 8 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.60 | 9.60 | Sol | 50 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.98 | 10.02 | Sağ | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.05 | 10.06 | Sağ | 10 | altı | zikzak 3. köşe | 10.06 sn dönüş başladı (okuma 10), 101° / 443 ms, keskin köşe |
| 10.08 | 10.08 | Sağ | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.44 | 10.44 | Sağ | 54 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.46 | 10.46 | Sağ | 19 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 10.81 | 10.82 | Sol | 10 | altı | zikzak 2. köşe | 10.82 sn dönüş başladı (okuma 10), 108° / 466 ms, keskin köşe |
| 10.84 | 10.84 | Sol | 59 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 10.87 | 10.88 | Sağ | 66 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.21 | 11.21 | Sol | 54 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.24 | 11.25 | Sol | 9 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.55 | 11.55 | Sağ | 42 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.58 | 11.58 | Sağ | 55 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.88 | 11.88 | Sağ | 29 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.90 | 11.91 | Sağ | 18 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.06 | 12.08 | Sol | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.22 | 12.27 | Sağ | 43 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.23 | 12.29 | Sol | 51 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.34 | 12.36 | Sol | 8 | altı | zikzak girişi | 12.36 sn dönüş başladı (okuma 8), 40° / 192 ms, keskin köşe |
| 12.39 | 12.43 | Sol | 10 | altı | zikzak girişi | Yeni dönüş yok |
| 12.49 | 12.51 | Sol | 30 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.88 | 12.89 | Sol | 66 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.94 | 12.94 | Sol | 42 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.27 | 13.27 | Sol | 21 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.29 | 13.29 | Sol | 51 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.54 | 13.54 | Sağ | 42 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.54 | 13.54 | Sol | 58 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.57 | 13.57 | Sağ | 46 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.57 | 13.57 | Sol | 64 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.05 | 14.05 | Sol | 52 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.07 | 14.08 | Sol | 12 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.37 | 14.39 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.63 | 14.63 | Sol | 71 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.70 | 14.70 | Sol | 57 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.72 | 14.72 | Sol | 57 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.74 | 14.74 | Sağ | 60 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.78 | 14.78 | Sol | 73 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.92 | 14.94 | Sol | 64 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.99 | 14.99 | Sol | 43 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.02 | 15.02 | Sol | 38 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.27 | 15.29 | Sol | 63 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.34 | 15.34 | Sol | 18 | altı | yuvarlak kare 1. köşe | 15.34 sn dönüş başladı (okuma 18), 62° / 261 ms |
| 15.34 | 15.36 | Sağ | 64 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.37 | 15.37 | Sol | 39 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.52 | 15.54 | Sol | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.96 | 15.99 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) | 15.97 sn dönüş başladı (okuma 8), 0° / 5 ms |
| 15.97 | 15.97 | Sol | 30 | altı | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 15.98 | 15.98 | Sol | 44 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 16.36 | 16.39 | Sağ | 53 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.41 | 16.43 | Sağ | 23 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 16.45 | 16.46 | Sağ | 40 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.65 | 16.66 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.68 | 16.69 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.89 | 16.92 | Sol | 49 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.95 | 16.96 | Sol | 24 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.98 | 16.99 | Sol | 11 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.22 | 17.22 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.25 | 17.26 | Sol | 23 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.48 | 17.48 | Sol | 20 | altı | sol alt yuvarlak köşe | 17.48 sn dönüş başladı (okuma 20), 74° / 342 ms |
| 17.52 | 17.53 | Sol | 30 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.74 | 17.76 | Sol | 9 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.79 | 17.79 | Sol | 40 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.41 | 18.41 | Sol | 37 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 18.43 | 18.43 | Sol | 24 | altı | alt basamak | Yeni dönüş yok |
| 18.78 | 18.78 | Sol | 13 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.80 | 18.80 | Sol | 57 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.19 | 19.19 | Sol | 72 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.22 | 19.22 | Sağ | 35 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.54 | 19.54 | Sağ | 56 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.56 | 19.57 | Sağ | 9 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.75 | 19.75 | Sol | 19 | altı | sağ kare kavşağı (2. geçiş) | 19.75 sn dönüş başladı (okuma 19), 2° / 19 ms |
| 19.77 | 19.77 | Sağ | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.77 | 19.79 | Sol | 16 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.80 | 19.80 | Sağ | 20 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 19.86 | 19.88 | Sağ | 62 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.24 | 20.24 | Sol | 39 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 20.26 | 20.26 | Sol | 39 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 20.58 | 20.58 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.60 | 20.60 | Sol | 22 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.85 | 20.88 | Sağ | 67 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 20.88 | 20.88 | Sol | 25 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 20.90 | 20.90 | Sol | 39 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.17 | 21.18 | Sol | 15 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.21 | 21.21 | Sol | 44 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.50 | 21.50 | Sol | 10 | altı | sağ kare 1. köşe | 21.50 sn dönüş başladı (okuma 10), 90° / 394 ms, keskin köşe |
| 21.52 | 21.52 | Sol | 65 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 21.83 | 21.83 | Sol | 21 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 21.85 | 21.85 | Sol | 40 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.14 | 22.14 | Sol | 29 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.14 | 22.15 | Sağ | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.17 | 22.20 | Sol | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.68 | 22.68 | Sol | 74 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.73 | 22.73 | Sol | 46 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 22.74 | 22.74 | Sol | 28 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.16 | 23.16 | Sol | 34 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 23.41 | 23.42 | Sağ | 17 | altı | sağ kare girişi | 23.42 sn dönüş başladı (okuma 17), 30° / 187 ms, keskin köşe |
| 23.48 | 23.49 | Sağ | 8 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.54 | 23.55 | Sağ | 19 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.95 | 23.97 | Sol | 8 | altı | sağ alt yuvarlak köşe | 23.97 sn dönüş başladı (okuma 8), 64° / 306 ms |
| 24.00 | 24.01 | Sol | 33 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.18 | 24.19 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.24 | 24.25 | Sol | 34 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.58 | 24.59 | Sol | 15 | altı | sağ alt yuvarlak köşe | 24.59 sn dönüş başladı (okuma 15), 30° / 196 ms |
| 24.70 | 24.71 | Sol | 14 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.60 | 25.67 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |
| 25.62 | 25.66 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.1, 6 GAP 4.6, 5 L90C 5.2, 4 L60S 5.9, 3 R60S 6.6, 2 R90S 7.3, 1 L90S 8.0, 34 L90S 9.2, 33 L45S 9.5, 32 R90S 10.2, 31 L90S 10.9, 30 R90S 11.6, 29 L45S 12.4, 28 L90S 13.0, 27 X 13.8, 26 L90C 14.1, 25 L90C 14.7, 24 L90C 15.3, 23 X 15.9, 22 R90C 16.4, 21 L90C 17.0, 20 L90C 17.5, 19 L90S 18.5, 18 R90S 19.3, 17 X 19.9, 16 L90S 20.3, 15 L90S 21.0, 14 L90S 21.6, 13 X 22.3, 12 L90S 22.8, 11 L90C 24.1

Gorseller:
- docs/analiz/kuzeyking_hiz_kosu4_dolu/2026-11-27-kuzeyking-hiz-kosu4-dolu_kart.png
- docs/analiz/kuzeyking_hiz_kosu4_dolu/2026-11-27-kuzeyking-hiz-kosu4-dolu_donusler.png
- docs/analiz/kuzeyking_hiz_kosu4_dolu/2026-11-27-kuzeyking-hiz-kosu4-dolu_genel.png
- docs/analiz/kuzeyking_hiz_kosu4_dolu/2026-11-27-kuzeyking-hiz-kosu4-dolu_yon.png
