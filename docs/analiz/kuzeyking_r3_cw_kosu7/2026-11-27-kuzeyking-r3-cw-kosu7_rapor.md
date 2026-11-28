# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu7

Kaynak: YOGUN bellek kaydi (2431 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 26.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 13346 / 14096 mm ilerledi).
Son durum: DUR. Donus 34 (kose 30, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 3, TERS 0), donuslerde toplam 10.2 sn. Ani teker komut degisimi 134 (5.0/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (25.47 - 26.41 sn)
Yer: rota 13400 mm: onceki eleman 9 L90C (464 mm geride), sonraki 11 R90C (1208 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -58 ms robotun SAGINDA 9 mm, -47 ms robotun SAGINDA 15 mm, -35 ms robotun SAGINDA 8 mm, -23 ms robotun SAGINDA 12 mm, -12 ms robotun SAGINDA 13 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -116 ms T        D/C/E/F  85  77  76  71  komut    0/1000  yon  -1016 rota  -1002 hata  -15  rota 13400 mm
    -105 ms T        D/C/E/F  81  62  79  77  komut    0/1000  yon  -1018 rota  -1002 hata  -16  rota 13400 mm
     -92 ms T        D/C/E/F  91  48  78  76  komut  745/ 934  yon  -1019 rota  -1002 hata  -17  rota 13400 mm
     -81 ms T        D/C/E/F  85  52  77  71  komut  918/ 861  yon  -1019 rota  -1001 hata  -18  rota 13400 mm
     -69 ms T        D/C/E/F  84  57  72  66  komut 1000/ 829  yon  -1018 rota  -1001 hata  -17  rota 13400 mm
     -58 ms T        D/C/E/F  86  59  71  71  komut 1000/ 886  yon  -1017 rota  -1001 hata  -16  rota 13400 mm
     -47 ms T        D/C/E/F  90  61  72  69  komut 1000/ 888  yon  -1017 rota  -1001 hata  -15  rota 13400 mm
     -35 ms T        D/C/E/F  84  62  72  71  komut 1000/ 948  yon  -1016 rota  -1001 hata  -15  rota 13400 mm
     -23 ms T        D/C/E/F  84  68  70  69  komut 1000/ 923  yon  -1016 rota  -1001 hata  -14  rota 13400 mm
     -12 ms T        D/C/E/F  82  72  68  68  komut 1000/ 937  yon  -1016 rota  -1001 hata  -14  rota 13400 mm
      +0 ms T        D/C/E/F  80  73  70  66  komut  990/ 969  yon  -1016 rota  -1001 hata  -14  rota 13400 mm
     +13 ms T        D/C/E/F  86  78  79  84  komut  957/1000  yon  -1016 rota  -1001 hata  -15  rota 13400 mm
     +25 ms T        D/C/E/F 100  89  90  85  komut  959/1000  yon  -1016 rota  -1001 hata  -15  rota 13400 mm
     +36 ms T        D/C/E/F  95  87  86  81  komut  926/1000  yon  -1017 rota  -1001 hata  -15  rota 13400 mm
     +47 ms T        D/C/E/F  97  84  82  83  komut 1000/ 873  yon  -1017 rota  -1002 hata  -15  rota 13400 mm
     +60 ms T        D/C/E/F 100  85  78  64  komut 1000/ 516  yon  -1016 rota  -1002 hata  -14  rota 13400 mm
     +70 ms T        D/C/E/F 100  83  78  68  komut 1000/ 512  yon  -1013 rota  -1002 hata  -12  rota 13400 mm
     +83 ms T        D/C/E/F 100  89  86  86  komut 1000/ 641  yon  -1010 rota  -1001 hata   -8  rota 13400 mm
     +93 ms T        D/C/E/F 100  89  90  84  komut 1000/ 777  yon  -1007 rota  -1001 hata   -6  rota 13400 mm
    +106 ms T        D/C/E/F  99  93  90  76  komut 1000/ 739  yon  -1006 rota  -1001 hata   -4  rota 13400 mm
    +118 ms T        D/C/E/F 100  97  97  86  komut 1000/ 889  yon  -1004 rota  -1001 hata   -3  rota 13400 mm
    +128 ms T        D/C/E/F  94  94  93  84  komut  947/1000  yon  -1004 rota  -1001 hata   -2  rota 13400 mm
    +151 ms T        D/C/E/F  77  73  77  56  komut  963/ 996  yon  -1004 rota  -1001 hata   -2  rota 13400 mm
    +163 ms T        D/C/E/F  63  61  62  48  komut 1000/ 935  yon  -1004 rota  -1001 hata   -3  rota 13400 mm
    +175 ms T        D/C/E/F  65  71  70  51  komut  907/1000  yon  -1004 rota  -1001 hata   -3  rota 13400 mm
    +187 ms SOL_BAS  D/C/E/F  30  80  79  71  komut -1000/1000  yon  -1005 rota  -1002 hata   -3  rota 13400 mm
    +198 ms SOL      D/C/E/F  43  80  81  60  komut -1000/1000  yon  -1005 rota  -1001 hata   -3  rota 13400 mm
    +209 ms SOL      D/C/E/F 100  76  67  54  komut -1000/1000  yon  -1005 rota  -1001 hata   -3  rota 13400 mm
    +220 ms SOL      D/C/E/F 100  99 100  72  komut -1000/1000  yon  -1005 rota  -1002 hata   -3  rota 13400 mm
    +230 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon  -1004 rota  -1001 hata   -3  rota 13400 mm
    +237 ms SOL_BIT  D/C/E/F  89 100  60  29  komut  960/ 960  yon  -1004 rota  -1002 hata   -2  rota 13400 mm
    +250 ms T        D/C/E/F 100  97 100 100  komut 1000/ 742  yon  -1002 rota  -1001 hata   -1  rota 13400 mm
    +261 ms T        D/C/E/F 100  81  79 100  komut 1000/ 901  yon  -1001 rota  -1001 hata   +0  rota 13400 mm
    +272 ms T        D/C/E/F  68 100 100 100  komut 1000/ 939  yon  -1000 rota  -1001 hata   +2  rota 13400 mm
    +285 ms T        D/C/E/F 100 100 100 100  komut 1000/ 923  yon   -999 rota  -1001 hata   +2  rota 13400 mm
    +295 ms T        D/C/E/F 100 100 100 100  komut  899/1000  yon   -999 rota  -1001 hata   +3  rota 13400 mm
    +308 ms T        D/C/E/F 100  87  59  26  komut 1000/ 858  yon  -1000 rota  -1002 hata   +2  rota 13400 mm
    +320 ms T        D/C/E/F 100 100 100 100  komut  930/1000  yon  -1001 rota  -1001 hata   +0  rota 13400 mm
    +332 ms T        D/C/E/F 100 100 100 100  komut  787/1000  yon  -1002 rota  -1001 hata   -1  rota 13400 mm
    +344 ms T        D/C/E/F 100 100 100 100  komut  914/1000  yon  -1003 rota  -1002 hata   -1  rota 13400 mm
    +356 ms T        D/C/E/F 100 100 100 100  komut  934/1000  yon  -1004 rota  -1001 hata   -2  rota 13400 mm
    +369 ms T        D/C/E/F 100 100 100 100  komut  905/1000  yon  -1004 rota  -1001 hata   -3  rota 13400 mm
    +380 ms T        D/C/E/F 100 100  78  61  komut 1000/ 871  yon  -1005 rota  -1001 hata   -3  rota 13400 mm
    +391 ms T        D/C/E/F 100 100 100 100  komut  910/1000  yon  -1005 rota  -1001 hata   -4  rota 13400 mm
    +403 ms T        D/C/E/F 100 100 100 100  komut  736/1000  yon  -1007 rota  -1001 hata   -5  rota 13400 mm
    +415 ms T        D/C/E/F  69 100 100 100  komut  886/1000  yon  -1007 rota  -1001 hata   -6  rota 13400 mm
    +426 ms T        D/C/E/F  58 100 100 100  komut  793/1000  yon  -1008 rota  -1001 hata   -6  rota 13400 mm
    +435 ms SOL_BAS  D/C/E/F  23 100 100 100  komut -1000/1000  yon  -1008 rota  -1002 hata   -7  rota 13400 mm
    +445 ms SOL      D/C/E/F  27 100 100  80  komut -1000/1000  yon  -1008 rota  -1001 hata   -7  rota 13400 mm
    +455 ms SOL      D/C/E/F  67 100 100 100  komut -1000/1000  yon  -1008 rota  -1002 hata   -7  rota 13400 mm
    +465 ms SOL      D/C/E/F  82 100 100  49  komut -1000/1000  yon  -1008 rota  -1002 hata   -6  rota 13400 mm
    +470 ms SOL_BIT  D/C/E/F  82 100  53  49  komut  960/ 960  yon  -1008 rota  -1002 hata   -6  rota 13400 mm
    +480 ms T        D/C/E/F  92 100  42  54  komut 1000/ 474  yon  -1008 rota  -1002 hata   -6  rota 13400 mm
    +490 ms T        D/C/E/F  51 100  58  53  komut 1000/ 600  yon  -1007 rota  -1001 hata   -5  rota 13400 mm
    +502 ms T        D/C/E/F  18 100 100 100  komut  989/ 970  yon  -1005 rota  -1001 hata   -4  rota 13400 mm
    +514 ms T        D/C/E/F 100 100 100 100  komut 1000/ 869  yon  -1004 rota  -1001 hata   -3  rota 13400 mm
    +525 ms T        D/C/E/F 100 100 100 100  komut 1000/ 886  yon  -1002 rota  -1001 hata   -1  rota 13400 mm
    +536 ms T        D/C/E/F 100 100 100 100  komut 1000/ 891  yon  -1002 rota  -1001 hata   -0  rota 13400 mm
    +548 ms T        D/C/E/F 100 100 100 100  komut 1000/ 894  yon  -1001 rota  -1001 hata   +0  rota 13400 mm
    +559 ms T        D/C/E/F 100 100 100 100  komut  952/1000  yon  -1001 rota  -1001 hata   +1  rota 13400 mm
    +571 ms T        D/C/E/F 100 100  61  68  komut 1000/ 827  yon  -1001 rota  -1001 hata   +1  rota 13400 mm
    +584 ms T        D/C/E/F  93 100 100 100  komut  780/1000  yon  -1002 rota  -1001 hata   -0  rota 13400 mm
    +596 ms T        D/C/E/F 100 100 100 100  komut  923/1000  yon  -1003 rota  -1001 hata   -2  rota 13400 mm
    +609 ms T        D/C/E/F 100 100 100 100  komut  998/ 961  yon  -1003 rota  -1002 hata   -1  rota 13400 mm
    +614 ms SOL_BAS  D/C/E/F  21 100 100 100  komut -1000/1000  yon  -1003 rota  -1002 hata   -1  rota 13400 mm
    +624 ms SOL      D/C/E/F  26 100 100 100  komut -1000/1000  yon  -1002 rota  -1001 hata   -1  rota 13400 mm
    +634 ms SOL      D/C/E/F 100 100 100 100  komut -1000/1000  yon  -1002 rota  -1001 hata   -1  rota 13400 mm
    +644 ms SOL      D/C/E/F 100 100  52  78  komut -1000/1000  yon  -1002 rota  -1002 hata   -0  rota 13400 mm
    +655 ms SOL      D/C/E/F 100 100  89 100  komut    0/1000  yon  -1002 rota  -1001 hata   -0  rota 13400 mm
    +666 ms SOL      D/C/E/F 100 100  61  74  komut    0/1000  yon  -1001 rota  -1004 hata   +2  rota 13400 mm
    +676 ms SOL      D/C/E/F  78 100 100 100  komut    0/1000  yon  -1000 rota  -1003 hata   +3  rota 13400 mm
    +686 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -998 rota  -1003 hata   +5  rota 13400 mm
    +696 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -995 rota  -1001 hata   +6  rota 13400 mm
    +706 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -993 rota  -1001 hata   +8  rota 13400 mm
    +716 ms SOL      D/C/E/F 100 100 100  95  komut    0/1000  yon   -990 rota  -1000 hata  +10  rota 13400 mm
    +726 ms SOL      D/C/E/F 100  72 100 100  komut    0/1000  yon   -989 rota  -1001 hata  +11  rota 13400 mm
    +738 ms SOL      D/C/E/F 100  44 100  83  komut    0/1000  yon   -989 rota  -1001 hata  +13  rota 13400 mm
    +748 ms SOL      D/C/E/F 100  42 100 100  komut    0/1000  yon   -988 rota  -1001 hata  +13  rota 13400 mm
    +750 ms SOL      D/C/E/F 100  42 100 100  komut    0/1000  yon   -988 rota  -1001 hata  +13  rota 13400 mm
    +761 ms SOL_BIT  D/C/E/F 100  30 100 100  komut  530/1000  yon   -987 rota  -1001 hata  +14  rota 13400 mm
    +772 ms T        D/C/E/F 100  35 100 100  komut  642/1000  yon   -987 rota  -1001 hata  +15  rota 13400 mm
    +783 ms T        D/C/E/F 100  32 100 100  komut  844/1000  yon   -986 rota  -1001 hata  +15  rota 13400 mm
    +794 ms T        D/C/E/F 100  49 100 100  komut  858/1000  yon   -985 rota  -1001 hata  +16  rota 13400 mm
    +805 ms T        D/C/E/F 100 100 100 100  komut 1000/ 759  yon   -984 rota  -1001 hata  +17  rota 13400 mm
    +815 ms T        D/C/E/F 100  89 100 100  komut  955/1000  yon   -984 rota  -1001 hata  +18  rota 13400 mm
    +828 ms T        D/C/E/F 100 100 100 100  komut  937/1000  yon   -983 rota  -1001 hata  +18  rota 13400 mm
    +839 ms T        D/C/E/F 100 100 100 100  komut  970/ 989  yon   -984 rota  -1001 hata  +18  rota 13400 mm
    +850 ms T        D/C/E/F 100 100 100 100  komut  934/1000  yon   -984 rota  -1001 hata  +18  rota 13400 mm
    +862 ms T        D/C/E/F 100 100 100 100  komut 1000/ 911  yon   -984 rota  -1001 hata  +18  rota 13400 mm
    +874 ms T        D/C/E/F 100  94 100 100  komut 1000/ 926  yon   -983 rota  -1001 hata  +18  rota 13400 mm
    +885 ms T        D/C/E/F 100 100 100 100  komut  998/ 961  yon   -983 rota  -1001 hata  +18  rota 13400 mm
    +895 ms T        D/C/E/F 100 100 100 100  komut  990/ 969  yon   -983 rota  -1001 hata  +18  rota 13400 mm
    +907 ms T        D/C/E/F 100 100 100 100  komut 1000/ 946  yon   -983 rota  -1001 hata  +18  rota 13400 mm
    +929 ms T        D/C/E/F 100 100 100 100  komut  965/ 994  yon   -983 rota  -1001 hata  +19  rota 13400 mm
    +939 ms T        D/C/E/F 100 100 100 100  komut 1000/ 922  yon   -983 rota  -1001 hata  +19  rota 13400 mm
    +950 ms T        D/C/E/F 100 100 100 100  komut 1000/ 932  yon   -982 rota  -1001 hata  +19  rota 13400 mm
    +961 ms T        D/C/E/F 100 100 100 100  komut  957/1000  yon   -982 rota  -1001 hata  +19  rota 13400 mm
    +973 ms T        D/C/E/F 100 100 100 100  komut  943/1000  yon   -982 rota  -1001 hata  +19  rota 13400 mm
    +984 ms T        D/C/E/F 100 100 100 100  komut  898/1000  yon   -983 rota  -1001 hata  +18  rota 13400 mm
```

## Kavsaklar
- eleman 13 X, 2.8 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 5.4 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 23 X, 9.8 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 27 X, 12.1 sn: K algisi VAR, donus -, yon degisimi -2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  724 | 11.5 /  2.9 |  5.2 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  723 |  4.2 /  1.0 |  0.0 | 2 |  94% | 0
13 X     -> 14 R90S  |  288 |  754 |  1.3 /  0.4 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  705 |  4.2 /  1.1 |  0.0 | 1 |  87% | 1
18 L90S  -> 19 R90S  |  340 |  711 |  2.6 /  0.9 |  0.0 | 2 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  674 | 24.2 /  7.5 |  2.7 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 |  738 |  1.3 /  0.4 |  0.0 | 1 |  89% | 0
23 X     -> 24 R90C  |  280 |  764 |  1.8 /  0.7 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  766 |  2.2 /  0.8 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  725 |  4.5 /  1.8 |  5.1 | 3 |  96% | 1
30 L90S  -> 31 R90S  |  316 |  608 | 10.9 /  2.3 |  6.3 | 3 |  64% | 1
31 R90S  -> 32 L90S  |  316 |  703 |  5.9 /  1.8 |  0.0 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  700 |  4.4 /  1.6 |  5.2 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  735 |  7.0 /  2.0 |  2.1 | 5 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  653 |  7.6 /  2.4 |  0.0 | 2 |  94% | 1
 3 L60S  ->  4 R60S  |  396 |  708 |  7.5 /  2.8 |  4.4 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  727 |  2.8 /  0.8 |  3.1 | 2 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  758 |  0.7 /  0.2 |  0.0 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.72 | SAG |  -61 |  272 | 11 R90C (+8) | kose | 92/80/88/28
  1.91 | SAG |  -87 |  411 | 12 R90S (-54) | kose | 89/82/58/23
  3.22 | SAG |  -90 |  424 | 14 R90S (-54) | kose | 90/78/69/7
  3.94 | SAG |  -92 |  426 | 15 R90S (-69) | kose | 88/76/52/7
  4.65 | SAG |  -88 |  402 | 16 R90S (-76) | kose | 88/80/59/16
  5.34 | SOL |   +0 |    4 | 17 X (-134) | kavsakta | 10/82/81/39
  5.75 | SOL |  +84 |  384 | 18 L90S (-24) | kose | 2/72/76/87
  6.56 | SAG |  -97 |  436 | 19 R90S (-48) | kose | 92/83/63/0
  7.68 | SAG |  -74 |  341 | 20 R90C (-10) | kose | 89/80/68/12
  8.27 | SAG |  -71 |  303 | 21 R90C (-15) | kose | 91/85/73/31
  8.91 | SOL |  +63 |  282 | 22 L90C (-21) | kose | 8/38/98/90
 10.10 | SAG |  -70 |  320 | 24 R90C (-15) | kose | 91/81/83/12
 10.82 | SAG |  -71 |  311 | 25 R90C (-4) | kose | 91/91/46/21
 11.49 | SAG |  -74 |  327 | 26 R90C (-2) | kose | 88/83/64/10
 12.65 | SAG |  -92 |  433 | 28 R90S (-31) | kose | 91/83/47/11
 13.47 | SAG |  -44 |  229 | 29 R45S (+4) | kose | 88/80/69/33
 14.17 | SOL | +105 |  464 | 30 L90S (-64) | kose | 21/80/81/89
 14.95 | SAG |  -91 |  413 | 31 R90S (-136) | kose | 90/63/37/2
 15.74 | SOL |  +86 |  380 | 32 L90S (-42) | kose | 0/74/74/85
 16.57 | SAG | -132 |  527 | 33 R45S (-42) | kose | 88/79/40/32
 17.90 | SAG |  -91 |  418 | 1 R90S (-53) | kose | 89/79/43/11
 18.63 | SOL |  +83 |  382 | 2 L90S (-84) | kose | 0/54/82/88
 19.43 | SOL |  +46 |  230 | 3 L60S (-26) | kose | 5/63/84/88
 20.20 | SAG |  -48 |  227 | 4 R60S (-29) | kose | 92/92/30/20
 20.73 | SAG | -108 |  431 | 5 R90C (-5) | kose | 89/91/88/24
 21.88 | SAG |  -36 |  210 | 7 R90C (-127) | kose | 95/83/87/20
 22.25 | SAG |  -47 |  230 | 7 R90C (+68) | kose | 92/89/58/31
 23.34 | SOL |  +69 |  303 | 8 L90C (-12) | kose | 25/31/87/92
 24.01 | SOL |  +69 |  308 | 9 L90C (-28) | kose | 21/30/90/91
 25.20 | SAG |  -19 |  127 | 10 R90C (-1) | kose | 84/80/75/12
 25.66 | SOL |   +1 |   50 | 10 R90C (+32) | ters_kipirti | 30/80/79/71
 25.91 | SOL |   +0 |   35 | 10 R90C (+32) | ters_kipirti | 23/100/100/100
 26.08 | SOL |  +16 |  147 | 10 R90C (+32) | ters_kipirti | 21/100/100/100
 26.53 | SAG |   -1 |   18 | 10 R90C (+32) | kose | 78/86/75/32

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.72 | Sağ | 28 | 88 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.91 | Sağ | 23 | 58 | Yay | sağ kare girişi |
| 3 | 3.22 | Sağ | 7 | 69 | Yay | sağ kare 1. köşe |
| 4 | 3.94 | Sağ | 7 | 52 | Yay | sağ kare 2. köşe |
| 5 | 4.65 | Sağ | 16 | 59 | Yay | sağ kare 3. köşe |
| 6 | 5.34 | Sol | 10 | 82 | Yay | sağ kare kavşağı (2. geçiş) |
| 7 | 5.75 | Sol | 2 | 72 | Yay | kare çıkışı |
| 8 | 6.56 | Sağ | 0 | 63 | Yay | alt basamak |
| 9 | 7.68 | Sağ | 12 | 68 | Yay | sol alt yuvarlak köşe |
| 10 | 8.27 | Sağ | 31 | 73 | Yay | sol alt yuvarlak köşe 2 |
| 11 | 8.91 | Sol | 8 | 38 | Keskin | yuvarlak kare girişi |
| 12 | 10.10 | Sağ | 12 | 83 | Yay | yuvarlak kare 1. köşe |
| 13 | 10.82 | Sağ | 21 | 46 | Keskin | yuvarlak kare 2. köşe |
| 14 | 11.49 | Sağ | 10 | 64 | Yay | yuvarlak kare 3. köşe |
| 15 | 12.65 | Sağ | 11 | 47 | Keskin | sol kenar köşesi |
| 16 | 13.47 | Sağ | 33 | 69 | Yay | zikzak girişi |
| 17 | 14.17 | Sol | 21 | 80 | Yay | zikzak 1. köşe |
| 18 | 14.95 | Sağ | 2 | 37 | Keskin | zikzak 2. köşe |
| 19 | 15.74 | Sol | 0 | 74 | Yay | zikzak 3. köşe |
| 20 | 16.57 | Sağ | 32 | 40 | Keskin | zikzak çıkışı |
| 21 | 17.90 | Sağ | 11 | 43 | Keskin | üst kenar sonu köşesi |
| 22 | 18.63 | Sol | 0 | 54 | Yay | iç basamak |
| 23 | 19.43 | Sol | 5 | 63 | Yay | çapraz başlangıcı |
| 24 | 20.20 | Sağ | 20 | 30 | Keskin | çapraz sonu |
| 25 | 20.73 | Sağ | 24 | 88 | Yay | sağ üst yuvarlak köşe |
| 26 | 21.88 | Sağ | 20 | 87 | Yay | kesikli bölümün alt köşesi |
| 27 | 22.25 | Sağ | 31 | 58 | Yay | kesikli bölümün alt köşesi |
| 28 | 23.34 | Sol | 25 | 31 | Keskin | S viraj 1 |
| 29 | 24.01 | Sol | 21 | 30 | Keskin | S viraj 2 |
| 30 | 25.20 | Sağ | 12 | 75 | Yay | S viraj sonu |
| 31 | 25.66 | Sol | 30 | 80 | Yay | S viraj sonu |
| 32 | 25.91 | Sol | 23 | 100 | Yay | S viraj sonu |
| 33 | 26.08 | Sol | 21 | 100 | Yay | S viraj sonu |
| 34 | 26.53 | Sağ | 32 | 75 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 51 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.09 | 0.14 | Sol | 50 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.65 | 0.68 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.72 | 0.72 | Sağ | 28 | altı | sağ alt yuvarlak köşe | 0.72 sn dönüş başladı (okuma 28), 61° / 272 ms |
| 0.76 | 0.77 | Sağ | 29 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.92 | 0.93 | Sağ | 31 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.94 | 0.95 | Sağ | 8 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.91 | 1.91 | Sağ | 23 | altı | sağ kare girişi | 1.91 sn dönüş başladı (okuma 23), 87° / 411 ms, keskin köşe |
| 1.93 | 1.93 | Sağ | 32 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.25 | 2.25 | Sağ | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.27 | 2.27 | Sağ | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.69 | 2.71 | Sağ | 54 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.75 | 2.75 | Sağ | 49 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.75 | 2.75 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.77 | 2.77 | Sol | 22 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 2.77 | 2.78 | Sağ | 16 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.21 | 3.21 | Sağ | 63 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.24 | 3.24 | Sağ | 55 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.56 | 3.58 | Sağ | 16 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.60 | 3.60 | Sağ | 27 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.94 | 3.94 | Sağ | 63 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 3.96 | 3.96 | Sağ | 53 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.30 | 4.30 | Sağ | 13 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.32 | 4.32 | Sağ | 35 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.64 | 4.65 | Sağ | 16 | altı | sağ kare 3. köşe | 4.65 sn dönüş başladı (okuma 16), 88° / 402 ms, keskin köşe |
| 4.67 | 4.67 | Sağ | 48 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.98 | 4.98 | Sağ | 32 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.00 | 5.00 | Sağ | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.26 | 5.28 | Sol | 71 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.33 | 5.34 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | 5.34 sn dönüş başladı (okuma 10), 0° / 4 ms |
| 5.34 | 5.34 | Sağ | 39 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.36 | 5.36 | Sol | 42 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.36 | 5.38 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.74 | 5.74 | Sol | 45 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 5.76 | 5.77 | Sol | 10 | altı | kare çıkışı | Yeni dönüş yok |
| 6.07 | 6.08 | Sol | 19 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.10 | 6.10 | Sol | 17 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.55 | 6.55 | Sağ | 41 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 6.58 | 6.58 | Sağ | 61 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 6.92 | 6.92 | Sağ | 37 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.95 | 6.95 | Sağ | 57 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.66 | 7.68 | Sağ | 12 | altı | sol alt yuvarlak köşe | 7.68 sn dönüş başladı (okuma 12), 74° / 341 ms |
| 7.71 | 7.74 | Sağ | 27 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 7.94 | 7.95 | Sağ | 14 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.99 | 7.99 | Sağ | 47 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.22 | 8.22 | Sağ | 63 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.26 | 8.27 | Sağ | 31 | altı | sol alt yuvarlak köşe 2 | 8.27 sn dönüş başladı (okuma 31), 71° / 303 ms |
| 8.30 | 8.31 | Sağ | 17 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.48 | 8.49 | Sağ | 30 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.53 | 8.54 | Sağ | 30 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.87 | 8.87 | Sol | 72 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 8.91 | 8.91 | Sol | 8 | altı | yuvarlak kare girişi | 8.91 sn dönüş başladı (okuma 8), 63° / 282 ms |
| 8.93 | 8.94 | Sol | 19 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.12 | 9.12 | Sol | 17 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.15 | 9.15 | Sol | 36 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.56 | 9.56 | Sağ | 25 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.57 | 9.58 | Sol | 13 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.58 | 9.58 | Sağ | 41 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.04 | 10.05 | Sağ | 60 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.09 | 10.10 | Sağ | 12 | altı | yuvarlak kare 1. köşe | 10.10 sn dönüş başladı (okuma 12), 70° / 320 ms |
| 10.12 | 10.13 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.17 | 10.17 | Sol | 69 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.33 | 10.34 | Sağ | 23 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.37 | 10.38 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.57 | 10.57 | Sağ | 74 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.82 | 10.82 | Sağ | 21 | altı | yuvarlak kare 2. köşe | 10.82 sn dönüş başladı (okuma 21), 71° / 311 ms |
| 10.85 | 10.86 | Sağ | 9 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.86 | 10.88 | Sol | 64 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.07 | 11.07 | Sağ | 40 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.49 | 11.49 | Sağ | 10 | altı | yuvarlak kare 3. köşe | 11.49 sn dönüş başladı (okuma 10), 74° / 327 ms |
| 11.52 | 11.53 | Sağ | 30 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.74 | 11.75 | Sağ | 15 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.77 | 11.77 | Sağ | 55 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.19 | 12.20 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.21 | 12.22 | Sol | 8 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.22 | 12.22 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.65 | 12.65 | Sağ | 11 | altı | sol kenar köşesi | 12.65 sn dönüş başladı (okuma 11), 92° / 433 ms, keskin köşe |
| 12.67 | 12.67 | Sağ | 40 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.01 | 13.02 | Sağ | 16 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.04 | 13.05 | Sağ | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.23 | 13.23 | Sağ | 71 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.23 | 13.23 | Sol | 73 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.40 | 13.41 | Sağ | 66 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.47 | 13.47 | Sağ | 33 | altı | zikzak girişi | 13.47 sn dönüş başladı (okuma 33), 44° / 229 ms, keskin köşe |
| 13.50 | 13.60 | Sağ | 16 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.51 | 13.63 | Sol | 64 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.64 | 13.64 | Sağ | 27 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.69 | 13.69 | Sağ | 67 | üstü veya eşit | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.85 | 13.85 | Sağ | 73 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.09 | 14.11 | Sol | 61 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.17 | 14.17 | Sol | 21 | altı | zikzak 1. köşe | 14.17 sn dönüş başladı (okuma 21), 105° / 464 ms, keskin köşe |
| 14.20 | 14.20 | Sol | 33 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.57 | 14.57 | Sol | 33 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.59 | 14.60 | Sol | 10 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.94 | 14.94 | Sağ | 48 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.96 | 14.97 | Sağ | 15 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 15.07 | 15.10 | Sol | 59 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.28 | 15.28 | Sağ | 33 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.30 | 15.31 | Sağ | 12 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.67 | 15.69 | Sol | 59 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.74 | 15.74 | Sol | 46 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.76 | 15.77 | Sol | 10 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.05 | 16.06 | Sol | 10 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.08 | 16.08 | Sol | 30 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.57 | 16.57 | Sağ | 32 | altı | zikzak çıkışı | 16.57 sn dönüş başladı (okuma 32), 132° / 527 ms, keskin köşe |
| 16.61 | 16.62 | Sağ | 28 | altı | zikzak çıkışı | Yeni dönüş yok |
| 17.02 | 17.03 | Sağ | 19 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.05 | 17.06 | Sağ | 8 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.25 | 17.26 | Sağ | 68 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 17.26 | 17.26 | Sol | 71 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 17.86 | 17.88 | Sağ | 64 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.90 | 17.90 | Sağ | 11 | altı | üst kenar sonu köşesi | 17.90 sn dönüş başladı (okuma 11), 91° / 418 ms, keskin köşe |
| 17.92 | 17.92 | Sağ | 34 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.24 | 18.24 | Sağ | 41 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.27 | 18.27 | Sağ | 53 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.64 | 18.65 | Sol | 12 | altı | iç basamak | Yeni dönüş yok |
| 18.95 | 18.95 | Sol | 25 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.98 | 18.98 | Sol | 48 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.41 | 19.41 | Sağ | 68 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.43 | 19.43 | Sol | 49 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.45 | 19.47 | Sol | 11 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 19.57 | 19.58 | Sol | 27 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.62 | 19.62 | Sol | 37 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.20 | 20.20 | Sağ | 20 | altı | çapraz sonu | 20.20 sn dönüş başladı (okuma 20), 48° / 227 ms, keskin köşe |
| 20.22 | 20.23 | Sağ | 17 | altı | çapraz sonu | Yeni dönüş yok |
| 20.34 | 20.35 | Sağ | 18 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.37 | 20.39 | Sağ | 10 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.63 | 20.65 | Sağ | 62 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.72 | 20.73 | Sağ | 24 | altı | sağ üst yuvarlak köşe | 20.73 sn dönüş başladı (okuma 24), 108° / 431 ms |
| 20.76 | 20.76 | Sağ | 47 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 21.14 | 21.14 | Sol | 49 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.16 | 21.16 | Sol | 26 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.38 | 21.38 | Sol | 50 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.41 | 21.41 | Sol | 36 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.52 | 21.56 | Sağ | 60 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 21.85 | 21.88 | Sağ | 20 | altı | kesikli bölümün alt köşesi | 21.88 sn dönüş başladı (okuma 20), 36° / 210 ms |
| 21.95 | 21.96 | Sağ | 9 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 22.01 | 22.04 | Sağ | 9 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 22.25 | 22.25 | Sağ | 31 | altı | kesikli bölümün alt köşesi | 22.25 sn dönüş başladı (okuma 31), 47° / 230 ms |
| 22.28 | 22.30 | Sağ | 14 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.36 | 22.39 | Sağ | 11 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.43 | 22.43 | Sağ | 44 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.61 | 22.64 | Sağ | 67 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 23.28 | 23.29 | Sol | 71 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.34 | 23.34 | Sol | 25 | altı | S viraj 1 | 23.34 sn dönüş başladı (okuma 25), 69° / 303 ms |
| 23.36 | 23.37 | Sol | 16 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 23.56 | 23.57 | Sol | 33 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 23.61 | 23.61 | Sol | 71 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.94 | 23.95 | Sol | 66 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 24.01 | 24.01 | Sol | 21 | altı | S viraj 2 | 24.01 sn dönüş başladı (okuma 21), 69° / 308 ms |
| 24.04 | 24.04 | Sol | 44 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 24.09 | 24.09 | Sağ | 59 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.24 | 24.25 | Sol | 26 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 24.28 | 24.28 | Sol | 33 | altı | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 25.20 | 25.20 | Sağ | 12 | altı | S viraj sonu | 25.20 sn dönüş başladı (okuma 12), 19° / 127 ms |
| 25.23 | 25.23 | Sağ | 28 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.35 | 25.35 | Sağ | 71 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.39 | 25.47 | Sağ | 66 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.53 | 25.54 | Sağ | 64 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.62 | 25.69 | Sağ | 48 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.63 | 25.67 | Sol | 30 | altı | S viraj sonu | 25.66 sn dönüş başladı (okuma 30), 1° / 50 ms |
| 25.71 | 25.71 | Sağ | 29 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.74 | 25.74 | Sol | 68 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.78 | 25.78 | Sağ | 26 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.85 | 25.85 | Sağ | 61 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.89 | 25.93 | Sol | 23 | altı | S viraj sonu | 25.91 sn dönüş başladı (okuma 23), 0° / 35 ms |
| 25.93 | 25.96 | Sağ | 49 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 25.96 | 25.97 | Sol | 18 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.04 | 26.04 | Sağ | 68 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.08 | 26.09 | Sol | 21 | altı | S viraj sonu | 26.08 sn dönüş başladı (okuma 21), 16° / 147 ms |
| 26.14 | 26.14 | Sağ | 74 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.53 | 26.54 | Sağ | 9 | altı | S viraj sonu | 26.53 sn dönüş başladı (okuma 32), 1° / 18 ms |
| 26.54 | 26.56 | Sol | 14 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.7, 12 R90S 2.0, 13 X 2.9, 14 R90S 3.3, 15 R90S 4.1, 16 R90S 4.8, 17 X 5.5, 18 L90S 5.8, 19 R90S 6.7, 20 R90C 7.7, 21 R90C 8.3, 22 L90C 8.9, 23 X 9.8, 24 R90C 10.1, 25 R90C 10.8, 26 R90C 11.5, 27 X 12.2, 28 R90S 12.7, 29 R45S 13.4, 30 L90S 14.3, 31 R90S 15.1, 32 L90S 15.8, 33 R45S 16.7, 34 R90S 16.9, 1 R90S 18.0, 2 L90S 18.7, 3 L60S 19.5, 4 R60S 20.3, 5 R90C 20.7, 6 GAP 21.2, 7 R90C 22.0, 8 L90C 23.4, 9 L90C 24.1, 10 R90C 25.2

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu7/2026-11-27-kuzeyking-r3-cw-kosu7_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu7/2026-11-27-kuzeyking-r3-cw-kosu7_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu7/2026-11-27-kuzeyking-r3-cw-kosu7_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu7/2026-11-27-kuzeyking-r3-cw-kosu7_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu7/2026-11-27-kuzeyking-r3-cw-kosu7_olay1.png
