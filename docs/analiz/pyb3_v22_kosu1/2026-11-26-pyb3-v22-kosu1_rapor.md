# Kosu analizi: 2026-11-26-pyb3-v22-kosu1

Kaynak: YOGUN bellek kaydi (2255 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 24.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 22.
Hizalama: robot ve rota yonu arasinda ortalama 5.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 7097 / 14096 mm ilerledi).
Son durum: DUR. Donus 46 (kose 42, duzlukte duzeltme 2, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 7.8 sn. Ani teker komut degisimi 218 (8.8/sn).

## Kritik olaylar
Yok: robot rotadan sapmadi, ters donmedi, kavsaklari duz gecti.

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  400 | 40.0 / 11.3 |  3.2 | 3 |  71% | 2
 8 R90C  ->  7 L90C  |  428 |  572 | 21.9 /  6.4 |  6.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  477 | 12.0 /  3.8 | 10.6 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  479 |  6.3 /  2.2 | 16.0 | 2 | 100% | 0
 1 L90S  -> 34 L90S  |  616 |  378 | 45.6 / 12.4 |  6.2 | 7 |  70% | 3
33 L45S  -> 32 R90S  |  324 |  518 | 20.9 /  6.8 |  5.0 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  545 | 19.4 /  5.4 |  5.4 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  567 |  6.8 /  1.9 | 10.9 | 0 | 100% | 0
30 R90S  -> 29 L45S  |  324 |  350 | 35.6 / 10.2 |  6.7 | 1 |  12% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.58 | SOL |  +45 |  183 | 10 L90C (-7) | kose | 11/98/97/97
  1.94 | SOL |  +20 |  153 | 10 L90C (+88) | kose | 9/78/96/94
  2.29 | SOL |  +21 |  152 | 10 L90C (+112) | kose | 24/95/97/99
  3.33 | SOL |  +18 |   93 | - | duzeltme | 30/97/98/99
  3.52 | SAG |  -10 |   85 | 9 R90C (-141) | kose | 97/97/99/0
  3.82 | SAG |  -16 |  127 | 9 R90C (-57) | kose | 96/81/96/33
  4.27 | SAG |  -42 |  235 | 9 R90C (-6) | kose | 96/96/97/31
  4.65 | SAG |  -15 |  180 | 9 R90C (+80) | kose | 96/95/97/13
  4.99 | SAG |  -18 |  156 | 9 R90C (+104) | kose | 95/93/92/10
  5.40 | SAG |  -16 |  120 | 8 R90C (-132) | kose | 96/96/98/24
  5.95 | SAG |  -35 |  184 | 8 R90C (-7) | kose | 99/99/98/21
  6.31 | SAG |  -19 |  154 | 8 R90C (+76) | kose | 99/96/88/7
  6.66 | SAG |  -19 |  136 | 8 R90C (+108) | kose | 100/99/99/24
  7.06 | SAG |  -16 |  113 | 8 R90C (+140) | kose | 100/100/100/29
  8.24 | SOL |  +30 |  169 | 7 L90C (-17) | kose | 28/98/97/98
  8.64 | SOL |  +24 |  134 | 7 L90C (+56) | kose | 24/83/96/97
  9.02 | SOL |  +22 |  132 | 7 L90C (+104) | kose | 31/96/94/96
  9.53 | SOL |  +25 |  151 | 7 L90C (+146) | kose | 1/95/97/98
 10.56 | SOL |  +49 |  179 | 5 L90C (-82) | kose | 0/98/95/97
 10.91 | SOL |  +20 |  163 | 5 L90C (+88) | kose | 6/79/98/99
 11.30 | SOL |  +20 |  134 | 5 L90C (+120) | kose | 27/97/98/99
 11.89 | SOL |  +35 |  155 | 4 L60S (-11) | kose | 27/33/98/97
 12.43 | SOL |  +18 |  131 | 4 L60S (+40) | kose | 29/96/96/99
 12.65 | SAG |   -8 |   58 | 4 L60S (+92) | ters_kipirti | 98/97/97/18
 13.24 | SAG |  -37 |  179 | 3 R60S (-24) | kose | 98/93/97/19
 13.61 | SAG |  -19 |  165 | 3 R60S (+44) | kose | 98/96/99/12
 14.00 | SAG |  -14 |  128 | 3 R60S (+52) | kose | 97/96/98/15
 14.76 | SAG |  -54 |  182 | 2 R90S (-7) | kose | 97/95/0/1
 15.10 | SAG |  -18 |  165 | 2 R90S (+44) | kose | 98/96/99/11
 15.48 | SAG |  -20 |  131 | 2 R90S (+52) | kose | 99/97/98/15
 16.11 | SOL |  +61 |  328 | 1 L90S (-17) | kose | 0/0/0/100
 16.56 | SOL |  +18 |  161 | 1 L90S (+48) | kose | 0/99/97/98
 17.22 | SOL |  +18 |  132 | 1 L90S (+174) | kose | 31/98/99/100
 17.44 | SAG |   -8 |   56 | 1 L90S (+245) | ters_kipirti | 97/95/99/12
 17.78 | SAG |  -18 |  140 | - | duzeltme | 97/96/97/27
 18.52 | SOL | +112 |  618 | 34 L90S (-20) | kose | 0/2/6/100
 19.29 | SOL |  +16 |  136 | 33 L45S (+44) | kose | 8/98/95/95
 20.10 | SAG |  -59 |  204 | 32 R90S (-11) | kose | 96/96/16/3
 20.46 | SAG |  -21 |  166 | 32 R90S (+52) | kose | 95/92/95/2
 21.31 | SOL |  +78 |  366 | 31 L90S (-17) | kose | 4/7/97/99
 21.80 | SOL |  +18 |  150 | 31 L90S (+56) | kose | 17/99/97/96
 22.46 | SOL |   -0 |   22 | 31 L90S (+72) | kose | 30/99/99/99
 23.07 | SAG | -100 |  507 | 30 R90S (-24) | kose | 98/97/97/20
 23.91 | SOL |  +45 |  222 | 29 L45S (-84) | kose | 5/0/97/98
 24.27 | SOL |  +16 |  155 | 29 L45S (+8) | kose | 13/97/94/96
 24.79 | SOL |   +0 |    6 | 29 L45S (+52) | kose | 31/3/39/36

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 46 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.58 | Sol | 11 | 98 | Yay | S viraj sonu |
| 2 | 1.94 | Sol | 9 | 78 | Yay | S viraj sonu |
| 3 | 2.29 | Sol | 24 | 95 | Yay | S viraj sonu |
| 4 | 3.33 | Sol | 30 | 97 | Yay | S viraj sonu ile S viraj 2 arası |
| 5 | 3.52 | Sağ | 0 | 99 | Yay | S viraj 2 |
| 6 | 3.82 | Sağ | 33 | 96 | Yay | S viraj 2 |
| 7 | 4.27 | Sağ | 31 | 97 | Yay | S viraj 2 |
| 8 | 4.65 | Sağ | 13 | 97 | Yay | S viraj 2 |
| 9 | 4.99 | Sağ | 10 | 92 | Yay | S viraj 2 |
| 10 | 5.40 | Sağ | 24 | 98 | Yay | S viraj 1 |
| 11 | 5.95 | Sağ | 21 | 98 | Yay | S viraj 1 |
| 12 | 6.31 | Sağ | 7 | 88 | Yay | S viraj 1 |
| 13 | 6.66 | Sağ | 24 | 99 | Yay | S viraj 1 |
| 14 | 7.06 | Sağ | 29 | 100 | Yay | S viraj 1 |
| 15 | 8.24 | Sol | 28 | 98 | Yay | kesikli bölümün alt köşesi |
| 16 | 8.64 | Sol | 24 | 83 | Yay | kesikli bölümün alt köşesi |
| 17 | 9.02 | Sol | 31 | 96 | Yay | kesikli bölümün alt köşesi |
| 18 | 9.53 | Sol | 1 | 95 | Yay | kesikli bölümün alt köşesi |
| 19 | 10.56 | Sol | 0 | 98 | Yay | sağ üst yuvarlak köşe |
| 20 | 10.91 | Sol | 6 | 79 | Yay | sağ üst yuvarlak köşe |
| 21 | 11.30 | Sol | 27 | 97 | Yay | sağ üst yuvarlak köşe |
| 22 | 11.89 | Sol | 27 | 33 | Keskin | çapraz sonu |
| 23 | 12.43 | Sol | 29 | 96 | Yay | çapraz sonu |
| 24 | 12.65 | Sağ | 18 | 97 | Yay | çapraz sonu |
| 25 | 13.24 | Sağ | 19 | 97 | Yay | çapraz başlangıcı |
| 26 | 13.61 | Sağ | 12 | 99 | Yay | çapraz başlangıcı |
| 27 | 14.00 | Sağ | 15 | 98 | Yay | çapraz başlangıcı |
| 28 | 14.76 | Sağ | 1 | 0 | Keskin | iç basamak |
| 29 | 15.10 | Sağ | 11 | 99 | Yay | iç basamak |
| 30 | 15.48 | Sağ | 15 | 98 | Yay | iç basamak |
| 31 | 16.11 | Sol | 0 | 0 | Keskin | üst kenar sonu köşesi |
| 32 | 16.56 | Sol | 0 | 99 | Yay | üst kenar sonu köşesi |
| 33 | 17.22 | Sol | 31 | 98 | Yay | üst kenar sonu köşesi |
| 34 | 17.44 | Sağ | 12 | 99 | Yay | üst kenar sonu köşesi |
| 35 | 17.78 | Sağ | 27 | 97 | Yay | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası |
| 36 | 18.52 | Sol | 0 | 2 | Keskin | sol üst köşe (bitişten önce) |
| 37 | 19.29 | Sol | 8 | 98 | Yay | zikzak çıkışı |
| 38 | 20.10 | Sağ | 3 | 16 | Keskin | zikzak 3. köşe |
| 39 | 20.46 | Sağ | 2 | 95 | Yay | zikzak 3. köşe |
| 40 | 21.31 | Sol | 4 | 7 | Keskin | zikzak 2. köşe |
| 41 | 21.80 | Sol | 17 | 99 | Yay | zikzak 2. köşe |
| 42 | 22.46 | Sol | 30 | 99 | Yay | zikzak 2. köşe |
| 43 | 23.07 | Sağ | 20 | 97 | Yay | zikzak 1. köşe |
| 44 | 23.91 | Sol | 5 | 0 | Keskin | zikzak girişi |
| 45 | 24.27 | Sol | 13 | 97 | Yay | zikzak girişi |
| 46 | 24.79 | Sol | 31 | 3 | Keskin | zikzak girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.54 | 1.54 | Sağ | 66 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.54 | 1.54 | Sol | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.58 | 1.58 | Sol | 11 | altı | S viraj sonu | 1.58 sn dönüş başladı (okuma 11), 45° / 183 ms |
| 1.61 | 1.61 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.75 | 1.75 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.93 | 1.94 | Sol | 9 | altı | S viraj sonu | 1.94 sn dönüş başladı (okuma 9), 20° / 153 ms |
| 1.98 | 2.00 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.03 | 2.04 | Sol | 31 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.07 | 2.07 | Sol | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.15 | 2.16 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.29 | 2.29 | Sol | 24 | altı | S viraj sonu | 2.29 sn dönüş başladı (okuma 24), 21° / 152 ms |
| 2.34 | 2.37 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.33 | 3.33 | Sol | 30 | altı | S viraj sonu ile S viraj 2 arası | 3.33 sn dönüş başladı (okuma 30), 18° / 93 ms |
| 3.37 | 3.38 | Sol | 11 | altı | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 3.56 | 3.56 | Sağ | 37 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.65 | 3.66 | Sol | 68 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.77 | 3.89 | Sağ | 24 | altı | S viraj 2 | 3.82 sn dönüş başladı (okuma 33), 16° / 127 ms |
| 4.25 | 4.27 | Sağ | 31 | altı | S viraj 2 | 4.27 sn dönüş başladı (okuma 31), 42° / 235 ms |
| 4.49 | 4.49 | Sağ | 70 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.65 | 4.65 | Sağ | 13 | altı | S viraj 2 | 4.65 sn dönüş başladı (okuma 13), 15° / 180 ms |
| 4.69 | 4.70 | Sağ | 23 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.76 | 4.76 | Sağ | 45 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.80 | 4.80 | Sağ | 35 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.98 | 4.99 | Sağ | 10 | altı | S viraj 2 | 4.99 sn dönüş başladı (okuma 10), 18° / 156 ms |
| 5.04 | 5.08 | Sağ | 14 | altı | S viraj 1 | Yeni dönüş yok |
| 5.11 | 5.11 | Sağ | 72 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.37 | 5.41 | Sağ | 12 | altı | S viraj 1 | 5.40 sn dönüş başladı (okuma 24), 16° / 120 ms |
| 5.48 | 5.49 | Sağ | 19 | altı | S viraj 1 | Yeni dönüş yok |
| 5.94 | 5.95 | Sağ | 21 | altı | S viraj 1 | 5.95 sn dönüş başladı (okuma 21), 35° / 184 ms |
| 6.00 | 6.00 | Sağ | 50 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 6.11 | 6.11 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.29 | 6.29 | Sağ | 48 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 6.36 | 6.36 | Sağ | 56 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 6.39 | 6.40 | Sağ | 28 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.44 | 6.44 | Sağ | 9 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.64 | 6.66 | Sağ | 24 | altı | S viraj 1 | 6.66 sn dönüş başladı (okuma 24), 19° / 136 ms |
| 6.76 | 6.76 | Sağ | 37 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 7.03 | 7.07 | Sağ | 10 | altı | S viraj 1 | 7.06 sn dönüş başladı (okuma 29), 16° / 113 ms |
| 7.14 | 7.14 | Sağ | 67 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 7.95 | 7.98 | Sol | 63 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 8.16 | 8.25 | Sol | 9 | altı | kesikli bölümün alt köşesi | 8.24 sn dönüş başladı (okuma 28), 30° / 169 ms |
| 8.29 | 8.29 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.38 | 8.38 | Sol | 55 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.63 | 8.64 | Sol | 24 | altı | kesikli bölümün alt köşesi | 8.64 sn dönüş başladı (okuma 24), 24° / 134 ms |
| 8.69 | 8.72 | Sol | 10 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.74 | 8.74 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 9.01 | 9.03 | Sol | 15 | altı | kesikli bölümün alt köşesi | 9.02 sn dönüş başladı (okuma 31), 22° / 132 ms |
| 9.13 | 9.13 | Sol | 46 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 9.52 | 9.52 | Sol | 48 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 9.55 | 9.56 | Sol | 33 | altı | kesikli bölüm | Yeni dönüş yok |
| 9.63 | 9.63 | Sol | 46 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 9.74 | 9.77 | Sağ | 17 | altı | kesikli bölüm | Yeni dönüş yok |
| 10.55 | 10.55 | Sol | 45 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 10.57 | 10.57 | Sol | 16 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 10.70 | 10.70 | Sol | 55 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 10.72 | 10.73 | Sol | 71 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 10.91 | 10.91 | Sol | 44 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 10.96 | 11.01 | Sol | 16 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 11.05 | 11.05 | Sol | 63 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 11.28 | 11.32 | Sol | 8 | altı | sağ üst yuvarlak köşe | 11.30 sn dönüş başladı (okuma 27), 20° / 134 ms |
| 11.38 | 11.39 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 11.88 | 11.89 | Sol | 27 | altı | çapraz sonu | 11.89 sn dönüş başladı (okuma 27), 35° / 155 ms, keskin köşe |
| 11.94 | 11.95 | Sol | 13 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 11.98 | 11.99 | Sol | 9 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 12.03 | 12.03 | Sol | 65 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 12.42 | 12.43 | Sol | 29 | altı | çapraz sonu | 12.43 sn dönüş başladı (okuma 29), 18° / 131 ms, keskin köşe |
| 12.52 | 12.52 | Sol | 68 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 12.62 | 12.65 | Sağ | 12 | altı | çapraz sonu | 12.65 sn dönüş başladı (okuma 18), 8° / 58 ms, keskin köşe |
| 13.22 | 13.24 | Sağ | 19 | altı | çapraz başlangıcı | 13.24 sn dönüş başladı (okuma 19), 37° / 179 ms, keskin köşe |
| 13.28 | 13.28 | Sağ | 51 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 13.37 | 13.37 | Sağ | 24 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 13.61 | 13.61 | Sağ | 12 | altı | çapraz başlangıcı | 13.61 sn dönüş başladı (okuma 12), 19° / 165 ms, keskin köşe |
| 13.67 | 13.70 | Sağ | 32 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 13.99 | 14.00 | Sağ | 15 | altı | çapraz başlangıcı | 14.00 sn dönüş başladı (okuma 15), 14° / 128 ms, keskin köşe |
| 14.76 | 14.76 | Sağ | 58 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 14.79 | 14.79 | Sağ | 31 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 14.90 | 14.90 | Sağ | 45 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 14.93 | 14.93 | Sağ | 27 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 15.09 | 15.10 | Sağ | 11 | altı | iç basamak | 15.10 sn dönüş başladı (okuma 11), 18° / 165 ms, keskin köşe |
| 15.15 | 15.20 | Sağ | 17 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 15.23 | 15.23 | Sağ | 68 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 15.47 | 15.48 | Sağ | 15 | altı | iç basamak | 15.48 sn dönüş başladı (okuma 15), 20° / 131 ms, keskin köşe |
| 15.58 | 15.58 | Sağ | 66 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 16.10 | 16.10 | Sol | 66 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.13 | 16.13 | Sol | 18 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.36 | 16.36 | Sol | 31 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 16.40 | 16.41 | Sol | 29 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 16.59 | 16.60 | Sol | 29 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 16.68 | 16.68 | Sol | 48 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 17.20 | 17.23 | Sol | 13 | altı | üst kenar sonu köşesi | 17.22 sn dönüş başladı (okuma 31), 18° / 132 ms, keskin köşe |
| 17.31 | 17.31 | Sol | 72 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 17.41 | 17.41 | Sağ | 16 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 17.44 | 17.45 | Sağ | 12 | altı | üst kenar sonu köşesi | 17.44 sn dönüş başladı (okuma 12), 8° / 56 ms, keskin köşe |
| 17.71 | 17.80 | Sağ | 8 | altı | üst kenar sonu köşesi ile sol üst köşe (bitişten önce) arası | 17.78 sn dönüş başladı (okuma 27), 18° / 140 ms |
| 18.50 | 18.50 | Sol | 48 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 18.54 | 18.54 | Sol | 65 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 18.83 | 18.84 | Sol | 18 | altı | zikzak çıkışı | Yeni dönüş yok |
| 19.04 | 19.05 | Sol | 15 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 19.10 | 19.10 | Sol | 44 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 19.29 | 19.29 | Sol | 8 | altı | zikzak çıkışı | 19.29 sn dönüş başladı (okuma 8), 16° / 136 ms, keskin köşe |
| 19.40 | 19.40 | Sol | 41 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 20.12 | 20.12 | Sağ | 9 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 20.25 | 20.25 | Sağ | 26 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 20.50 | 20.51 | Sağ | 13 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 20.56 | 20.56 | Sağ | 9 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 20.59 | 20.59 | Sağ | 34 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 21.33 | 21.33 | Sol | 43 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 21.52 | 21.52 | Sol | 64 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 21.58 | 21.60 | Sol | 28 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 21.79 | 21.80 | Sol | 17 | altı | zikzak 2. köşe | 21.80 sn dönüş başladı (okuma 17), 18° / 150 ms, keskin köşe |
| 21.84 | 21.87 | Sol | 19 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 21.91 | 21.91 | Sol | 69 | üstü veya eşit | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 22.42 | 22.50 | Sol | 12 | altı | zikzak 2. köşe | 22.46 sn dönüş başladı (okuma 30), 0° / 22 ms, keskin köşe |
| 22.47 | 22.47 | Sağ | 29 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 23.07 | 23.07 | Sağ | 20 | altı | zikzak 1. köşe | 23.07 sn dönüş başladı (okuma 20), 100° / 507 ms, keskin köşe |
| 23.11 | 23.12 | Sağ | 16 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 23.73 | 23.75 | Sağ | 14 | altı | zikzak girişi | Yeni dönüş yok |
| 23.80 | 23.82 | Sağ | 21 | altı | zikzak girişi | Yeni dönüş yok |
| 23.89 | 23.89 | Sol | 68 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 23.94 | 23.94 | Sol | 74 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 24.08 | 24.08 | Sol | 10 | altı | zikzak girişi | Yeni dönüş yok |
| 24.10 | 24.10 | Sol | 14 | altı | zikzak girişi | Yeni dönüş yok |
| 24.27 | 24.27 | Sol | 13 | altı | zikzak girişi | 24.27 sn dönüş başladı (okuma 13), 16° / 155 ms, keskin köşe |
| 24.31 | 24.32 | Sol | 23 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 24.36 | 24.36 | Sol | 39 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 24.40 | 24.40 | Sol | 73 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 24.77 | 24.81 | Sağ | 14 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Kavşak |
| 24.77 | 24.82 | Sol | 15 | altı | zikzak girişi | 24.79 sn dönüş başladı (okuma 31), 0° / 6 ms, keskin köşe |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.6, 9 R90C 4.3, 8 R90C 6.0, 7 L90C 8.3, 6 GAP 10.0, 5 L90C 10.7, 4 L60S 11.9, 3 R60S 13.3, 2 R90S 14.8, 1 L90S 16.2, 34 L90S 18.6, 33 L45S 19.0, 32 R90S 20.1, 31 L90S 21.4, 30 R90S 23.1, 29 L45S 24.3

Gorseller:
- docs/analiz/pyb3_v22_kosu1/2026-11-26-pyb3-v22-kosu1_kart.png
- docs/analiz/pyb3_v22_kosu1/2026-11-26-pyb3-v22-kosu1_donusler.png
- docs/analiz/pyb3_v22_kosu1/2026-11-26-pyb3-v22-kosu1_genel.png
- docs/analiz/pyb3_v22_kosu1/2026-11-26-pyb3-v22-kosu1_yon.png
