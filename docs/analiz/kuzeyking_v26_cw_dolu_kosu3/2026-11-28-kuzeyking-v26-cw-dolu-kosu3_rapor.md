# Kosu analizi: 2026-11-28-kuzeyking-v26-cw-dolu-kosu3

Kaynak: YOGUN bellek kaydi (2521 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 27.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 91, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: 26.72 sn.
Son durum: DUR. Donus 32 (kose 28, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 2, TERS 1), donuslerde toplam 10.9 sn. Ani teker komut degisimi 129 (4.7/sn).

## Kritik olaylar

### 1. TERS_DONUS  (15.31 - 15.78 sn)
Yer: rota 8239 mm: onceki eleman 30 L90S (163 mm geride), sonraki 31 R90S (153 mm ileride)
- robot SAG dondu (-102 derece, 467 ms); burada beklenen eleman 30 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 94/96/97/21
- olaydan once cizgi: -98 ms robotun SAGINDA 5 mm, -85 ms robotun SAGINDA 1 mm, -29 ms robotun SAGINDA 56 mm, -17 ms robotun SAGINDA 56 mm, -7 ms robotun SAGINDA 56 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -108 ms T        D/C/E/F  87  78  62  74  komut 1000/ 935  yon   -832 rota   -853 hata  +21  rota  8162 mm
     -98 ms T        D/C/E/F  74  71  63  69  komut 1000/ 996  yon   -832 rota   -853 hata  +21  rota  8168 mm
     -85 ms T        D/C/E/F  76  73  68  76  komut  995/1000  yon   -833 rota   -853 hata  +21  rota  8175 mm
     -74 ms T        D/C/E/F  96 100  94  89  komut 1000/ 990  yon   -833 rota   -853 hata  +20  rota  8184 mm
     -63 ms T        D/C/E/F 100  96  93  93  komut 1000/ 982  yon   -832 rota   -853 hata  +21  rota  8191 mm
     -51 ms T        D/C/E/F  91  93  91  83  komut  999/1000  yon   -832 rota   -853 hata  +21  rota  8198 mm
     -39 ms T        D/C/E/F  97  95  95  85  komut 1000/ 985  yon   -832 rota   -853 hata  +21  rota  8209 mm
     -29 ms T        D/C/E/F  95  95  95  73  komut 1000/ 942  yon   -832 rota   -853 hata  +21  rota  8216 mm
     -17 ms T        D/C/E/F  96  95  96  57  komut 1000/ 901  yon   -832 rota   -853 hata  +21  rota  8224 mm
      -7 ms T        D/C/E/F  97  96  97  40  komut 1000/ 862  yon   -832 rota   -853 hata  +21  rota  8231 mm
      +0 ms SAG_BAS  D/C/E/F  94  96  97  21  komut 1000/-1000  yon   -832 rota   -853 hata  +21  rota  8239 mm
     +11 ms SAG      D/C/E/F  94  97  98   7  komut 1000/-1000  yon   -832 rota   -853 hata  +21  rota  8246 mm
     +21 ms SAG      D/C/E/F  92  97  96   0  komut 1000/-1000  yon   -832 rota   -853 hata  +21  rota  8254 mm
     +31 ms SAG      D/C/E/F  93  96  96   0  komut 1000/-1000  yon   -832 rota   -853 hata  +21  rota  8260 mm
     +41 ms SAG      D/C/E/F  93  95  97   0  komut 1000/-1000  yon   -832 rota   -853 hata  +20  rota  8266 mm
     +51 ms SAG      D/C/E/F  99  99  98  25  komut 1000/   0  yon   -832 rota   -853 hata  +20  rota  8268 mm
     +62 ms SAG      D/C/E/F  98  96  96  79  komut 1000/   0  yon   -833 rota   -853 hata  +20  rota  8272 mm
     +72 ms SAG      D/C/E/F  94  96  98  88  komut 1000/   0  yon   -834 rota   -852 hata  +19  rota  8276 mm
     +82 ms SAG      D/C/E/F 100  98 100  91  komut 1000/   0  yon   -835 rota   -853 hata  +18  rota  8278 mm
     +92 ms SAG      D/C/E/F  98  96  97  92  komut 1000/   0  yon   -836 rota   -853 hata  +16  rota  8283 mm
    +103 ms SAG      D/C/E/F 100  96  99  94  komut 1000/   0  yon   -838 rota   -853 hata  +15  rota  8287 mm
    +114 ms SAG      D/C/E/F 100  96  97  90  komut 1000/   0  yon   -839 rota   -853 hata  +14  rota  8291 mm
    +126 ms SAG      D/C/E/F  98  94  94  91  komut 1000/   0  yon   -842 rota   -853 hata  +11  rota  8298 mm
    +136 ms SAG      D/C/E/F 100  95  97  90  komut 1000/   0  yon   -844 rota   -852 hata   +9  rota  8302 mm
    +146 ms SAG      D/C/E/F 100  92  94  88  komut 1000/   0  yon   -846 rota   -853 hata   +7  rota  8305 mm
    +156 ms SAG      D/C/E/F  98  90  94  92  komut 1000/   0  yon   -848 rota   -853 hata   +5  rota  8309 mm
    +166 ms SAG      D/C/E/F 100  90  91  89  komut 1000/   0  yon   -850 rota   -852 hata   +2  rota  8322 mm
    +176 ms SAG      D/C/E/F 100  89  85  85  komut 1000/   0  yon   -853 rota   -852 hata   -0  rota  8337 mm
    +187 ms SAG      D/C/E/F 100  86  82  91  komut 1000/   0  yon   -855 rota   -853 hata   -2  rota  8352 mm
    +197 ms SAG      D/C/E/F  99  89  83  91  komut 1000/   0  yon   -858 rota   -853 hata   -4  rota  8377 mm
    +207 ms SAG      D/C/E/F  98  86  81  88  komut 1000/   0  yon   -860 rota   -854 hata   -5  rota  8392 mm
    +218 ms SAG      D/C/E/F 100  67  84  95  komut 1000/   0  yon   -863 rota   -857 hata   -6  rota  8395 mm
    +230 ms SAG      D/C/E/F 100  60  84  89  komut 1000/   0  yon   -866 rota   -859 hata   -7  rota  8401 mm
    +240 ms SAG      D/C/E/F  94  66  83  96  komut 1000/   0  yon   -868 rota   -862 hata   -6  rota  8404 mm
    +251 ms SAG      D/C/E/F  96  73  88  92  komut 1000/   0  yon   -871 rota   -866 hata   -5  rota  8408 mm
    +261 ms SAG      D/C/E/F  94  78  84  92  komut 1000/   0  yon   -874 rota   -871 hata   -3  rota  8412 mm
    +271 ms SAG      D/C/E/F  86  83  85  90  komut 1000/   0  yon   -877 rota   -877 hata   +0  rota  8416 mm
    +281 ms SAG      D/C/E/F  96  84  84  89  komut 1000/   0  yon   -879 rota   -882 hata   +3  rota  8419 mm
    +291 ms SAG      D/C/E/F  93  85  85  93  komut 1000/   0  yon   -882 rota   -887 hata   +5  rota  8422 mm
    +302 ms SAG      D/C/E/F  94  84  83  88  komut 1000/   0  yon   -885 rota   -890 hata   +5  rota  8424 mm
    +312 ms SAG      D/C/E/F  94  83  84  91  komut 1000/   0  yon   -888 rota   -890 hata   +2  rota  8424 mm
    +323 ms SAG      D/C/E/F  96  85  84  90  komut 1000/   0  yon   -891 rota   -890 hata   -1  rota  8424 mm
    +333 ms SAG      D/C/E/F  95  86  84  92  komut 1000/   0  yon   -894 rota   -890 hata   -4  rota  8424 mm
    +343 ms SAG      D/C/E/F  94  88  85  90  komut 1000/   0  yon   -897 rota   -894 hata   -3  rota  8426 mm
    +366 ms SAG      D/C/E/F  93  90  87  92  komut 1000/   0  yon   -899 rota   -901 hata   +1  rota  8430 mm
    +377 ms SAG      D/C/E/F  94  94  88  88  komut 1000/   0  yon   -907 rota   -905 hata   -2  rota  8432 mm
    +387 ms SAG      D/C/E/F  94  95  90  71  komut 1000/   0  yon   -910 rota   -910 hata   -0  rota  8435 mm
    +397 ms SAG      D/C/E/F  95  94  90  26  komut 1000/   0  yon   -913 rota   -916 hata   +3  rota  8439 mm
    +407 ms SAG      D/C/E/F  97  95  92   0  komut 1000/   0  yon   -916 rota   -919 hata   +3  rota  8440 mm
    +418 ms SAG      D/C/E/F  96  97  93  15  komut 1000/   0  yon   -919 rota   -919 hata   -1  rota  8440 mm
    +428 ms SAG      D/C/E/F  96  97  93  64  komut 1000/   0  yon   -922 rota   -921 hata   -1  rota  8442 mm
    +439 ms SAG      D/C/E/F  95  99  94  90  komut 1000/   0  yon   -925 rota   -928 hata   +2  rota  8447 mm
    +450 ms SAG      D/C/E/F  97  98  90  91  komut 1000/   0  yon   -929 rota   -932 hata   +3  rota  8451 mm
    +455 ms SAG      D/C/E/F  99  95  48  90  komut 1000/   0  yon   -930 rota   -933 hata   +3  rota  8453 mm
    +467 ms SAG_BIT  D/C/E/F  95  94   4  90  komut    0/1000  yon   -934 rota   -937 hata   +3  rota  8457 mm
    +477 ms T        D/C/E/F  96  95   6  91  komut    0/1000  yon   -937 rota   -939 hata   +3  rota  8460 mm
    +487 ms T        D/C/E/F  93  93  48  88  komut    0/1000  yon   -939 rota   -941 hata   +1  rota  8464 mm
    +498 ms T        D/C/E/F  94  92  87  88  komut    0/1000  yon   -942 rota   -942 hata   +0  rota  8468 mm
    +508 ms T        D/C/E/F  91  70  94  88  komut    0/1000  yon   -944 rota   -943 hata   -1  rota  8472 mm
```

## Kavsaklar
- eleman 13 X, 3.2 sn: K algisi yok, donus -, yon degisimi +6 -> duz gecti
- eleman 17 X, 5.7 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 23 X, 10.2 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 27 X, 12.7 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  791 |  4.4 /  1.4 |  5.1 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  698 | 15.6 /  3.9 |  3.9 | 0 |  80% | 1
13 X     -> 14 R90S  |  288 |  828 |  2.8 /  0.8 |  0.0 | 1 |  94% | 1
16 R90S  -> 17 X     |  292 |  662 | 16.4 /  5.4 |  6.3 | 3 |  87% | 1
18 L90S  -> 19 R90S  |  340 |  724 | 10.4 /  3.3 |  5.1 | 2 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  555 | 38.4 / 13.2 |  5.9 | 2 |  62% | 1
22 L90C  -> 23 X     |  452 |  707 | 12.6 /  4.2 |  6.2 | 1 |  95% | 0
23 X     -> 24 R90C  |  280 |  741 |  1.2 /  0.4 |  0.0 | 0 |  77% | 1
27 X     -> 28 R90S  |  344 |  790 |  1.6 /  0.6 |  0.0 | 0 |  89% | 1
29 R45S  -> 30 L90S  |  324 |  758 |  5.8 /  1.5 |  5.0 | 2 |  96% | 1
30 L90S  -> 31 R90S  |  316 |  562 | 19.2 /  5.3 |  5.8 | 0 |  43% | 1
31 R90S  -> 32 L90S  |  316 |  716 |  3.7 /  1.4 |  5.3 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  707 |  8.0 /  2.5 |  0.0 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  764 |  4.6 /  0.8 |  2.0 | 1 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  686 |  5.1 /  1.6 | 10.4 | 0 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  709 |  5.3 /  1.6 |  8.1 | 0 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  763 |  3.4 /  1.1 |  3.3 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  738 |  2.4 /  0.8 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  784 |  7.9 /  1.8 |  1.2 | 2 |  94% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.11 | SAG |  -73 |  317 | 11 R90C (-17) | kose | 99/83/84/11
  2.29 | SAG |  -95 |  436 | 12 R90S (-52) | kose | 96/81/0/1
  3.08 | SOL |   +1 |   50 | 13 X (-150) | kavsakta | 24/84/53/91
  3.58 | SAG |  -94 |  424 | 14 R90S (-68) | kose | 70/5/86/31
  4.27 | SAG |  -98 |  429 | 15 R90S (-57) | kose | 93/88/62/0
  4.98 | SAG |  -82 |  371 | 16 R90S (-41) | kose | 100/14/20/4
  5.58 | SOL |   +1 |   21 | 16 R90S (+194) | ters_kipirti | 3/16/88/91
  6.01 | SOL |  +90 |  389 | 18 L90S (-48) | kose | 0/50/84/88
  6.82 | SAG |  -97 |  447 | 19 R90S (-60) | kose | 92/66/71/10
  7.48 | SOL |  +28 |  202 | 19 R90S (+197) | ters_kipirti | 28/85/85/90
  8.03 | SAG |  -68 |  299 | 20 R90C (-42) | kose | 94/92/47/22
  8.59 | SAG |  -80 |  348 | 21 R90C (-48) | kose | 96/95/95/23
  9.24 | SOL |  +69 |  317 | 22 L90C (-10) | kose | 23/51/88/88
 10.45 | SAG |  -70 |  311 | 24 R90C (-95) | kose | 96/97/93/2
 11.15 | SAG |  -86 |  392 | 25 R90C (-37) | kose | 90/80/88/21
 11.90 | SAG |  -66 |  286 | 26 R90C (-16) | kose | 98/100/87/23
 13.04 | SAG |  -97 |  455 | 28 R90S (-116) | kose | 96/88/53/24
 13.87 | SAG |  -52 |  292 | 29 R45S (+0) | kose | 91/93/92/15
 14.57 | SOL | +110 |  486 | 30 L90S (-62) | kose | 30/80/78/87
 15.31 | SAG | -102 |  467 | 30 L90S (+235) | TERS | 94/96/97/21
 16.22 | SOL |  +94 |  431 | 32 L90S (-46) | kose | 31/84/84/86
 17.10 | SAG | -141 |  585 | 33 R45S (-52) | kose | 93/88/81/4
 18.49 | SAG |  -91 |  413 | 1 R90S (-55) | kose | 94/80/37/14
 19.20 | SOL |  +90 |  413 | 2 L90S (-48) | kose | 32/90/78/91
 19.99 | SOL |  +50 |  241 | 3 L60S (-18) | kose | 31/43/85/86
 20.73 | SAG |  -51 |  253 | 4 R60S (-30) | kose | 97/90/71/22
 21.28 | SAG | -109 |  451 | 5 R90C (-29) | kose | 91/80/74/24
 22.39 | SAG |  -26 |  211 | 7 R90C (-136) | kose | 96/91/87/29
 22.78 | SAG |  -58 |  272 | 7 R90C (+48) | kose | 95/83/75/25
 23.92 | SOL |  +70 |  298 | 8 L90C (-7) | kose | 1/34/94/90
 24.57 | SOL |  +72 |  295 | 9 L90C (-11) | kose | 6/45/94/91
 25.75 | SAG |  -69 |  339 | 10 R90C (-6) | kose | 91/73/70/24

## Numaralı dış sensör dönüşleri
İlk tur: 32 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.11 | Sağ | 11 | 84 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.29 | Sağ | 1 | 0 | Keskin | sağ kare girişi |
| 3 | 3.08 | Sol | 24 | 84 | Yay | sağ kare kavşağı (1. geçiş) |
| 4 | 3.58 | Sağ | 31 | 86 | Yay | sağ kare 1. köşe |
| 5 | 4.27 | Sağ | 0 | 62 | Yay | sağ kare 2. köşe |
| 6 | 4.98 | Sağ | 4 | 20 | Keskin | sağ kare 3. köşe |
| 7 | 5.58 | Sol | 3 | 16 | Keskin | sağ kare 3. köşe |
| 8 | 6.01 | Sol | 0 | 50 | Yay | kare çıkışı |
| 9 | 6.82 | Sağ | 10 | 71 | Yay | alt basamak |
| 10 | 7.48 | Sol | 28 | 85 | Yay | alt basamak |
| 11 | 8.03 | Sağ | 22 | 47 | Keskin | sol alt yuvarlak köşe |
| 12 | 8.59 | Sağ | 23 | 95 | Yay | sol alt yuvarlak köşe 2 |
| 13 | 9.24 | Sol | 23 | 51 | Yay | yuvarlak kare girişi |
| 14 | 10.45 | Sağ | 2 | 93 | Yay | yuvarlak kare 1. köşe |
| 15 | 11.15 | Sağ | 21 | 88 | Yay | yuvarlak kare 2. köşe |
| 16 | 11.90 | Sağ | 23 | 87 | Yay | yuvarlak kare 3. köşe |
| 17 | 13.04 | Sağ | 24 | 53 | Yay | sol kenar köşesi |
| 18 | 13.87 | Sağ | 15 | 92 | Yay | zikzak girişi |
| 19 | 14.57 | Sol | 30 | 80 | Yay | zikzak 1. köşe |
| 20 | 15.31 | Sağ | 21 | 97 | Yay | zikzak 1. köşe |
| 21 | 16.22 | Sol | 31 | 84 | Yay | zikzak 3. köşe |
| 22 | 17.10 | Sağ | 4 | 81 | Yay | zikzak çıkışı |
| 23 | 18.49 | Sağ | 14 | 37 | Keskin | üst kenar sonu köşesi |
| 24 | 19.20 | Sol | 32 | 90 | Yay | iç basamak |
| 25 | 19.99 | Sol | 31 | 43 | Keskin | çapraz başlangıcı |
| 26 | 20.73 | Sağ | 22 | 71 | Yay | çapraz sonu |
| 27 | 21.28 | Sağ | 24 | 74 | Yay | sağ üst yuvarlak köşe |
| 28 | 22.39 | Sağ | 29 | 87 | Yay | kesikli bölümün alt köşesi |
| 29 | 22.78 | Sağ | 25 | 75 | Yay | kesikli bölümün alt köşesi |
| 30 | 23.92 | Sol | 1 | 34 | Keskin | S viraj 1 |
| 31 | 24.57 | Sol | 6 | 45 | Keskin | S viraj 2 |
| 32 | 25.75 | Sağ | 24 | 70 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sol | 54 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sağ | 53 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 1.05 | 1.07 | Sağ | 53 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.10 | 1.11 | Sağ | 11 | altı | sağ alt yuvarlak köşe | 1.11 sn dönüş başladı (okuma 11), 73° / 317 ms |
| 1.13 | 1.14 | Sağ | 28 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.35 | 1.35 | Sağ | 15 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.37 | 1.38 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.22 | 2.23 | Sağ | 70 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.27 | 2.27 | Sağ | 48 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.30 | 2.31 | Sağ | 14 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.65 | 2.65 | Sağ | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.67 | 2.68 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.05 | 3.10 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) | 3.08 sn dönüş başladı (okuma 24), 1° / 50 ms |
| 3.13 | 3.13 | Sağ | 40 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.16 | 3.16 | Sağ | 35 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.18 | 3.20 | Sol | 27 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.56 | 3.60 | Sol | 69 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.58 | 3.58 | Sağ | 31 | altı | sağ kare 1. köşe | 3.58 sn dönüş başladı (okuma 31), 94° / 424 ms, keskin köşe |
| 3.60 | 3.60 | Sağ | 35 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.93 | 3.95 | Sağ | 14 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.28 | 4.28 | Sağ | 24 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.63 | 4.66 | Sağ | 16 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.84 | 4.84 | Sağ | 73 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.84 | 4.84 | Sol | 74 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.97 | 4.97 | Sağ | 56 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.99 | 4.99 | Sağ | 16 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 5.28 | 5.28 | Sağ | 34 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.30 | 5.31 | Sağ | 21 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.49 | 5.51 | Sol | 69 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.58 | 5.58 | Sol | 50 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.60 | 5.60 | Sağ | 22 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.60 | 5.60 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.62 | 5.62 | Sağ | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.00 | 6.00 | Sol | 48 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.02 | 6.03 | Sol | 10 | altı | kare çıkışı | Yeni dönüş yok |
| 6.33 | 6.33 | Sol | 22 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.36 | 6.36 | Sol | 27 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.81 | 6.82 | Sağ | 10 | altı | alt basamak | 6.82 sn dönüş başladı (okuma 10), 97° / 447 ms, keskin köşe |
| 6.84 | 6.84 | Sağ | 46 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 7.18 | 7.20 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.45 | 7.49 | Sol | 13 | altı | alt basamak | 7.48 sn dönüş başladı (okuma 28), 28° / 202 ms, keskin köşe |
| 7.58 | 7.60 | Sol | 14 | altı | alt basamak sonrası | Yeni dönüş yok |
| 8.03 | 8.03 | Sağ | 22 | altı | sol alt yuvarlak köşe | 8.03 sn dönüş başladı (okuma 22), 68° / 299 ms |
| 8.06 | 8.07 | Sağ | 32 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.25 | 8.26 | Sağ | 29 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.29 | 8.29 | Sağ | 18 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.58 | 8.59 | Sağ | 23 | altı | sol alt yuvarlak köşe 2 | 8.59 sn dönüş başladı (okuma 23), 80° / 348 ms |
| 8.62 | 8.63 | Sağ | 33 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.86 | 8.87 | Sağ | 17 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.90 | 8.90 | Sağ | 39 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.08 | 9.08 | Sağ | 72 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.19 | 9.21 | Sol | 70 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.24 | 9.24 | Sol | 23 | altı | yuvarlak kare girişi | 9.24 sn dönüş başladı (okuma 23), 69° / 317 ms |
| 9.26 | 9.27 | Sol | 16 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.48 | 9.49 | Sol | 31 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.52 | 9.52 | Sol | 43 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.90 | 9.90 | Sol | 37 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.90 | 9.91 | Sağ | 8 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.92 | 9.93 | Sol | 10 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.93 | 9.93 | Sağ | 62 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.38 | 10.40 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.44 | 10.44 | Sağ | 40 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.47 | 10.47 | Sağ | 51 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.53 | 10.53 | Sol | 72 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.58 | 10.60 | Sağ | 70 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.67 | 10.68 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.71 | 10.72 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.14 | 11.15 | Sağ | 21 | altı | yuvarlak kare 2. köşe | 11.15 sn dönüş başladı (okuma 21), 86° / 392 ms |
| 11.17 | 11.18 | Sağ | 16 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.47 | 11.47 | Sağ | 48 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.50 | 11.50 | Sağ | 49 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.90 | 11.90 | Sağ | 23 | altı | yuvarlak kare 3. köşe | 11.90 sn dönüş başladı (okuma 23), 66° / 286 ms |
| 11.92 | 11.93 | Sağ | 14 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 12.11 | 12.12 | Sağ | 25 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.14 | 12.17 | Sağ | 28 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.33 | 12.33 | Sağ | 69 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.60 | 12.60 | Sol | 57 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.60 | 12.60 | Sağ | 21 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.61 | 12.62 | Sol | 10 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.62 | 12.62 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.04 | 13.04 | Sağ | 24 | altı | sol kenar köşesi | 13.04 sn dönüş başladı (okuma 24), 97° / 455 ms, keskin köşe |
| 13.06 | 13.06 | Sağ | 38 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.42 | 13.42 | Sağ | 31 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.46 | 13.46 | Sağ | 54 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.79 | 13.81 | Sağ | 67 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.86 | 13.99 | Sağ | 15 | altı | zikzak girişi | 13.87 sn dönüş başladı (okuma 15), 52° / 292 ms, keskin köşe |
| 13.90 | 13.96 | Sol | 66 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.98 | 13.98 | Sol | 72 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.05 | 14.06 | Sağ | 28 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.09 | 14.10 | Sağ | 20 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.18 | 14.19 | Sağ | 68 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.26 | 14.28 | Sağ | 64 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.50 | 14.52 | Sol | 62 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.57 | 14.57 | Sol | 30 | altı | zikzak 1. köşe | 14.57 sn dönüş başladı (okuma 30), 110° / 486 ms, keskin köşe |
| 14.60 | 14.60 | Sol | 32 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.99 | 15.00 | Sol | 12 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.02 | 15.02 | Sol | 41 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.20 | 15.21 | Sağ | 69 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.21 | 15.21 | Sol | 74 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.28 | 15.31 | Sağ | 21 | altı | zikzak 1. köşe | 15.31 sn dönüş başladı (okuma 21), 102° / 467 ms, keskin köşe |
| 15.36 | 15.36 | Sağ | 25 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 15.70 | 15.71 | Sağ | 26 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.73 | 15.74 | Sağ | 15 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.15 | 16.17 | Sol | 64 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.22 | 16.22 | Sol | 31 | altı | zikzak 3. köşe | 16.22 sn dönüş başladı (okuma 31), 94° / 431 ms, keskin köşe |
| 16.24 | 16.24 | Sol | 35 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.58 | 16.59 | Sol | 10 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.61 | 16.61 | Sol | 39 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 17.00 | 17.00 | Sol | 72 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.04 | 17.04 | Sağ | 74 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.09 | 17.09 | Sağ | 38 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.12 | 17.14 | Sağ | 35 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.62 | 17.62 | Sağ | 33 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.65 | 17.65 | Sağ | 51 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.45 | 18.49 | Sağ | 14 | altı | üst kenar sonu köşesi | 18.49 sn dönüş başladı (okuma 14), 91° / 413 ms, keskin köşe |
| 18.51 | 18.51 | Sağ | 34 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.84 | 18.84 | Sağ | 18 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.86 | 18.86 | Sağ | 28 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 19.20 | 19.20 | Sol | 32 | altı | iç basamak | 19.20 sn dönüş başladı (okuma 32), 90° / 413 ms, keskin köşe |
| 19.22 | 19.22 | Sol | 29 | altı | iç basamak | Yeni dönüş yok |
| 19.53 | 19.54 | Sol | 15 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.56 | 19.56 | Sol | 19 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.96 | 19.98 | Sağ | 65 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.99 | 19.99 | Sol | 31 | altı | çapraz başlangıcı | 19.99 sn dönüş başladı (okuma 31), 50° / 241 ms, keskin köşe |
| 20.02 | 20.02 | Sol | 34 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 20.12 | 20.14 | Sol | 8 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.18 | 20.18 | Sol | 28 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.72 | 20.73 | Sağ | 22 | altı | çapraz sonu | 20.73 sn dönüş başladı (okuma 22), 51° / 253 ms, keskin köşe |
| 20.75 | 20.76 | Sağ | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 20.89 | 20.90 | Sağ | 34 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 21.20 | 21.22 | Sağ | 59 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.28 | 21.28 | Sağ | 24 | altı | sağ üst yuvarlak köşe | 21.28 sn dönüş başladı (okuma 24), 109° / 451 ms |
| 21.30 | 21.31 | Sağ | 9 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.53 | 21.54 | Sağ | 66 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.72 | 21.72 | Sol | 58 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.73 | 21.73 | Sol | 14 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.94 | 21.94 | Sol | 52 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.97 | 21.97 | Sol | 48 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 22.37 | 22.40 | Sağ | 15 | altı | kesikli bölümün alt köşesi | 22.39 sn dönüş başladı (okuma 29), 26° / 211 ms |
| 22.51 | 22.52 | Sağ | 40 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 22.60 | 22.69 | Sağ | 67 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.72 | 22.72 | Sağ | 70 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.73 | 22.73 | Sol | 74 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.78 | 22.78 | Sağ | 25 | altı | kesikli bölümün alt köşesi | 22.78 sn dönüş başladı (okuma 25), 58° / 272 ms |
| 22.81 | 22.82 | Sağ | 37 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.97 | 22.97 | Sağ | 26 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 23.00 | 23.01 | Sağ | 21 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 23.85 | 23.87 | Sol | 64 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.92 | 23.92 | Sol | 45 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.94 | 23.94 | Sol | 52 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 24.15 | 24.16 | Sol | 11 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 24.18 | 24.19 | Sol | 19 | altı | S viraj 2 | Yeni dönüş yok |
| 24.51 | 24.51 | Sol | 70 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 24.57 | 24.57 | Sol | 50 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 24.59 | 24.59 | Sol | 33 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 24.65 | 24.65 | Sağ | 63 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.80 | 24.80 | Sol | 41 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.83 | 24.83 | Sol | 21 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 25.60 | 25.60 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.63 | 25.63 | Sağ | 74 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.70 | 25.70 | Sağ | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.72 | 25.75 | Sağ | 24 | altı | S viraj sonu | 25.75 sn dönüş başladı (okuma 24), 69° / 339 ms |
| 25.77 | 25.84 | Sağ | 10 | altı | S viraj sonu | Yeni dönüş yok |
| 25.87 | 25.90 | Sağ | 71 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.94 | 25.94 | Sağ | 74 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.95 | 25.97 | Sol | 73 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.96 | 26.01 | Sağ | 31 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.04 | 26.05 | Sağ | 17 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.24 | 26.24 | Sağ | 74 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.48 | 27.51 | Sağ | 8 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Kavşak |
| 27.49 | 27.51 | Sol | 15 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.4, 13 X 3.3, 14 R90S 3.7, 15 R90S 4.4, 16 R90S 5.0, 17 X 5.8, 18 L90S 6.1, 19 R90S 6.9, 20 R90C 8.1, 21 R90C 8.7, 22 L90C 9.2, 23 X 10.3, 24 R90C 10.5, 25 R90C 11.2, 26 R90C 11.9, 27 X 12.8, 28 R90S 13.2, 29 R45S 13.8, 30 L90S 14.7, 31 R90S 15.5, 32 L90S 16.3, 33 R45S 17.2, 34 R90S 17.4, 1 R90S 18.6, 2 L90S 19.3, 3 L60S 20.0, 4 R60S 20.8, 5 R90C 21.3, 6 GAP 21.8, 7 R90C 22.6, 8 L90C 23.9, 9 L90C 24.6, 10 R90C 25.8

Gorseller:
- docs/analiz/kuzeyking_v26_cw_dolu_kosu3/2026-11-28-kuzeyking-v26-cw-dolu-kosu3_kart.png
- docs/analiz/kuzeyking_v26_cw_dolu_kosu3/2026-11-28-kuzeyking-v26-cw-dolu-kosu3_donusler.png
- docs/analiz/kuzeyking_v26_cw_dolu_kosu3/2026-11-28-kuzeyking-v26-cw-dolu-kosu3_genel.png
- docs/analiz/kuzeyking_v26_cw_dolu_kosu3/2026-11-28-kuzeyking-v26-cw-dolu-kosu3_yon.png
- docs/analiz/kuzeyking_v26_cw_dolu_kosu3/2026-11-28-kuzeyking-v26-cw-dolu-kosu3_olay1.png
