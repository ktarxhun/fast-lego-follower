# Kosu analizi: 2026-11-27-kuzeyking-hiz-b4-04

Kaynak: YOGUN bellek kaydi (1449 ornek, eksik parca 51). Yon: saat yonu tersi (CCW). Sure 19.0 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 89, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 10267 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 24 (kose 21, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 8.5 sn. Ani teker komut degisimi 100 (5.3/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (17.95 - 19.01 sn)
Yer: rota 10264 mm: onceki eleman 21 L90C (184 mm geride), sonraki 19 L90S (592 mm ileride)
- 300 mm robot yolunda rota 32 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -169 ms SOL      D/C/E/F  97  95  96  92  komut    0/1000  yon   +560 rota   +559 hata   +1  rota 10188 mm
    -158 ms SOL      D/C/E/F  90  93  95  87  komut    0/1000  yon   +562 rota   +561 hata   +1  rota 10191 mm
    -148 ms SOL      D/C/E/F  93  96  96  87  komut    0/1000  yon   +565 rota   +564 hata   +1  rota 10196 mm
    -138 ms SOL      D/C/E/F  95  93  96  87  komut    0/1000  yon   +568 rota   +567 hata   +1  rota 10201 mm
    -126 ms SOL      D/C/E/F 100  95  95  87  komut    0/1000  yon   +571 rota   +569 hata   +1  rota 10204 mm
    -115 ms SOL      D/C/E/F  93  91  95  88  komut    0/1000  yon   +573 rota   +572 hata   +2  rota 10209 mm
    -105 ms SOL      D/C/E/F  94  92  94  86  komut    0/1000  yon   +576 rota   +574 hata   +2  rota 10213 mm
     -94 ms SOL      D/C/E/F 100  91  95  90  komut    0/1000  yon   +579 rota   +577 hata   +2  rota 10219 mm
     -84 ms SOL      D/C/E/F  91  88  93  87  komut    0/1000  yon   +581 rota   +580 hata   +2  rota 10224 mm
     -73 ms SOL      D/C/E/F 100  90  94  87  komut    0/1000  yon   +584 rota   +584 hata   +0  rota 10230 mm
      +0 ms SOL      D/C/E/F  40  83  86  84  komut 1000/1000  yon   +604 rota   +603 hata   +1  rota 10264 mm
     +10 ms SOL      D/C/E/F  79  80  85  86  komut 1000/1000  yon   +606 rota   +607 hata   -1  rota 10270 mm
     +21 ms SOL      D/C/E/F  87  76  83  88  komut 1000/1000  yon   +608 rota   +608 hata   +0  rota 10272 mm
     +31 ms SOL      D/C/E/F  88  72  83  88  komut 1000/1000  yon   +609 rota   +608 hata   +1  rota 10272 mm
     +41 ms SOL      D/C/E/F  90  72  83  90  komut 1000/1000  yon   +610 rota   +610 hata   +1  rota 10275 mm
    +102 ms SOL      D/C/E/F  88  81  85  90  komut 1000/1000  yon   +613 rota   +612 hata   +1  rota 10280 mm
    +112 ms SOL      D/C/E/F  89  81  85  91  komut 1000/1000  yon   +613 rota   +612 hata   +1  rota 10280 mm
    +122 ms SOL      D/C/E/F  82  82  85  90  komut 1000/1000  yon   +614 rota   +612 hata   +1  rota 10280 mm
    +134 ms SOL      D/C/E/F  74  82  85  92  komut 1000/1000  yon   +614 rota   +612 hata   +1  rota 10280 mm
    +145 ms SOL      D/C/E/F  58  83  83  91  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +155 ms SOL      D/C/E/F  44  85  84  88  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +166 ms SOL      D/C/E/F  30  84  85  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +176 ms SOL      D/C/E/F   4  87  83  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +187 ms SOL      D/C/E/F   0  87  85  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +199 ms SOL      D/C/E/F   0  88  86  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +209 ms SOL      D/C/E/F   0  90  86  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +219 ms SOL      D/C/E/F   1  91  88  88  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +229 ms SOL      D/C/E/F  11  91  88  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +240 ms SOL      D/C/E/F  25  90  89  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +250 ms SOL      D/C/E/F  40  93  92  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +260 ms SOL      D/C/E/F  53  92  91  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +270 ms SOL      D/C/E/F  65  92  94  91  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +281 ms SOL      D/C/E/F  87  92  95  91  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +291 ms SOL      D/C/E/F  91  93  97  91  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +301 ms SOL      D/C/E/F  91  92  96  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +311 ms SOL      D/C/E/F  92  92  97  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +321 ms SOL      D/C/E/F  92  93  96  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +331 ms SOL      D/C/E/F  94  91  96  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +341 ms SOL      D/C/E/F  92  91  96  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +352 ms SOL      D/C/E/F  94  92  95  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +362 ms SOL      D/C/E/F  93  94  95  89  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +373 ms SOL      D/C/E/F  95  96  96  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +383 ms SOL      D/C/E/F  95  94  95  90  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +394 ms SOL      D/C/E/F  94  92  97  91  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +404 ms SOL      D/C/E/F  94  93  96  91  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +467 ms SOL      D/C/E/F  95  88  92  96  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +477 ms SOL      D/C/E/F  94  85  91  96  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +487 ms SOL      D/C/E/F  95  83  82  92  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +497 ms SOL      D/C/E/F  94  81  80  86  komut 1000/1000  yon   +614 rota   +612 hata   +2  rota 10280 mm
    +508 ms SOL      D/C/E/F  90  76  77  87  komut 1000/1000  yon   +615 rota   +612 hata   +2  rota 10280 mm
    +570 ms SOL      D/C/E/F  83  68  69  57  komut 1000/1000  yon   +614 rota   +613 hata   +2  rota 10280 mm
    +581 ms SOL      D/C/E/F  93  75  70  38  komut 1000/1000  yon   +613 rota   +612 hata   +0  rota 10280 mm
    +593 ms SOL      D/C/E/F 100  92  73 100  komut 1000/1000  yon   +611 rota   +612 hata   -2  rota 10280 mm
    +603 ms SOL      D/C/E/F 100 100  93 100  komut 1000/1000  yon   +609 rota   +612 hata   -3  rota 10280 mm
    +613 ms SOL      D/C/E/F 100 100  93 100  komut 1000/1000  yon   +607 rota   +613 hata   -5  rota 10280 mm
    +623 ms SOL      D/C/E/F 100 100  92 100  komut 1000/1000  yon   +606 rota   +612 hata   -7  rota 10280 mm
    +633 ms SOL      D/C/E/F 100 100  94 100  komut 1000/1000  yon   +604 rota   +612 hata   -8  rota 10280 mm
    +643 ms SOL      D/C/E/F 100 100  92 100  komut 1000/1000  yon   +603 rota   +612 hata   -9  rota 10280 mm
    +653 ms SOL      D/C/E/F 100 100  86 100  komut 1000/1000  yon   +603 rota   +612 hata   -9  rota 10280 mm
    +663 ms SOL      D/C/E/F 100 100  83 100  komut 1000/1000  yon   +604 rota   +612 hata   -8  rota 10280 mm
    +673 ms SOL      D/C/E/F 100 100  89 100  komut 1000/1000  yon   +605 rota   +612 hata   -7  rota 10280 mm
    +684 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +606 rota   +613 hata   -7  rota 10280 mm
    +695 ms SOL      D/C/E/F 100 100  96 100  komut 1000/1000  yon   +606 rota   +612 hata   -7  rota 10280 mm
    +705 ms SOL      D/C/E/F 100 100  98 100  komut 1000/1000  yon   +606 rota   +612 hata   -7  rota 10280 mm
    +715 ms SOL      D/C/E/F 100 100  95 100  komut 1000/1000  yon   +605 rota   +612 hata   -7  rota 10280 mm
    +725 ms SOL      D/C/E/F 100 100  98 100  komut 1000/1000  yon   +605 rota   +612 hata   -7  rota 10280 mm
    +735 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +605 rota   +612 hata   -7  rota 10280 mm
    +745 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +606 rota   +612 hata   -7  rota 10280 mm
    +755 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +606 rota   +612 hata   -6  rota 10280 mm
    +766 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +606 rota   +612 hata   -6  rota 10280 mm
    +827 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +610 rota   +612 hata   -3  rota 10280 mm
    +838 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +611 rota   +612 hata   -1  rota 10280 mm
    +848 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +612 rota   +612 hata   -0  rota 10280 mm
    +859 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +613 rota   +612 hata   +1  rota 10280 mm
    +870 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +614 rota   +614 hata   +0  rota 10283 mm
    +945 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +620 rota   +621 hata   -1  rota 10296 mm
    +955 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +620 rota   +621 hata   -0  rota 10296 mm
    +967 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +621 rota   +621 hata   +0  rota 10296 mm
    +977 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +622 rota   +621 hata   +1  rota 10296 mm
    +987 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +622 rota   +621 hata   +2  rota 10296 mm
    +998 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +622 rota   +621 hata   +2  rota 10296 mm
   +1008 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +622 rota   +621 hata   +2  rota 10296 mm
   +1018 ms SOL      D/C/E/F 100 100 100 100  komut 1000/1000  yon   +622 rota   +620 hata   +1  rota 10296 mm
   +1028 ms SOL      D/C/E/F 100 100  99 100  komut 1000/1000  yon   +622 rota   +621 hata   +1  rota 10296 mm
   +1038 ms SOL      D/C/E/F 100 100  98 100  komut 1000/1000  yon   +621 rota   +621 hata   +1  rota 10296 mm
   +1048 ms SOL      D/C/E/F 100 100  97 100  komut 1000/1000  yon   +621 rota   +621 hata   +0  rota 10296 mm
   +1058 ms SOL      D/C/E/F 100 100  97 100  komut 1000/1000  yon   +620 rota   +622 hata   -2  rota 10299 mm
   +1069 ms SOL      D/C/E/F 100 100  93 100  komut 1000/1000  yon   +618 rota   +624 hata   -6  rota 10304 mm
   +1074 ms SOL_BIT  D/C/E/F  25  63  82  88  komut    0/   0  yon   +618 rota   +625 hata   -7  rota 10307 mm
```

## Kavsaklar
- eleman 27 X, 13.8 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 16.1 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi +0 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  751 |  6.3 /  2.2 |  6.8 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  779 |  5.2 /  1.9 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  714 | 12.9 /  3.9 |  4.4 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  662 | 11.6 /  3.5 | 12.9 | 1 |  90% | 1
 1 L90S  -> 34 L90S  |  616 |  796 |  9.2 /  2.7 |  2.4 | 2 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  737 |  5.2 /  1.6 | 10.4 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  703 |  7.6 /  2.3 | 13.6 | 1 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  707 | 10.1 /  3.4 |  0.0 | 1 |  93% | 0
30 R90S  -> 29 L45S  |  324 |  712 |  7.8 /  2.8 | 10.3 | 1 | 100% | 0
28 L90S  -> 27 X     |  344 |  727 |  7.2 /  2.6 |  4.8 | 3 |  93% | 1
24 L90C  -> 23 X     |  280 |  725 | 10.7 /  3.8 |  6.8 | 2 |  84% | 1
23 X     -> 22 R90C  |  452 |  818 |  1.6 /  0.6 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.10 | SAG |   +0 |    5 | 11 L90C (+352) | ters_kipirti | 31/27/36/27
  1.34 | SOL |  +64 |  296 | 10 L90C (+11) | kose | 12/67/67/82
  2.52 | SAG |  -81 |  380 | 9 R90C (+0) | kose | 92/95/51/2
  3.17 | SAG |  -77 |  377 | 8 R90C (+12) | kose | 94/84/68/4
  4.27 | SOL |  +72 |  326 | 7 L90C (-8) | kose | 18/52/84/88
  5.26 | SOL |  +76 |  395 | 5 L90C (-60) | kose | 9/89/86/85
  5.87 | SOL |  +69 |  336 | 4 L60S (-68) | kose | 17/97/96/90
  6.75 | SAG |  -58 |  302 | 3 R60S (-23) | kose | 88/81/27/11
  7.42 | SAG |  -99 |  460 | 2 R90S (-20) | kose | 93/80/77/10
  8.12 | SOL |  +69 |  278 | 1 L90S (-106) | kose | 25/0/85/87
  9.17 | SOL | +134 |  593 | 34 L90S (-35) | kose | 1/81/67/85
 10.17 | SAG |  -89 |  432 | 32 R90S (-12) | kose | 89/37/57/10
 10.92 | SOL |  +88 |  404 | 31 L90S (-27) | kose | 0/25/81/85
 11.58 | SAG | -105 |  458 | 30 R90S (-44) | kose | 91/88/30/0
 12.47 | SOL |  +32 |  165 | 29 L45S (-20) | kose | 14/84/90/93
 13.01 | SOL |  +91 |  429 | 28 L90S (-33) | kose | 6/78/91/86
 13.61 | SAG |   -0 |    8 | 28 L90S (+218) | ters_kipirti | 66/72/22/0
 14.15 | SOL |  +76 |  361 | 26 L90C (-12) | kose | 0/70/85/88
 14.85 | SOL |  +65 |  261 | 25 L90C (+23) | kose | 93/92/84/75
 15.41 | SOL |  +66 |  281 | 24 L90C (-13) | kose | 7/90/94/90
 16.08 | SOL |   +0 |    4 | 23 X (-87) | kavsakta | 26/78/68/86
 16.55 | SAG |  -76 |  351 | 22 R90C (-8) | kose | 96/83/49/29
 17.13 | SOL |  +68 |  292 | 21 L90C (-24) | kose | 0/63/81/84
 17.68 | SOL |  +79 | 1350 | 20 L90C (-2) | kose | 92/91/85/89

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 24 tetik, 7 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.10 | Sağ | 27 | 36 | Keskin | sağ alt yuvarlak köşe |
| 2 | 1.34 | Sol | 12 | 67 | Yay | S viraj sonu |
| 3 | 2.52 | Sağ | 2 | 51 | Yay | S viraj 2 |
| 4 | 3.17 | Sağ | 4 | 68 | Yay | S viraj 1 |
| 5 | 4.27 | Sol | 18 | 52 | Yay | kesikli bölümün alt köşesi |
| 6 | 5.26 | Sol | 9 | 89 | Yay | sağ üst yuvarlak köşe |
| 7 | 5.87 | Sol | 17 | 97 | Yay | çapraz sonu |
| 8 | 6.75 | Sağ | 11 | 27 | Keskin | çapraz başlangıcı |
| 9 | 7.42 | Sağ | 10 | 77 | Yay | iç basamak |
| 10 | 8.12 | Sol | 25 | 0 | Keskin | üst kenar sonu köşesi |
| 11 | 9.17 | Sol | 1 | 81 | Yay | sol üst köşe (bitişten önce) |
| 12 | 10.17 | Sağ | 10 | 57 | Yay | zikzak 3. köşe |
| 13 | 10.92 | Sol | 0 | 25 | Keskin | zikzak 2. köşe |
| 14 | 11.58 | Sağ | 0 | 30 | Keskin | zikzak 1. köşe |
| 15 | 12.47 | Sol | 14 | 84 | Yay | zikzak girişi |
| 16 | 13.01 | Sol | 6 | 78 | Yay | sol kenar köşesi |
| 17 | 13.61 | Sağ | 0 | 22 | Keskin | sol kenar köşesi |
| 18 | 14.15 | Sol | 0 | 70 | Yay | yuvarlak kare 3. köşe |
| 19 | 14.85 | Sol | 93 | 92 | Yay | yuvarlak kare 2. köşe |
| 20 | 15.41 | Sol | 7 | 90 | Yay | yuvarlak kare 1. köşe |
| 21 | 16.08 | Sol | 26 | 78 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 16.55 | Sağ | 29 | 49 | Keskin | yuvarlak kare girişi |
| 23 | 17.13 | Sol | 0 | 63 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 17.68 | Sol | 92 | 91 | Yay | sol alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.18 | Sağ | 21 | altı | sağ alt yuvarlak köşe | 0.10 sn dönüş başladı (okuma 27), 0° / 5 ms |
| 0.07 | 0.18 | Sol | 24 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |
| 1.26 | 1.26 | Sol | 61 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.28 | 1.30 | Sağ | 70 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.31 | 1.34 | Sol | 12 | altı | S viraj sonu | 1.34 sn dönüş başladı (okuma 12), 64° / 296 ms |
| 1.36 | 1.36 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.37 | 1.40 | Sol | 24 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.55 | 1.56 | Sol | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.59 | 1.60 | Sol | 20 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.65 | 1.66 | Sol | 62 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.78 | 1.88 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.44 | 2.47 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.54 | 2.54 | Sağ | 39 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.54 | 2.56 | Sol | 61 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.82 | 2.83 | Sağ | 15 | altı | S viraj 1 | Yeni dönüş yok |
| 2.85 | 2.85 | Sağ | 61 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.17 | 3.17 | Sağ | 46 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.19 | 3.20 | Sağ | 37 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.46 | 3.47 | Sağ | 20 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.49 | 3.50 | Sağ | 12 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.26 | 4.27 | Sol | 18 | altı | kesikli bölümün alt köşesi | 4.27 sn dönüş başladı (okuma 18), 72° / 326 ms |
| 4.29 | 4.30 | Sol | 30 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.52 | 4.53 | Sol | 34 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.55 | 4.55 | Sol | 30 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.26 | 5.26 | Sol | 9 | altı | sağ üst yuvarlak köşe | 5.26 sn dönüş başladı (okuma 9), 76° / 395 ms |
| 5.28 | 5.28 | Sol | 26 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.57 | 5.58 | Sol | 27 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.61 | 5.61 | Sol | 44 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.84 | 5.87 | Sol | 17 | altı | çapraz sonu | 5.87 sn dönüş başladı (okuma 17), 69° / 336 ms, keskin köşe |
| 5.90 | 5.90 | Sol | 49 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 69 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.16 | 6.16 | Sol | 24 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.75 | 6.75 | Sağ | 11 | altı | çapraz başlangıcı | 6.75 sn dönüş başladı (okuma 11), 58° / 302 ms, keskin köşe |
| 6.78 | 6.79 | Sağ | 41 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.96 | 6.97 | Sağ | 34 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.00 | 7.00 | Sağ | 44 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.42 | 7.42 | Sağ | 10 | altı | iç basamak | 7.42 sn dönüş başladı (okuma 10), 99° / 460 ms, keskin köşe |
| 8.05 | 8.09 | Sol | 58 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.11 | 8.12 | Sol | 25 | altı | üst kenar sonu köşesi | 8.12 sn dönüş başladı (okuma 25), 69° / 278 ms, keskin köşe |
| 8.15 | 8.16 | Sol | 27 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.30 | 8.32 | Sol | 26 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 8.36 | 8.37 | Sol | 25 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 9.10 | 9.10 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.19 | 9.19 | Sol | 58 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.71 | 9.72 | Sol | 23 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.08 | 10.17 | Sağ | 10 | altı | zikzak 3. köşe | 10.17 sn dönüş başladı (okuma 10), 89° / 432 ms, keskin köşe |
| 10.19 | 10.19 | Sağ | 42 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.53 | 10.55 | Sağ | 17 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.92 | 10.92 | Sol | 41 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 10.93 | 10.94 | Sol | 16 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 11.27 | 11.27 | Sol | 24 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 11.29 | 11.29 | Sol | 27 | altı | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 11.50 | 11.51 | Sağ | 64 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.56 | 11.56 | Sağ | 68 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.59 | 11.60 | Sağ | 16 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 11.99 | 11.99 | Sağ | 53 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.11 | 12.14 | Sol | 66 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.31 | 12.37 | Sağ | 40 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.32 | 12.38 | Sol | 40 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.46 | 12.47 | Sol | 14 | altı | zikzak girişi | 12.47 sn dönüş başladı (okuma 14), 32° / 165 ms, keskin köşe |
| 13.04 | 13.04 | Sol | 61 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.34 | 13.35 | Sol | 16 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.38 | 13.38 | Sol | 33 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 13.60 | 13.60 | Sağ | 30 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.61 | 13.62 | Sol | 11 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.64 | 13.64 | Sol | 53 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.16 | 14.16 | Sol | 26 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 14.42 | 14.43 | Sol | 33 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.45 | 14.45 | Sol | 32 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 14.72 | 14.73 | Sol | 69 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.79 | 14.79 | Sol | 59 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 14.87 | 14.90 | Sol | 66 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 14.93 | 14.96 | Sol | 67 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.04 | 15.04 | Sol | 47 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.06 | 15.07 | Sol | 12 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 15.40 | 15.40 | Sol | 44 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 15.44 | 15.45 | Sol | 14 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.48 | 15.49 | Sağ | 66 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.62 | 15.63 | Sol | 34 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 15.66 | 15.66 | Sol | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 16.08 | 16.09 | Sol | 26 | altı | yuvarlak kare kavşağı (1. geçiş) | 16.08 sn dönüş başladı (okuma 26), 0° / 4 ms |
| 16.09 | 16.09 | Sağ | 33 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.11 | 16.11 | Sağ | 30 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.11 | 16.11 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 16.55 | 16.55 | Sağ | 29 | altı | yuvarlak kare girişi | 16.55 sn dönüş başladı (okuma 29), 76° / 351 ms |
| 16.58 | 16.59 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 16.81 | 16.82 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 17.06 | 17.07 | Sol | 59 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.12 | 17.12 | Sol | 31 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 17.34 | 17.35 | Sol | 27 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.39 | 17.39 | Sol | 62 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.62 | 17.62 | Sol | 67 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 17.95 | 17.95 | Sol | 40 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.09 | 18.12 | Sol | 30 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.18 | 18.22 | Sol | 11 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 18.52 | 18.53 | Sağ | 38 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.03 | 19.03 | Sol | 25 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.1, 7 L90C 4.3, 6 GAP 4.8, 5 L90C 5.3, 4 L60S 6.0, 3 R60S 6.8, 2 R90S 7.5, 1 L90S 8.2, 34 L90S 9.2, 33 L45S 9.6, 32 R90S 10.3, 31 L90S 11.0, 30 R90S 11.7, 29 L45S 12.5, 28 L90S 13.1, 27 X 13.9, 26 L90C 14.2, 25 L90C 14.8, 24 L90C 15.4, 23 X 16.2, 22 R90C 16.6, 21 L90C 17.2, 20 L90C 17.7

Gorseller:
- docs/analiz/kuzeyking_hiz_b4_04/2026-11-27-kuzeyking-hiz-b4-04_kart.png
- docs/analiz/kuzeyking_hiz_b4_04/2026-11-27-kuzeyking-hiz-b4-04_donusler.png
- docs/analiz/kuzeyking_hiz_b4_04/2026-11-27-kuzeyking-hiz-b4-04_genel.png
- docs/analiz/kuzeyking_hiz_b4_04/2026-11-27-kuzeyking-hiz-b4-04_yon.png
- docs/analiz/kuzeyking_hiz_b4_04/2026-11-27-kuzeyking-hiz-b4-04_olay1.png
