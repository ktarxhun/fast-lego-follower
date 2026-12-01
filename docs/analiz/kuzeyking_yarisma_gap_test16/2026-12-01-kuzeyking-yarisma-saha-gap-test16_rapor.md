# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test16

Kaynak: YOGUN bellek kaydi (2675 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 30.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 97, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 3.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: 29.67 sn.
Son durum: DUR. Donus 35 (kose 28, duzlukte duzeltme 1, kavsakta 4, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 12.3 sn. Ani teker komut degisimi 131 (4.3/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 16.2 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 18.9 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 23.9 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 13 X, 26.7 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  598 | 10.7 /  3.5 |  8.4 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  641 |  8.9 /  2.8 |  3.9 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  630 |  6.9 /  2.2 | 11.9 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  579 |  8.4 /  2.1 | 17.1 | 3 |  74% | 1
 1 L90S  -> 34 L90S  |  616 |  494 | 37.0 / 11.7 |  4.4 | 4 |  69% | 1
33 L45S  -> 32 R90S  |  324 |  631 |  6.1 /  2.3 |  7.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  513 | 12.6 /  4.6 | 11.0 | 2 |  97% | 0
31 L90S  -> 30 R90S  |  316 |  562 | 14.3 /  4.4 |  7.6 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  579 | 13.7 /  4.1 | 11.9 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  620 |  6.1 /  2.2 | 10.8 | 4 |  89% | 1
24 L90C  -> 23 X     |  280 |  615 |  6.1 /  2.2 |  8.7 | 1 |  79% | 1
23 X     -> 22 R90C  |  452 |  620 | 10.7 /  3.4 | 12.3 | 4 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  608 | 15.1 /  3.8 | 11.3 | 4 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  601 | 11.5 /  4.4 |  8.4 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  656 |  5.4 /  2.0 |  9.9 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  564 | 15.5 /  5.0 |  6.1 | 0 |  85% | 1
13 X     -> 12 L90S  |  388 |  637 |  7.9 /  2.8 |  9.7 | 2 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  485 | 35.1 / 11.6 |  5.1 | 3 |  66% | 1
11 L90C  -> 10 L90C  | 1072 |  610 | 28.0 /  7.8 |  4.6 | 4 |  84% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.52 | SOL |  +67 |  321 | 10 L90C (-17) | kose | 30/44/100/89
  2.71 | SAG |  -68 |  412 | 9 R90C (+1) | kose | 100/94/55/22
  3.34 | SAG |  -72 |  407 | 8 R90C (-24) | kose | 99/100/75/11
  4.59 | SOL |  +63 |  298 | 7 L90C (+11) | kose | 22/24/100/89
  5.89 | SOL |  +88 |  450 | 5 L90C (-32) | kose | 13/42/100/87
  6.70 | SOL |  +57 |  319 | 4 L60S (-40) | kose | 8/7/100/85
  7.62 | SAG |  -61 |  416 | 3 R60S (-42) | kose | 100/100/68/3
  8.30 | SAG |  -97 |  567 | 2 R90S (-54) | kose | 98/97/22/4
  9.26 | SOL | +102 |  522 | 1 L90S (-104) | kose | 16/40/99/86
 10.00 | SAG |  -27 |  253 | 1 L90S (+192) | ters_kipirti | 99/100/100/30
 10.83 | SOL |  +89 |  496 | 34 L90S (-51) | kose | 4/69/18/91
 11.99 | SAG |  -95 |  594 | 32 R90S (-50) | kose | 100/94/93/29
 12.97 | SOL |  +95 |  466 | 31 L90S (-43) | kose | 23/53/100/86
 13.84 | SAG |  -92 |  577 | 30 R90S (-51) | kose | 100/75/51/9
 14.87 | SOL |  +40 |  241 | 29 L45S (-31) | kose | 28/46/100/88
 15.31 | SOL |  +87 |  456 | 28 L90S (-46) | kose | 27/88/79/84
 16.15 | SAG |   +0 |    4 | 27 X (-115) | kavsakta | 82/96/46/33
 16.68 | SOL |  +78 |  387 | 26 L90C (-28) | kose | 20/51/100/89
 17.49 | SOL |  +66 |  330 | 25 L90C (+11) | kose | 26/28/100/89
 18.06 | SOL |  +71 |  338 | 24 L90C (-36) | kose | 28/45/100/87
 18.81 | SAG |   -0 |    5 | 23 X (-144) | kavsakta | 74/95/11/24
 19.69 | SAG |  -80 |  451 | 22 R90C (-45) | kose | 100/100/91/11
 20.57 | SOL |  +68 |  329 | 21 L90C (+2) | kose | 10/66/98/88
 21.09 | SOL |  +79 |  394 | 20 L90C (-31) | kose | 17/47/95/87
 22.38 | SOL |  +79 |  372 | 19 L90S (-22) | kose | 18/40/98/87
 23.21 | SAG |  -74 |  401 | 18 R90S (-20) | kose | 99/100/31/15
 23.77 | SAG |   +2 |   38 | 17 X (-140) | kavsakta | 98/92/65/16
 24.33 | SOL |  +84 |  417 | 16 L90S (-31) | kose | 23/84/75/88
 25.04 | SOL |  +92 |  464 | 15 L90S (-34) | kose | 13/75/100/89
 25.79 | SOL |  +91 |  484 | 14 L90S (-47) | kose | 4/70/62/88
 26.56 | SAG |   -0 |    7 | 13 X (-142) | kavsakta | 64/94/1/11
 27.23 | SOL |  +99 |  521 | 12 L90S (-54) | kose | 17/73/100/90
 27.97 | SAG |  -26 |  249 | 12 L90S (+186) | ters_kipirti | 100/97/100/23
 28.72 | SOL |  +70 |  328 | 11 L90C (-29) | kose | 12/80/100/88
 30.06 | SAG |   +0 |    5 | - | duzeltme | 43/52/18/31

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 15 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.52 | Sol | 30 | 44 | Keskin | S viraj sonu |
| 2 | 2.71 | Sağ | 22 | 55 | Yay | S viraj 2 |
| 3 | 3.34 | Sağ | 11 | 75 | Yay | S viraj 1 |
| 4 | 4.59 | Sol | 22 | 24 | Keskin | kesikli bölümün alt köşesi |
| 5 | 5.89 | Sol | 13 | 42 | Keskin | sağ üst yuvarlak köşe |
| 6 | 6.70 | Sol | 8 | 7 | Keskin | çapraz sonu |
| 7 | 7.62 | Sağ | 3 | 68 | Yay | çapraz başlangıcı |
| 8 | 8.30 | Sağ | 4 | 22 | Keskin | iç basamak |
| 9 | 9.26 | Sol | 16 | 40 | Keskin | üst kenar sonu köşesi |
| 10 | 10.00 | Sağ | 30 | 100 | Yay | üst kenar sonu köşesi |
| 11 | 10.83 | Sol | 4 | 69 | Yay | sol üst köşe (bitişten önce) |
| 12 | 11.99 | Sağ | 29 | 93 | Yay | zikzak 3. köşe |
| 13 | 12.97 | Sol | 23 | 53 | Yay | zikzak 2. köşe |
| 14 | 13.84 | Sağ | 9 | 51 | Yay | zikzak 1. köşe |
| 15 | 14.87 | Sol | 28 | 46 | Keskin | zikzak girişi |
| 16 | 15.31 | Sol | 27 | 88 | Yay | sol kenar köşesi |
| 17 | 16.15 | Sağ | 33 | 46 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 16.68 | Sol | 20 | 51 | Yay | yuvarlak kare 3. köşe |
| 19 | 17.49 | Sol | 26 | 28 | Keskin | yuvarlak kare 2. köşe |
| 20 | 18.06 | Sol | 28 | 45 | Keskin | yuvarlak kare 1. köşe |
| 21 | 18.81 | Sağ | 24 | 11 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 19.69 | Sağ | 11 | 91 | Yay | yuvarlak kare girişi |
| 23 | 20.57 | Sol | 10 | 66 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 21.09 | Sol | 17 | 47 | Keskin | sol alt yuvarlak köşe |
| 25 | 22.38 | Sol | 18 | 40 | Keskin | alt basamak |
| 26 | 23.21 | Sağ | 15 | 31 | Keskin | kare çıkışı |
| 27 | 23.77 | Sağ | 16 | 65 | Yay | sağ kare kavşağı (2. geçiş) |
| 28 | 24.33 | Sol | 23 | 84 | Yay | sağ kare 3. köşe |
| 29 | 25.04 | Sol | 13 | 75 | Yay | sağ kare 2. köşe |
| 30 | 25.79 | Sol | 4 | 70 | Yay | sağ kare 1. köşe |
| 31 | 26.56 | Sağ | 11 | 1 | Keskin | sağ kare kavşağı (1. geçiş) |
| 32 | 27.23 | Sol | 17 | 73 | Yay | sağ kare girişi |
| 33 | 27.97 | Sağ | 23 | 100 | Yay | sağ kare girişi |
| 34 | 28.72 | Sol | 12 | 80 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.52 | 1.52 | Sol | 30 | altı | S viraj sonu | 1.52 sn dönüş başladı (okuma 30), 67° / 321 ms |
| 1.56 | 1.57 | Sol | 19 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.75 | 1.77 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.79 | 1.80 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.70 | 2.71 | Sağ | 22 | altı | S viraj 2 | 2.71 sn dönüş başladı (okuma 22), 68° / 412 ms |
| 2.74 | 2.76 | Sağ | 10 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.01 | 3.02 | Sağ | 27 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.05 | 3.06 | Sağ | 26 | altı | S viraj 1 | Yeni dönüş yok |
| 3.33 | 3.34 | Sağ | 11 | altı | S viraj 1 | 3.34 sn dönüş başladı (okuma 11), 72° / 407 ms |
| 3.40 | 3.40 | Sağ | 61 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.64 | 3.66 | Sağ | 14 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.70 | 3.72 | Sağ | 16 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.58 | 4.59 | Sol | 22 | altı | kesikli bölümün alt köşesi | 4.59 sn dönüş başladı (okuma 22), 63° / 298 ms |
| 4.63 | 4.66 | Sol | 18 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.79 | 4.81 | Sol | 19 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.84 | 4.85 | Sol | 33 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.88 | 5.89 | Sol | 13 | altı | sağ üst yuvarlak köşe | 5.89 sn dönüş başladı (okuma 13), 88° / 450 ms |
| 5.92 | 5.92 | Sol | 13 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.25 | 6.26 | Sol | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.29 | 6.30 | Sol | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.70 | 6.70 | Sol | 8 | altı | çapraz sonu | 6.70 sn dönüş başladı (okuma 8), 57° / 319 ms, keskin köşe |
| 6.71 | 6.73 | Sol | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 6.93 | 6.93 | Sol | 17 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.97 | 6.98 | Sol | 20 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.62 | 7.62 | Sağ | 41 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.64 | 7.64 | Sağ | 39 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.93 | 7.94 | Sağ | 24 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.97 | 7.98 | Sağ | 17 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.29 | 8.29 | Sağ | 39 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.32 | 8.32 | Sağ | 37 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.76 | 8.77 | Sağ | 33 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.79 | 8.80 | Sağ | 12 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.25 | 9.26 | Sol | 16 | altı | üst kenar sonu köşesi | 9.26 sn dönüş başladı (okuma 16), 102° / 522 ms, keskin köşe |
| 9.28 | 9.29 | Sol | 14 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.70 | 9.70 | Sol | 39 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.73 | 9.73 | Sol | 25 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 9.97 | 10.01 | Sağ | 12 | altı | üst kenar sonu köşesi | 10.00 sn dönüş başladı (okuma 30), 27° / 253 ms, keskin köşe |
| 10.06 | 10.13 | Sağ | 8 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.18 | 10.19 | Sağ | 15 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 10.82 | 10.82 | Sol | 44 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.85 | 10.85 | Sol | 37 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.24 | 11.25 | Sol | 14 | altı | zikzak çıkışı | Yeni dönüş yok |
| 11.29 | 11.31 | Sol | 23 | altı | zikzak çıkışı | Yeni dönüş yok |
| 11.99 | 11.99 | Sağ | 29 | altı | zikzak 3. köşe | 11.99 sn dönüş başladı (okuma 29), 95° / 594 ms, keskin köşe |
| 12.02 | 12.02 | Sağ | 52 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.48 | 12.51 | Sağ | 9 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.54 | 12.54 | Sağ | 36 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 12.96 | 12.97 | Sol | 23 | altı | zikzak 2. köşe | 12.97 sn dönüş başladı (okuma 23), 95° / 466 ms, keskin köşe |
| 12.99 | 13.00 | Sol | 9 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 13.36 | 13.36 | Sol | 33 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.39 | 13.39 | Sol | 34 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.83 | 13.84 | Sağ | 9 | altı | zikzak 1. köşe | 13.84 sn dönüş başladı (okuma 9), 92° / 577 ms, keskin köşe |
| 13.86 | 13.87 | Sağ | 27 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.31 | 14.33 | Sağ | 9 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.36 | 14.37 | Sağ | 32 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.87 | 14.87 | Sol | 28 | altı | zikzak girişi | 14.87 sn dönüş başladı (okuma 28), 40° / 241 ms, keskin köşe |
| 14.94 | 14.98 | Sol | 9 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.04 | 15.05 | Sol | 13 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.31 | 15.31 | Sol | 27 | altı | sol kenar köşesi | 15.31 sn dönüş başladı (okuma 27), 87° / 456 ms, keskin köşe |
| 15.35 | 15.35 | Sol | 46 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.69 | 15.70 | Sol | 8 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.72 | 15.72 | Sol | 43 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.15 | 16.15 | Sağ | 33 | altı | yuvarlak kare kavşağı (2. geçiş) | 16.15 sn dönüş başladı (okuma 33), 0° / 4 ms |
| 16.15 | 16.15 | Sol | 34 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.17 | 16.17 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.19 | 16.19 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 16.67 | 16.68 | Sol | 20 | altı | yuvarlak kare 3. köşe | 16.68 sn dönüş başladı (okuma 20), 78° / 387 ms |
| 16.71 | 16.72 | Sol | 21 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 16.96 | 16.98 | Sol | 9 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.01 | 17.02 | Sol | 30 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.48 | 17.49 | Sol | 26 | altı | yuvarlak kare 2. köşe | 17.49 sn dönüş başladı (okuma 26), 66° / 330 ms |
| 17.53 | 17.55 | Sol | 21 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.72 | 17.74 | Sol | 16 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.78 | 17.78 | Sol | 10 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.04 | 18.06 | Sol | 28 | altı | yuvarlak kare 1. köşe | 18.06 sn dönüş başladı (okuma 28), 71° / 338 ms |
| 18.10 | 18.12 | Sol | 10 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.30 | 18.31 | Sol | 21 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.35 | 18.36 | Sol | 28 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.81 | 18.82 | Sağ | 24 | altı | yuvarlak kare kavşağı (1. geçiş) | 18.81 sn dönüş başladı (okuma 24), 0° / 5 ms |
| 18.81 | 18.82 | Sol | 21 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.84 | 18.85 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.84 | 18.85 | Sol | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 19.68 | 19.69 | Sağ | 11 | altı | yuvarlak kare girişi | 19.69 sn dönüş başladı (okuma 11), 80° / 451 ms |
| 19.72 | 19.73 | Sağ | 40 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 20.03 | 20.04 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.09 | 20.10 | Sağ | 33 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.56 | 20.57 | Sol | 10 | altı | sol alt yuvarlak köşe 2 | 20.57 sn dönüş başladı (okuma 10), 68° / 329 ms |
| 20.60 | 20.62 | Sol | 12 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 20.81 | 20.82 | Sol | 19 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.85 | 20.85 | Sol | 46 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.09 | 21.09 | Sol | 17 | altı | sol alt yuvarlak köşe | 21.09 sn dönüş başladı (okuma 17), 79° / 394 ms |
| 21.13 | 21.14 | Sol | 17 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.40 | 21.41 | Sol | 25 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.44 | 21.45 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.38 | 22.38 | Sol | 18 | altı | alt basamak | 22.38 sn dönüş başladı (okuma 18), 79° / 372 ms, keskin köşe |
| 22.41 | 22.42 | Sol | 22 | altı | alt basamak | Yeni dönüş yok |
| 22.66 | 22.67 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.71 | 22.71 | Sol | 24 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.20 | 23.21 | Sağ | 15 | altı | kare çıkışı | 23.21 sn dönüş başladı (okuma 15), 74° / 401 ms, keskin köşe |
| 23.24 | 23.25 | Sağ | 20 | altı | kare çıkışı | Yeni dönüş yok |
| 23.50 | 23.52 | Sağ | 9 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.55 | 23.56 | Sağ | 18 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.76 | 23.77 | Sağ | 16 | altı | sağ kare kavşağı (2. geçiş) | 23.77 sn dönüş başladı (okuma 16), 2° / 38 ms |
| 23.80 | 23.81 | Sağ | 30 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.80 | 23.81 | Sol | 27 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.84 | 23.85 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.33 | 24.33 | Sol | 23 | altı | sağ kare 3. köşe | 24.33 sn dönüş başladı (okuma 23), 84° / 417 ms, keskin köşe |
| 24.36 | 24.37 | Sol | 32 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 24.66 | 24.67 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.70 | 24.71 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 25.03 | 25.04 | Sol | 13 | altı | sağ kare 2. köşe | 25.04 sn dönüş başladı (okuma 13), 92° / 464 ms, keskin köşe |
| 25.07 | 25.07 | Sol | 52 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.41 | 25.42 | Sol | 64 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.46 | 25.46 | Sol | 46 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.78 | 25.78 | Sol | 47 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 25.81 | 25.81 | Sol | 29 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 26.19 | 26.20 | Sol | 23 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.22 | 26.22 | Sol | 45 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.55 | 26.56 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) | 26.56 sn dönüş başladı (okuma 11), 0° / 7 ms |
| 26.56 | 26.57 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.59 | 26.60 | Sağ | 27 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 26.59 | 26.60 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 27.23 | 27.23 | Sol | 17 | altı | sağ kare girişi | 27.23 sn dönüş başladı (okuma 17), 99° / 521 ms, keskin köşe |
| 27.25 | 27.27 | Sol | 12 | altı | sağ kare girişi | Yeni dönüş yok |
| 27.66 | 27.68 | Sol | 24 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.95 | 27.98 | Sağ | 9 | altı | sağ kare girişi | 27.97 sn dönüş başladı (okuma 23), 26° / 249 ms, keskin köşe |
| 28.14 | 28.16 | Sağ | 14 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 28.71 | 28.72 | Sol | 12 | altı | sağ alt yuvarlak köşe | 28.72 sn dönüş başladı (okuma 12), 70° / 328 ms |
| 28.76 | 28.77 | Sol | 20 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 28.95 | 28.97 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.00 | 29.01 | Sol | 23 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.96 | 30.10 | Sağ | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 30.06 sn dönüş başladı (okuma 31), 0° / 5 ms |
| 29.98 | 30.13 | Sol | 9 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 2.7, 8 R90C 3.4, 7 L90C 4.6, 6 GAP 5.2, 5 L90C 6.0, 4 L60S 6.8, 3 R60S 7.8, 2 R90S 8.5, 1 L90S 9.4, 34 L90S 11.0, 33 L45S 11.4, 32 R90S 12.1, 31 L90S 13.1, 30 R90S 14.0, 29 L45S 14.9, 28 L90S 15.4, 27 X 16.3, 26 L90C 16.8, 25 L90C 17.5, 24 L90C 18.2, 23 X 19.0, 22 R90C 19.8, 21 L90C 20.6, 20 L90C 21.2, 19 L90S 22.4, 18 R90S 23.3, 17 X 24.0, 16 L90S 24.4, 15 L90S 25.1, 14 L90S 25.9, 13 X 26.8, 12 L90S 27.4, 11 L90C 28.7

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test16/2026-12-01-kuzeyking-yarisma-saha-gap-test16_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test16/2026-12-01-kuzeyking-yarisma-saha-gap-test16_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test16/2026-12-01-kuzeyking-yarisma-saha-gap-test16_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/kuzeyking_yarisma_gap_test16/2026-12-01-kuzeyking-yarisma-saha-gap-test16_yon.png
