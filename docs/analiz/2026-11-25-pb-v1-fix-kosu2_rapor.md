# Kosu analizi: 2026-11-25-pb-v1-fix-kosu2

Kaynak: YOGUN bellek kaydi (2786 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 30.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 160 mm, ic +-12, dis +-36. Beyaz 89, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: 29.86 sn.
Son durum: DUR. Donus 34 (kose 30, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 9.2 sn. Ani teker komut degisimi 86 (2.9/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X, 16.7 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 19.6 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 24.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 13 X, 27.0 sn: K algisi VAR, donus -, yon degisimi +4 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  583 | 12.7 /  4.3 | 10.0 | 4 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  582 | 10.8 /  3.6 | 13.5 | 3 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  572 | 12.5 /  4.0 | 12.8 | 3 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  550 | 17.9 /  6.2 |  7.0 | 1 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  585 | 17.0 /  4.9 | 10.2 | 6 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  580 | 18.2 /  5.8 |  5.0 | 2 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  568 | 13.4 /  4.5 | 12.3 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  577 | 17.8 /  6.4 |  8.9 | 1 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  564 | 14.2 /  5.3 | 10.1 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  555 | 21.9 /  7.3 |  9.3 | 1 |  89% | 1
24 L90C  -> 23 X     |  280 |  584 |  9.8 /  3.0 | 14.1 | 4 |  92% | 1
23 X     -> 22 R90C  |  452 |  598 |  7.6 /  2.7 | 12.3 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  510 | 22.6 /  7.3 | 10.7 | 2 |  83% | 0
19 L90S  -> 18 R90S  |  340 |  585 | 18.5 /  6.1 |  4.8 | 2 | 100% | 0
17 X     -> 16 L90S  |  292 |  597 |  9.7 /  3.3 | 12.0 | 2 | 100% | 0
14 L90S  -> 13 X     |  288 |  556 | 17.1 /  6.0 | 12.3 | 2 |  85% | 1
13 X     -> 12 L90S  |  388 |  564 | 11.3 /  3.8 | 15.7 | 3 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  605 |  4.3 /  1.3 |  2.8 | 3 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  580 | 43.9 / 13.7 |  6.0 | 0 |  64% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.82 | SOL |  +58 |  275 | 10 L90C (+0) | kose | 26/29/85/80
  3.25 | SAG |  -67 |  323 | 9 R90C (+8) | kose | 65/84/33/11
  4.01 | SAG |  -62 |  308 | 8 R90C (+28) | kose | 96/94/0/30
  5.36 | SOL |  +62 |  317 | 7 L90C (-18) | kose | 31/88/95/90
  6.73 | SOL |  +61 |  294 | 5 L90C (+1) | kose | 25/30/86/87
  7.44 | SOL |  +42 |  239 | 4 L60S (-23) | kose | 3/58/90/82
  8.30 | SAG |  -54 |  314 | 3 R60S (-36) | kose | 95/71/41/23
  9.10 | SAG |  -84 |  432 | 2 R90S (-25) | kose | 94/89/42/33
  9.94 | SOL |  +68 |  384 | 1 L90S (-40) | kose | 11/71/0/87
 11.37 | SOL | +114 |  535 | 34 L90S (-41) | kose | 6/76/53/89
 12.49 | SAG |  -79 |  409 | 32 R90S (-46) | kose | 91/39/86/34
 13.37 | SOL |  +67 |  303 | 31 L90S (-14) | kose | 25/21/91/85
 14.09 | SAG |  -91 |  414 | 30 R90S (-28) | kose | 93/80/21/9
 15.22 | SOL |  +28 |  175 | 29 L45S (+20) | kose | 24/95/94/82
 15.82 | SOL |  +71 |  356 | 28 L90S (+8) | kose | 5/67/37/86
 16.50 | SOL |   +2 |   17 | 28 L90S (+225) | kose | 26/27/86/87
 17.26 | SOL |  +58 |  271 | 26 L90C (+18) | kose | 7/34/97/87
 17.98 | SOL |  +64 |  316 | 25 L90C (-14) | kose | 6/21/85/89
 18.81 | SOL |  +52 |  248 | 24 L90C (+25) | kose | 11/52/86/91
 19.49 | SOL |   -1 |   10 | 23 X (-113) | kavsakta | 14/84/70/50
 20.18 | SAG |  -55 |  267 | 22 R90C (+32) | kose | 92/84/15/19
 20.79 | SOL |  +59 |  301 | 21 L90C (-33) | kose | 5/73/85/85
 21.36 | SOL |  +46 |  231 | 20 L90C (-68) | kose | 24/82/91/88
 22.02 | SOL |  +21 |  160 | 20 L90C (+144) | kose | 33/86/94/90
 22.59 | SOL |  +63 |  304 | 19 L90S (-18) | kose | 23/34/87/89
 23.48 | SAG |  -76 |  430 | 18 R90S (-48) | kose | 75/31/82/31
 24.14 | SAG |   -1 |   23 | 17 X (-116) | kavsakta | 89/84/2/17
 24.80 | SOL |  +76 |  394 | 16 L90S (-33) | kose | 9/34/48/89
 25.54 | SOL |  +63 |  278 | 15 L90S (-19) | kose | 10/34/88/85
 26.20 | SOL |  +73 |  387 | 15 L90S (+158) | kose | 32/90/19/94
 26.94 | SAG |   +0 |    4 | 13 X (-99) | kavsakta | 51/76/70/17
 27.75 | SOL |  +56 |  253 | 12 L90S (-12) | kose | 12/11/91/85
 29.10 | SOL |  +42 |  202 | 11 L90C (+32) | kose | 13/63/96/86
 29.79 | SAG |   -0 |    5 | 11 L90C (+281) | ters_kipirti | 50/40/21/30

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 18 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.82 | Sol | 26 | 29 | Keskin | S viraj sonu |
| 2 | 3.25 | Sağ | 11 | 33 | Keskin | S viraj 2 |
| 3 | 4.01 | Sağ | 30 | 0 | Keskin | S viraj 1 |
| 4 | 5.36 | Sol | 31 | 88 | Yay | kesikli bölümün alt köşesi |
| 5 | 6.73 | Sol | 25 | 30 | Keskin | sağ üst yuvarlak köşe |
| 6 | 7.44 | Sol | 3 | 58 | Yay | çapraz sonu |
| 7 | 8.30 | Sağ | 23 | 41 | Keskin | çapraz başlangıcı |
| 8 | 9.10 | Sağ | 33 | 42 | Keskin | iç basamak |
| 9 | 9.94 | Sol | 11 | 71 | Yay | üst kenar sonu köşesi |
| 10 | 11.37 | Sol | 6 | 76 | Yay | sol üst köşe (bitişten önce) |
| 11 | 12.49 | Sağ | 34 | 86 | Yay | zikzak 3. köşe |
| 12 | 13.37 | Sol | 25 | 21 | Keskin | zikzak 2. köşe |
| 13 | 14.09 | Sağ | 9 | 21 | Keskin | zikzak 1. köşe |
| 14 | 15.22 | Sol | 24 | 95 | Yay | zikzak girişi |
| 15 | 15.82 | Sol | 5 | 67 | Yay | sol kenar köşesi |
| 16 | 16.50 | Sol | 26 | 27 | Keskin | sol kenar köşesi |
| 17 | 17.26 | Sol | 7 | 34 | Keskin | yuvarlak kare 3. köşe |
| 18 | 17.98 | Sol | 6 | 21 | Keskin | yuvarlak kare 2. köşe |
| 19 | 18.81 | Sol | 11 | 52 | Yay | yuvarlak kare 1. köşe |
| 20 | 19.49 | Sol | 14 | 84 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 20.18 | Sağ | 19 | 15 | Keskin | yuvarlak kare girişi |
| 22 | 20.79 | Sol | 5 | 73 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 21.36 | Sol | 24 | 82 | Yay | sol alt yuvarlak köşe |
| 24 | 22.02 | Sol | 33 | 86 | Yay | sol alt yuvarlak köşe |
| 25 | 22.59 | Sol | 23 | 34 | Keskin | alt basamak |
| 26 | 23.48 | Sağ | 31 | 82 | Yay | kare çıkışı |
| 27 | 24.14 | Sağ | 17 | 2 | Keskin | sağ kare kavşağı (2. geçiş) |
| 28 | 24.80 | Sol | 9 | 34 | Keskin | sağ kare 3. köşe |
| 29 | 25.54 | Sol | 10 | 34 | Keskin | sağ kare 2. köşe |
| 30 | 26.20 | Sol | 32 | 90 | Yay | sağ kare 2. köşe |
| 31 | 26.94 | Sağ | 17 | 70 | Yay | sağ kare kavşağı (1. geçiş) |
| 32 | 27.75 | Sol | 12 | 11 | Keskin | sağ kare girişi |
| 33 | 29.10 | Sol | 13 | 63 | Yay | sağ alt yuvarlak köşe |
| 34 | 29.79 | Sağ | 30 | 21 | Keskin | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.71 | 1.73 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.76 | 1.77 | Sağ | 50 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.76 | 1.77 | Sol | 53 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.81 | 1.82 | Sol | 26 | altı | S viraj sonu | 1.82 sn dönüş başladı (okuma 26), 58° / 275 ms |
| 1.85 | 1.89 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.99 | 2.02 | Sol | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.04 | 2.06 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.13 | 2.15 | Sol | 55 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.27 | 2.38 | Sol | 60 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.59 | 2.65 | Sol | 63 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.91 | 2.93 | Sol | 56 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.14 | 3.15 | Sağ | 72 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.20 | 3.29 | Sol | 62 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.25 | 3.25 | Sağ | 11 | altı | S viraj 2 | 3.25 sn dönüş başladı (okuma 11), 67° / 323 ms |
| 3.27 | 3.27 | Sağ | 11 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.48 | 3.49 | Sağ | 31 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.52 | 3.53 | Sağ | 13 | altı | S viraj 1 | Yeni dönüş yok |
| 3.89 | 3.94 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.00 | 4.01 | Sağ | 30 | altı | S viraj 1 | 4.01 sn dönüş başladı (okuma 30), 62° / 308 ms |
| 4.05 | 4.07 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.20 | 4.23 | Sağ | 14 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.26 | 4.27 | Sağ | 34 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.35 | 5.37 | Sol | 12 | altı | kesikli bölümün alt köşesi | 5.36 sn dönüş başladı (okuma 31), 62° / 317 ms |
| 5.41 | 5.44 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.56 | 5.59 | Sol | 13 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.63 | 5.66 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 6.11 | 6.12 | Sol | 62 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 6.65 | 6.69 | Sol | 62 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 6.72 | 6.73 | Sol | 25 | altı | sağ üst yuvarlak köşe | 6.73 sn dönüş başladı (okuma 25), 61° / 294 ms |
| 6.75 | 6.76 | Sol | 10 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.92 | 6.94 | Sol | 16 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.97 | 6.99 | Sol | 24 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 7.43 | 7.43 | Sol | 39 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 7.47 | 7.49 | Sol | 31 | altı | çapraz sonu | Yeni dönüş yok |
| 7.56 | 7.57 | Sol | 20 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.61 | 7.63 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 8.29 | 8.30 | Sağ | 23 | altı | çapraz başlangıcı | 8.30 sn dönüş başladı (okuma 23), 54° / 314 ms, keskin köşe |
| 8.33 | 8.35 | Sağ | 24 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 8.50 | 8.51 | Sağ | 12 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.54 | 8.55 | Sağ | 12 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 9.10 | 9.10 | Sağ | 33 | altı | iç basamak | 9.10 sn dönüş başladı (okuma 33), 84° / 432 ms, keskin köşe |
| 9.13 | 9.13 | Sağ | 39 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 9.45 | 9.46 | Sağ | 15 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.48 | 9.49 | Sağ | 16 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 9.94 | 9.94 | Sol | 11 | altı | üst kenar sonu köşesi | 9.94 sn dönüş başladı (okuma 11), 68° / 384 ms, keskin köşe |
| 9.96 | 9.97 | Sol | 27 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 10.26 | 10.26 | Sol | 48 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.29 | 10.30 | Sol | 20 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 11.30 | 11.31 | Sol | 66 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.37 | 11.37 | Sol | 57 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.39 | 11.39 | Sol | 34 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 11.71 | 11.73 | Sol | 68 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 11.83 | 11.84 | Sol | 14 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.87 | 11.87 | Sol | 39 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 12.37 | 12.42 | Sağ | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.49 | 12.49 | Sağ | 34 | altı | zikzak 3. köşe | 12.49 sn dönüş başladı (okuma 34), 79° / 409 ms, keskin köşe |
| 12.51 | 12.51 | Sağ | 9 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 12.81 | 12.82 | Sağ | 10 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.84 | 12.85 | Sağ | 27 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.36 | 13.37 | Sol | 25 | altı | zikzak 2. köşe | 13.37 sn dönüş başladı (okuma 25), 67° / 303 ms, keskin köşe |
| 13.40 | 13.41 | Sol | 29 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.59 | 13.60 | Sol | 25 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.63 | 13.64 | Sol | 23 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.00 | 14.04 | Sağ | 60 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.09 | 14.09 | Sağ | 9 | altı | zikzak 1. köşe | 14.09 sn dönüş başladı (okuma 9), 91° / 414 ms, keskin köşe |
| 14.12 | 14.13 | Sağ | 22 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.42 | 14.42 | Sağ | 47 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.45 | 14.46 | Sağ | 17 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 14.73 | 14.73 | Sol | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 14.94 | 14.96 | Sağ | 63 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.95 | 14.95 | Sol | 71 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.98 | 15.02 | Sağ | 55 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.98 | 15.05 | Sol | 60 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 15.18 | 15.23 | Sol | 14 | altı | zikzak girişi | 15.22 sn dönüş başladı (okuma 24), 28° / 175 ms, keskin köşe |
| 15.32 | 15.33 | Sol | 10 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 15.73 | 15.76 | Sol | 63 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 15.80 | 15.80 | Sol | 73 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 15.84 | 15.85 | Sol | 33 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 16.09 | 16.11 | Sol | 22 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.12 | 16.12 | Sol | 16 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 16.44 | 16.46 | Sol | 65 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.48 | 16.48 | Sol | 71 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.50 | 16.50 | Sol | 26 | altı | sol kenar köşesi | 16.50 sn dönüş başladı (okuma 26), 2° / 17 ms, keskin köşe |
| 16.51 | 16.52 | Sağ | 14 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.53 | 16.55 | Sol | 10 | altı | sol kenar köşesi sonrası | Kavşak |
| 16.54 | 16.54 | Sağ | 38 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 17.28 | 17.30 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.45 | 17.47 | Sol | 15 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.49 | 17.49 | Sol | 30 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 17.89 | 17.91 | Sol | 62 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.01 | 18.02 | Sol | 24 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 18.06 | 18.07 | Sağ | 58 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 18.22 | 18.23 | Sol | 13 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.26 | 18.27 | Sol | 35 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 18.72 | 18.72 | Sol | 74 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 18.77 | 18.78 | Sağ | 62 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.79 | 18.81 | Sol | 11 | altı | yuvarlak kare 1. köşe | 18.81 sn dönüş başladı (okuma 11), 52° / 248 ms |
| 18.84 | 18.85 | Sol | 8 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 18.94 | 18.97 | Sol | 14 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 19.00 | 19.00 | Sol | 37 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 19.48 | 19.49 | Sol | 14 | altı | yuvarlak kare kavşağı (1. geçiş) | 19.49 sn dönüş başladı (okuma 14), 1° / 10 ms |
| 19.49 | 19.50 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.51 | 19.51 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 19.52 | 19.54 | Sağ | 16 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 20.05 | 20.10 | Sağ | 60 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 20.17 | 20.18 | Sağ | 19 | altı | yuvarlak kare girişi | 20.18 sn dönüş başladı (okuma 19), 55° / 267 ms |
| 20.22 | 20.22 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.34 | 20.36 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.40 | 20.40 | Sağ | 64 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 20.78 | 20.78 | Sol | 45 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 20.81 | 20.82 | Sol | 23 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 21.00 | 21.01 | Sol | 30 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.04 | 21.05 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 21.35 | 21.36 | Sol | 24 | altı | sol alt yuvarlak köşe | 21.36 sn dönüş başladı (okuma 24), 46° / 231 ms |
| 21.41 | 21.51 | Sol | 8 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.58 | 21.60 | Sol | 13 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 22.00 | 22.11 | Sol | 10 | altı | sol alt yuvarlak köşe | 22.02 sn dönüş başladı (okuma 33), 21° / 160 ms |
| 22.58 | 22.59 | Sol | 23 | altı | alt basamak | 22.59 sn dönüş başladı (okuma 23), 63° / 304 ms, keskin köşe |
| 22.63 | 22.64 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.79 | 22.80 | Sol | 24 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.85 | 22.86 | Sol | 27 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 23.43 | 23.47 | Sol | 61 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 23.47 | 23.48 | Sağ | 31 | altı | kare çıkışı | 23.48 sn dönüş başladı (okuma 31), 76° / 430 ms, keskin köşe |
| 23.50 | 23.51 | Sağ | 21 | altı | kare çıkışı | Yeni dönüş yok |
| 23.82 | 23.83 | Sağ | 12 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 23.85 | 23.86 | Sağ | 11 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 24.14 | 24.14 | Sağ | 17 | altı | sağ kare kavşağı (2. geçiş) | 24.14 sn dönüş başladı (okuma 17), 1° / 23 ms |
| 24.16 | 24.16 | Sol | 12 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.16 | 24.18 | Sağ | 10 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.19 | 24.19 | Sol | 28 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.24 | 24.28 | Sağ | 58 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 24.79 | 24.80 | Sol | 9 | altı | sağ kare 3. köşe | 24.80 sn dönüş başladı (okuma 9), 76° / 394 ms, keskin köşe |
| 24.82 | 24.82 | Sol | 41 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 25.11 | 25.15 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 25.53 | 25.54 | Sol | 10 | altı | sağ kare 2. köşe | 25.54 sn dönüş başladı (okuma 10), 63° / 278 ms, keskin köşe |
| 25.56 | 25.56 | Sağ | 74 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.57 | 25.58 | Sol | 36 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 25.74 | 25.74 | Sol | 62 | üstü veya eşit | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 25.77 | 25.78 | Sol | 9 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 26.20 | 26.20 | Sol | 32 | altı | sağ kare 2. köşe | 26.20 sn dönüş başladı (okuma 32), 73° / 387 ms, keskin köşe |
| 26.23 | 26.24 | Sol | 13 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 26.55 | 26.56 | Sol | 24 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 26.94 | 26.94 | Sağ | 17 | altı | sağ kare kavşağı (1. geçiş) | 26.94 sn dönüş başladı (okuma 17), 0° / 4 ms |
| 26.94 | 26.94 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.97 | 26.98 | Sağ | 26 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 26.97 | 26.98 | Sol | 14 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 27.69 | 27.72 | Sol | 62 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 27.75 | 27.75 | Sol | 12 | altı | sağ kare girişi | 27.75 sn dönüş başladı (okuma 12), 56° / 253 ms, keskin köşe |
| 27.79 | 27.80 | Sol | 35 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.90 | 27.93 | Sol | 21 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.97 | 27.98 | Sol | 26 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 28.99 | 29.02 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 29.09 | 29.10 | Sol | 13 | altı | sağ alt yuvarlak köşe | 29.10 sn dönüş başladı (okuma 13), 42° / 202 ms |
| 29.14 | 29.23 | Sol | 10 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.27 | 29.28 | Sol | 17 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 29.77 | 29.82 | Sağ | 12 | altı | sağ alt yuvarlak köşe | 29.79 sn dönüş başladı (okuma 30), 0° / 5 ms |
| 29.78 | 29.84 | Sol | 8 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 3.2, 8 R90C 3.9, 7 L90C 5.4, 6 GAP 6.3, 5 L90C 6.7, 4 L60S 7.5, 3 R60S 8.4, 2 R90S 9.2, 1 L90S 10.0, 34 L90S 11.5, 33 L45S 11.8, 32 R90S 12.6, 31 L90S 13.4, 30 R90S 14.2, 29 L45S 15.1, 28 L90S 15.8, 27 X 16.8, 26 L90C 17.2, 25 L90C 18.0, 24 L90C 18.8, 23 X 19.7, 22 R90C 20.1, 21 L90C 20.8, 20 L90C 21.5, 19 L90S 22.6, 18 R90S 23.6, 17 X 24.4, 16 L90S 24.9, 15 L90S 25.6, 14 L90S 26.3, 13 X 27.1, 12 L90S 27.8, 11 L90C 29.1

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-fix-kosu2_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-fix-kosu2_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v1-fix-kosu2_yon.png
