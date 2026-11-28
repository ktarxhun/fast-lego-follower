# Kosu analizi: 2026-11-28-kuzeyking-yarisma-cw-kosu4

Kaynak: YOGUN bellek kaydi (2407 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 26.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: 25.66 sn.
Son durum: DUR. Donus 36 (kose 30, duzlukte duzeltme 2, kavsakta 3, ters taraf kipirtisi 0, TERS 1), donuslerde toplam 10.1 sn. Ani teker komut degisimi 139 (5.3/sn).

## Kritik olaylar

### 1. TERS_DONUS  (2.79 - 2.98 sn)
Yer: rota 1579 mm: onceki eleman 12 R90S (83 mm geride), sonraki 13 X (305 mm ileride)
- robot SOL dondu (+35 derece, 186 ms); burada beklenen eleman 12 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 0/92/90/82
- olaydan once cizgi: -47 ms robotun SOLUNDA 40 mm, -35 ms robotun SOLUNDA 47 mm, -24 ms robotun SOLUNDA 48 mm, -14 ms robotun SOLUNDA 49 mm, -4 ms robotun SOLUNDA 45 mm
```
    -101 ms T        D/C/E/F  91  14  85  86  komut    0/1000  yon   -215 rota   -182 hata  -33  rota  1529 mm
     -91 ms T        D/C/E/F  89   0  84  84  komut    0/1000  yon   -217 rota   -182 hata  -35  rota  1532 mm
     -81 ms T        D/C/E/F  92  33  83  82  komut  772/1000  yon   -218 rota   -182 hata  -36  rota  1535 mm
     -70 ms T        D/C/E/F  51  81  84  83  komut  955/1000  yon   -218 rota   -181 hata  -37  rota  1541 mm
     -59 ms T        D/C/E/F  38  88  82  81  komut  960/1000  yon   -218 rota   -181 hata  -36  rota  1546 mm
     -47 ms T        D/C/E/F  22  89  84  81  komut  871/1000  yon   -217 rota   -181 hata  -36  rota  1551 mm
     -35 ms T        D/C/E/F  17  93  88  83  komut  812/1000  yon   -216 rota   -181 hata  -35  rota  1559 mm
     -24 ms T        D/C/E/F   6  93  89  83  komut  708/1000  yon   -215 rota   -181 hata  -34  rota  1564 mm
     -14 ms T        D/C/E/F   0  94  87  84  komut  722/1000  yon   -214 rota   -181 hata  -34  rota  1571 mm
      -4 ms T        D/C/E/F   0  92  86  81  komut  731/1000  yon   -214 rota   -181 hata  -34  rota  1576 mm
      +0 ms SOL_BAS  D/C/E/F   0  92  90  82  komut -850/1000  yon   -214 rota   -181 hata  -33  rota  1579 mm
     +10 ms SOL      D/C/E/F   0  98  93  89  komut -850/1000  yon   -213 rota   -181 hata  -33  rota  1585 mm
     +22 ms SOL      D/C/E/F  15  99  93  85  komut -850/1000  yon   -213 rota   -181 hata  -32  rota  1591 mm
     +33 ms SOL      D/C/E/F  38  97  95  88  komut -850/1000  yon   -212 rota   -181 hata  -32  rota  1597 mm
     +44 ms SOL      D/C/E/F  75  99  97  88  komut -850/1000  yon   -211 rota   -181 hata  -30  rota  1602 mm
     +54 ms SOL      D/C/E/F  81  98  98  88  komut    0/1000  yon   -210 rota   -180 hata  -30  rota  1604 mm
     +65 ms SOL      D/C/E/F  77 100 100  89  komut    0/1000  yon   -208 rota   -181 hata  -27  rota  1609 mm
     +76 ms SOL      D/C/E/F  59  98 100  91  komut    0/1000  yon   -206 rota   -181 hata  -25  rota  1613 mm
     +87 ms SOL      D/C/E/F  43 100 100  89  komut    0/1000  yon   -204 rota   -180 hata  -23  rota  1616 mm
     +98 ms SOL      D/C/E/F  17  98 100  88  komut    0/1000  yon   -201 rota   -180 hata  -21  rota  1621 mm
    +108 ms SOL      D/C/E/F   0  97  99  89  komut    0/1000  yon   -199 rota   -180 hata  -18  rota  1625 mm
    +118 ms SOL      D/C/E/F   0 100 100  89  komut    0/1000  yon   -196 rota   -180 hata  -16  rota  1628 mm
    +128 ms SOL      D/C/E/F  11  97 100  91  komut    0/1000  yon   -194 rota   -181 hata  -13  rota  1633 mm
    +138 ms SOL      D/C/E/F  94  98  97  84  komut    0/1000  yon   -191 rota   -180 hata  -11  rota  1636 mm
    +149 ms SOL      D/C/E/F  97  99  99  90  komut    0/1000  yon   -188 rota   -180 hata   -8  rota  1640 mm
    +160 ms SOL      D/C/E/F  97  93  99  87  komut    0/1000  yon   -186 rota   -181 hata   -5  rota  1646 mm
    +171 ms SOL      D/C/E/F 100  78  98  83  komut    0/1000  yon   -183 rota   -181 hata   -3  rota  1650 mm
    +176 ms SOL      D/C/E/F 100  34  99  88  komut    0/1000  yon   -182 rota   -180 hata   -1  rota  1652 mm
    +186 ms SOL_BIT  D/C/E/F 100   0  96  84  komut 1000/   0  yon   -179 rota   -180 hata   +2  rota  1656 mm
    +196 ms T        D/C/E/F 100   5  95  85  komut 1000/   0  yon   -176 rota   -181 hata   +5  rota  1660 mm
    +206 ms T        D/C/E/F  95  49  89  81  komut 1000/   0  yon   -173 rota   -180 hata   +7  rota  1662 mm
    +218 ms T        D/C/E/F  97  88  87  82  komut 1000/   0  yon   -170 rota   -180 hata  +10  rota  1667 mm
    +229 ms T        D/C/E/F  95  90  57  83  komut 1000/   0  yon   -169 rota   -180 hata  +11  rota  1671 mm
```

## Kavsaklar
- eleman 13 X, 3.2 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 5.7 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 9.9 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 27 X, 12.1 sn: K algisi yok, donus [('SOL', 0)], yon degisimi -3 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  799 |  2.2 /  0.7 |  0.0 | 2 |  98% | 1
12 R90S  -> 13 X     |  388 |  517 | 47.4 / 16.0 |  3.8 | 6 |  55% | 2
13 X     -> 14 R90S  |  288 |  809 |  1.5 /  0.4 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  733 |  2.7 /  0.7 |  5.9 | 5 |  91% | 1
18 L90S  -> 19 R90S  |  340 |  687 | 16.7 /  5.7 |  5.8 | 0 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  756 |  7.8 /  1.9 |  3.0 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  709 | 14.5 /  4.2 |  8.8 | 1 |  90% | 1
23 X     -> 24 R90C  |  280 |  788 |  1.5 /  0.5 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  795 |  1.2 /  0.3 |  0.0 | 2 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  693 | 10.7 /  3.2 |  5.1 | 0 |  96% | 1
30 L90S  -> 31 R90S  |  316 |  632 | 16.3 /  5.0 |  6.2 | 0 |  70% | 1
31 R90S  -> 32 L90S  |  316 |  724 |  7.1 /  2.4 |  6.9 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  707 | 12.7 /  4.4 |  5.1 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  791 |  5.7 /  1.8 |  0.0 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  716 |  6.1 /  2.2 |  0.0 | 2 |  87% | 1
 3 L60S  ->  4 R60S  |  396 |  740 |  5.2 /  1.5 |  8.7 | 2 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  802 |  2.0 /  0.8 |  0.0 | 2 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  806 |  0.9 /  0.2 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  776 | 18.1 /  5.0 |  1.4 | 0 |  92% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.08 | SOL |   -0 |    4 | - | duzeltme | 30/33/39/40
  1.01 | SAG |  -57 |  231 | 11 R90C (+1) | kose | 98/92/93/14
  2.10 | SAG | -115 |  559 | 12 R90S (-64) | kose | 92/77/46/0
  2.79 | SOL |  +35 |  186 | 12 R90S (+155) | TERS | 0/92/90/82
  3.18 | SOL |   -0 |    7 | 13 X (-125) | kavsakta | 30/38/82/46
  3.65 | SAG |  -97 |  421 | 14 R90S (-49) | kose | 94/83/46/0
  4.35 | SAG |  -80 |  350 | 15 R90S (-43) | kose | 100/11/56/11
  4.96 | SAG |  -89 |  386 | 16 R90S (-73) | kose | 96/84/71/8
  5.63 | SOL |   +0 |    8 | 17 X (-136) | kavsakta | 0/78/82/49
  6.02 | SOL |  +97 |  430 | 18 L90S (-26) | kose | 1/28/84/82
  6.84 | SAG |  -88 |  383 | 19 R90S (-43) | kose | 96/62/85/26
  7.84 | SAG |  -71 |  299 | 20 R90C (-28) | kose | 94/88/80/22
  8.41 | SAG |  -75 |  308 | 21 R90C (-33) | kose | 99/87/84/27
  9.03 | SOL |  +67 |  288 | 22 L90C (-4) | kose | 0/82/84/82
  9.65 | SOL |   +0 |    8 | 22 L90C (+329) | kose | 23/74/90/74
 10.18 | SAG |  -57 |  233 | 24 R90C (-7) | kose | 98/95/89/29
 10.80 | SAG |  -79 |  329 | 25 R90C (-22) | kose | 97/86/71/31
 11.51 | SAG |  -74 |  306 | 26 R90C (-5) | kose | 100/98/81/3
 12.16 | SOL |   +0 |    7 | 27 X (-41) | kavsakta | 31/88/86/79
 12.59 | SAG |  -96 |  422 | 28 R90S (-42) | kose | 100/77/88/11
 13.43 | SAG |  -44 |  232 | 29 R45S (+16) | kose | 72/61/60/31
 14.03 | SOL | +109 |  467 | 30 L90S (-67) | kose | 0/83/92/85
 14.80 | SAG |  -90 |  374 | 31 R90S (-129) | kose | 99/69/60/0
 15.55 | SOL |  +95 |  429 | 32 L90S (-41) | kose | 0/67/77/82
 16.41 | SAG | -130 |  492 | 33 R45S (-36) | kose | 97/96/91/23
 17.67 | SAG |  -90 |  389 | 1 R90S (-44) | kose | 96/69/55/1
 18.35 | SOL |  +86 |  387 | 2 L90S (-98) | kose | 8/77/91/86
 19.12 | SOL |  +50 |  241 | 3 L60S (-6) | kose | 4/65/85/85
 19.86 | SAG |  -55 |  260 | 4 R60S (-26) | kose | 92/96/89/0
 20.41 | SAG | -106 |  391 | 5 R90C (-5) | kose | 97/92/88/3
 21.54 | SAG |  -44 |  237 | 7 R90C (-96) | kose | 98/85/86/21
 21.93 | SAG |  -33 |  161 | 7 R90C (+96) | kose | 91/86/86/28
 22.90 | SOL |  +70 |  290 | 8 L90C (+3) | kose | 0/49/91/84
 23.53 | SOL |  +75 |  318 | 9 L90C (-17) | kose | 2/28/85/81
 24.66 | SAG |  -60 |  260 | 10 R90C (-6) | kose | 92/79/83/5
 26.14 | SAG |   +2 |   46 | - | duzeltme | 100/89/25/25

## Numaralı dış sensör dönüşleri
İlk tur: 35 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.08 | Sol | 30 | 33 | Keskin | S viraj sonu ile sağ alt yuvarlak köşe arası |
| 2 | 1.01 | Sağ | 14 | 93 | Yay | sağ alt yuvarlak köşe |
| 3 | 2.10 | Sağ | 0 | 46 | Keskin | sağ kare girişi |
| 4 | 2.79 | Sol | 0 | 92 | Yay | sağ kare girişi |
| 5 | 3.18 | Sol | 30 | 38 | Keskin | sağ kare kavşağı (1. geçiş) |
| 6 | 3.65 | Sağ | 0 | 46 | Keskin | sağ kare 1. köşe |
| 7 | 4.35 | Sağ | 11 | 56 | Yay | sağ kare 2. köşe |
| 8 | 4.96 | Sağ | 8 | 71 | Yay | sağ kare 3. köşe |
| 9 | 5.63 | Sol | 0 | 78 | Yay | sağ kare kavşağı (2. geçiş) |
| 10 | 6.02 | Sol | 1 | 28 | Keskin | kare çıkışı |
| 11 | 6.84 | Sağ | 26 | 85 | Yay | alt basamak |
| 12 | 7.84 | Sağ | 22 | 80 | Yay | sol alt yuvarlak köşe |
| 13 | 8.41 | Sağ | 27 | 84 | Yay | sol alt yuvarlak köşe 2 |
| 14 | 9.03 | Sol | 0 | 82 | Yay | yuvarlak kare girişi |
| 15 | 9.65 | Sol | 23 | 74 | Yay | yuvarlak kare girişi |
| 16 | 10.18 | Sağ | 29 | 89 | Yay | yuvarlak kare 1. köşe |
| 17 | 10.80 | Sağ | 31 | 71 | Yay | yuvarlak kare 2. köşe |
| 18 | 11.51 | Sağ | 3 | 81 | Yay | yuvarlak kare 3. köşe |
| 19 | 12.16 | Sol | 31 | 88 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 20 | 12.59 | Sağ | 11 | 88 | Yay | sol kenar köşesi |
| 21 | 13.43 | Sağ | 31 | 60 | Yay | zikzak girişi |
| 22 | 14.03 | Sol | 0 | 83 | Yay | zikzak 1. köşe |
| 23 | 14.80 | Sağ | 0 | 60 | Yay | zikzak 2. köşe |
| 24 | 15.55 | Sol | 0 | 67 | Yay | zikzak 3. köşe |
| 25 | 16.41 | Sağ | 23 | 91 | Yay | zikzak çıkışı |
| 26 | 17.67 | Sağ | 1 | 55 | Yay | üst kenar sonu köşesi |
| 27 | 18.35 | Sol | 8 | 77 | Yay | iç basamak |
| 28 | 19.12 | Sol | 4 | 65 | Yay | çapraz başlangıcı |
| 29 | 19.86 | Sağ | 0 | 89 | Yay | çapraz sonu |
| 30 | 20.41 | Sağ | 3 | 88 | Yay | sağ üst yuvarlak köşe |
| 31 | 21.54 | Sağ | 21 | 86 | Yay | kesikli bölümün alt köşesi |
| 32 | 21.93 | Sağ | 28 | 86 | Yay | kesikli bölümün alt köşesi |
| 33 | 22.90 | Sol | 0 | 49 | Keskin | S viraj 1 |
| 34 | 23.53 | Sol | 2 | 28 | Keskin | S viraj 2 |
| 35 | 24.66 | Sağ | 5 | 83 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.19 | Sol | 19 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 0.08 sn dönüş başladı (okuma 30), 0° / 4 ms |
| 0.07 | 0.18 | Sağ | 23 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Kavşak |
| 0.94 | 0.97 | Sağ | 52 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.00 | 1.01 | Sağ | 14 | altı | sağ alt yuvarlak köşe | 1.01 sn dönüş başladı (okuma 14), 57° / 231 ms |
| 1.04 | 1.05 | Sağ | 32 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.17 | 1.18 | Sağ | 25 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.21 | 1.22 | Sağ | 22 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.36 | 1.39 | Sağ | 61 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.38 | 1.38 | Sol | 72 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.09 | 2.09 | Sağ | 38 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.11 | 2.11 | Sağ | 21 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.59 | 2.59 | Sağ | 43 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.61 | 2.62 | Sağ | 9 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.72 | 2.76 | Sol | 17 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.81 | 2.83 | Sol | 15 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.87 | 2.89 | Sol | 17 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.92 | 2.92 | Sol | 11 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 3.10 | 3.14 | Sağ | 49 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.18 | 3.18 | Sağ | 46 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.18 | 3.20 | Sol | 27 | altı | sağ kare kavşağı (1. geçiş) | 3.18 sn dönüş başladı (okuma 30), 0° / 7 ms |
| 3.20 | 3.21 | Sağ | 8 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.65 | 3.65 | Sağ | 39 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.66 | 3.67 | Sağ | 22 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 4.00 | 4.01 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.03 | 4.03 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.35 | 4.35 | Sağ | 11 | altı | sağ kare 2. köşe | 4.35 sn dönüş başladı (okuma 11), 80° / 350 ms, keskin köşe |
| 4.38 | 4.38 | Sağ | 51 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.64 | 4.66 | Sağ | 14 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.95 | 4.96 | Sağ | 8 | altı | sağ kare 3. köşe | 4.96 sn dönüş başladı (okuma 8), 89° / 386 ms, keskin köşe |
| 4.98 | 4.98 | Sağ | 59 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.29 | 5.29 | Sağ | 43 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.31 | 5.31 | Sağ | 55 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.56 | 5.57 | Sol | 71 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.62 | 5.62 | Sol | 55 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.63 | 5.63 | Sağ | 49 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.65 | 5.65 | Sol | 70 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.65 | 5.66 | Sağ | 10 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.38 | 6.39 | Sol | 12 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.41 | 6.41 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.84 | 6.87 | Sağ | 24 | altı | alt basamak | 6.84 sn dönüş başladı (okuma 26), 88° / 383 ms, keskin köşe |
| 7.15 | 7.15 | Sağ | 68 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.17 | 7.18 | Sağ | 15 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.84 | 7.84 | Sağ | 22 | altı | sol alt yuvarlak köşe | 7.84 sn dönüş başladı (okuma 22), 71° / 299 ms |
| 7.88 | 7.88 | Sağ | 47 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.05 | 8.07 | Sağ | 11 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.10 | 8.10 | Sağ | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.41 | 8.41 | Sağ | 27 | altı | sol alt yuvarlak köşe 2 | 8.41 sn dönüş başladı (okuma 27), 75° / 308 ms |
| 8.45 | 8.45 | Sağ | 16 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.64 | 8.65 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.68 | 8.68 | Sağ | 48 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.98 | 8.99 | Sol | 68 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.03 | 9.03 | Sol | 38 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.05 | 9.05 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.24 | 9.25 | Sol | 24 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.28 | 9.28 | Sol | 47 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.65 | 9.66 | Sağ | 18 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.65 | 9.66 | Sol | 23 | altı | yuvarlak kare girişi | 9.65 sn dönüş başladı (okuma 23), 0° / 8 ms |
| 9.68 | 9.68 | Sağ | 47 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.68 | 9.68 | Sol | 36 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.11 | 10.14 | Sağ | 57 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.18 | 10.18 | Sağ | 29 | altı | yuvarlak kare 1. köşe | 10.18 sn dönüş başladı (okuma 29), 57° / 233 ms |
| 10.21 | 10.22 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.33 | 10.34 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.80 | 10.80 | Sağ | 31 | altı | yuvarlak kare 2. köşe | 10.80 sn dönüş başladı (okuma 31), 79° / 329 ms |
| 10.83 | 10.83 | Sağ | 44 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.91 | 10.91 | Sol | 68 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.06 | 11.06 | Sağ | 39 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.08 | 11.08 | Sağ | 49 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.50 | 11.50 | Sağ | 33 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 11.53 | 11.53 | Sağ | 42 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.74 | 11.74 | Sağ | 25 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.76 | 11.77 | Sağ | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.16 | 12.18 | Sol | 31 | altı | yuvarlak kare kavşağı (2. geçiş) | 12.16 sn dönüş başladı (okuma 31), 0° / 7 ms |
| 12.16 | 12.16 | Sağ | 18 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.22 | 12.22 | Sağ | 73 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 12.58 | 12.59 | Sağ | 11 | altı | sol kenar köşesi | 12.59 sn dönüş başladı (okuma 11), 96° / 422 ms, keskin köşe |
| 12.61 | 12.61 | Sağ | 45 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.93 | 12.93 | Sağ | 32 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.96 | 12.96 | Sağ | 50 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.30 | 13.30 | Sol | 62 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.38 | 13.43 | Sağ | 31 | altı | zikzak girişi | 13.43 sn dönüş başladı (okuma 31), 44° / 232 ms, keskin köşe |
| 13.39 | 13.43 | Sol | 65 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.46 | 13.46 | Sol | 73 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.47 | 13.55 | Sağ | 25 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.58 | 13.61 | Sağ | 13 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.96 | 13.97 | Sol | 65 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.02 | 14.02 | Sol | 33 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.04 | 14.04 | Sol | 29 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.42 | 14.43 | Sol | 13 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.46 | 14.46 | Sol | 36 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.79 | 14.79 | Sağ | 42 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.81 | 14.82 | Sağ | 18 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.91 | 14.94 | Sol | 63 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.10 | 15.10 | Sağ | 30 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.12 | 15.12 | Sağ | 13 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.47 | 15.49 | Sol | 63 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.56 | 15.56 | Sol | 26 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 15.90 | 15.90 | Sol | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.93 | 15.93 | Sol | 55 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.31 | 16.31 | Sol | 70 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 16.34 | 16.36 | Sağ | 65 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 16.40 | 16.41 | Sağ | 23 | altı | zikzak çıkışı | 16.41 sn dönüş başladı (okuma 23), 130° / 492 ms, keskin köşe |
| 16.44 | 16.45 | Sağ | 32 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.83 | 16.83 | Sağ | 33 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 16.86 | 16.86 | Sağ | 50 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.63 | 17.63 | Sağ | 71 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.66 | 17.66 | Sağ | 50 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.69 | 17.69 | Sağ | 56 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.99 | 18.00 | Sağ | 15 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.02 | 18.02 | Sağ | 31 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.35 | 18.35 | Sol | 8 | altı | iç basamak | 18.35 sn dönüş başladı (okuma 8), 86° / 387 ms, keskin köşe |
| 18.37 | 18.37 | Sol | 65 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 18.68 | 18.68 | Sol | 34 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.71 | 18.71 | Sol | 52 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.09 | 19.10 | Sağ | 65 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.12 | 19.12 | Sol | 54 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.16 | 19.16 | Sol | 25 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 19.29 | 19.30 | Sol | 21 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.33 | 19.33 | Sol | 38 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.85 | 19.85 | Sağ | 32 | altı | çapraz sonu | Yeni dönüş yok |
| 19.88 | 19.88 | Sağ | 46 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 20.06 | 20.07 | Sağ | 9 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.32 | 20.34 | Sağ | 59 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.41 | 20.41 | Sağ | 32 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.42 | 20.43 | Sağ | 15 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 20.61 | 20.62 | Sağ | 65 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.78 | 20.78 | Sol | 66 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.80 | 20.80 | Sol | 17 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.02 | 21.02 | Sol | 40 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.05 | 21.05 | Sol | 41 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.16 | 21.19 | Sağ | 58 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 21.52 | 21.54 | Sağ | 21 | altı | kesikli bölümün alt köşesi | 21.54 sn dönüş başladı (okuma 21), 44° / 237 ms |
| 21.59 | 21.69 | Sağ | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.73 | 21.74 | Sağ | 51 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.92 | 21.93 | Sağ | 28 | altı | kesikli bölümün alt köşesi | 21.93 sn dönüş başladı (okuma 28), 33° / 161 ms |
| 21.97 | 22.01 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.05 | 22.06 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.22 | 22.24 | Sağ | 67 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.22 | 22.24 | Sol | 73 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.81 | 22.84 | Sol | 64 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.91 | 22.92 | Sol | 8 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 23.11 | 23.12 | Sol | 14 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 23.15 | 23.16 | Sol | 15 | altı | S viraj 2 | Yeni dönüş yok |
| 23.46 | 23.47 | Sol | 71 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.53 | 23.53 | Sol | 45 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.55 | 23.55 | Sol | 39 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.59 | 23.60 | Sağ | 64 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 23.66 | 23.67 | Sol | 71 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 23.79 | 23.79 | Sol | 40 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.57 | 24.65 | Sağ | 39 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 24.68 | 24.72 | Sağ | 29 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.75 | 24.75 | Sağ | 72 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.77 | 24.79 | Sağ | 70 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.84 | 24.85 | Sağ | 15 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.85 | 24.85 | Sol | 74 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.88 | 24.89 | Sağ | 27 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.05 | 25.05 | Sağ | 72 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.96 | 25.97 | Sağ | 73 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.10 | 26.15 | Sağ | 15 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 26.14 sn dönüş başladı (okuma 25), 2° / 46 ms |
| 26.18 | 26.23 | Sol | 8 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.0, 12 R90S 2.2, 13 X 3.4, 14 R90S 3.7, 15 R90S 4.4, 16 R90S 5.1, 17 X 5.8, 18 L90S 6.1, 19 R90S 6.9, 20 R90C 7.9, 21 R90C 8.5, 22 L90C 9.0, 23 X 9.9, 24 R90C 10.2, 25 R90C 10.8, 26 R90C 11.5, 27 X 12.2, 28 R90S 12.7, 29 R45S 13.3, 30 L90S 14.2, 31 R90S 14.9, 32 L90S 15.6, 33 R45S 16.5, 34 R90S 16.7, 1 R90S 17.8, 2 L90S 18.4, 3 L60S 19.1, 4 R60S 19.9, 5 R90C 20.4, 6 GAP 20.9, 7 R90C 21.7, 8 L90C 22.9, 9 L90C 23.6, 10 R90C 24.7

Gorseller:
- docs/analiz/kuzeyking_yarisma_cw_kosu4/2026-11-28-kuzeyking-yarisma-cw-kosu4_kart.png
- docs/analiz/kuzeyking_yarisma_cw_kosu4/2026-11-28-kuzeyking-yarisma-cw-kosu4_donusler.png
- docs/analiz/kuzeyking_yarisma_cw_kosu4/2026-11-28-kuzeyking-yarisma-cw-kosu4_genel.png
- docs/analiz/kuzeyking_yarisma_cw_kosu4/2026-11-28-kuzeyking-yarisma-cw-kosu4_yon.png
- docs/analiz/kuzeyking_yarisma_cw_kosu4/2026-11-28-kuzeyking-yarisma-cw-kosu4_olay1.png
