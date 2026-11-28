# Kosu analizi: 2026-11-28-sim-yarisma-cw-8300

Kaynak: YOGUN bellek kaydi (2305 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 22.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 2.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: 21.23 sn.
Son durum: T. Donus 32 (kose 31, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 9.5 sn. Ani teker komut degisimi 129 (5.7/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (0.00 - 0.83 sn)
Yer: rota 208 mm: onceki eleman 10 R90C (416 mm geride), sonraki 11 R90C (656 mm ileride)
- 300 mm robot yolunda rota 744 mm ilerledi (robot bir bolumu kestirdi/atladi)
```
      +0 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   208 mm
     +10 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   208 mm
     +20 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   209 mm
     +30 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   211 mm
     +40 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   213 mm
     +50 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   216 mm
     +60 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   219 mm
     +70 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   223 mm
     +80 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   227 mm
     +90 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   232 mm
    +100 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   237 mm
    +110 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   242 mm
    +120 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   247 mm
    +130 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   253 mm
    +140 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   259 mm
    +150 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   265 mm
    +160 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   272 mm
    +170 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   278 mm
    +180 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   285 mm
    +190 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   292 mm
    +200 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   299 mm
    +210 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   306 mm
    +220 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   314 mm
    +230 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   321 mm
    +240 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   329 mm
    +250 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   336 mm
    +260 ms T        D/C/E/F  90  90  88  90  komut 1000/1000  yon     +0 rota     +0 hata   -0  rota   344 mm
    +270 ms T        D/C/E/F  90  90  80  90  komut 1000/ 936  yon     +0 rota     +0 hata   -0  rota   352 mm
    +280 ms T        D/C/E/F  90  90  51  90  komut 1000/ 771  yon     +0 rota     +0 hata   -0  rota   360 mm
    +290 ms T        D/C/E/F  90  90  15  90  komut 1000/ 602  yon     +0 rota     +1 hata   -1  rota   592 mm
    +300 ms T        D/C/E/F  90  90   0  90  komut 1000/ 586  yon     +0 rota     +1 hata   -1  rota   795 mm
    +310 ms T        D/C/E/F  90  90   0  90  komut 1000/ 627  yon     -0 rota     +1 hata   -1  rota   831 mm
    +320 ms T        D/C/E/F  90  90   0  90  komut 1000/ 639  yon     -0 rota     +0 hata   -1  rota   838 mm
    +330 ms T        D/C/E/F  90  90   2  85  komut 1000/ 663  yon     -1 rota     +1 hata   -1  rota   846 mm
    +340 ms SAG_BAS  D/C/E/F  90  90  46  15  komut 1000/-850  yon     -1 rota     +0 hata   -1  rota   853 mm
    +350 ms SAG      D/C/E/F  90  90  87   0  komut 1000/-850  yon     -1 rota     -0 hata   -1  rota   860 mm
    +360 ms SAG      D/C/E/F  90  90  90   0  komut 1000/-850  yon     -2 rota     -1 hata   -1  rota   867 mm
    +370 ms SAG      D/C/E/F  90  90  90   0  komut 1000/-850  yon     -3 rota     -3 hata   -1  rota   872 mm
    +380 ms SAG      D/C/E/F  90  90  90  10  komut 1000/-850  yon     -4 rota     -4 hata   -0  rota   878 mm
    +390 ms SAG      D/C/E/F  90  90  90  29  komut 1000/   0  yon     -6 rota     -6 hata   -0  rota   882 mm
    +400 ms SAG      D/C/E/F  90  90  90  56  komut 1000/   0  yon     -8 rota     -7 hata   -0  rota   887 mm
    +410 ms SAG      D/C/E/F  90  90  90  71  komut 1000/   0  yon    -10 rota     -9 hata   -0  rota   892 mm
    +420 ms SAG      D/C/E/F  90  90  90  67  komut 1000/   0  yon    -12 rota    -11 hata   -0  rota   896 mm
    +430 ms SAG      D/C/E/F  90  90  90  78  komut 1000/   0  yon    -14 rota    -14 hata   -0  rota   901 mm
    +440 ms SAG      D/C/E/F  90  90  90  88  komut 1000/   0  yon    -16 rota    -16 hata   -0  rota   905 mm
    +450 ms SAG      D/C/E/F  90  90  90  88  komut 1000/   0  yon    -18 rota    -18 hata   +0  rota   910 mm
    +460 ms SAG      D/C/E/F  90  90  90  88  komut 1000/   0  yon    -21 rota    -21 hata   +0  rota   914 mm
    +470 ms SAG      D/C/E/F  90  90  90  88  komut 1000/   0  yon    -23 rota    -24 hata   +1  rota   919 mm
    +480 ms SAG      D/C/E/F  90  90  90  88  komut 1000/   0  yon    -25 rota    -26 hata   +1  rota   923 mm
    +490 ms SAG      D/C/E/F  90  90  90  88  komut 1000/   0  yon    -28 rota    -28 hata   +1  rota   927 mm
    +500 ms SAG      D/C/E/F  90  90  90  83  komut 1000/   0  yon    -30 rota    -31 hata   +1  rota   932 mm
    +510 ms SAG      D/C/E/F  90  90  90  76  komut 1000/   0  yon    -32 rota    -34 hata   +1  rota   936 mm
    +520 ms SAG      D/C/E/F  90  90  90  58  komut 1000/   0  yon    -35 rota    -36 hata   +1  rota   941 mm
    +530 ms SAG      D/C/E/F  90  90  90  32  komut 1000/   0  yon    -37 rota    -39 hata   +2  rota   945 mm
    +540 ms SAG      D/C/E/F  90  90  90   9  komut 1000/   0  yon    -40 rota    -41 hata   +2  rota   949 mm
    +550 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -42 rota    -44 hata   +2  rota   954 mm
    +560 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -44 rota    -46 hata   +2  rota   958 mm
    +570 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -47 rota    -49 hata   +2  rota   963 mm
    +580 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -49 rota    -51 hata   +2  rota   967 mm
    +590 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -52 rota    -52 hata   +0  rota   968 mm
    +600 ms SAG      D/C/E/F  90  90  90  36  komut 1000/   0  yon    -54 rota    -52 hata   -2  rota   968 mm
    +610 ms SAG      D/C/E/F  90  90  90  79  komut 1000/   0  yon    -56 rota    -54 hata   -2  rota   972 mm
    +620 ms SAG      D/C/E/F  90  90  83  90  komut 1000/   0  yon    -59 rota    -56 hata   -2  rota   976 mm
    +630 ms SAG      D/C/E/F  90  90  50  90  komut 1000/   0  yon    -61 rota    -59 hata   -2  rota   981 mm
    +630 ms SAG      D/C/E/F  90  90  50  90  komut 1000/   0  yon    -61 rota    -59 hata   -2  rota   981 mm
    +640 ms SAG_BIT  D/C/E/F  90  90   9  90  komut  140/1000  yon    -64 rota    -62 hata   -2  rota   985 mm
    +650 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -66 rota    -64 hata   -2  rota   989 mm
    +660 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -68 rota    -67 hata   -1  rota   994 mm
    +670 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -70 rota    -70 hata   -1  rota   998 mm
    +680 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -72 rota    -72 hata   +0  rota  1002 mm
    +690 ms T        D/C/E/F  90  90   0  90  komut 1000/ 796  yon    -73 rota    -75 hata   +1  rota  1007 mm
    +700 ms T        D/C/E/F  90  90  10  90  komut 1000/ 836  yon    -74 rota    -75 hata   +1  rota  1008 mm
    +710 ms T        D/C/E/F  90  90  21  90  komut 1000/ 869  yon    -75 rota    -75 hata   -0  rota  1008 mm
    +720 ms T        D/C/E/F  90  90  36  90  komut 1000/ 930  yon    -76 rota    -78 hata   +2  rota  1014 mm
    +730 ms T        D/C/E/F  90  90  36  90  komut 1000/ 889  yon    -77 rota    -80 hata   +3  rota  1019 mm
    +740 ms T        D/C/E/F  90  90  54  90  komut 1000/ 995  yon    -78 rota    -83 hata   +5  rota  1025 mm
    +750 ms T        D/C/E/F  90  90  61  90  komut 1000/ 996  yon    -79 rota    -85 hata   +6  rota  1031 mm
    +760 ms T        D/C/E/F  90  90  61  90  komut 1000/ 974  yon    -80 rota    -87 hata   +7  rota  1037 mm
    +770 ms T        D/C/E/F  90  90  68  90  komut  988/1000  yon    -80 rota    -88 hata   +8  rota  1043 mm
    +780 ms T        D/C/E/F  90  90  79  90  komut  939/1000  yon    -81 rota    -89 hata   +8  rota  1050 mm
    +790 ms T        D/C/E/F  90  90  79  90  komut  968/1000  yon    -81 rota    -89 hata   +8  rota  1057 mm
    +800 ms T        D/C/E/F  90  90  79  90  komut  976/1000  yon    -82 rota    -90 hata   +8  rota  1063 mm
    +810 ms T        D/C/E/F  90  90  79  90  komut  983/1000  yon    -82 rota    -90 hata   +7  rota  1070 mm
    +820 ms T        D/C/E/F  90  90  79  90  komut  989/1000  yon    -83 rota    -90 hata   +7  rota  1078 mm
    +830 ms T        D/C/E/F  90  90  79  90  komut  994/1000  yon    -83 rota    -90 hata   +7  rota  1085 mm
    +840 ms T        D/C/E/F  90  90  79  90  komut  999/1000  yon    -83 rota    -90 hata   +6  rota  1092 mm
    +850 ms T        D/C/E/F  90  90  79  90  komut 1000/ 995  yon    -84 rota    -90 hata   +6  rota  1100 mm
    +860 ms T        D/C/E/F  90  90  79  90  komut 1000/ 992  yon    -84 rota    -90 hata   +6  rota  1107 mm
    +870 ms T        D/C/E/F  90  90  75  90  komut 1000/ 963  yon    -84 rota    -90 hata   +6  rota  1115 mm
```

## Kavsaklar
- eleman 13 X, 2.1 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 17 X, 4.2 sn: K algisi yok, donus [('SOL', 80)], yon degisimi -2 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X, 8.0 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 27 X, 10.1 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  818 |  6.5 /  2.1 |  3.2 | 0 | 100% | 0
12 R90S  -> 13 X     |  388 |  709 |  7.4 /  2.4 |  4.6 | 3 |  91% | 1
13 X     -> 14 R90S  |  288 |  816 |  1.5 /  0.4 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  750 |  3.6 /  1.3 |  6.2 | 1 |  87% | 0
18 L90S  -> 19 R90S  |  340 |  669 |  5.7 /  1.9 | 11.5 | 0 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  776 |  4.6 /  1.4 |  3.1 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 |  832 |  5.4 /  1.6 |  0.0 | 0 |  95% | 0
23 X     -> 24 R90C  |  280 |  853 |  0.3 /  0.1 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  775 |  6.5 /  2.1 |  8.1 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  773 |  1.8 /  0.5 |  0.0 | 1 |  91% | 1
30 L90S  -> 31 R90S  |  316 |  638 |  3.2 /  1.1 | 19.6 | 0 | 100% | 0
31 R90S  -> 32 L90S  |  316 |  750 |  1.0 /  0.3 |  0.0 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  706 |  5.2 /  1.8 |  8.8 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  809 |  3.1 /  0.8 |  0.0 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  600 |  3.5 /  1.1 |  0.0 | 0 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  791 |  5.0 /  1.5 |  0.0 | 0 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  803 |  6.0 /  1.9 |  3.9 | 0 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  823 |  5.0 /  1.5 |  3.9 | 1 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  837 |  6.3 /  1.6 |  1.1 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.34 | SAG |  -63 |  300 | 11 R90C (-11) | kose | 90/90/46/15
  1.26 | SAG |  -80 |  386 | 12 R90S (-48) | kose | 90/90/90/10
  1.96 | SAG |   +0 |    6 | 12 R90S (+242) | kose | 86/90/61/28
  2.38 | SAG |  -80 |  396 | 14 R90S (-49) | kose | 90/86/90/28
  2.96 | SAG |  -68 |  358 | 15 R90S (-29) | kose | 90/0/90/28
  3.51 | SAG |  -77 |  374 | 15 R90S (+160) | kose | 90/79/90/28
  4.38 | SOL |  +80 |  398 | 17 X (+32) | kavsakta | 10/90/79/90
  5.10 | SAG |  -70 |  342 | 19 R90S (-35) | kose | 90/61/86/10
  6.08 | SAG |  -63 |  302 | 20 R90C (-10) | kose | 90/90/35/13
  6.48 | SAG |  -72 |  344 | 21 R90C (-64) | kose | 90/90/7/24
  7.11 | SOL |  +57 |  280 | 22 L90C (-9) | kose | 28/50/90/90
  8.34 | SAG |  -66 |  316 | 24 R90C (-29) | kose | 90/90/42/20
  8.84 | SAG |  -66 |  312 | 25 R90C (-62) | kose | 90/90/11/25
  9.42 | SAG |  -66 |  308 | 26 R90C (-80) | kose | 90/90/23/26
  9.94 | SAG |   -1 |   16 | 26 R90C (+213) | kose | 90/90/79/17
 10.49 | SAG |  -74 |  368 | 28 R90S (-39) | kose | 90/36/90/28
 11.01 | SAG |  -22 |  130 | 29 R45S (-10) | kose | 90/90/90/31
 11.51 | SOL |  +76 |  382 | 30 L90S (-98) | kose | 18/87/49/90
 12.18 | SAG |  -68 |  326 | 31 R90S (-27) | kose | 90/87/86/14
 12.80 | SOL |  +74 |  364 | 32 L90S (-50) | kose | 21/87/90/90
 13.55 | SAG |  -23 |  136 | 33 R45S (-16) | kose | 90/90/90/25
 13.77 | SAG |  -77 |  372 | 33 R45S (+77) | kose | 90/90/77/25
 14.80 | SAG |  -79 |  380 | 1 R90S (-44) | kose | 90/90/90/22
 15.46 | SOL |  +70 |  338 | 2 L90S (-25) | kose | 28/90/90/90
 15.98 | SOL |  +32 |  184 | 3 L60S (-136) | kose | 21/0/90/90
 16.68 | SAG |  -35 |  192 | 4 R60S (-34) | kose | 90/90/0/26
 17.17 | SAG |  -65 |  306 | 5 R90C (-52) | kose | 90/90/44/22
 18.27 | SAG |  -66 |  314 | 7 R90C (-12) | kose | 90/90/43/24
 19.16 | SOL |  +65 |  310 | 8 L90C (-15) | kose | 31/42/90/90
 19.64 | SOL |  +67 |  316 | 9 L90C (-65) | kose | 28/12/90/90
 20.54 | SAG |  -66 |  316 | 10 R90C (-15) | kose | 90/90/46/17
 22.20 | SAG |  -64 |  304 | 11 R90C (-15) | kose | 90/90/48/31

## Numaralı dış sensör dönüşleri
İlk tur: 31 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.34 | Sağ | 15 | 46 | Keskin | sağ alt yuvarlak köşe |
| 2 | 1.26 | Sağ | 10 | 90 | Yay | sağ kare girişi |
| 3 | 1.96 | Sağ | 28 | 61 | Yay | sağ kare girişi |
| 4 | 2.38 | Sağ | 28 | 90 | Yay | sağ kare 1. köşe |
| 5 | 2.96 | Sağ | 28 | 90 | Yay | sağ kare 2. köşe |
| 6 | 3.51 | Sağ | 28 | 90 | Yay | sağ kare 2. köşe |
| 7 | 4.38 | Sol | 10 | 90 | Yay | sağ kare kavşağı (2. geçiş) |
| 8 | 5.10 | Sağ | 10 | 86 | Yay | alt basamak |
| 9 | 6.08 | Sağ | 13 | 35 | Keskin | sol alt yuvarlak köşe |
| 10 | 6.48 | Sağ | 24 | 7 | Keskin | sol alt yuvarlak köşe 2 |
| 11 | 7.11 | Sol | 28 | 50 | Yay | yuvarlak kare girişi |
| 12 | 8.34 | Sağ | 20 | 42 | Keskin | yuvarlak kare 1. köşe |
| 13 | 8.84 | Sağ | 25 | 11 | Keskin | yuvarlak kare 2. köşe |
| 14 | 9.42 | Sağ | 26 | 23 | Keskin | yuvarlak kare 3. köşe |
| 15 | 9.94 | Sağ | 17 | 79 | Yay | yuvarlak kare 3. köşe |
| 16 | 10.49 | Sağ | 28 | 90 | Yay | sol kenar köşesi |
| 17 | 11.01 | Sağ | 31 | 90 | Yay | zikzak girişi |
| 18 | 11.51 | Sol | 18 | 87 | Yay | zikzak 1. köşe |
| 19 | 12.18 | Sağ | 14 | 86 | Yay | zikzak 2. köşe |
| 20 | 12.80 | Sol | 21 | 87 | Yay | zikzak 3. köşe |
| 21 | 13.55 | Sağ | 25 | 90 | Yay | zikzak çıkışı |
| 22 | 13.77 | Sağ | 25 | 77 | Yay | zikzak çıkışı |
| 23 | 14.80 | Sağ | 22 | 90 | Yay | üst kenar sonu köşesi |
| 24 | 15.46 | Sol | 28 | 90 | Yay | iç basamak |
| 25 | 15.98 | Sol | 21 | 0 | Keskin | çapraz başlangıcı |
| 26 | 16.68 | Sağ | 26 | 0 | Keskin | çapraz sonu |
| 27 | 17.17 | Sağ | 22 | 44 | Keskin | sağ üst yuvarlak köşe |
| 28 | 18.27 | Sağ | 24 | 43 | Keskin | kesikli bölümün alt köşesi |
| 29 | 19.16 | Sol | 31 | 42 | Keskin | S viraj 1 |
| 30 | 19.64 | Sol | 28 | 12 | Keskin | S viraj 2 |
| 31 | 20.54 | Sağ | 17 | 46 | Keskin | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.34 | 0.34 | Sağ | 15 | altı | sağ alt yuvarlak köşe | 0.34 sn dönüş başladı (okuma 15), 63° / 300 ms |
| 0.38 | 0.42 | Sağ | 10 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.52 | 0.54 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.60 | 0.60 | Sağ | 36 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.26 | 1.26 | Sağ | 10 | altı | sağ kare girişi | 1.26 sn dönüş başladı (okuma 10), 80° / 386 ms, keskin köşe |
| 1.28 | 1.28 | Sağ | 10 | altı | sağ kare girişi | Yeni dönüş yok |
| 1.56 | 1.56 | Sağ | 28 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.60 | 1.60 | Sağ | 28 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.96 | 1.96 | Sağ | 28 | altı | sağ kare girişi | 1.96 sn dönüş başladı (okuma 28), 0° / 6 ms, keskin köşe |
| 1.96 | 1.96 | Sol | 42 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 1.98 | 1.98 | Sağ | 53 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 1.99 | 1.99 | Sol | 61 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.38 | 2.38 | Sağ | 28 | altı | sağ kare 1. köşe | 2.38 sn dönüş başladı (okuma 28), 80° / 396 ms, keskin köşe |
| 2.69 | 2.69 | Sağ | 28 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.73 | 2.73 | Sağ | 28 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.96 | 2.96 | Sağ | 28 | altı | sağ kare 2. köşe | 2.96 sn dönüş başladı (okuma 28), 68° / 358 ms, keskin köşe |
| 2.99 | 3.00 | Sağ | 10 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 3.22 | 3.23 | Sağ | 10 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.27 | 3.28 | Sağ | 10 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.50 | 3.51 | Sağ | 28 | altı | sağ kare 2. köşe | 3.51 sn dönüş başladı (okuma 28), 77° / 374 ms, keskin köşe |
| 3.54 | 3.54 | Sağ | 28 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 3.79 | 3.79 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.84 | 3.84 | Sağ | 36 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.05 | 4.06 | Sol | 10 | altı | sağ kare 3. köşe sonrası | Kavşak |
| 4.06 | 4.06 | Sağ | 21 | altı | sağ kare 3. köşe sonrası | Kavşak |
| 4.38 | 4.38 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) | 4.38 sn dönüş başladı (okuma 10), 80° / 398 ms |
| 4.40 | 4.40 | Sol | 10 | altı | kare çıkışı | Yeni dönüş yok |
| 4.69 | 4.69 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.73 | 4.73 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.10 | 5.10 | Sağ | 10 | altı | alt basamak | 5.10 sn dönüş başladı (okuma 10), 70° / 342 ms, keskin köşe |
| 5.13 | 5.13 | Sağ | 49 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 5.35 | 5.35 | Sağ | 32 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.40 | 5.40 | Sağ | 36 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.08 | 6.08 | Sağ | 13 | altı | sol alt yuvarlak köşe | 6.08 sn dönüş başladı (okuma 13), 63° / 302 ms |
| 6.12 | 6.14 | Sağ | 27 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 6.27 | 6.29 | Sağ | 9 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.34 | 6.35 | Sağ | 11 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.47 | 6.48 | Sağ | 24 | altı | sol alt yuvarlak köşe 2 | 6.48 sn dönüş başladı (okuma 24), 72° / 344 ms |
| 6.57 | 6.61 | Sağ | 11 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.70 | 6.72 | Sağ | 10 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.78 | 6.79 | Sağ | 9 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.11 | 7.11 | Sol | 28 | altı | yuvarlak kare girişi | 7.11 sn dönüş başladı (okuma 28), 57° / 280 ms |
| 7.16 | 7.28 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.35 | 7.35 | Sol | 27 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.89 | 7.89 | Sağ | 26 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Kavşak |
| 7.89 | 7.89 | Sol | 9 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Kavşak |
| 7.91 | 7.91 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 7.91 | 7.91 | Sol | 36 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.34 | 8.34 | Sağ | 20 | altı | yuvarlak kare 1. köşe | 8.34 sn dönüş başladı (okuma 20), 66° / 316 ms |
| 8.38 | 8.39 | Sağ | 32 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.55 | 8.56 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.61 | 8.62 | Sağ | 12 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.84 | 8.84 | Sağ | 25 | altı | yuvarlak kare 2. köşe | 8.84 sn dönüş başladı (okuma 25), 66° / 312 ms |
| 8.90 | 8.94 | Sağ | 13 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.03 | 9.05 | Sağ | 10 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 9.11 | 9.12 | Sağ | 21 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 9.42 | 9.42 | Sağ | 26 | altı | yuvarlak kare 3. köşe | 9.42 sn dönüş başladı (okuma 26), 66° / 308 ms |
| 9.48 | 9.52 | Sağ | 25 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 9.60 | 9.63 | Sağ | 9 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.69 | 9.69 | Sağ | 36 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.94 | 9.94 | Sağ | 17 | altı | yuvarlak kare 3. köşe | 9.94 sn dönüş başladı (okuma 17), 1° / 16 ms |
| 9.96 | 9.96 | Sol | 37 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 9.97 | 9.97 | Sağ | 22 | altı | yuvarlak kare 3. köşe sonrası | Kavşak |
| 10.49 | 10.49 | Sağ | 28 | altı | sol kenar köşesi | 10.49 sn dönüş başladı (okuma 28), 74° / 368 ms, keskin köşe |
| 10.52 | 10.52 | Sağ | 53 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 10.76 | 10.77 | Sağ | 28 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.81 | 10.81 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.00 | 11.01 | Sağ | 31 | altı | zikzak girişi | 11.01 sn dönüş başladı (okuma 31), 22° / 130 ms, keskin köşe |
| 11.06 | 11.08 | Sağ | 11 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.51 | 11.51 | Sol | 18 | altı | zikzak 1. köşe | 11.51 sn dönüş başladı (okuma 18), 76° / 382 ms, keskin köşe |
| 11.54 | 11.54 | Sol | 74 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.80 | 11.80 | Sol | 49 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.85 | 11.85 | Sol | 49 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 12.18 | 12.18 | Sağ | 14 | altı | zikzak 2. köşe | 12.18 sn dönüş başladı (okuma 14), 68° / 326 ms, keskin köşe |
| 12.21 | 12.21 | Sağ | 22 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.40 | 12.41 | Sağ | 39 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.46 | 12.47 | Sağ | 11 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.80 | 12.80 | Sol | 21 | altı | zikzak 3. köşe | 12.80 sn dönüş başladı (okuma 21), 74° / 364 ms, keskin köşe |
| 12.83 | 12.83 | Sol | 54 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 13.07 | 13.08 | Sol | 11 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.12 | 13.12 | Sol | 28 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.55 | 13.55 | Sağ | 25 | altı | zikzak çıkışı | 13.55 sn dönüş başladı (okuma 25), 23° / 136 ms, keskin köşe |
| 13.63 | 13.64 | Sağ | 14 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.77 | 13.77 | Sağ | 25 | altı | zikzak çıkışı | 13.77 sn dönüş başladı (okuma 25), 77° / 372 ms, keskin köşe |
| 13.81 | 13.82 | Sağ | 10 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 14.04 | 14.05 | Sağ | 28 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.10 | 14.10 | Sağ | 32 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.80 | 14.80 | Sağ | 22 | altı | üst kenar sonu köşesi | 14.80 sn dönüş başladı (okuma 22), 79° / 380 ms, keskin köşe |
| 14.83 | 14.83 | Sağ | 69 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 15.09 | 15.09 | Sağ | 44 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.14 | 15.14 | Sağ | 70 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.46 | 15.46 | Sol | 28 | altı | iç basamak | 15.46 sn dönüş başladı (okuma 28), 70° / 338 ms, keskin köşe |
| 15.49 | 15.49 | Sol | 25 | altı | iç basamak | Yeni dönüş yok |
| 15.70 | 15.71 | Sol | 9 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.75 | 15.76 | Sol | 10 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.98 | 15.98 | Sol | 21 | altı | çapraz başlangıcı | 15.98 sn dönüş başladı (okuma 21), 32° / 184 ms, keskin köşe |
| 16.12 | 16.13 | Sol | 24 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 16.68 | 16.68 | Sağ | 26 | altı | çapraz sonu | 16.68 sn dönüş başladı (okuma 26), 35° / 192 ms, keskin köşe |
| 16.72 | 16.76 | Sağ | 9 | altı | çapraz sonu | Yeni dönüş yok |
| 16.83 | 16.83 | Sağ | 44 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 17.17 | 17.17 | Sağ | 22 | altı | sağ üst yuvarlak köşe | 17.17 sn dönüş başladı (okuma 22), 65° / 306 ms |
| 17.22 | 17.26 | Sağ | 25 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 17.35 | 17.37 | Sağ | 19 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 17.44 | 17.44 | Sağ | 62 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 18.27 | 18.27 | Sağ | 24 | altı | kesikli bölümün alt köşesi | 18.27 sn dönüş başladı (okuma 24), 66° / 314 ms |
| 18.31 | 18.33 | Sağ | 26 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 18.47 | 18.49 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 18.54 | 18.55 | Sağ | 9 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 19.16 | 19.16 | Sol | 31 | altı | S viraj 1 | 19.16 sn dönüş başladı (okuma 31), 65° / 310 ms |
| 19.20 | 19.23 | Sol | 14 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.35 | 19.37 | Sol | 21 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.43 | 19.43 | Sol | 32 | altı | S viraj 2 | Yeni dönüş yok |
| 19.63 | 19.64 | Sol | 28 | altı | S viraj 2 | 19.64 sn dönüş başladı (okuma 28), 67° / 316 ms |
| 19.72 | 19.76 | Sol | 20 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 19.82 | 19.85 | Sol | 14 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 19.92 | 19.92 | Sol | 36 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 20.54 | 20.54 | Sağ | 17 | altı | S viraj sonu | 20.54 sn dönüş başladı (okuma 17), 66° / 316 ms |
| 20.58 | 20.59 | Sağ | 34 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.75 | 20.76 | Sağ | 9 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.81 | 20.82 | Sağ | 10 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.19 | 22.20 | Sağ | 31 | altı | sağ alt yuvarlak köşe | 22.20 sn dönüş başladı (okuma 31), 64° / 304 ms |
| 22.24 | 22.27 | Sağ | 18 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 22.39 | 22.41 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 22.46 | 22.47 | Sağ | 10 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.4, 12 R90S 1.3, 13 X 2.1, 14 R90S 2.5, 15 R90S 3.0, 16 R90S 3.6, 17 X 4.3, 18 L90S 4.5, 19 R90S 5.2, 20 R90C 6.1, 21 R90C 6.6, 22 L90C 7.1, 23 X 8.1, 24 R90C 8.4, 25 R90C 8.9, 26 R90C 9.5, 27 X 10.2, 28 R90S 10.6, 29 R45S 11.0, 30 L90S 11.6, 31 R90S 12.2, 32 L90S 12.9, 33 R45S 13.6, 34 R90S 13.9, 1 R90S 14.9, 2 L90S 15.5, 3 L60S 16.1, 4 R60S 16.7, 5 R90C 17.2, 6 GAP 17.7, 7 R90C 18.3, 8 L90C 19.2, 9 L90C 19.7, 10 R90C 20.6

Gorseller:
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8300_kart.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8300_donusler.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8300_genel.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8300_yon.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8300_olay1.png
