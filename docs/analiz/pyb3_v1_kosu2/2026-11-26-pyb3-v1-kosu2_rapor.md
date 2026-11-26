# Kosu analizi: 2026-11-26-pyb3-v1-kosu2

Kaynak: YOGUN bellek kaydi (416 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 4.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 97, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.3 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2415 / 14096 mm ilerledi).
Son durum: DUR. Donus 6 (kose 1, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 2, TERS 1), donuslerde toplam 0.9 sn. Ani teker komut degisimi 22 (4.8/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (0.01 - 4.49 sn)
Yer: rota 184 mm: onceki eleman 11 L90C (296 mm geride), sonraki 10 L90C (776 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1368 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -122 derece farkli
- geri girdigi yer: rota 2408 mm, eleman 8 R90C'den 404 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 664 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SAG dondu (-100 derece, 321 ms); burada beklenen eleman 10 L90C (+88 derece)
- donusu tetikleyen okuma D/C/E/F = 98/97/98/32
```
      +0 ms T        D/C/E/F  99  98  97  98  komut  679/ 680  yon     +1 rota     -1 hata   +1  rota   184 mm
     +11 ms T        D/C/E/F  99  97  97  98  komut  729/ 730  yon     +1 rota     -1 hata   +1  rota   184 mm
     +21 ms T        D/C/E/F  99  97  97  98  komut  778/ 781  yon     +1 rota     -1 hata   +1  rota   184 mm
     +32 ms T        D/C/E/F  98  97  97  98  komut  817/ 822  yon     +1 rota     -1 hata   +1  rota   187 mm
     +42 ms T        D/C/E/F  98  97  97  98  komut  798/ 841  yon     +1 rota     -0 hata   +1  rota   190 mm
     +54 ms T        D/C/E/F  97  97  97  98  komut  781/ 858  yon     +0 rota     -1 hata   +1  rota   194 mm
     +64 ms T        D/C/E/F  97  96  97  97  komut  788/ 851  yon     +0 rota     -1 hata   +1  rota   199 mm
     +76 ms T        D/C/E/F  96  95  94  97  komut  808/ 831  yon     +0 rota     -1 hata   +1  rota   203 mm
     +87 ms T        D/C/E/F  95  95  95  96  komut  783/ 856  yon     -0 rota     -1 hata   +0  rota   232 mm
    +100 ms T        D/C/E/F  95  95  96  96  komut  820/ 819  yon     -0 rota     -1 hata   +0  rota   376 mm
    +111 ms T        D/C/E/F  95  95  96  96  komut  814/ 825  yon     -0 rota     -1 hata   +0  rota   496 mm
    +122 ms T        D/C/E/F  96  96  96  97  komut  806/ 833  yon     -0 rota     -1 hata   +0  rota   596 mm
    +134 ms T        D/C/E/F  95  93  95  96  komut  840/ 799  yon     -0 rota     -1 hata   +0  rota   600 mm
    +145 ms T        D/C/E/F  95  94  95  96  komut  831/ 808  yon     -0 rota     -1 hata   +0  rota   606 mm
    +158 ms T        D/C/E/F  96  95  95  96  komut  829/ 810  yon     -0 rota     -1 hata   +0  rota   613 mm
    +169 ms T        D/C/E/F  96  96  95  96  komut  829/ 810  yon     +0 rota     -1 hata   +1  rota   619 mm
    +180 ms T        D/C/E/F  95  94  94  96  komut  834/ 805  yon     +0 rota     -1 hata   +1  rota   624 mm
    +191 ms T        D/C/E/F  96  94  94  96  komut  832/ 807  yon     +0 rota     -1 hata   +1  rota   629 mm
    +204 ms T        D/C/E/F  96  98  95  97  komut  819/ 820  yon     +0 rota     -1 hata   +1  rota   638 mm
    +215 ms T        D/C/E/F  97  95  95  96  komut  824/ 815  yon     +0 rota     -1 hata   +1  rota   643 mm
    +227 ms T        D/C/E/F  97  96  95  96  komut  810/ 829  yon     +0 rota     -1 hata   +1  rota   651 mm
    +237 ms T        D/C/E/F  98  99  96  96  komut  818/ 821  yon     +0 rota     -1 hata   +1  rota   657 mm
    +248 ms T        D/C/E/F  98  97  96  96  komut  812/ 827  yon     +0 rota     -1 hata   +1  rota   663 mm
    +260 ms T        D/C/E/F  99  89  96  96  komut  769/ 870  yon     +0 rota     -1 hata   +1  rota   669 mm
    +272 ms T        D/C/E/F  99  84  96  96  komut  756/ 883  yon     -0 rota     -1 hata   +0  rota   678 mm
    +282 ms T        D/C/E/F  99  68  97  97  komut  673/ 966  yon     -0 rota     -1 hata   +0  rota   685 mm
    +293 ms T        D/C/E/F  99  56  96  96  komut  611/1000  yon     -0 rota     -1 hata   +0  rota   691 mm
    +305 ms T        D/C/E/F  99  50  97  96  komut  590/1000  yon     -0 rota     -1 hata   +0  rota   698 mm
    +317 ms T        D/C/E/F  99  44  97  97  komut  573/1000  yon     +0 rota     -1 hata   +1  rota   707 mm
    +327 ms T        D/C/E/F  99  32  97  96  komut  538/1000  yon     +0 rota     -1 hata   +1  rota   714 mm
    +338 ms T        D/C/E/F  99  28  97  96  komut  571/1000  yon     +0 rota     -1 hata   +1  rota   722 mm
    +348 ms T        D/C/E/F  99  31  97  96  komut  619/1000  yon     +1 rota     -1 hata   +1  rota   729 mm
    +359 ms T        D/C/E/F  99  41  97  96  komut  691/ 948  yon     +2 rota     -1 hata   +2  rota   736 mm
    +371 ms T        D/C/E/F  99  53  97  96  komut  773/ 866  yon     +2 rota     -1 hata   +3  rota   744 mm
    +383 ms T        D/C/E/F  99  98  97  97  komut 1000/ 616  yon     +4 rota     -1 hata   +4  rota   755 mm
    +394 ms T        D/C/E/F  99  97  97  97  komut 1000/ 611  yon     +5 rota     -1 hata   +5  rota   762 mm
    +404 ms T        D/C/E/F  98  96  97  97  komut  997/ 642  yon     +6 rota     -1 hata   +6  rota   770 mm
    +415 ms T        D/C/E/F  98  96  43  97  komut 1000/ 377  yon     +7 rota     -1 hata   +8  rota   777 mm
    +426 ms T        D/C/E/F  98  96  10  97  komut 1000/ 220  yon     +8 rota     -1 hata   +9  rota   785 mm
    +436 ms T        D/C/E/F  97  95   0  97  komut 1000/ 220  yon     +9 rota     -1 hata  +10  rota   793 mm
    +447 ms T        D/C/E/F  96  95   0  98  komut 1000/ 263  yon    +10 rota     -1 hata  +11  rota   801 mm
    +458 ms T        D/C/E/F  96  95   0  98  komut 1000/ 321  yon    +11 rota     -1 hata  +12  rota   811 mm
    +468 ms T        D/C/E/F  96  95   6  98  komut 1000/ 419  yon    +12 rota     -1 hata  +12  rota   817 mm
    +478 ms T        D/C/E/F  96  95  30  99  komut 1000/ 631  yon    +12 rota     -1 hata  +12  rota   823 mm
    +488 ms T        D/C/E/F  96  95  50  99  komut  857/ 782  yon    +11 rota     -1 hata  +12  rota   829 mm
    +499 ms T        D/C/E/F  96  95  50  99  komut  809/ 830  yon    +10 rota     -1 hata  +11  rota   836 mm
    +509 ms T        D/C/E/F  96  96   4  99  komut  993/ 646  yon     +9 rota     -1 hata   +9  rota   843 mm
    +521 ms T        D/C/E/F  96  96   0  99  komut  994/ 645  yon     +7 rota     -1 hata   +8  rota   851 mm
    +533 ms T        D/C/E/F  96  96   0  99  komut  896/ 743  yon     +4 rota     -1 hata   +5  rota   862 mm
    +544 ms T        D/C/E/F  96  96  16  99  komut  785/ 854  yon     +1 rota     -1 hata   +2  rota   869 mm
    +554 ms T        D/C/E/F  96  97  85  98  komut  372/1000  yon     -1 rota     -1 hata   -0  rota   876 mm
    +565 ms T        D/C/E/F  96  91  99  98  komut  388/1000  yon     -3 rota     -1 hata   -2  rota   882 mm
    +575 ms T        D/C/E/F  97  10  99  98  komut  220/1000  yon     -6 rota     -1 hata   -5  rota   890 mm
    +585 ms T        D/C/E/F  98   0  98  98  komut  220/1000  yon     -9 rota     -1 hata   -8  rota   898 mm
    +596 ms T        D/C/E/F  98  24  97  98  komut  242/1000  yon    -11 rota     -1 hata  -10  rota   906 mm
    +607 ms T        D/C/E/F  89  96  96  98  komut  677/ 962  yon    -13 rota     -1 hata  -13  rota   914 mm
    +612 ms SOL_BAS  D/C/E/F  19  96  96  98  komut -1000/ 780  yon    -14 rota     -1 hata  -13  rota   914 mm
    +622 ms SOL      D/C/E/F   0  96  96  98  komut -1000/ 780  yon    -16 rota     -0 hata  -15  rota   925 mm
    +632 ms SOL      D/C/E/F   0  97  97  99  komut -1000/ 780  yon    -17 rota     -1 hata  -16  rota   930 mm
    +642 ms SOL      D/C/E/F  31  98  97  99  komut -1000/ 780  yon    -18 rota     -1 hata  -17  rota   932 mm
    +652 ms SOL      D/C/E/F  91  98  97  99  komut -1000/ 780  yon    -18 rota     -1 hata  -17  rota   935 mm
    +664 ms SOL      D/C/E/F 100  99  98  99  komut    0/ 780  yon    -17 rota     -1 hata  -16  rota   940 mm
    +674 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 780  yon    -16 rota     -0 hata  -15  rota   943 mm
    +685 ms SOL      D/C/E/F  44 100  99  99  komut    0/ 780  yon    -13 rota     -0 hata  -13  rota   947 mm
    +695 ms SOL      D/C/E/F   1 100  99  99  komut    0/ 780  yon    -10 rota     +1 hata  -11  rota   951 mm
    +705 ms SOL      D/C/E/F   1 100 100 100  komut    0/ 780  yon     -7 rota     +1 hata   -8  rota   955 mm
    +716 ms SOL      D/C/E/F  98 100 100 100  komut    0/ 780  yon     -3 rota     +2 hata   -5  rota   960 mm
    +726 ms SOL      D/C/E/F  99  62 100  99  komut    0/ 780  yon     +1 rota     +4 hata   -3  rota   966 mm
    +730 ms SOL      D/C/E/F  99   0  99  99  komut    0/ 780  yon     +3 rota     +5 hata   -2  rota   970 mm
    +740 ms SOL_BIT  D/C/E/F  99  51  99  99  komut 1000/   0  yon     +8 rota     +8 hata   +0  rota   976 mm
    +751 ms T        D/C/E/F  99  99  99  99  komut 1000/   0  yon    +12 rota    +11 hata   +1  rota   984 mm
    +764 ms T        D/C/E/F  99  98   1  99  komut 1000/   0  yon    +17 rota    +15 hata   +2  rota   990 mm
    +776 ms T        D/C/E/F  99  96  99  99  komut 1000/   0  yon    +22 rota    +21 hata   +1  rota  1004 mm
    +786 ms T        D/C/E/F  98  96  98   1  komut 1000/   0  yon    +25 rota    +25 hata   +1  rota  1008 mm
    +798 ms T        D/C/E/F  97  92  97   0  komut 1000/  80  yon    +29 rota    +28 hata   +1  rota  1015 mm
    +811 ms T        D/C/E/F  97  92  96  72  komut 1000/ 341  yon    +33 rota    +32 hata   +1  rota  1018 mm
    +822 ms T        D/C/E/F  98  94  97  99  komut 1000/ 528  yon    +35 rota    +35 hata   +0  rota  1025 mm
    +833 ms T        D/C/E/F  97  95  98  99  komut  991/ 648  yon    +37 rota    +38 hata   -1  rota  1030 mm
    +860 ms T        D/C/E/F  94  92  96  99  komut  916/ 723  yon    +38 rota    +39 hata   -1  rota  1032 mm
    +871 ms T        D/C/E/F  95  94  97  99  komut  789/ 850  yon    +39 rota    +39 hata   +0  rota  1032 mm
    +881 ms T        D/C/E/F  97  96  98  99  komut  826/ 813  yon    +39 rota    +39 hata   +0  rota  1032 mm
    +893 ms T        D/C/E/F  97  97  98  99  komut  803/ 836  yon    +39 rota    +39 hata   +0  rota  1032 mm
    +904 ms T        D/C/E/F  95  95  98  99  komut  783/ 856  yon    +39 rota    +39 hata   +0  rota  1032 mm
    +915 ms T        D/C/E/F  94  95  99  99  komut  814/ 825  yon    +39 rota    +39 hata   -0  rota  1032 mm
    +925 ms T        D/C/E/F  95  96  99  99  komut  776/ 863  yon    +38 rota    +39 hata   -0  rota  1032 mm
    +937 ms T        D/C/E/F  95  97  99  99  komut  805/ 834  yon    +38 rota    +39 hata   -0  rota  1032 mm
    +948 ms T        D/C/E/F  95  97  98  99  komut  797/ 842  yon    +38 rota    +39 hata   -1  rota  1032 mm
    +958 ms T        D/C/E/F  96  96  98  99  komut  823/ 816  yon    +38 rota    +39 hata   -1  rota  1032 mm
    +970 ms T        D/C/E/F  96  96  98  99  komut  810/ 829  yon    +38 rota    +39 hata   -1  rota  1032 mm
    +981 ms T        D/C/E/F  97  97  98  99  komut  808/ 831  yon    +38 rota    +39 hata   -1  rota  1032 mm
    +991 ms T        D/C/E/F  97  96  98  99  komut  825/ 814  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1004 ms T        D/C/E/F  97  96  96  99  komut  815/ 824  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1016 ms T        D/C/E/F  98  96  96  99  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1028 ms T        D/C/E/F  99  96  95  99  komut  807/ 832  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1040 ms T        D/C/E/F  99  96  94  99  komut  819/ 820  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1051 ms T        D/C/E/F  99  96  95  99  komut  822/ 817  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1061 ms T        D/C/E/F  99  96  94  99  komut  830/ 809  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1073 ms T        D/C/E/F  99  97  94  99  komut  820/ 819  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1086 ms T        D/C/E/F  99  98  95  99  komut  829/ 810  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1096 ms T        D/C/E/F  99  99  96  98  komut  829/ 810  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1107 ms T        D/C/E/F  99  99  96  98  komut  825/ 814  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1119 ms T        D/C/E/F  99  98  97  98  komut  827/ 812  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1132 ms T        D/C/E/F  99  98  97  98  komut  819/ 820  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1143 ms T        D/C/E/F  99  97  97  98  komut  831/ 808  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1155 ms T        D/C/E/F  99  96  97  98  komut  822/ 817  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1165 ms T        D/C/E/F  98  96  96  98  komut  823/ 816  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1178 ms T        D/C/E/F  98  95  96  98  komut  821/ 818  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1189 ms T        D/C/E/F  97  94  96  97  komut  814/ 825  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1199 ms T        D/C/E/F  97  93  95  97  komut  817/ 822  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1209 ms T        D/C/E/F  96  93  95  97  komut  805/ 834  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1221 ms T        D/C/E/F  96  92  94  97  komut  810/ 829  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1233 ms T        D/C/E/F  96  92  94  97  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1245 ms T        D/C/E/F  95  92  93  97  komut  813/ 826  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1255 ms T        D/C/E/F  95  92  93  97  komut  820/ 819  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1265 ms T        D/C/E/F  95  92  93  97  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1276 ms T        D/C/E/F  95  93  93  97  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1287 ms T        D/C/E/F  96  94  94  97  komut  828/ 811  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1299 ms T        D/C/E/F  96  95  94  97  komut  826/ 813  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1312 ms T        D/C/E/F  96  97  95  97  komut  820/ 819  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1322 ms T        D/C/E/F  96  97  95  97  komut  824/ 815  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1334 ms T        D/C/E/F  96  97  96  96  komut  823/ 816  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1344 ms T        D/C/E/F  97  98  96  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1355 ms T        D/C/E/F  97  98  96  96  komut  824/ 815  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1368 ms T        D/C/E/F  97  98  96  96  komut  817/ 822  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1379 ms T        D/C/E/F  97  98  96  96  komut  815/ 824  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1390 ms T        D/C/E/F  98  98  96  96  komut  823/ 816  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1402 ms T        D/C/E/F  99  97  96  96  komut  814/ 825  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1414 ms T        D/C/E/F  99  97  95  96  komut  816/ 823  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1426 ms T        D/C/E/F  99  96  94  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1436 ms T        D/C/E/F  99  96  94  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1447 ms T        D/C/E/F  99  96  93  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1458 ms T        D/C/E/F  99  96  93  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1470 ms T        D/C/E/F  99  96  93  96  komut  811/ 828  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1481 ms T        D/C/E/F  99  97  93  96  komut  820/ 819  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1492 ms T        D/C/E/F  99  97  94  96  komut  821/ 818  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1503 ms T        D/C/E/F  99  97  94  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1514 ms T        D/C/E/F  99  97  94  96  komut  824/ 815  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1526 ms T        D/C/E/F  99  97  95  96  komut  824/ 815  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1536 ms T        D/C/E/F  98  97  96  96  komut  830/ 809  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1546 ms T        D/C/E/F  98  96  96  96  komut  833/ 806  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1556 ms T        D/C/E/F  98  96  96  96  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1567 ms T        D/C/E/F  97  96  97  96  komut  824/ 815  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1578 ms T        D/C/E/F  97  96  97  96  komut  817/ 822  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1589 ms T        D/C/E/F  97  95  97  96  komut  811/ 828  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1600 ms T        D/C/E/F  96  95  97  96  komut  817/ 822  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1610 ms T        D/C/E/F  96  94  97  96  komut  808/ 831  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1621 ms T        D/C/E/F  96  93  96  96  komut  808/ 831  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1633 ms T        D/C/E/F  96  93  96  96  komut  814/ 825  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1643 ms T        D/C/E/F  96  93  95  96  komut  806/ 833  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1655 ms T        D/C/E/F  96  93  95  97  komut  820/ 819  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1666 ms T        D/C/E/F  96  93  95  97  komut  822/ 817  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1692 ms T        D/C/E/F  96  94  95  97  komut  821/ 818  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1703 ms T        D/C/E/F  96  95  95  97  komut  827/ 812  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1714 ms T        D/C/E/F  96  96  96  97  komut  819/ 820  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1726 ms T        D/C/E/F  96  97  96  97  komut  820/ 819  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1737 ms T        D/C/E/F  97  98  97  97  komut  819/ 820  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1749 ms T        D/C/E/F  98  99  98  97  komut  812/ 827  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1759 ms T        D/C/E/F  98  99  98  97  komut  819/ 820  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1770 ms T        D/C/E/F  98  99  98  98  komut  811/ 828  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1781 ms T        D/C/E/F  99  99  99  98  komut  818/ 821  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1792 ms T        D/C/E/F  99  99  99  98  komut  812/ 827  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1804 ms T        D/C/E/F  99  99  99  98  komut  811/ 828  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1815 ms T        D/C/E/F  99  98  99  98  komut  817/ 822  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1825 ms T        D/C/E/F  99  97  98  98  komut  812/ 827  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1836 ms T        D/C/E/F  99  97  98  98  komut  812/ 827  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1847 ms T        D/C/E/F  99  96  97  98  komut  817/ 822  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1859 ms T        D/C/E/F  99  96  97  98  komut  815/ 824  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1870 ms T        D/C/E/F  99  96  96  98  komut  819/ 820  yon    +37 rota    +39 hata   -1  rota  1032 mm
   +1880 ms T        D/C/E/F  99  95  96  98  komut  826/ 813  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1891 ms T        D/C/E/F  99  95  96  92  komut  832/ 807  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1903 ms T        D/C/E/F  99  95  96  99  komut  828/ 811  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1915 ms T        D/C/E/F  98  96  96  99  komut  825/ 814  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1925 ms T        D/C/E/F  98  96  93  99  komut  825/ 814  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1936 ms T        D/C/E/F  98  94  97  99  komut  823/ 816  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1947 ms SAG_BAS  D/C/E/F  98  97  98  32  komut  780/-1000  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1958 ms SAG      D/C/E/F  97  96  98   0  komut  780/-1000  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1968 ms SAG      D/C/E/F  84  96  61  23  komut  780/-1000  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1978 ms SAG      D/C/E/F  97  95   0  99  komut  780/-1000  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +1989 ms SAG      D/C/E/F  96  94   3  99  komut  780/   0  yon    +38 rota    +39 hata   -1  rota  1032 mm
   +2000 ms SAG      D/C/E/F  97   0  98  99  komut  780/   0  yon    +38 rota    +39 hata   -2  rota  1032 mm
   +2011 ms SAG      D/C/E/F  45   0  99  99  komut  780/   0  yon    +37 rota    +39 hata   -2  rota  1032 mm
   +2021 ms SAG      D/C/E/F   0  98  99  99  komut  780/   0  yon    +35 rota    +39 hata   -3  rota  1032 mm
   +2031 ms SAG      D/C/E/F  54  98  99 100  komut  780/   0  yon    +33 rota    +39 hata   -5  rota  1032 mm
   +2041 ms SAG      D/C/E/F  98  97  99 100  komut  780/   0  yon    +31 rota    +39 hata   -8  rota  1032 mm
   +2052 ms SAG      D/C/E/F  98  97  99 100  komut  780/   0  yon    +27 rota    +39 hata  -12  rota  1032 mm
   +2062 ms SAG      D/C/E/F  98  97  99 100  komut  780/   0  yon    +23 rota    +39 hata  -15  rota  1032 mm
   +2072 ms SAG      D/C/E/F  99  99 100 100  komut  780/   0  yon    +19 rota    +41 hata  -22  rota  1036 mm
   +2082 ms SAG      D/C/E/F  99  99 100 100  komut  780/   0  yon    +15 rota    +43 hata  -28  rota  1042 mm
   +2092 ms SAG      D/C/E/F  99  99 100 100  komut  780/   0  yon    +10 rota    +38 hata  -28  rota  1052 mm
   +2102 ms SAG      D/C/E/F  99  99 100 100  komut  780/   0  yon     +5  (ROTADAN KOPUK)
   +2112 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon     -0  (ROTADAN KOPUK)
   +2124 ms SAG      D/C/E/F  98  97  98 100  komut  780/   0  yon     -5  (ROTADAN KOPUK)
   +2134 ms SAG      D/C/E/F  97  97  96  99  komut  780/   0  yon    -10  (ROTADAN KOPUK)
   +2144 ms SAG      D/C/E/F  98  98  96  99  komut  780/   0  yon    -15  (ROTADAN KOPUK)
   +2155 ms SAG      D/C/E/F  98  99  98 100  komut  780/   0  yon    -20  (ROTADAN KOPUK)
   +2165 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon    -25  (ROTADAN KOPUK)
   +2175 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon    -29  (ROTADAN KOPUK)
   +2185 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon    -33  (ROTADAN KOPUK)
   +2195 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon    -38  (ROTADAN KOPUK)
   +2206 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon    -42  (ROTADAN KOPUK)
   +2217 ms SAG      D/C/E/F  99  99  99 100  komut  780/   0  yon    -46  (ROTADAN KOPUK)
   +2227 ms SAG      D/C/E/F  99  99  99  99  komut  780/   0  yon    -49  (ROTADAN KOPUK)
   +2237 ms SAG      D/C/E/F  99  98  99  99  komut  780/   0  yon    -52  (ROTADAN KOPUK)
   +2247 ms SAG      D/C/E/F  99  97  99  46  komut  780/   0  yon    -56  (ROTADAN KOPUK)
   +2257 ms SAG      D/C/E/F  99  97  98   0  komut  780/   0  yon    -59  (ROTADAN KOPUK)
   +2268 ms SAG_BIT  D/C/E/F  99  96  97   0  komut  520/ 520  yon    -63  (ROTADAN KOPUK)
   +2280 ms T        D/C/E/F  99  94  97  17  komut  520/ 520  yon    -67  (ROTADAN KOPUK)
   +2290 ms T        D/C/E/F  99  94  96  73  komut  520/ 520  yon    -69  (ROTADAN KOPUK)
   +2300 ms T        D/C/E/F  99  94  65 100  komut  520/ 520  yon    -72  (ROTADAN KOPUK)
   +2310 ms T        D/C/E/F  98  94  11  99  komut  675/ 684  yon    -74  (ROTADAN KOPUK)
   +2320 ms T        D/C/E/F  98  94   0  99  komut  822/ 637  yon    -76  (ROTADAN KOPUK)
   +2330 ms T        D/C/E/F  97  94   0  99  komut  888/ 671  yon    -79  (ROTADAN KOPUK)
   +2340 ms T        D/C/E/F  97  95   7  99  komut  910/ 729  yon    -81  (ROTADAN KOPUK)
   +2350 ms T        D/C/E/F  97  95  41  99  komut  725/ 914  yon    -83  (ROTADAN KOPUK)
   +2361 ms T        D/C/E/F  96  95  84  99  komut  554/1000  yon    -84  (ROTADAN KOPUK)
   +2372 ms T        D/C/E/F  96  84  97  93  komut  521/1000  yon    -86  (ROTADAN KOPUK)
   +2383 ms T        D/C/E/F  96  44  97  75  komut  383/1000  yon    -88  (ROTADAN KOPUK)
   +2395 ms T        D/C/E/F  96  11  97  72  komut  287/1000  yon    -89  (ROTADAN KOPUK)
   +2406 ms T        D/C/E/F  97   0  97  90  komut  274/1000  yon    -90  (ROTADAN KOPUK)
   +2418 ms T        D/C/E/F  97   0  97  98  komut  329/1000  yon    -90  (ROTADAN KOPUK)
   +2428 ms T        D/C/E/F  97   0  97  98  komut  359/1000  yon    -91  (ROTADAN KOPUK)
   +2438 ms T        D/C/E/F  97   0  97  98  komut  400/1000  yon    -91  (ROTADAN KOPUK)
   +2450 ms T        D/C/E/F  97   0  97  98  komut  431/1000  yon    -91  (ROTADAN KOPUK)
   +2462 ms T        D/C/E/F  98   0  97  98  komut  470/1000  yon    -90  (ROTADAN KOPUK)
   +2472 ms T        D/C/E/F  98   0  96  98  komut  517/1000  yon    -90  (ROTADAN KOPUK)
   +2482 ms T        D/C/E/F  98   0  96  98  komut  571/1000  yon    -89  (ROTADAN KOPUK)
   +2494 ms T        D/C/E/F  99   0  96  94  komut  618/1000  yon    -88  (ROTADAN KOPUK)
   +2506 ms T        D/C/E/F  99   0  96  74  komut  711/ 928  yon    -86  (ROTADAN KOPUK)
   +2518 ms T        D/C/E/F  99  26  96  73  komut  919/ 720  yon    -84  (ROTADAN KOPUK)
   +2529 ms T        D/C/E/F  99  99  96  98  komut 1000/ 354  yon    -81  (ROTADAN KOPUK)
   +2539 ms T        D/C/E/F  99  99  83  98  komut 1000/ 385  yon    -79  (ROTADAN KOPUK)
   +2567 ms T        D/C/E/F 100  99  13  98  komut 1000/ 220  yon    -76  (ROTADAN KOPUK)
   +2577 ms T        D/C/E/F 100  99  96  98  komut  917/ 722  yon    -71  (ROTADAN KOPUK)
   +2588 ms SAG_BAS  D/C/E/F  99  99  98  20  komut  780/-1000  yon    -69  (ROTADAN KOPUK)
   +2598 ms SAG      D/C/E/F  99  99  98   0  komut  780/-1000  yon    -67  (ROTADAN KOPUK)
   +2608 ms SAG      D/C/E/F  99  99  98   0  komut  780/-1000  yon    -66  (ROTADAN KOPUK)
   +2619 ms SAG      D/C/E/F  99  99  98  30  komut  780/   0  yon    -66  (ROTADAN KOPUK)
   +2629 ms SAG      D/C/E/F  99  99  98  84  komut  780/   0  yon    -66  (ROTADAN KOPUK)
   +2640 ms SAG      D/C/E/F  99  99  98  99  komut  780/   0  yon    -66  (ROTADAN KOPUK)
   +2650 ms SAG      D/C/E/F 100  99  99  99  komut  780/   0  yon    -68  (ROTADAN KOPUK)
   +2660 ms SAG      D/C/E/F 100  98  99   6  komut  780/   0  yon    -70  (ROTADAN KOPUK)
   +2671 ms SAG      D/C/E/F 100  98  99   0  komut  780/   0  yon    -73  (ROTADAN KOPUK)
   +2681 ms SAG      D/C/E/F  99  97  99   9  komut  780/   0  yon    -76  (ROTADAN KOPUK)
   +2691 ms SAG      D/C/E/F  99  96  99 100  komut  780/   0  yon    -80  (ROTADAN KOPUK)
   +2702 ms SAG      D/C/E/F  99  95   3  99  komut  780/   0  yon    -85  (ROTADAN KOPUK)
   +2704 ms SAG      D/C/E/F  99  95   3  99  komut  780/   0  yon    -85  (ROTADAN KOPUK)
   +2714 ms SAG_BIT  D/C/E/F  98  96  13  99  komut    0/1000  yon    -90  (ROTADAN KOPUK)
   +2725 ms T        D/C/E/F  98  96  98  98  komut    0/1000  yon    -95  (ROTADAN KOPUK)
   +2735 ms T        D/C/E/F  98  52  97  79  komut    0/1000  yon    -99  (ROTADAN KOPUK)
   +2745 ms T        D/C/E/F  99   2  97  98  komut    0/1000  yon   -104  (ROTADAN KOPUK)
   +2758 ms T        D/C/E/F  76  98  96  98  komut    0/1000  yon   -109  (ROTADAN KOPUK)
   +2771 ms T        D/C/E/F   1  96  74  97  komut   80/1000  yon   -114  (ROTADAN KOPUK)
   +2782 ms T        D/C/E/F  97  95  95  96  komut  225/1000  yon   -118  (ROTADAN KOPUK)
   +2794 ms T        D/C/E/F  97  96  96  97  komut  447/1000  yon   -121  (ROTADAN KOPUK)
   +2806 ms T        D/C/E/F  98  98  98  98  komut  553/1000  yon   -123  (ROTADAN KOPUK)
   +2818 ms T        D/C/E/F  98  91  98  98  komut  590/1000  yon   -125  (ROTADAN KOPUK)
   +2828 ms T        D/C/E/F  98  98  97  96  komut  661/ 978  yon   -126  (ROTADAN KOPUK)
   +2840 ms T        D/C/E/F  97  98  97  95  komut  712/ 927  yon   -128  (ROTADAN KOPUK)
   +2850 ms T        D/C/E/F  97  98  97  96  komut  748/ 891  yon   -128  (ROTADAN KOPUK)
   +2860 ms T        D/C/E/F  98  99  97  96  komut  797/ 842  yon   -129  (ROTADAN KOPUK)
   +2872 ms T        D/C/E/F  98  99  98  97  komut  829/ 810  yon   -129  (ROTADAN KOPUK)
   +2885 ms T        D/C/E/F  98  98  98  97  komut  821/ 818  yon   -129  (ROTADAN KOPUK)
   +2896 ms T        D/C/E/F  83  97  96  96  komut  790/ 849  yon   -129  (ROTADAN KOPUK)
   +2907 ms T        D/C/E/F  66  96  96  96  komut  765/ 874  yon   -129  (ROTADAN KOPUK)
   +2920 ms T        D/C/E/F  62  96  95  96  komut  767/ 872  yon   -129  (ROTADAN KOPUK)
   +2932 ms T        D/C/E/F  65  96  95  97  komut  747/ 892  yon   -129  (ROTADAN KOPUK)
   +2943 ms T        D/C/E/F  86  97  96  97  komut  828/ 811  yon   -129  (ROTADAN KOPUK)
   +2953 ms T        D/C/E/F  98  96  94  93  komut  818/ 821  yon   -129  (ROTADAN KOPUK)
   +2963 ms T        D/C/E/F 100  97  94  96  komut  829/ 810  yon   -129  (ROTADAN KOPUK)
   +2976 ms T        D/C/E/F 100  98  95  97  komut  830/ 809  yon   -129  (ROTADAN KOPUK)
   +2987 ms T        D/C/E/F 100  98  96  97  komut  815/ 824  yon   -128  (ROTADAN KOPUK)
   +2998 ms T        D/C/E/F 100  98  96  97  komut  821/ 818  yon   -128  (ROTADAN KOPUK)
   +3011 ms T        D/C/E/F 100  99  98  97  komut  848/ 791  yon   -128  (ROTADAN KOPUK)
   +3023 ms T        D/C/E/F 100  99  98  98  komut  810/ 829  yon   -128  (ROTADAN KOPUK)
   +3035 ms T        D/C/E/F 100  98  99  97  komut  827/ 812  yon   -128  (ROTADAN KOPUK)
   +3046 ms T        D/C/E/F 100  98  99  98  komut  826/ 813  yon   -128  (ROTADAN KOPUK)
   +3057 ms T        D/C/E/F  99  97  99  98  komut  808/ 831  yon   -128  (ROTADAN KOPUK)
   +3068 ms T        D/C/E/F  99  97  99  98  komut  822/ 817  yon   -128  (ROTADAN KOPUK)
   +3078 ms T        D/C/E/F  98  96  99  98  komut  815/ 824  yon   -128  (ROTADAN KOPUK)
   +3089 ms T        D/C/E/F  98  95  99  98  komut  809/ 830  yon   -128  (ROTADAN KOPUK)
   +3099 ms T        D/C/E/F  97  94  99  98  komut  823/ 816  yon   -128  (ROTADAN KOPUK)
   +3110 ms T        D/C/E/F  96  93  98  99  komut  810/ 829  yon   -128  (ROTADAN KOPUK)
   +3122 ms T        D/C/E/F  96  91  97  99  komut  791/ 848  yon   -128  (ROTADAN KOPUK)
   +3132 ms T        D/C/E/F  96  91  97  99  komut  803/ 836  yon   -128  (ROTADAN KOPUK)
   +3143 ms T        D/C/E/F  95  91  96  99  komut  830/ 809  yon   -128  (ROTADAN KOPUK)
   +3153 ms T        D/C/E/F  95  91  96  99  komut  855/ 784  yon   -128  (ROTADAN KOPUK)
   +3163 ms T        D/C/E/F  95  91  96  99  komut  836/ 803  yon   -128  (ROTADAN KOPUK)
   +3174 ms T        D/C/E/F  89  93  96  99  komut  832/ 807  yon   -128  (ROTADAN KOPUK)
   +3178 ms SOL_BAS  D/C/E/F  19  93  97  99  komut -1000/ 780  yon   -128  (ROTADAN KOPUK)
   +3189 ms SOL      D/C/E/F   0  94  96  99  komut -1000/ 780  yon   -128  (ROTADAN KOPUK)
   +3199 ms SOL      D/C/E/F   9  96  97  99  komut -1000/ 780  yon   -128 rota    -91 hata  -37  rota  2387 mm
   +3209 ms SOL      D/C/E/F  95  43  98  99  komut -1000/ 780  yon   -128 rota    -91 hata  -37  rota  2393 mm
   +3220 ms SOL      D/C/E/F  99   1  99  99  komut    0/ 780  yon   -128 rota    -91 hata  -37  rota  2397 mm
   +3230 ms SOL      D/C/E/F  98  11  92  99  komut    0/ 780  yon   -127 rota    -91 hata  -37  rota  2400 mm
   +3240 ms SOL      D/C/E/F  98  99  15  99  komut    0/ 780  yon   -127 rota    -91 hata  -36  rota  2403 mm
   +3250 ms SOL      D/C/E/F  98  99   2  99  komut    0/ 780  yon   -126 rota    -90 hata  -35  rota  2408 mm
   +3260 ms SOL      D/C/E/F  99  99 100   3  komut    0/ 780  yon   -124 rota    -91 hata  -33  rota  2413 mm
   +3271 ms SOL      D/C/E/F  99 100 100  34  komut    0/ 780  yon   -121 rota    -90 hata  -31  rota  2417 mm
   +3282 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 780  yon   -117 rota    -89 hata  -28  rota  2422 mm
   +3293 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 780  yon   -113 rota    -89 hata  -24  rota  2428 mm
   +3303 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 780  yon   -109 rota    -88 hata  -21  rota  2433 mm
   +3314 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 780  yon   -104 rota    -86 hata  -18  rota  2437 mm
   +3325 ms SOL      D/C/E/F 100  99 100 100  komut    0/ 780  yon    -99 rota    -85 hata  -14  rota  2442 mm
   +3335 ms SOL      D/C/E/F 100  99  99 100  komut    0/ 780  yon    -94 rota    -83 hata  -11  rota  2446 mm
   +3345 ms SOL      D/C/E/F 100  98  97  99  komut    0/ 780  yon    -89 rota    -82 hata   -7  rota  2450 mm
   +3356 ms SOL      D/C/E/F  99  96  96  99  komut    0/ 780  yon    -84 rota    -81 hata   -4  rota  2453 mm
   +3366 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 780  yon    -80 rota    -79 hata   -1  rota  2456 mm
   +3376 ms SOL      D/C/E/F 100  97  97  99  komut    0/ 780  yon    -75 rota    -75 hata   +0  rota  2462 mm
   +3386 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 780  yon    -70 rota    -72 hata   +1  rota  2470 mm
   +3397 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 780  yon    -66 rota    -67 hata   +1  rota  2476 mm
   +3409 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 780  yon    -61 rota    -62 hata   +1  rota  2488 mm
   +3421 ms SOL      D/C/E/F  99  98  97  99  komut    0/ 780  yon    -56 rota    -57 hata   +1  rota  2496 mm
   +3432 ms SOL      D/C/E/F  99  97  98  99  komut    0/ 780  yon    -52 rota    -53 hata   +1  rota  2504 mm
   +3442 ms SOL      D/C/E/F  99  97  98  99  komut    0/ 780  yon    -48 rota    -49 hata   +1  rota  2510 mm
   +3453 ms SOL      D/C/E/F  98  97  99  99  komut    0/ 780  yon    -44 rota    -44 hata   +0  rota  2520 mm
   +3478 ms SOL      D/C/E/F  98  97  99  99  komut    0/ 780  yon    -40 rota    -41 hata   +0  rota  2524 mm
   +3488 ms SOL      D/C/E/F  98  97  98  99  komut    0/ 780  yon    -32 rota    -34 hata   +1  rota  2537 mm
   +3499 ms SOL      D/C/E/F  97  57  98  99  komut    0/ 780  yon    -29 rota    -32 hata   +3  rota  2542 mm
   +3501 ms SOL      D/C/E/F  97  57  98  99  komut    0/ 780  yon    -29 rota    -32 hata   +3  rota  2542 mm
   +3512 ms SOL_BIT  D/C/E/F  97  96  98  99  komut 1000/   0  yon    -25 rota    -29 hata   +4  rota  2545 mm
   +3522 ms T        D/C/E/F  96  95  65  99  komut 1000/   0  yon    -21 rota    -27 hata   +5  rota  2548 mm
   +3533 ms T        D/C/E/F  96  94  90  67  komut 1000/   0  yon    -18 rota    -25 hata   +7  rota  2551 mm
   +3543 ms T        D/C/E/F  96  93  97  99  komut 1000/   0  yon    -16 rota    -23 hata   +7  rota  2554 mm
   +3556 ms T        D/C/E/F  96  93  96  99  komut 1000/   0  yon    -12 rota    -20 hata   +8  rota  2560 mm
   +3568 ms T        D/C/E/F  95  92  95  99  komut  975/ 384  yon    -10 rota    -18 hata   +8  rota  2564 mm
   +3578 ms T        D/C/E/F  95  94  95  99  komut  935/ 524  yon     -8 rota    -16 hata   +8  rota  2568 mm
   +3590 ms T        D/C/E/F  96  95  96  99  komut  894/ 665  yon     -7 rota    -16 hata   +9  rota  2568 mm
   +3602 ms T        D/C/E/F  96  95  96  99  komut  845/ 794  yon     -6 rota    -16 hata  +10  rota  2568 mm
   +3615 ms T        D/C/E/F  95  95  95  99  komut  774/ 865  yon     -6 rota    -16 hata  +10  rota  2568 mm
   +3626 ms T        D/C/E/F  96  96  95  99  komut  704/ 935  yon     -6 rota    -16 hata  +10  rota  2568 mm
   +3638 ms T        D/C/E/F  97  98  96  99  komut  676/ 963  yon     -8 rota    -16 hata   +9  rota  2568 mm
   +3648 ms T        D/C/E/F  97  99  96  98  komut  688/ 951  yon     -9 rota    -16 hata   +8  rota  2568 mm
   +3660 ms T        D/C/E/F  97  99  96  98  komut  653/ 986  yon    -10 rota    -16 hata   +6  rota  2568 mm
   +3671 ms T        D/C/E/F  98  99  97  98  komut  678/ 961  yon    -11 rota    -16 hata   +5  rota  2568 mm
   +3682 ms T        D/C/E/F  98  99  96  97  komut  711/ 928  yon    -12 rota    -16 hata   +4  rota  2568 mm
   +3692 ms T        D/C/E/F  99  99  96  93  komut  696/ 943  yon    -13 rota    -16 hata   +4  rota  2568 mm
   +3704 ms T        D/C/E/F  99  99  95  95  komut  732/ 907  yon    -13 rota    -16 hata   +3  rota  2568 mm
   +3716 ms T        D/C/E/F  99  98  96  97  komut  765/ 874  yon    -14 rota    -16 hata   +2  rota  2568 mm
   +3728 ms T        D/C/E/F  99  97  96  97  komut  781/ 858  yon    -14 rota    -16 hata   +2  rota  2568 mm
   +3738 ms T        D/C/E/F  95  96  94  91  komut  769/ 870  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3748 ms T        D/C/E/F  99  96  93  95  komut  771/ 868  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3760 ms T        D/C/E/F  99  95  93  96  komut  804/ 835  yon    -16 rota    -16 hata   +1  rota  2568 mm
   +3771 ms T        D/C/E/F  99  95  91  92  komut  804/ 835  yon    -16 rota    -16 hata   +1  rota  2568 mm
   +3783 ms T        D/C/E/F  96  95  91  91  komut  820/ 819  yon    -16 rota    -16 hata   +1  rota  2568 mm
   +3795 ms T        D/C/E/F  99  94  92  96  komut  829/ 810  yon    -16 rota    -16 hata   +1  rota  2568 mm
   +3806 ms T        D/C/E/F  99  94  92  96  komut  831/ 808  yon    -16 rota    -16 hata   +1  rota  2568 mm
   +3818 ms T        D/C/E/F  99  94  92  95  komut  844/ 795  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3830 ms T        D/C/E/F  99  95  93  96  komut  835/ 804  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3841 ms T        D/C/E/F  98  96  94  97  komut  836/ 803  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3851 ms T        D/C/E/F  97  95  94  96  komut  820/ 819  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3864 ms T        D/C/E/F  97  95  95  96  komut  815/ 824  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3874 ms T        D/C/E/F  97  96  97  97  komut  825/ 814  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3887 ms T        D/C/E/F  97  96  97  97  komut  800/ 839  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3899 ms T        D/C/E/F  96  96  97  97  komut  815/ 824  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3909 ms T        D/C/E/F  96  96  97  97  komut  817/ 822  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3921 ms T        D/C/E/F  96  96  97  97  komut  809/ 830  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3931 ms T        D/C/E/F  96  96  97  97  komut  818/ 821  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3941 ms T        D/C/E/F  96  95  96  97  komut  814/ 825  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3953 ms T        D/C/E/F  96  95  96  97  komut  825/ 814  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3963 ms T        D/C/E/F  96  94  95  97  komut  825/ 814  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3973 ms T        D/C/E/F  96  94  95  97  komut  822/ 817  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3985 ms T        D/C/E/F  96  95  94  97  komut  828/ 811  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +3995 ms T        D/C/E/F  97  95  94  97  komut  830/ 809  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +4006 ms T        D/C/E/F  97  96  94  97  komut  828/ 811  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +4019 ms T        D/C/E/F  97  96  94  97  komut  830/ 809  yon    -15 rota    -16 hata   +1  rota  2568 mm
   +4030 ms T        D/C/E/F  98  97  94  97  komut 1000/ 623  yon    -14 rota    -15 hata   +1  rota  2571 mm
   +4043 ms T        D/C/E/F  98  98  94  97  komut  975/ 664  yon    -13 rota    -12 hata   -0  rota  2576 mm
   +4055 ms T        D/C/E/F  99  99  95  97  komut  909/ 730  yon    -12 rota    -13 hata   +1  rota  2576 mm
   +4066 ms T        D/C/E/F  99  99  96  96  komut  901/ 738  yon    -11 rota    -10 hata   -1  rota  2583 mm
   +4078 ms T        D/C/E/F  99  99  96  81  komut  884/ 755  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4089 ms T        D/C/E/F  93  98  78  56  komut 1000/ 620  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4097 ms SAG_BAS  D/C/E/F  73  78  56  32  komut  780/-1000  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4108 ms SAG      D/C/E/F  52  57  35  13  komut  780/-1000  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4112 ms SAG_BIT  D/C/E/F  40  43  23  13  komut  800/ 800  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4123 ms T        D/C/E/F  45  46  23   9  komut  990/ 649  yon    -11 rota     -9 hata   -1  rota  2584 mm
   +4133 ms T        D/C/E/F  56  54  31  17  komut 1000/ 580  yon    -11 rota    -10 hata   -1  rota  2584 mm
   +4144 ms T        D/C/E/F  72  58  35  16  komut 1000/ 379  yon    -10 rota    -10 hata   -1  rota  2584 mm
   +4156 ms T        D/C/E/F  67  52  34  18  komut 1000/ 450  yon     -9 rota     -9 hata   +1  rota  2584 mm
   +4168 ms T        D/C/E/F  67  53  36  25  komut 1000/ 571  yon     -8 rota     -9 hata   +2  rota  2584 mm
   +4179 ms T        D/C/E/F  77  64  66  40  komut  975/ 664  yon     -7 rota     -9 hata   +2  rota  2584 mm
   +4191 ms T        D/C/E/F  99  93  93  97  komut  845/ 794  yon     -6 rota     -9 hata   +3  rota  2584 mm
   +4204 ms T        D/C/E/F  99  94  96  98  komut  883/ 756  yon     -6 rota     -9 hata   +3  rota  2584 mm
   +4217 ms T        D/C/E/F  98  92  94  93  komut  825/ 814  yon     -6 rota     -9 hata   +4  rota  2584 mm
   +4229 ms T        D/C/E/F  96  91  94  95  komut  756/ 883  yon     -6 rota     -9 hata   +4  rota  2584 mm
   +4240 ms T        D/C/E/F  89  90  94  94  komut  787/ 852  yon     -6 rota    -10 hata   +3  rota  2584 mm
   +4252 ms T        D/C/E/F  85  90  93  90  komut  823/ 816  yon     -6 rota     -9 hata   +3  rota  2584 mm
   +4264 ms T        D/C/E/F  82  86  82  84  komut  827/ 812  yon     -6 rota    -10 hata   +3  rota  2584 mm
   +4276 ms T        D/C/E/F  58  74  71  60  komut  880/ 759  yon     -6 rota    -10 hata   +4  rota  2584 mm
   +4287 ms T        D/C/E/F  51  63  62  48  komut  841/ 798  yon     -6 rota     -9 hata   +4  rota  2584 mm
   +4299 ms T        D/C/E/F  43  45  54  37  komut  847/ 792  yon     -5 rota     -9 hata   +4  rota  2584 mm
   +4304 ms SAG_BAS  D/C/E/F  43  45  48  30  komut  780/-1000  yon     -5 rota     -9 hata   +4  rota  2584 mm
   +4308 ms SAG_BIT  D/C/E/F  32  45  48  30  komut  800/ 800  yon     -5 rota     -9 hata   +4  rota  2584 mm
   +4318 ms K        D/C/E/F  24  37  43  25  komut  800/ 800  yon     -5 rota     -9 hata   +4  rota  2584 mm
   +4329 ms K        D/C/E/F  16  30  35  23  komut  800/ 800  yon     -5 rota     -9 hata   +4  rota  2584 mm
   +4356 ms K        D/C/E/F   9  23  32  21  komut  800/ 800  yon     -6 rota     -9 hata   +4  rota  2584 mm
   +4368 ms K        D/C/E/F   0   1  17  17  komut  800/ 800  yon     -8 rota    -10 hata   +2  rota  2584 mm
   +4378 ms K        D/C/E/F   0   0  10  14  komut  800/ 800  yon     -8 rota     -9 hata   +1  rota  2584 mm
   +4388 ms K        D/C/E/F   0   0   3  12  komut  800/ 800  yon     -8 rota     -9 hata   +1  rota  2584 mm
   +4398 ms K        D/C/E/F   0   0   0   8  komut  800/ 800  yon     -9 rota     -9 hata   +1  rota  2584 mm
   +4408 ms K        D/C/E/F   0   0   0   5  komut  800/ 800  yon     -9 rota     -9 hata   +0  rota  2584 mm
   +4419 ms K        D/C/E/F   0   0   0   1  komut  800/ 800  yon    -10 rota     -9 hata   -0  rota  2584 mm
   +4429 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -10 rota     -9 hata   -0  rota  2584 mm
   +4439 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4449 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4459 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -10 rota     -9 hata   -1  rota  2584 mm
   +4469 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -11 rota     -9 hata   -1  rota  2584 mm
   +4479 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -11 rota     -9 hata   -1  rota  2584 mm
   +4490 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -11 rota     -9 hata   -1  rota  2584 mm
   +4501 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -11 rota     -9 hata   -1  rota  2584 mm
   +4511 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -11 rota     -9 hata   -2  rota  2584 mm
   +4521 ms K        D/C/E/F   0   0   0   0  komut  800/ 800  yon    -11 rota     -9 hata   -2  rota  2584 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.62 | SOL |  +22 |  128 | 10 L90C (-46) | kose | 19/96/96/98
  1.95 | SAG | -100 |  321 | 10 L90C (+72) | TERS | 98/97/98/32
  2.60 | SAG |  -21 |  126 | - | kopukken | 99/99/98/20
  3.19 | SOL | +103 |  334 | - | kopukken | 19/93/97/99
  4.10 | SAG |   -0 |   15 | 7 L90C (+152) | ters_kipirti | 73/78/56/32
  4.31 | SAG |   +0 |    4 | 7 L90C (+152) | ters_kipirti | 43/45/48/30

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 6 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.62 | Sol | 19 | 96 | Yay | S viraj sonu |
| 2 | 1.95 | Sağ | 32 | 98 | Yay | S viraj sonu |
| 3 | 2.60 | Sağ | 20 | 98 | Yay | Konum belirsiz |
| 4 | 3.19 | Sol | 19 | 93 | Yay | Konum belirsiz |
| 5 | 4.10 | Sağ | 32 | 56 | Yay | kesikli bölümün alt köşesi |
| 6 | 4.31 | Sağ | 30 | 48 | Keskin | kesikli bölümün alt köşesi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.62 | 0.62 | Sol | 19 | altı | S viraj sonu | 0.62 sn dönüş başladı (okuma 19), 22° / 128 ms |
| 0.65 | 0.65 | Sol | 31 | altı | S viraj sonu | Yeni dönüş yok |
| 0.69 | 0.69 | Sol | 44 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 0.82 | 0.82 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.95 | 1.95 | Sağ | 32 | altı | S viraj sonu | 1.95 sn dönüş başladı (okuma 32), 100° / 321 ms |
| 1.98 | 1.98 | Sağ | 23 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.02 | 2.02 | Sol | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.04 | 2.04 | Sol | 54 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.25 | 2.25 | Sağ | 46 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 2.29 | 2.30 | Sağ | 17 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.40 | 2.40 | Sağ | 72 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 2.51 | 2.52 | Sağ | 73 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 2.60 | 2.60 | Sağ | 20 | altı | Konum belirsiz | 2.60 sn dönüş başladı (okuma 20), 21° / 126 ms |
| 2.63 | 2.63 | Sağ | 30 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.69 | 2.69 | Sağ | 9 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.91 | 2.94 | Sol | 62 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.19 | 3.19 | Sol | 19 | altı | Konum belirsiz | 3.19 sn dönüş başladı (okuma 19), 103° / 334 ms |
| 3.21 | 3.21 | Sol | 9 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 3.28 | 3.28 | Sağ | 34 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 3.54 | 3.54 | Sağ | 67 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.10 | 4.19 | Sağ | 9 | altı | kesikli bölümün alt köşesi | 4.10 sn dönüş başladı (okuma 32), 0° / 15 ms |
| 4.10 | 4.17 | Sol | 40 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.28 | 4.36 | Sol | 9 | altı | S viraj 1 ile kesikli bölüm arası | Kavşak |
| 4.28 | 4.41 | Sağ | 8 | altı | kesikli bölümün alt köşesi | 4.31 sn dönüş başladı (okuma 30), 0° / 4 ms |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 0.7, 9 R90C 3.2, 8 R90C 3.2, 7 L90C 3.3

Gorseller:
- docs/analiz/pyb3_v1_kosu2/2026-11-26-pyb3-v1-kosu2_kart.png
- docs/analiz/pyb3_v1_kosu2/2026-11-26-pyb3-v1-kosu2_donusler.png
- docs/analiz/pyb3_v1_kosu2/2026-11-26-pyb3-v1-kosu2_genel.png
- docs/analiz/pyb3_v1_kosu2/2026-11-26-pyb3-v1-kosu2_yon.png
- docs/analiz/pyb3_v1_kosu2/2026-11-26-pyb3-v1-kosu2_olay1.png
