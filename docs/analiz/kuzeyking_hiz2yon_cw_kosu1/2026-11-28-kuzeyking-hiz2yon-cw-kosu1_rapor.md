# Kosu analizi: 2026-11-28-kuzeyking-hiz2yon-cw-kosu1

Kaynak: YOGUN bellek kaydi (2234 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 25.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 86, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 2.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 24.95 sn.
Son durum: DUR. Donus 32 (kose 29, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.6 sn. Ani teker komut degisimi 194 (7.6/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 13 X, 2.9 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 5.4 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 9.6 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 27 X, 11.8 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi -6 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  790 |  1.7 /  0.5 |  0.0 | 0 | 100% | 0
12 R90S  -> 13 X     |  388 |  732 |  6.7 /  2.5 |  3.9 | 2 |  93% | 0
13 X     -> 14 R90S  |  288 |  790 |  1.4 /  0.5 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  710 |  3.8 /  1.3 | 12.6 | 2 |  89% | 1
18 L90S  -> 19 R90S  |  340 |  673 | 14.1 /  5.2 |  5.8 | 1 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  757 |  6.5 /  2.7 |  2.9 | 2 | 100% | 0
22 L90C  -> 23 X     |  452 |  705 |  8.3 /  3.0 |  3.1 | 4 |  95% | 1
23 X     -> 24 R90C  |  280 |  753 |  0.8 /  0.3 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  735 |  6.0 /  2.0 |  9.3 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  719 |  7.9 /  3.0 |  5.3 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  722 |  5.2 /  1.6 |  0.0 | 1 |  93% | 0
31 R90S  -> 32 L90S  |  316 |  731 |  1.1 /  0.3 |  0.0 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  741 |  6.9 /  2.3 |  5.2 | 1 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  715 |  8.0 /  2.7 |  8.8 | 4 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  703 |  4.2 /  1.4 | 12.0 | 1 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  682 | 10.0 /  3.5 |  8.1 | 2 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  798 |  1.9 /  0.5 |  0.0 | 0 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  788 |  1.3 /  0.4 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  694 | 14.7 /  3.7 |  5.5 | 5 |  84% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.98 | SAG |  -58 |  244 | 11 R90C (+7) | kose | 94/87/90/8
  2.08 | SAG |  -88 |  416 | 12 R90S (-50) | kose | 88/71/8/0
  3.33 | SAG |  -94 |  428 | 14 R90S (-55) | kose | 86/79/76/5
  4.01 | SAG |  -79 |  358 | 15 R90S (-43) | kose | 94/39/0/0
  4.60 | SAG |  -86 |  419 | 16 R90S (-63) | kose | 89/87/79/20
  5.28 | SOL |   +0 |    5 | 17 X (-142) | kavsakta | 0/45/76/76
  5.69 | SOL |  +90 |  434 | 18 L90S (-43) | kose | 29/78/60/82
  6.49 | SAG |  -89 |  431 | 19 R90S (-44) | kose | 92/36/2/0
  7.51 | SAG |  -68 |  295 | 20 R90C (-9) | kose | 93/81/73/10
  8.06 | SAG |  -64 |  255 | 21 R90C (-17) | kose | 96/86/77/10
  8.64 | SOL |  +74 |  341 | 22 L90C (-40) | kose | 4/53/88/82
  9.24 | SOL |   +1 |   11 | 22 L90C (+321) | kose | 2/3/92/82
  9.80 | SAG |  -65 |  283 | 24 R90C (-29) | kose | 96/87/86/2
 10.46 | SAG |  -82 |  375 | 25 R90C (-37) | kose | 90/74/82/27
 11.17 | SAG |  -70 |  313 | 26 R90C (-7) | kose | 95/88/29/26
 11.81 | SOL |   -0 |    4 | 27 X (-48) | kavsakta | 14/86/55/60
 12.29 | SAG |  -87 |  395 | 28 R90S (-40) | kose | 91/67/17/0
 13.01 | SAG |  -46 |  221 | 29 R45S (-36) | kose | 89/82/83/6
 13.69 | SOL |  +88 |  382 | 30 L90S (-41) | kose | 1/33/81/79
 14.35 | SAG |  -93 |  427 | 31 R90S (-59) | kose | 92/77/76/1
 15.09 | SOL |  +75 |  322 | 32 L90S (-30) | kose | 27/34/81/81
 15.83 | SAG | -131 |  527 | 33 R45S (-39) | kose | 91/83/85/4
 17.15 | SAG |  -87 |  405 | 1 R90S (-56) | kose | 90/84/80/13
 17.81 | SOL |  +92 |  429 | 2 L90S (-48) | kose | 27/38/80/82
 18.57 | SOL |  +54 |  270 | 3 L60S (-25) | kose | 13/35/78/80
 19.37 | SAG |  -40 |  181 | 4 R60S (-14) | kose | 93/92/28/28
 19.88 | SAG |  -61 |  257 | 5 R90C (-20) | kose | 90/91/55/25
 20.98 | SAG |  -55 |  220 | 7 R90C (+15) | kose | 93/84/82/10
 22.05 | SOL |  +62 |  277 | 8 L90C (+1) | kose | 1/72/83/83
 22.71 | SOL |  +71 |  337 | 9 L90C (+8) | kose | 4/21/93/83
 23.80 | SAG |  -57 |  251 | 10 R90C (+5) | kose | 88/67/68/4
 25.40 | SOL |   +1 |   53 | - | duzeltme | 26/54/4/100

## Numaralı dış sensör dönüşleri
İlk tur: 31 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.98 | Sağ | 8 | 90 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.08 | Sağ | 0 | 8 | Keskin | sağ kare girişi |
| 3 | 3.33 | Sağ | 5 | 76 | Yay | sağ kare 1. köşe |
| 4 | 4.01 | Sağ | 0 | 0 | Keskin | sağ kare 2. köşe |
| 5 | 4.60 | Sağ | 20 | 79 | Yay | sağ kare 3. köşe |
| 6 | 5.28 | Sol | 0 | 45 | Keskin | sağ kare kavşağı (2. geçiş) |
| 7 | 5.69 | Sol | 29 | 78 | Yay | kare çıkışı |
| 8 | 6.49 | Sağ | 0 | 2 | Keskin | alt basamak |
| 9 | 7.51 | Sağ | 10 | 73 | Yay | sol alt yuvarlak köşe |
| 10 | 8.06 | Sağ | 10 | 77 | Yay | sol alt yuvarlak köşe 2 |
| 11 | 8.64 | Sol | 4 | 53 | Yay | yuvarlak kare girişi |
| 12 | 9.24 | Sol | 2 | 3 | Keskin | yuvarlak kare girişi |
| 13 | 9.80 | Sağ | 2 | 86 | Yay | yuvarlak kare 1. köşe |
| 14 | 10.46 | Sağ | 27 | 82 | Yay | yuvarlak kare 2. köşe |
| 15 | 11.17 | Sağ | 26 | 29 | Keskin | yuvarlak kare 3. köşe |
| 16 | 11.81 | Sol | 14 | 86 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 17 | 12.29 | Sağ | 0 | 17 | Keskin | sol kenar köşesi |
| 18 | 13.01 | Sağ | 6 | 83 | Yay | zikzak girişi |
| 19 | 13.69 | Sol | 1 | 33 | Keskin | zikzak 1. köşe |
| 20 | 14.35 | Sağ | 1 | 76 | Yay | zikzak 2. köşe |
| 21 | 15.09 | Sol | 27 | 34 | Keskin | zikzak 3. köşe |
| 22 | 15.83 | Sağ | 4 | 85 | Yay | zikzak çıkışı |
| 23 | 17.15 | Sağ | 13 | 80 | Yay | üst kenar sonu köşesi |
| 24 | 17.81 | Sol | 27 | 38 | Keskin | iç basamak |
| 25 | 18.57 | Sol | 13 | 35 | Keskin | çapraz başlangıcı |
| 26 | 19.37 | Sağ | 28 | 28 | Keskin | çapraz sonu |
| 27 | 19.88 | Sağ | 25 | 55 | Yay | sağ üst yuvarlak köşe |
| 28 | 20.98 | Sağ | 10 | 82 | Yay | kesikli bölümün alt köşesi |
| 29 | 22.05 | Sol | 1 | 72 | Yay | S viraj 1 |
| 30 | 22.71 | Sol | 4 | 21 | Keskin | S viraj 2 |
| 31 | 23.80 | Sağ | 4 | 68 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 53 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.08 | 0.14 | Sol | 57 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.90 | 0.93 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.97 | 0.98 | Sağ | 8 | altı | sağ alt yuvarlak köşe | 0.98 sn dönüş başladı (okuma 8), 58° / 244 ms |
| 1.01 | 1.03 | Sağ | 29 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.13 | 1.15 | Sağ | 30 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.19 | 1.20 | Sağ | 32 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.02 | 2.03 | Sağ | 70 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.07 | 2.07 | Sağ | 39 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.09 | 2.10 | Sağ | 13 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.40 | 2.42 | Sağ | 22 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.44 | 2.45 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.82 | 2.84 | Sağ | 48 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.87 | 2.87 | Sağ | 41 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.87 | 2.87 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.89 | 2.89 | Sol | 22 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 2.89 | 2.90 | Sağ | 13 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.33 | 3.33 | Sağ | 58 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.35 | 3.35 | Sağ | 56 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.68 | 3.68 | Sağ | 45 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.71 | 3.71 | Sağ | 45 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.00 | 4.00 | Sağ | 30 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.02 | 4.03 | Sağ | 27 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.29 | 4.30 | Sağ | 20 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.32 | 4.32 | Sağ | 22 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.59 | 4.60 | Sağ | 20 | altı | sağ kare 3. köşe | 4.60 sn dönüş başladı (okuma 20), 86° / 419 ms, keskin köşe |
| 4.62 | 4.62 | Sağ | 36 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.93 | 4.94 | Sağ | 21 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.96 | 4.97 | Sağ | 14 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.21 | 5.23 | Sol | 65 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.29 | 5.29 | Sağ | 33 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.30 | 5.30 | Sol | 71 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.31 | 5.32 | Sağ | 15 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.69 | 5.69 | Sol | 29 | altı | kare çıkışı | 5.69 sn dönüş başladı (okuma 29), 90° / 434 ms, keskin köşe |
| 5.71 | 5.71 | Sol | 32 | altı | kare çıkışı | Yeni dönüş yok |
| 6.05 | 6.05 | Sol | 34 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.07 | 6.08 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.48 | 6.48 | Sağ | 32 | altı | alt basamak | Yeni dönüş yok |
| 6.50 | 6.51 | Sağ | 12 | altı | alt basamak | Yeni dönüş yok |
| 6.84 | 6.85 | Sağ | 17 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.87 | 6.88 | Sağ | 16 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.50 | 7.51 | Sağ | 10 | altı | sol alt yuvarlak köşe | 7.51 sn dönüş başladı (okuma 10), 68° / 295 ms |
| 7.53 | 7.54 | Sağ | 13 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 7.71 | 7.73 | Sağ | 13 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.77 | 7.77 | Sağ | 70 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.05 | 8.06 | Sağ | 10 | altı | sol alt yuvarlak köşe 2 | 8.06 sn dönüş başladı (okuma 10), 64° / 255 ms |
| 8.09 | 8.11 | Sağ | 26 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.21 | 8.23 | Sağ | 18 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.27 | 8.29 | Sağ | 12 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.64 | 8.64 | Sol | 56 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 8.66 | 8.66 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 8.88 | 8.89 | Sol | 28 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.92 | 8.92 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.24 | 9.24 | Sol | 47 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.25 | 9.25 | Sağ | 36 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.25 | 9.26 | Sol | 8 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.28 | 9.29 | Sağ | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.73 | 9.76 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 9.79 | 9.79 | Sağ | 34 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 9.83 | 9.83 | Sağ | 55 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.86 | 9.87 | Sol | 70 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.98 | 10.00 | Sağ | 33 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.03 | 10.04 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.45 | 10.46 | Sağ | 27 | altı | yuvarlak kare 2. köşe | 10.46 sn dönüş başladı (okuma 27), 82° / 375 ms |
| 10.49 | 10.49 | Sağ | 49 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.58 | 10.59 | Sol | 66 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.75 | 10.76 | Sağ | 13 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.78 | 10.78 | Sağ | 24 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.16 | 11.17 | Sağ | 26 | altı | yuvarlak kare 3. köşe | 11.17 sn dönüş başladı (okuma 26), 70° / 313 ms |
| 11.19 | 11.20 | Sağ | 21 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.40 | 11.41 | Sağ | 31 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.44 | 11.44 | Sağ | 36 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.81 | 11.81 | Sağ | 13 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.81 | 11.81 | Sol | 14 | altı | yuvarlak kare kavşağı (2. geçiş) | 11.81 sn dönüş başladı (okuma 14), 0° / 4 ms |
| 11.84 | 11.84 | Sol | 55 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.84 | 11.85 | Sağ | 28 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.88 | 11.88 | Sağ | 73 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 12.28 | 12.28 | Sağ | 34 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.29 | 12.30 | Sağ | 17 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.61 | 12.62 | Sağ | 21 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.64 | 12.65 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.94 | 12.95 | Sağ | 70 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.00 | 13.00 | Sağ | 48 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.03 | 13.14 | Sağ | 24 | altı | zikzak girişi | Yeni dönüş yok |
| 13.06 | 13.18 | Sol | 54 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.18 | 13.19 | Sağ | 38 | üstü veya eşit | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.34 | 13.35 | Sağ | 62 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.60 | 13.63 | Sol | 63 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.71 | 13.71 | Sol | 45 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.00 | 14.00 | Sol | 37 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.03 | 14.03 | Sol | 47 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.33 | 14.33 | Sağ | 45 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.36 | 14.37 | Sağ | 16 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.46 | 14.48 | Sol | 57 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.68 | 14.69 | Sağ | 26 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.71 | 14.72 | Sağ | 17 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.02 | 15.03 | Sol | 64 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 27 | altı | zikzak 3. köşe | 15.09 sn dönüş başladı (okuma 27), 75° / 322 ms, keskin köşe |
| 15.11 | 15.12 | Sol | 12 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 15.34 | 15.34 | Sol | 43 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.37 | 15.38 | Sol | 21 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.72 | 15.72 | Sol | 69 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 15.81 | 15.82 | Sağ | 33 | altı | zikzak çıkışı | Yeni dönüş yok |
| 15.85 | 15.87 | Sağ | 22 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.27 | 16.28 | Sağ | 29 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 16.31 | 16.31 | Sağ | 37 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.12 | 17.15 | Sağ | 13 | altı | üst kenar sonu köşesi | 17.15 sn dönüş başladı (okuma 13), 87° / 405 ms, keskin köşe |
| 17.17 | 17.18 | Sağ | 23 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.48 | 17.48 | Sağ | 36 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.50 | 17.50 | Sağ | 40 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.81 | 17.81 | Sol | 27 | altı | iç basamak | 17.81 sn dönüş başladı (okuma 27), 92° / 429 ms, keskin köşe |
| 17.83 | 17.83 | Sol | 30 | altı | iç basamak | Yeni dönüş yok |
| 18.16 | 18.17 | Sol | 14 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.19 | 18.20 | Sol | 14 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.56 | 18.57 | Sol | 13 | altı | çapraz başlangıcı | 18.57 sn dönüş başladı (okuma 13), 54° / 270 ms, keskin köşe |
| 18.61 | 18.61 | Sol | 42 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 18.73 | 18.75 | Sol | 17 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.78 | 18.78 | Sol | 33 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.37 | 19.37 | Sağ | 28 | altı | çapraz sonu | 19.37 sn dönüş başladı (okuma 28), 40° / 181 ms, keskin köşe |
| 19.42 | 19.45 | Sağ | 14 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.50 | 19.51 | Sağ | 20 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.78 | 19.81 | Sağ | 51 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 19.88 | 19.88 | Sağ | 25 | altı | sağ üst yuvarlak köşe | 19.88 sn dönüş başladı (okuma 25), 61° / 257 ms |
| 19.91 | 19.93 | Sağ | 23 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 20.04 | 20.09 | Sağ | 13 | altı | kesikli bölüm | Yeni dönüş yok |
| 20.49 | 20.51 | Sağ | 61 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 20.87 | 20.90 | Sağ | 54 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 20.96 | 20.98 | Sağ | 10 | altı | kesikli bölümün alt köşesi | 20.98 sn dönüş başladı (okuma 10), 55° / 220 ms |
| 21.01 | 21.03 | Sağ | 30 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.11 | 21.13 | Sağ | 11 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.16 | 21.18 | Sağ | 17 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.97 | 22.00 | Sol | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.04 | 22.04 | Sol | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.07 | 22.07 | Sol | 38 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 22.24 | 22.27 | Sol | 15 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 22.29 | 22.30 | Sol | 29 | altı | S viraj 2 | Yeni dönüş yok |
| 22.63 | 22.65 | Sol | 66 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 22.74 | 22.74 | Sol | 34 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 22.77 | 22.77 | Sağ | 54 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 22.81 | 22.89 | Sol | 63 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 22.98 | 23.00 | Sol | 12 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 23.63 | 23.65 | Sağ | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 23.69 | 23.79 | Sağ | 34 | altı | S viraj sonu | Yeni dönüş yok |
| 23.73 | 23.73 | Sol | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 23.82 | 23.96 | Sağ | 14 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 23.95 | 23.98 | Sol | 67 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.01 | 24.01 | Sağ | 58 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.24 | 25.26 | Sağ | 72 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.37 | 25.43 | Sol | 10 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 25.40 sn dönüş başladı (okuma 26), 1° / 53 ms |
| 25.45 | 25.46 | Sağ | 10 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.0, 12 R90S 2.2, 13 X 3.0, 14 R90S 3.4, 15 R90S 4.1, 16 R90S 4.8, 17 X 5.5, 18 L90S 5.8, 19 R90S 6.6, 20 R90C 7.5, 21 R90C 8.1, 22 L90C 8.7, 23 X 9.7, 24 R90C 9.8, 25 R90C 10.5, 26 R90C 11.2, 27 X 11.9, 28 R90S 12.4, 29 R45S 13.1, 30 L90S 13.8, 31 R90S 14.5, 32 L90S 15.1, 33 R45S 15.9, 34 R90S 16.1, 1 R90S 17.3, 2 L90S 17.9, 3 L60S 18.6, 4 R60S 19.4, 5 R90C 19.9, 6 GAP 20.4, 7 R90C 21.0, 8 L90C 22.0, 9 L90C 22.7, 10 R90C 23.8

Gorseller:
- docs/analiz/kuzeyking_hiz2yon_cw_kosu1/2026-11-28-kuzeyking-hiz2yon-cw-kosu1_kart.png
- docs/analiz/kuzeyking_hiz2yon_cw_kosu1/2026-11-28-kuzeyking-hiz2yon-cw-kosu1_donusler.png
- docs/analiz/kuzeyking_hiz2yon_cw_kosu1/2026-11-28-kuzeyking-hiz2yon-cw-kosu1_genel.png
- docs/analiz/kuzeyking_hiz2yon_cw_kosu1/2026-11-28-kuzeyking-hiz2yon-cw-kosu1_yon.png
