# Kosu analizi: 2026-11-27-kuzeyking-hiz-sinav-02

Kaynak: YOGUN bellek kaydi (1749 ornek, eksik parca 117). Yon: saat yonu tersi (CCW). Sure 26.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 90, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +4 derece (duzeltildi).
TUR SURESI: 25.52 sn.
Son durum: DUR. Donus 32 (kose 27, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 1, TERS 1), donuslerde toplam 10.8 sn. Ani teker komut degisimi 180 (6.8/sn).

## Kritik olaylar

### 1. TERS_DONUS  (8.14 - 8.62 sn)
Yer: rota 4490 mm: onceki eleman 2 R90S (110 mm geride), sonraki 1 L90S (206 mm ileride)
- robot SOL dondu (+93 derece, 478 ms); burada beklenen eleman 2 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 26/56/95/86
- olaydan once cizgi: -143 ms robotun SAGINDA 15 mm, -130 ms robotun SAGINDA 15 mm, -119 ms robotun SAGINDA 16 mm, -51 ms robotun SAGINDA 14 mm, -5 ms robotun SOLUNDA 13 mm
- olaydan onceki 5 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -164 ms T        D/C/E/F  92  81   0  89  komut 1000/ 784  yon    +15 rota    +17 hata   -1  rota  4360 mm
    -154 ms T        D/C/E/F  91  85   0  87  komut 1000/ 752  yon    +13 rota     +3 hata  +10  rota  4378 mm
    -143 ms T        D/C/E/F  89  85   0  87  komut 1000/ 754  yon    +12 rota     +1 hata  +11  rota  4385 mm
    -130 ms T        D/C/E/F  89  88   0  88  komut 1000/ 733  yon    +11 rota     +1 hata  +10  rota  4396 mm
    -119 ms T        D/C/E/F  94  89   0  91  komut 1000/ 731  yon    +10 rota     +1 hata   +9  rota  4403 mm
     -51 ms T        D/C/E/F  91  88  62  90  komut  949/1000  yon     +4 rota     -1 hata   +6  rota  4454 mm
     -39 ms T        D/C/E/F  94  90  76  92  komut  932/1000  yon     +4 rota     -1 hata   +5  rota  4461 mm
     -29 ms T        D/C/E/F  91  87  83  90  komut  893/1000  yon     +3 rota     -1 hata   +4  rota  4468 mm
     -17 ms T        D/C/E/F  92  85  90  90  komut  931/1000  yon     +2 rota     -0 hata   +3  rota  4477 mm
      -5 ms T        D/C/E/F  85  79  94  87  komut  851/1000  yon     +2 rota     +0 hata   +2  rota  4485 mm
      +0 ms SOL_BAS  D/C/E/F  26  56  95  86  komut -800/1000  yon     +2 rota     +1 hata   +1  rota  4490 mm
     +10 ms SOL      D/C/E/F   0   7  90  84  komut -800/1000  yon     +1 rota     +1 hata   +0  rota  4497 mm
     +20 ms SOL      D/C/E/F  33   0  92  85  komut -800/1000  yon     +1 rota     +1 hata   +0  rota  4515 mm
     +30 ms SOL      D/C/E/F  85  46  92  85  komut -800/1000  yon     +1 rota     +1 hata   +0  rota  4581 mm
     +41 ms SOL      D/C/E/F  89  88  95  89  komut -800/1000  yon     +1 rota     -0 hata   +2  rota  4647 mm
    +102 ms SOL      D/C/E/F  88  88 100  90  komut -300/1000  yon     +8 rota     +3 hata   +5  rota  4698 mm
    +112 ms SOL      D/C/E/F 100  91 100  90  komut -105/1000  yon    +10 rota     +4 hata   +5  rota  4702 mm
    +123 ms SOL      D/C/E/F  93  91 100  92  komut -105/1000  yon    +11 rota     +7 hata   +4  rota  4707 mm
    +136 ms SOL      D/C/E/F  95  87  98  92  komut    0/1000  yon    +14 rota    +13 hata   +2  rota  4713 mm
    +146 ms SOL      D/C/E/F  93  90  97  90  komut    0/1000  yon    +17 rota    +18 hata   -1  rota  4717 mm
    +212 ms SOL      D/C/E/F  97  82  84  87  komut -105/1000  yon    +32 rota    +34 hata   -1  rota  4727 mm
    +224 ms SOL      D/C/E/F 100  86  84  87  komut -105/1000  yon    +35 rota    +35 hata   -0  rota  4728 mm
    +234 ms SOL      D/C/E/F  96  85  85  89  komut -300/1000  yon    +37 rota    +35 hata   +2  rota  4728 mm
    +244 ms SOL      D/C/E/F  98  85  84  86  komut -300/1000  yon    +40 rota    +36 hata   +4  rota  4728 mm
    +256 ms SOL      D/C/E/F 100  87  84  86  komut -300/1000  yon    +42 rota    +37 hata   +6  rota  4729 mm
    +266 ms SOL      D/C/E/F  94  85  82  90  komut -300/1000  yon    +45 rota    +41 hata   +3  rota  4731 mm
    +277 ms SOL      D/C/E/F 100  88  84  89  komut -300/1000  yon    +48 rota    +50 hata   -2  rota  4736 mm
    +288 ms SOL      D/C/E/F  95  84  84  91  komut -300/1000  yon    +51 rota    +50 hata   +1  rota  4736 mm
    +299 ms SOL      D/C/E/F 100  86  86  85  komut -300/1000  yon    +54 rota    +50 hata   +4  rota  4736 mm
    +310 ms SOL      D/C/E/F  97  85  85  88  komut    0/1000  yon    +58 rota    +56 hata   +2  rota  4740 mm
    +371 ms SOL      D/C/E/F  36  87  85  87  komut  600/1000  yon    +77 rota    +79 hata   -2  rota  4755 mm
    +381 ms SOL      D/C/E/F  89  89  87  87  komut  600/1000  yon    +80 rota    +83 hata   -3  rota  4759 mm
    +391 ms SOL      D/C/E/F  95  88  88  86  komut  600/1000  yon    +83 rota    +86 hata   -3  rota  4763 mm
    +401 ms SOL      D/C/E/F  95  59  90  87  komut  600/1000  yon    +86 rota    +89 hata   -3  rota  4768 mm
    +410 ms SOL      D/C/E/F  93  16  90  89  komut -105/1000  yon    +87 rota    +90 hata   -3  rota  4773 mm
    +478 ms SOL_BIT  D/C/E/F  86  72  94  87  komut  896/1000  yon    +95 rota    +91 hata   +4  rota  4809 mm
    +490 ms T        D/C/E/F  90  75  94  90  komut  913/1000  yon    +95 rota    +91 hata   +4  rota  4817 mm
    +501 ms T        D/C/E/F  88  76  93  86  komut  890/1000  yon    +94 rota    +91 hata   +3  rota  4822 mm
    +514 ms T        D/C/E/F  88  76  94  91  komut  853/1000  yon    +94 rota    +91 hata   +3  rota  4830 mm
    +525 ms T        D/C/E/F  88  72  94  88  komut  864/1000  yon    +94 rota    +91 hata   +3  rota  4839 mm
