# Kosu analizi: 2026-11-28-kuzeyking-pil-ccw-kosu2

Kaynak: YOGUN bellek kaydi (2273 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 25.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 25.16 sn.
Son durum: DUR. Donus 33 (kose 28, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.2 sn. Ani teker komut degisimi 198 (7.7/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 13.8 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 16.2 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +2 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 20.1 sn: K algisi yok, donus -, yon degisimi +7 -> duz gecti
- eleman 13 X, 22.7 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  755 |  5.3 /  1.6 |  3.4 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  810 |  2.1 /  0.9 |  0.0 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  742 |  5.1 /  1.2 |  0.0 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  644 | 13.1 /  4.5 |  8.8 | 0 |  87% | 1
 1 L90S  -> 34 L90S  |  616 |  783 |  8.6 /  2.6 |  0.0 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  767 |  1.5 /  0.5 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  658 | 13.3 /  4.3 | 11.3 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  641 | 14.9 /  4.2 | 13.3 | 2 |  82% | 0
30 R90S  -> 29 L45S  |  324 |  727 |  5.6 /  1.6 |  5.1 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  678 | 13.8 /  5.2 |  4.6 | 3 |  87% | 1
24 L90C  -> 23 X     |  280 |  700 | 12.4 /  4.6 |  6.4 | 3 |  90% | 1
23 X     -> 22 R90C  |  452 |  806 |  1.9 /  0.6 |  0.0 | 0 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  746 |  6.1 /  1.9 |  3.7 | 2 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  744 |  4.2 /  1.6 |  5.4 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  762 |  2.0 /  0.6 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  718 |  8.1 /  2.9 |  6.3 | 1 |  90% | 1
13 X     -> 12 L90S  |  388 |  781 |  3.7 /  1.1 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  722 | 21.8 /  7.0 |  2.2 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  813 |  5.1 /  1.6 |  2.0 | 1 |  74% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.17 | SOL |  +66 |  310 | 10 L90C (+4) | kose | 8/72/67/83
  2.36 | SAG |  -77 |  344 | 9 R90C (-11) | kose | 93/97/80/3
  3.03 | SAG |  -72 |  313 | 8 R90C (+7) | kose | 95/83/55/1
  4.10 | SOL |  +80 |  370 | 7 L90C (-21) | kose | 12/73/86/87
  5.24 | SOL |  +80 |  375 | 5 L90C (-23) | kose | 27/40/98/91
  5.91 | SOL |  +52 |  264 | 4 L60S (-28) | kose | 0/64/68/87
  6.66 | SAG |  -56 |  281 | 3 R60S (-23) | kose | 95/82/89/0
  7.33 | SAG |  -98 |  441 | 2 R90S (-20) | kose | 95/86/23/0
  8.02 | SOL |  +70 |  314 | 1 L90S (-144) | kose | 7/4/90/88
  9.10 | SOL | +131 |  567 | 34 L90S (-38) | kose | 29/83/87/83
 10.07 | SAG |  -96 |  441 | 32 R90S (-28) | kose | 91/63/49/5
 10.84 | SOL |  +95 |  462 | 31 L90S (-29) | kose | 20/76/82/86
 11.55 | SAG |  -98 |  426 | 30 R90S (-34) | kose | 95/94/6/3
 12.41 | SOL |  +39 |  197 | 29 L45S (-26) | kose | 8/83/90/94
 12.99 | SOL |  +92 |  431 | 28 L90S (-31) | kose | 22/82/88/86
 13.61 | SAG |   -1 |   15 | 28 L90S (+214) | ters_kipirti | 90/71/1/13
 14.18 | SOL |  +81 |  386 | 26 L90C (-17) | kose | 11/44/77/89
 14.89 | SOL |  +73 |  330 | 25 L90C (+7) | kose | 16/19/94/88
 15.52 | SOL |  +66 |  278 | 24 L90C (-4) | kose | 0/89/94/92
 16.20 | SOL |   +0 |    4 | 23 X (-75) | kavsakta | 1/52/74/46
 16.68 | SAG |  -69 |  306 | 22 R90C (-5) | kose | 96/85/73/7
 17.24 | SOL |  +65 |  287 | 21 L90C (+0) | kose | 28/65/90/85
 17.77 | SOL |  +68 |  292 | 20 L90C (-30) | kose | 0/93/95/90
 18.75 | SOL |  +82 |  377 | 19 L90S (-41) | kose | 15/56/92/86
 19.50 | SAG |  -90 |  434 | 18 R90S (-47) | kose | 88/59/63/7
 20.09 | SOL |   +0 |    7 | 17 X (-110) | kavsakta | 0/61/80/82
 20.59 | SOL |  +88 |  407 | 16 L90S (-36) | kose | 0/71/79/87
 21.24 | SOL |  +92 |  472 | 15 L90S (-53) | kose | 14/56/87/69
 21.97 | SOL |  +82 |  387 | 14 L90S (-42) | kose | 27/81/50/90
 22.59 | SAG |   -0 |    5 | 13 X (-124) | kavsakta | 36/86/67/4
 23.21 | SOL |  +92 |  430 | 12 L90S (-44) | kose | 0/30/88/83
 24.42 | SOL |  +61 |  277 | 11 L90C (-7) | kose | 28/50/86/90
 25.58 | SOL |   -0 |    4 | - | duzeltme | 24/0/43/36

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.17 | Sol | 8 | 72 | Yay | S viraj sonu |
| 2 | 2.36 | Sağ | 3 | 80 | Yay | S viraj 2 |
| 3 | 3.03 | Sağ | 1 | 55 | Yay | S viraj 1 |
| 4 | 4.10 | Sol | 12 | 73 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.24 | Sol | 27 | 40 | Keskin | sağ üst yuvarlak köşe |
| 6 | 5.91 | Sol | 0 | 64 | Yay | çapraz sonu |
| 7 | 6.66 | Sağ | 0 | 89 | Yay | çapraz başlangıcı |
| 8 | 7.33 | Sağ | 0 | 23 | Keskin | iç basamak |
| 9 | 8.02 | Sol | 7 | 4 | Keskin | üst kenar sonu köşesi |
| 10 | 9.10 | Sol | 29 | 83 | Yay | sol üst köşe (bitişten önce) |
| 11 | 10.07 | Sağ | 5 | 49 | Keskin | zikzak 3. köşe |
| 12 | 10.84 | Sol | 20 | 76 | Yay | zikzak 2. köşe |
| 13 | 11.55 | Sağ | 3 | 6 | Keskin | zikzak 1. köşe |
| 14 | 12.41 | Sol | 8 | 83 | Yay | zikzak girişi |
| 15 | 12.99 | Sol | 22 | 82 | Yay | sol kenar köşesi |
| 16 | 13.61 | Sağ | 13 | 1 | Keskin | sol kenar köşesi |
| 17 | 14.18 | Sol | 11 | 44 | Keskin | yuvarlak kare 3. köşe |
| 18 | 14.89 | Sol | 16 | 19 | Keskin | yuvarlak kare 2. köşe |
| 19 | 15.52 | Sol | 0 | 89 | Yay | yuvarlak kare 1. köşe |
| 20 | 16.20 | Sol | 1 | 52 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.68 | Sağ | 7 | 73 | Yay | yuvarlak kare girişi |
| 22 | 17.24 | Sol | 28 | 65 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.77 | Sol | 0 | 93 | Yay | sol alt yuvarlak köşe |
| 24 | 18.75 | Sol | 15 | 56 | Yay | alt basamak |
| 25 | 19.50 | Sağ | 7 | 63 | Yay | kare çıkışı |
| 26 | 20.09 | Sol | 0 | 61 | Yay | sağ kare kavşağı (2. geçiş) |
| 27 | 20.59 | Sol | 0 | 71 | Yay | sağ kare 3. köşe |
| 28 | 21.24 | Sol | 14 | 56 | Yay | sağ kare 2. köşe |
| 29 | 21.97 | Sol | 27 | 81 | Yay | sağ kare 1. köşe |
| 30 | 22.59 | Sağ | 4 | 67 | Yay | sağ kare kavşağı (1. geçiş) |
| 31 | 23.21 | Sol | 0 | 30 | Keskin | sağ kare girişi |
| 32 | 24.42 | Sol | 28 | 50 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.09 | 0.14 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.08 | 1.10 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.12 | 1.12 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.16 | 1.17 | Sol | 8 | altı | S viraj sonu | 1.17 sn dönüş başladı (okuma 8), 66° / 310 ms |
| 1.20 | 1.23 | Sol | 30 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.39 | 1.41 | Sol | 33 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.43 | 1.44 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.64 | 1.75 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.28 | 2.32 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.35 | 2.35 | Sağ | 39 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.38 | 2.39 | Sağ | 32 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.42 | 2.43 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.61 | 2.67 | Sağ | 25 | altı | S viraj 1 | Yeni dönüş yok |
| 2.96 | 2.97 | Sağ | 55 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.02 | 3.02 | Sağ | 31 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.05 | 3.06 | Sağ | 41 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.25 | 3.26 | Sağ | 32 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.29 | 3.30 | Sağ | 14 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.09 | 4.10 | Sol | 12 | altı | kesikli bölümün alt köşesi | 4.10 sn dönüş başladı (okuma 12), 80° / 370 ms |
| 4.12 | 4.12 | Sol | 37 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.38 | 4.39 | Sol | 25 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.41 | 4.43 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.17 | 5.21 | Sol | 61 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.24 | 5.24 | Sol | 27 | altı | sağ üst yuvarlak köşe | 5.24 sn dönüş başladı (okuma 27), 80° / 375 ms |
| 5.26 | 5.26 | Sol | 38 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.56 | 5.56 | Sol | 50 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.90 | 5.90 | Sol | 40 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 5.93 | 5.94 | Sol | 28 | altı | çapraz sonu | Yeni dönüş yok |
| 6.07 | 6.09 | Sol | 10 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 28 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.65 | 6.65 | Sağ | 34 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.68 | 6.69 | Sağ | 23 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.84 | 6.85 | Sağ | 18 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.88 | 6.89 | Sağ | 16 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.33 | 7.33 | Sağ | 42 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 7.34 | 7.36 | Sağ | 15 | altı | iç basamak | Yeni dönüş yok |
| 7.70 | 7.71 | Sağ | 21 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.73 | 7.73 | Sağ | 29 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.94 | 7.99 | Sol | 62 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.02 | 8.02 | Sol | 45 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.06 | 8.06 | Sol | 41 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.26 | 8.26 | Sol | 61 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.30 | 8.30 | Sol | 51 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.03 | 9.07 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.10 | 9.10 | Sol | 29 | altı | sol üst köşe (bitişten önce) | 9.10 sn dönüş başladı (okuma 29), 131° / 567 ms, keskin köşe |
| 9.12 | 9.12 | Sol | 24 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.60 | 9.60 | Sol | 29 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.62 | 9.62 | Sol | 52 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.98 | 10.02 | Sağ | 58 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.06 | 10.06 | Sağ | 51 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.09 | 10.09 | Sağ | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.43 | 10.43 | Sağ | 42 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.45 | 10.46 | Sağ | 11 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.84 | 10.84 | Sol | 20 | altı | zikzak 2. köşe | 10.84 sn dönüş başladı (okuma 20), 95° / 462 ms, keskin köşe |
| 10.86 | 10.86 | Sol | 36 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.23 | 11.23 | Sol | 26 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.25 | 11.25 | Sol | 23 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.55 | 11.55 | Sağ | 43 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.57 | 11.59 | Sağ | 36 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.91 | 11.91 | Sağ | 9 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.93 | 11.94 | Sağ | 21 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.08 | 12.10 | Sol | 68 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.28 | 12.34 | Sağ | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.28 | 12.34 | Sol | 59 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.39 | 12.41 | Sol | 8 | altı | zikzak girişi | 12.41 sn dönüş başladı (okuma 8), 39° / 197 ms, keskin köşe |
| 12.45 | 12.49 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.54 | 12.55 | Sol | 17 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.95 | 12.96 | Sol | 64 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.99 | 12.99 | Sol | 22 | altı | sol kenar köşesi | 12.99 sn dönüş başladı (okuma 22), 92° / 431 ms, keskin köşe |
| 13.01 | 13.01 | Sol | 35 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.35 | 13.35 | Sol | 48 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.38 | 13.38 | Sol | 46 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.60 | 13.61 | Sağ | 13 | altı | sol kenar köşesi | 13.61 sn dönüş başladı (okuma 13), 1° / 15 ms, keskin köşe |
| 13.62 | 13.62 | Sol | 53 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.64 | 13.64 | Sağ | 23 | altı | sol kenar köşesi sonrası | Kavşak |
| 13.65 | 13.65 | Sol | 64 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.17 | 14.18 | Sol | 11 | altı | yuvarlak kare 3. köşe | 14.18 sn dönüş başladı (okuma 11), 81° / 386 ms |
| 14.20 | 14.20 | Sol | 45 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.48 | 14.48 | Sol | 33 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.50 | 14.50 | Sol | 31 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.80 | 14.82 | Sol | 71 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.88 | 14.89 | Sol | 16 | altı | yuvarlak kare 2. köşe | 14.89 sn dönüş başladı (okuma 16), 73° / 330 ms |
| 14.91 | 14.91 | Sol | 32 | altı | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.94 | 14.94 | Sağ | 61 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 14.97 | 14.98 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.07 | 15.09 | Sol | 65 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.15 | 15.15 | Sol | 52 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.19 | 15.19 | Sol | 27 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.51 | 15.52 | Sol | 30 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.54 | 15.55 | Sol | 26 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.57 | 15.59 | Sağ | 65 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.71 | 15.72 | Sol | 17 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 15.76 | 15.77 | Sol | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.19 | 16.19 | Sol | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.20 | 16.20 | Sağ | 46 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.22 | 16.23 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.62 | 16.63 | Sağ | 53 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.67 | 16.67 | Sağ | 44 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 16.70 | 16.72 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.89 | 16.91 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.94 | 16.96 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.16 | 17.18 | Sol | 57 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.24 | 17.24 | Sol | 28 | altı | sol alt yuvarlak köşe 2 | 17.24 sn dönüş başladı (okuma 28), 65° / 287 ms |
| 17.26 | 17.27 | Sol | 14 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 17.44 | 17.45 | Sol | 18 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.48 | 17.49 | Sol | 16 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.75 | 17.75 | Sol | 34 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.80 | 17.81 | Sol | 32 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.96 | 17.98 | Sol | 17 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.03 | 18.03 | Sol | 60 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.75 | 18.75 | Sol | 15 | altı | alt basamak | 18.75 sn dönüş başladı (okuma 15), 82° / 377 ms, keskin köşe |
| 18.77 | 18.77 | Sol | 30 | altı | alt basamak | Yeni dönüş yok |
| 19.05 | 19.05 | Sol | 42 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 19.49 | 19.49 | Sağ | 54 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.52 | 19.52 | Sağ | 59 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 19.85 | 19.86 | Sağ | 16 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 19.88 | 19.88 | Sağ | 29 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.09 | 20.09 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.10 | 20.10 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.10 | 20.11 | Sol | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.12 | 20.13 | Sağ | 15 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.60 | 20.60 | Sol | 20 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 20.93 | 20.93 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 20.96 | 20.96 | Sol | 59 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 21.20 | 21.24 | Sağ | 65 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.24 | 21.24 | Sol | 14 | altı | sağ kare 2. köşe | 21.24 sn dönüş başladı (okuma 14), 92° / 472 ms, keskin köşe |
| 21.27 | 21.27 | Sol | 44 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.64 | 21.64 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.67 | 21.67 | Sol | 40 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 21.97 | 21.97 | Sol | 27 | altı | sağ kare 1. köşe | 21.97 sn dönüş başladı (okuma 27), 82° / 387 ms, keskin köşe |
| 21.99 | 21.99 | Sol | 38 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 22.28 | 22.28 | Sol | 46 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.31 | 22.31 | Sol | 54 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.58 | 22.58 | Sağ | 46 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.59 | 22.59 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.61 | 22.61 | Sol | 34 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.65 | 22.66 | Sol | 59 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.16 | 23.18 | Sol | 71 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.21 | 23.21 | Sol | 51 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.23 | 23.24 | Sol | 14 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.58 | 23.58 | Sol | 29 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.36 | 24.38 | Sol | 62 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.42 | 24.42 | Sol | 28 | altı | sağ alt yuvarlak köşe | 24.42 sn dönüş başladı (okuma 28), 61° / 277 ms |
| 24.45 | 24.46 | Sol | 25 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.59 | 24.62 | Sol | 11 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 24.64 | 24.66 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.54 | 25.61 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 25.58 sn dönüş başladı (okuma 24), 0° / 4 ms |
| 25.54 | 25.63 | Sağ | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.4, 8 R90C 3.0, 7 L90C 4.1, 6 GAP 4.7, 5 L90C 5.3, 4 L60S 6.0, 3 R60S 6.7, 2 R90S 7.4, 1 L90S 8.1, 34 L90S 9.2, 33 L45S 9.6, 32 R90S 10.2, 31 L90S 10.9, 30 R90S 11.6, 29 L45S 12.5, 28 L90S 13.0, 27 X 13.9, 26 L90C 14.2, 25 L90C 14.9, 24 L90C 15.5, 23 X 16.3, 22 R90C 16.7, 21 L90C 17.2, 20 L90C 17.8, 19 L90S 18.8, 18 R90S 19.6, 17 X 20.3, 16 L90S 20.7, 15 L90S 21.4, 14 L90S 22.1, 13 X 22.8, 12 L90S 23.3, 11 L90C 24.4

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu2_kart.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu2_donusler.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu2_genel.png
- docs/analiz/2026-11-28-kuzeyking-pil-ccw-kosu2_yon.png
