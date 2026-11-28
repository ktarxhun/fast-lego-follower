# Kosu analizi: 2026-11-28-sim-yarisma-cw-8350

Kaynak: YOGUN bellek kaydi (2289 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 22.5 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 28.
Hizalama: robot ve rota yonu arasinda ortalama 2.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: 21.09 sn.
Son durum: T. Donus 35 (kose 33, duzlukte duzeltme 2, kavsakta 0, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 8.7 sn. Ani teker komut degisimi 141 (6.3/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (0.00 - 0.82 sn)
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
    +150 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   266 mm
    +160 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   272 mm
    +170 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   279 mm
    +180 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   286 mm
    +190 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   292 mm
    +200 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   300 mm
    +210 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   307 mm
    +220 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   314 mm
    +230 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   322 mm
    +240 ms T        D/C/E/F  90  90  90  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   329 mm
    +250 ms T        D/C/E/F  90  90  89  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   337 mm
    +260 ms T        D/C/E/F  90  90  88  90  komut 1000/1000  yon     +0 rota     +1 hata   -1  rota   345 mm
    +270 ms T        D/C/E/F  90  90  78  90  komut 1000/ 923  yon     +0 rota     +1 hata   -1  rota   353 mm
    +280 ms T        D/C/E/F  90  90  46  90  komut 1000/ 743  yon     +0 rota     +1 hata   -1  rota   361 mm
    +290 ms T        D/C/E/F  90  90   9  90  komut 1000/ 574  yon     +0 rota     +1 hata   -1  rota   368 mm
    +300 ms T        D/C/E/F  90  90   0  90  komut 1000/ 599  yon     +0 rota     +1 hata   -1  rota   600 mm
    +310 ms T        D/C/E/F  90  90   0  90  komut 1000/ 629  yon     -0 rota     +1 hata   -1  rota   832 mm
    +320 ms T        D/C/E/F  90  90   0  90  komut 1000/ 641  yon     -0 rota     +1 hata   -1  rota   839 mm
    +330 ms T        D/C/E/F  90  90  10  81  komut 1000/ 676  yon     -1 rota     +1 hata   -2  rota   847 mm
    +338 ms SAG_BAS  D/C/E/F  90  90  45  25  komut 1000/-850  yon     -1 rota     +1 hata   -2  rota   853 mm
    +348 ms SAG      D/C/E/F  90  90  87   0  komut 1000/-850  yon     -1 rota     +0 hata   -2  rota   860 mm
    +358 ms SAG      D/C/E/F  90  90  90   0  komut 1000/-850  yon     -2 rota     -1 hata   -1  rota   866 mm
    +368 ms SAG      D/C/E/F  90  90  90   0  komut 1000/-850  yon     -3 rota     -2 hata   -1  rota   872 mm
    +378 ms SAG      D/C/E/F  90  90  90  10  komut 1000/-850  yon     -4 rota     -3 hata   -1  rota   877 mm
    +388 ms SAG      D/C/E/F  90  90  90  29  komut 1000/   0  yon     -6 rota     -5 hata   -1  rota   882 mm
    +398 ms SAG      D/C/E/F  90  90  90  38  komut 1000/   0  yon     -8 rota     -7 hata   -1  rota   887 mm
    +408 ms SAG      D/C/E/F  90  90  90  52  komut 1000/   0  yon    -10 rota     -9 hata   -1  rota   891 mm
    +418 ms SAG      D/C/E/F  90  90  90  57  komut 1000/   0  yon    -12 rota    -11 hata   -1  rota   896 mm
    +428 ms SAG      D/C/E/F  90  90  90  60  komut 1000/   0  yon    -15 rota    -13 hata   -1  rota   901 mm
    +438 ms SAG      D/C/E/F  90  90  90  76  komut 1000/   0  yon    -17 rota    -15 hata   -1  rota   905 mm
    +448 ms SAG      D/C/E/F  90  90  90  76  komut 1000/   0  yon    -19 rota    -18 hata   -1  rota   910 mm
    +458 ms SAG      D/C/E/F  90  90  90  76  komut 1000/   0  yon    -22 rota    -20 hata   -1  rota   914 mm
    +468 ms SAG      D/C/E/F  90  90  90  64  komut 1000/   0  yon    -24 rota    -23 hata   -1  rota   919 mm
    +478 ms SAG      D/C/E/F  90  90  90  58  komut 1000/   0  yon    -27 rota    -26 hata   -1  rota   923 mm
    +488 ms SAG      D/C/E/F  90  90  90  32  komut 1000/   0  yon    -30 rota    -28 hata   -1  rota   928 mm
    +498 ms SAG      D/C/E/F  90  90  90  25  komut 1000/   0  yon    -32 rota    -31 hata   -1  rota   932 mm
    +508 ms SAG      D/C/E/F  90  90  90   9  komut 1000/   0  yon    -35 rota    -33 hata   -2  rota   936 mm
    +518 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -37 rota    -36 hata   -2  rota   941 mm
    +528 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -40 rota    -38 hata   -2  rota   945 mm
    +538 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -42 rota    -41 hata   -2  rota   950 mm
    +548 ms SAG      D/C/E/F  90  90  90   0  komut 1000/   0  yon    -45 rota    -43 hata   -2  rota   954 mm
    +558 ms SAG      D/C/E/F  90  90  90  10  komut 1000/   0  yon    -48 rota    -46 hata   -2  rota   958 mm
    +568 ms SAG      D/C/E/F  90  90  88  53  komut 1000/   0  yon    -50 rota    -48 hata   -2  rota   963 mm
    +578 ms SAG      D/C/E/F  90  90  76  90  komut 1000/   0  yon    -53 rota    -51 hata   -2  rota   967 mm
    +586 ms SAG      D/C/E/F  90  90  50  90  komut 1000/   0  yon    -55 rota    -53 hata   -2  rota   971 mm
    +596 ms SAG_BIT  D/C/E/F  90  90   9  90  komut  140/1000  yon    -58 rota    -55 hata   -3  rota   975 mm
    +606 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -60 rota    -58 hata   -2  rota   979 mm
    +616 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -63 rota    -61 hata   -2  rota   984 mm
    +626 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -65 rota    -63 hata   -2  rota   988 mm
    +636 ms T        D/C/E/F  90  90   0  90  komut  140/1000  yon    -66 rota    -65 hata   -1  rota   992 mm
    +646 ms T        D/C/E/F  90  90   0  90  komut 1000/ 803  yon    -68 rota    -68 hata   +1  rota   997 mm
    +656 ms T        D/C/E/F  90  90   0  90  komut 1000/ 776  yon    -69 rota    -70 hata   +1  rota  1000 mm
    +666 ms T        D/C/E/F  90  90   0  90  komut 1000/ 758  yon    -70 rota    -70 hata   -0  rota  1000 mm
    +676 ms T        D/C/E/F  90  90   3  90  komut 1000/ 765  yon    -71 rota    -70 hata   -1  rota  1000 mm
    +686 ms T        D/C/E/F  90  90  10  90  komut 1000/ 795  yon    -72 rota    -71 hata   -1  rota  1001 mm
    +696 ms T        D/C/E/F  90  90  10  90  komut 1000/ 775  yon    -73 rota    -74 hata   +1  rota  1007 mm
    +706 ms T        D/C/E/F  90  90  10  90  komut 1000/ 771  yon    -74 rota    -75 hata   +1  rota  1008 mm
    +716 ms T        D/C/E/F  90  90  10  90  komut 1000/ 767  yon    -75 rota    -75 hata   -0  rota  1008 mm
    +726 ms T        D/C/E/F  90  90  10  90  komut 1000/ 765  yon    -75 rota    -75 hata   -0  rota  1009 mm
    +736 ms T        D/C/E/F  90  90  10  90  komut 1000/ 764  yon    -76 rota    -78 hata   +2  rota  1015 mm
    +746 ms T        D/C/E/F  90  90  21  90  komut 1000/ 833  yon    -77 rota    -81 hata   +4  rota  1021 mm
    +756 ms T        D/C/E/F  90  90  28  90  komut 1000/ 854  yon    -78 rota    -83 hata   +6  rota  1028 mm
    +766 ms T        D/C/E/F  90  90  28  90  komut 1000/ 838  yon    -78 rota    -85 hata   +7  rota  1034 mm
    +776 ms T        D/C/E/F  90  90  36  90  komut 1000/ 886  yon    -79 rota    -87 hata   +8  rota  1041 mm
    +786 ms T        D/C/E/F  90  90  36  90  komut 1000/ 868  yon    -80 rota    -88 hata   +8  rota  1048 mm
    +796 ms T        D/C/E/F  90  90  36  90  komut 1000/ 865  yon    -81 rota    -89 hata   +8  rota  1055 mm
    +806 ms T        D/C/E/F  90  90  54  90  komut 1000/ 976  yon    -81 rota    -89 hata   +8  rota  1062 mm
    +816 ms T        D/C/E/F  90  90  54  90  komut 1000/ 936  yon    -82 rota    -89 hata   +7  rota  1069 mm
    +826 ms T        D/C/E/F  90  90  61  90  komut 1000/ 976  yon    -82 rota    -89 hata   +7  rota  1077 mm
    +836 ms T        D/C/E/F  90  90  61  90  komut 1000/ 957  yon    -83 rota    -89 hata   +6  rota  1084 mm
    +846 ms T        D/C/E/F  90  90  79  90  komut  931/1000  yon    -84 rota    -89 hata   +6  rota  1092 mm
    +856 ms T        D/C/E/F  90  90  79  90  komut  973/1000  yon    -84 rota    -89 hata   +5  rota  1099 mm
```

## Kavsaklar
- eleman 13 X, 2.0 sn: K algisi yok, donus -, yon degisimi -3 -> duz gecti
- eleman 17 X, 4.0 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 7.9 sn: K algisi yok, donus -, yon degisimi -4 -> duz gecti
- eleman 27 X, 10.0 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  831 |  4.9 /  1.2 |  3.4 | 0 | 100% | 0
12 R90S  -> 13 X     |  388 |  714 |  5.1 /  1.6 | 10.5 | 3 |  89% | 1
13 X     -> 14 R90S  |  288 |  822 |  2.6 /  0.9 |  6.8 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  692 |  1.0 /  0.3 |  0.0 | 2 |  75% | 1
18 L90S  -> 19 R90S  |  340 |  693 |  4.6 /  1.6 | 10.3 | 1 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  786 |  5.1 /  1.7 |  3.0 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 |  810 |  5.5 /  1.5 |  3.3 | 0 |  92% | 1
23 X     -> 24 R90C  |  280 |  811 |  1.9 /  0.6 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  733 |  8.4 /  2.5 | 10.1 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  781 |  6.9 /  2.2 |  6.1 | 1 |  91% | 1
30 L90S  -> 31 R90S  |  316 |  658 |  3.3 /  1.1 |  0.0 | 0 | 100% | 0
31 R90S  -> 32 L90S  |  316 |  764 |  0.9 /  0.3 |  0.0 | 0 |  93% | 1
32 L90S  -> 33 R45S  |  324 |  741 |  2.4 /  0.9 |  7.9 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  808 |  7.6 /  2.7 |  2.5 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  660 |  3.8 /  1.3 | 15.2 | 0 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  780 |  5.0 /  1.5 |  0.0 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  797 |  7.0 /  2.4 |  4.0 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  800 |  3.4 /  0.9 |  0.0 | 0 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  853 |  6.2 /  1.5 |  0.0 | 0 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.34 | SAG |  -57 |  258 | 11 R90C (-11) | kose | 90/90/45/25
  1.24 | SAG |  -75 |  340 | 12 R90S (-44) | kose | 90/90/79/28
  1.90 | SAG |   -0 |   10 | 12 R90S (+254) | kose | 90/90/28/28
  2.33 | SAG |  -78 |  354 | 14 R90S (-53) | kose | 90/90/90/28
  2.88 | SAG |  -70 |  348 | 14 R90S (+159) | kose | 90/21/90/28
  3.42 | SAG |  -74 |  340 | 15 R90S (+162) | kose | 90/79/90/28
  3.95 | SAG |   +0 |    6 | 16 R90S (+154) | kose | 79/61/90/10
  4.27 | SOL |  +73 |  344 | 18 L90S (-48) | kose | 28/90/54/90
  4.95 | SAG |  -67 |  318 | 19 R90S (-31) | kose | 90/14/79/10
  5.92 | SAG |  -59 |  266 | 20 R90C (-7) | kose | 90/90/42/15
  6.30 | SAG |  -68 |  302 | 21 R90C (-72) | kose | 90/90/1/25
  6.91 | SOL |  +52 |  252 | 22 L90C (-30) | kose | 28/67/90/90
  7.70 | SOL |   +0 |    8 | - | duzeltme | 25/90/90/32
  8.18 | SAG |  -61 |  280 | 24 R90C (-18) | kose | 90/90/46/13
  8.65 | SAG |  -63 |  276 | 25 R90C (-65) | kose | 90/90/17/28
  9.24 | SAG |  -57 |  248 | 26 R90C (-109) | kose | 90/90/22/25
  9.73 | SAG |   -2 |   24 | 26 R90C (+187) | kose | 90/90/0/19
 10.31 | SAG |  -66 |  308 | 28 R90S (-31) | kose | 90/36/90/28
 10.78 | SAG |  -23 |  128 | 29 R45S (-103) | kose | 90/90/79/21
 11.30 | SOL |  +74 |  342 | 30 L90S (-85) | kose | 18/90/90/90
 11.95 | SAG |  -65 |  304 | 31 R90S (-26) | kose | 90/43/72/14
 12.55 | SOL |  +69 |  322 | 32 L90S (-79) | kose | 28/88/88/90
 13.26 | SAG |  -23 |  132 | 33 R45S (-22) | kose | 90/90/90/27
 13.49 | SAG |  -71 |  328 | 33 R45S (+76) | kose | 90/90/88/18
 14.49 | SAG |  -76 |  350 | 1 R90S (-50) | kose | 90/76/90/27
 15.14 | SOL |  +65 |  302 | 2 L90S (-30) | kose | 10/79/62/90
 15.63 | SOL |  +31 |  168 | 3 L60S (-133) | kose | 31/0/90/90
 16.33 | SAG |  -32 |  164 | 4 R60S (-25) | kose | 90/90/0/26
 16.81 | SAG |  -57 |  254 | 5 R90C (-62) | kose | 90/90/44/26
 17.70 | SAG |  -37 |  194 | 6 GAP (+228) | duzeltme | 90/90/90/27
 18.13 | SAG |  -59 |  340 | 7 R90C (-63) | kose | 90/90/0/13
 19.05 | SOL |  +58 |  262 | 8 L90C (-10) | kose | 30/54/90/90
 19.49 | SOL |  +65 |  284 | 9 L90C (-93) | kose | 17/18/90/90
 20.41 | SAG |  -56 |  252 | 10 R90C (-11) | kose | 90/90/36/28
 22.02 | SAG |  -62 |  278 | 11 R90C (-14) | kose | 90/90/46/15

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 14 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.34 | Sağ | 25 | 45 | Keskin | sağ alt yuvarlak köşe |
| 2 | 1.24 | Sağ | 28 | 79 | Yay | sağ kare girişi |
| 3 | 1.90 | Sağ | 28 | 28 | Keskin | sağ kare girişi |
| 4 | 2.33 | Sağ | 28 | 90 | Yay | sağ kare 1. köşe |
| 5 | 2.88 | Sağ | 28 | 90 | Yay | sağ kare 1. köşe |
| 6 | 3.42 | Sağ | 28 | 90 | Yay | sağ kare 2. köşe |
| 7 | 3.95 | Sağ | 10 | 90 | Yay | sağ kare 3. köşe |
| 8 | 4.27 | Sol | 28 | 90 | Yay | kare çıkışı |
| 9 | 4.95 | Sağ | 10 | 79 | Yay | alt basamak |
| 10 | 5.92 | Sağ | 15 | 42 | Keskin | sol alt yuvarlak köşe |
| 11 | 6.30 | Sağ | 25 | 1 | Keskin | sol alt yuvarlak köşe 2 |
| 12 | 6.91 | Sol | 28 | 67 | Yay | yuvarlak kare girişi |
| 13 | 7.70 | Sol | 25 | 90 | Yay | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası |
| 14 | 8.18 | Sağ | 13 | 46 | Keskin | yuvarlak kare 1. köşe |
| 15 | 8.65 | Sağ | 28 | 17 | Keskin | yuvarlak kare 2. köşe |
| 16 | 9.24 | Sağ | 25 | 22 | Keskin | yuvarlak kare 3. köşe |
| 17 | 9.73 | Sağ | 19 | 0 | Keskin | yuvarlak kare 3. köşe |
| 18 | 10.31 | Sağ | 28 | 90 | Yay | sol kenar köşesi |
| 19 | 10.78 | Sağ | 21 | 79 | Yay | zikzak girişi |
| 20 | 11.30 | Sol | 18 | 90 | Yay | zikzak 1. köşe |
| 21 | 11.95 | Sağ | 14 | 72 | Yay | zikzak 2. köşe |
| 22 | 12.55 | Sol | 28 | 88 | Yay | zikzak 3. köşe |
| 23 | 13.26 | Sağ | 27 | 90 | Yay | zikzak çıkışı |
| 24 | 13.49 | Sağ | 18 | 88 | Yay | zikzak çıkışı |
| 25 | 14.49 | Sağ | 27 | 90 | Yay | üst kenar sonu köşesi |
| 26 | 15.14 | Sol | 10 | 79 | Yay | iç basamak |
| 27 | 15.63 | Sol | 31 | 0 | Keskin | çapraz başlangıcı |
| 28 | 16.33 | Sağ | 26 | 0 | Keskin | çapraz sonu |
| 29 | 16.81 | Sağ | 26 | 44 | Keskin | sağ üst yuvarlak köşe |
| 30 | 17.70 | Sağ | 27 | 90 | Yay | kesikli bölüm |
| 31 | 18.13 | Sağ | 13 | 0 | Keskin | kesikli bölümün alt köşesi |
| 32 | 19.05 | Sol | 30 | 54 | Yay | S viraj 1 |
| 33 | 19.49 | Sol | 17 | 18 | Keskin | S viraj 2 |
| 34 | 20.41 | Sağ | 28 | 36 | Keskin | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.34 | 0.34 | Sağ | 25 | altı | sağ alt yuvarlak köşe | 0.34 sn dönüş başladı (okuma 25), 57° / 258 ms |
| 0.38 | 0.43 | Sağ | 10 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.47 | 0.51 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 0.56 | 0.57 | Sağ | 10 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.24 | 1.24 | Sağ | 28 | altı | sağ kare girişi | 1.24 sn dönüş başladı (okuma 28), 75° / 340 ms, keskin köşe |
| 1.50 | 1.50 | Sağ | 36 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.54 | 1.54 | Sağ | 28 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.90 | 1.90 | Sağ | 28 | altı | sağ kare girişi | 1.90 sn dönüş başladı (okuma 28), 0° / 10 ms, keskin köşe |
| 1.91 | 1.91 | Sol | 45 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 1.93 | 1.93 | Sağ | 61 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 1.94 | 1.94 | Sol | 68 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.33 | 2.33 | Sağ | 28 | altı | sağ kare 1. köşe | 2.33 sn dönüş başladı (okuma 28), 78° / 354 ms, keskin köşe |
| 2.60 | 2.61 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.64 | 2.64 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 2.87 | 2.88 | Sağ | 28 | altı | sağ kare 1. köşe | 2.88 sn dönüş başladı (okuma 28), 70° / 348 ms, keskin köşe |
| 2.91 | 2.91 | Sağ | 28 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 3.14 | 3.14 | Sağ | 53 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.19 | 3.19 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.42 | 3.42 | Sağ | 28 | altı | sağ kare 2. köşe | 3.42 sn dönüş başladı (okuma 28), 74° / 340 ms, keskin köşe |
| 3.45 | 3.45 | Sağ | 28 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 3.67 | 3.68 | Sağ | 10 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.72 | 3.72 | Sağ | 28 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 3.95 | 3.95 | Sağ | 10 | altı | sağ kare 3. köşe | 3.95 sn dönüş başladı (okuma 10), 0° / 6 ms, keskin köşe |
| 3.96 | 3.96 | Sol | 28 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 3.98 | 3.98 | Sağ | 36 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.27 | 4.27 | Sol | 28 | altı | kare çıkışı | 4.27 sn dönüş başladı (okuma 28), 73° / 344 ms, keskin köşe |
| 4.30 | 4.30 | Sol | 68 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 4.53 | 4.53 | Sol | 54 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.57 | 4.57 | Sol | 10 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 4.95 | 4.95 | Sağ | 10 | altı | alt basamak | 4.95 sn dönüş başladı (okuma 10), 67° / 318 ms, keskin köşe |
| 4.98 | 4.98 | Sağ | 50 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 5.18 | 5.19 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.23 | 5.23 | Sağ | 36 | üstü veya eşit | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 5.91 | 5.92 | Sağ | 15 | altı | sol alt yuvarlak köşe | 5.92 sn dönüş başladı (okuma 15), 59° / 266 ms |
| 5.96 | 5.98 | Sağ | 26 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 6.08 | 6.10 | Sağ | 9 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.15 | 6.16 | Sağ | 26 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 6.29 | 6.30 | Sağ | 25 | altı | sol alt yuvarlak köşe 2 | 6.30 sn dönüş başladı (okuma 25), 68° / 302 ms |
| 6.39 | 6.44 | Sağ | 11 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.47 | 6.51 | Sağ | 10 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.57 | 6.58 | Sağ | 18 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 6.91 | 6.91 | Sol | 28 | altı | yuvarlak kare girişi | 6.91 sn dönüş başladı (okuma 28), 52° / 252 ms |
| 6.96 | 7.06 | Sol | 19 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.13 | 7.14 | Sol | 27 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.70 | 7.70 | Sağ | 32 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 7.70 | 7.70 | Sol | 25 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | 7.70 sn dönüş başladı (okuma 25), 0° / 8 ms |
| 8.17 | 8.18 | Sağ | 13 | altı | yuvarlak kare 1. köşe | 8.18 sn dönüş başladı (okuma 13), 61° / 280 ms |
| 8.22 | 8.24 | Sağ | 25 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.36 | 8.37 | Sağ | 28 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.42 | 8.43 | Sağ | 10 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 8.65 | 8.65 | Sağ | 28 | altı | yuvarlak kare 2. köşe | 8.65 sn dönüş başladı (okuma 28), 63° / 276 ms |
| 8.71 | 8.83 | Sağ | 8 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 8.90 | 8.90 | Sağ | 36 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 9.24 | 9.24 | Sağ | 25 | altı | yuvarlak kare 3. köşe | 9.24 sn dönüş başladı (okuma 25), 57° / 248 ms |
| 9.32 | 9.39 | Sağ | 9 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.46 | 9.46 | Sağ | 28 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 9.73 | 9.73 | Sağ | 19 | altı | yuvarlak kare 3. köşe | 9.73 sn dönüş başladı (okuma 19), 2° / 24 ms |
| 9.75 | 9.75 | Sol | 37 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 9.76 | 9.76 | Sağ | 40 | üstü veya eşit | yuvarlak kare 3. köşe sonrası | Yeni dönüş yok |
| 10.31 | 10.31 | Sağ | 28 | altı | sol kenar köşesi | 10.31 sn dönüş başladı (okuma 28), 66° / 308 ms, keskin köşe |
| 10.34 | 10.34 | Sağ | 36 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 10.53 | 10.54 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.58 | 10.58 | Sağ | 36 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 10.77 | 10.78 | Sağ | 21 | altı | zikzak girişi | 10.78 sn dönüş başladı (okuma 21), 23° / 128 ms, keskin köşe |
| 10.85 | 10.86 | Sağ | 21 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.30 | 11.30 | Sol | 18 | altı | zikzak 1. köşe | 11.30 sn dönüş başladı (okuma 18), 74° / 342 ms, keskin köşe |
| 11.33 | 11.33 | Sol | 67 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 11.56 | 11.56 | Sol | 39 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.60 | 11.60 | Sol | 15 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.95 | 11.95 | Sağ | 14 | altı | zikzak 2. köşe | 11.95 sn dönüş başladı (okuma 14), 65° / 304 ms, keskin köşe |
| 11.98 | 11.98 | Sağ | 51 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 12.17 | 12.17 | Sağ | 22 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.21 | 12.22 | Sağ | 8 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 12.55 | 12.55 | Sol | 28 | altı | zikzak 3. köşe | 12.55 sn dönüş başladı (okuma 28), 69° / 322 ms, keskin köşe |
| 12.58 | 12.58 | Sol | 51 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 12.79 | 12.79 | Sol | 35 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 12.83 | 12.84 | Sol | 12 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 13.26 | 13.26 | Sağ | 27 | altı | zikzak çıkışı | 13.26 sn dönüş başladı (okuma 27), 23° / 132 ms, keskin köşe |
| 13.34 | 13.35 | Sağ | 14 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.48 | 13.49 | Sağ | 18 | altı | zikzak çıkışı | 13.49 sn dönüş başladı (okuma 18), 71° / 328 ms, keskin köşe |
| 13.53 | 13.54 | Sağ | 21 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 13.73 | 13.73 | Sağ | 36 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 13.78 | 13.78 | Sağ | 25 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 14.48 | 14.49 | Sağ | 27 | altı | üst kenar sonu köşesi | 14.49 sn dönüş başladı (okuma 27), 76° / 350 ms, keskin köşe |
| 14.52 | 14.52 | Sağ | 69 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 14.76 | 14.76 | Sağ | 37 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 14.80 | 14.80 | Sağ | 40 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 15.14 | 15.14 | Sol | 10 | altı | iç basamak | 15.14 sn dönüş başladı (okuma 10), 65° / 302 ms, keskin köşe |
| 15.17 | 15.17 | Sol | 50 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 15.35 | 15.36 | Sol | 19 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.40 | 15.41 | Sol | 10 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 15.63 | 15.63 | Sol | 31 | altı | çapraz başlangıcı | 15.63 sn dönüş başladı (okuma 31), 31° / 168 ms, keskin köşe |
| 15.76 | 15.77 | Sol | 12 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 16.33 | 16.33 | Sağ | 26 | altı | çapraz sonu | 16.33 sn dönüş başladı (okuma 26), 32° / 164 ms, keskin köşe |
| 16.45 | 16.46 | Sağ | 10 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 16.80 | 16.81 | Sağ | 26 | altı | sağ üst yuvarlak köşe | 16.81 sn dönüş başladı (okuma 26), 57° / 254 ms |
| 16.87 | 16.97 | Sağ | 9 | altı | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 17.03 | 17.04 | Sağ | 19 | altı | kesikli bölüm | Yeni dönüş yok |
| 17.65 | 17.73 | Sağ | 27 | altı | kesikli bölüm | 17.70 sn dönüş başladı (okuma 27), 37° / 194 ms |
| 17.88 | 17.88 | Sol | 28 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 17.91 | 17.91 | Sol | 35 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 17.98 | 17.98 | Sol | 65 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 18.03 | 18.03 | Sol | 47 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 18.13 | 18.13 | Sağ | 13 | altı | kesikli bölümün alt köşesi | 18.13 sn dönüş başladı (okuma 13), 59° / 340 ms |
| 18.16 | 18.16 | Sağ | 41 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 18.38 | 18.39 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 18.43 | 18.43 | Sağ | 10 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 19.05 | 19.05 | Sol | 30 | altı | S viraj 1 | 19.05 sn dönüş başladı (okuma 30), 58° / 262 ms |
| 19.09 | 19.15 | Sol | 10 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.19 | 19.22 | Sol | 10 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.28 | 19.28 | Sol | 32 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 19.49 | 19.49 | Sol | 17 | altı | S viraj 2 | 19.49 sn dönüş başladı (okuma 17), 65° / 284 ms |
| 19.57 | 19.68 | Sol | 8 | altı | S viraj 2 | Yeni dönüş yok |
| 19.74 | 19.75 | Sol | 10 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 20.41 | 20.41 | Sağ | 28 | altı | S viraj sonu | 20.41 sn dönüş başladı (okuma 28), 56° / 252 ms |
| 20.46 | 20.49 | Sağ | 20 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.54 | 20.57 | Sağ | 9 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.63 | 20.63 | Sağ | 28 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.01 | 22.02 | Sağ | 15 | altı | sağ alt yuvarlak köşe | 22.02 sn dönüş başladı (okuma 15), 62° / 278 ms |
| 22.05 | 22.07 | Sağ | 11 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 22.20 | 22.21 | Sağ | 12 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 22.26 | 22.26 | Sağ | 21 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.4, 12 R90S 1.3, 13 X 2.1, 14 R90S 2.4, 15 R90S 3.0, 16 R90S 3.5, 17 X 4.1, 18 L90S 4.4, 19 R90S 5.0, 20 R90C 5.9, 21 R90C 6.4, 22 L90C 6.9, 23 X 7.9, 24 R90C 8.2, 25 R90C 8.7, 26 R90C 9.3, 27 X 10.0, 28 R90S 10.4, 29 R45S 10.8, 30 L90S 11.4, 31 R90S 12.0, 32 L90S 12.6, 33 R45S 13.3, 34 R90S 13.6, 1 R90S 14.6, 2 L90S 15.2, 3 L60S 15.7, 4 R60S 16.4, 5 R90C 16.9, 6 GAP 17.4, 7 R90C 18.2, 8 L90C 19.1, 9 L90C 19.6, 10 R90C 20.4

Gorseller:
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8350_kart.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8350_donusler.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8350_genel.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8350_yon.png
- docs/analiz/sim_kuzeyking_yarisma/2026-11-28-sim-yarisma-cw-8350_olay1.png