```

## Kavsaklar
- eleman 27 X, 14.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 16.4 sn: K algisi yok, donus [('SAG', 0)], yon degisimi -0 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X, 20.5 sn: K algisi yok, donus -, yon degisimi +16 -> duz gecti
- eleman 13 X, 23.0 sn: K algisi VAR, donus -, yon degisimi +0 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  745 |  7.1 /  2.4 |  6.5 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  800 |  2.5 /  0.7 |  3.3 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  729 | 11.1 /  3.8 |  6.2 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  704 |  3.2 /  1.1 |  0.0 | 1 |  56% | 1
 1 L90S  -> 34 L90S  |  616 |  772 |  4.5 /  1.6 |  0.0 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  791 |  1.3 /  0.4 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  682 | 13.2 /  4.4 |  6.6 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  636 | 10.8 /  2.9 |  6.4 | 1 |  76% | 0
30 R90S  -> 29 L45S  |  324 |  729 |  4.1 /  1.0 |  5.8 | 0 | 100% | 0
28 L90S  -> 27 X     |  344 |  671 | 18.4 /  7.0 |  4.6 | 1 | 100% | 0
24 L90C  -> 23 X     |  280 |  699 | 13.0 /  4.6 |  6.8 | 4 |  87% | 1
23 X     -> 22 R90C  |  452 |  804 |  1.6 /  0.5 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  761 |  6.7 /  1.3 |  2.7 | 2 |  96% | 1
19 L90S  -> 18 R90S  |  340 |  692 | 15.1 /  5.6 |  6.5 | 0 | 100% | 0
17 X     -> 16 L90S  |  292 |  786 |  0.9 /  0.3 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  686 |  9.3 /  3.1 |  8.3 | 0 |  81% | 1
13 X     -> 12 L90S  |  388 |  753 |  6.9 /  1.6 |  3.9 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  708 | 17.5 /  5.1 |  6.0 | 2 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  763 |  6.5 /  1.5 |  4.8 | 3 |  90% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.30 | SOL |  +64 |  303 | 10 L90C (+8) | kose | 21/69/66/82
  2.50 | SAG |  -76 |  334 | 9 R90C (-7) | kose | 95/96/59/11
  3.14 | SAG |  -78 |  354 | 8 R90C (+5) | kose | 91/84/38/14
  4.30 | SOL |  +84 |  379 | 7 L90C (-7) | kose | 87/94/93/88
  5.34 | SOL |  +86 |  396 | 5 L90C (-31) | kose | 17/76/95/90
  5.98 | SOL |  +60 |  323 | 4 L60S (-46) | kose | 16/39/72/90
  6.80 | SAG |  -58 |  287 | 3 R60S (-28) | kose | 90/68/40/10
  7.28 | SOL |  +24 |  169 | 2 R90S (-114) | ters_kipirti | 24/92/100/89
  7.54 | SAG |  -79 |  319 | 2 R90S (-20) | kose | 91/85/4/9
  8.14 | SOL |  +93 |  478 | 2 R90S (+182) | TERS | 26/56/95/86
  9.29 | SOL | +127 |  524 | 34 L90S (-29) | kose | 12/75/70/85
 10.24 | SAG | -103 |  461 | 32 R90S (-15) | kose | 93/75/82/85
 11.02 | SOL |  +98 |  442 | 31 L90S (-31) | kose | 0/70/96/86
 11.74 | SAG | -109 |  439 | 30 R90S (-33) | kose | 91/81/0/84
 12.61 | SOL |  +30 |  149 | 29 L45S (-8) | kose | 27/73/93/90
 13.16 | SOL |  +98 |  456 | 28 L90S (-27) | kose | 0/42/82/88
 14.37 | SOL |  +80 |  376 | 26 L90C (-11) | kose | 8/79/90/89
 15.09 | SOL |  +82 |  382 | 25 L90C (+16) | kose | 39/80/82/85
 15.71 | SOL |  +64 |  277 | 24 L90C (+2) | kose | 0/91/90/90
 16.38 | SAG |   +0 |    5 | 23 X (-80) | kavsakta | 65/76/67/29
 16.86 | SAG |  -70 |  290 | 22 R90C (-3) | kose | 95/93/79/12
 17.50 | SOL |  +67 |  272 | 21 L90C (+19) | kose | 90/83/89/88
 17.98 | SOL |  +86 |  433 | 20 L90C (-17) | kose | 4/63/88/86
 19.00 | SOL |  +95 |  458 | 19 L90S (-61) | kose | 18/72/85/88
 19.82 | SAG |  -94 |  458 | 18 R90S (-51) | kose | 79/66/64/14
 20.94 | SOL |  +94 |  439 | 16 L90S (-25) | kose | 20/68/75/88
 21.62 | SOL |  +80 |  411 | 15 L90S (-73) | kose | 4/52/21/73
 22.30 | SOL |  +92 |  454 | 14 L90S (-47) | kose | 17/63/66/91
 22.94 | SAG |   -1 |    7 | 13 X (-125) | kavsakta | 89/91/10/29
 23.61 | SOL |  +94 |  449 | 12 L90S (-27) | kose | 0/28/85/83
 24.83 | SOL |  +56 |  246 | 11 L90C (+0) | kose | 27/85/91/92
 26.15 | SOL |   +2 |   44 | - | duzeltme | 25/13/24/51

## Numaralı dış sensör dönüşleri
İlk tur: 31 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.30 | Sol | 21 | 69 | Yay | S viraj sonu |
| 2 | 2.50 | Sağ | 11 | 59 | Yay | S viraj 2 |
| 3 | 3.14 | Sağ | 14 | 38 | Keskin | S viraj 1 |
| 4 | 4.30 | Sol | 87 | 94 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.34 | Sol | 17 | 76 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.98 | Sol | 16 | 39 | Keskin | çapraz sonu |
| 7 | 6.80 | Sağ | 10 | 40 | Keskin | çapraz başlangıcı |
| 8 | 7.28 | Sol | 24 | 92 | Yay | iç basamak |
| 9 | 7.54 | Sağ | 9 | 4 | Keskin | iç basamak |
| 10 | 8.14 | Sol | 26 | 56 | Yay | iç basamak |
| 11 | 9.29 | Sol | 12 | 75 | Yay | sol üst köşe (bitişten önce) |
| 12 | 10.24 | Sağ | 85 | 82 | Yay | zikzak 3. köşe |
| 13 | 11.02 | Sol | 0 | 70 | Yay | zikzak 2. köşe |
| 14 | 11.74 | Sağ | 84 | 0 | Keskin | zikzak 1. köşe |
| 15 | 12.61 | Sol | 27 | 73 | Yay | zikzak girişi |
| 16 | 13.16 | Sol | 0 | 42 | Keskin | sol kenar köşesi |
| 17 | 14.37 | Sol | 8 | 79 | Yay | yuvarlak kare 3. köşe |
| 18 | 15.09 | Sol | 39 | 80 | Yay | yuvarlak kare 2. köşe |
| 19 | 15.71 | Sol | 0 | 91 | Yay | yuvarlak kare 1. köşe |
| 20 | 16.38 | Sağ | 29 | 67 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 21 | 16.86 | Sağ | 12 | 79 | Yay | yuvarlak kare girişi |
| 22 | 17.50 | Sol | 90 | 83 | Yay | sol alt yuvarlak köşe 2 |
| 23 | 17.98 | Sol | 4 | 63 | Yay | sol alt yuvarlak köşe |
| 24 | 19.00 | Sol | 18 | 72 | Yay | alt basamak |
| 25 | 19.82 | Sağ | 14 | 64 | Yay | kare çıkışı |
| 26 | 20.94 | Sol | 20 | 68 | Yay | sağ kare 3. köşe |
| 27 | 21.62 | Sol | 4 | 52 | Yay | sağ kare 2. köşe |
| 28 | 22.30 | Sol | 17 | 63 | Yay | sağ kare 1. köşe |
| 29 | 22.94 | Sağ | 29 | 10 | Keskin | sağ kare kavşağı (1. geçiş) |
| 30 | 23.61 | Sol | 0 | 28 | Keskin | sağ kare girişi |
| 31 | 24.83 | Sol | 27 | 85 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.08 | 0.12 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.12 | Sol | 61 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.25 | 1.29 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.30 | Sol | 21 | altı | S viraj sonu | 1.30 sn dönüş başladı (okuma 21), 64° / 303 ms |
| 1.33 | 1.33 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.33 | 1.39 | Sol | 18 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.35 | 1.35 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.51 | 1.53 | Sol | 27 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.57 | 1.57 | Sol | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.80 | 1.86 | Sol | 59 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.42 | 2.50 | Sağ | 11 | altı | S viraj 2 | 2.50 sn dönüş başladı (okuma 11), 76° / 334 ms |
| 2.52 | 2.53 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.54 | 2.55 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.78 | 2.78 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.08 | 3.09 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.13 | 3.14 | Sağ | 14 | altı | S viraj 1 | 3.14 sn dönüş başladı (okuma 14), 78° / 354 ms |
| 3.16 | 3.17 | Sağ | 18 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.40 | 3.41 | Sağ | 28 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.44 | 3.45 | Sağ | 21 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.57 | 4.58 | Sol | 18 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.60 | 4.60 | Sol | 60 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.34 | 5.34 | Sol | 17 | altı | sağ üst yuvarlak köşe | 5.34 sn dönüş başladı (okuma 17), 86° / 396 ms |
| 5.37 | 5.37 | Sol | 50 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.66 | 5.70 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.98 | 5.98 | Sol | 16 | altı | çapraz sonu | 5.98 sn dönüş başladı (okuma 16), 60° / 323 ms, keskin köşe |
| 6.00 | 6.01 | Sol | 22 | altı | çapraz sonu | Yeni dönüş yok |
| 6.24 | 6.24 | Sol | 33 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.26 | 6.26 | Sol | 37 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.79 | 6.80 | Sağ | 10 | altı | çapraz başlangıcı | 6.80 sn dönüş başladı (okuma 10), 58° / 287 ms, keskin köşe |
| 6.82 | 6.82 | Sağ | 10 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.00 | 7.01 | Sağ | 37 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.03 | 7.04 | Sağ | 13 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.25 | 7.30 | Sol | 10 | altı | iç basamak | 7.28 sn dönüş başladı (okuma 24), 24° / 169 ms, keskin köşe |
| 7.34 | 7.38 | Sol | 9 | altı | iç basamak | Yeni dönüş yok |
| 7.54 | 7.54 | Sağ | 9 | altı | iç basamak | 7.54 sn dönüş başladı (okuma 9), 79° / 319 ms, keskin köşe |
| 7.57 | 7.58 | Sağ | 26 | altı | iç basamak | Yeni dönüş yok |
| 7.65 | 7.65 | Sol | 65 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.14 | 8.14 | Sol | 26 | altı | iç basamak | 8.14 sn dönüş başladı (okuma 26), 93° / 478 ms, keskin köşe |
| 8.16 | 8.16 | Sol | 33 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.51 | 8.51 | Sol | 36 | üstü veya eşit | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.23 | 9.25 | Sol | 59 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.29 | 9.29 | Sol | 12 | altı | sol üst köşe (bitişten önce) | 9.29 sn dönüş başladı (okuma 12), 127° / 524 ms, keskin köşe |
| 9.31 | 9.31 | Sol | 39 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.77 | 9.79 | Sol | 10 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.13 | 10.15 | Sağ | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.64 | 10.64 | Sağ | 55 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.02 | 11.02 | Sol | 47 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 11.03 | 11.04 | Sol | 9 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.39 | 11.41 | Sol | 16 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.63 | 11.66 | Sağ | 56 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.10 | 12.11 | Sağ | 18 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.13 | 12.14 | Sağ | 22 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.45 | 12.51 | Sağ | 52 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.45 | 12.63 | Sol | 9 | altı | zikzak girişi | 12.61 sn dönüş başladı (okuma 27), 30° / 149 ms, keskin köşe |
| 12.69 | 12.70 | Sol | 17 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 12.86 | 12.88 | Sağ | 71 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 13.10 | 13.12 | Sol | 65 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.17 | 13.17 | Sol | 30 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.79 | 13.79 | Sağ | 74 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.37 | 14.37 | Sol | 8 | altı | yuvarlak kare 3. köşe | 14.37 sn dönüş başladı (okuma 8), 80° / 376 ms |
| 14.39 | 14.39 | Sol | 59 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.99 | 15.01 | Sol | 69 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 39 | üstü veya eşit | yuvarlak kare 2. köşe | 15.09 sn dönüş başladı (okuma 39), 82° / 382 ms |
| 15.11 | 15.11 | Sağ | 59 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 15.25 | 15.29 | Sol | 65 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.33 | 15.34 | Sol | 30 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.37 | 15.37 | Sol | 53 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.65 | 15.66 | Sol | 66 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.70 | 15.70 | Sol | 71 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.73 | 15.74 | Sol | 24 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.76 | 15.77 | Sağ | 63 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.90 | 15.92 | Sol | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.37 | 16.38 | Sol | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.38 | 16.39 | Sağ | 29 | altı | yuvarlak kare kavşağı (1. geçiş) | 16.38 sn dönüş başladı (okuma 29), 0° / 5 ms |
| 16.40 | 16.40 | Sol | 62 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.85 | 16.86 | Sağ | 12 | altı | yuvarlak kare girişi | 16.86 sn dönüş başladı (okuma 12), 70° / 290 ms |
| 16.89 | 16.90 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.69 | 17.70 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.73 | 17.74 | Sol | 13 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.97 | 17.97 | Sol | 51 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.00 | 18.01 | Sol | 11 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 18.31 | 18.31 | Sol | 70 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.00 | 19.00 | Sol | 18 | altı | alt basamak | 19.00 sn dönüş başladı (okuma 18), 95° / 458 ms, keskin köşe |
| 19.02 | 19.02 | Sol | 31 | altı | alt basamak | Yeni dönüş yok |
| 19.82 | 19.82 | Sağ | 14 | altı | kare çıkışı | 19.82 sn dönüş başladı (okuma 14), 94° / 458 ms, keskin köşe |
| 19.84 | 19.84 | Sağ | 50 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 20.21 | 20.21 | Sağ | 54 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 20.24 | 20.24 | Sağ | 42 | üstü veya eşit | kare çıkışı sonrası | Yeni dönüş yok |
| 20.47 | 20.48 | Sağ | 23 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 20.94 | 20.94 | Sol | 20 | altı | sağ kare 3. köşe | 20.94 sn dönüş başladı (okuma 20), 94° / 439 ms, keskin köşe |
| 20.96 | 20.96 | Sol | 51 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 21.34 | 21.34 | Sol | 31 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 21.57 | 21.62 | Sağ | 69 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.61 | 21.61 | Sol | 59 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.64 | 21.64 | Sol | 58 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 21.97 | 21.98 | Sol | 14 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 22.30 | 22.30 | Sol | 17 | altı | sağ kare 1. köşe | 22.30 sn dönüş başladı (okuma 17), 92° / 454 ms, keskin köşe |
| 22.66 | 22.66 | Sol | 32 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.68 | 22.68 | Sol | 19 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 22.94 | 22.94 | Sağ | 29 | altı | sağ kare kavşağı (1. geçiş) | 22.94 sn dönüş başladı (okuma 29), 1° / 7 ms |
| 22.95 | 22.95 | Sol | 37 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 22.96 | 22.97 | Sağ | 8 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 22.97 | 22.97 | Sol | 29 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 23.60 | 23.60 | Sol | 37 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 23.62 | 23.62 | Sol | 33 | altı | sağ kare girişi | Yeni dönüş yok |
| 23.98 | 23.98 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 24.77 | 24.79 | Sol | 62 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 24.82 | 24.83 | Sol | 27 | altı | sağ alt yuvarlak köşe | 24.83 sn dönüş başladı (okuma 27), 56° / 246 ms |
| 24.86 | 24.87 | Sol | 29 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 25.04 | 25.05 | Sol | 23 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 26.01 | 26.30 | Sağ | 33 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 26.10 | 26.19 | Sol | 8 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | 26.15 sn dönüş başladı (okuma 25), 2° / 44 ms |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.5, 8 R90C 3.1, 7 L90C 4.3, 6 GAP 4.9, 5 L90C 5.4, 4 L60S 6.1, 3 R60S 6.9, 2 R90S 7.6, 1 L90S 8.2, 34 L90S 9.4, 33 L45S 9.8, 32 R90S 10.3, 31 L90S 11.1, 30 R90S 11.8, 29 L45S 12.6, 28 L90S 13.2, 27 X 14.1, 26 L90C 14.4, 25 L90C 15.1, 24 L90C 15.7, 23 X 16.5, 22 R90C 16.9, 21 L90C 17.5, 20 L90C 18.0, 19 L90S 19.1, 18 R90S 19.9, 17 X 20.6, 16 L90S 21.0, 15 L90S 21.7, 14 L90S 22.4, 13 X 23.1, 12 L90S 23.7, 11 L90C 24.8

Gorseller:
- docs/analiz/kuzeyking_hiz_sinav_02/2026-11-27-kuzeyking-hiz-sinav-02_kart.png
- docs/analiz/kuzeyking_hiz_sinav_02/2026-11-27-kuzeyking-hiz-sinav-02_donusler.png
- docs/analiz/kuzeyking_hiz_sinav_02/2026-11-27-kuzeyking-hiz-sinav-02_genel.png
- docs/analiz/kuzeyking_hiz_sinav_02/2026-11-27-kuzeyking-hiz-sinav-02_yon.png
- docs/analiz/kuzeyking_hiz_sinav_02/2026-11-27-kuzeyking-hiz-sinav-02_olay1.png
