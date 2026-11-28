# Kosu analizi: 2026-11-28-sim-pyb2-64mm-v3-pdf-cw

Kaynak: YOGUN bellek kaydi (2375 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 23.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 94, siyah 28.
Hizalama: robot ve rota yonu arasinda ortalama 3.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 14028 / 14096 mm ilerledi).
Son durum: T. Donus 34 (kose 30, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 0, TERS 0), donuslerde toplam 10.0 sn. Ani teker komut degisimi 128 (5.5/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + ROTA_ATLAMA  (15.95 - 16.75 sn)
Yer: rota 9467 mm: onceki eleman 34 R90S (103 mm geride), sonraki 1 R90S (513 mm ileride)
- 300 mm robot yolunda rota 552 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -50 ms robotun SOLUNDA 16 mm, -40 ms robotun SOLUNDA 16 mm, -30 ms robotun SOLUNDA 16 mm, -20 ms robotun SOLUNDA 16 mm, -10 ms robotun SOLUNDA 16 mm
```
    -100 ms T        D/C/E/F  94   0  94  94  komut  734/ 974  yon  -1002 rota   -989 hata  -13  rota  9415 mm
     -90 ms T        D/C/E/F  94   0  94  94  komut  806/ 973  yon  -1002 rota   -989 hata  -13  rota  9420 mm
     -80 ms T        D/C/E/F  94   0  94  94  komut  843/ 956  yon  -1002 rota   -989 hata  -13  rota  9424 mm
     -70 ms T        D/C/E/F  94   0  94  94  komut  861/ 938  yon  -1002 rota   -989 hata  -12  rota  9429 mm
     -60 ms T        D/C/E/F  94   0  94  94  komut  873/ 926  yon  -1001 rota   -989 hata  -12  rota  9433 mm
     -50 ms T        D/C/E/F  94   0  94  94  komut  880/ 919  yon  -1001 rota   -989 hata  -12  rota  9438 mm
     -40 ms T        D/C/E/F  94   0  94  94  komut  884/ 915  yon  -1000 rota   -990 hata  -11  rota  9444 mm
     -30 ms T        D/C/E/F  94   0  94  94  komut  884/ 915  yon  -1000 rota   -990 hata  -10  rota  9449 mm
     -20 ms T        D/C/E/F  94   0  94  94  komut  883/ 916  yon   -999 rota   -990 hata  -10  rota  9455 mm
     -10 ms T        D/C/E/F  94   0  94  94  komut  881/ 918  yon   -999 rota   -990 hata   -9  rota  9461 mm
      +0 ms T        D/C/E/F  94   0  94  94  komut  879/ 920  yon   -998 rota   -990 hata   -8  rota  9467 mm
     +10 ms T        D/C/E/F  94   0  94  94  komut  876/ 923  yon   -998 rota   -990 hata   -8  rota  9473 mm
     +20 ms T        D/C/E/F  94   0  94  94  komut  873/ 926  yon   -998 rota   -990 hata   -7  rota  9480 mm
     +30 ms T        D/C/E/F  94   0  94  94  komut  871/ 928  yon   -997 rota   -990 hata   -7  rota  9486 mm
     +40 ms T        D/C/E/F  94   0  94  94  komut  869/ 930  yon   -997 rota   -990 hata   -6  rota  9493 mm
     +50 ms T        D/C/E/F  94   0  94  94  komut  867/ 932  yon   -996 rota   -990 hata   -6  rota  9499 mm
     +60 ms T        D/C/E/F  94   0  94  94  komut  866/ 933  yon   -996 rota   -990 hata   -6  rota  9506 mm
     +70 ms T        D/C/E/F  94   0  94  94  komut  865/ 934  yon   -996 rota   -990 hata   -5  rota  9513 mm
     +80 ms T        D/C/E/F  94   0  94  94  komut  864/ 935  yon   -995 rota   -990 hata   -5  rota  9520 mm
     +90 ms T        D/C/E/F  94   0  94  94  komut  863/ 936  yon   -995 rota   -990 hata   -4  rota  9528 mm
    +100 ms T        D/C/E/F  94   0  94  94  komut  863/ 936  yon   -994 rota   -990 hata   -4  rota  9535 mm
    +110 ms T        D/C/E/F  94   3  94  94  komut  867/ 932  yon   -994 rota   -990 hata   -4  rota  9542 mm
    +120 ms T        D/C/E/F  94   3  94  94  komut  866/ 933  yon   -994 rota   -990 hata   -3  rota  9549 mm
    +130 ms T        D/C/E/F  94   9  94  94  komut  875/ 924  yon   -993 rota   -990 hata   -3  rota  9557 mm
    +140 ms T        D/C/E/F  94   9  94  94  komut  872/ 927  yon   -993 rota   -990 hata   -3  rota  9564 mm
    +150 ms T        D/C/E/F  94  10  94  94  komut  873/ 926  yon   -993 rota   -990 hata   -2  rota  9572 mm
    +160 ms T        D/C/E/F  94  28  94  94  komut  899/ 900  yon   -992 rota   -990 hata   -2  rota  9580 mm
    +170 ms T        D/C/E/F  94  28  94  94  komut  890/ 909  yon   -992 rota   -990 hata   -2  rota  9587 mm
    +180 ms T        D/C/E/F  94  34  94  94  komut  898/ 901  yon   -992 rota   -990 hata   -1  rota  9595 mm
    +190 ms T        D/C/E/F  94  53  94  94  komut  921/ 878  yon   -991 rota   -990 hata   -1  rota  9603 mm
    +200 ms T        D/C/E/F  94  53  94  94  komut  910/ 889  yon   -991 rota   -990 hata   -1  rota  9611 mm
    +210 ms T        D/C/E/F  94  61  94  94  komut  919/ 880  yon   -991 rota   -990 hata   -0  rota  9652 mm
    +220 ms T        D/C/E/F  94  63  94  94  komut  915/ 884  yon   -990 rota   -990 hata   -0  rota  9796 mm
    +230 ms T        D/C/E/F  94  80  94  94  komut  936/ 863  yon   -990 rota   -990 hata   +0  rota  9906 mm
    +240 ms T        D/C/E/F  94  81  94  93  komut  925/ 874  yon   -990 rota   -990 hata   +0  rota  9914 mm
    +250 ms SAG_BAS  D/C/E/F  94  81  23  23  komut  850/-650  yon   -990 rota   -990 hata   +1  rota  9922 mm
    +260 ms SAG      D/C/E/F  94  90   0   0  komut  850/-650  yon   -989 rota   -990 hata   +1  rota  9930 mm
    +270 ms SAG      D/C/E/F  94  93  20  33  komut  850/-650  yon   -989 rota   -990 hata   +1  rota  9938 mm
    +280 ms SAG      D/C/E/F  94  94  92  94  komut  850/-650  yon   -989 rota   -990 hata   +1  rota  9945 mm
    +290 ms SAG      D/C/E/F  94  94  94  94  komut  850/-650  yon   -990 rota   -990 hata   +1  rota  9952 mm
    +300 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon   -990 rota   -990 hata   -0  rota  9958 mm
    +310 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon   -992 rota   -990 hata   -1  rota  9964 mm
    +320 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon   -993 rota   -990 hata   -3  rota  9969 mm
    +330 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon   -995 rota   -991 hata   -4  rota  9974 mm
    +340 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon   -997 rota   -991 hata   -5  rota  9979 mm
    +350 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon   -999 rota   -993 hata   -6  rota  9984 mm
    +360 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1001 rota   -995 hata   -6  rota  9989 mm
    +370 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1003 rota   -999 hata   -4  rota  9994 mm
    +380 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1006 rota  -1003 hata   -2  rota  9998 mm
    +390 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1008 rota  -1005 hata   -3  rota 10000 mm
    +400 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1011 rota  -1006 hata   -5  rota 10000 mm
    +410 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1013 rota  -1011 hata   -2  rota 10004 mm
    +420 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1016 rota  -1018 hata   +2  rota 10008 mm
    +430 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1018 rota  -1018 hata   -1  rota 10008 mm
    +440 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1021 rota  -1019 hata   -2  rota 10009 mm
    +450 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1024 rota  -1026 hata   +2  rota 10013 mm
    +460 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1027 rota  -1032 hata   +5  rota 10016 mm
    +470 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1029 rota  -1032 hata   +2  rota 10016 mm
    +480 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1032 rota  -1032 hata   -0  rota 10016 mm
    +490 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1035 rota  -1031 hata   -3  rota 10016 mm
    +500 ms SAG      D/C/E/F  94  94  94  87  komut  850/ 161  yon  -1038 rota  -1035 hata   -2  rota 10018 mm
    +510 ms SAG      D/C/E/F  94  94  94  39  komut  850/ 161  yon  -1041 rota  -1042 hata   +2  rota 10022 mm
    +520 ms SAG      D/C/E/F  94  94  94   0  komut  850/ 161  yon  -1043 rota  -1046 hata   +3  rota 10024 mm
    +530 ms SAG      D/C/E/F  94  94  94   0  komut  850/ 161  yon  -1046 rota  -1046 hata   -0  rota 10024 mm
    +540 ms SAG      D/C/E/F  94  94  94  23  komut  850/ 161  yon  -1049 rota  -1049 hata   +0  rota 10026 mm
    +550 ms SAG      D/C/E/F  94  94  94  87  komut  850/ 161  yon  -1052 rota  -1056 hata   +4  rota 10030 mm
    +560 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1055 rota  -1060 hata   +5  rota 10032 mm
    +570 ms SAG      D/C/E/F  94  94  94  94  komut  850/ 161  yon  -1058 rota  -1060 hata   +2  rota 10032 mm
    +580 ms SAG      D/C/E/F  94  94  66  94  komut  850/ 161  yon  -1061 rota  -1062 hata   +2  rota 10034 mm
    +582 ms SAG      D/C/E/F  94  94  47  94  komut  850/ 161  yon  -1061 rota  -1063 hata   +2  rota 10035 mm
    +592 ms SAG_BIT  D/C/E/F  94  94   1  94  komut -280/ 880  yon  -1064 rota  -1068 hata   +4  rota 10039 mm
    +602 ms T        D/C/E/F  94  94   0  94  komut -280/ 880  yon  -1067 rota  -1072 hata   +5  rota 10043 mm
    +612 ms T        D/C/E/F  94  94  28  94  komut -280/ 880  yon  -1070 rota  -1075 hata   +5  rota 10046 mm
    +622 ms T        D/C/E/F  94  94  90  94  komut -280/ 880  yon  -1072 rota  -1077 hata   +5  rota 10050 mm
    +632 ms T        D/C/E/F  94  66  94  94  komut -280/ 880  yon  -1074 rota  -1078 hata   +4  rota 10054 mm
    +642 ms T        D/C/E/F  94  18  94  94  komut -280/ 880  yon  -1076 rota  -1080 hata   +3  rota 10057 mm
    +652 ms T        D/C/E/F  94   0  94  94  komut  520/1000  yon  -1078 rota  -1081 hata   +3  rota 10060 mm
    +662 ms T        D/C/E/F  94   0  94  94  komut  520/1000  yon  -1079 rota  -1081 hata   +2  rota 10064 mm
    +672 ms T        D/C/E/F  94   0  94  94  komut  595/1000  yon  -1080 rota  -1081 hata   +2  rota 10067 mm
    +682 ms T        D/C/E/F  94   0  94  94  komut  681/1000  yon  -1080 rota  -1081 hata   +1  rota 10071 mm
    +692 ms T        D/C/E/F  94   0  94  94  komut  752/1000  yon  -1080 rota  -1081 hata   +1  rota 10084 mm
    +702 ms T        D/C/E/F  94   0  94  94  komut  805/ 994  yon  -1080 rota  -1081 hata   +1  rota 10100 mm
    +712 ms T        D/C/E/F  94   0  94  94  komut  828/ 971  yon  -1080 rota  -1081 hata   +0  rota 10128 mm
    +722 ms T        D/C/E/F  94   0  94  94  komut  845/ 954  yon  -1080 rota  -1080 hata   +0  rota 10168 mm
    +732 ms T        D/C/E/F  94   0  94  94  komut  857/ 942  yon  -1080 rota  -1080 hata   +0  rota 10188 mm
    +742 ms T        D/C/E/F  94   0  94  94  komut  865/ 934  yon  -1079 rota  -1080 hata   +1  rota 10202 mm
    +752 ms T        D/C/E/F  94   0  94  94  komut  870/ 929  yon  -1079 rota  -1080 hata   +1  rota 10207 mm
    +762 ms T        D/C/E/F  94   0  94  94  komut  873/ 926  yon  -1079 rota  -1080 hata   +2  rota 10213 mm
    +772 ms T        D/C/E/F  94   0  94  94  komut  874/ 925  yon  -1078 rota  -1080 hata   +2  rota 10219 mm
    +782 ms T        D/C/E/F  94   2  94  94  komut  877/ 922  yon  -1078 rota  -1080 hata   +2  rota 10225 mm
    +792 ms T        D/C/E/F  94   7  94  94  komut  883/ 916  yon  -1077 rota  -1080 hata   +3  rota 10231 mm
    +802 ms T        D/C/E/F  94  23  94  94  komut  904/ 895  yon  -1077 rota  -1080 hata   +3  rota 10237 mm
    +812 ms T        D/C/E/F  94  29  94  94  komut  904/ 895  yon  -1076 rota  -1080 hata   +4  rota 10243 mm
    +822 ms T        D/C/E/F  94  50  94  94  komut  930/ 869  yon  -1076 rota  -1080 hata   +4  rota 10250 mm
    +832 ms T        D/C/E/F  94  74  94  94  komut  953/ 846  yon  -1076 rota  -1080 hata   +5  rota 10257 mm
    +842 ms T        D/C/E/F  94  76  94  94  komut  941/ 858  yon  -1075 rota  -1081 hata   +5  rota 10263 mm
```

## Kavsaklar
- eleman 13 X, 2.9 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 5.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 23 X, 9.0 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 27 X, 11.3 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  753 |  6.1 /  1.7 |  5.6 | 1 | 100% | 0
12 R90S  -> 13 X     |  388 |  710 |  7.0 /  2.5 |  7.7 | 4 |  92% | 1
13 X     -> 14 R90S  |  288 |  821 |  0.1 /  0.0 |  0.0 | 0 |  77% | 1
16 R90S  -> 17 X     |  292 |  594 |  5.4 /  1.9 | 10.5 | 2 |  78% | 1
18 L90S  -> 19 R90S  |  340 |  641 |  7.2 /  2.4 |  7.1 | 1 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  739 |  8.7 /  2.8 |  5.0 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 |  757 |  6.6 /  2.2 |  3.1 | 2 |  93% | 1
23 X     -> 24 R90C  |  280 |  828 |  1.3 /  0.4 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  811 |  2.1 /  0.7 |  0.0 | 0 |  96% | 1
29 R45S  -> 30 L90S  |  324 |  644 |  3.4 /  1.0 |  0.0 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  630 |  6.3 /  2.1 |  7.9 | 1 | 100% | 0
31 R90S  -> 32 L90S  |  316 |  617 |  5.6 /  2.1 |  7.0 | 1 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  679 |  5.4 /  1.6 |  5.3 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  687 | 11.9 /  3.6 |  4.7 | 0 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  626 |  6.3 /  2.1 |  8.4 | 1 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  750 |  7.0 /  2.6 |  4.1 | 1 |  91% | 1
 7 R90C  ->  8 L90C  |  428 |  789 | 13.1 /  4.1 |  3.3 | 1 | 100% | 0
 9 L90C  -> 10 R90C  |  432 |  772 | 11.8 /  3.8 |  3.6 | 1 | 100% | 0
10 R90C  -> 11 R90C  | 1072 |  745 |  4.4 /  1.2 |  0.0 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.98 | SAG |  -79 |  378 | 11 R90C (-8) | kose | 94/94/94/26
  1.98 | SAG |  -75 |  336 | 12 R90S (-60) | kose | 94/94/11/11
  2.67 | SAG |   -0 |   18 | 12 R90S (+257) | kose | 94/93/26/30
  3.11 | SAG |  -76 |  344 | 13 X (+136) | kavsakta | 94/94/26/11
  3.68 | SAG |  -73 |  354 | 15 R90S (-78) | kose | 94/3/56/30
  4.25 | SAG |  -78 |  368 | 15 R90S (+150) | kose | 94/94/91/30
  4.83 | SAG |   +1 |   28 | 16 R90S (+150) | kose | 94/64/83/30
  5.21 | SOL |  +71 |  334 | 17 X (+140) | kavsakta | 30/0/11/94
  5.91 | SAG |  -66 |  316 | 19 R90S (-37) | kose | 94/11/0/30
  6.92 | SAG |  -84 |  394 | 20 R90C (-37) | kose | 94/94/94/36
  7.42 | SAG |  -54 |  302 | 21 R90C (+3) | kose | 94/94/47/32
  8.06 | SOL |  +66 |  330 | 22 L90C (-30) | kose | 19/94/94/94
  8.87 | SOL |   +0 |    4 | - | duzeltme | 28/27/35/53
  9.35 | SAG |  -78 |  374 | 24 R90C (-38) | kose | 94/94/94/27
  9.91 | SAG |  -70 |  354 | 25 R90C (-25) | kose | 94/94/85/28
 10.53 | SAG |  -81 |  388 | 26 R90C (-77) | kose | 94/94/94/30
 11.11 | SAG |   +1 |   24 | 26 R90C (+234) | kose | 94/94/86/23
 11.65 | SAG |  -75 |  334 | 28 R90S (-68) | kose | 94/94/22/11
 12.19 | SAG |  -32 |  206 | 29 R45S (-48) | kose | 94/94/94/34
 12.76 | SOL |  +70 |  336 | 30 L90S (-53) | kose | 37/11/30/94
 13.44 | SAG |  -65 |  312 | 31 R90S (-47) | kose | 94/18/0/32
 14.11 | SOL |  +65 |  318 | 32 L90S (-49) | kose | 22/0/1/94
 14.86 | SAG |  -93 |  432 | 33 R45S (-41) | kose | 94/94/94/33
 15.62 | SAG |  -20 |  156 | 34 R90S (+56) | kose | 94/94/94/36
 16.20 | SAG |  -74 |  342 | 1 R90S (-58) | kose | 94/81/23/23
 16.89 | SOL |  +66 |  312 | 2 L90S (-38) | kose | 11/0/20/94
 17.42 | SOL |  +48 |  276 | 3 L60S (-131) | kose | 30/60/94/94
 18.19 | SAG |  -48 |  262 | 4 R60S (-104) | kose | 94/94/94/22
 18.72 | SAG |  -92 |  430 | 5 R90C (-62) | kose | 94/94/94/37
 19.22 | SOL |  +16 |  156 | 6 GAP (-7) | duzeltme | 30/94/94/94
 20.01 | SAG |  -72 |  362 | 7 R90C (-49) | kose | 94/94/94/28
 21.02 | SOL |  +82 |  388 | 8 L90C (-44) | kose | 35/94/94/94
 21.57 | SOL |  +65 |  334 | 9 L90C (-15) | kose | 37/63/94/94
 22.51 | SAG |  -81 |  384 | 10 R90C (-44) | kose | 94/94/94/31

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 34 tetik, 13 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.98 | Sağ | 26 | 94 | Yay | sağ alt yuvarlak köşe |
| 2 | 1.98 | Sağ | 11 | 11 | Keskin | sağ kare girişi |
| 3 | 2.67 | Sağ | 30 | 26 | Keskin | sağ kare girişi |
| 4 | 3.11 | Sağ | 11 | 26 | Keskin | sağ kare kavşağı (1. geçiş) |
| 5 | 3.68 | Sağ | 30 | 56 | Yay | sağ kare 2. köşe |
| 6 | 4.25 | Sağ | 30 | 91 | Yay | sağ kare 2. köşe |
| 7 | 4.83 | Sağ | 30 | 83 | Yay | sağ kare 3. köşe |
| 8 | 5.21 | Sol | 30 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 9 | 5.91 | Sağ | 30 | 0 | Keskin | alt basamak |
| 10 | 6.92 | Sağ | 36 | 94 | Yay | sol alt yuvarlak köşe |
| 11 | 7.42 | Sağ | 32 | 47 | Keskin | sol alt yuvarlak köşe 2 |
| 12 | 8.06 | Sol | 19 | 94 | Yay | yuvarlak kare girişi |
| 13 | 8.87 | Sol | 28 | 27 | Keskin | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası |
| 14 | 9.35 | Sağ | 27 | 94 | Yay | yuvarlak kare 1. köşe |
| 15 | 9.91 | Sağ | 28 | 85 | Yay | yuvarlak kare 2. köşe |
| 16 | 10.53 | Sağ | 30 | 94 | Yay | yuvarlak kare 3. köşe |
| 17 | 11.11 | Sağ | 23 | 86 | Yay | yuvarlak kare 3. köşe |
| 18 | 11.65 | Sağ | 11 | 22 | Keskin | sol kenar köşesi |
| 19 | 12.19 | Sağ | 34 | 94 | Yay | zikzak girişi |
| 20 | 12.76 | Sol | 37 | 11 | Keskin | zikzak 1. köşe |
| 21 | 13.44 | Sağ | 32 | 0 | Keskin | zikzak 2. köşe |
| 22 | 14.11 | Sol | 22 | 0 | Keskin | zikzak 3. köşe |
| 23 | 14.86 | Sağ | 33 | 94 | Yay | zikzak çıkışı |
| 24 | 15.62 | Sağ | 36 | 94 | Yay | sol üst köşe (bitişten önce) |
| 25 | 16.20 | Sağ | 23 | 23 | Keskin | üst kenar sonu köşesi |
| 26 | 16.89 | Sol | 11 | 0 | Keskin | iç basamak |
| 27 | 17.42 | Sol | 30 | 60 | Yay | çapraz başlangıcı |
| 28 | 18.19 | Sağ | 22 | 94 | Yay | çapraz sonu |
| 29 | 18.72 | Sağ | 37 | 94 | Yay | sağ üst yuvarlak köşe |
| 30 | 19.22 | Sol | 30 | 94 | Yay | kesikli bölüm |
| 31 | 20.01 | Sağ | 28 | 94 | Yay | kesikli bölümün alt köşesi |
| 32 | 21.02 | Sol | 35 | 94 | Yay | S viraj 1 |
| 33 | 21.57 | Sol | 37 | 63 | Yay | S viraj 2 |
| 34 | 22.51 | Sağ | 31 | 94 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.98 | 0.98 | Sağ | 26 | altı | sağ alt yuvarlak köşe | 0.98 sn dönüş başladı (okuma 26), 79° / 378 ms |
| 1.17 | 1.20 | Sol | 47 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.26 | 1.27 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.30 | 1.30 | Sağ | 30 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.98 | 1.98 | Sağ | 11 | altı | sağ kare girişi | 1.98 sn dönüş başladı (okuma 11), 75° / 336 ms, keskin köşe |
| 2.00 | 2.00 | Sağ | 38 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.23 | 2.23 | Sağ | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.27 | 2.27 | Sağ | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 30 | altı | sağ kare girişi | 2.67 sn dönüş başladı (okuma 30), 0° / 18 ms, keskin köşe |
| 2.69 | 2.69 | Sol | 16 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.71 | 2.71 | Sol | 11 | altı | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.11 | 3.11 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) | 3.11 sn dönüş başladı (okuma 11), 76° / 344 ms |
| 3.13 | 3.13 | Sağ | 38 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.37 | 3.37 | Sağ | 56 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.40 | 3.40 | Sağ | 11 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.68 | 3.68 | Sağ | 30 | altı | sağ kare 2. köşe | 3.68 sn dönüş başladı (okuma 30), 73° / 354 ms, keskin köşe |
| 3.71 | 3.71 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 3.94 | 3.95 | Sağ | 11 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 3.98 | 3.98 | Sağ | 30 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.25 | 4.25 | Sağ | 30 | altı | sağ kare 2. köşe | 4.25 sn dönüş başladı (okuma 30), 78° / 368 ms, keskin köşe |
| 4.28 | 4.28 | Sağ | 56 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.53 | 4.53 | Sağ | 38 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.57 | 4.57 | Sağ | 64 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 4.83 | 4.83 | Sağ | 30 | altı | sağ kare 3. köşe | 4.83 sn dönüş başladı (okuma 30), 1° / 28 ms, keskin köşe |
| 4.85 | 4.86 | Sol | 11 | altı | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.86 | 4.86 | Sağ | 56 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 4.89 | 4.89 | Sol | 56 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.21 | 5.21 | Sol | 30 | altı | sağ kare kavşağı (2. geçiş) | 5.21 sn dönüş başladı (okuma 30), 71° / 334 ms |
| 5.23 | 5.23 | Sol | 22 | altı | kare çıkışı | Yeni dönüş yok |
| 5.46 | 5.46 | Sol | 30 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.49 | 5.49 | Sol | 30 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 5.91 | 5.91 | Sağ | 30 | altı | alt basamak | 5.91 sn dönüş başladı (okuma 30), 66° / 316 ms, keskin köşe |
| 5.93 | 5.93 | Sağ | 10 | altı | alt basamak | Yeni dönüş yok |
| 6.14 | 6.14 | Sağ | 28 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.17 | 6.17 | Sağ | 11 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.92 | 6.92 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe | 6.92 sn dönüş başladı (okuma 36), 84° / 394 ms |
| 6.95 | 6.95 | Sağ | 57 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.20 | 7.21 | Sağ | 19 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.26 | 7.27 | Sağ | 20 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.41 | 7.42 | Sağ | 32 | altı | sol alt yuvarlak köşe 2 | 7.42 sn dönüş başladı (okuma 32), 54° / 302 ms |
| 7.46 | 7.48 | Sağ | 11 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.59 | 7.61 | Sağ | 11 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.66 | 7.66 | Sağ | 34 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.05 | 8.06 | Sol | 19 | altı | yuvarlak kare girişi | 8.06 sn dönüş başladı (okuma 19), 66° / 330 ms |
| 8.09 | 8.09 | Sol | 71 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 8.29 | 8.30 | Sol | 18 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.33 | 8.33 | Sol | 23 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.87 | 8.87 | Sol | 28 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | 8.87 sn dönüş başladı (okuma 28), 0° / 4 ms |
| 8.87 | 8.88 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.90 | 8.90 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 8.90 | 8.90 | Sol | 56 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 9.35 | 9.35 | Sağ | 27 | altı | yuvarlak kare 1. köşe | 9.35 sn dönüş başladı (okuma 27), 78° / 374 ms |
| 9.63 | 9.63 | Sağ | 50 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.67 | 9.67 | Sağ | 47 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.91 | 9.91 | Sağ | 28 | altı | yuvarlak kare 2. köşe | 9.91 sn dönüş başladı (okuma 28), 70° / 354 ms |
| 9.94 | 9.94 | Sağ | 28 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.16 | 10.17 | Sağ | 11 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.20 | 10.21 | Sağ | 11 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.52 | 10.53 | Sağ | 30 | altı | yuvarlak kare 3. köşe | 10.53 sn dönüş başladı (okuma 30), 81° / 388 ms |
| 10.56 | 10.56 | Sağ | 32 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 10.82 | 10.82 | Sağ | 37 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.86 | 10.86 | Sağ | 30 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.11 | 11.11 | Sağ | 23 | altı | yuvarlak kare 3. köşe | 11.11 sn dönüş başladı (okuma 23), 1° / 24 ms |
| 11.13 | 11.14 | Sol | 18 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.14 | 11.14 | Sağ | 23 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.17 | 11.17 | Sol | 55 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.65 | 11.65 | Sağ | 11 | altı | sol kenar köşesi | 11.65 sn dönüş başladı (okuma 11), 75° / 334 ms, keskin köşe |
| 11.67 | 11.67 | Sağ | 38 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 11.90 | 11.90 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.93 | 11.93 | Sağ | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.19 | 12.19 | Sağ | 34 | altı | zikzak girişi | 12.19 sn dönüş başladı (okuma 34), 32° / 206 ms, keskin köşe |
| 12.24 | 12.27 | Sağ | 9 | altı | zikzak girişi | Yeni dönüş yok |
| 12.33 | 12.33 | Sağ | 38 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.76 | 12.76 | Sol | 37 | üstü veya eşit | zikzak 1. köşe | 12.76 sn dönüş başladı (okuma 37), 70° / 336 ms, keskin köşe |
| 12.78 | 12.78 | Sol | 8 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 13.01 | 13.01 | Sol | 42 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.05 | 13.05 | Sol | 67 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 13.44 | 13.44 | Sağ | 32 | altı | zikzak 2. köşe | 13.44 sn dönüş başladı (okuma 32), 65° / 312 ms, keskin köşe |
| 13.46 | 13.46 | Sağ | 8 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 13.66 | 13.67 | Sağ | 11 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 13.70 | 13.70 | Sağ | 33 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.10 | 14.11 | Sol | 22 | altı | zikzak 3. köşe | 14.11 sn dönüş başladı (okuma 22), 65° / 318 ms, keskin köşe |
| 14.13 | 14.13 | Sol | 15 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 14.34 | 14.35 | Sol | 8 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 14.38 | 14.38 | Sol | 51 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 14.85 | 14.86 | Sağ | 33 | altı | zikzak çıkışı | 14.86 sn dönüş başladı (okuma 33), 93° / 432 ms, keskin köşe |
| 14.90 | 14.95 | Sağ | 11 | altı | zikzak 3. köşe ile sol üst köşe (bitişten önce) arası | Yeni dönüş yok |
| 15.00 | 15.00 | Sağ | 50 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 15.02 | 15.03 | Sağ | 9 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 15.08 | 15.10 | Sağ | 22 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 15.18 | 15.20 | Sağ | 15 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 15.25 | 15.26 | Sağ | 9 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 15.61 | 15.63 | Sağ | 10 | altı | sol üst köşe (bitişten önce) | 15.62 sn dönüş başladı (okuma 36), 20° / 156 ms, keskin köşe |
| 15.70 | 15.71 | Sağ | 30 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 16.20 | 16.20 | Sağ | 23 | altı | üst kenar sonu köşesi | 16.20 sn dönüş başladı (okuma 23), 74° / 342 ms, keskin köşe |
| 16.22 | 16.22 | Sağ | 33 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.46 | 16.46 | Sağ | 39 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 16.49 | 16.49 | Sağ | 23 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 16.88 | 16.89 | Sol | 11 | altı | iç basamak | 16.89 sn dönüş başladı (okuma 11), 66° / 312 ms, keskin köşe |
| 16.91 | 16.91 | Sol | 27 | altı | iç basamak | Yeni dönüş yok |
| 17.11 | 17.12 | Sol | 9 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 17.15 | 17.15 | Sol | 38 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 17.42 | 17.42 | Sol | 30 | altı | çapraz başlangıcı | 17.42 sn dönüş başladı (okuma 30), 48° / 276 ms, keskin köşe |
| 17.45 | 17.45 | Sol | 33 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 17.58 | 17.59 | Sol | 32 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 17.64 | 17.64 | Sol | 53 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.19 | 18.19 | Sağ | 22 | altı | çapraz sonu | 18.19 sn dönüş başladı (okuma 22), 48° / 262 ms, keskin köşe |
| 18.22 | 18.22 | Sağ | 61 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 18.35 | 18.35 | Sağ | 47 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 18.39 | 18.40 | Sağ | 17 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 18.72 | 18.72 | Sağ | 37 | üstü veya eşit | sağ üst yuvarlak köşe | 18.72 sn dönüş başladı (okuma 37), 92° / 430 ms |
| 18.75 | 18.75 | Sağ | 36 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 18.99 | 18.99 | Sağ | 74 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 19.21 | 19.22 | Sol | 30 | altı | kesikli bölüm | 19.22 sn dönüş başladı (okuma 30), 16° / 156 ms |
| 19.29 | 19.30 | Sol | 11 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 20.00 | 20.01 | Sağ | 28 | altı | kesikli bölümün alt köşesi | 20.01 sn dönüş başladı (okuma 28), 72° / 362 ms |
| 20.04 | 20.04 | Sağ | 25 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 20.26 | 20.27 | Sağ | 11 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 20.31 | 20.31 | Sağ | 27 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.02 | 21.02 | Sol | 35 | üstü veya eşit | S viraj 1 | 21.02 sn dönüş başladı (okuma 35), 82° / 388 ms |
| 21.05 | 21.05 | Sol | 71 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 21.31 | 21.31 | Sol | 56 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 21.35 | 21.35 | Sol | 32 | altı | S viraj 2 | Yeni dönüş yok |
| 21.56 | 21.57 | Sol | 37 | üstü veya eşit | S viraj 2 | 21.57 sn dönüş başladı (okuma 37), 65° / 334 ms |
| 21.60 | 21.61 | Sol | 8 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 21.79 | 21.80 | Sol | 30 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 21.84 | 21.85 | Sol | 11 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 22.51 | 22.51 | Sağ | 31 | altı | S viraj sonu | 22.51 sn dönüş başladı (okuma 31), 81° / 384 ms |
| 22.54 | 22.54 | Sağ | 71 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 22.80 | 22.80 | Sağ | 53 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 22.84 | 22.84 | Sağ | 56 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.0, 12 R90S 2.1, 13 X 3.0, 14 R90S 3.2, 15 R90S 3.8, 16 R90S 4.4, 17 X 5.0, 18 L90S 5.3, 19 R90S 6.0, 20 R90C 7.0, 21 R90C 7.4, 22 L90C 8.1, 23 X 9.1, 24 R90C 9.4, 25 R90C 10.0, 26 R90C 10.6, 27 X 11.3, 28 R90S 11.8, 29 R45S 12.3, 30 L90S 12.9, 31 R90S 13.5, 32 L90S 14.2, 33 R45S 14.9, 34 R90S 15.1, 1 R90S 16.3, 2 L90S 16.9, 3 L60S 17.6, 4 R60S 18.3, 5 R90C 18.8, 6 GAP 19.2, 7 R90C 20.1, 8 L90C 21.1, 9 L90C 21.6, 10 R90C 22.6

Gorseller:
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-cw_kart.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-cw_donusler.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-cw_genel.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-cw_yon.png
- docs/analiz/sim_pyb2_64mm_v3/2026-11-28-sim-pyb2-64mm-v3-pdf-cw_olay1.png
