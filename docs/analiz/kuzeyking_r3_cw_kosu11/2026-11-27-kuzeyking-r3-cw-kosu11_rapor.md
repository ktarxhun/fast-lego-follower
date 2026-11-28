# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu11

Kaynak: YOGUN bellek kaydi (2567 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 28.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: 27.19 sn.
Son durum: DUR. Donus 34 (kose 29, duzlukte duzeltme 1, kavsakta 3, ters taraf kipirtisi 0, TERS 1), donuslerde toplam 10.5 sn. Ani teker komut degisimi 126 (4.5/sn).

## Kritik olaylar

### 1. TERS_DONUS  (7.05 - 7.36 sn)
Yer: rota 3722 mm: onceki eleman 18 L90S (182 mm geride), sonraki 19 R90S (158 mm ileride)
- robot SAG dondu (-55 derece, 310 ms); burada beklenen eleman 18 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 100/92/88/33
- olaydan once cizgi: -135 ms robotun SAGINDA 18 mm, -121 ms robotun SAGINDA 13 mm, -18 ms robotun SAGINDA 51 mm, -7 ms robotun SAGINDA 53 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -110 ms T        D/C/E/F  96  84  81  91  komut  907/1000  yon   -347 rota   -360 hata  +13  rota  3644 mm
    -100 ms T        D/C/E/F 100  86  84  89  komut  947/1000  yon   -348 rota   -360 hata  +13  rota  3651 mm
     -89 ms T        D/C/E/F  98  85  86  90  komut  948/1000  yon   -348 rota   -360 hata  +12  rota  3658 mm
     -78 ms T        D/C/E/F 100  86  85  89  komut  970/ 989  yon   -348 rota   -360 hata  +12  rota  3665 mm
     -65 ms T        D/C/E/F  99  86  86  88  komut  980/ 979  yon   -348 rota   -360 hata  +12  rota  3674 mm
     -53 ms T        D/C/E/F 100  87  86  89  komut  978/ 981  yon   -348 rota   -360 hata  +12  rota  3684 mm
     -42 ms T        D/C/E/F 100  88  86  87  komut  974/ 985  yon   -348 rota   -360 hata  +12  rota  3691 mm
     -31 ms T        D/C/E/F 100  90  86  84  komut  982/ 977  yon   -348 rota   -360 hata  +12  rota  3699 mm
     -18 ms T        D/C/E/F 100  91  86  61  komut 1000/ 881  yon   -348 rota   -360 hata  +12  rota  3708 mm
      -7 ms T        D/C/E/F 100  92  87  49  komut 1000/ 870  yon   -348 rota   -360 hata  +12  rota  3714 mm
      +0 ms SAG_BAS  D/C/E/F 100  92  88  33  komut 1000/-1000  yon   -348 rota   -360 hata  +12  rota  3722 mm
     +11 ms SAG      D/C/E/F 100  94  85  18  komut 1000/-1000  yon   -348 rota   -360 hata  +12  rota  3729 mm
     +21 ms SAG      D/C/E/F  98  92  87   8  komut 1000/-1000  yon   -348 rota   -360 hata  +12  rota  3735 mm
     +31 ms SAG      D/C/E/F  96  92  88   2  komut 1000/-1000  yon   -348 rota   -360 hata  +12  rota  3742 mm
     +42 ms SAG      D/C/E/F 100  94  90   0  komut 1000/   0  yon   -349 rota   -360 hata  +11  rota  3747 mm
     +52 ms SAG      D/C/E/F 100  95  90   0  komut 1000/   0  yon   -349 rota   -360 hata  +11  rota  3750 mm
     +62 ms SAG      D/C/E/F  96  94  94   0  komut 1000/   0  yon   -350 rota   -360 hata  +10  rota  3754 mm
     +74 ms SAG      D/C/E/F 100  97  94   0  komut 1000/   0  yon   -351 rota   -360 hata   +9  rota  3761 mm
     +84 ms SAG      D/C/E/F 100  97  77   0  komut 1000/   0  yon   -352 rota   -361 hata   +8  rota  3763 mm
     +94 ms SAG      D/C/E/F  97  95  63   3  komut 1000/   0  yon   -354 rota   -360 hata   +6  rota  3768 mm
    +104 ms SAG      D/C/E/F  97  97  63  15  komut 1000/   0  yon   -355 rota   -360 hata   +4  rota  3773 mm
    +114 ms SAG      D/C/E/F 100  97  62  28  komut 1000/   0  yon   -357 rota   -360 hata   +3  rota  3775 mm
    +124 ms SAG      D/C/E/F  93  94  74  35  komut 1000/   0  yon   -359 rota   -360 hata   +1  rota  3800 mm
    +135 ms SAG      D/C/E/F  96  93  90   7  komut 1000/   0  yon   -361 rota   -360 hata   -1  rota  3824 mm
    +146 ms SAG      D/C/E/F  92  90  94   7  komut 1000/   0  yon   -363 rota   -361 hata   -2  rota  3852 mm
    +156 ms SAG      D/C/E/F  96  91  96   1  komut 1000/   0  yon   -365 rota   -361 hata   -4  rota  3880 mm
    +167 ms SAG      D/C/E/F  95  93  72   0  komut 1000/   0  yon   -368 rota   -363 hata   -5  rota  3883 mm
    +178 ms SAG      D/C/E/F  91  91  10   0  komut 1000/   0  yon   -370 rota   -365 hata   -5  rota  3890 mm
    +188 ms SAG      D/C/E/F 100  93  17   0  komut 1000/   0  yon   -373 rota   -368 hata   -5  rota  3891 mm
    +198 ms SAG      D/C/E/F  93  94  31   0  komut 1000/   0  yon   -375 rota   -372 hata   -3  rota  3897 mm
    +208 ms SAG      D/C/E/F  96  94  46   0  komut 1000/   0  yon   -377 rota   -378 hata   +0  rota  3901 mm
    +218 ms SAG      D/C/E/F 100  90  58   0  komut 1000/   0  yon   -380 rota   -381 hata   +1  rota  3904 mm
    +229 ms SAG      D/C/E/F  89  90  65   0  komut 1000/   0  yon   -382 rota   -382 hata   -1  rota  3904 mm
    +239 ms SAG      D/C/E/F  97  89  71   0  komut 1000/   0  yon   -384 rota   -382 hata   -3  rota  3904 mm
    +249 ms SAG      D/C/E/F  93  88  76   0  komut 1000/   0  yon   -387 rota   -389 hata   +2  rota  3909 mm
    +261 ms SAG      D/C/E/F  96  87  74   0  komut 1000/   0  yon   -390 rota   -394 hata   +4  rota  3911 mm
    +271 ms SAG      D/C/E/F  90  85  71   0  komut 1000/   0  yon   -392 rota   -394 hata   +2  rota  3912 mm
    +281 ms SAG      D/C/E/F  95  87  68  11  komut 1000/   0  yon   -395 rota   -395 hata   -0  rota  3912 mm
    +292 ms SAG      D/C/E/F  94  86  58  28  komut 1000/   0  yon   -398 rota   -395 hata   -3  rota  3912 mm
    +300 ms SAG      D/C/E/F  94  83  48  48  komut 1000/   0  yon   -400 rota   -395 hata   -5  rota  3912 mm
    +310 ms SAG_BIT  D/C/E/F  94  83  38  70  komut  150/1000  yon   -403 rota   -399 hata   -4  rota  3914 mm
    +320 ms T        D/C/E/F  92  82  26  88  komut  150/1000  yon   -406 rota   -406 hata   +0  rota  3918 mm
    +331 ms T        D/C/E/F  96  85  14  84  komut  150/1000  yon   -408 rota   -410 hata   +2  rota  3920 mm
    +344 ms T        D/C/E/F  91  85   0  91  komut  150/1000  yon   -411 rota   -410 hata   -1  rota  3920 mm
    +354 ms T        D/C/E/F  95  85   0  87  komut  150/1000  yon   -413 rota   -410 hata   -3  rota  3920 mm
```

## Kavsaklar
- eleman 13 X, 3.3 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 6.0 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 10.3 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 27 X, 12.9 sn: K algisi yok, donus [('SOL', 0)], yon degisimi -3 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  696 | 10.5 /  2.6 |  5.3 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  673 |  3.5 /  0.7 |  0.0 | 2 |  91% | 1
13 X     -> 14 R90S  |  288 |  752 |  0.8 /  0.3 |  0.0 | 2 | 100% | 0
16 R90S  -> 17 X     |  292 |  706 |  0.8 /  0.2 |  0.0 | 1 |  91% | 1
18 L90S  -> 19 R90S  |  340 |  588 | 13.5 /  3.2 |  5.8 | 0 |  54% | 1
19 R90S  -> 20 R90C  |  540 |  704 |  6.8 /  1.5 |  3.6 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  618 | 11.2 /  3.8 |  6.8 | 1 |  86% | 1
23 X     -> 24 R90C  |  280 |  741 |  1.2 /  0.3 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  750 |  1.6 /  0.4 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  725 |  1.0 /  0.3 |  0.0 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  599 |  4.9 /  1.1 |  6.5 | 2 |  64% | 1
31 R90S  -> 32 L90S  |  316 |  698 |  2.3 /  0.6 |  0.0 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  690 |  3.6 /  1.3 | 10.2 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  720 |  3.3 /  0.9 |  0.0 | 1 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  677 |  3.5 /  1.0 |  0.0 | 2 |  83% | 1
 3 L60S  ->  4 R60S  |  396 |  704 |  6.6 /  2.3 |  0.0 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  744 |  2.3 /  0.8 |  0.0 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  732 |  1.1 /  0.3 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  737 | 22.6 /  4.8 |  1.2 | 3 |  92% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.19 | SAG |  -62 |  279 | 11 R90C (+8) | kose | 93/87/86/21
  2.40 | SAG |  -86 |  409 | 12 R90S (-50) | kose | 95/81/79/12
  3.24 | SOL |   +0 |    4 | 13 X (-127) | kavsakta | 32/76/90/76
  3.73 | SAG |  -90 |  424 | 14 R90S (-55) | kose | 94/87/82/18
  4.46 | SAG |  -89 |  422 | 15 R90S (-55) | kose | 90/77/52/0
  5.17 | SAG |  -87 |  406 | 16 R90S (-50) | kose | 94/91/81/25
  5.87 | SOL |   +0 |    5 | 17 X (-149) | kavsakta | 8/81/83/72
  6.30 | SOL |  +97 |  460 | 18 L90S (-39) | kose | 0/46/87/89
  7.05 | SAG |  -55 |  310 | 18 L90S (+254) | TERS | 100/92/88/33
  7.52 | SAG |  -35 |  228 | 19 R90S (+40) | kose | 96/85/84/12
  8.35 | SAG |  -69 |  309 | 20 R90C (-7) | kose | 92/83/84/1
  8.92 | SAG |  -76 |  338 | 21 R90C (-21) | kose | 94/84/84/29
  9.57 | SOL |  +66 |  312 | 22 L90C (-20) | kose | 28/58/95/87
 10.25 | SOL |   +0 |    4 | 22 L90C (+331) | kose | 15/83/79/71
 10.80 | SAG |  -64 |  297 | 24 R90C (-15) | kose | 96/85/46/33
 11.51 | SAG |  -82 |  368 | 25 R90C (-19) | kose | 96/94/92/15
 12.25 | SAG |  -67 |  295 | 26 R90C (+4) | kose | 94/87/63/30
 12.95 | SOL |   -0 |    8 | 27 X (-46) | kavsakta | 12/82/73/48
 13.42 | SAG |  -95 |  446 | 28 R90S (-46) | kose | 99/82/84/23
 14.26 | SAG |  -47 |  250 | 29 R45S (+8) | kose | 89/80/81/5
 14.99 | SOL | +102 |  445 | 30 L90S (-58) | kose | 0/83/89/88
 15.75 | SAG |  -89 |  427 | 31 R90S (-137) | kose | 94/54/77/8
 16.57 | SOL |  +87 |  402 | 32 L90S (-50) | kose | 26/72/86/88
 17.44 | SAG | -138 |  556 | 33 R45S (-40) | kose | 93/90/94/6
 18.82 | SAG |  -88 |  417 | 1 R90S (-45) | kose | 93/83/81/12
 19.55 | SOL |  +90 |  429 | 2 L90S (-81) | kose | 19/78/77/89
 20.40 | SOL |  +42 |  213 | 3 L60S (-23) | kose | 16/55/96/90
 21.15 | SAG |  -50 |  257 | 4 R60S (-30) | kose | 96/87/37/20
 21.71 | SAG | -106 |  429 | 5 R90C (-2) | kose | 91/91/64/24
 23.10 | SAG |  -73 |  332 | 7 R90C (+25) | kose | 90/85/81/10
 24.30 | SOL |  +69 |  313 | 8 L90C (-9) | kose | 23/42/95/89
 25.00 | SOL |  +78 |  353 | 9 L90C (-26) | kose | 7/33/85/89
 26.22 | SAG |  -62 |  317 | 10 R90C (-11) | kose | 91/76/82/6
 27.93 | SOL |   +1 |    5 | - | duzeltme | 25/29/0/55

## Numaralı dış sensör dönüşleri
İlk tur: 33 tetik, 5 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.19 | Sağ | 21 | 86 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.40 | Sağ | 12 | 79 | Yay | sağ kare girişi |
| 3 | 3.24 | Sol | 32 | 76 | Yay | sağ kare kavşağı (1. geçiş) |
| 4 | 3.73 | Sağ | 18 | 82 | Yay | sağ kare 1. köşe |
| 5 | 4.46 | Sağ | 0 | 52 | Yay | sağ kare 2. köşe |
| 6 | 5.17 | Sağ | 25 | 81 | Yay | sağ kare 3. köşe |
| 7 | 5.87 | Sol | 8 | 81 | Yay | sağ kare kavşağı (2. geçiş) |
| 8 | 6.30 | Sol | 0 | 46 | Keskin | kare çıkışı |
| 9 | 7.05 | Sağ | 33 | 88 | Yay | kare çıkışı |
| 10 | 7.52 | Sağ | 12 | 84 | Yay | alt basamak |
| 11 | 8.35 | Sağ | 1 | 84 | Yay | sol alt yuvarlak köşe |
| 12 | 8.92 | Sağ | 29 | 84 | Yay | sol alt yuvarlak köşe 2 |
| 13 | 9.57 | Sol | 28 | 58 | Yay | yuvarlak kare girişi |
| 14 | 10.25 | Sol | 15 | 83 | Yay | yuvarlak kare girişi |
| 15 | 10.80 | Sağ | 33 | 46 | Keskin | yuvarlak kare 1. köşe |
| 16 | 11.51 | Sağ | 15 | 92 | Yay | yuvarlak kare 2. köşe |
| 17 | 12.25 | Sağ | 30 | 63 | Yay | yuvarlak kare 3. köşe |
| 18 | 12.95 | Sol | 12 | 82 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 19 | 13.42 | Sağ | 23 | 84 | Yay | sol kenar köşesi |
| 20 | 14.26 | Sağ | 5 | 81 | Yay | zikzak girişi |
| 21 | 14.99 | Sol | 0 | 83 | Yay | zikzak 1. köşe |
| 22 | 15.75 | Sağ | 8 | 77 | Yay | zikzak 2. köşe |
| 23 | 16.57 | Sol | 26 | 72 | Yay | zikzak 3. köşe |
| 24 | 17.44 | Sağ | 6 | 94 | Yay | zikzak çıkışı |
| 25 | 18.82 | Sağ | 12 | 81 | Yay | üst kenar sonu köşesi |
| 26 | 19.55 | Sol | 19 | 78 | Yay | iç basamak |
| 27 | 20.40 | Sol | 16 | 55 | Yay | çapraz başlangıcı |
| 28 | 21.15 | Sağ | 20 | 37 | Keskin | çapraz sonu |
| 29 | 21.71 | Sağ | 24 | 64 | Yay | sağ üst yuvarlak köşe |
| 30 | 23.10 | Sağ | 10 | 81 | Yay | kesikli bölümün alt köşesi |
| 31 | 24.30 | Sol | 23 | 42 | Keskin | S viraj 1 |
| 32 | 25.00 | Sol | 7 | 33 | Keskin | S viraj 2 |
| 33 | 26.22 | Sağ | 6 | 82 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.11 | 1.14 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.19 | 1.19 | Sağ | 21 | altı | sağ alt yuvarlak köşe | 1.19 sn dönüş başladı (okuma 21), 62° / 279 ms |
| 1.23 | 1.24 | Sağ | 26 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.37 | 1.39 | Sağ | 17 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.43 | 1.43 | Sağ | 55 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.39 | 2.40 | Sağ | 12 | altı | sağ kare girişi | 2.40 sn dönüş başladı (okuma 12), 86° / 409 ms, keskin köşe |
| 2.42 | 2.42 | Sağ | 40 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.73 | 2.74 | Sağ | 23 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.76 | 2.77 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.19 | 3.20 | Sağ | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.24 | 3.25 | Sol | 32 | altı | sağ kare kavşağı (1. geçiş) | 3.24 sn dönüş başladı (okuma 32), 0° / 4 ms |
| 3.25 | 3.25 | Sağ | 21 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.27 | 3.27 | Sağ | 40 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.27 | 3.27 | Sol | 28 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.73 | 3.73 | Sağ | 18 | altı | sağ kare 1. köşe | 3.73 sn dönüş başladı (okuma 18), 90° / 424 ms, keskin köşe |
| 3.75 | 3.75 | Sağ | 35 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 4.07 | 4.08 | Sağ | 27 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.10 | 4.11 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.47 | 4.48 | Sağ | 9 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.80 | 4.81 | Sağ | 16 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.83 | 4.84 | Sağ | 21 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.17 | 5.17 | Sağ | 25 | altı | sağ kare 3. köşe | 5.17 sn dönüş başladı (okuma 25), 87° / 406 ms, keskin köşe |
| 5.19 | 5.19 | Sağ | 33 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 5.50 | 5.51 | Sağ | 12 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.54 | 5.54 | Sağ | 30 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.87 | 5.88 | Sağ | 15 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.87 | 5.89 | Sol | 8 | altı | sağ kare kavşağı (2. geçiş) | 5.87 sn dönüş başladı (okuma 8), 0° / 5 ms |
| 5.90 | 5.90 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.29 | 6.29 | Sol | 36 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.31 | 6.31 | Sol | 23 | altı | kare çıkışı | Yeni dönüş yok |
| 6.68 | 6.68 | Sol | 65 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.70 | 6.70 | Sol | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 7.03 | 7.07 | Sağ | 8 | altı | kare çıkışı | 7.05 sn dönüş başladı (okuma 33), 55° / 310 ms, keskin köşe |
| 7.16 | 7.18 | Sağ | 15 | altı | alt basamak | Yeni dönüş yok |
| 7.33 | 7.36 | Sağ | 11 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.50 | 7.52 | Sağ | 12 | altı | alt basamak | 7.52 sn dönüş başladı (okuma 12), 35° / 228 ms, keskin köşe |
| 7.56 | 7.65 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.68 | 7.69 | Sağ | 35 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 8.33 | 8.33 | Sağ | 34 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.37 | 8.38 | Sağ | 17 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 8.56 | 8.62 | Sağ | 8 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.92 | 8.92 | Sağ | 29 | altı | sol alt yuvarlak köşe 2 | 8.92 sn dönüş başladı (okuma 29), 76° / 338 ms |
| 8.95 | 8.96 | Sağ | 17 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 9.16 | 9.19 | Sağ | 12 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.22 | 9.22 | Sağ | 24 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.52 | 9.53 | Sol | 68 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.57 | 9.57 | Sol | 28 | altı | yuvarlak kare girişi | 9.57 sn dönüş başladı (okuma 28), 66° / 312 ms |
| 9.60 | 9.60 | Sol | 34 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.81 | 9.82 | Sol | 12 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.84 | 9.85 | Sol | 9 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.24 | 10.25 | Sağ | 16 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.24 | 10.25 | Sol | 15 | altı | yuvarlak kare girişi | 10.25 sn dönüş başladı (okuma 15), 0° / 4 ms |
| 10.28 | 10.28 | Sağ | 46 | üstü veya eşit | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.74 | 10.75 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.80 | 10.80 | Sağ | 33 | altı | yuvarlak kare 1. köşe | 10.80 sn dönüş başladı (okuma 33), 64° / 297 ms |
| 10.83 | 10.84 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.88 | 10.88 | Sol | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.01 | 11.02 | Sağ | 33 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.05 | 11.06 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.50 | 11.51 | Sağ | 15 | altı | yuvarlak kare 2. köşe | 11.51 sn dönüş başladı (okuma 15), 82° / 368 ms |
| 11.53 | 11.54 | Sağ | 12 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.62 | 11.62 | Sol | 71 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.79 | 11.79 | Sağ | 67 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.81 | 11.82 | Sağ | 12 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 12.24 | 12.25 | Sağ | 30 | altı | yuvarlak kare 3. köşe | 12.25 sn dönüş başladı (okuma 30), 67° / 295 ms |
| 12.28 | 12.29 | Sağ | 40 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 12.46 | 12.46 | Sağ | 46 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.49 | 12.51 | Sağ | 29 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.94 | 12.95 | Sol | 12 | altı | yuvarlak kare kavşağı (2. geçiş) | 12.95 sn dönüş başladı (okuma 12), 0° / 8 ms |
| 12.95 | 12.95 | Sağ | 48 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.97 | 12.97 | Sol | 55 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.42 | 13.42 | Sağ | 23 | altı | sol kenar köşesi | 13.42 sn dönüş başladı (okuma 23), 95° / 446 ms, keskin köşe |
| 13.44 | 13.45 | Sağ | 25 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.80 | 13.80 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 14.16 | 14.18 | Sağ | 68 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.24 | 14.25 | Sağ | 34 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.28 | 14.41 | Sağ | 12 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.29 | 14.30 | Sol | 62 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.35 | 14.35 | Sol | 74 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.38 | 14.38 | Sol | 71 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.45 | 14.45 | Sağ | 58 | üstü veya eşit | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.63 | 14.66 | Sağ | 66 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.91 | 14.92 | Sol | 62 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.98 | 14.98 | Sol | 41 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 15.00 | 15.01 | Sol | 8 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 15.36 | 15.36 | Sol | 52 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.75 | 15.75 | Sağ | 8 | altı | zikzak 2. köşe | 15.75 sn dönüş başladı (okuma 8), 89° / 427 ms, keskin köşe |
| 15.77 | 15.77 | Sağ | 55 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.90 | 15.91 | Sol | 66 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.10 | 16.11 | Sağ | 24 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.14 | 16.14 | Sağ | 14 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.49 | 16.52 | Sol | 62 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.57 | 16.57 | Sol | 26 | altı | zikzak 3. köşe | 16.57 sn dönüş başladı (okuma 26), 87° / 402 ms, keskin köşe |
| 16.59 | 16.59 | Sol | 26 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.89 | 16.89 | Sol | 47 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.92 | 16.92 | Sol | 39 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 17.33 | 17.33 | Sol | 71 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.42 | 17.43 | Sağ | 36 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.46 | 17.47 | Sağ | 20 | altı | zikzak çıkışı | Yeni dönüş yok |
| 17.91 | 17.92 | Sağ | 26 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.95 | 17.96 | Sağ | 8 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.78 | 18.78 | Sağ | 70 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.81 | 18.82 | Sağ | 12 | altı | üst kenar sonu köşesi | 18.82 sn dönüş başladı (okuma 12), 88° / 417 ms, keskin köşe |
| 18.84 | 18.84 | Sağ | 27 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 19.19 | 19.19 | Sağ | 55 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 19.55 | 19.55 | Sol | 19 | altı | iç basamak | 19.55 sn dönüş başladı (okuma 19), 90° / 429 ms, keskin köşe |
| 19.57 | 19.57 | Sol | 36 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 19.90 | 19.90 | Sol | 42 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.93 | 19.93 | Sol | 37 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 20.36 | 20.37 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 20.39 | 20.40 | Sol | 16 | altı | çapraz başlangıcı | 20.40 sn dönüş başladı (okuma 16), 42° / 213 ms, keskin köşe |
| 20.43 | 20.44 | Sol | 29 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 20.51 | 20.53 | Sol | 24 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.57 | 20.57 | Sol | 35 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 21.14 | 21.15 | Sağ | 20 | altı | çapraz sonu | 21.15 sn dönüş başladı (okuma 20), 50° / 257 ms, keskin köşe |
| 21.18 | 21.19 | Sağ | 39 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 21.31 | 21.31 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 21.35 | 21.35 | Sağ | 34 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 21.62 | 21.64 | Sağ | 57 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.71 | 21.71 | Sağ | 24 | altı | sağ üst yuvarlak köşe | 21.71 sn dönüş başladı (okuma 24), 106° / 429 ms |
| 21.74 | 21.75 | Sağ | 8 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 21.92 | 21.96 | Sağ | 23 | altı | kesikli bölüm | Yeni dönüş yok |
| 22.12 | 22.12 | Sol | 47 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 22.14 | 22.14 | Sol | 21 | altı | kesikli bölüm | Yeni dönüş yok |
| 22.35 | 22.35 | Sol | 42 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 22.38 | 22.38 | Sol | 40 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 22.52 | 22.54 | Sağ | 66 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 23.00 | 23.01 | Sağ | 58 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 23.09 | 23.10 | Sağ | 10 | altı | kesikli bölümün alt köşesi | 23.10 sn dönüş başladı (okuma 10), 73° / 332 ms |
| 23.12 | 23.13 | Sağ | 24 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 23.35 | 23.36 | Sağ | 20 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 24.23 | 24.26 | Sol | 67 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 24.30 | 24.30 | Sol | 23 | altı | S viraj 1 | 24.30 sn dönüş başladı (okuma 23), 69° / 313 ms |
| 24.32 | 24.33 | Sol | 14 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 24.55 | 24.55 | Sol | 44 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 24.57 | 24.58 | Sol | 16 | altı | S viraj 2 | Yeni dönüş yok |
| 24.93 | 24.94 | Sol | 68 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 25.00 | 25.00 | Sol | 55 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 25.02 | 25.02 | Sol | 29 | altı | S viraj 2 | Yeni dönüş yok |
| 25.07 | 25.07 | Sağ | 64 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 25.10 | 25.14 | Sol | 65 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 25.16 | 25.19 | Sol | 62 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 25.27 | 25.29 | Sol | 13 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 25.31 | 25.32 | Sol | 18 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 25.42 | 25.47 | Sağ | 65 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 26.16 | 26.17 | Sağ | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 26.19 | 26.21 | Sağ | 43 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 26.25 | 26.31 | Sağ | 22 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.36 | 26.36 | Sağ | 71 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.38 | 26.39 | Sağ | 71 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.41 | 26.41 | Sağ | 69 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.42 | 26.43 | Sol | 70 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.43 | 26.46 | Sağ | 19 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.50 | 26.51 | Sağ | 24 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.90 | 27.96 | Sol | 10 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 27.93 sn dönüş başladı (okuma 25), 1° / 5 ms |
| 27.92 | 27.97 | Sağ | 13 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.2, 12 R90S 2.5, 13 X 3.4, 14 R90S 3.8, 15 R90S 4.6, 16 R90S 5.3, 17 X 6.1, 18 L90S 6.4, 19 R90S 7.2, 20 R90C 8.4, 21 R90C 9.0, 22 L90C 9.6, 23 X 10.4, 24 R90C 10.8, 25 R90C 11.5, 26 R90C 12.2, 27 X 13.0, 28 R90S 13.5, 29 R45S 14.2, 30 L90S 15.1, 31 R90S 15.9, 32 L90S 16.7, 33 R45S 17.5, 34 R90S 17.7, 1 R90S 18.9, 2 L90S 19.7, 3 L60S 20.4, 4 R60S 21.2, 5 R90C 21.7, 6 GAP 22.2, 7 R90C 23.1, 8 L90C 24.3, 9 L90C 25.1, 10 R90C 26.2

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu11/2026-11-27-kuzeyking-r3-cw-kosu11_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu11/2026-11-27-kuzeyking-r3-cw-kosu11_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu11/2026-11-27-kuzeyking-r3-cw-kosu11_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu11/2026-11-27-kuzeyking-r3-cw-kosu11_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu11/2026-11-27-kuzeyking-r3-cw-kosu11_olay1.png
