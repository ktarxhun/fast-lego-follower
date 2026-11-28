# Kosu analizi: 2026-11-28-kuzeyking-pil-ccw-kosu1

Kaynak: YOGUN bellek kaydi (1745 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 19.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11206 / 14096 mm ilerledi).
Son durum: SAG. Donus 24 (kose 22, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 7.6 sn. Ani teker komut degisimi 127 (6.5/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.6 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 16.0 sn: K algisi VAR, donus [('SAG', 0)], yon degisimi -1 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  741 |  6.4 /  2.2 |  3.4 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  808 |  1.8 /  0.6 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  725 |  7.2 /  1.9 |  4.5 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  632 |  8.5 /  2.8 | 11.0 | 0 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  760 | 13.0 /  4.3 |  0.0 | 0 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  725 |  6.0 /  2.4 |  5.0 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  671 | 12.6 /  4.7 |  6.8 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  664 | 11.9 /  3.3 | 13.7 | 1 |  90% | 0
30 R90S  -> 29 L45S  |  324 |  711 |  6.9 /  2.1 |  5.1 | 3 | 100% | 0
28 L90S  -> 27 X     |  344 |  687 | 14.0 /  5.0 |  4.7 | 1 |  89% | 1
24 L90C  -> 23 X     |  280 |  695 | 13.1 /  4.7 |  6.5 | 1 |  86% | 1
23 X     -> 22 R90C  |  452 |  799 |  3.4 /  1.0 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  799 |  5.9 /  1.7 |  2.8 | 1 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  705 | 10.7 /  4.3 |  4.6 | 2 |  96% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.17 | SOL |  +62 |  284 | 10 L90C (+8) | kose | 27/66/67/82
  2.35 | SAG |  -72 |  303 | 9 R90C (-2) | kose | 95/99/66/4
  2.96 | SAG |  -71 |  292 | 8 R90C (-7) | kose | 95/88/90/1
  4.02 | SOL |  +72 |  324 | 7 L90C (-27) | kose | 27/59/86/86
  5.10 | SOL |  +82 |  367 | 5 L90C (-12) | kose | 0/73/85/86
  5.71 | SOL |  +55 |  288 | 4 L60S (-50) | kose | 16/25/79/89
  6.49 | SAG |  -56 |  262 | 3 R60S (-32) | kose | 92/57/66/2
  7.17 | SAG |  -95 |  420 | 2 R90S (-20) | kose | 94/93/35/0
  7.86 | SOL |  +66 |  282 | 1 L90S (-17) | kose | 4/50/72/83
  8.95 | SOL | +135 |  596 | 34 L90S (-46) | kose | 29/82/71/89
  9.96 | SAG |  -94 |  450 | 32 R90S (-19) | kose | 92/64/84/23
 10.75 | SOL |  +89 |  408 | 31 L90S (-35) | kose | 5/79/79/86
 11.41 | SAG |  -96 |  405 | 30 R90S (-37) | kose | 92/89/62/21
 12.26 | SOL |  +36 |  186 | 29 L45S (-22) | kose | 20/71/83/91
 12.83 | SOL |  +94 |  431 | 28 L90S (-35) | kose | 2/64/84/87
 13.47 | SAG |   -1 |    7 | 28 L90S (+216) | ters_kipirti | 70/68/10/22
 14.03 | SOL |  +77 |  347 | 26 L90C (-12) | kose | 2/85/86/91
 14.67 | SOL |  +72 |  313 | 25 L90C (-11) | kose | 4/62/84/89
 15.29 | SOL |  +66 |  281 | 24 L90C (-14) | kose | 8/94/93/89
 15.96 | SAG |   +0 |    7 | 23 X (-74) | kavsakta | 59/78/73/16
 16.44 | SAG |  -69 |  305 | 22 R90C (-28) | kose | 97/90/65/12
 17.01 | SOL |  +72 |  338 | 21 L90C (+0) | kose | 11/62/86/90
 17.54 | SOL |  +69 |  304 | 20 L90C (+0) | kose | 3/78/84/89
 18.47 | SOL |  +88 |  408 | 19 L90S (-49) | kose | 18/74/75/86

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 25 tetik, 3 keskin komut. Tam rotada 29 dönüş.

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
| 16 | 13.47 | Sağ | 22 | 10 | Keskin | sol kenar köşesi |
| 17 | 14.03 | Sol | 2 | 85 | Yay | yuvarlak kare 3. köşe |
| 18 | 14.67 | Sol | 4 | 62 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.29 | Sol | 8 | 94 | Yay | yuvarlak kare 1. köşe |
| 20 | 15.96 | Sağ | 16 | 73 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.44 | Sağ | 12 | 65 | Yay | yuvarlak kare girişi |
| 22 | 17.01 | Sol | 11 | 62 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.54 | Sol | 3 | 78 | Yay | sol alt yuvarlak köşe |
| 24 | 18.47 | Sol | 18 | 74 | Yay | alt basamak |
| 25 | 19.26 | Sağ | 5 | 81 | Yay | kare çıkışı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sol | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.08 | 1.09 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.12 | 1.14 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.15 | 1.17 | Sol | 27 | altı | S viraj sonu | 1.17 sn dönüş başladı (okuma 27), 62° / 284 ms |
| 1.19 | 1.21 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.21 | 1.23 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.23 | 1.23 | Sağ | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.34 | 1.38 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.41 | 1.41 | Sol | 20 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.60 | 1.70 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.27 | 2.31 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.34 | 2.34 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.37 | 2.38 | Sağ | 26 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.39 | 2.40 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.54 | 2.56 | Sağ | 10 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.59 | 2.60 | Sağ | 29 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.90 | 2.91 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.94 | 2.94 | Sağ | 31 | altı | S viraj 1 | Yeni dönüş yok |
| 2.98 | 2.99 | Sağ | 34 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.16 | 3.17 | Sağ | 11 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.21 | 3.21 | Sağ | 41 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 4.02 | 4.02 | Sol | 27 | altı | kesikli bölümün alt köşesi | 4.02 sn dönüş başladı (okuma 27), 72° / 324 ms |
| 4.04 | 4.05 | Sol | 16 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.26 | 4.27 | Sol | 37 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.29 | 4.31 | Sol | 17 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.09 | 5.09 | Sol | 51 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.11 | 5.11 | Sol | 19 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.39 | 5.39 | Sol | 49 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.43 | 5.43 | Sol | 37 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.70 | 5.71 | Sol | 16 | altı | çapraz sonu | 5.71 sn dönüş başladı (okuma 16), 55° / 288 ms, keskin köşe |
| 5.73 | 5.74 | Sol | 13 | altı | çapraz sonu | Yeni dönüş yok |
| 5.92 | 5.93 | Sol | 10 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.49 | 6.49 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.51 | 6.52 | Sağ | 21 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.66 | 6.66 | Sağ | 58 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.69 | 6.70 | Sağ | 14 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.16 | 7.16 | Sağ | 47 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.18 | 7.19 | Sağ | 8 | altı | iç basamak | Yeni dönüş yok |
| 7.51 | 7.51 | Sağ | 46 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.55 | 7.55 | Sağ | 47 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.77 | 7.80 | Sol | 59 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 7.85 | 7.85 | Sol | 39 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.88 | 7.89 | Sol | 8 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.05 | 8.06 | Sol | 35 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.10 | 8.10 | Sol | 42 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.88 | 8.92 | Sol | 59 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.95 | 8.95 | Sol | 29 | altı | sol üst köşe (bitişten önce) | 8.95 sn dönüş başladı (okuma 29), 135° / 596 ms, keskin köşe |
| 8.97 | 8.97 | Sol | 22 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.48 | 9.49 | Sol | 18 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.88 | 9.91 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.96 | 9.96 | Sağ | 23 | altı | zikzak 3. köşe | 9.96 sn dönüş başladı (okuma 23), 94° / 450 ms, keskin köşe |
| 9.98 | 9.98 | Sağ | 37 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.34 | 10.34 | Sağ | 45 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.36 | 10.36 | Sağ | 55 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.74 | 10.74 | Sol | 66 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 10.77 | 10.77 | Sol | 60 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.10 | 11.10 | Sol | 34 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.34 | 11.36 | Sağ | 65 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.40 | 11.41 | Sağ | 21 | altı | zikzak 1. köşe | 11.41 sn dönüş başladı (okuma 21), 96° / 405 ms, keskin köşe |
| 11.43 | 11.44 | Sağ | 12 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.74 | 11.75 | Sağ | 14 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.77 | 11.78 | Sağ | 17 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.91 | 11.91 | Sol | 70 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.12 | 12.18 | Sağ | 56 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.12 | 12.18 | Sol | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.25 | 12.27 | Sol | 8 | altı | zikzak girişi | 12.26 sn dönüş başladı (okuma 20), 36° / 186 ms, keskin köşe |
| 12.39 | 12.41 | Sol | 12 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.79 | 12.80 | Sol | 63 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.84 | 12.85 | Sol | 9 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.19 | 13.19 | Sol | 43 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.21 | 13.22 | Sol | 15 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.45 | 13.47 | Sağ | 22 | altı | sol kenar köşesi | 13.47 sn dönüş başladı (okuma 22), 1° / 7 ms, keskin köşe |
| 13.47 | 13.47 | Sol | 15 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.48 | 13.49 | Sağ | 9 | altı | sol kenar köşesi sonrası | Kavşak |
| 13.49 | 13.49 | Sol | 45 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 47 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.04 | 14.05 | Sol | 13 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.30 | 14.32 | Sol | 15 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.59 | 14.60 | Sol | 70 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.66 | 14.66 | Sol | 55 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.69 | 14.69 | Sol | 47 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.72 | 14.73 | Sağ | 67 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.76 | 14.77 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.80 | 14.80 | Sol | 72 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.82 | 14.84 | Sol | 69 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.91 | 14.91 | Sol | 58 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.93 | 14.94 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.28 | 15.29 | Sol | 8 | altı | yuvarlak kare 1. köşe | 15.29 sn dönüş başladı (okuma 8), 66° / 281 ms |
| 15.31 | 15.32 | Sol | 12 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.36 | 15.37 | Sağ | 65 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.49 | 15.50 | Sol | 37 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.52 | 15.53 | Sol | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.96 | 15.96 | Sol | 59 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.96 | 15.96 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) | 15.96 sn dönüş başladı (okuma 16), 0° / 7 ms |
| 15.97 | 15.99 | Sol | 8 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 15.99 | 15.99 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.37 | 16.40 | Sağ | 53 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.43 | 16.44 | Sağ | 12 | altı | yuvarlak kare girişi | 16.44 sn dönüş başladı (okuma 12), 69° / 305 ms |
| 16.47 | 16.48 | Sağ | 37 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.66 | 16.67 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.70 | 16.71 | Sağ | 30 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.95 | 16.96 | Sol | 60 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.01 | 17.01 | Sol | 11 | altı | sol alt yuvarlak köşe 2 | 17.01 sn dönüş başladı (okuma 11), 72° / 338 ms |
| 17.03 | 17.04 | Sol | 22 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.26 | 17.28 | Sol | 26 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.53 | 17.53 | Sol | 50 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.57 | 17.57 | Sol | 20 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.76 | 17.77 | Sol | 33 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.82 | 17.82 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.47 | 18.47 | Sol | 18 | altı | alt basamak | 18.47 sn dönüş başladı (okuma 18), 88° / 408 ms, keskin köşe |
| 18.49 | 18.49 | Sol | 33 | altı | alt basamak | Yeni dönüş yok |
| 18.82 | 18.82 | Sol | 55 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 18.84 | 18.84 | Sol | 55 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.23 | 19.23 | Sol | 69 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.25 | 19.25 | Sağ | 53 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.29 | 19.29 | Sağ | 62 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.1, 6 GAP 4.6, 5 L90C 5.1, 4 L60S 5.8, 3 R60S 6.6, 2 R90S 7.2, 1 L90S 7.9, 34 L90S 9.0, 33 L45S 9.4, 32 R90S 10.1, 31 L90S 10.8, 30 R90S 11.5, 29 L45S 12.3, 28 L90S 12.9, 27 X 13.8, 26 L90C 14.0, 25 L90C 14.7, 24 L90C 15.3, 23 X 16.1, 22 R90C 16.5, 21 L90C 17.0, 20 L90C 17.5, 19 L90S 18.6, 18 R90S 19.4

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1_kart.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1_donusler.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1_genel.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu1_yon.png
