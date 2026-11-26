# Kosu analizi: 2026-11-26-pyb3-v42-kosu1

Kaynak: YOGUN bellek kaydi (773 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 8.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 1870 / 14096 mm ilerledi).
Son durum: DUR. Donus 11 (kose 7, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 3, TERS 1), donuslerde toplam 2.4 sn. Ani teker komut degisimi 66 (7.6/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (5.26 - 7.84 sn)
Yer: rota 1888 mm: onceki eleman 9 R90C (152 mm geride), sonraki 7 L90C (544 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotanin 952 mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi
- kopus aninda robotun yonu rotadan +116 derece farkli
- geri girdigi yer: rota 1008 mm, eleman 11 L90C'den 1120 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota -792 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SOL dondu (+128 derece, 580 ms); burada beklenen eleman 8 R90C (-88 derece)
- donusu tetikleyen okuma D/C/E/F = 99/96/95/97
- olaydan once cizgi: -130 ms robotun SOLUNDA 12 mm, -120 ms robotun SOLUNDA 12 mm, -97 ms robotun SOLUNDA 35 mm, -85 ms robotun SOLUNDA 35 mm, -73 ms robotun SOLUNDA 34 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -109 ms T        D/C/E/F  99  98  97  99  komut -350/ 850  yon    -36 rota    -26 hata  -10  rota  1878 mm
     -97 ms T        D/C/E/F  23  97  97  99  komut    0/1000  yon    -40 rota    -27 hata  -13  rota  1881 mm
     -85 ms T        D/C/E/F   9  97  97  99  komut    0/1000  yon    -44 rota    -30 hata  -14  rota  1883 mm
     -73 ms T        D/C/E/F  66  97  97  99  komut  111/ 828  yon    -48 rota    -31 hata  -17  rota  1887 mm
     -65 ms SOL_BAS  D/C/E/F  99  97  97  99  komut  111/ 580  yon    -49 rota    -31 hata  -18  rota  1888 mm
     -54 ms SOL      D/C/E/F  99  97  98  99  komut -428/ 580  yon    -51 rota    -31 hata  -19  rota  1888 mm
     -42 ms SOL      D/C/E/F  99  98 100 100  komut -600/ 580  yon    -51 rota    -32 hata  -19  rota  1888 mm
     -32 ms SOL      D/C/E/F  98  97  99 100  komut -240/ 580  yon    -51 rota    -32 hata  -19  rota  1888 mm
     -21 ms SOL      D/C/E/F  98  97  99 100  komut    0/ 580  yon    -51 rota    -32 hata  -18  rota  1888 mm
     -10 ms SOL      D/C/E/F  89  97  99 100  komut    0/ 580  yon    -50 rota    -32 hata  -17  rota  1888 mm
      +0 ms SOL      D/C/E/F   6  97  99 100  komut    0/ 580  yon    -48 rota    -31 hata  -17  rota  1888 mm
     +10 ms SOL      D/C/E/F   0  97  99 100  komut    0/ 580  yon    -46 rota    -32 hata  -14  rota  1888 mm
     +20 ms SOL      D/C/E/F   0  97  99 100  komut    0/ 580  yon    -44 rota    -32 hata  -13  rota  1888 mm
     +30 ms SOL      D/C/E/F   0  96  99  99  komut    0/ 580  yon    -42 rota    -31 hata  -12  rota  1888 mm
     +42 ms SOL      D/C/E/F  27  96  98  99  komut    0/ 580  yon    -40 rota    -31 hata   -9  rota  1888 mm
     +52 ms SOL      D/C/E/F  73  96  97  99  komut    0/ 580  yon    -38 rota    -31 hata   -7  rota  1888 mm
     +63 ms SOL      D/C/E/F  99  73  97  99  komut    0/ 580  yon    -36 rota    -33 hata   -3  rota  1888 mm
     +74 ms SOL      D/C/E/F  98   0  97  99  komut    0/ 580  yon    -33 rota    -32 hata   -1  rota  1888 mm
     +84 ms SOL      D/C/E/F  98   0  97  99  komut    0/ 580  yon    -31 rota    -31 hata   -0  rota  1888 mm
     +97 ms SOL_BIT  D/C/E/F  98  14  98  99  komut  720/-140  yon    -28 rota    -31 hata   +3  rota  1888 mm
    +109 ms T        D/C/E/F  98  74  25  99  komut  850/-350  yon    -25 rota    -29 hata   +4  rota  1888 mm
    +119 ms T        D/C/E/F  98  99   0  99  komut  850/-350  yon    -23 rota    -28 hata   +5  rota  1888 mm
    +131 ms T        D/C/E/F  98  99   0 100  komut 1000/   0  yon    -21 rota    -30 hata   +9  rota  1888 mm
    +142 ms T        D/C/E/F  98  99   4  43  komut 1000/   0  yon    -19 rota    -30 hata  +11  rota  1888 mm
    +155 ms T        D/C/E/F  98  99  51   0  komut 1000/   0  yon    -17 rota    -30 hata  +13  rota  1888 mm
    +169 ms T        D/C/E/F  99  99  99   0  komut 1000/   0  yon    -16 rota    -31 hata  +15  rota  1888 mm
    +181 ms T        D/C/E/F  99  99  99   0  komut 1000/   0  yon    -16 rota    -31 hata  +14  rota  1888 mm
    +194 ms T        D/C/E/F  99  99  99   3  komut  981/   0  yon    -17 rota    -31 hata  +14  rota  1889 mm
    +206 ms T        D/C/E/F  99  99  98   4  komut  867/  12  yon    -18 rota    -33 hata  +15  rota  1891 mm
    +218 ms T        D/C/E/F  99  99  99   0  komut  815/  65  yon    -20 rota    -36 hata  +15  rota  1896 mm
    +230 ms T        D/C/E/F  99  99  99   0  komut  815/  65  yon    -23 rota    -37 hata  +15  rota  1899 mm
    +242 ms T        D/C/E/F  99  98  98   0  komut  815/  65  yon    -26 rota    -40 hata  +14  rota  1902 mm
    +255 ms T        D/C/E/F  99  97  86   0  komut  815/  65  yon    -29 rota    -41 hata  +12  rota  1907 mm
    +267 ms T        D/C/E/F  99  96  49   0  komut  743/ 136  yon    -32 rota    -43 hata  +11  rota  1910 mm
    +271 ms SAG_BAS  D/C/E/F  99  96  16   0  komut  580/ -43  yon    -33 rota    -45 hata  +11  rota  1910 mm
    +283 ms SAG      D/C/E/F  99  96   0  29  komut  580/-600  yon    -37 rota    -43 hata   +5  rota  1915 mm
    +293 ms SAG      D/C/E/F  99  96   0  99  komut  580/-600  yon    -40 rota    -42 hata   +2  rota  1917 mm
    +304 ms SAG      D/C/E/F  98  96   0  99  komut  580/-240  yon    -44 rota    -44 hata   +0  rota  1918 mm
    +314 ms SAG      D/C/E/F  98  96   0  99  komut  580/   0  yon    -47 rota    -48 hata   +0  rota  1918 mm
    +324 ms SAG      D/C/E/F  98  86   1  98  komut  580/   0  yon    -50 rota    -49 hata   -1  rota  1919 mm
    +331 ms SAG      D/C/E/F  98  37  42  98  komut  580/   0  yon    -53 rota    -50 hata   -3  rota  1920 mm
    +343 ms SAG_BIT  D/C/E/F  98   0  97  98  komut -140/ 720  yon    -57 rota    -52 hata   -5  rota  1926 mm
    +353 ms T        D/C/E/F  98   0  96  98  komut -350/ 850  yon    -60 rota    -55 hata   -5  rota  1928 mm
    +365 ms T        D/C/E/F  98   0  96  98  komut -350/ 850  yon    -64 rota    -58 hata   -6  rota  1930 mm
    +376 ms T        D/C/E/F  98  42  96  98  komut -170/ 764  yon    -67 rota    -59 hata   -8  rota  1937 mm
    +387 ms T        D/C/E/F  35  99  96  97  komut    0/1000  yon    -71 rota    -61 hata  -10  rota  1941 mm
    +400 ms T        D/C/E/F   3  98  96  96  komut    0/1000  yon    -74 rota    -63 hata  -11  rota  1943 mm
    +412 ms T        D/C/E/F   0  98  96  96  komut    0/1000  yon    -76 rota    -65 hata  -11  rota  1947 mm
    +424 ms T        D/C/E/F   0  98  97  96  komut    0/1000  yon    -77 rota    -67 hata  -10  rota  1950 mm
    +436 ms T        D/C/E/F   0  98  97  97  komut    0/1000  yon    -78 rota    -68 hata  -10  rota  1952 mm
    +448 ms T        D/C/E/F   0  98  96  96  komut    0/1000  yon    -77 rota    -68 hata   -9  rota  1952 mm
    +459 ms T        D/C/E/F   0  97  95  96  komut    0/ 919  yon    -76 rota    -68 hata   -8  rota  1952 mm
    +469 ms T        D/C/E/F   0  97  95  96  komut   56/ 823  yon    -75 rota    -68 hata   -7  rota  1952 mm
    +489 ms T        D/C/E/F  79  96  93  96  komut  236/ 643  yon    -71 rota    -68 hata   -3  rota  1952 mm
    +499 ms T        D/C/E/F  99  65  93  96  komut  596/ 283  yon    -69 rota    -68 hata   -2  rota  1952 mm
    +509 ms T        D/C/E/F  99  10  93  96  komut  385/ 643  yon    -67 rota    -68 hata   +1  rota  1952 mm
    +521 ms T        D/C/E/F  99   0  94  96  komut  435/ 655  yon    -64 rota    -67 hata   +3  rota  1952 mm
    +533 ms T        D/C/E/F  99  30  95  96  komut  458/ 640  yon    -62 rota    -68 hata   +6  rota  1952 mm
    +542 ms SOL_BAS  D/C/E/F  99  96  95  97  komut  278/ 580  yon    -60 rota    -67 hata   +8  rota  1952 mm
    +552 ms SOL      D/C/E/F 100  99   0  97  komut -261/ 580  yon    -58 rota    -68 hata  +10  rota  1952 mm
    +563 ms SOL      D/C/E/F  99  99   0  97  komut -600/ 580  yon    -55 rota    -68 hata  +13  rota  1952 mm
    +574 ms SOL      D/C/E/F  99  99   0  98  komut -420/ 580  yon    -53 rota    -68 hata  +15  rota  1952 mm
    +584 ms SOL      D/C/E/F  99  99  43  45  komut    0/ 580  yon    -52 rota    -67 hata  +16  rota  1952 mm
    +595 ms SOL      D/C/E/F 100  99  99   0  komut    0/ 580  yon    -50 rota    -68 hata  +18  rota  1952 mm
    +605 ms SOL      D/C/E/F 100  99  99   0  komut    0/ 580  yon    -48 rota    -67 hata  +19  rota  1952 mm
    +615 ms SOL      D/C/E/F 100  99  98   0  komut    0/ 580  yon    -46 rota    -69 hata  +23  rota  1954 mm
    +625 ms SOL      D/C/E/F 100  99  97  58  komut    0/ 580  yon    -44 rota    -70 hata  +26  rota  1956 mm
    +635 ms SOL      D/C/E/F 100  99  97  97  komut    0/ 580  yon    -42 rota    -71 hata  +28  rota  1958 mm
    +646 ms SOL      D/C/E/F 100  98  97  96  komut    0/ 580  yon    -40 rota    -71 hata  +30  rota  1940 mm
    +656 ms SOL      D/C/E/F  99  97  97  96  komut    0/ 580  yon    -38 rota    -65 hata  +27  rota  1858 mm
    +668 ms SOL      D/C/E/F  99  96  96  96  komut    0/ 580  yon    -36 rota    -61 hata  +25  rota  1818 mm
    +678 ms SOL      D/C/E/F  99  95  96  96  komut    0/ 580  yon    -34  (ROTADAN KOPUK)
    +690 ms SOL      D/C/E/F  98  94  95  96  komut    0/ 580  yon    -31  (ROTADAN KOPUK)
    +700 ms SOL      D/C/E/F  98  94  95  96  komut    0/ 580  yon    -29  (ROTADAN KOPUK)
    +710 ms SOL      D/C/E/F  98  93  95  97  komut    0/ 580  yon    -27  (ROTADAN KOPUK)
    +721 ms SOL      D/C/E/F  97  93  95  96  komut    0/ 580  yon    -25  (ROTADAN KOPUK)
    +733 ms SOL      D/C/E/F  97  93  95  97  komut    0/ 580  yon    -22  (ROTADAN KOPUK)
    +743 ms SOL      D/C/E/F  96  93  95  97  komut    0/ 580  yon    -20  (ROTADAN KOPUK)
    +753 ms SOL      D/C/E/F  96  94  95  97  komut    0/ 580  yon    -17  (ROTADAN KOPUK)
    +766 ms SOL      D/C/E/F  96  94  96  97  komut    0/ 580  yon    -14  (ROTADAN KOPUK)
    +779 ms SOL      D/C/E/F  96  95  97  97  komut    0/ 580  yon    -11  (ROTADAN KOPUK)
    +789 ms SOL      D/C/E/F  96  96  98  97  komut    0/ 580  yon     -9  (ROTADAN KOPUK)
    +800 ms SOL      D/C/E/F  96  96  98  97  komut    0/ 580  yon     -6  (ROTADAN KOPUK)
    +811 ms SOL      D/C/E/F  96  96  98  97  komut    0/ 580  yon     -3  (ROTADAN KOPUK)
    +822 ms SOL      D/C/E/F  96  97  99  98  komut    0/ 580  yon     -1  (ROTADAN KOPUK)
    +832 ms SOL      D/C/E/F  96  97  99  98  komut    0/ 580  yon     +2 rota    +12 hata  -10  rota   985 mm
    +844 ms SOL      D/C/E/F  96  98  99  98  komut    0/ 580  yon     +4 rota    +13 hata   -8  rota   988 mm
    +854 ms SOL      D/C/E/F  97  98  99  98  komut    0/ 580  yon     +7 rota    +14 hata   -7  rota   990 mm
    +866 ms SOL      D/C/E/F  97  98  99  98  komut    0/ 580  yon    +10 rota    +15 hata   -6  rota   992 mm
    +876 ms SOL      D/C/E/F  97  97  99  98  komut    0/ 580  yon    +13 rota    +17 hata   -5  rota   994 mm
    +886 ms SOL      D/C/E/F  98  97  98  98  komut    0/ 580  yon    +15 rota    +18 hata   -3  rota   997 mm
    +898 ms SOL      D/C/E/F  98  97  98  98  komut    0/ 580  yon    +18 rota    +20 hata   -2  rota  1000 mm
    +909 ms SOL      D/C/E/F  99  97  97  98  komut    0/ 580  yon    +21 rota    +22 hata   -1  rota  1002 mm
    +919 ms SOL      D/C/E/F  99  96  97  99  komut    0/ 580  yon    +23 rota    +23 hata   +1  rota  1004 mm
    +931 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 580  yon    +27 rota    +25 hata   +2  rota  1006 mm
    +942 ms SOL      D/C/E/F  99  96  97  99  komut    0/ 580  yon    +29 rota    +26 hata   +3  rota  1012 mm
    +952 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 580  yon    +32 rota    +29 hata   +3  rota  1014 mm
    +963 ms SOL      D/C/E/F  99  97  97  99  komut    0/ 580  yon    +34 rota    +31 hata   +3  rota  1018 mm
    +973 ms SOL      D/C/E/F  99  98  97  99  komut    0/ 580  yon    +37 rota    +34 hata   +3  rota  1024 mm
    +983 ms SOL      D/C/E/F  99  98  97  99  komut    0/ 580  yon    +39 rota    +37 hata   +2  rota  1030 mm
    +993 ms SOL      D/C/E/F  99  99  98  99  komut    0/ 580  yon    +42 rota    +40 hata   +2  rota  1034 mm
   +1004 ms SOL      D/C/E/F  99  99  98  99  komut    0/ 580  yon    +44 rota    +43 hata   +1  rota  1040 mm
   +1015 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 580  yon    +46 rota    +45 hata   +2  rota  1042 mm
   +1025 ms SOL      D/C/E/F 100  98  99  99  komut    0/ 580  yon    +49 rota    +46 hata   +3  rota  1045 mm
   +1035 ms SOL      D/C/E/F 100  98  99  99  komut    0/ 580  yon    +51 rota    +47 hata   +3  rota  1047 mm
   +1046 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 580  yon    +53 rota    +50 hata   +3  rota  1050 mm
   +1056 ms SOL      D/C/E/F  99  97  99  99  komut    0/ 580  yon    +55 rota    +53 hata   +2  rota  1056 mm
   +1068 ms SOL      D/C/E/F  99  97  99 100  komut    0/ 580  yon    +57 rota    +57 hata   +0  rota  1064 mm
   +1078 ms SOL      D/C/E/F  98  96  99 100  komut    0/ 580  yon    +60 rota    +59 hata   +1  rota  1066 mm
   +1088 ms SOL      D/C/E/F  98  95  99 100  komut    0/ 580  yon    +61 rota    +60 hata   +1  rota  1069 mm
   +1098 ms SOL      D/C/E/F  98  94  99  99  komut    0/ 580  yon    +63 rota    +62 hata   +2  rota  1071 mm
   +1109 ms SOL      D/C/E/F  97  94  98  99  komut    0/ 580  yon    +65 rota    +63 hata   +3  rota  1074 mm
   +1122 ms SOL_BIT  D/C/E/F  97  93  97  99  komut  720/ 130  yon    +68 rota    +64 hata   +4  rota  1077 mm
   +1132 ms T        D/C/E/F  97  93  97  99  komut  860/ 160  yon    +70 rota    +66 hata   +4  rota  1079 mm
   +1142 ms T        D/C/E/F  97  94  97  99  komut  890/ 190  yon    +72 rota    +68 hata   +5  rota  1081 mm
   +1153 ms T        D/C/E/F  96  93  97  99  komut  920/ 220  yon    +75 rota    +70 hata   +4  rota  1086 mm
   +1164 ms T        D/C/E/F  96  94  97  99  komut  914/ 285  yon    +76 rota    +73 hata   +3  rota  1091 mm
   +1176 ms T        D/C/E/F  96  93  97  99  komut  880/ 359  yon    +78 rota    +75 hata   +3  rota  1094 mm
   +1186 ms T        D/C/E/F  95  94  97  99  komut  820/ 419  yon    +79 rota    +76 hata   +3  rota  1096 mm
   +1198 ms T        D/C/E/F  95  95  98  99  komut  707/ 532  yon    +80 rota    +76 hata   +4  rota  1096 mm
   +1209 ms T        D/C/E/F  96  97  98  99  komut  654/ 585  yon    +80 rota    +76 hata   +4  rota  1096 mm
   +1219 ms T        D/C/E/F  96  97  99  99  komut  595/ 644  yon    +80 rota    +76 hata   +4  rota  1096 mm
   +1230 ms T        D/C/E/F  96  97  99  99  komut  578/ 661  yon    +80 rota    +76 hata   +4  rota  1096 mm
   +1240 ms T        D/C/E/F  96  98  99  99  komut  541/ 698  yon    +80 rota    +76 hata   +4  rota  1096 mm
   +1250 ms T        D/C/E/F  97  98  99  99  komut  503/ 736  yon    +79 rota    +76 hata   +3  rota  1096 mm
   +1262 ms T        D/C/E/F  97  99  99  99  komut  504/ 735  yon    +79 rota    +76 hata   +3  rota  1096 mm
   +1273 ms T        D/C/E/F  98  99  99  99  komut  491/ 748  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1283 ms T        D/C/E/F  98  98  99  99  komut  507/ 732  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1295 ms T        D/C/E/F  99  97  98  99  komut  553/ 686  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1305 ms T        D/C/E/F  99  97  98  99  komut  594/ 645  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1315 ms T        D/C/E/F  99  96  97  99  komut  637/ 602  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1343 ms T        D/C/E/F  99  96  96  99  komut  667/ 572  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1354 ms T        D/C/E/F  99  96  95  99  komut  675/ 564  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1366 ms T        D/C/E/F  99  96  95  99  komut  665/ 574  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1377 ms T        D/C/E/F  99  97  95  99  komut  654/ 585  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1390 ms T        D/C/E/F  99  97  94  99  komut  615/ 624  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1401 ms T        D/C/E/F  99  97  95  99  komut  572/ 667  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1411 ms T        D/C/E/F  99  97  95  99  komut  585/ 654  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1422 ms T        D/C/E/F  99  97  96  99  komut  556/ 683  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1434 ms T        D/C/E/F  99  97  97  99  komut  565/ 674  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1447 ms T        D/C/E/F  98  97  97  99  komut  573/ 666  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1457 ms T        D/C/E/F  98  96  97  98  komut  618/ 621  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1469 ms T        D/C/E/F  97  96  97  98  komut  623/ 616  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1479 ms T        D/C/E/F  97  95  97  98  komut  639/ 600  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1490 ms T        D/C/E/F  97  95  97  98  komut  651/ 588  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1500 ms T        D/C/E/F  96  94  96  98  komut  655/ 584  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1510 ms T        D/C/E/F  96  94  96  98  komut  676/ 563  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1522 ms T        D/C/E/F  96  93  95  98  komut  648/ 591  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1532 ms T        D/C/E/F  96  92  95  98  komut  632/ 607  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1543 ms T        D/C/E/F  96  92  94  98  komut  626/ 613  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1554 ms T        D/C/E/F  96  93  94  98  komut  603/ 636  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1565 ms T        D/C/E/F  96  93  93  98  komut  590/ 649  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1576 ms T        D/C/E/F  96  94  93  97  komut  579/ 660  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1588 ms T        D/C/E/F  96  95  93  97  komut  582/ 657  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1598 ms T        D/C/E/F  96  96  94  97  komut  596/ 643  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1608 ms T        D/C/E/F  96  97  94  97  komut  595/ 644  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1620 ms T        D/C/E/F  97  98  94  97  komut  616/ 623  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1630 ms T        D/C/E/F  97  99  95  97  komut  626/ 613  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1641 ms T        D/C/E/F  98  99  96  97  komut  645/ 594  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1652 ms T        D/C/E/F  98  99  96  96  komut  653/ 586  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1664 ms T        D/C/E/F  99  99  96  96  komut  639/ 600  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1676 ms T        D/C/E/F  99  99  96  96  komut  652/ 587  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1687 ms T        D/C/E/F  99  99  96  96  komut  645/ 594  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1697 ms T        D/C/E/F  99  99  96  96  komut  638/ 601  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1709 ms T        D/C/E/F  99  98  96  96  komut  625/ 614  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1720 ms T        D/C/E/F  99  98  96  96  komut  613/ 626  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1730 ms T        D/C/E/F  99  97  95  96  komut  607/ 632  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1742 ms T        D/C/E/F  99  97  95  96  komut  594/ 645  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1752 ms T        D/C/E/F  99  96  94  96  komut  587/ 652  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1765 ms T        D/C/E/F  99  96  93  96  komut  574/ 665  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1776 ms T        D/C/E/F  99  96  93  96  komut  593/ 646  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1786 ms T        D/C/E/F  99  95  93  96  komut  614/ 625  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1797 ms T        D/C/E/F  99  95  93  96  komut  641/ 598  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1807 ms T        D/C/E/F  99  95  93  96  komut  637/ 602  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1817 ms T        D/C/E/F  98  95  93  96  komut  638/ 601  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1828 ms T        D/C/E/F  98  96  94  96  komut  654/ 585  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1838 ms T        D/C/E/F  98  96  95  96  komut  640/ 599  yon    +78 rota    +76 hata   +1  rota  1096 mm
   +1851 ms T        D/C/E/F  97  96  96  96  komut  632/ 607  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1861 ms T        D/C/E/F  97  95  96  96  komut  641/ 598  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1872 ms T        D/C/E/F  97  95  97  96  komut  619/ 620  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1882 ms T        D/C/E/F  96  95  97  96  komut  603/ 636  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +1893 ms T        D/C/E/F  96  95  97  96  komut  599/ 640  yon    +78 rota    +76 hata   +1  rota  1096 mm
   +1903 ms T        D/C/E/F  96  96  97  96  komut  578/ 661  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1913 ms T        D/C/E/F  96  95  97  96  komut  587/ 652  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1923 ms T        D/C/E/F  96  95  97  97  komut  598/ 641  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1933 ms T        D/C/E/F  96  94  97  97  komut  598/ 641  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1943 ms T        D/C/E/F  96  94  96  97  komut  614/ 625  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1955 ms T        D/C/E/F  96  94  96  97  komut  634/ 605  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1968 ms T        D/C/E/F  96  94  96  97  komut  649/ 590  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1980 ms T        D/C/E/F  96  95  95  97  komut  649/ 590  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +1992 ms T        D/C/E/F  97  95  95  97  komut  654/ 585  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2004 ms T        D/C/E/F  97  96  95  97  komut  628/ 611  yon    +78 rota    +76 hata   +1  rota  1096 mm
   +2014 ms T        D/C/E/F  97  97  95  97  komut  625/ 614  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +2026 ms T        D/C/E/F  98  98  95  97  komut  606/ 633  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +2036 ms T        D/C/E/F  99  98  97  97  komut  603/ 636  yon    +78 rota    +76 hata   +1  rota  1096 mm
   +2047 ms T        D/C/E/F  99  99  97  97  komut  598/ 641  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2057 ms T        D/C/E/F  99  99  98  97  komut  588/ 651  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2067 ms T        D/C/E/F 100  99  98  97  komut  594/ 645  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2079 ms T        D/C/E/F 100  99  99  98  komut  595/ 644  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2089 ms T        D/C/E/F 100  99  99  98  komut  617/ 622  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2099 ms T        D/C/E/F 100  99  99  98  komut  614/ 625  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2110 ms T        D/C/E/F 100  99  99  98  komut  618/ 621  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2120 ms T        D/C/E/F 100  99  99  98  komut  620/ 619  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2130 ms T        D/C/E/F 100  99  99  98  komut  629/ 610  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2140 ms T        D/C/E/F 100  98  99  98  komut  638/ 601  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2151 ms T        D/C/E/F 100  97  98  98  komut  636/ 603  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2174 ms T        D/C/E/F 100  96  98  98  komut  647/ 592  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2187 ms T        D/C/E/F  99  95  97  99  komut  635/ 604  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2198 ms T        D/C/E/F  99  94  97  99  komut  613/ 626  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2210 ms T        D/C/E/F  98  94  97  99  komut  615/ 624  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2220 ms T        D/C/E/F  98  94  97  99  komut  597/ 642  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2230 ms T        D/C/E/F  97  94  97  99  komut  604/ 635  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2242 ms T        D/C/E/F  97  94  97  99  komut  582/ 657  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2253 ms T        D/C/E/F  96  95  98  99  komut  598/ 641  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2264 ms T        D/C/E/F  96  96  98  99  komut  610/ 629  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2275 ms T        D/C/E/F  96  96  99  99  komut  633/ 606  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2285 ms T        D/C/E/F  96  96  99  99  komut  642/ 597  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2295 ms T        D/C/E/F  96  96  99 100  komut  650/ 589  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2305 ms T        D/C/E/F  96  96  99 100  komut  653/ 586  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2316 ms T        D/C/E/F  96  96  99 100  komut  658/ 581  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2326 ms T        D/C/E/F  96  97  99 100  komut  663/ 576  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2336 ms T        D/C/E/F  96  96  99 100  komut  644/ 595  yon    +78 rota    +76 hata   +1  rota  1096 mm
   +2348 ms T        D/C/E/F  96  96  99  98  komut  629/ 610  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +2359 ms T        D/C/E/F  96  96  98   0  komut 1000/  70  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +2371 ms T        D/C/E/F  97  96  69   6  komut 1000/   0  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +2384 ms T        D/C/E/F  98  97   2  72  komut  706/ 293  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2395 ms T        D/C/E/F  98  80  39  99  komut  490/ 637  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2408 ms T        D/C/E/F  99   2  99 100  komut  263/ 864  yon    +76 rota    +76 hata   +0  rota  1096 mm
   +2421 ms T        D/C/E/F  64  75  98 100  komut    0/1000  yon    +75 rota    +76 hata   -1  rota  1096 mm
   +2432 ms T        D/C/E/F   4  98  98  99  komut    0/1000  yon    +74 rota    +76 hata   -2  rota  1096 mm
   +2441 ms SOL_BAS  D/C/E/F  94  98  97  99  komut -180/ 820  yon    +74 rota    +76 hata   -3  rota  1096 mm
   +2452 ms SOL      D/C/E/F 100  98  97  99  komut -600/ 580  yon    +72 rota    +76 hata   -4  rota  1096 mm
   +2463 ms SOL      D/C/E/F 100  99  98  99  komut -600/ 580  yon    +72 rota    +76 hata   -4  rota  1096 mm
   +2473 ms SOL      D/C/E/F 100  99  98  99  komut -420/ 580  yon    +71 rota    +76 hata   -5  rota  1096 mm
   +2484 ms SOL      D/C/E/F 100 100  99  99  komut    0/ 580  yon    +71 rota    +76 hata   -5  rota  1096 mm
   +2494 ms SOL      D/C/E/F 100 100  99  99  komut    0/ 580  yon    +71 rota    +76 hata   -4  rota  1096 mm
   +2504 ms SOL      D/C/E/F 100 100  99  99  komut    0/ 580  yon    +72 rota    +76 hata   -4  rota  1096 mm
   +2515 ms SOL      D/C/E/F 100 100  99  99  komut    0/ 580  yon    +73 rota    +76 hata   -3  rota  1096 mm
   +2525 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 580  yon    +74 rota    +76 hata   -2  rota  1096 mm
   +2536 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 580  yon    +75 rota    +76 hata   -2  rota  1096 mm
   +2546 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +75 rota    +76 hata   -1  rota  1096 mm
   +2556 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +76 rota    +76 hata   -1  rota  1096 mm
   +2568 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +76 rota    +76 hata   -0  rota  1096 mm
   +2578 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +76 rota    +76 hata   +0  rota  1096 mm
   +2588 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2599 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +77 rota    +76 hata   +1  rota  1096 mm
   +2609 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +78 rota    +76 hata   +2  rota  1096 mm
   +2619 ms SOL      D/C/E/F 100  98  99 100  komut    0/ 580  yon    +78 rota    +77 hata   +1  rota  1097 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  465 | 22.0 /  6.6 | 10.1 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.68 | SOL |  +50 |  153 | 10 L90C (-1) | kose | 87/99/98/99
  2.18 | SOL |  +25 |   75 | 10 L90C (+123) | kose | 100/96/95/96
  2.30 | SAG |  -21 |  218 | 10 L90C (+152) | ters_kipirti | 97/98/99/99
  3.84 | SAG |  -44 |  126 | 9 R90C (+19) | kose | 96/94/97/100
  4.30 | SAG |  -24 |   71 | 9 R90C (+129) | kose | 99/97/96/100
  4.42 | SOL |  +21 |  176 | 8 R90C (-108) | ters_kipirti | 99/98/97/97
  5.06 | SAG |  -27 |   72 | 8 R90C (+26) | kose | 99/99/100/82
  5.20 | SOL |  +21 |  162 | 8 R90C (+60) | ters_kipirti | 99/97/97/99
  5.53 | SAG |  -24 |   72 | 8 R90C (+82) | kose | 99/96/16/0
  5.80 | SOL | +128 |  580 | 8 R90C (+124) | TERS | 99/96/95/97
  7.70 | SOL |  +14 |  734 | 10 L90C (+136) | kose | 94/98/97/99

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 11 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.68 | Sol | 87 | 99 | Yay | S viraj sonu |
| 2 | 2.18 | Sol | 100 | 96 | Yay | S viraj sonu |
| 3 | 2.30 | Sağ | 99 | 99 | Yay | S viraj sonu |
| 4 | 3.84 | Sağ | 100 | 97 | Yay | S viraj 2 |
| 5 | 4.30 | Sağ | 100 | 96 | Yay | S viraj 2 |
| 6 | 4.42 | Sol | 99 | 98 | Yay | S viraj 1 |
| 7 | 5.06 | Sağ | 82 | 100 | Yay | S viraj 1 |
| 8 | 5.20 | Sol | 99 | 97 | Yay | S viraj 1 |
| 9 | 5.53 | Sağ | 0 | 16 | Keskin | S viraj 1 |
| 10 | 5.80 | Sol | 99 | 96 | Yay | S viraj 1 |
| 11 | 7.70 | Sol | 94 | 98 | Yay | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.62 | 1.62 | Sağ | 52 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.62 | 1.62 | Sol | 55 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.65 | 1.65 | Sol | 29 | altı | S viraj sonu | Yeni dönüş yok |
| 1.68 | 1.68 | Sol | 23 | altı | S viraj sonu | Yeni dönüş yok |
| 1.78 | 1.78 | Sol | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.81 | 1.81 | Sol | 38 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.88 | 1.89 | Sol | 53 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.09 | 2.10 | Sol | 22 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.17 | 2.18 | Sol | 17 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.43 | 2.44 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.47 | 2.47 | Sağ | 29 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.70 | 2.70 | Sol | 71 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 3.37 | 3.40 | Sol | 48 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 3.79 | 3.79 | Sağ | 26 | altı | S viraj 2 | Yeni dönüş yok |
| 3.82 | 3.82 | Sağ | 30 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 3.92 | 3.92 | Sağ | 51 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.20 | 4.29 | Sağ | 8 | altı | S viraj 1 | Yeni dönüş yok |
| 4.52 | 4.52 | Sol | 52 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.56 | 4.56 | Sol | 51 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 4.96 | 4.98 | Sağ | 30 | altı | S viraj 1 | Yeni dönüş yok |
| 5.05 | 5.05 | Sağ | 24 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.16 | 5.19 | Sol | 9 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.30 | 5.31 | Sol | 27 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.40 | 5.40 | Sağ | 43 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.54 | 5.54 | Sağ | 29 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.65 | 5.65 | Sol | 35 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.84 | 5.84 | Sağ | 45 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 5.88 | 5.88 | Sağ | 58 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 7.64 | 7.64 | Sağ | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 7.68 | 7.68 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 7.92 | 7.92 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 7.95 | 7.96 | Sağ | 67 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 8.40 | 8.49 | Sağ | 9 | altı | S viraj sonu sonrası | Kavşak |
| 8.40 | 8.52 | Sol | 10 | altı | S viraj sonu sonrası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.7, 9 R90C 3.8, 8 R90C 5.0

Gorseller:
- docs/analiz/pyb3_v42_kosu1/2026-11-26-pyb3-v42-kosu1_kart.png
- docs/analiz/pyb3_v42_kosu1/2026-11-26-pyb3-v42-kosu1_donusler.png
- docs/analiz/pyb3_v42_kosu1/2026-11-26-pyb3-v42-kosu1_genel.png
- docs/analiz/pyb3_v42_kosu1/2026-11-26-pyb3-v42-kosu1_yon.png
- docs/analiz/pyb3_v42_kosu1/2026-11-26-pyb3-v42-kosu1_olay1.png
