# Kosu analizi: 2026-11-28-sim-pyb2-64mm-v3-pdf-ccw

Kaynak: YOGUN bellek kaydi (2368 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 23.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 94, siyah 30.
Hizalama: robot ve rota yonu arasinda ortalama 3.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: 22.94 sn.
Son durum: T. Donus 34 (kose 33, duzlukte duzeltme 1, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.9 sn. Ani teker komut degisimi 128 (5.5/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 12.4 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 23 X, 14.6 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 17 X, 18.6 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 13 X, 20.8 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  752 |  4.3 /  1.3 |  6.6 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  778 | 10.7 /  3.7 |  3.6 | 1 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  756 | 10.5 /  3.5 |  3.7 | 1 |  97% | 1
 2 R90S  ->  1 L90S  |  316 |  711 |  4.1 /  1.4 |  0.0 | 1 |  81% | 1
 1 L90S  -> 34 L90S  |  616 |  775 |  7.8 /  2.9 |  2.5 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  614 |  2.4 /  0.8 | 20.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  627 |  4.7 /  1.6 |  0.0 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  615 |  5.8 /  2.1 |  8.1 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  679 |  5.3 /  1.6 |  5.3 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  640 |  7.4 /  2.1 | 10.4 | 0 | 100% | 0
24 L90C  -> 23 X     |  280 |  668 | 10.3 /  3.9 |  6.6 | 3 |  84% | 1
23 X     -> 22 R90C  |  452 |  822 |  2.2 /  0.8 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  783 | 14.2 /  4.5 |  3.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  670 |  6.0 /  2.0 |  7.5 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  786 |  5.1 /  1.7 |  6.1 | 1 | 100% | 0
14 L90S  -> 13 X     |  288 |  631 |  6.5 /  2.4 |  6.1 | 2 |  85% | 1
13 X     -> 12 L90S  |  388 |  817 |  3.9 /  1.3 |  6.8 | 0 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  755 |  6.6 /  2.1 |  6.0 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  786 |  4.1 /  1.6 |  4.4 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.73 | SOL |  +78 |  374 | 10 L90C (-47) | kose | 34/94/94/94
  1.70 | SAG |  -79 |  376 | 9 R90C (-45) | kose | 94/94/94/32
  2.23 | SAG |  -67 |  342 | 8 R90C (-26) | kose | 94/94/76/26
  3.18 | SOL |  +83 |  392 | 7 L90C (-52) | kose | 33/94/94/94
  4.20 | SAG |  -14 |  130 | 6 GAP (+270) | duzeltme | 94/94/94/33
  4.38 | SOL |  +86 |  434 | 5 L90C (-60) | kose | 3/94/94/94
  5.07 | SOL |  +45 |  224 | 4 L60S (-127) | kose | 28/26/94/94
  5.86 | SAG |  -47 |  264 | 3 R60S (-62) | kose | 94/94/94/30
  6.29 | SAG |  -66 |  332 | 3 R60S (+131) | kose | 94/8/23/28
  6.98 | SOL |  +65 |  318 | 1 L90S (-135) | kose | 30/0/0/94
  8.02 | SOL |  +83 |  366 | 34 L90S (-53) | kose | 30/7/94/94
  8.62 | SOL |  +25 |  178 | 33 L45S (-10) | kose | 37/94/94/94
  9.06 | SAG |  -68 |  318 | 32 R90S (-36) | kose | 94/94/30/34
  9.73 | SOL |  +65 |  318 | 31 L90S (-40) | kose | 30/0/0/94
 10.40 | SAG |  -65 |  316 | 30 R90S (-37) | kose | 94/6/0/29
 11.16 | SOL |  +32 |  200 | 29 L45S (-42) | kose | 30/94/94/94
 11.46 | SOL |  +53 |  292 | 28 L90S (-26) | kose | 30/0/0/94
 12.10 | SOL |   +1 |   44 | 28 L90S (+77) | kose | 23/94/94/94
 12.59 | SOL |  +74 |  360 | 26 L90C (-34) | kose | 37/94/94/94
 13.21 | SOL |  +77 |  372 | 25 L90C (-53) | kose | 35/94/94/94
 13.77 | SOL |  +75 |  370 | 24 L90C (-67) | kose | 29/85/94/94
 14.42 | SOL |   +1 |   24 | 24 L90C (+281) | kose | 15/0/94/94
 15.14 | SAG |  -79 |  376 | 22 R90C (-41) | kose | 94/94/94/34
 15.79 | SOL |  +73 |  356 | 21 L90C (-26) | kose | 29/94/94/94
 16.27 | SOL |  +66 |  346 | 20 L90C (-18) | kose | 22/54/94/94
 17.29 | SOL |  +71 |  326 | 19 L90S (-45) | kose | 15/0/81/94
 17.99 | SAG |  -67 |  320 | 18 R90S (-41) | kose | 94/11/0/15
 18.38 | SAG |   -1 |   14 | 18 R90S (+80) | kose | 83/0/56/30
 18.89 | SOL |  +69 |  332 | 16 L90S (-41) | kose | 30/0/0/94
 19.45 | SOL |  +73 |  354 | 15 L90S (-45) | kose | 30/56/11/94
 20.01 | SOL |  +78 |  368 | 15 L90S (+154) | kose | 22/83/83/94
 20.60 | SOL |   -1 |   30 | 14 L90S (+154) | kose | 30/91/91/94
 21.19 | SOL |  +74 |  336 | 12 L90S (-47) | kose | 22/11/94/94
 22.18 | SOL |  +78 |  374 | 11 L90C (-33) | kose | 26/94/94/94

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.73 | Sol | 34 | 94 | Yay | S viraj sonu |
| 2 | 1.70 | Sağ | 32 | 94 | Yay | S viraj 2 |
| 3 | 2.23 | Sağ | 26 | 76 | Yay | S viraj 1 |
| 4 | 3.18 | Sol | 33 | 94 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.20 | Sağ | 33 | 94 | Yay | kesikli bölüm |
| 6 | 4.38 | Sol | 3 | 94 | Yay | sağ üst yuvarlak köşe |
| 7 | 5.07 | Sol | 28 | 26 | Keskin | çapraz sonu |
| 8 | 5.86 | Sağ | 30 | 94 | Yay | çapraz başlangıcı |
| 9 | 6.29 | Sağ | 28 | 23 | Keskin | çapraz başlangıcı |
| 10 | 6.98 | Sol | 30 | 0 | Keskin | üst kenar sonu köşesi |
| 11 | 8.02 | Sol | 30 | 7 | Keskin | sol üst köşe (bitişten önce) |
| 12 | 8.62 | Sol | 37 | 94 | Yay | zikzak çıkışı |
| 13 | 9.06 | Sağ | 34 | 30 | Keskin | zikzak 3. köşe |
| 14 | 9.73 | Sol | 30 | 0 | Keskin | zikzak 2. köşe |
| 15 | 10.40 | Sağ | 29 | 0 | Keskin | zikzak 1. köşe |
| 16 | 11.16 | Sol | 30 | 94 | Yay | zikzak girişi |
| 17 | 11.46 | Sol | 30 | 0 | Keskin | sol kenar köşesi |
| 18 | 12.10 | Sol | 23 | 94 | Yay | sol kenar köşesi |
| 19 | 12.59 | Sol | 37 | 94 | Yay | yuvarlak kare 3. köşe |
| 20 | 13.21 | Sol | 35 | 94 | Yay | yuvarlak kare 2. köşe |
| 21 | 13.77 | Sol | 29 | 85 | Yay | yuvarlak kare 1. köşe |
| 22 | 14.42 | Sol | 15 | 0 | Keskin | yuvarlak kare 1. köşe |
| 23 | 15.14 | Sağ | 34 | 94 | Yay | yuvarlak kare girişi |
| 24 | 15.79 | Sol | 29 | 94 | Yay | sol alt yuvarlak köşe 2 |
| 25 | 16.27 | Sol | 22 | 54 | Yay | sol alt yuvarlak köşe |
| 26 | 17.29 | Sol | 15 | 0 | Keskin | alt basamak |
| 27 | 17.99 | Sağ | 15 | 0 | Keskin | kare çıkışı |
| 28 | 18.38 | Sağ | 30 | 56 | Yay | kare çıkışı |
| 29 | 18.89 | Sol | 30 | 0 | Keskin | sağ kare 3. köşe |
| 30 | 19.45 | Sol | 30 | 56 | Yay | sağ kare 2. köşe |
| 31 | 20.01 | Sol | 22 | 83 | Yay | sağ kare 2. köşe |
| 32 | 20.60 | Sol | 30 | 91 | Yay | sağ kare 1. köşe |
| 33 | 21.19 | Sol | 22 | 11 | Keskin | sağ kare girişi |
| 34 | 22.18 | Sol | 26 | 94 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.73 | 0.73 | Sol | 34 | altı | S viraj sonu | 0.73 sn dönüş başladı (okuma 34), 78° / 374 ms |
| 0.76 | 0.76 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.01 | 1.01 | Sol | 47 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.05 | 1.05 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.70 | 1.70 | Sağ | 32 | altı | S viraj 2 | 1.70 sn dönüş başladı (okuma 32), 79° / 376 ms |
| 1.73 | 1.73 | Sağ | 60 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 1.98 | 1.98 | Sağ | 38 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.02 | 2.02 | Sağ | 40 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.23 | 2.23 | Sağ | 26 | altı | S viraj 1 | 2.23 sn dönüş başladı (okuma 26), 67° / 342 ms |
| 2.26 | 2.27 | Sağ | 17 | altı | S viraj 1 | Yeni dönüş yok |
| 2.46 | 2.47 | Sağ | 30 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 2.51 | 2.51 | Sağ | 30 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.18 | 3.18 | Sol | 33 | altı | kesikli bölümün alt köşesi | 3.18 sn dönüş başladı (okuma 33), 83° / 392 ms |
| 3.21 | 3.21 | Sol | 65 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 3.46 | 3.47 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 3.50 | 3.50 | Sol | 39 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.14 | 4.25 | Sağ | 18 | altı | kesikli bölüm | 4.20 sn dönüş başladı (okuma 33), 14° / 130 ms |
| 4.37 | 4.37 | Sol | 64 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.41 | 4.42 | Sol | 27 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.70 | 4.71 | Sol | 47 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 4.76 | 4.76 | Sol | 44 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.07 | 5.07 | Sol | 28 | altı | çapraz sonu | 5.07 sn dönüş başladı (okuma 28), 45° / 224 ms, keskin köşe |
| 5.10 | 5.10 | Sol | 28 | altı | çapraz sonu | Yeni dönüş yok |
| 5.19 | 5.20 | Sol | 18 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.24 | 5.24 | Sol | 34 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.86 | 5.86 | Sağ | 30 | altı | çapraz başlangıcı | 5.86 sn dönüş başladı (okuma 30), 47° / 264 ms, keskin köşe |
| 5.88 | 5.89 | Sağ | 9 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 6.02 | 6.03 | Sağ | 9 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.06 | 6.07 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.28 | 6.29 | Sağ | 28 | altı | çapraz başlangıcı | 6.29 sn dönüş başladı (okuma 28), 66° / 332 ms, keskin köşe |
| 6.32 | 6.32 | Sağ | 47 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 6.53 | 6.53 | Sağ | 47 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.57 | 6.57 | Sağ | 28 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 6.98 | 6.98 | Sol | 30 | altı | üst kenar sonu köşesi | 6.98 sn dönüş başladı (okuma 30), 65° / 318 ms, keskin köşe |
| 7.00 | 7.00 | Sol | 28 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 7.21 | 7.21 | Sol | 53 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 7.25 | 7.25 | Sol | 64 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.02 | 8.02 | Sol | 30 | altı | sol üst köşe (bitişten önce) | 8.02 sn dönüş başladı (okuma 30), 83° / 366 ms, keskin köşe |
| 8.04 | 8.04 | Sol | 28 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 8.26 | 8.27 | Sol | 22 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.35 | 8.36 | Sol | 23 | altı | zikzak çıkışı | Yeni dönüş yok |
| 8.61 | 8.62 | Sol | 37 | üstü veya eşit | zikzak çıkışı | 8.62 sn dönüş başladı (okuma 37), 25° / 178 ms, keskin köşe |
| 8.73 | 8.73 | Sol | 37 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.05 | 9.06 | Sağ | 34 | altı | zikzak 3. köşe | 9.06 sn dönüş başladı (okuma 34), 68° / 318 ms, keskin köşe |
| 9.09 | 9.09 | Sağ | 64 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 9.29 | 9.29 | Sağ | 37 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.33 | 9.33 | Sağ | 57 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 9.73 | 9.73 | Sol | 30 | altı | zikzak 2. köşe | 9.73 sn dönüş başladı (okuma 30), 65° / 318 ms, keskin köşe |
| 9.75 | 9.75 | Sol | 20 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 9.96 | 9.96 | Sol | 50 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.00 | 10.00 | Sol | 52 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 10.39 | 10.40 | Sağ | 29 | altı | zikzak 1. köşe | 10.40 sn dönüş başladı (okuma 29), 65° / 316 ms, keskin köşe |
| 10.42 | 10.42 | Sağ | 16 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 10.63 | 10.63 | Sağ | 37 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 10.67 | 10.67 | Sağ | 70 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 11.15 | 11.16 | Sol | 30 | altı | zikzak girişi | 11.16 sn dönüş başladı (okuma 30), 32° / 200 ms, keskin köşe |
| 11.20 | 11.24 | Sol | 11 | altı | zikzak girişi | Yeni dönüş yok |
| 11.29 | 11.30 | Sol | 15 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 11.46 | 11.46 | Sol | 30 | altı | sol kenar köşesi | 11.46 sn dönüş başladı (okuma 30), 53° / 292 ms, keskin köşe |
| 11.49 | 11.50 | Sol | 11 | altı | sol kenar köşesi | Yeni dönüş yok |
| 11.64 | 11.65 | Sol | 30 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 11.70 | 11.70 | Sol | 38 | üstü veya eşit | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.10 | 12.10 | Sol | 23 | altı | sol kenar köşesi | 12.10 sn dönüş başladı (okuma 23), 1° / 44 ms, keskin köşe |
| 12.12 | 12.12 | Sol | 13 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.14 | 12.14 | Sağ | 23 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.16 | 12.16 | Sağ | 18 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.58 | 12.59 | Sol | 37 | üstü veya eşit | yuvarlak kare 3. köşe | 12.59 sn dönüş başladı (okuma 37), 74° / 360 ms |
| 12.86 | 12.86 | Sol | 30 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 12.89 | 12.89 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 13.21 | 13.21 | Sol | 35 | üstü veya eşit | yuvarlak kare 2. köşe | 13.21 sn dönüş başladı (okuma 35), 77° / 372 ms |
| 13.24 | 13.24 | Sol | 41 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 13.49 | 13.49 | Sol | 30 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.53 | 13.53 | Sol | 58 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 13.76 | 13.77 | Sol | 29 | altı | yuvarlak kare 1. köşe | 13.77 sn dönüş başladı (okuma 29), 75° / 370 ms |
| 13.80 | 13.81 | Sol | 25 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 14.03 | 14.04 | Sol | 33 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 14.08 | 14.08 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 14.42 | 14.42 | Sol | 15 | altı | yuvarlak kare 1. köşe | 14.42 sn dönüş başladı (okuma 15), 1° / 24 ms |
| 14.44 | 14.44 | Sağ | 11 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 14.44 | 14.44 | Sol | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 14.46 | 14.46 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 15.14 | 15.14 | Sağ | 34 | altı | yuvarlak kare girişi | 15.14 sn dönüş başladı (okuma 34), 79° / 376 ms |
| 15.17 | 15.17 | Sağ | 63 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 15.42 | 15.43 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.46 | 15.46 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 15.79 | 15.79 | Sol | 29 | altı | sol alt yuvarlak köşe 2 | 15.79 sn dönüş başladı (okuma 29), 73° / 356 ms |
| 15.82 | 15.82 | Sol | 32 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 16.03 | 16.04 | Sol | 31 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.09 | 16.09 | Sol | 32 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 16.27 | 16.27 | Sol | 22 | altı | sol alt yuvarlak köşe | 16.27 sn dönüş başladı (okuma 22), 66° / 346 ms |
| 16.31 | 16.32 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.50 | 16.51 | Sol | 28 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 16.55 | 16.56 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 17.29 | 17.29 | Sol | 15 | altı | alt basamak | 17.29 sn dönüş başladı (okuma 15), 71° / 326 ms, keskin köşe |
| 17.31 | 17.31 | Sol | 30 | altı | alt basamak | Yeni dönüş yok |
| 17.53 | 17.53 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 17.56 | 17.56 | Sol | 11 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 17.99 | 17.99 | Sağ | 15 | altı | kare çıkışı | 17.99 sn dönüş başladı (okuma 15), 67° / 320 ms, keskin köşe |
| 18.01 | 18.01 | Sağ | 30 | altı | kare çıkışı | Yeni dönüş yok |
| 18.22 | 18.23 | Sağ | 11 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.26 | 18.26 | Sağ | 35 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 18.36 | 18.38 | Sağ | 30 | altı | kare çıkışı | 18.38 sn dönüş başladı (okuma 30), 1° / 14 ms, keskin köşe |
| 18.39 | 18.40 | Sol | 11 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 18.44 | 18.44 | Sağ | 38 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 18.44 | 18.44 | Sol | 38 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 18.89 | 18.89 | Sol | 30 | altı | sağ kare 3. köşe | 18.89 sn dönüş başladı (okuma 30), 69° / 332 ms, keskin köşe |
| 18.91 | 18.91 | Sol | 30 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 19.14 | 19.14 | Sol | 30 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 19.17 | 19.17 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 19.45 | 19.45 | Sol | 30 | altı | sağ kare 2. köşe | 19.45 sn dönüş başladı (okuma 30), 73° / 354 ms, keskin köşe |
| 19.48 | 19.48 | Sol | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 19.71 | 19.72 | Sol | 11 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 19.75 | 19.75 | Sol | 30 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 20.01 | 20.01 | Sol | 22 | altı | sağ kare 2. köşe | 20.01 sn dönüş başladı (okuma 22), 78° / 368 ms, keskin köşe |
| 20.04 | 20.04 | Sol | 64 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 20.29 | 20.29 | Sol | 38 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.33 | 20.33 | Sol | 64 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 20.60 | 20.60 | Sol | 30 | altı | sağ kare 1. köşe | 20.60 sn dönüş başladı (okuma 30), 1° / 30 ms, keskin köşe |
| 20.63 | 20.63 | Sağ | 11 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 20.63 | 20.63 | Sol | 56 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 20.66 | 20.66 | Sağ | 50 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 21.19 | 21.19 | Sol | 22 | altı | sağ kare girişi | 21.19 sn dönüş başladı (okuma 22), 74° / 336 ms, keskin köşe |
| 21.21 | 21.21 | Sol | 30 | altı | sağ kare girişi | Yeni dönüş yok |
| 21.44 | 21.44 | Sol | 56 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 21.47 | 21.47 | Sol | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.18 | 22.18 | Sol | 26 | altı | sağ alt yuvarlak köşe | 22.18 sn dönüş başladı (okuma 26), 78° / 374 ms |
| 22.46 | 22.46 | Sol | 53 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 22.50 | 22.50 | Sol | 56 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 0.8, 9 R90C 1.8, 8 R90C 2.3, 7 L90C 3.3, 6 GAP 3.9, 5 L90C 4.5, 4 L60S 5.2, 3 R60S 6.0, 2 R90S 6.4, 1 L90S 7.1, 34 L90S 8.1, 33 L45S 8.6, 32 R90S 9.1, 31 L90S 9.8, 30 R90S 10.5, 29 L45S 11.2, 28 L90S 11.5, 27 X 12.4, 26 L90C 12.6, 25 L90C 13.3, 24 L90C 13.8, 23 X 14.7, 22 R90C 15.2, 21 L90C 15.8, 20 L90C 16.3, 19 L90S 17.4, 18 R90S 18.1, 17 X 18.6, 16 L90S 18.9, 15 L90S 19.5, 14 L90S 20.1, 13 X 20.9, 12 L90S 21.3, 11 L90C 22.2

Gorseller:
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-ccw_kart.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-ccw_donusler.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-ccw_genel.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-ccw_yon.png
