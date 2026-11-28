# Kosu analizi: 2026-11-28-kuzeyking-pil8000-cw-kosu1

Kaynak: YOGUN bellek kaydi (2070 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 23.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 88, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 12206 / 14096 mm ilerledi).
Son durum: DUR. Donus 31 (kose 26, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 9.8 sn. Ani teker komut degisimi 191 (8.2/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (22.40 - 23.21 sn)
Yer: rota 12195 mm: onceki eleman 6 GAP (151 mm geride), sonraki 8 L90C (593 mm ileride)
- 300 mm robot yolunda rota 32 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -10 ms robotun SOLUNDA 40 mm
- olaydan onceki 11 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -123 ms T        D/C/E/F  91  89  86  89  komut  991/1000  yon  -1099 rota  -1076 hata  -23  rota 12093 mm
    -111 ms T        D/C/E/F  93  90  88  90  komut  992/1000  yon  -1099 rota  -1079 hata  -20  rota 12104 mm
     -98 ms T        D/C/E/F  92  91  88  89  komut  991/1000  yon  -1099 rota  -1081 hata  -19  rota 12114 mm
     -86 ms T        D/C/E/F  91  91  89  87  komut 1000/ 999  yon  -1099 rota  -1082 hata  -17  rota 12125 mm
     -73 ms T        D/C/E/F  92  93  92  89  komut  998/1000  yon  -1099 rota  -1083 hata  -17  rota 12135 mm
     -61 ms T        D/C/E/F  91  92  93  88  komut 1000/ 996  yon  -1099 rota  -1083 hata  -17  rota 12146 mm
     -48 ms T        D/C/E/F  91  91  93  88  komut  996/1000  yon  -1099 rota  -1083 hata  -17  rota 12156 mm
     -36 ms T        D/C/E/F  90  91  94  89  komut  997/1000  yon  -1099 rota  -1083 hata  -16  rota 12168 mm
     -23 ms T        D/C/E/F  83  92  94  88  komut 1000/ 997  yon  -1099 rota  -1084 hata  -15  rota 12176 mm
     -10 ms SOL_BAS  D/C/E/F   0  90  94  89  komut -800/1000  yon  -1099 rota  -1086 hata  -14  rota 12188 mm
      +0 ms SOL      D/C/E/F  26  73  93  85  komut -800/1000  yon  -1099 rota  -1087 hata  -12  rota 12195 mm
     +10 ms SOL      D/C/E/F  80  14  78  51  komut -800/1000  yon  -1099 rota  -1089 hata  -10  rota 12202 mm
     +21 ms SOL_BIT  D/C/E/F  89   1   0   2  komut 1000/1000  yon  -1099 rota  -1091 hata   -8  rota 12209 mm
     +32 ms T        D/C/E/F  88  87  40   5  komut 1000/-100  yon  -1099 rota  -1092 hata   -7  rota 12213 mm
     +44 ms T        D/C/E/F  89  90  91  62  komut 1000/ 758  yon  -1098 rota  -1095 hata   -3  rota 12221 mm
     +57 ms T        D/C/E/F  89  89  94  85  komut  975/1000  yon  -1098 rota  -1096 hata   -1  rota 12224 mm
     +68 ms T        D/C/E/F  92  88  96  85  komut 1000/ 983  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
     +81 ms T        D/C/E/F  90  89  96  86  komut  987/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
     +93 ms T        D/C/E/F  94  88  94  86  komut  997/1000  yon  -1096 rota  -1097 hata   +0  rota 12224 mm
    +105 ms T        D/C/E/F  97  87  94  86  komut  992/1000  yon  -1096 rota  -1097 hata   +0  rota 12224 mm
    +118 ms T        D/C/E/F  95  84  92  89  komut  960/1000  yon  -1096 rota  -1097 hata   +0  rota 12224 mm
    +130 ms T        D/C/E/F  94  83  92  89  komut  905/1000  yon  -1096 rota  -1097 hata   +0  rota 12224 mm
    +142 ms T        D/C/E/F  94  82  92  91  komut  912/1000  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
    +155 ms T        D/C/E/F  95  82  90  89  komut  949/1000  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
    +167 ms T        D/C/E/F  93  83  89  87  komut  990/1000  yon  -1097 rota  -1097 hata   -1  rota 12224 mm
    +179 ms T        D/C/E/F  94  81  87  90  komut  994/1000  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
    +192 ms T        D/C/E/F  94  82  86  88  komut 1000/ 980  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
    +204 ms T        D/C/E/F  91  82  85  88  komut  998/1000  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
    +216 ms T        D/C/E/F  92  82  87  88  komut 1000/ 995  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +228 ms T        D/C/E/F  92  80  88  86  komut  960/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +240 ms T        D/C/E/F  93  80  87  88  komut  964/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +250 ms T        D/C/E/F  91  80  87  88  komut  973/1000  yon  -1097 rota  -1097 hata   -0  rota 12224 mm
    +263 ms T        D/C/E/F  93  82  86  87  komut 1000/ 975  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +273 ms T        D/C/E/F  93  81  87  88  komut  967/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +285 ms T        D/C/E/F  92  80  87  86  komut  971/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +295 ms T        D/C/E/F  90  84  88  89  komut 1000/ 985  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +305 ms T        D/C/E/F  91  85  84  88  komut 1000/ 998  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +317 ms T        D/C/E/F  91  87  85  88  komut  999/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +330 ms T        D/C/E/F  93  87  88  88  komut 1000/ 999  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +343 ms T        D/C/E/F  93  88  88  88  komut 1000/ 998  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +356 ms T        D/C/E/F  93  92  89  89  komut  996/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +368 ms T        D/C/E/F  93  92  91  89  komut  997/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +381 ms T        D/C/E/F  92  93  92  89  komut 1000/ 996  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +394 ms T        D/C/E/F  93  94  97  90  komut  994/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +405 ms T        D/C/E/F  94  94  94  87  komut 1000/ 998  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +417 ms T        D/C/E/F  95  96  96  88  komut  999/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +429 ms T        D/C/E/F  96  95  95  88  komut  998/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +441 ms T        D/C/E/F  97  95  95  89  komut  998/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +452 ms T        D/C/E/F  95  95  95  89  komut 1000/ 998  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +462 ms T        D/C/E/F  95  95  97  88  komut 1000/ 996  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +472 ms T        D/C/E/F  94  95  95  89  komut  994/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +483 ms T        D/C/E/F  94  94  96  87  komut  961/1000  yon  -1097 rota  -1096 hata   -0  rota 12224 mm
    +495 ms T        D/C/E/F  95  95  96  88  komut  925/1000  yon  -1097 rota  -1096 hata   -1  rota 12224 mm
    +507 ms T        D/C/E/F  90  94  96  86  komut  920/1000  yon  -1098 rota  -1096 hata   -1  rota 12224 mm
    +520 ms SOL_BAS  D/C/E/F   0  91  94  86  komut -800/1000  yon  -1098 rota  -1096 hata   -2  rota 12224 mm
    +531 ms SOL      D/C/E/F  55  26  89  84  komut -800/1000  yon  -1099 rota  -1096 hata   -3  rota 12224 mm
    +541 ms SOL      D/C/E/F  87   0  44  74  komut -800/1000  yon  -1099 rota  -1096 hata   -3  rota 12224 mm
    +548 ms SOL_BIT  D/C/E/F  87   0   0  11  komut 1000/1000  yon  -1099 rota  -1096 hata   -3  rota 12224 mm
    +560 ms T        D/C/E/F  76  46  28   0  komut 1000/ -83  yon  -1099 rota  -1096 hata   -3  rota 12224 mm
    +572 ms T        D/C/E/F  76  82  87  55  komut 1000/ 734  yon  -1098 rota  -1096 hata   -2  rota 12224 mm
    +583 ms T        D/C/E/F  76  78  90  83  komut  769/1000  yon  -1097 rota  -1096 hata   -1  rota 12224 mm
    +595 ms T        D/C/E/F  84  71  90  85  komut  954/1000  yon  -1097 rota  -1096 hata   -1  rota 12224 mm
    +606 ms T        D/C/E/F  85  52  62  60  komut 1000/ 823  yon  -1096 rota  -1096 hata   -0  rota 12224 mm
    +616 ms T        D/C/E/F  85  62  62  60  komut 1000/ 668  yon  -1096 rota  -1096 hata   +0  rota 12224 mm
    +626 ms T        D/C/E/F  86  76  86  80  komut 1000/ 980  yon  -1096 rota  -1096 hata   +0  rota 12224 mm
    +638 ms T        D/C/E/F  90  76  84  82  komut  828/1000  yon  -1096 rota  -1096 hata   -0  rota 12224 mm
    +660 ms T        D/C/E/F  84  76  83  85  komut  782/1000  yon  -1097 rota  -1096 hata   -1  rota 12224 mm
    +673 ms T        D/C/E/F  85  79  82  92  komut  782/1000  yon  -1100 rota  -1100 hata   -0  rota 12232 mm
    +686 ms T        D/C/E/F  85  74  84  92  komut  759/1000  yon  -1102 rota  -1102 hata   +1  rota 12236 mm
    +696 ms T        D/C/E/F  85  76  82  88  komut  812/1000  yon  -1103 rota  -1105 hata   +1  rota 12240 mm
    +707 ms T        D/C/E/F  86  76  83  87  komut  884/1000  yon  -1104 rota  -1105 hata   +1  rota 12240 mm
    +718 ms T        D/C/E/F  89  80  82  85  komut  949/1000  yon  -1105 rota  -1104 hata   -0  rota 12240 mm
    +730 ms T        D/C/E/F  87  78  83  90  komut  913/1000  yon  -1105 rota  -1104 hata   -1  rota 12240 mm
    +742 ms T        D/C/E/F  75  73  71  78  komut  964/1000  yon  -1106 rota  -1105 hata   -1  rota 12240 mm
    +755 ms T        D/C/E/F  67  63  60  67  komut  984/1000  yon  -1107 rota  -1105 hata   -2  rota 12240 mm
    +765 ms T        D/C/E/F  61  57  51  59  komut 1000/ 921  yon  -1107 rota  -1104 hata   -3  rota 12240 mm
    +775 ms T        D/C/E/F  53  52  43  47  komut 1000/ 882  yon  -1107 rota  -1105 hata   -3  rota 12240 mm
    +788 ms T        D/C/E/F  32  33  31  35  komut 1000/ 994  yon  -1108 rota  -1105 hata   -3  rota 12240 mm
    +792 ms SAG_BAS  D/C/E/F  32  33  22  23  komut 1000/-800  yon  -1108 rota  -1105 hata   -3  rota 12240 mm
    +797 ms SAG_BIT  D/C/E/F  24  26  22  23  komut 1000/1000  yon  -1108 rota  -1105 hata   -3  rota 12240 mm
    +808 ms K        D/C/E/F  17  21  10   9  komut 1000/1000  yon  -1107 rota  -1105 hata   -3  rota 12240 mm
    +820 ms K        D/C/E/F  12  17   7   4  komut 1000/1000  yon  -1106 rota  -1104 hata   -2  rota 12240 mm
    +830 ms K        D/C/E/F   8  13   4   0  komut 1000/1000  yon  -1105 rota  -1104 hata   -1  rota 12240 mm
    +840 ms K        D/C/E/F   4  10   2   0  komut 1000/1000  yon  -1105 rota  -1104 hata   -0  rota 12240 mm
    +852 ms K        D/C/E/F   1   6   1   0  komut 1000/1000  yon  -1104 rota  -1104 hata   +1  rota 12240 mm
```

## Kavsaklar
- eleman 13 X, 3.2 sn: K algisi yok, donus -, yon degisimi +3 -> duz gecti
- eleman 17 X, 5.8 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 23 X, 10.0 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 27 X, 12.5 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +4 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  766 |  3.7 /  0.8 |  2.6 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  693 | 13.2 /  4.2 |  3.9 | 2 |  91% | 1
13 X     -> 14 R90S  |  288 |  764 |  2.0 /  0.6 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  674 |  6.3 /  2.4 |  6.2 | 2 |  87% | 1
18 L90S  -> 19 R90S  |  340 |  721 |  4.1 /  1.1 |  4.9 | 1 |  96% | 1
19 R90S  -> 20 R90C  |  540 |  709 |  5.2 /  1.9 |  2.9 | 2 | 100% | 0
22 L90C  -> 23 X     |  452 |  747 |  1.9 /  0.5 |  0.0 | 3 |  91% | 1
23 X     -> 24 R90C  |  280 |  787 |  1.8 /  0.5 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  768 |  1.1 /  0.3 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  687 | 12.4 /  4.1 |  5.2 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  616 | 13.3 /  4.0 |  7.0 | 0 |  64% | 1
31 R90S  -> 32 L90S  |  316 |  685 |  5.5 /  1.9 |  0.0 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  769 |  1.9 /  0.5 |  0.0 | 1 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  741 |  9.7 /  2.6 |  2.1 | 1 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  554 | 17.2 /  4.5 | 13.4 | 1 |  83% | 0
 3 L60S  ->  4 R60S  |  396 |  713 |  5.9 /  1.4 |  8.5 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.15 | SAG |  -64 |  288 | 11 R90C (+8) | kose | 95/97/91/15
  2.30 | SAG |  -98 |  490 | 12 R90S (-57) | kose | 93/74/75/28
  3.18 | SAG |   -0 |    4 | 13 X (-125) | kavsakta | 30/63/83/12
  3.66 | SAG | -100 |  480 | 14 R90S (-56) | kose | 91/78/40/0
  4.40 | SAG |  -83 |  430 | 15 R90S (-30) | kose | 92/0/23/17
  5.04 | SAG |  -84 |  427 | 16 R90S (-43) | kose | 70/45/48/6
  5.71 | SOL |   +0 |   15 | 17 X (-142) | kavsakta | 3/46/85/84
  6.12 | SOL |  +88 |  439 | 18 L90S (-40) | kose | 24/73/81/88
  6.95 | SAG |  -85 |  403 | 19 R90S (-75) | kose | 89/78/34/3
  7.98 | SAG |  -82 |  410 | 20 R90C (-12) | kose | 91/89/60/2
  8.65 | SAG |  -61 |  273 | 21 R90C (+30) | kose | 91/86/55/14
  9.24 | SOL |  +70 |  343 | 22 L90C (+1) | kose | 22/33/82/87
  9.87 | SOL |   +0 |    8 | 22 L90C (+337) | kose | 7/73/85/79
 10.40 | SAG |  -65 |  292 | 24 R90C (-9) | kose | 92/92/64/25
 11.09 | SAG |  -91 |  427 | 25 R90C (-38) | kose | 94/69/81/16
 11.86 | SAG |  -82 |  404 | 26 R90C (+12) | kose | 91/88/79/5
 12.57 | SOL |   +0 |   11 | 27 X (-42) | kavsakta | 12/40/83/58
 13.04 | SAG | -106 |  504 | 28 R90S (-35) | kose | 92/84/60/0
 13.89 | SAG |  -53 |  322 | 29 R45S (+12) | kose | 87/78/78/10
 14.66 | SOL | +100 |  471 | 30 L90S (-51) | kose | 4/80/52/87
 15.38 | SAG |  -84 |  393 | 31 R90S (-140) | kose | 90/90/60/2
 16.14 | SOL |  +80 |  363 | 32 L90S (-29) | kose | 18/50/77/82
 16.91 | SAG | -139 |  607 | 33 R45S (-55) | kose | 89/84/78/25
 18.28 | SAG | -102 |  495 | 1 R90S (-52) | kose | 89/68/83/18
 19.04 | SOL |  +79 |  371 | 2 L90S (-38) | kose | 7/1/85/83
 19.78 | SOL |  +51 |  265 | 3 L60S (-28) | kose | 10/53/82/85
 20.55 | SAG |  -64 |  343 | 4 R60S (-38) | kose | 92/90/34/26
 21.20 | SAG |  -94 |  424 | 5 R90C (+1) | kose | 93/84/10/10
 22.39 | SOL |   +0 |   31 | 7 R90C (+8) | ters_kipirti | 0/90/94/89
 22.92 | SOL |   -1 |   28 | 7 R90C (+44) | ters_kipirti | 0/91/94/86
 23.19 | SAG |   +0 |    5 | 7 R90C (+60) | kose | 32/33/22/23

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 31 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.15 | Sağ | 15 | 91 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.30 | Sağ | 28 | 75 | Yay | sağ kare girişi |
| 3 | 3.18 | Sağ | 12 | 83 | Yay | sağ kare kavşağı (1. geçiş) |
| 4 | 3.66 | Sağ | 0 | 40 | Keskin | sağ kare 1. köşe |
| 5 | 4.40 | Sağ | 17 | 23 | Keskin | sağ kare 2. köşe |
| 6 | 5.04 | Sağ | 6 | 48 | Keskin | sağ kare 3. köşe |
| 7 | 5.71 | Sol | 3 | 46 | Keskin | sağ kare kavşağı (2. geçiş) |
| 8 | 6.12 | Sol | 24 | 73 | Yay | kare çıkışı |
| 9 | 6.95 | Sağ | 3 | 34 | Keskin | alt basamak |
| 10 | 7.98 | Sağ | 2 | 60 | Yay | sol alt yuvarlak köşe |
| 11 | 8.65 | Sağ | 14 | 55 | Yay | sol alt yuvarlak köşe 2 |
| 12 | 9.24 | Sol | 22 | 33 | Keskin | yuvarlak kare girişi |
| 13 | 9.87 | Sol | 7 | 73 | Yay | yuvarlak kare girişi |
| 14 | 10.40 | Sağ | 25 | 64 | Yay | yuvarlak kare 1. köşe |
| 15 | 11.09 | Sağ | 16 | 81 | Yay | yuvarlak kare 2. köşe |
| 16 | 11.86 | Sağ | 5 | 79 | Yay | yuvarlak kare 3. köşe |
| 17 | 12.57 | Sol | 12 | 40 | Keskin | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 13.04 | Sağ | 0 | 60 | Yay | sol kenar köşesi |
| 19 | 13.89 | Sağ | 10 | 78 | Yay | zikzak girişi |
| 20 | 14.66 | Sol | 4 | 80 | Yay | zikzak 1. köşe |
| 21 | 15.38 | Sağ | 2 | 60 | Yay | zikzak 2. köşe |
| 22 | 16.14 | Sol | 18 | 50 | Yay | zikzak 3. köşe |
| 23 | 16.91 | Sağ | 25 | 78 | Yay | zikzak çıkışı |
| 24 | 18.28 | Sağ | 18 | 83 | Yay | üst kenar sonu köşesi |
| 25 | 19.04 | Sol | 7 | 1 | Keskin | iç basamak |
| 26 | 19.78 | Sol | 10 | 53 | Yay | çapraz başlangıcı |
| 27 | 20.55 | Sağ | 26 | 34 | Keskin | çapraz sonu |
| 28 | 21.20 | Sağ | 10 | 10 | Keskin | sağ üst yuvarlak köşe |
| 29 | 22.39 | Sol | 0 | 90 | Yay | kesikli bölümün alt köşesi |
| 30 | 22.92 | Sol | 0 | 91 | Yay | kesikli bölümün alt köşesi |
| 31 | 23.19 | Sağ | 23 | 22 | Keskin | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.16 | Sağ | 40 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.16 | Sol | 44 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 1.06 | 1.10 | Sağ | 54 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.14 | 1.15 | Sağ | 15 | altı | sağ alt yuvarlak köşe | 1.15 sn dönüş başladı (okuma 15), 64° / 288 ms |
| 1.18 | 1.20 | Sağ | 22 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.33 | 1.35 | Sağ | 12 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.38 | 1.39 | Sağ | 16 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.30 | 2.30 | Sağ | 28 | altı | sağ kare girişi | 2.30 sn dönüş başladı (okuma 28), 98° / 490 ms, keskin köşe |
| 2.32 | 2.32 | Sağ | 27 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.71 | 2.71 | Sağ | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.74 | 2.74 | Sağ | 42 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.11 | 3.15 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.17 | 3.18 | Sol | 30 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.17 | 3.18 | Sağ | 12 | altı | sağ kare kavşağı (1. geçiş) | 3.18 sn dönüş başladı (okuma 12), 0° / 4 ms |
| 3.19 | 3.19 | Sol | 28 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.65 | 3.65 | Sağ | 49 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.67 | 3.68 | Sağ | 11 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 4.07 | 4.08 | Sağ | 21 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.39 | 4.40 | Sağ | 17 | altı | sağ kare 2. köşe | 4.40 sn dönüş başladı (okuma 17), 83° / 430 ms, keskin köşe |
| 4.42 | 4.42 | Sağ | 38 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.75 | 4.76 | Sağ | 12 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.78 | 4.78 | Sağ | 29 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.00 | 5.04 | Sol | 60 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.03 | 5.03 | Sağ | 57 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.06 | 5.06 | Sağ | 56 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.38 | 5.38 | Sağ | 48 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.41 | 5.41 | Sağ | 51 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.63 | 5.65 | Sol | 59 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.70 | 5.70 | Sol | 51 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.72 | 5.72 | Sağ | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.73 | 5.73 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.74 | 5.74 | Sağ | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 24 | altı | kare çıkışı | 6.12 sn dönüş başladı (okuma 24), 88° / 439 ms, keskin köşe |
| 6.14 | 6.14 | Sol | 34 | altı | kare çıkışı | Yeni dönüş yok |
| 6.48 | 6.49 | Sol | 20 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.51 | 6.52 | Sol | 15 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.94 | 6.94 | Sağ | 44 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 6.97 | 6.97 | Sağ | 33 | altı | alt basamak | Yeni dönüş yok |
| 7.27 | 7.28 | Sağ | 24 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.31 | 7.31 | Sağ | 42 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.98 | 7.98 | Sağ | 40 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.00 | 8.01 | Sağ | 15 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 8.29 | 8.30 | Sağ | 18 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.33 | 8.34 | Sağ | 23 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.54 | 8.58 | Sağ | 51 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.64 | 8.65 | Sağ | 14 | altı | sol alt yuvarlak köşe 2 | 8.65 sn dönüş başladı (okuma 14), 61° / 273 ms |
| 8.69 | 8.71 | Sağ | 22 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.83 | 8.85 | Sağ | 13 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.18 | 9.18 | Sol | 73 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.24 | 9.24 | Sol | 22 | altı | yuvarlak kare girişi | 9.24 sn dönüş başladı (okuma 22), 70° / 343 ms |
| 9.26 | 9.27 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.51 | 9.51 | Sol | 33 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.54 | 9.54 | Sol | 32 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.86 | 9.86 | Sol | 65 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.87 | 9.89 | Sağ | 30 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.89 | 9.89 | Sol | 63 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.33 | 10.36 | Sağ | 57 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.39 | 10.40 | Sağ | 25 | altı | yuvarlak kare 1. köşe | 10.40 sn dönüş başladı (okuma 25), 65° / 292 ms |
| 10.43 | 10.44 | Sağ | 30 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.47 | 10.48 | Sol | 67 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.57 | 10.59 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.64 | 10.64 | Sağ | 61 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.08 | 11.09 | Sağ | 16 | altı | yuvarlak kare 2. köşe | 11.09 sn dönüş başladı (okuma 16), 91° / 427 ms |
| 11.11 | 11.12 | Sağ | 20 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.23 | 11.23 | Sol | 65 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.45 | 11.45 | Sağ | 16 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.46 | 11.46 | Sağ | 36 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.86 | 11.86 | Sağ | 49 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.88 | 11.88 | Sağ | 53 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 12.18 | 12.19 | Sağ | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.21 | 12.21 | Sağ | 24 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.57 | 12.57 | Sol | 12 | altı | yuvarlak kare kavşağı (2. geçiş) | 12.57 sn dönüş başladı (okuma 12), 0° / 11 ms |
| 12.57 | 12.57 | Sağ | 58 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.59 | 12.59 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.60 | 12.60 | Sağ | 52 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.03 | 13.03 | Sağ | 40 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.05 | 13.06 | Sağ | 13 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.46 | 13.46 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.49 | 13.49 | Sağ | 30 | altı | zikzak girişi | Yeni dönüş yok |
| 13.76 | 13.76 | Sağ | 74 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.80 | 13.83 | Sağ | 68 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.88 | 13.89 | Sağ | 10 | altı | zikzak girişi | 13.89 sn dönüş başladı (okuma 10), 53° / 322 ms, keskin köşe |
| 13.92 | 14.00 | Sağ | 9 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.93 | 13.95 | Sol | 57 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.97 | 14.00 | Sol | 67 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.07 | 14.09 | Sağ | 12 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.12 | 14.14 | Sağ | 19 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.24 | 14.25 | Sağ | 64 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.32 | 14.35 | Sağ | 60 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.58 | 14.62 | Sol | 55 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.69 | 14.69 | Sol | 45 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 15.06 | 15.06 | Sol | 44 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 35 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.38 | 15.38 | Sağ | 40 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.40 | 15.40 | Sağ | 49 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.51 | 15.53 | Sol | 58 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.69 | 15.70 | Sağ | 31 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.73 | 15.73 | Sağ | 48 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.06 | 16.09 | Sol | 64 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.14 | 16.14 | Sol | 18 | altı | zikzak 3. köşe | 16.14 sn dönüş başladı (okuma 18), 80° / 363 ms, keskin köşe |
| 16.16 | 16.18 | Sol | 18 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.44 | 16.44 | Sol | 24 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.46 | 16.47 | Sol | 12 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.82 | 16.82 | Sol | 71 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 16.90 | 16.91 | Sağ | 25 | altı | zikzak çıkışı | 16.91 sn dönüş başladı (okuma 25), 139° / 607 ms, keskin köşe |
| 16.94 | 16.94 | Sağ | 42 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.44 | 17.45 | Sağ | 15 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.47 | 17.47 | Sağ | 20 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.24 | 18.24 | Sağ | 73 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.28 | 18.28 | Sağ | 18 | altı | üst kenar sonu köşesi | 18.28 sn dönüş başladı (okuma 18), 102° / 495 ms, keskin köşe |
| 18.30 | 18.30 | Sağ | 26 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.69 | 18.69 | Sağ | 40 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 19.06 | 19.07 | Sol | 29 | altı | iç basamak | Yeni dönüş yok |
| 19.33 | 19.34 | Sol | 14 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.37 | 19.37 | Sol | 37 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.76 | 19.76 | Sağ | 73 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.77 | 19.78 | Sol | 10 | altı | çapraz başlangıcı | 19.78 sn dönüş başladı (okuma 10), 51° / 265 ms, keskin köşe |
| 19.80 | 19.81 | Sol | 11 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 19.95 | 19.96 | Sol | 9 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.99 | 20.00 | Sol | 15 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.55 | 20.55 | Sağ | 26 | altı | çapraz sonu | 20.55 sn dönüş başladı (okuma 26), 64° / 343 ms, keskin köşe |
| 20.57 | 20.58 | Sağ | 10 | altı | çapraz sonu | Yeni dönüş yok |
| 20.80 | 20.82 | Sağ | 28 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.85 | 20.86 | Sağ | 25 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 21.19 | 21.20 | Sağ | 10 | altı | sağ üst yuvarlak köşe | 21.20 sn dönüş başladı (okuma 10), 94° / 424 ms |
| 21.22 | 21.22 | Sağ | 39 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 21.67 | 21.67 | Sol | 31 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.69 | 21.73 | Sol | 19 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.75 | 21.81 | Sol | 59 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 22.40 | 22.40 | Sol | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.41 | 22.41 | Sağ | 51 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.44 | 22.44 | Sağ | 62 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.93 | 22.93 | Sol | 55 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.94 | 22.95 | Sağ | 11 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.97 | 22.97 | Sağ | 55 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 23.00 | 23.02 | Sağ | 60 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 23.15 | 23.21 | Sağ | 9 | altı | kesikli bölümün alt köşesi | 23.19 sn dönüş başladı (okuma 23), 0° / 5 ms |
| 23.15 | 23.23 | Sol | 8 | altı | kesikli bölüm sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.4, 13 X 3.4, 14 R90S 3.8, 15 R90S 4.5, 16 R90S 5.1, 17 X 5.9, 18 L90S 6.2, 19 R90S 7.0, 20 R90C 8.0, 21 R90C 8.6, 22 L90C 9.2, 23 X 10.1, 24 R90C 10.4, 25 R90C 11.2, 26 R90C 11.8, 27 X 12.6, 28 R90S 13.1, 29 R45S 13.8, 30 L90S 14.8, 31 R90S 15.5, 32 L90S 16.2, 33 R45S 17.0, 34 R90S 17.2, 1 R90S 18.4, 2 L90S 19.1, 3 L60S 19.8, 4 R60S 20.6, 5 R90C 21.2, 6 GAP 21.7, 7 R90C 22.4

Gorseller:
- docs/analiz/kuzeyking_pil8000_cw_kosu1/2026-11-28-kuzeyking-pil8000-cw-kosu1_kart.png
- docs/analiz/kuzeyking_pil8000_cw_kosu1/2026-11-28-kuzeyking-pil8000-cw-kosu1_donusler.png
- docs/analiz/kuzeyking_pil8000_cw_kosu1/2026-11-28-kuzeyking-pil8000-cw-kosu1_genel.png
- docs/analiz/kuzeyking_pil8000_cw_kosu1/2026-11-28-kuzeyking-pil8000-cw-kosu1_yon.png
- docs/analiz/kuzeyking_pil8000_cw_kosu1/2026-11-28-kuzeyking-pil8000-cw-kosu1_olay1.png
