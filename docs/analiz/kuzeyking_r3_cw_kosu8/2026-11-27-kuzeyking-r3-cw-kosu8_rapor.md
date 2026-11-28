# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu8

Kaynak: YOGUN bellek kaydi (2165 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 23.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12402 / 14096 mm ilerledi).
Son durum: T. Donus 30 (kose 27, duzlukte duzeltme 1, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.3 sn. Ani teker komut degisimi 114 (4.8/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (0.01 - 0.49 sn)
Yer: rota 56 mm: onceki eleman 10 R90C (616 mm geride), sonraki 11 R90C (456 mm ileride)
- 300 mm robot yolunda rota 8 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
```
      +0 ms T        D/C/E/F  92  87  84  91  komut  839/ 840  yon     -0 rota     -0 hata   +0  rota    56 mm
     +14 ms T        D/C/E/F  87  81  81  89  komut  889/ 890  yon     -0 rota     -0 hata   +0  rota    56 mm
     +25 ms T        D/C/E/F  87  80  80  86  komut  955/ 924  yon     -0 rota     -0 hata   +0  rota    56 mm
     +36 ms T        D/C/E/F  87  80  80  86  komut 1000/ 924  yon     -0 rota     -0 hata   +0  rota    56 mm
     +46 ms T        D/C/E/F  89  80  69  84  komut 1000/ 906  yon     +0 rota     -0 hata   +0  rota    56 mm
     +58 ms T        D/C/E/F  72  69  52  70  komut 1000/ 915  yon     +0 rota     -0 hata   +0  rota    56 mm
     +69 ms T        D/C/E/F  51  38  38  53  komut  956/1000  yon     +0 rota     -0 hata   +0  rota    56 mm
     +81 ms T        D/C/E/F  35  30  31  43  komut  939/1000  yon     +0 rota     -0 hata   +0  rota    56 mm
     +94 ms SOL_BAS  D/C/E/F  32  27  28  35  komut -1000/1000  yon     -0 rota     -0 hata   +0  rota    56 mm
     +99 ms SOL_BIT  D/C/E/F  32  25  26  35  komut  960/ 960  yon     -0 rota     -0 hata   -0  rota    56 mm
    +111 ms T        D/C/E/F  34  26  25  32  komut 1000/ 956  yon     -0 rota     -0 hata   +0  rota    56 mm
    +123 ms T        D/C/E/F  37  29  26  38  komut 1000/ 939  yon     -0 rota     -0 hata   +0  rota    56 mm
    +133 ms T        D/C/E/F  44  35  33  45  komut 1000/ 950  yon     +0 rota     -0 hata   +0  rota    56 mm
    +145 ms T        D/C/E/F  56  46  45  56  komut  987/ 972  yon     +0 rota     -0 hata   +1  rota    56 mm
    +157 ms T        D/C/E/F  75  87  65  76  komut 1000/ 842  yon     +0 rota     -0 hata   +1  rota    56 mm
    +168 ms T        D/C/E/F 100  89  79 100  komut  997/ 962  yon     +0 rota     -0 hata   +1  rota    56 mm
    +178 ms T        D/C/E/F  84  79  69  93  komut 1000/ 938  yon     +0 rota     -0 hata   +1  rota    56 mm
    +191 ms T        D/C/E/F  90  81  66  88  komut 1000/ 901  yon     +0 rota     -0 hata   +1  rota    56 mm
    +203 ms T        D/C/E/F  94  82  67  90  komut 1000/ 926  yon     +0 rota     -0 hata   +1  rota    56 mm
    +215 ms T        D/C/E/F  89  81  66  89  komut 1000/ 934  yon     +0 rota     -0 hata   +0  rota    56 mm
    +225 ms T        D/C/E/F  89  81  68  91  komut 1000/ 943  yon     +0 rota     -0 hata   +0  rota    56 mm
    +236 ms T        D/C/E/F  91  83  70  90  komut 1000/ 951  yon     -0 rota     -0 hata   +0  rota    56 mm
    +248 ms T        D/C/E/F  91  83  72  89  komut 1000/ 953  yon     -0 rota     -0 hata   +0  rota    56 mm
    +259 ms T        D/C/E/F  92  82  76  89  komut  980/ 979  yon     -0 rota     -0 hata   -0  rota    56 mm
    +270 ms T        D/C/E/F  93  82  77  89  komut  940/1000  yon     -0 rota     -0 hata   -0  rota    56 mm
    +280 ms T        D/C/E/F  92  83  80  90  komut  965/ 994  yon     -1 rota     -0 hata   -0  rota    56 mm
    +290 ms T        D/C/E/F  94  83  82  90  komut  968/ 991  yon     -1 rota     -0 hata   -1  rota    56 mm
    +300 ms T        D/C/E/F  94  84  83  89  komut  986/ 973  yon     -1 rota     -0 hata   -1  rota    56 mm
    +313 ms T        D/C/E/F  93  84  83  87  komut  986/ 973  yon     -1 rota     -0 hata   -1  rota    56 mm
    +323 ms T        D/C/E/F  90  86  85  89  komut  981/ 978  yon     -1 rota     -0 hata   -1  rota    56 mm
    +335 ms T        D/C/E/F  92  85  84  89  komut  981/ 978  yon     -1 rota     -0 hata   -1  rota    56 mm
    +346 ms T        D/C/E/F  90  86  89  91  komut  981/ 978  yon     -1 rota     -0 hata   -1  rota    56 mm
    +358 ms T        D/C/E/F  91  86  87  90  komut  975/ 984  yon     -1 rota     -0 hata   -1  rota    56 mm
    +370 ms T        D/C/E/F  89  86  89  86  komut  982/ 977  yon     -1 rota     -0 hata   -1  rota    56 mm
    +382 ms T        D/C/E/F  90  85  90  90  komut  984/ 975  yon     -1 rota     -0 hata   -1  rota    56 mm
    +393 ms T        D/C/E/F  89  83  90  90  komut  936/1000  yon     -1 rota     -0 hata   -1  rota    56 mm
    +405 ms T        D/C/E/F  93  82  90  90  komut  944/1000  yon     -1 rota     -0 hata   -0  rota    56 mm
    +415 ms T        D/C/E/F  88  81  89  88  komut  956/1000  yon     -1 rota     -0 hata   -0  rota    56 mm
    +427 ms T        D/C/E/F  89  82  91  89  komut  957/1000  yon     -0 rota     -0 hata   -0  rota    56 mm
    +438 ms T        D/C/E/F  89  83  88  87  komut 1000/ 944  yon     -0 rota     -0 hata   -0  rota    56 mm
    +449 ms T        D/C/E/F  88  85  89  90  komut  995/ 964  yon     -0 rota     -0 hata   -0  rota    56 mm
    +460 ms T        D/C/E/F  88  88  86  89  komut  987/ 972  yon     -0 rota     -0 hata   -0  rota    56 mm
    +472 ms T        D/C/E/F  89  86  84  90  komut  988/ 971  yon     -0 rota     -0 hata   -0  rota    61 mm
    +483 ms T        D/C/E/F  91  84  85  87  komut  991/ 968  yon     -0 rota     -0 hata   -0  rota    71 mm
    +494 ms T        D/C/E/F  91  86  82  88  komut  995/ 964  yon     +0 rota     +0 hata   -0  rota    81 mm
    +504 ms T        D/C/E/F  89  86  80  87  komut 1000/ 922  yon     +0 rota     +0 hata   +0  rota    87 mm
    +517 ms T        D/C/E/F  91  87  79  88  komut 1000/ 922  yon     +0 rota     +0 hata   +0  rota    97 mm
    +528 ms T        D/C/E/F  91  86  72  90  komut 1000/ 916  yon     +0 rota     +0 hata   +0  rota   105 mm
```

## Kavsaklar
- eleman 13 X, 3.2 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 5.8 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 9.9 sn: K algisi yok, donus -, yon degisimi -5 -> duz gecti
- eleman 27 X, 12.4 sn: K algisi VAR, donus -, yon degisimi -1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  742 |  5.7 /  1.3 |  2.6 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  724 |  4.6 /  1.1 |  0.0 | 2 |  94% | 1
13 X     -> 14 R90S  |  288 |  782 |  1.4 /  0.5 |  0.0 | 1 | 100% | 0
16 R90S  -> 17 X     |  292 |  724 |  2.1 /  0.8 |  0.0 | 2 |  91% | 1
18 L90S  -> 19 R90S  |  340 |  712 |  3.0 /  0.8 |  0.0 | 2 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  720 |  3.5 /  1.1 |  0.0 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  707 |  3.9 /  1.3 | 10.1 | 3 |  79% | 1
23 X     -> 24 R90C  |  280 |  732 |  4.4 /  1.5 |  6.7 | 1 | 100% | 0
27 X     -> 28 R90S  |  344 |  753 |  1.3 /  0.3 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  732 |  4.6 /  1.6 |  5.2 | 3 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  614 |  5.4 /  1.4 | 18.0 | 2 |  63% | 1
31 R90S  -> 32 L90S  |  316 |  653 | 15.9 /  5.0 |  6.8 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  703 |  4.7 /  1.8 |  5.1 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  751 |  5.0 /  1.4 |  2.2 | 4 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  568 | 14.1 /  3.6 |  6.3 | 0 |  58% | 1
 3 L60S  ->  4 R60S  |  396 |  707 |  7.9 /  3.0 |  4.5 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  716 | 11.2 /  3.2 |  3.4 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.10 | SOL |   +0 |    5 | - | duzeltme | 32/27/28/35
  1.14 | SAG |  -62 |  278 | 11 R90C (+8) | kose | 91/82/86/18
  2.32 | SAG |  -86 |  392 | 12 R90S (-47) | kose | 91/86/37/0
  3.14 | SAG |   -0 |    5 | 13 X (-125) | kavsakta | 35/64/80/17
  3.61 | SAG |  -95 |  437 | 14 R90S (-57) | kose | 91/81/60/0
  4.34 | SAG |  -87 |  395 | 15 R90S (-53) | kose | 87/85/68/27
  5.03 | SAG |  -87 |  373 | 16 R90S (-64) | kose | 90/78/38/3
  5.70 | SOL |   -0 |    4 | 17 X (-134) | kavsakta | 6/81/73/56
  6.09 | SOL |  +87 |  390 | 18 L90S (-29) | kose | 5/73/78/89
  6.89 | SAG |  -87 |  384 | 19 R90S (-46) | kose | 89/85/27/1
  7.93 | SAG |  -68 |  313 | 20 R90C (-11) | kose | 91/84/62/19
  8.51 | SAG |  -79 |  344 | 21 R90C (-38) | kose | 88/77/83/12
  9.16 | SOL |  +62 |  279 | 22 L90C (-4) | kose | 5/46/89/88
  9.80 | SOL |   +0 |   10 | 22 L90C (+237) | kose | 24/72/93/86
 10.37 | SAG |  -64 |  286 | 24 R90C (-10) | kose | 89/85/78/22
 11.06 | SAG |  -79 |  359 | 25 R90C (-14) | kose | 90/81/82/7
 11.75 | SAG |  -72 |  321 | 26 R90C (-12) | kose | 89/90/58/23
 12.91 | SAG |  -98 |  445 | 28 R90S (-45) | kose | 91/82/71/27
 13.73 | SAG |  -44 |  224 | 29 R45S (-22) | kose | 90/90/87/10
 14.43 | SOL |  +96 |  414 | 30 L90S (-57) | kose | 4/78/65/90
 15.15 | SAG |  -96 |  439 | 31 R90S (-136) | kose | 94/78/40/0
 15.99 | SOL |  +80 |  369 | 32 L90S (-42) | kose | 8/69/44/85
 16.81 | SAG | -132 |  527 | 33 R45S (-47) | kose | 89/80/54/19
 18.14 | SAG |  -99 |  452 | 1 R90S (-59) | kose | 88/85/26/0
 18.86 | SOL |  +99 |  432 | 2 L90S (-146) | kose | 0/81/88/90
 19.72 | SOL |  +44 |  227 | 3 L60S (-9) | kose | 26/8/90/86
 20.50 | SAG |  -52 |  249 | 4 R60S (-23) | kose | 86/87/67/4
 21.03 | SAG | -108 |  423 | 5 R90C (-48) | kose | 94/93/89/16
 22.24 | SAG |  -61 |  308 | 7 R90C (-61) | kose | 96/81/89/33
 22.79 | SAG |  -31 |  198 | 7 R90C (+140) | kose | 95/83/86/29

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 30 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.10 | Sol | 32 | 27 | Keskin | S viraj sonu ile sağ alt yuvarlak köşe arası |
| 2 | 1.14 | Sağ | 18 | 86 | Yay | sağ alt yuvarlak köşe |
| 3 | 2.32 | Sağ | 0 | 37 | Keskin | sağ kare girişi |
| 4 | 3.14 | Sağ | 17 | 80 | Yay | sağ kare kavşağı (1. geçiş) |
| 5 | 3.61 | Sağ | 0 | 60 | Yay | sağ kare 1. köşe |
| 6 | 4.34 | Sağ | 27 | 68 | Yay | sağ kare 2. köşe |
| 7 | 5.03 | Sağ | 3 | 38 | Keskin | sağ kare 3. köşe |
| 8 | 5.70 | Sol | 6 | 81 | Yay | sağ kare kavşağı (2. geçiş) |
| 9 | 6.09 | Sol | 5 | 73 | Yay | kare çıkışı |
| 10 | 6.89 | Sağ | 1 | 27 | Keskin | alt basamak |
| 11 | 7.93 | Sağ | 19 | 62 | Yay | sol alt yuvarlak köşe |
| 12 | 8.51 | Sağ | 12 | 83 | Yay | sol alt yuvarlak köşe 2 |
| 13 | 9.16 | Sol | 5 | 46 | Keskin | yuvarlak kare girişi |
| 14 | 9.80 | Sol | 24 | 72 | Yay | yuvarlak kare girişi |
| 15 | 10.37 | Sağ | 22 | 78 | Yay | yuvarlak kare 1. köşe |
| 16 | 11.06 | Sağ | 7 | 82 | Yay | yuvarlak kare 2. köşe |
| 17 | 11.75 | Sağ | 23 | 58 | Yay | yuvarlak kare 3. köşe |
| 18 | 12.91 | Sağ | 27 | 71 | Yay | sol kenar köşesi |
| 19 | 13.73 | Sağ | 10 | 87 | Yay | zikzak girişi |
| 20 | 14.43 | Sol | 4 | 78 | Yay | zikzak 1. köşe |
| 21 | 15.15 | Sağ | 0 | 40 | Keskin | zikzak 2. köşe |
| 22 | 15.99 | Sol | 8 | 69 | Yay | zikzak 3. köşe |
| 23 | 16.81 | Sağ | 19 | 54 | Yay | zikzak çıkışı |
| 24 | 18.14 | Sağ | 0 | 26 | Keskin | üst kenar sonu köşesi |
| 25 | 18.86 | Sol | 0 | 81 | Yay | iç basamak |
| 26 | 19.72 | Sol | 26 | 8 | Keskin | çapraz başlangıcı |
| 27 | 20.50 | Sağ | 4 | 67 | Yay | çapraz sonu |
| 28 | 21.03 | Sağ | 16 | 89 | Yay | sağ üst yuvarlak köşe |
| 29 | 22.24 | Sağ | 33 | 89 | Yay | kesikli bölümün alt köşesi |
| 30 | 22.79 | Sağ | 29 | 86 | Yay | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.15 | Sağ | 32 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sol | 32 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 0.10 sn dönüş başladı (okuma 32), 0° / 5 ms |
| 1.06 | 1.09 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.14 | 1.14 | Sağ | 18 | altı | sağ alt yuvarlak köşe | 1.14 sn dönüş başladı (okuma 18), 62° / 278 ms |
| 1.17 | 1.17 | Sağ | 44 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.33 | 1.35 | Sağ | 15 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.38 | 1.38 | Sağ | 28 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.31 | 2.31 | Sağ | 44 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.33 | 2.34 | Sağ | 8 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.64 | 2.64 | Sağ | 51 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.66 | 2.66 | Sağ | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.07 | 3.10 | Sağ | 56 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.14 | 3.14 | Sol | 35 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.14 | 3.15 | Sağ | 17 | altı | sağ kare kavşağı (1. geçiş) | 3.14 sn dönüş başladı (okuma 17), 0° / 5 ms |
| 3.15 | 3.15 | Sol | 26 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.62 | 3.63 | Sağ | 17 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 3.96 | 3.96 | Sağ | 37 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.99 | 4.00 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.34 | 4.34 | Sağ | 27 | altı | sağ kare 2. köşe | 4.34 sn dönüş başladı (okuma 27), 87° / 395 ms, keskin köşe |
| 4.36 | 4.36 | Sağ | 28 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.66 | 4.66 | Sağ | 39 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.69 | 4.69 | Sağ | 44 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.04 | 5.05 | Sağ | 14 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 5.33 | 5.34 | Sağ | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.36 | 5.36 | Sağ | 29 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.69 | 5.69 | Sol | 66 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.69 | 5.70 | Sağ | 56 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.71 | 5.71 | Sol | 55 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.72 | 5.72 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.09 | 6.09 | Sol | 56 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 57 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.41 | 6.42 | Sol | 23 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.44 | 6.45 | Sol | 18 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.89 | 6.89 | Sağ | 45 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 6.92 | 6.92 | Sağ | 55 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 7.19 | 7.20 | Sağ | 22 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.22 | 7.24 | Sağ | 8 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.93 | 7.93 | Sağ | 19 | altı | sol alt yuvarlak köşe | 7.93 sn dönüş başladı (okuma 19), 68° / 313 ms |
| 7.97 | 7.98 | Sağ | 40 | üstü veya eşit | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 8.16 | 8.17 | Sağ | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.20 | 8.21 | Sağ | 27 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.50 | 8.51 | Sağ | 12 | altı | sol alt yuvarlak köşe 2 | 8.51 sn dönüş başladı (okuma 12), 79° / 344 ms |
| 8.54 | 8.55 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.77 | 8.78 | Sağ | 8 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.81 | 8.81 | Sağ | 37 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.10 | 9.12 | Sol | 63 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.16 | 9.16 | Sol | 51 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.18 | 9.19 | Sol | 23 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.36 | 9.37 | Sol | 28 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.40 | 9.41 | Sol | 22 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.79 | 9.80 | Sol | 24 | altı | yuvarlak kare girişi | 9.80 sn dönüş başladı (okuma 24), 0° / 10 ms |
| 9.82 | 9.82 | Sol | 28 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.82 | 9.83 | Sağ | 9 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 10.30 | 10.32 | Sağ | 57 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.36 | 10.37 | Sağ | 22 | altı | yuvarlak kare 1. köşe | 10.37 sn dönüş başladı (okuma 22), 64° / 286 ms |
| 10.40 | 10.40 | Sağ | 48 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.45 | 10.45 | Sol | 70 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.58 | 10.58 | Sağ | 56 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.61 | 10.62 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.05 | 11.05 | Sağ | 40 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.08 | 11.09 | Sağ | 26 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.12 | 11.13 | Sol | 68 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.35 | 11.35 | Sağ | 33 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.37 | 11.38 | Sağ | 11 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.74 | 11.75 | Sağ | 23 | altı | yuvarlak kare 3. köşe | 11.75 sn dönüş başladı (okuma 23), 72° / 321 ms |
| 11.77 | 11.78 | Sağ | 22 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.99 | 12.00 | Sağ | 20 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.46 | 12.46 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.46 | 12.46 | Sol | 40 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.48 | 12.48 | Sol | 18 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.48 | 12.49 | Sağ | 15 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.91 | 12.91 | Sağ | 27 | altı | sol kenar köşesi | 12.91 sn dönüş başladı (okuma 27), 98° / 445 ms, keskin köşe |
| 12.94 | 12.94 | Sağ | 26 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.28 | 13.29 | Sağ | 9 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.31 | 13.31 | Sağ | 24 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.65 | 13.66 | Sağ | 62 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.72 | 13.73 | Sağ | 10 | altı | zikzak girişi | 13.73 sn dönüş başladı (okuma 10), 44° / 224 ms, keskin köşe |
| 13.76 | 13.87 | Sağ | 9 | altı | zikzak girişi | Yeni dönüş yok |
| 13.78 | 13.79 | Sol | 60 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.80 | 13.89 | Sol | 65 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.90 | 13.91 | Sağ | 22 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.96 | 13.96 | Sağ | 71 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.08 | 14.09 | Sağ | 63 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.35 | 14.38 | Sol | 58 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.42 | 14.42 | Sol | 54 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.45 | 14.45 | Sol | 58 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.78 | 14.80 | Sol | 18 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.14 | 15.15 | Sağ | 46 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.16 | 15.16 | Sağ | 24 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 15.29 | 15.31 | Sol | 59 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.52 | 15.52 | Sağ | 34 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.54 | 15.55 | Sağ | 14 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.74 | 15.74 | Sağ | 72 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 15.90 | 15.93 | Sol | 60 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.98 | 15.99 | Sol | 8 | altı | zikzak 3. köşe | 15.99 sn dönüş başladı (okuma 8), 80° / 369 ms, keskin köşe |
| 16.01 | 16.01 | Sol | 44 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.29 | 16.30 | Sol | 25 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.32 | 16.32 | Sol | 10 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.80 | 16.81 | Sağ | 19 | altı | zikzak çıkışı | 16.81 sn dönüş başladı (okuma 19), 132° / 527 ms, keskin köşe |
| 16.84 | 16.85 | Sağ | 37 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.27 | 17.27 | Sağ | 45 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.29 | 17.29 | Sağ | 32 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.09 | 18.10 | Sağ | 72 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.15 | 18.16 | Sağ | 11 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.51 | 18.51 | Sağ | 52 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.55 | 18.55 | Sağ | 54 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 18.73 | 18.74 | Sağ | 70 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 18.74 | 18.75 | Sol | 71 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 18.86 | 18.86 | Sol | 45 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 18.88 | 18.88 | Sol | 57 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 19.22 | 19.22 | Sol | 51 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.25 | 19.26 | Sol | 16 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.70 | 19.71 | Sağ | 71 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.72 | 19.72 | Sol | 26 | altı | çapraz başlangıcı | 19.72 sn dönüş başladı (okuma 26), 44° / 227 ms, keskin köşe |
| 19.75 | 19.76 | Sol | 20 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.88 | 19.88 | Sol | 47 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.91 | 19.92 | Sol | 12 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.49 | 20.49 | Sağ | 37 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 20.52 | 20.53 | Sağ | 15 | altı | çapraz sonu | Yeni dönüş yok |
| 20.63 | 20.64 | Sağ | 33 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.67 | 20.68 | Sağ | 13 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.93 | 20.95 | Sağ | 59 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.02 | 21.03 | Sağ | 16 | altı | sağ üst yuvarlak köşe | 21.03 sn dönüş başladı (okuma 16), 108° / 423 ms |
| 21.05 | 21.06 | Sağ | 17 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.25 | 21.25 | Sağ | 72 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.45 | 21.45 | Sol | 22 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.64 | 21.64 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.68 | 21.68 | Sol | 47 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.80 | 21.83 | Sağ | 53 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 22.24 | 22.25 | Sağ | 8 | altı | kesikli bölümün alt köşesi | 22.24 sn dönüş başladı (okuma 33), 61° / 308 ms |
| 22.27 | 22.28 | Sağ | 17 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 22.46 | 22.46 | Sağ | 28 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.50 | 22.51 | Sağ | 23 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.78 | 22.79 | Sağ | 29 | altı | kesikli bölümün alt köşesi | 22.79 sn dönüş başladı (okuma 29), 31° / 198 ms |
| 22.84 | 22.88 | Sağ | 11 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.91 | 22.94 | Sağ | 14 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.4, 13 X 3.3, 14 R90S 3.7, 15 R90S 4.5, 16 R90S 5.1, 17 X 5.9, 18 L90S 6.2, 19 R90S 7.0, 20 R90C 8.0, 21 R90C 8.6, 22 L90C 9.2, 23 X 10.0, 24 R90C 10.4, 25 R90C 11.1, 26 R90C 11.8, 27 X 12.5, 28 R90S 13.0, 29 R45S 13.8, 30 L90S 14.5, 31 R90S 15.3, 32 L90S 16.1, 33 R45S 16.9, 34 R90S 17.1, 1 R90S 18.3, 2 L90S 19.0, 3 L60S 19.8, 4 R60S 20.5, 5 R90C 21.0, 6 GAP 21.5, 7 R90C 22.4

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu8/2026-11-27-kuzeyking-r3-cw-kosu8_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu8/2026-11-27-kuzeyking-r3-cw-kosu8_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu8/2026-11-27-kuzeyking-r3-cw-kosu8_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu8/2026-11-27-kuzeyking-r3-cw-kosu8_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu8/2026-11-27-kuzeyking-r3-cw-kosu8_olay1.png
