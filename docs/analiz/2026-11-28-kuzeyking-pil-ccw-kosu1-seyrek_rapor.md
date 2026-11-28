# Kosu analizi: 2026-11-28-kuzeyking-pil-ccw-kosu1-seyrek

Kaynak: seyrek KZK satirlari (353 satir; donus icleri yok). Yon: saat yonu tersi (CCW). Sure 25.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 24.84 sn.
Son durum: DUR_SAHA_DISI. Donus 28 (kose 28, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.6 sn. Ani teker komut degisimi 110 (4.3/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.7 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 23 X, 16.0 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti
- eleman 17 X, 19.9 sn: K algisi yok, donus -, yon degisimi +7 -> duz gecti
- eleman 13 X, 22.3 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  745 |  6.0 /  2.3 |  0.0 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  798 |  2.0 /  0.7 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  657 | 10.0 /  3.7 |  4.2 | 0 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  634 |  4.0 /  1.9 |  0.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  764 | 13.0 /  4.3 |  0.0 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  725 |  5.0 /  2.2 |  5.4 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  671 | 11.0 /  4.3 |  9.6 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  647 | 12.0 /  4.9 |  9.9 | 1 |  75% | 0
30 R90S  -> 29 L45S  |  324 |  705 |  6.0 /  2.2 |  5.5 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  674 | 14.0 /  4.8 |  5.6 | 1 |  75% | 0
24 L90C  -> 23 X     |  280 |  706 | 13.0 /  5.1 |  6.9 | 1 |  67% | 0
23 X     -> 22 R90C  |  452 |  800 |  3.0 /  1.0 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  795 |  4.0 /  1.4 |  0.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  688 | 11.0 /  4.2 |  7.1 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  784 |  1.0 /  0.4 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  725 |  8.0 /  3.1 |  6.8 | 1 |  67% | 0
13 X     -> 12 L90S  |  388 |  779 |  4.0 /  1.5 |  0.0 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  744 | 17.0 /  5.6 |  2.6 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  805 |  8.0 /  2.5 |  2.1 | 0 |  67% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.17 | SOL |  +58 |  271 | 10 L90C (+8) | kose | 27/66/67/82
  2.35 | SAG |  -64 |  291 | 9 R90C (+6) | kose | 95/99/66/4
  2.96 | SAG |  -66 |  279 | 8 R90C (+9) | kose | 95/88/90/1
  4.02 | SOL |  +69 |  314 | 7 L90C (-3) | kose | 27/59/86/86
  5.10 | SOL |  +79 |  357 | 5 L90C (+4) | kose | 0/73/85/86
  5.71 | SOL |  +51 |  278 | 4 L60S (-9) | kose | 16/25/79/89
  6.49 | SAG |  -51 |  250 | 3 R60S (-8) | kose | 92/57/66/2
  7.17 | SAG |  -92 |  408 | 2 R90S (-14) | kose | 94/93/35/0
  7.86 | SOL |  +61 |  270 | 1 L90S (-1) | kose | 4/50/72/83
  8.95 | SOL | +133 |  585 | 34 L90S (-6) | kose | 29/82/71/89
  9.96 | SAG |  -93 |  440 | 32 R90S (-11) | kose | 92/64/84/23
 10.75 | SOL |  +87 |  399 | 31 L90S (+5) | kose | 5/79/79/86
 11.41 | SAG |  -93 |  395 | 30 R90S (-13) | kose | 92/89/62/21
 12.26 | SOL |  +33 |  176 | 29 L45S (-14) | kose | 20/71/83/91
 12.83 | SOL |  +92 |  421 | 28 L90S (-3) | kose | 2/64/84/87
 14.03 | SOL |  +74 |  334 | 26 L90C (+4) | kose | 2/85/86/91
 14.66 | SOL |  +69 |  303 | 25 L90C (+5) | kose | 4/62/84/89
 15.29 | SOL |  +62 |  268 | 24 L90C (+10) | kose | 8/94/93/89
 16.44 | SAG |  -66 |  292 | 22 R90C (-8) | kose | 97/90/65/12
 17.01 | SOL |  +70 |  327 | 21 L90C (+16) | kose | 11/62/86/90
 17.54 | SOL |  +65 |  293 | 20 L90C (+13) | kose | 3/78/84/89
 18.47 | SOL |  +85 |  397 | 19 L90S (-9) | kose | 18/74/75/86
 19.26 | SAG |  -90 |  433 | 18 R90S (-6) | kose | 83/65/81/5
 20.37 | SOL |  +96 |  448 | 16 L90S (-5) | kose | 0/8/82/89
 21.07 | SOL |  +72 |  335 | 15 L90S (+12) | kose | 0/33/1/91
 21.65 | SOL |  +83 |  371 | 14 L90S (-24) | kose | 0/56/89/87
 22.90 | SOL |  +97 |  476 | 12 L90S (-8) | kose | 0/35/82/87
 24.15 | SOL |  +48 |  214 | 11 L90C (+20) | kose | 17/82/95/90

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 6 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.17 | Sol | 27 | 66 | Yay | S viraj sonu |
| 2 | 2.35 | Sağ | 4 | 66 | Yay | S viraj 2 |
| 3 | 2.96 | Sağ | 1 | 90 | Yay | S viraj 1 |
| 4 | 4.02 | Sol | 27 | 59 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.10 | Sol | 0 | 73 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.71 | Sol | 16 | 25 | Keskin | çapraz sonu |
| 7 | 6.49 | Sağ | 2 | 66 | Yay | çapraz başlangıcı |
| 8 | 7.17 | Sağ | 0 | 35 | Keskin | iç basamak |
| 9 | 7.86 | Sol | 4 | 50 | Yay | üst kenar sonu köşesi |
| 10 | 8.95 | Sol | 29 | 82 | Yay | sol üst köşe (bitişten önce) |
| 11 | 9.96 | Sağ | 23 | 84 | Yay | zikzak 3. köşe |
| 12 | 10.75 | Sol | 5 | 79 | Yay | zikzak 2. köşe |
| 13 | 11.41 | Sağ | 21 | 62 | Yay | zikzak 1. köşe |
| 14 | 12.26 | Sol | 20 | 71 | Yay | zikzak girişi |
| 15 | 12.83 | Sol | 2 | 64 | Yay | sol kenar köşesi |
| 16 | 13.47 | Sağ | 22 | 10 | Keskin | sol kenar köşesi sonrası |
| 17 | 14.03 | Sol | 2 | 85 | Yay | yuvarlak kare 3. köşe |
| 18 | 14.66 | Sol | 4 | 62 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.29 | Sol | 8 | 94 | Yay | yuvarlak kare 1. köşe |
| 20 | 15.96 | Sağ | 16 | 73 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.44 | Sağ | 12 | 65 | Yay | yuvarlak kare girişi |
| 22 | 17.01 | Sol | 11 | 62 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.54 | Sol | 3 | 78 | Yay | sol alt yuvarlak köşe |
| 24 | 18.47 | Sol | 18 | 74 | Yay | alt basamak |
| 25 | 19.26 | Sağ | 5 | 81 | Yay | kare çıkışı |
| 26 | 19.85 | Sol | 21 | 69 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 20.37 | Sol | 0 | 8 | Keskin | sağ kare 3. köşe |
| 28 | 21.07 | Sol | 0 | 33 | Keskin | sağ kare 2. köşe |
| 29 | 21.65 | Sol | 0 | 56 | Yay | sağ kare 1. köşe |
| 30 | 22.27 | Sağ | 8 | 78 | Yay | sağ kare kavşağı (1. geçiş) |
| 31 | 22.90 | Sol | 0 | 35 | Keskin | sağ kare girişi |
| 32 | 24.15 | Sol | 17 | 82 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.11 | 0.11 | Sağ | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.11 | 0.11 | Sol | 49 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.16 | 1.17 | Sol | 27 | altı | S viraj sonu | 1.17 sn dönüş başladı (okuma 27), 58° / 271 ms |
| 1.65 | 1.70 | Sol | 63 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.27 | 2.27 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.90 | 2.95 | Sağ | 31 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.02 | 4.02 | Sol | 27 | altı | kesikli bölümün alt köşesi | 4.02 sn dönüş başladı (okuma 27), 69° / 314 ms |
| 5.71 | 5.71 | Sol | 16 | altı | çapraz sonu | 5.71 sn dönüş başladı (okuma 16), 51° / 278 ms, keskin köşe |
| 7.15 | 7.15 | Sağ | 47 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.78 | 7.78 | Sol | 63 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.90 | 8.95 | Sol | 29 | altı | sol üst köşe (bitişten önce) | 8.95 sn dönüş başladı (okuma 29), 133° / 585 ms, keskin köşe |
| 9.89 | 9.89 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.96 | 9.96 | Sağ | 23 | altı | zikzak 3. köşe | 9.96 sn dönüş başladı (okuma 23), 93° / 440 ms, keskin köşe |
| 11.35 | 11.41 | Sağ | 21 | altı | zikzak 1. köşe | 11.41 sn dönüş başladı (okuma 21), 93° / 395 ms, keskin köşe |
| 11.91 | 11.91 | Sol | 70 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.12 | 12.17 | Sağ | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.12 | 12.17 | Sol | 62 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.26 | 12.26 | Sol | 20 | altı | zikzak girişi | 12.26 sn dönüş başladı (okuma 20), 33° / 176 ms, keskin köşe |
| 12.79 | 12.79 | Sol | 67 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.46 | 13.47 | Sağ | 22 | altı | sol kenar köşesi sonrası | 13.47 sn dönüş başladı (okuma 22) |
| 13.47 | 13.47 | Sol | 15 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.28 | 15.29 | Sol | 8 | altı | yuvarlak kare 1. köşe | 15.29 sn dönüş başladı (okuma 8), 62° / 268 ms |
| 15.96 | 15.96 | Sol | 59 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.96 | 15.96 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) | 15.96 sn dönüş başladı (okuma 16) |
| 16.38 | 16.44 | Sağ | 12 | altı | yuvarlak kare girişi | 16.44 sn dönüş başladı (okuma 12), 66° / 292 ms |
| 16.95 | 16.95 | Sol | 60 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.01 | 17.01 | Sol | 11 | altı | sol alt yuvarlak köşe 2 | 17.01 sn dönüş başladı (okuma 11), 70° / 327 ms |
| 18.47 | 18.47 | Sol | 18 | altı | alt basamak | 18.47 sn dönüş başladı (okuma 18), 85° / 397 ms, keskin köşe |
| 19.23 | 19.23 | Sol | 69 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.85 | 19.87 | Sol | 21 | altı | sağ kare kavşağı (2. geçiş) | 19.85 sn dönüş başladı (okuma 21) |
| 19.87 | 19.87 | Sağ | 28 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.27 | 22.27 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.27 | 22.27 | Sağ | 8 | altı | sağ kare kavşağı (1. geçiş) | 22.27 sn dönüş başladı (okuma 8) |
| 22.33 | 22.33 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 30 | altı | sağ kare girişi | Yeni dönüş yok |
| 24.15 | 24.15 | Sol | 17 | altı | sağ alt yuvarlak köşe | 24.15 sn dönüş başladı (okuma 17), 48° / 214 ms |
| 24.62 | 24.62 | Sol | 40 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.25 | 25.27 | Sağ | 27 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 25.26 sn dönüş başladı (okuma 27) |
| 25.25 | 25.27 | Sol | 30 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.3, 8 R90C 2.9, 7 L90C 4.3, 6 GAP 4.6, 5 L90C 5.1, 4 L60S 6.0, 3 R60S 6.7, 2 R90S 7.6, 1 L90S 8.1, 34 L90S 9.5, 33 L45S 9.5, 32 R90S 10.4, 31 L90S 10.7, 30 R90S 11.8, 29 L45S 12.4, 28 L90S 13.3, 27 X 13.8, 26 L90C 14.0, 25 L90C 14.7, 24 L90C 15.3, 23 X 16.1, 22 R90C 16.7, 21 L90C 17.0, 20 L90C 17.5, 19 L90S 18.9, 18 R90S 19.7, 17 X 20.0, 16 L90S 20.8, 15 L90S 21.1, 14 L90S 22.0, 13 X 22.4, 12 L90S 23.4, 11 L90C 24.1

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1-seyrek_kart.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1-seyrek_donusler.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1-seyrek_genel.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1-seyrek_yon.png
