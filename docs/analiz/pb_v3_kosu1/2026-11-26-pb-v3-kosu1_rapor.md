# Kosu analizi: 2026-11-26-pb-v3-kosu1

Kaynak: YOGUN bellek kaydi (621 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 7.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 85 mm, ic +-12, dis +-36. Beyaz 89, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.8 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3859 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 9 (kose 5, duzlukte duzeltme 4, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 2.6 sn. Ani teker komut degisimi 78 (11.0/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (4.99 - 6.15 sn)
Yer: rota 2641 mm: onceki eleman 7 L90C (29 mm geride), sonraki 6 GAP (107 mm ileride)
- 300 mm robot yolunda rota 584 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -41 ms robotun SOLUNDA 1 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -137 ms SOL      D/C/E/F  93  88  96  85  komut 1000/1000  yon    -18 rota    -17 hata   -1  rota  2565 mm
    -125 ms SOL      D/C/E/F  92  85  96  84  komut -560/1000  yon    -17 rota    -16 hata   -1  rota  2568 mm
    -113 ms SOL      D/C/E/F  90  85  97  86  komut -560/1000  yon    -16 rota    -13 hata   -3  rota  2575 mm
    -100 ms SOL      D/C/E/F  94  85  94  83  komut -560/1000  yon    -15 rota    -10 hata   -5  rota  2581 mm
     -89 ms SOL      D/C/E/F  93  82  92  85  komut -560/1000  yon    -14 rota     -8 hata   -6  rota  2589 mm
     -78 ms SOL      D/C/E/F  97  82  92  88  komut -560/1000  yon    -13 rota     -7 hata   -6  rota  2593 mm
     -65 ms SOL      D/C/E/F  95  79  91  88  komut -560/1000  yon    -11 rota     -6 hata   -5  rota  2597 mm
     -53 ms SOL      D/C/E/F 100  76  92  87  komut -560/1000  yon     -9 rota     -4 hata   -4  rota  2602 mm
     -41 ms SOL      D/C/E/F  94  77  87  86  komut -560/1000  yon     -6 rota     -3 hata   -3  rota  2608 mm
     -13 ms SOL      D/C/E/F 100  80  88  86  komut -560/1000  yon     -3 rota     -2 hata   -1  rota  2619 mm
      +0 ms SOL      D/C/E/F 100  78  86  88  komut -560/1000  yon     +4 rota     -0 hata   +4  rota  2641 mm
     +10 ms SOL      D/C/E/F  94  81  83  84  komut -420/1000  yon     +7 rota     +0 hata   +6  rota  2643 mm
     +22 ms SOL      D/C/E/F  93  82  83  88  komut -140/1000  yon    +10 rota     -0 hata  +11  rota  2647 mm
     +35 ms SOL      D/C/E/F 100  86  44  86  komut    0/1000  yon    +14 rota     -0 hata  +14  rota  2650 mm
     +38 ms SOL      D/C/E/F 100  86  44  86  komut    0/1000  yon    +14 rota     -0 hata  +14  rota  2650 mm
     +49 ms SOL_BIT  D/C/E/F  97  82  10  85  komut 1000/ 394  yon    +18 rota     +1 hata  +17  rota  2653 mm
     +59 ms T        D/C/E/F  90  80  19  84  komut 1000/ 427  yon    +21 rota     -0 hata  +21  rota  2657 mm
     +72 ms T        D/C/E/F 100  81  58  86  komut 1000/ 764  yon    +24 rota     -0 hata  +24  rota  2662 mm
     +85 ms T        D/C/E/F  90  80  83  79  komut 1000/ 866  yon    +27 rota     +1 hata  +26  rota  2666 mm
     +95 ms T        D/C/E/F  95  81  85  51  komut 1000/ 241  yon    +29 rota     +1 hata  +28  rota  2674 mm
    +108 ms T        D/C/E/F  95  85  89   0  komut 1000/-1000  yon    +31 rota     +1 hata  +29  rota  2680 mm
    +118 ms T        D/C/E/F  97  84  84   8  komut 1000/-1000  yon    +32 rota     +2 hata  +29  rota  2685 mm
    +128 ms T        D/C/E/F  88  83  87  36  komut 1000/-315  yon    +32 rota     +4 hata  +28  rota  2692 mm
    +139 ms T        D/C/E/F  96  89  88  60  komut 1000/ 429  yon    +33 rota     +5 hata  +28  rota  2695 mm
    +145 ms SAG_BAS  D/C/E/F  93  89  92  80  komut 1000/-1000  yon    +33 rota     +6 hata  +27  rota  2698 mm
    +156 ms SAG      D/C/E/F  95  92  94  82  komut 1000/-1000  yon    +32 rota     +7 hata  +25  rota  2701 mm
    +168 ms SAG      D/C/E/F  92  94  91  79  komut 1000/-1000  yon    +31 rota     +7 hata  +24  rota  2704 mm
    +180 ms SAG      D/C/E/F  96  94  94  86  komut 1000/-1000  yon    +29 rota    +13 hata  +16  rota  2709 mm
    +192 ms SAG      D/C/E/F  97  93  96  77  komut 1000/-1000  yon    +27 rota    +11 hata  +16  rota  2709 mm
    +206 ms SAG      D/C/E/F  98  94  98  60  komut 1000/   0  yon    +25 rota    +12 hata  +14  rota  2711 mm
    +217 ms SAG      D/C/E/F 100  95 100  44  komut 1000/   0  yon    +22 rota     +9 hata  +14  rota  2711 mm
    +227 ms SAG      D/C/E/F 100  95 100  23  komut 1000/   0  yon    +21 rota     +9 hata  +11  rota  2713 mm
    +239 ms SAG      D/C/E/F  98  96  99   0  komut 1000/   0  yon    +18 rota    +11 hata   +7  rota  2717 mm
    +249 ms SAG      D/C/E/F  99  94  98   0  komut 1000/   0  yon    +16 rota     +9 hata   +6  rota  2718 mm
    +261 ms SAG      D/C/E/F  95  97 100  29  komut 1000/   0  yon    +13 rota    +10 hata   +3  rota  2723 mm
    +273 ms SAG      D/C/E/F  95  94  97  57  komut 1000/   0  yon    +10 rota     +8 hata   +2  rota  2728 mm
    +285 ms SAG      D/C/E/F  96  94  96  88  komut 1000/   0  yon     +8 rota     +6 hata   +1  rota  2733 mm
    +298 ms SAG      D/C/E/F  91  92  96  93  komut 1000/   0  yon     +5 rota     +4 hata   +0  rota  2738 mm
    +310 ms SAG      D/C/E/F  92  89  89  89  komut 1000/   0  yon     +2 rota     +2 hata   -0  rota  2743 mm
    +315 ms SAG      D/C/E/F  87  87  54  89  komut 1000/   0  yon     +1 rota     +1 hata   -0  rota  2745 mm
    +326 ms SAG_BIT  D/C/E/F  70  87  15  87  komut  550/1000  yon     -2 rota     -1 hata   -1  rota  2749 mm
    +337 ms T        D/C/E/F  58  85   1  85  komut 1000/ 625  yon     -4 rota     -3 hata   -1  rota  2753 mm
    +347 ms T        D/C/E/F  57  83  19  87  komut 1000/ 685  yon     -7 rota     -5 hata   -1  rota  2757 mm
    +360 ms T        D/C/E/F  86  80  59  85  komut  568/1000  yon     -9 rota     -7 hata   -2  rota  2763 mm
    +373 ms T        D/C/E/F  94  71  89  83  komut  451/1000  yon    -12 rota     -8 hata   -3  rota  2768 mm
    +383 ms T        D/C/E/F  93  64  88  83  komut  509/1000  yon    -13 rota     -8 hata   -5  rota  2774 mm
    +393 ms T        D/C/E/F  94  77  87  86  komut  551/1000  yon    -15 rota     -8 hata   -6  rota  2779 mm
    +403 ms T        D/C/E/F  96  78  86  85  komut  870/1000  yon    -15 rota     -8 hata   -7  rota  2784 mm
    +416 ms T        D/C/E/F  94  77  89  85  komut  834/1000  yon    -16 rota     -8 hata   -9  rota  2792 mm
    +426 ms T        D/C/E/F  95  79  84  82  komut  821/1000  yon    -17 rota     -6 hata  -10  rota  2799 mm
    +436 ms T        D/C/E/F  93  79  84  86  komut  951/1000  yon    -17 rota     -6 hata  -11  rota  2804 mm
    +446 ms T        D/C/E/F  95  80  82  81  komut 1000/ 845  yon    -17 rota     -5 hata  -12  rota  2810 mm
    +459 ms T        D/C/E/F  92  80  83  85  komut 1000/ 770  yon    -16 rota     -3 hata  -13  rota  2816 mm
    +473 ms T        D/C/E/F  95  80  85  86  komut 1000/ 779  yon    -16 rota     -2 hata  -14  rota  2825 mm
    +483 ms T        D/C/E/F  93  82  86  88  komut 1000/ 915  yon    -16 rota     -1 hata  -15  rota  2831 mm
    +493 ms T        D/C/E/F  88  81  86  87  komut 1000/ 950  yon    -15 rota     -0 hata  -15  rota  2838 mm
    +503 ms T        D/C/E/F  84  81  85  87  komut  948/1000  yon    -15 rota     -0 hata  -15  rota  2844 mm
    +513 ms T        D/C/E/F  67  81  88  87  komut  630/1000  yon    -16 rota     -0 hata  -15  rota  2851 mm
    +523 ms T        D/C/E/F  49  84  87  88  komut   75/1000  yon    -16 rota     -0 hata  -15  rota  2858 mm
    +533 ms T        D/C/E/F  28  85  88  86  komut -1000/1000  yon    -16 rota     -0 hata  -16  rota  2865 mm
    +543 ms T        D/C/E/F  11  86  86  84  komut -1000/1000  yon    -16 rota     -0 hata  -15  rota  2872 mm
    +556 ms T        D/C/E/F   2  84  83  83  komut -1000/1000  yon    -16 rota     -0 hata  -15  rota  2882 mm
    +569 ms T        D/C/E/F   1  88  87  86  komut -1000/1000  yon    -15 rota     -0 hata  -15  rota  2886 mm
    +579 ms T        D/C/E/F   1  86  86  82  komut -1000/1000  yon    -14 rota     -1 hata  -14  rota  2890 mm
    +592 ms T        D/C/E/F   1  89  88  86  komut -1000/1000  yon    -13 rota     -0 hata  -13  rota  2893 mm
    +605 ms T        D/C/E/F   1  90  87  82  komut -1000/1000  yon    -12 rota     -1 hata  -10  rota  2930 mm
    +618 ms T        D/C/E/F   4  92  89  84  komut -1000/1000  yon    -10 rota     +1 hata  -10  rota  2930 mm
    +628 ms T        D/C/E/F  31  95  91  85  komut -440/1000  yon     -8 rota     +1 hata   -9  rota  2964 mm
    +638 ms SOL_BAS  D/C/E/F  70  95  89  83  komut -1000/1000  yon     -6 rota     +3 hata   -9  rota  2964 mm
    +648 ms SOL      D/C/E/F  94  93  93  86  komut    0/1000  yon     -4 rota     +3 hata   -7  rota  2998 mm
    +660 ms SOL      D/C/E/F  98  95  98  90  komut    0/1000  yon     -2 rota     +4 hata   -6  rota  3032 mm
    +672 ms SOL      D/C/E/F 100  90  97  82  komut    0/1000  yon     +1 rota     +6 hata   -5  rota  3051 mm
    +682 ms SOL      D/C/E/F  95  91  96  82  komut    0/1000  yon     +2 rota     +3 hata   -1  rota  3146 mm
    +695 ms SOL      D/C/E/F  94  93  99  86  komut    0/1000  yon     +5 rota     +4 hata   +1  rota  3190 mm
    +707 ms SOL      D/C/E/F  94  89  96  89  komut    0/1000  yon     +8 rota     +6 hata   +2  rota  3198 mm
    +718 ms SOL      D/C/E/F 100  91  98  85  komut    0/1000  yon    +10 rota     +9 hata   +1  rota  3206 mm
    +728 ms SOL      D/C/E/F  94  89  96  88  komut    0/1000  yon    +12 rota    +12 hata   +0  rota  3214 mm
    +738 ms SOL      D/C/E/F  94  93  97  82  komut    0/1000  yon    +15 rota    +15 hata   +0  rota  3219 mm
    +750 ms SOL      D/C/E/F  93  91  98  87  komut    0/1000  yon    +18 rota    +17 hata   +0  rota  3226 mm
    +763 ms SOL      D/C/E/F  95  88  97  85  komut    0/1000  yon    +20 rota    +20 hata   +1  rota  3229 mm
    +773 ms SOL      D/C/E/F  96  87  94  86  komut    0/1000  yon    +22 rota    +22 hata   +1  rota  3233 mm
    +785 ms SOL      D/C/E/F  95  90  92  89  komut    0/1000  yon    +25 rota    +25 hata   +0  rota  3240 mm
    +795 ms SOL      D/C/E/F  97  90  93  83  komut    0/1000  yon    +28 rota    +28 hata   -0  rota  3244 mm
    +807 ms SOL      D/C/E/F  93  87  90  88  komut    0/1000  yon    +30 rota    +31 hata   -1  rota  3249 mm
    +820 ms SOL      D/C/E/F 100  89  91  74  komut    0/1000  yon    +33 rota    +33 hata   -0  rota  3254 mm
    +833 ms SOL      D/C/E/F  92  86  91  17  komut    0/1000  yon    +37 rota    +36 hata   +0  rota  3258 mm
    +843 ms SOL      D/C/E/F 100  88  91   0  komut  -80/1000  yon    +39 rota    +38 hata   +1  rota  3262 mm
    +855 ms SOL      D/C/E/F  98  83  91  87  komut -320/1000  yon    +43 rota    +42 hata   +1  rota  3267 mm
    +865 ms SOL      D/C/E/F  99  83  89  87  komut -480/1000  yon    +45 rota    +44 hata   +1  rota  3272 mm
    +877 ms SOL      D/C/E/F  94  81  88  87  komut -560/1000  yon    +48 rota    +48 hata   +1  rota  3278 mm
    +888 ms SOL      D/C/E/F  96  83  85  86  komut -560/1000  yon    +52 rota    +52 hata   +1  rota  3284 mm
    +902 ms SOL      D/C/E/F  96  83  87  88  komut -560/1000  yon    +56 rota    +56 hata   +0  rota  3294 mm
    +915 ms SOL      D/C/E/F  96  84  87  88  komut -560/1000  yon    +61 rota    +61 hata   -0  rota  3302 mm
    +925 ms SOL      D/C/E/F  96  84  86  86  komut -560/1000  yon    +64 rota    +64 hata   -0  rota  3306 mm
    +938 ms SOL      D/C/E/F  95  82  87  88  komut -560/1000  yon    +68 rota    +68 hata   +0  rota  3312 mm
    +948 ms SOL      D/C/E/F  97  82  85  86  komut -560/1000  yon    +72 rota    +71 hata   +1  rota  3318 mm
    +961 ms SOL      D/C/E/F 100  82  85  89  komut -560/1000  yon    +77 rota    +77 hata   -1  rota  3332 mm
    +973 ms SOL      D/C/E/F  90  79  85  86  komut -560/1000  yon    +81 rota    +83 hata   -2  rota  3344 mm
    +985 ms SOL      D/C/E/F 100  85  85  87  komut -560/1000  yon    +86 rota    +87 hata   -1  rota  3382 mm
    +997 ms SOL      D/C/E/F  94  82  84  85  komut    0/1000  yon    +90 rota    +90 hata   +0  rota  3397 mm
   +1021 ms SOL      D/C/E/F 100  87  86  89  komut    0/1000  yon    +93 rota    +90 hata   +3  rota  3442 mm
   +1031 ms SOL      D/C/E/F  93  85  86  88  komut  -80/1000  yon   +102 rota    +98 hata   +4  rota  3556 mm
   +1043 ms SOL      D/C/E/F  92  89  88  86  komut    0/1000  yon   +106 rota   +103 hata   +3  rota  3586 mm
   +1055 ms SOL      D/C/E/F  93  89  90  88  komut    0/1000  yon   +110 rota   +108 hata   +2  rota  3591 mm
   +1067 ms SOL      D/C/E/F 100  90  91  89  komut    0/1000  yon   +113 rota   +112 hata   +1  rota  3595 mm
   +1079 ms SOL      D/C/E/F  93  92  93  88  komut    0/1000  yon   +117 rota   +118 hata   -1  rota  3600 mm
   +1092 ms SOL      D/C/E/F  93  93  93  88  komut    0/1000  yon   +120 rota   +118 hata   +2  rota  3600 mm
   +1104 ms SOL      D/C/E/F  93  93  95  89  komut -160/1000  yon   +124 rota   +122 hata   +2  rota  3603 mm
   +1114 ms SOL      D/C/E/F  92  94  97  89  komut -320/1000  yon   +127 rota   +128 hata   -1  rota  3608 mm
   +1127 ms SOL_BIT  D/C/E/F  93  93  98  87  komut  550/ 550  yon   +131 rota   +133 hata   -2  rota  3612 mm
   +1138 ms T        D/C/E/F  94  95  98  89  komut  550/ 550  yon   +133 rota   +136 hata   -2  rota  3616 mm
   +1148 ms T        D/C/E/F  94  94  99  88  komut  550/ 550  yon   +136 rota   +136 hata   +0  rota  3616 mm
   +1161 ms T        D/C/E/F  95  96  98  89  komut  550/ 550  yon   +139 rota   +138 hata   +1  rota  3618 mm
   +1171 ms T        D/C/E/F  94  95  98  88  komut  550/ 550  yon   +141 rota   +141 hata   +0  rota  3622 mm
   +1182 ms T        D/C/E/F  94  95  96  87  komut  550/ 550  yon   +144 rota   +144 hata   -1  rota  3626 mm
   +1193 ms T        D/C/E/F  96  96  96  88  komut  550/ 550  yon   +146 rota   +147 hata   -1  rota  3633 mm
   +1204 ms T        D/C/E/F  97  94  97  88  komut  550/ 550  yon   +148 rota   +148 hata   -1  rota  3636 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  566 | 32.9 / 13.6 |  3.6 | 3 |  81% | 1
 8 R90C  ->  7 L90C  |  428 |  786 |  4.4 /  1.4 |  3.4 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  248 | 50.5 / 14.4 |  5.1 | 0 |   0% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.32 | SOL |  +73 |  351 | 10 L90C (+10) | kose | 74/66/78/78
  2.04 | SOL |  +15 |   79 | - | duzeltme | 69/93/98/88
  2.43 | SAG |  -16 |   66 | 9 R90C (-22) | kose | 96/95/93/84
  2.79 | SAG |  -74 |  350 | 9 R90C (+33) | kose | 92/83/82/72
  3.46 | SAG |  -57 |  245 | 8 R90C (+34) | kose | 97/94/98/82
  4.52 | SOL | +107 |  513 | 7 L90C (+6) | kose | 76/79/85/86
  5.13 | SAG |  -34 |  181 | 6 GAP (-50) | duzeltme | 93/89/92/80
  5.62 | SOL | +137 |  489 | 6 GAP (+216) | duzeltme | 70/95/89/83
  6.76 | SOL |  -50 |  368 | - | duzeltme | 90/79/87/88

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 9 tetik, 0 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.32 | Sol | 74 | 66 | Yay | S viraj sonu |
| 2 | 2.04 | Sol | 69 | 93 | Yay | S viraj sonu ile S viraj 2 arası |
| 3 | 2.43 | Sağ | 84 | 93 | Yay | S viraj 2 |
| 4 | 2.79 | Sağ | 72 | 82 | Yay | S viraj 2 |
| 5 | 3.46 | Sağ | 82 | 98 | Yay | S viraj 1 |
| 6 | 4.52 | Sol | 76 | 79 | Yay | kesikli bölümün alt köşesi |
| 7 | 5.13 | Sağ | 80 | 92 | Yay | kesikli bölüm |
| 8 | 5.62 | Sol | 70 | 95 | Yay | kesikli bölüm |
| 9 | 6.76 | Sol | 90 | 79 | Yay | çapraz sonu ile çapraz başlangıcı arası |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.09 | Sol | 70 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.07 | 0.10 | Sağ | 65 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.20 | 1.22 | Sol | 66 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.24 | 1.24 | Sağ | 54 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.24 | 1.24 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.28 | 1.32 | Sol | 11 | altı | S viraj sonu | 1.32 sn dönüş başladı (okuma 74), 73° / 351 ms |
| 1.55 | 1.56 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.59 | 1.60 | Sol | 32 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.95 | 2.04 | Sol | 31 | altı | S viraj sonu ile S viraj 2 arası | 2.04 sn dönüş başladı (okuma 69), 15° / 79 ms |
| 2.12 | 2.12 | Sol | 58 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.29 | 2.30 | Sağ | 41 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.40 | 2.42 | Sağ | 8 | altı | S viraj 2 | Yeni dönüş yok |
| 2.56 | 2.56 | Sol | 74 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.76 | 2.76 | Sağ | 19 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.79 | 2.79 | Sağ | 72 | üstü veya eşit | S viraj 2 | 2.79 sn dönüş başladı (okuma 72), 74° / 350 ms |
| 3.06 | 3.10 | Sağ | 11 | altı | S viraj 1 | Yeni dönüş yok |
| 3.34 | 3.35 | Sağ | 57 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.40 | 3.40 | Sağ | 36 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.44 | 3.45 | Sağ | 37 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.58 | 3.61 | Sağ | 20 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 3.65 | 3.66 | Sağ | 32 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 4.49 | 4.49 | Sol | 60 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.51 | 4.51 | Sol | 34 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.76 | 4.77 | Sol | 28 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.80 | 4.81 | Sol | 41 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.08 | 5.08 | Sağ | 51 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 5.10 | 5.12 | Sağ | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.19 | 5.21 | Sağ | 23 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.25 | 5.26 | Sağ | 29 | altı | kesikli bölüm | Yeni dönüş yok |
| 5.31 | 5.33 | Sol | 57 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.50 | 5.53 | Sol | 11 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.61 | 5.62 | Sol | 31 | altı | kesikli bölüm | 5.62 sn dönüş başladı (okuma 70), 137° / 489 ms |
| 5.80 | 5.82 | Sağ | 17 | altı | kesikli bölüm sonrası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.3, 9 R90C 2.5, 8 R90C 3.3, 7 L90C 4.5, 6 GAP 5.3, 5 L90C 5.7, 4 L60S 6.0

Gorseller:
- docs/analiz/pb_v3_kosu1/2026-11-26-pb-v3-kosu1_kart.png
- docs/analiz/pb_v3_kosu1/2026-11-26-pb-v3-kosu1_donusler.png
- docs/analiz/pb_v3_kosu1/2026-11-26-pb-v3-kosu1_genel.png
- docs/analiz/pb_v3_kosu1/2026-11-26-pb-v3-kosu1_yon.png
- docs/analiz/pb_v3_kosu1/2026-11-26-pb-v3-kosu1_olay1.png
