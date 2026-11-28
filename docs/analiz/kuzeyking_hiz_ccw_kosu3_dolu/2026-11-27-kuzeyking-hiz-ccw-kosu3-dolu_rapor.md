# Kosu analizi: 2026-11-27-kuzeyking-hiz-ccw-kosu3-dolu

Kaynak: YOGUN bellek kaydi (794 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 91, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.4 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 4640 / 14096 mm ilerledi).
Son durum: DUR. Donus 11 (kose 9, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 3.0 sn. Ani teker komut degisimi 49 (5.5/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (6.48 - 7.62 sn)
Yer: rota 4056 mm: onceki eleman 4 L60S (424 mm geride), sonraki 2 R90S (252 mm ileride)
- 300 mm robot yolunda rota 16 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -125 ms robotun SAGINDA 44 mm, -115 ms robotun SAGINDA 39 mm, -105 ms robotun SAGINDA 17 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms SAG      D/C/E/F  98  84  86  85  komut 1000/-1000  yon   +146 rota   +149 hata   -2  rota  4014 mm
     -95 ms SAG      D/C/E/F  93  84  85  92  komut 1000/-1000  yon   +145 rota   +148 hata   -3  rota  4020 mm
     -85 ms SAG      D/C/E/F  96  85  87  89  komut 1000/   0  yon   +145 rota   +148 hata   -3  rota  4022 mm
     -75 ms SAG      D/C/E/F  95  89  90  98  komut 1000/   0  yon   +143 rota   +147 hata   -3  rota  4026 mm
     -64 ms SAG      D/C/E/F  98  89  90  94  komut 1000/   0  yon   +142 rota   +145 hata   -3  rota  4033 mm
     -53 ms SAG      D/C/E/F  97  93  93  97  komut 1000/   0  yon   +140 rota   +143 hata   -3  rota  4036 mm
     -43 ms SAG      D/C/E/F  94  95  91  94  komut 1000/   0  yon   +138 rota   +141 hata   -2  rota  4041 mm
     -31 ms SAG      D/C/E/F  97  97  93 100  komut 1000/   0  yon   +136 rota   +137 hata   -1  rota  4046 mm
     -20 ms SAG      D/C/E/F  95  97  94  94  komut 1000/   0  yon   +134 rota   +133 hata   +1  rota  4050 mm
     -10 ms SAG      D/C/E/F  97  99  97  93  komut 1000/   0  yon   +132 rota   +128 hata   +4  rota  4055 mm
      +0 ms SAG      D/C/E/F 100 100  97  99  komut 1000/   0  yon   +129 rota   +127 hata   +2  rota  4056 mm
     +12 ms SAG      D/C/E/F  96  98  96  91  komut 1000/   0  yon   +127 rota   +127 hata   -0  rota  4056 mm
     +22 ms SAG      D/C/E/F  94  98 100 100  komut 1000/   0  yon   +124 rota   +127 hata   -2  rota  4056 mm
     +32 ms SAG      D/C/E/F 100 100  98  95  komut 1000/   0  yon   +122 rota   +123 hata   -1  rota  4060 mm
     +43 ms SAG      D/C/E/F  96  98  98  90  komut 1000/   0  yon   +119 rota   +118 hata   +1  rota  4063 mm
     +55 ms SAG      D/C/E/F  98 100 100  91  komut 1000/   0  yon   +116 rota   +118 hata   -1  rota  4064 mm
     +67 ms SAG      D/C/E/F  96  98 100  76  komut 1000/   0  yon   +113 rota   +116 hata   -3  rota  4065 mm
     +78 ms SAG      D/C/E/F  97  99 100  36  komut 1000/   0  yon   +110 rota   +112 hata   -2  rota  4069 mm
     +88 ms SAG      D/C/E/F  98  96  99   0  komut 1000/   0  yon   +107 rota   +108 hata   -1  rota  4072 mm
     +98 ms SAG      D/C/E/F  96  96 100   0  komut 1000/   0  yon   +104 rota   +108 hata   -4  rota  4072 mm
    +109 ms SAG      D/C/E/F  96  95  98  31  komut 1000/   0  yon   +101 rota   +108 hata   -7  rota  4072 mm
    +120 ms SAG      D/C/E/F  97  96 100  86  komut 1000/   0  yon    +98 rota   +108 hata  -11  rota  4072 mm
    +130 ms SAG      D/C/E/F  96  94  97  97  komut 1000/   0  yon    +95 rota   +108 hata  -13  rota  4072 mm
    +141 ms SAG      D/C/E/F  95  93  82  96  komut 1000/   0  yon    +92 rota   +108 hata  -16  rota  4072 mm
    +146 ms SAG      D/C/E/F  95  92  26  97  komut 1000/   0  yon    +90 rota   +108 hata  -18  rota  4072 mm
    +159 ms SAG_BIT  D/C/E/F  96  86   0  94  komut  250/1000  yon    +86 rota   +108 hata  -22  rota  4072 mm
    +170 ms T        D/C/E/F  91  89  22  92  komut  250/1000  yon    +82 rota   +108 hata  -25  rota  4072 mm
    +180 ms T        D/C/E/F  90  83  77  93  komut  250/1000  yon    +79 rota   +108 hata  -28  rota  4072 mm
    +192 ms T        D/C/E/F  93  34  94  92  komut  426/1000  yon    +76 rota   +108 hata  -31  rota  4072 mm
    +203 ms T        D/C/E/F  94   0  93  92  komut  400/1000  yon    +74 rota   +108 hata  -33  rota  4072 mm
    +214 ms T        D/C/E/F  97  21  95  92  komut  589/1000  yon    +73 rota   +108 hata  -34  rota  4072 mm
    +225 ms T        D/C/E/F  94  46  93  94  komut  802/1000  yon    +73 rota   +108 hata  -35  rota  4072 mm
    +237 ms T        D/C/E/F  93  60  91  89  komut  986/1000  yon    +73 rota   +108 hata  -35  rota  4072 mm
    +249 ms T        D/C/E/F  99  67  88  87  komut 1000/ 990  yon    +73 rota   +108 hata  -34  rota  4072 mm
    +261 ms T        D/C/E/F  99  70  88  93  komut 1000/ 928  yon    +74 rota   +108 hata  -34  rota  4072 mm
    +273 ms T        D/C/E/F  96  67  86  87  komut  975/1000  yon    +75 rota   +108 hata  -33  rota  4072 mm
    +285 ms T        D/C/E/F  87  63  85  90  komut  933/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +297 ms T        D/C/E/F  89  69  82  87  komut  957/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +309 ms T        D/C/E/F  91  76  87  95  komut  990/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +320 ms T        D/C/E/F  98  83  85  88  komut 1000/ 981  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +333 ms T        D/C/E/F  95  84  86  95  komut  993/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +344 ms T        D/C/E/F  87  84  86  93  komut 1000/ 999  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +354 ms T        D/C/E/F  80  86  86  91  komut  976/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +364 ms T        D/C/E/F  62  85  87  94  komut  760/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +376 ms T        D/C/E/F  46  86  87  94  komut  568/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +388 ms T        D/C/E/F  31  89  89  97  komut  388/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +393 ms SOL_BAS  D/C/E/F  17  90  89  94  komut -1000/1000  yon    +76 rota   +108 hata  -32  rota  4072 mm
    +403 ms SOL      D/C/E/F   4  87  86  91  komut -1000/1000  yon    +76 rota   +108 hata  -31  rota  4072 mm
    +413 ms SOL      D/C/E/F   0  89  86  91  komut -1000/1000  yon    +77 rota   +108 hata  -31  rota  4072 mm
    +423 ms SOL      D/C/E/F   0  89  87  94  komut -1000/1000  yon    +77 rota   +108 hata  -31  rota  4072 mm
    +433 ms SOL      D/C/E/F   0  89  88  93  komut -1000/1000  yon    +78 rota   +108 hata  -30  rota  4072 mm
    +444 ms SOL      D/C/E/F   0  89  87  88  komut    0/1000  yon    +79 rota   +108 hata  -29  rota  4072 mm
    +455 ms SOL      D/C/E/F   0  94  95  98  komut    0/1000  yon    +80 rota   +108 hata  -28  rota  4072 mm
    +465 ms SOL      D/C/E/F   0  97  94  94  komut    0/1000  yon    +81 rota   +108 hata  -27  rota  4072 mm
    +475 ms SOL      D/C/E/F   5  95  96  94  komut    0/1000  yon    +83 rota   +108 hata  -25  rota  4072 mm
    +485 ms SOL      D/C/E/F  22  98  95  91  komut    0/1000  yon    +84 rota   +107 hata  -23  rota  4072 mm
    +496 ms SOL      D/C/E/F  45  97  97  97  komut    0/1000  yon    +86 rota   +108 hata  -22  rota  4072 mm
    +506 ms SOL      D/C/E/F  81  89  95  89  komut    0/1000  yon    +88 rota   +108 hata  -20  rota  4072 mm
    +516 ms SOL      D/C/E/F  93  49  93   6  komut    0/1000  yon    +90 rota   +108 hata  -18  rota  4072 mm
    +526 ms SOL      D/C/E/F 100   8  10   6  komut    0/1000  yon    +92 rota   +108 hata  -16  rota  4072 mm
    +536 ms SOL      D/C/E/F  91   0   0  60  komut    0/1000  yon    +94 rota   +108 hata  -13  rota  4072 mm
    +545 ms SOL      D/C/E/F 100   0   0  60  komut    0/1000  yon    +96 rota   +109 hata  -12  rota  4072 mm
    +555 ms SOL_BIT  D/C/E/F 100  33  58  89  komut 1000/   0  yon    +99 rota   +107 hata   -8  rota  4072 mm
    +565 ms T        D/C/E/F  94  60  87  87  komut 1000/   0  yon   +102 rota   +108 hata   -6  rota  4072 mm
    +578 ms T        D/C/E/F 100  86  93  85  komut 1000/   0  yon   +105 rota   +108 hata   -4  rota  4072 mm
    +588 ms T        D/C/E/F 100  90  95  90  komut 1000/ 711  yon   +107 rota   +108 hata   -1  rota  4072 mm
    +598 ms T        D/C/E/F  98  88  94  85  komut 1000/ 814  yon   +108 rota   +108 hata   +0  rota  4072 mm
    +610 ms T        D/C/E/F  83  67  94  92  komut  910/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +621 ms T        D/C/E/F  99  59  94  87  komut  813/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +633 ms T        D/C/E/F  84  56  97  92  komut  745/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +645 ms T        D/C/E/F  94  69 100  91  komut  785/1000  yon   +109 rota   +108 hata   +1  rota  4072 mm
    +657 ms T        D/C/E/F  96  83 100  99  komut  943/1000  yon   +109 rota   +108 hata   +1  rota  4072 mm
    +670 ms T        D/C/E/F  97  90  96  90  komut 1000/ 940  yon   +109 rota   +108 hata   +1  rota  4072 mm
    +693 ms T        D/C/E/F  97  90  94  95  komut 1000/ 975  yon   +109 rota   +108 hata   +2  rota  4072 mm
    +706 ms T        D/C/E/F  97  87  93  93  komut  965/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +718 ms T        D/C/E/F  98  87  94  95  komut  971/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +729 ms T        D/C/E/F  97  88  93  94  komut 1000/ 987  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +741 ms T        D/C/E/F 100  87  91  93  komut 1000/ 995  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +754 ms T        D/C/E/F 100  88  91  94  komut 1000/ 994  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +765 ms T        D/C/E/F  96  85  90  93  komut  996/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +776 ms T        D/C/E/F  99  87  89  93  komut  996/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +786 ms T        D/C/E/F  96  86  89  94  komut  999/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +799 ms T        D/C/E/F  98  87  89  93  komut  999/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +811 ms T        D/C/E/F  99  85  89  94  komut  988/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +823 ms T        D/C/E/F  97  85  89  94  komut  995/1000  yon   +109 rota   +108 hata   +2  rota  4072 mm
    +834 ms T        D/C/E/F  97  84  89  95  komut 1000/ 994  yon   +109 rota   +108 hata   +2  rota  4072 mm
    +846 ms T        D/C/E/F  98  84  87  92  komut  999/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +858 ms T        D/C/E/F  97  84  89  91  komut 1000/ 994  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +871 ms T        D/C/E/F  97  85  88  92  komut 1000/ 998  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +883 ms T        D/C/E/F  97  87  88  91  komut  996/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +894 ms T        D/C/E/F  96  86  89  92  komut 1000/ 999  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +906 ms T        D/C/E/F  96  88  89  94  komut 1000/ 992  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +918 ms T        D/C/E/F  97  90  90  92  komut 1000/ 996  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +929 ms T        D/C/E/F  97  91  92  94  komut 1000/ 995  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +941 ms T        D/C/E/F  97  93  93  92  komut 1000/ 992  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +951 ms T        D/C/E/F  95  94  94  92  komut  998/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +962 ms T        D/C/E/F  97  95  95  93  komut  992/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +973 ms T        D/C/E/F  96  96  96  92  komut 1000/ 999  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +984 ms T        D/C/E/F  96  98  98  94  komut  997/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
    +997 ms T        D/C/E/F  95  99  98  93  komut  991/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1009 ms T        D/C/E/F  96 100 100  93  komut  995/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1021 ms T        D/C/E/F  98 100 100  93  komut 1000/ 999  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1032 ms T        D/C/E/F  97  99 100  91  komut  998/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1044 ms T        D/C/E/F 100  98 100  91  komut  997/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1055 ms T        D/C/E/F  98 100  98  89  komut 1000/ 995  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1068 ms T        D/C/E/F  99  98 100  91  komut 1000/ 996  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1079 ms T        D/C/E/F 100  99 100  92  komut 1000/ 989  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1092 ms T        D/C/E/F  96  99 100  91  komut  999/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1104 ms T        D/C/E/F  97  97 100  93  komut 1000/ 992  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1114 ms T        D/C/E/F  98  96 100  90  komut 1000/ 990  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1125 ms T        D/C/E/F  97  96  98  91  komut  995/1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1138 ms T        D/C/E/F  98  95  99  71  komut 1000/ 868  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1149 ms T        D/C/E/F  98  92 100  34  komut 1000/ 475  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1154 ms SAG_BAS  D/C/E/F  98  91  98   3  komut 1000/-1000  yon   +110 rota   +108 hata   +2  rota  4072 mm
   +1165 ms SAG      D/C/E/F  95  89  95   0  komut 1000/-1000  yon   +109 rota   +108 hata   +2  rota  4072 mm
   +1175 ms SAG      D/C/E/F  96  88  93  26  komut 1000/-1000  yon   +109 rota   +108 hata   +2  rota  4072 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  849 |  2.1 /  0.4 |  0.0 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  838 |  2.1 /  0.5 |  0.0 | 2 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  731 | 16.1 /  5.2 |  4.1 | 2 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  786 |  3.6 /  0.7 |  3.0 | 1 |  92% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.15 | SOL |  +71 |  351 | 10 L90C (-8) | kose | 10/78/80/86
  2.25 | SAG |  -78 |  342 | 9 R90C (-16) | kose | 92/92/65/15
  2.88 | SAG |  -77 |  360 | 8 R90C (+12) | kose | 93/85/46/1
  3.95 | SOL |  +74 |  321 | 7 L90C (-17) | kose | 3/74/86/91
  4.97 | SOL |  +73 |  343 | 5 L90C (+1) | kose | 11/89/92/93
  5.58 | SOL |  +60 |  287 | 4 L60S (-29) | kose | 0/94/72/90
  6.35 | SAG |  -62 |  294 | 3 R60S (-35) | kose | 92/65/80/0
  6.88 | SOL |  +23 |  162 | 3 R60S (+44) | ters_kipirti | 17/90/89/94
  7.64 | SAG | -112 |  491 | 3 R60S (+44) | kose | 98/91/98/3
  8.51 | SOL |   +0 |   15 | 2 R90S (+228) | ters_kipirti | 0/95/96/91
  8.84 | SOL |   +0 |    4 | 1 L90S (+8) | kose | 19/16/8/24

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 11 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.15 | Sol | 10 | 78 | Yay | S viraj sonu |
| 2 | 2.25 | Sağ | 15 | 65 | Yay | S viraj 2 |
| 3 | 2.88 | Sağ | 1 | 46 | Keskin | S viraj 1 |
| 4 | 3.95 | Sol | 3 | 74 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.97 | Sol | 11 | 89 | Yay | sağ üst yuvarlak köşe |
| 6 | 5.58 | Sol | 0 | 94 | Yay | çapraz sonu |
| 7 | 6.35 | Sağ | 0 | 80 | Yay | çapraz başlangıcı |
| 8 | 6.88 | Sol | 17 | 90 | Yay | çapraz başlangıcı |
| 9 | 7.64 | Sağ | 3 | 98 | Yay | çapraz başlangıcı |
| 10 | 8.51 | Sol | 0 | 95 | Yay | iç basamak |
| 11 | 8.84 | Sol | 19 | 16 | Keskin | üst kenar sonu köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.05 | 0.15 | Sağ | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sol | 41 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 1.08 | 1.08 | Sol | 64 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.13 | 1.15 | Sol | 10 | altı | S viraj sonu | 1.15 sn dönüş başladı (okuma 10), 71° / 351 ms |
| 1.18 | 1.20 | Sol | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.42 | 1.42 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.45 | 1.45 | Sol | 31 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.52 | 1.56 | Sol | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.19 | 2.21 | Sağ | 64 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.25 | 2.25 | Sağ | 15 | altı | S viraj 2 | 2.25 sn dönüş başladı (okuma 15), 78° / 342 ms |
| 2.27 | 2.27 | Sağ | 27 | altı | S viraj 2 | Yeni dönüş yok |
| 2.32 | 2.32 | Sol | 70 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.52 | 2.53 | Sağ | 19 | altı | S viraj 1 | Yeni dönüş yok |
| 2.55 | 2.56 | Sağ | 10 | altı | S viraj 1 | Yeni dönüş yok |
| 2.81 | 2.83 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 2.87 | 2.87 | Sağ | 44 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 2.90 | 2.90 | Sağ | 47 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.15 | 3.16 | Sağ | 36 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.19 | 3.19 | Sağ | 37 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.94 | 3.94 | Sol | 48 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 3.97 | 3.97 | Sol | 52 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.19 | 4.20 | Sol | 24 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.22 | 4.22 | Sol | 48 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.77 | 4.88 | Sol | 23 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.96 | 4.97 | Sol | 11 | altı | sağ üst yuvarlak köşe | 4.97 sn dönüş başladı (okuma 11), 73° / 343 ms |
| 4.99 | 4.99 | Sol | 33 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.23 | 5.24 | Sol | 32 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.27 | 5.27 | Sol | 42 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.57 | 5.57 | Sol | 23 | altı | çapraz sonu | Yeni dönüş yok |
| 5.59 | 5.60 | Sol | 15 | altı | çapraz sonu | Yeni dönüş yok |
| 5.79 | 5.80 | Sol | 8 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 50 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.34 | 6.34 | Sağ | 37 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.37 | 6.37 | Sağ | 47 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 6.56 | 6.56 | Sağ | 36 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.59 | 6.59 | Sağ | 31 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 6.85 | 6.88 | Sol | 17 | altı | çapraz başlangıcı | 6.88 sn dönüş başladı (okuma 17), 23° / 162 ms, keskin köşe |
| 6.97 | 6.98 | Sol | 22 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.02 | 7.03 | Sağ | 60 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.62 | 7.63 | Sağ | 34 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.66 | 7.67 | Sağ | 26 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.78 | 7.78 | Sol | 67 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 7.81 | 7.81 | Sol | 70 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 8.08 | 8.09 | Sağ | 13 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.15 | 8.15 | Sol | 56 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.18 | 8.18 | Sol | 25 | altı | iç basamak sonrası | Yeni dönüş yok |
| 8.51 | 8.51 | Sol | 36 | üstü veya eşit | iç basamak sonrası | Yeni dönüş yok |
| 8.52 | 8.53 | Sol | 37 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.53 | 8.53 | Sağ | 49 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.55 | 8.55 | Sağ | 19 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.80 | 8.86 | Sağ | 8 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Kavşak |
| 8.81 | 8.85 | Sol | 10 | altı | üst kenar sonu köşesi | 8.84 sn dönüş başladı (okuma 19), 0° / 4 ms, keskin köşe |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.2, 9 R90C 2.3, 8 R90C 2.8, 7 L90C 4.0, 6 GAP 4.5, 5 L90C 5.0, 4 L60S 5.6, 3 R60S 6.4, 2 R90S 7.8, 1 L90S 8.8

Gorseller:
- docs/analiz/kuzeyking_hiz_ccw_kosu3_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu3-dolu_kart.png
- docs/analiz/kuzeyking_hiz_ccw_kosu3_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu3-dolu_donusler.png
- docs/analiz/kuzeyking_hiz_ccw_kosu3_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu3-dolu_genel.png
- docs/analiz/kuzeyking_hiz_ccw_kosu3_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu3-dolu_yon.png
- docs/analiz/kuzeyking_hiz_ccw_kosu3_dolu/2026-11-27-kuzeyking-hiz-ccw-kosu3-dolu_olay1.png
