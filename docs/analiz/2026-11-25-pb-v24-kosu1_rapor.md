# Kosu analizi: 2026-11-25-pb-v24-kosu1

Kaynak: YOGUN bellek kaydi (2665 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.2 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 85 mm, ic +-12, dis +-36. Beyaz 89, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 3.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +3 derece (duzeltildi).
TUR SURESI: 28.34 sn.
Son durum: SAG_BIT. Donus 32 (kose 28, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 12.4 sn. Ani teker komut degisimi 126 (4.3/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL  (5.20 - 6.20 sn)
Yer: rota 2630 mm: onceki eleman 7 L90C (18 mm geride), sonraki 6 GAP (118 mm ileride)
- 300 mm robot yolunda rota 608 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -59 ms robotun SOLUNDA 6 mm, -48 ms robotun SOLUNDA 6 mm, -36 ms robotun SAGINDA 4 mm, -25 ms robotun SAGINDA 5 mm, -12 ms robotun SAGINDA 7 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms T        D/C/E/F  94  69  85  86  komut  815/ 824  yon    -10 rota    -14 hata   +3  rota  2573 mm
    -103 ms T        D/C/E/F  92  74  85  87  komut  824/ 875  yon    -10 rota    -13 hata   +2  rota  2576 mm
     -91 ms T        D/C/E/F  92  69  85  86  komut  737/1000  yon    -11 rota    -11 hata   +0  rota  2580 mm
     -81 ms T        D/C/E/F  92  64  83  86  komut  764/1000  yon    -11 rota     -9 hata   -2  rota  2586 mm
     -71 ms T        D/C/E/F  91  53  84  86  komut  736/1000  yon    -12 rota     -9 hata   -3  rota  2588 mm
     -59 ms T        D/C/E/F  92  43  82  85  komut  740/1000  yon    -12 rota     -6 hata   -6  rota  2596 mm
     -48 ms T        D/C/E/F  94  57  82  87  komut  856/1000  yon    -12 rota     -5 hata   -8  rota  2602 mm
     -36 ms T        D/C/E/F  94  77  81  85  komut 1000/ 910  yon    -12 rota     -3 hata   -9  rota  2610 mm
     -25 ms T        D/C/E/F  93  78  80  85  komut 1000/ 884  yon    -12 rota     -2 hata  -10  rota  2616 mm
     -12 ms T        D/C/E/F  95  81  81  85  komut  969/ 950  yon    -12 rota     -2 hata  -10  rota  2621 mm
      +0 ms T        D/C/E/F  94  81  80  84  komut  962/ 957  yon    -12 rota     -1 hata  -11  rota  2630 mm
     +11 ms T        D/C/E/F  93  79  82  85  komut  954/ 965  yon    -12 rota     -1 hata  -11  rota  2636 mm
     +22 ms T        D/C/E/F  97  80  88  86  komut  934/ 985  yon    -12 rota     -1 hata  -11  rota  2644 mm
     +32 ms T        D/C/E/F  94  78  88  87  komut  924/ 995  yon    -12 rota     -1 hata  -11  rota  2651 mm
     +42 ms T        D/C/E/F  97  55  88  88  komut  817/1000  yon    -12 rota     -1 hata  -11  rota  2657 mm
     +54 ms T        D/C/E/F  97  37  84  86  komut  772/1000  yon    -12 rota     -0 hata  -11  rota  2664 mm
     +64 ms T        D/C/E/F  95  45  84  87  komut  864/1000  yon    -12 rota     +0 hata  -12  rota  2676 mm
     +76 ms T        D/C/E/F  96  66  82  88  komut  956/ 963  yon    -12 rota     +2 hata  -13  rota  2684 mm
     +88 ms T        D/C/E/F  94  76  82  84  komut  989/ 930  yon    -11 rota     +3 hata  -14  rota  2691 mm
     +99 ms T        D/C/E/F  98  81  86  87  komut 1000/ 892  yon    -11 rota     +6 hata  -17  rota  2703 mm
    +109 ms T        D/C/E/F  96  85  86  85  komut 1000/ 911  yon    -11 rota     +8 hata  -19  rota  2709 mm
    +121 ms T        D/C/E/F  92  88  86  86  komut 1000/ 915  yon    -10 rota    +10 hata  -20  rota  2717 mm
    +133 ms T        D/C/E/F  92  88  89  87  komut  979/ 940  yon    -10 rota     +9 hata  -19  rota  2724 mm
    +144 ms T        D/C/E/F  92  90  89  87  komut  953/ 966  yon    -10 rota     +5 hata  -15  rota  2735 mm
    +155 ms T        D/C/E/F  92  93  90  88  komut  942/ 977  yon    -10 rota     +2 hata  -12  rota  2743 mm
    +166 ms T        D/C/E/F  91  95  92  88  komut  943/ 976  yon    -10 rota     -2 hata   -8  rota  2750 mm
    +178 ms T        D/C/E/F  92  94  93  88  komut  950/ 969  yon    -10 rota     -5 hata   -5  rota  2757 mm
    +190 ms T        D/C/E/F  95  94  95  87  komut  951/ 968  yon    -10 rota     -9 hata   -2  rota  2769 mm
    +201 ms T        D/C/E/F  93  94  94  86  komut  951/ 968  yon    -10 rota     -9 hata   -2  rota  2776 mm
    +213 ms T        D/C/E/F  93  93  94  86  komut  957/ 962  yon    -10 rota     -9 hata   -2  rota  2784 mm
    +224 ms T        D/C/E/F  93  95  93  85  komut  964/ 955  yon    -10 rota     -7 hata   -3  rota  2795 mm
    +236 ms T        D/C/E/F  62  96  92  85  komut  924/ 995  yon    -10 rota     -6 hata   -4  rota  2803 mm
    +245 ms SOL_BAS  D/C/E/F   8  95  92  86  komut -500/ 840  yon    -10 rota     -5 hata   -6  rota  2811 mm
    +255 ms SOL      D/C/E/F   1  95  93  85  komut -500/ 840  yon    -10 rota     -3 hata   -7  rota  2818 mm
    +265 ms SOL      D/C/E/F   1  96  91  84  komut -500/ 840  yon    -10 rota     -2 hata   -8  rota  2826 mm
    +277 ms SOL      D/C/E/F   4  95  93  84  komut -500/ 840  yon    -10 rota     -1 hata   -9  rota  2833 mm
    +287 ms SOL      D/C/E/F  10  94  92  86  komut    0/ 840  yon    -10 rota     -1 hata   -9  rota  2838 mm
    +297 ms SOL      D/C/E/F  14  95  93  87  komut    0/ 840  yon     -9 rota     -1 hata   -9  rota  2842 mm
    +307 ms SOL      D/C/E/F  20  93  92  85  komut    0/ 840  yon     -9 rota     -1 hata   -8  rota  2846 mm
    +317 ms SOL      D/C/E/F  14  93  94  90  komut    0/ 840  yon     -8 rota     -1 hata   -7  rota  2849 mm
    +330 ms SOL      D/C/E/F   8  92  93  85  komut    0/ 840  yon     -7 rota     -1 hata   -6  rota  2856 mm
    +341 ms SOL      D/C/E/F   2  89  91  85  komut    0/ 840  yon     -6 rota     -1 hata   -5  rota  2859 mm
    +351 ms SOL      D/C/E/F   1  88  91  85  komut    0/ 840  yon     -4 rota     -1 hata   -4  rota  2862 mm
    +362 ms SOL      D/C/E/F   1  88  92  89  komut    0/ 840  yon     -3 rota     +0 hata   -3  rota  2904 mm
    +372 ms SOL      D/C/E/F   4  87  89  88  komut    0/ 840  yon     -1 rota     +1 hata   -3  rota  2984 mm
    +382 ms SOL      D/C/E/F  23  85  89  84  komut    0/ 840  yon     +0 rota     +2 hata   -2  rota  3044 mm
    +393 ms SOL      D/C/E/F  50  83  85  89  komut    0/ 840  yon     +2 rota     +2 hata   +0  rota  3124 mm
    +418 ms SOL      D/C/E/F  79  83  84  85  komut    0/ 840  yon     +4 rota     +2 hata   +2  rota  3184 mm
    +428 ms SOL      D/C/E/F  97  80  84  87  komut    0/ 840  yon     +9 rota     +7 hata   +3  rota  3201 mm
    +438 ms SOL      D/C/E/F 100  71  85  87  komut    0/ 840  yon    +12 rota     +8 hata   +3  rota  3204 mm
    +443 ms SOL      D/C/E/F 100  36  85  89  komut    0/ 840  yon    +12 rota     +8 hata   +4  rota  3206 mm
    +453 ms SOL_BIT  D/C/E/F 100   4  81  88  komut  850/   0  yon    +15 rota    +10 hata   +5  rota  3211 mm
    +463 ms T        D/C/E/F  97   0  83  85  komut  850/   0  yon    +18 rota    +12 hata   +6  rota  3214 mm
    +473 ms T        D/C/E/F  98  19  81  82  komut  850/   0  yon    +20 rota    +13 hata   +7  rota  3217 mm
    +483 ms T        D/C/E/F  97  56  81  83  komut  850/   0  yon    +22 rota    +15 hata   +7  rota  3220 mm
    +493 ms T        D/C/E/F  95  79  75  85  komut  850/   0  yon    +23 rota    +16 hata   +7  rota  3224 mm
    +504 ms T        D/C/E/F  88  78  80  84  komut  881/ 758  yon    +24 rota    +18 hata   +6  rota  3227 mm
    +514 ms T        D/C/E/F  96  82  80  89  komut  831/ 868  yon    +24 rota    +20 hata   +4  rota  3231 mm
    +526 ms T        D/C/E/F  85  83  79  84  komut  804/ 955  yon    +24 rota    +21 hata   +3  rota  3232 mm
    +538 ms T        D/C/E/F  92  84  78  85  komut  843/ 976  yon    +23 rota    +20 hata   +3  rota  3232 mm
    +549 ms T        D/C/E/F  87  87  81  86  komut  871/1000  yon    +23 rota    +21 hata   +2  rota  3232 mm
    +561 ms T        D/C/E/F  89  87  81  84  komut  923/ 996  yon    +22 rota    +20 hata   +2  rota  3232 mm
    +573 ms T        D/C/E/F  95  88  85  86  komut  899/1000  yon    +22 rota    +21 hata   +1  rota  3232 mm
    +584 ms T        D/C/E/F  93  89  85  85  komut  921/ 998  yon    +21 rota    +21 hata   +1  rota  3232 mm
    +597 ms T        D/C/E/F  98  95  88  88  komut  978/ 941  yon    +21 rota    +20 hata   +1  rota  3232 mm
    +609 ms T        D/C/E/F  95  94  87  86  komut  991/ 928  yon    +21 rota    +21 hata   +1  rota  3232 mm
    +621 ms T        D/C/E/F  99  96  63  86  komut 1000/ 842  yon    +21 rota    +21 hata   +1  rota  3232 mm
    +634 ms T        D/C/E/F  97  97  51  86  komut 1000/ 735  yon    +21 rota    +21 hata   +1  rota  3232 mm
    +645 ms T        D/C/E/F  96  95  81  87  komut  951/ 968  yon    +21 rota    +21 hata   +0  rota  3232 mm
    +656 ms T        D/C/E/F  97  96  90  86  komut  911/1000  yon    +21 rota    +20 hata   +0  rota  3232 mm
    +668 ms T        D/C/E/F  96  96  96  86  komut  910/1000  yon    +20 rota    +21 hata   -0  rota  3232 mm
    +679 ms T        D/C/E/F  96  96  97  87  komut  927/ 992  yon    +20 rota    +21 hata   -0  rota  3232 mm
    +691 ms T        D/C/E/F  95  95  98  85  komut  948/ 971  yon    +20 rota    +21 hata   -0  rota  3232 mm
    +702 ms T        D/C/E/F  97  95  95  78  komut  992/ 927  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +713 ms T        D/C/E/F  97  95  98  64  komut 1000/ 885  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +725 ms T        D/C/E/F  95  93  97  58  komut 1000/ 885  yon    +20 rota    +21 hata   -0  rota  3232 mm
    +738 ms T        D/C/E/F  96  93  97  43  komut 1000/ 865  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +748 ms T        D/C/E/F  96  92  97  48  komut 1000/ 875  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +761 ms T        D/C/E/F  93  92  96  60  komut 1000/ 911  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +772 ms T        D/C/E/F  93  63  94  71  komut  837/1000  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +784 ms T        D/C/E/F  93  63  94  82  komut  772/1000  yon    +19 rota    +21 hata   -1  rota  3232 mm
    +796 ms T        D/C/E/F  94  62  93  84  komut  816/1000  yon    +19 rota    +20 hata   -1  rota  3232 mm
    +808 ms T        D/C/E/F  96  62  92  85  komut  833/1000  yon    +19 rota    +21 hata   -2  rota  3232 mm
    +820 ms T        D/C/E/F  96  77  24  87  komut 1000/ 696  yon    +19 rota    +21 hata   -2  rota  3232 mm
    +831 ms T        D/C/E/F  96  83   0  87  komut 1000/ 544  yon    +19 rota    +21 hata   -2  rota  3232 mm
    +843 ms T        D/C/E/F  96  45  14  86  komut 1000/ 798  yon    +19 rota    +21 hata   -2  rota  3232 mm
    +854 ms SOL_BAS  D/C/E/F  21   0  59  91  komut -500/ 840  yon    +19 rota    +21 hata   -2  rota  3232 mm
    +865 ms SOL      D/C/E/F   0   5  87  86  komut -500/ 840  yon    +19 rota    +21 hata   -1  rota  3232 mm
    +875 ms SOL      D/C/E/F  27  51  89  89  komut -500/ 840  yon    +19 rota    +21 hata   -1  rota  3232 mm
    +885 ms SOL      D/C/E/F  77  80  83  84  komut -500/ 840  yon    +19 rota    +21 hata   -1  rota  3232 mm
    +895 ms SOL      D/C/E/F  91  81  85  90  komut    0/ 840  yon    +19 rota    +20 hata   -1  rota  3232 mm
    +906 ms SOL      D/C/E/F  93  83  86  91  komut    0/ 840  yon    +20 rota    +21 hata   -1  rota  3232 mm
    +916 ms SOL      D/C/E/F  97  86  83  89  komut    0/ 840  yon    +20 rota    +20 hata   -0  rota  3232 mm
    +926 ms SOL      D/C/E/F  96  87  84  90  komut    0/ 840  yon    +21 rota    +21 hata   +0  rota  3232 mm
    +937 ms SOL      D/C/E/F  98  88  85  95  komut    0/ 840  yon    +22 rota    +22 hata   -0  rota  3235 mm
    +947 ms SOL      D/C/E/F  96  87  82  86  komut    0/ 840  yon    +23 rota    +24 hata   -1  rota  3238 mm
    +957 ms SOL      D/C/E/F  98  87  84  93  komut    0/ 840  yon    +24 rota    +25 hata   -2  rota  3240 mm
    +968 ms SOL      D/C/E/F 100  85  82  89  komut    0/ 840  yon    +25 rota    +25 hata   +0  rota  3240 mm
    +979 ms SOL      D/C/E/F 100  88  84  89  komut    0/ 840  yon    +26 rota    +27 hata   -0  rota  3244 mm
    +990 ms SOL      D/C/E/F  98  88  84  89  komut    0/ 840  yon    +28 rota    +29 hata   -1  rota  3247 mm
   +1000 ms SOL      D/C/E/F  94  87  84  91  komut    0/ 840  yon    +30 rota    +31 hata   -1  rota  3250 mm
   +1010 ms SOL      D/C/E/F 100  90  82  88  komut    0/ 840  yon    +32 rota    +33 hata   -1  rota  3254 mm
   +1021 ms SOL      D/C/E/F  97  88  81  90  komut    0/ 840  yon    +34 rota    +35 hata   -1  rota  3257 mm
   +1031 ms SOL      D/C/E/F  99  89  84  88  komut    0/ 840  yon    +36 rota    +37 hata   -1  rota  3260 mm
   +1041 ms SOL      D/C/E/F  99  89  85  91  komut    0/ 840  yon    +38 rota    +39 hata   -0  rota  3263 mm
```

## Kavsaklar
- eleman 27 X, 15.6 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 18.3 sn: K algisi VAR, donus -, yon degisimi +1 -> duz gecti
- eleman 17 X, 22.9 sn: K algisi yok, donus -, yon degisimi +4 -> duz gecti
- eleman 13 X, 25.7 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  769 |  0.6 /  0.2 |  0.0 | 0 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  764 |  1.2 /  0.3 |  0.0 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  731 |  0.9 /  0.3 |  0.0 | 1 | 100% | 0
 2 R90S  ->  1 L90S  |  316 |  601 | 16.5 /  5.2 |  6.8 | 0 |  91% | 1
 1 L90S  -> 34 L90S  |  616 |  751 |  1.9 /  0.5 |  0.0 | 3 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  669 |  6.1 /  1.8 |  0.0 | 0 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  709 |  4.5 /  1.3 |  6.6 | 0 | 100% | 0
31 L90S  -> 30 R90S  |  316 |  556 | 14.4 /  3.7 | 11.2 | 1 |  87% | 1
30 R90S  -> 29 L45S  |  324 |  671 | 10.4 /  3.4 |  5.3 | 2 | 100% | 0
28 L90S  -> 27 X     |  344 |  715 |  4.4 /  1.1 |  0.0 | 2 |  93% | 0
24 L90C  -> 23 X     |  280 |  720 |  7.8 /  2.7 |  6.6 | 1 |  90% | 0
23 X     -> 22 R90C  |  452 |  769 |  1.8 /  0.5 |  0.0 | 1 | 100% | 0
20 L90C  -> 19 L90S  |  540 |  751 |  7.7 /  2.0 |  0.0 | 0 | 100% | 0
19 L90S  -> 18 R90S  |  340 |  670 | 14.4 /  4.8 |  5.1 | 1 | 100% | 0
17 X     -> 16 L90S  |  292 |  764 |  0.4 /  0.1 |  0.0 | 0 | 100% | 0
14 L90S  -> 13 X     |  288 |  701 |  4.5 /  1.2 |  6.4 | 1 |  85% | 1
13 X     -> 12 L90S  |  388 |  771 |  1.4 /  0.4 |  0.0 | 1 | 100% | 0
12 L90S  -> 11 L90C  |  516 |  762 |  7.8 /  1.9 |  2.6 | 1 | 100% | 0
11 L90C  -> 10 L90C  | 1072 |  651 | 37.1 / 11.8 |  1.8 | 2 |  70% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.38 | SOL |  +83 |  425 | 10 L90C (-8) | kose | 4/34/77/78
  2.67 | SAG |  -79 |  401 | 9 R90C (-23) | kose | 92/91/48/29
  3.43 | SAG |  -80 |  416 | 8 R90C (-21) | kose | 92/91/50/7
  4.69 | SOL |  +69 |  341 | 7 L90C (-8) | kose | 20/59/82/87
  5.44 | SOL |  +25 |  208 | 6 GAP (+63) | duzeltme | 8/95/92/86
  6.05 | SOL |  +68 |  381 | 5 L90C (+48) | kose | 21/0/59/91
  6.67 | SOL |  +48 |  279 | 4 L60S (-30) | kose | 2/42/65/88
  7.47 | SAG |  -56 |  324 | 3 R60S (-40) | kose | 90/66/62/4
  8.18 | SAG |  -97 |  523 | 2 R90S (-41) | kose | 96/84/81/25
  9.01 | SOL |  +85 |  440 | 1 L90S (-115) | kose | 15/35/82/88
 10.25 | SOL | +142 |  689 | 34 L90S (-45) | kose | 14/77/76/87
 11.41 | SAG |  -93 |  472 | 32 R90S (-14) | kose | 89/82/68/13
 12.27 | SOL |  +92 |  486 | 31 L90S (-48) | kose | 31/75/83/85
 13.06 | SAG | -108 |  536 | 30 R90S (-64) | kose | 93/88/70/26
 14.09 | SOL |  +41 |  246 | 29 L45S (-28) | kose | 24/61/84/92
 14.72 | SOL |  +91 |  470 | 28 L90S (-8) | kose | 29/81/84/85
 16.01 | SOL |  +80 |  420 | 26 L90C (-15) | kose | 32/35/75/87
 16.78 | SOL |  +79 |  412 | 25 L90C (-16) | kose | 31/45/94/88
 17.56 | SOL |  +71 |  366 | 24 L90C (-19) | kose | 10/86/89/87
 18.81 | SAG |  -76 |  378 | 22 R90C (-23) | kose | 92/81/61/2
 19.50 | SOL |  +66 |  330 | 21 L90C (-4) | kose | 0/83/93/88
 20.10 | SOL |  +74 |  376 | 20 L90C (-30) | kose | 16/77/99/90
 21.20 | SOL |  +96 |  515 | 19 L90S (-55) | kose | 0/38/80/84
 22.16 | SAG |  -94 |  490 | 18 R90S (-55) | kose | 92/74/22/1
 22.86 | SOL |   +1 |    7 | 17 X (-115) | kavsakta | 0/6/93/88
 23.36 | SOL |  +89 |  471 | 16 L90S (-42) | kose | 8/67/90/85
 24.13 | SOL |  +86 |  453 | 15 L90S (-68) | kose | 0/23/66/79
 24.89 | SOL |  +86 |  461 | 14 L90S (-45) | kose | 15/81/81/90
 25.64 | SAG |   -0 |    5 | 13 X (-127) | kavsakta | 57/77/50/0
 26.25 | SOL |  +96 |  520 | 12 L90S (-44) | kose | 14/30/88/87
 27.59 | SOL |  +67 |  346 | 11 L90C (-18) | kose | 18/87/93/90
 28.97 | SAG |  +15 |  231 | - | duzeltme | 62/100/100/3

## Numaralı dış sensör dönüşleri
İlk tur: 31 tetik, 12 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.38 | Sol | 4 | 34 | Keskin | S viraj sonu |
| 2 | 2.67 | Sağ | 29 | 48 | Keskin | S viraj 2 |
| 3 | 3.43 | Sağ | 7 | 50 | Yay | S viraj 1 |
| 4 | 4.69 | Sol | 20 | 59 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.44 | Sol | 8 | 95 | Yay | kesikli bölüm |
| 6 | 6.05 | Sol | 21 | 0 | Keskin | sağ üst yuvarlak köşe |
| 7 | 6.67 | Sol | 2 | 42 | Keskin | çapraz sonu |
| 8 | 7.47 | Sağ | 4 | 62 | Yay | çapraz başlangıcı |
| 9 | 8.18 | Sağ | 25 | 81 | Yay | iç basamak |
| 10 | 9.01 | Sol | 15 | 35 | Keskin | üst kenar sonu köşesi |
| 11 | 10.25 | Sol | 14 | 77 | Yay | sol üst köşe (bitişten önce) |
| 12 | 11.41 | Sağ | 13 | 68 | Yay | zikzak 3. köşe |
| 13 | 12.27 | Sol | 31 | 75 | Yay | zikzak 2. köşe |
| 14 | 13.06 | Sağ | 26 | 70 | Yay | zikzak 1. köşe |
| 15 | 14.09 | Sol | 24 | 61 | Yay | zikzak girişi |
| 16 | 14.72 | Sol | 29 | 81 | Yay | sol kenar köşesi |
| 17 | 16.01 | Sol | 32 | 35 | Keskin | yuvarlak kare 3. köşe |
| 18 | 16.78 | Sol | 31 | 45 | Keskin | yuvarlak kare 2. köşe |
| 19 | 17.56 | Sol | 10 | 86 | Yay | yuvarlak kare 1. köşe |
| 20 | 18.81 | Sağ | 2 | 61 | Yay | yuvarlak kare girişi |
| 21 | 19.50 | Sol | 0 | 83 | Yay | sol alt yuvarlak köşe 2 |
| 22 | 20.10 | Sol | 16 | 77 | Yay | sol alt yuvarlak köşe |
| 23 | 21.20 | Sol | 0 | 38 | Keskin | alt basamak |
| 24 | 22.16 | Sağ | 1 | 22 | Keskin | kare çıkışı |
| 25 | 22.86 | Sol | 0 | 6 | Keskin | sağ kare kavşağı (2. geçiş) |
| 26 | 23.36 | Sol | 8 | 67 | Yay | sağ kare 3. köşe |
| 27 | 24.13 | Sol | 0 | 23 | Keskin | sağ kare 2. köşe |
| 28 | 24.89 | Sol | 15 | 81 | Yay | sağ kare 1. köşe |
| 29 | 25.64 | Sağ | 0 | 50 | Yay | sağ kare kavşağı (1. geçiş) |
| 30 | 26.25 | Sol | 14 | 30 | Keskin | sağ kare girişi |
| 31 | 27.59 | Sol | 18 | 87 | Yay | sağ alt yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 49 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 0.08 | 0.12 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.31 | 1.31 | Sol | 63 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.34 | 1.34 | Sağ | 59 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.34 | 1.34 | Sol | 47 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.37 | 1.37 | Sol | 49 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.41 | 1.42 | Sol | 41 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.72 | 1.73 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.75 | 1.75 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.82 | 1.82 | Sol | 65 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.60 | 2.63 | Sağ | 65 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 29 | altı | S viraj 2 | 2.67 sn dönüş başladı (okuma 29), 79° / 401 ms |
| 2.70 | 2.70 | Sağ | 55 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.74 | 2.75 | Sol | 65 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.98 | 2.99 | Sağ | 11 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.02 | 3.02 | Sağ | 39 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.36 | 3.39 | Sağ | 56 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.42 | 3.42 | Sağ | 57 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 3.46 | 3.47 | Sağ | 30 | altı | S viraj 1 | Yeni dönüş yok |
| 3.76 | 3.77 | Sağ | 33 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 3.79 | 3.81 | Sağ | 16 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.68 | 4.69 | Sol | 20 | altı | kesikli bölümün alt köşesi | 4.69 sn dönüş başladı (okuma 20), 69° / 341 ms |
| 4.71 | 4.72 | Sol | 24 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.94 | 4.95 | Sol | 16 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.98 | 4.99 | Sol | 31 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 5.43 | 5.44 | Sol | 8 | altı | kesikli bölüm | 5.44 sn dönüş başladı (okuma 8), 25° / 208 ms |
| 5.48 | 5.53 | Sol | 8 | altı | kesikli bölümün alt köşesi ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 5.58 | 5.59 | Sol | 23 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.91 | 5.97 | Sağ | 43 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.05 | 6.05 | Sol | 21 | altı | sağ üst yuvarlak köşe | 6.05 sn dönüş başladı (okuma 21), 68° / 381 ms |
| 6.07 | 6.07 | Sol | 27 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.35 | 6.36 | Sol | 12 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 6.38 | 6.39 | Sol | 13 | altı | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 6.65 | 6.66 | Sol | 37 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.70 | 6.71 | Sol | 38 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.87 | 6.87 | Sol | 12 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.90 | 6.90 | Sol | 26 | altı | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 7.46 | 7.46 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 7.49 | 7.49 | Sağ | 13 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.70 | 7.71 | Sağ | 38 | üstü veya eşit | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.74 | 7.75 | Sağ | 13 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 8.18 | 8.18 | Sağ | 25 | altı | iç basamak | 8.18 sn dönüş başladı (okuma 25), 97° / 523 ms, keskin köşe |
| 8.20 | 8.20 | Sağ | 32 | altı | iç basamak | Yeni dönüş yok |
| 8.65 | 8.65 | Sağ | 36 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.94 | 8.98 | Sol | 63 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.00 | 9.01 | Sol | 15 | altı | üst kenar sonu köşesi | 9.01 sn dönüş başladı (okuma 15), 85° / 440 ms, keskin köşe |
| 9.03 | 9.04 | Sol | 21 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 9.37 | 9.40 | Sol | 9 | altı | iç basamak ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 10.18 | 10.21 | Sol | 62 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.24 | 10.25 | Sol | 14 | altı | sol üst köşe (bitişten önce) | 10.25 sn dönüş başladı (okuma 14), 142° / 689 ms, keskin köşe |
| 10.27 | 10.27 | Sol | 47 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 10.85 | 10.85 | Sol | 43 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.88 | 10.88 | Sol | 28 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 11.33 | 11.37 | Sağ | 60 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.41 | 11.41 | Sağ | 13 | altı | zikzak 3. köşe | 11.41 sn dönüş başladı (okuma 13), 93° / 472 ms, keskin köşe |
| 11.43 | 11.43 | Sağ | 45 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 11.80 | 11.81 | Sağ | 24 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.83 | 11.84 | Sağ | 11 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.27 | 12.27 | Sol | 31 | altı | zikzak 2. köşe | 12.27 sn dönüş başladı (okuma 31), 92° / 486 ms, keskin köşe |
| 12.67 | 12.68 | Sol | 28 | altı | zikzak 3. köşe ile zikzak 1. köşe arası | Yeni dönüş yok |
| 12.71 | 12.71 | Sol | 43 | üstü veya eşit | zikzak 2. köşe sonrası | Yeni dönüş yok |
| 12.98 | 13.02 | Sağ | 61 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.06 | 13.06 | Sağ | 26 | altı | zikzak 1. köşe | 13.06 sn dönüş başladı (okuma 26), 108° / 536 ms, keskin köşe |
| 13.08 | 13.08 | Sağ | 23 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.51 | 13.52 | Sağ | 20 | altı | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.54 | 13.54 | Sağ | 47 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 13.78 | 13.78 | Sol | 71 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 13.93 | 13.99 | Sağ | 46 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.93 | 14.02 | Sol | 48 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 14.07 | 14.09 | Sol | 24 | altı | zikzak girişi | 14.09 sn dönüş başladı (okuma 24), 41° / 246 ms, keskin köşe |
| 14.13 | 14.18 | Sol | 17 | altı | zikzak girişi | Yeni dönüş yok |
| 14.21 | 14.23 | Sol | 11 | altı | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.28 | 14.28 | Sol | 46 | üstü veya eşit | zikzak 1. köşe ile sol kenar köşesi arası | Yeni dönüş yok |
| 14.68 | 14.70 | Sol | 71 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 14.72 | 14.72 | Sol | 29 | altı | sol kenar köşesi | 14.72 sn dönüş başladı (okuma 29), 91° / 470 ms, keskin köşe |
| 14.75 | 14.75 | Sol | 34 | altı | sol kenar köşesi | Yeni dönüş yok |
| 15.11 | 15.12 | Sol | 13 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.14 | 15.15 | Sol | 26 | altı | zikzak girişi ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 15.46 | 15.46 | Sol | 19 | altı | sol kenar köşesi sonrası | Kavşak |
| 15.46 | 15.46 | Sağ | 28 | altı | sol kenar köşesi sonrası | Kavşak |
| 15.49 | 15.49 | Sağ | 30 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 15.49 | 15.49 | Sol | 36 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 16.01 | 16.01 | Sol | 32 | altı | yuvarlak kare 3. köşe | 16.01 sn dönüş başladı (okuma 32), 80° / 420 ms |
| 16.03 | 16.03 | Sol | 26 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.35 | 16.36 | Sol | 15 | altı | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.38 | 16.38 | Sol | 37 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 16.78 | 16.78 | Sol | 31 | altı | yuvarlak kare 2. köşe | 16.78 sn dönüş başladı (okuma 31), 79° / 412 ms |
| 16.80 | 16.81 | Sol | 12 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 16.84 | 16.84 | Sağ | 62 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 16.87 | 16.88 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.04 | 17.05 | Sol | 71 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.12 | 17.14 | Sol | 9 | altı | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 17.56 | 17.56 | Sol | 10 | altı | yuvarlak kare 1. köşe | 17.56 sn dönüş başladı (okuma 10), 71° / 366 ms |
| 17.58 | 17.59 | Sol | 13 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 17.62 | 17.64 | Sağ | 63 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.84 | 17.85 | Sol | 25 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.88 | 17.89 | Sol | 25 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 18.32 | 18.32 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.32 | 18.32 | Sol | 44 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 18.34 | 18.34 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.34 | 18.34 | Sol | 24 | altı | yuvarlak kare kavşağı (1. geçiş) | Kavşak |
| 18.74 | 18.76 | Sağ | 58 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.80 | 18.80 | Sağ | 42 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.83 | 18.84 | Sağ | 32 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 19.09 | 19.09 | Sağ | 41 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.14 | 19.14 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 19.42 | 19.43 | Sol | 70 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.50 | 19.50 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 19.51 | 19.52 | Sol | 11 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 19.74 | 19.76 | Sol | 10 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.79 | 19.80 | Sol | 24 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.10 | 20.10 | Sol | 16 | altı | sol alt yuvarlak köşe | 20.10 sn dönüş başladı (okuma 16), 74° / 376 ms |
| 20.14 | 20.15 | Sol | 29 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 20.39 | 20.40 | Sol | 29 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 20.43 | 20.45 | Sol | 33 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 21.19 | 21.19 | Sol | 35 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 21.21 | 21.22 | Sol | 12 | altı | alt basamak | Yeni dönüş yok |
| 21.63 | 21.63 | Sol | 56 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 21.65 | 21.66 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 22.15 | 22.15 | Sağ | 40 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 22.17 | 22.17 | Sağ | 23 | altı | kare çıkışı | Yeni dönüş yok |
| 22.56 | 22.56 | Sağ | 43 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.59 | 22.60 | Sağ | 31 | altı | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 22.83 | 22.86 | Sol | 72 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.87 | 22.87 | Sağ | 49 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.88 | 22.88 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.90 | 22.90 | Sağ | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 23.35 | 23.36 | Sol | 8 | altı | sağ kare 3. köşe | 23.36 sn dönüş başladı (okuma 8), 89° / 471 ms, keskin köşe |
| 23.38 | 23.38 | Sol | 60 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 23.76 | 23.76 | Sol | 32 | altı | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 23.78 | 23.78 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 24.09 | 24.12 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 24.14 | 24.14 | Sol | 19 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 24.50 | 24.52 | Sol | 14 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.54 | 24.55 | Sol | 16 | altı | sağ kare 3. köşe ile sağ kare 1. köşe arası | Yeni dönüş yok |
| 24.89 | 24.89 | Sol | 15 | altı | sağ kare 1. köşe | 24.89 sn dönüş başladı (okuma 15), 86° / 461 ms, keskin köşe |
| 24.91 | 24.91 | Sol | 43 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 25.28 | 25.29 | Sol | 13 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 25.31 | 25.31 | Sol | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 25.64 | 25.64 | Sağ | 35 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.64 | 25.64 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 25.66 | 25.66 | Sağ | 22 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 25.66 | 25.67 | Sol | 15 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 25.69 | 25.73 | Sol | 57 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 26.25 | 26.25 | Sol | 14 | altı | sağ kare girişi | 26.25 sn dönüş başladı (okuma 14), 96° / 520 ms, keskin köşe |
| 26.28 | 26.28 | Sol | 53 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 26.69 | 26.69 | Sol | 45 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.72 | 26.72 | Sol | 37 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.53 | 27.55 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 27.58 | 27.59 | Sol | 18 | altı | sağ alt yuvarlak köşe | 27.59 sn dönüş başladı (okuma 18), 67° / 346 ms |
| 27.61 | 27.62 | Sol | 8 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 27.83 | 27.86 | Sol | 12 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 27.89 | 27.90 | Sol | 28 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 28.68 | 29.09 | Sol | 11 | altı | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 29.01 | 29.01 | Sağ | 62 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.4, 9 R90C 2.7, 8 R90C 3.5, 7 L90C 4.7, 6 GAP 5.4, 5 L90C 5.6, 4 L60S 6.7, 3 R60S 7.5, 2 R90S 8.3, 1 L90S 9.1, 34 L90S 10.4, 33 L45S 10.8, 32 R90S 11.5, 31 L90S 12.4, 30 R90S 13.2, 29 L45S 14.2, 28 L90S 14.8, 27 X 15.7, 26 L90C 16.0, 25 L90C 16.8, 24 L90C 17.6, 23 X 18.4, 22 R90C 18.8, 21 L90C 19.5, 20 L90C 20.2, 19 L90S 21.3, 18 R90S 22.3, 17 X 23.0, 16 L90S 23.4, 15 L90S 24.2, 14 L90S 25.0, 13 X 25.8, 12 L90S 26.3, 11 L90C 27.6

Gorseller:
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v24-kosu1_kart.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v24-kosu1_donusler.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v24-kosu1_genel.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v24-kosu1_yon.png
- /home/kuzey/Projeler/fast-lego-follower/docs/analiz/2026-11-25-pb-v24-kosu1_olay1.png
