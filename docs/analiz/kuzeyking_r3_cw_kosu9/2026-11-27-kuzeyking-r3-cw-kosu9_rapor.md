# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu9

Kaynak: YOGUN bellek kaydi (563 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 6.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 21.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2300 / 14096 mm ilerledi).
Son durum: DUR. Donus 7 (kose 3, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 1, TERS 1), donuslerde toplam 2.2 sn. Ani teker komut degisimi 28 (4.6/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (2.87 - 5.22 sn)
Yer: rota 1582 mm: onceki eleman 12 R90S (174 mm geride), sonraki 13 X (214 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan +72 derece farkli
- geri girdigi yer: rota 2384 mm, eleman 14 R90S'den 228 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 680 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+84 derece, 370 ms); burada beklenen eleman 14 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 18/50/89/91
- olaydan once cizgi: -125 ms robotun SAGINDA 1 mm, -103 ms robotun SAGINDA 11 mm, -36 ms robotun SOLUNDA 27 mm, -25 ms robotun SOLUNDA 38 mm, -12 ms robotun SOLUNDA 51 mm
- olaydan onceki 10 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -114 ms T        D/C/E/F 100  83  89  95  komut  969/ 990  yon   -190 rota   -181 hata  -10  rota  1498 mm
    -103 ms T        D/C/E/F  95  81  86  85  komut 1000/ 920  yon   -190 rota   -180 hata  -10  rota  1505 mm
     -92 ms T        D/C/E/F  94  83  85  88  komut  998/ 961  yon   -190 rota   -180 hata  -10  rota  1514 mm
     -82 ms T        D/C/E/F  97  85  85  87  komut  983/ 976  yon   -190 rota   -180 hata  -10  rota  1521 mm
     -69 ms T        D/C/E/F  98  85  85  88  komut  974/ 985  yon   -190 rota   -180 hata  -10  rota  1531 mm
     -59 ms T        D/C/E/F  92  86  85  88  komut  978/ 981  yon   -190 rota   -180 hata  -10  rota  1539 mm
     -47 ms T        D/C/E/F  89  87  85  87  komut  990/ 969  yon   -190 rota   -180 hata  -10  rota  1547 mm
     -36 ms T        D/C/E/F  77  86  86  88  komut  957/1000  yon   -190 rota   -180 hata   -9  rota  1555 mm
     -25 ms T        D/C/E/F  64  89  87  87  komut  928/1000  yon   -190 rota   -180 hata   -9  rota  1564 mm
     -12 ms T        D/C/E/F  34  89  86  91  komut  858/1000  yon   -190 rota   -180 hata   -9  rota  1571 mm
      +0 ms SOL_BAS  D/C/E/F  25  89  88  91  komut -1000/1000  yon   -190 rota   -180 hata   -9  rota  1582 mm
     +11 ms SOL      D/C/E/F  12  88  88  86  komut -1000/1000  yon   -190 rota   -180 hata   -9  rota  1589 mm
     +24 ms SOL      D/C/E/F   3  90  85  86  komut -1000/1000  yon   -190 rota   -180 hata   -9  rota  1597 mm
     +34 ms SOL      D/C/E/F   0  91  86  85  komut -1000/1000  yon   -189 rota   -180 hata   -9  rota  1605 mm
     +44 ms SOL      D/C/E/F   0  93  90  88  komut    0/1000  yon   -189 rota   -181 hata   -9  rota  1609 mm
     +54 ms SOL      D/C/E/F   0  96  93  89  komut    0/1000  yon   -188 rota   -180 hata   -8  rota  1611 mm
     +64 ms SOL      D/C/E/F   0  97  93  87  komut    0/1000  yon   -187 rota   -180 hata   -7  rota  1616 mm
     +74 ms SOL      D/C/E/F   0  96  91  92  komut    0/1000  yon   -186 rota   -181 hata   -6  rota  1620 mm
     +84 ms SOL      D/C/E/F   4  95  72  90  komut    0/1000  yon   -185 rota   -180 hata   -5  rota  1624 mm
     +94 ms SOL      D/C/E/F  20  97  65  85  komut    0/1000  yon   -184 rota   -181 hata   -3  rota  1628 mm
    +104 ms SOL      D/C/E/F  38  98  65  89  komut    0/1000  yon   -182 rota   -180 hata   -1  rota  1631 mm
    +114 ms SOL      D/C/E/F  73  99  77  84  komut    0/1000  yon   -180 rota   -180 hata   +0  rota  1635 mm
    +125 ms SOL      D/C/E/F  95  95  94  90  komut    0/1000  yon   -178 rota   -181 hata   +3  rota  1640 mm
    +135 ms SOL      D/C/E/F  93  95  96  66  komut    0/1000  yon   -176 rota   -180 hata   +5  rota  1644 mm
    +145 ms SOL      D/C/E/F  87  95  93  17  komut    0/1000  yon   -174 rota   -181 hata   +7  rota  1648 mm
    +156 ms SOL      D/C/E/F  78  88  84   0  komut    0/1000  yon   -171 rota   -181 hata  +10  rota  1653 mm
    +164 ms SOL      D/C/E/F  60  42  46  25  komut    0/1000  yon   -169 rota   -181 hata  +11  rota  1656 mm
    +174 ms SOL_BIT  D/C/E/F  53   7  15  64  komut 1000/   0  yon   -166 rota   -180 hata  +14  rota  1660 mm
    +185 ms T        D/C/E/F  51   0   1  86  komut 1000/   0  yon   -164 rota   -181 hata  +17  rota  1664 mm
    +197 ms T        D/C/E/F  44   2  14  83  komut 1000/   0  yon   -161 rota   -181 hata  +19  rota  1669 mm
    +207 ms T        D/C/E/F  46   3  35  84  komut 1000/   0  yon   -159 rota   -180 hata  +21  rota  1673 mm
    +217 ms T        D/C/E/F  37   1  31  83  komut  732/ 947  yon   -158 rota   -180 hata  +22  rota  1675 mm
    +229 ms SOL_BAS  D/C/E/F  22   1  21  88  komut -1000/1000  yon   -157 rota   -180 hata  +23  rota  1679 mm
    +239 ms SOL      D/C/E/F   7   9   7  89  komut    0/1000  yon   -157 rota   -181 hata  +23  rota  1684 mm
    +249 ms SOL      D/C/E/F   0  32   1  90  komut    0/1000  yon   -157 rota   -181 hata  +23  rota  1688 mm
    +263 ms SOL      D/C/E/F   2  54   0  90  komut    0/1000  yon   -157 rota   -181 hata  +23  rota  1691 mm
    +273 ms SOL      D/C/E/F  20  79   0  89  komut    0/1000  yon   -157 rota   -181 hata  +24  rota  1696 mm
    +283 ms SOL      D/C/E/F  66  87   0  85  komut    0/1000  yon   -157 rota   -181 hata  +24  rota  1700 mm
    +293 ms SOL      D/C/E/F  79  86   5  84  komut    0/1000  yon   -156 rota   -181 hata  +25  rota  1704 mm
    +303 ms SOL      D/C/E/F  91  86  25  89  komut    0/1000  yon   -154 rota   -180 hata  +26  rota  1707 mm
    +313 ms SOL      D/C/E/F  93  87  57  83  komut    0/1000  yon   -153 rota   -181 hata  +28  rota  1712 mm
    +324 ms SOL      D/C/E/F  90  86  85  92  komut    0/1000  yon   -151 rota   -180 hata  +29  rota  1714 mm
    +334 ms SOL      D/C/E/F  96  86  86  82  komut    0/1000  yon   -149 rota   -181 hata  +32  rota  1719 mm
    +344 ms SOL      D/C/E/F  86  81  87  58  komut    0/1000  yon   -147 rota   -177 hata  +30  rota  1747 mm
    +354 ms SOL      D/C/E/F  84  83  86  14  komut    0/1000  yon   -146 rota   -172 hata  +26  rota  1787 mm
    +365 ms SOL      D/C/E/F  74  84  85  17  komut    0/1000  yon   -143  (ROTADAN KOPUK)
    +376 ms SOL      D/C/E/F  53  82  86  66  komut    0/1000  yon   -141  (ROTADAN KOPUK)
    +386 ms SOL      D/C/E/F  40  84  84  86  komut    0/1000  yon   -139  (ROTADAN KOPUK)
    +396 ms SOL      D/C/E/F  20  83  87  89  komut    0/1000  yon   -137  (ROTADAN KOPUK)
    +406 ms SOL      D/C/E/F   6  85  86  87  komut    0/1000  yon   -134  (ROTADAN KOPUK)
    +417 ms SOL      D/C/E/F   3  83  84  90  komut    0/1000  yon   -132  (ROTADAN KOPUK)
    +428 ms SOL      D/C/E/F  28  81  85  87  komut    0/1000  yon   -129  (ROTADAN KOPUK)
    +438 ms SOL      D/C/E/F  64  82  85  89  komut    0/1000  yon   -126  (ROTADAN KOPUK)
    +448 ms SOL      D/C/E/F  93  75  86  87  komut    0/1000  yon   -123  (ROTADAN KOPUK)
    +453 ms SOL      D/C/E/F  93  53  86  89  komut    0/1000  yon   -122  (ROTADAN KOPUK)
    +463 ms SOL_BIT  D/C/E/F  95  26  86  85  komut 1000/   0  yon   -119  (ROTADAN KOPUK)
    +473 ms T        D/C/E/F  94   3  84  88  komut 1000/   0  yon   -116  (ROTADAN KOPUK)
    +485 ms T        D/C/E/F  96   0  84  86  komut 1000/   0  yon   -113 rota    -90 hata  -23  rota  2356 mm
    +495 ms T        D/C/E/F  95  10  85  88  komut 1000/   0  yon   -111 rota    -90 hata  -21  rota  2353 mm
    +505 ms T        D/C/E/F  97  35  86  88  komut 1000/   0  yon   -109 rota    -90 hata  -19  rota  2348 mm
    +515 ms T        D/C/E/F  97  52  88  91  komut  781/ 898  yon   -108 rota    -90 hata  -18  rota  2345 mm
    +528 ms T        D/C/E/F  96  60  87  87  komut  790/ 989  yon   -108 rota    -90 hata  -18  rota  2341 mm
    +539 ms T        D/C/E/F  93  60  89  94  komut  798/1000  yon   -108 rota    -90 hata  -18  rota  2334 mm
    +549 ms T        D/C/E/F  96  52  89  85  komut  775/1000  yon   -108 rota    -90 hata  -18  rota  2330 mm
    +571 ms T        D/C/E/F  96  42  88  85  komut  736/1000  yon   -108 rota    -90 hata  -18  rota  2328 mm
    +582 ms T        D/C/E/F  98   8  92  87  komut  581/1000  yon   -108 rota    -90 hata  -18  rota  2313 mm
    +593 ms T        D/C/E/F  95   2  88  82  komut  627/1000  yon   -108 rota    -90 hata  -18  rota  2305 mm
    +606 ms T        D/C/E/F  89   2  88  84  komut  676/1000  yon   -108 rota    -90 hata  -17  rota  2299 mm
    +617 ms T        D/C/E/F 100   2  95  94  komut  645/1000  yon   -107 rota    -90 hata  -17  rota  2293 mm
    +628 ms T        D/C/E/F  97   3  94  86  komut  677/1000  yon   -106 rota    -90 hata  -16  rota  2286 mm
    +639 ms T        D/C/E/F 100   4  97  89  komut  687/1000  yon   -106 rota    -90 hata  -15  rota  2279 mm
    +651 ms T        D/C/E/F 100   4  97  87  komut  688/1000  yon   -105 rota    -90 hata  -14  rota  2273 mm
    +663 ms T        D/C/E/F  99   4  95  88  komut  713/1000  yon   -104 rota    -91 hata  -13  rota  2266 mm
    +673 ms T        D/C/E/F 100   3  96  88  komut  718/1000  yon   -103 rota    -91 hata  -12  rota  2259 mm
    +683 ms T        D/C/E/F  98   2  95  88  komut  720/1000  yon   -102 rota    -91 hata  -11  rota  2254 mm
    +693 ms T        D/C/E/F  97   2  95  87  komut  732/1000  yon   -101 rota    -91 hata  -10  rota  2248 mm
    +703 ms T        D/C/E/F  99   1  95  89  komut  725/1000  yon   -100 rota    -91 hata   -9  rota  2242 mm
    +714 ms T        D/C/E/F  99   1  96  88  komut  717/1000  yon    -98 rota    -91 hata   -8  rota  2236 mm
    +725 ms T        D/C/E/F  98   9  95  89  komut  753/1000  yon    -97 rota    -91 hata   -7  rota  2230 mm
    +736 ms T        D/C/E/F  97  16  95  89  komut  791/1000  yon    -96 rota    -91 hata   -6  rota  2223 mm
    +747 ms T        D/C/E/F  98  24  94  90  komut  826/1000  yon    -95 rota    -91 hata   -4  rota  2216 mm
    +759 ms T        D/C/E/F  96  31  93  89  komut  854/1000  yon    -94 rota    -91 hata   -3  rota  2206 mm
    +772 ms T        D/C/E/F  70  41  92  89  komut  849/1000  yon    -93 rota    -91 hata   -2  rota  2200 mm
    +781 ms SOL_BAS  D/C/E/F  18  50  89  91  komut -1000/1000  yon    -92 rota    -92 hata   -1  rota  2192 mm
    +791 ms SOL      D/C/E/F   0  51  87  87  komut -1000/1000  yon    -92 rota    -92 hata   +0  rota  2186 mm
    +802 ms SOL      D/C/E/F  16  19  85  87  komut -1000/1000  yon    -91 rota    -92 hata   +1  rota  2177 mm
    +812 ms SOL      D/C/E/F  63   0  85  86  komut -1000/1000  yon    -90 rota    -92 hata   +2  rota  2172 mm
    +823 ms SOL      D/C/E/F  90  19  84  88  komut    0/1000  yon    -89 rota    -92 hata   +2  rota  2166 mm
    +833 ms SOL      D/C/E/F  91  85  90  92  komut    0/1000  yon    -88 rota    -91 hata   +3  rota  2163 mm
    +844 ms SOL      D/C/E/F  98  84  85  90  komut    0/1000  yon    -87 rota    -90 hata   +3  rota  2160 mm
    +855 ms SOL      D/C/E/F  97  73  85  91  komut    0/1000  yon    -85 rota    -89 hata   +3  rota  2156 mm
    +865 ms SOL      D/C/E/F 100  66  83  89  komut    0/1000  yon    -84 rota    -87 hata   +3  rota  2151 mm
    +875 ms SOL      D/C/E/F  98  77  72  89  komut    0/1000  yon    -82 rota    -85 hata   +3  rota  2148 mm
    +885 ms SOL      D/C/E/F 100  89  64  92  komut    0/1000  yon    -80 rota    -82 hata   +2  rota  2144 mm
    +895 ms SOL      D/C/E/F 100  90  64  91  komut    0/1000  yon    -78 rota    -79 hata   +1  rota  2141 mm
    +906 ms SOL      D/C/E/F 100  92  89  94  komut    0/1000  yon    -76 rota    -75 hata   -1  rota  2137 mm
    +917 ms SOL      D/C/E/F 100  91  87  93  komut    0/1000  yon    -73 rota    -74 hata   +1  rota  2136 mm
    +928 ms SOL      D/C/E/F  94  86  86  95  komut    0/1000  yon    -70 rota    -72 hata   +2  rota  2135 mm
    +938 ms SOL      D/C/E/F 100  91  88  91  komut    0/1000  yon    -68 rota    -66 hata   -2  rota  2131 mm
    +948 ms SOL      D/C/E/F 100  93  90  92  komut    0/1000  yon    -66 rota    -62 hata   -4  rota  2128 mm
    +959 ms SOL      D/C/E/F  98  90  89  92  komut    0/1000  yon    -63 rota    -61 hata   -2  rota  2128 mm
    +969 ms SOL      D/C/E/F 100  94  88  89  komut    0/1000  yon    -60 rota    -61 hata   +1  rota  2128 mm
    +979 ms SOL      D/C/E/F  97  95  89  94  komut    0/1000  yon    -58 rota    -62 hata   +4  rota  2128 mm
    +989 ms SOL      D/C/E/F 100  93  89  93  komut    0/1000  yon    -55 rota    -59 hata   +4  rota  2127 mm
   +1000 ms SOL      D/C/E/F 100  96  91  90  komut    0/1000  yon    -52 rota    -51 hata   -1  rota  2122 mm
   +1010 ms SOL      D/C/E/F  99  95  91  90  komut    0/1000  yon    -50 rota    -47 hata   -3  rota  2120 mm
   +1021 ms SOL      D/C/E/F 100  96  91  92  komut    0/1000  yon    -47 rota    -47 hata   +0  rota  2120 mm
   +1031 ms SOL      D/C/E/F 100  96  93  91  komut    0/1000  yon    -44 rota    -45 hata   +1  rota  2119 mm
   +1041 ms SOL      D/C/E/F 100  97  95  93  komut    0/1000  yon    -41 rota    -39 hata   -2  rota  2115 mm
   +1051 ms SOL      D/C/E/F 100  97  94  92  komut    0/1000  yon    -38 rota    -33 hata   -5  rota  2112 mm
   +1061 ms SOL      D/C/E/F 100  97  97  91  komut    0/1000  yon    -35 rota    -33 hata   -2  rota  2112 mm
   +1071 ms SOL      D/C/E/F  96  97  97  91  komut    0/1000  yon    -32 rota    -32 hata   +0  rota  2112 mm
   +1081 ms SOL      D/C/E/F  59  97 100  91  komut    0/1000  yon    -29 rota    -28 hata   -1  rota  2109 mm
   +1091 ms SOL      D/C/E/F  10  97  99  92  komut    0/1000  yon    -26 rota    -21 hata   -5  rota  2105 mm
   +1101 ms SOL      D/C/E/F   0  94  98  92  komut    0/1000  yon    -23 rota    -19 hata   -4  rota  2104 mm
   +1112 ms SOL      D/C/E/F  77  94  99  91  komut    0/1000  yon    -20 rota    -19 hata   -1  rota  2103 mm
   +1122 ms SOL      D/C/E/F  98  92  99  91  komut    0/1000  yon    -17 rota    -14 hata   -3  rota  2099 mm
   +1133 ms SOL      D/C/E/F  97  88  98  91  komut    0/1000  yon    -14 rota     -9 hata   -5  rota  2095 mm
   +1138 ms SOL      D/C/E/F  97  50  98  90  komut    0/1000  yon    -13 rota     -9 hata   -4  rota  2093 mm
   +1151 ms SOL_BIT  D/C/E/F  96   6  95  89  komut 1000/   0  yon     -9 rota     -5 hata   -3  rota  2090 mm
   +1161 ms T        D/C/E/F  94   1  94  90  komut 1000/   0  yon     -6 rota     -3 hata   -3  rota  2087 mm
   +1173 ms T        D/C/E/F  97  33  93  89  komut 1000/   0  yon     -2 rota     -2 hata   -1  rota  2081 mm
   +1183 ms T        D/C/E/F  96  79  93  87  komut 1000/   0  yon     -0 rota     -1 hata   +0  rota  2077 mm
   +1193 ms T        D/C/E/F  97  92  80  91  komut 1000/ 640  yon     +1 rota     -0 hata   +1  rota  2073 mm
   +1203 ms T        D/C/E/F  95  93  53  88  komut 1000/ 585  yon     +2 rota     -0 hata   +2  rota  2070 mm
   +1213 ms T        D/C/E/F  95  91  20  91  komut 1000/ 582  yon     +2 rota     -0 hata   +2  rota  2065 mm
   +1225 ms T        D/C/E/F  91  91  18  95  komut 1000/ 698  yon     +2 rota     -0 hata   +2  rota  2060 mm
   +1236 ms T        D/C/E/F  96  90  18  86  komut 1000/ 725  yon     +2 rota     -0 hata   +2  rota  2056 mm
   +1246 ms T        D/C/E/F  92  88  19 100  komut 1000/ 733  yon     +1 rota     -0 hata   +2  rota  2052 mm
   +1257 ms T        D/C/E/F  98  89  25  86  komut 1000/ 816  yon     +1 rota     -0 hata   +1  rota  2045 mm
   +1267 ms T        D/C/E/F  89  84  31  92  komut 1000/ 903  yon     -0 rota     -0 hata   +0  rota  2040 mm
   +1277 ms T        D/C/E/F  98  86  50  91  komut  992/ 967  yon     -1 rota     -0 hata   -1  rota  2034 mm
   +1289 ms T        D/C/E/F  94  85  70  90  komut  922/1000  yon     -2 rota     -1 hata   -1  rota  2029 mm
   +1300 ms T        D/C/E/F  95  79  78  81  komut  917/1000  yon     -2 rota     -1 hata   -2  rota  2023 mm
   +1312 ms T        D/C/E/F  91  73  78  83  komut  933/1000  yon     -3 rota     -1 hata   -2  rota  2017 mm
   +1323 ms T        D/C/E/F 100  71  86  87  komut  859/1000  yon     -3 rota     -1 hata   -2  rota  2009 mm
   +1334 ms T        D/C/E/F  97  63  87  93  komut  837/1000  yon     -3 rota     -1 hata   -3  rota  2002 mm
   +1346 ms T        D/C/E/F  96  57  83  87  komut  859/1000  yon     -3 rota     -1 hata   -3  rota  1996 mm
   +1356 ms T        D/C/E/F  98  52  87  91  komut  821/1000  yon     -3 rota     -1 hata   -3  rota  1989 mm
   +1367 ms T        D/C/E/F  97  49  87  90  komut  839/1000  yon     -3 rota     -1 hata   -2  rota  1979 mm
   +1377 ms T        D/C/E/F  96  48  86  90  komut  851/1000  yon     -3 rota     -1 hata   -2  rota  1972 mm
   +1389 ms T        D/C/E/F  97  48  87  90  komut  858/1000  yon     -3 rota     -1 hata   -2  rota  1965 mm
   +1401 ms T        D/C/E/F  97  51  88  91  komut  878/1000  yon     -2 rota     -1 hata   -1  rota  1957 mm
   +1411 ms T        D/C/E/F  96  59  86  91  komut  937/1000  yon     -2 rota     -1 hata   -1  rota  1947 mm
   +1424 ms T        D/C/E/F  98  63  87  90  komut  933/1000  yon     -1 rota     -1 hata   -1  rota  1939 mm
   +1452 ms T        D/C/E/F  97  67  86  89  komut  957/1000  yon     -1 rota     -1 hata   -0  rota  1933 mm
   +1464 ms T        D/C/E/F  95  78  86  92  komut  996/ 963  yon     +0 rota     -1 hata   +1  rota  1911 mm
   +1475 ms T        D/C/E/F  96  81  86  91  komut 1000/ 939  yon     +0 rota     -1 hata   +1  rota  1904 mm
   +1487 ms T        D/C/E/F  96  84  83  88  komut 1000/ 942  yon     +0 rota     -1 hata   +1  rota  1893 mm
   +1498 ms T        D/C/E/F  95  85  85  91  komut  992/ 967  yon     +0 rota     -1 hata   +1  rota  1886 mm
   +1509 ms T        D/C/E/F  98  85  83  87  komut  990/ 969  yon     +1 rota     -1 hata   +1  rota  1879 mm
   +1521 ms T        D/C/E/F  96  88  84  88  komut  981/ 978  yon     +1 rota     -0 hata   +1  rota  1872 mm
   +1532 ms T        D/C/E/F  96  88  82  91  komut 1000/ 954  yon     +1 rota     -0 hata   +1  rota  1861 mm
   +1543 ms T        D/C/E/F  94  90  81  89  komut 1000/ 919  yon     +1 rota     -1 hata   +1  rota  1853 mm
   +1554 ms T        D/C/E/F  95  91  78  89  komut 1000/ 909  yon     +1 rota     -0 hata   +1  rota  1846 mm
   +1565 ms T        D/C/E/F  96  92  77  88  komut 1000/ 902  yon     +1 rota     -0 hata   +1  rota  1838 mm
   +1578 ms T        D/C/E/F  93  90  73  74  komut 1000/ 868  yon     +1 rota     -0 hata   +1  rota  1826 mm
   +1582 ms SAG_BAS  D/C/E/F  96  92  57  17  komut 1000/-1000  yon     +1 rota     -0 hata   +1  rota  1822 mm
   +1593 ms SAG      D/C/E/F  94  89  12   0  komut 1000/-1000  yon     +1 rota     -0 hata   +1  rota  1815 mm
   +1605 ms SAG      D/C/E/F  92  90   1  31  komut 1000/-1000  yon     +0 rota     -0 hata   +1  rota  1808 mm
   +1615 ms SAG      D/C/E/F  92  93  42  79  komut 1000/-1000  yon     +0 rota     -0 hata   +1  rota  1801 mm
   +1626 ms SAG      D/C/E/F  95  94  91  86  komut 1000/   0  yon     -0 rota     -0 hata   +0  rota  1794 mm
   +1636 ms SAG      D/C/E/F  99  98  97  88  komut 1000/   0  yon     -1 rota     -0 hata   -1  rota  1791 mm
   +1646 ms SAG      D/C/E/F  94  95  97  90  komut 1000/   0  yon     -2 rota     +0 hata   -2  rota  1786 mm
   +1658 ms SAG      D/C/E/F 100  98 100  92  komut 1000/   0  yon     -3 rota     -0 hata   -3  rota  1784 mm
   +1668 ms SAG      D/C/E/F 100 100 100  96  komut 1000/   0  yon     -5 rota     -1 hata   -4  rota  1781 mm
   +1678 ms SAG      D/C/E/F  97  96 100  97  komut 1000/   0  yon     -7 rota     -0 hata   -6  rota  1775 mm
   +1688 ms SAG      D/C/E/F  99  95 100  93  komut 1000/   0  yon     -8 rota     -1 hata   -8  rota  1772 mm
   +1699 ms SAG      D/C/E/F 100  97 100 100  komut 1000/   0  yon    -10 rota     -1 hata  -10  rota  1768 mm
   +1709 ms SAG      D/C/E/F  97  94 100  96  komut 1000/   0  yon    -12 rota     -1 hata  -12  rota  1764 mm
   +1719 ms SAG      D/C/E/F  96  94 100  97  komut 1000/   0  yon    -15 rota     -1 hata  -14  rota  1759 mm
   +1731 ms SAG      D/C/E/F  98  91  99  97  komut 1000/   0  yon    -18 rota     -1 hata  -17  rota  1754 mm
   +1741 ms SAG      D/C/E/F  98  90  97  94  komut 1000/   0  yon    -20 rota     -1 hata  -19  rota  1750 mm
   +1751 ms SAG      D/C/E/F  94  87  99 100  komut 1000/   0  yon    -23 rota     -1 hata  -22  rota  1745 mm
   +1761 ms SAG      D/C/E/F  96  87  95  93  komut 1000/   0  yon    -25 rota     -1 hata  -24  rota  1742 mm
   +1771 ms SAG      D/C/E/F  93  84  93  93  komut 1000/   0  yon    -28 rota     -1 hata  -27  rota  1738 mm
   +1782 ms SAG      D/C/E/F  91  82  95  95  komut 1000/   0  yon    -31 rota     -1 hata  -30  rota  1734 mm
   +1793 ms SAG      D/C/E/F  93  83  92  93  komut 1000/   0  yon    -34 rota     -1 hata  -33  rota  1730 mm
   +1804 ms SAG      D/C/E/F  92  83  90  90  komut 1000/   0  yon    -37 rota     -5 hata  -33  rota  1691 mm
   +1814 ms SAG      D/C/E/F  93  83  92  95  komut 1000/   0  yon    -40 rota    -11 hata  -29  rota  1636 mm
   +1824 ms SAG      D/C/E/F  93  81  88  93  komut 1000/   0  yon    -43  (ROTADAN KOPUK)
   +1834 ms SAG      D/C/E/F  95  81  89  98  komut 1000/   0  yon    -46  (ROTADAN KOPUK)
   +1844 ms SAG      D/C/E/F  93  83  87  94  komut 1000/   0  yon    -48  (ROTADAN KOPUK)
   +1856 ms SAG      D/C/E/F  93  83  88  93  komut 1000/   0  yon    -52  (ROTADAN KOPUK)
   +1866 ms SAG      D/C/E/F  92  83  86  93  komut 1000/   0  yon    -55  (ROTADAN KOPUK)
   +1876 ms SAG      D/C/E/F  93  83  88  91  komut 1000/   0  yon    -58  (ROTADAN KOPUK)
   +1886 ms SAG      D/C/E/F  94  85  87  93  komut 1000/   0  yon    -61  (ROTADAN KOPUK)
   +1896 ms SAG      D/C/E/F  93  83  91  60  komut 1000/   0  yon    -64  (ROTADAN KOPUK)
   +1906 ms SAG      D/C/E/F  95  85  89  11  komut 1000/   0  yon    -67  (ROTADAN KOPUK)
   +1917 ms SAG      D/C/E/F  96  81  88   0  komut 1000/   0  yon    -70  (ROTADAN KOPUK)
   +1928 ms SAG      D/C/E/F  95  83  87  21  komut 1000/   0  yon    -74 rota    -91 hata  +17  rota   849 mm
   +1938 ms SAG      D/C/E/F  95  85  88  75  komut 1000/   0  yon    -76 rota    -90 hata  +14  rota   854 mm
   +1948 ms SAG      D/C/E/F  95  86  86  90  komut 1000/   0  yon    -79 rota    -91 hata  +12  rota   857 mm
   +1959 ms SAG      D/C/E/F  96  86  85  91  komut 1000/   0  yon    -82 rota    -91 hata   +9  rota   862 mm
   +1964 ms SAG      D/C/E/F  96  88  44  91  komut 1000/   0  yon    -84 rota    -91 hata   +7  rota   864 mm
   +1976 ms SAG_BIT  D/C/E/F  95  90   0  89  komut    0/1000  yon    -88 rota    -91 hata   +3  rota   870 mm
   +1986 ms T        D/C/E/F  94  92   0  87  komut    0/1000  yon    -90 rota    -91 hata   +1  rota   873 mm
   +1997 ms T        D/C/E/F  93  91  34  88  komut    0/1000  yon    -93 rota    -91 hata   -2  rota   877 mm
   +2009 ms T        D/C/E/F  95  72  89  87  komut    0/1000  yon    -96 rota    -91 hata   -5  rota   882 mm
   +2019 ms T        D/C/E/F  96  34  89  89  komut  394/1000  yon    -97 rota    -91 hata   -6  rota   885 mm
   +2032 ms T        D/C/E/F  98  14  92  89  komut  485/1000  yon    -98 rota    -91 hata   -7  rota   890 mm
   +2043 ms T        D/C/E/F  93   4  90  85  komut  609/1000  yon    -98 rota    -91 hata   -6  rota   894 mm
   +2055 ms T        D/C/E/F 100   2  93  88  komut  670/1000  yon    -97 rota    -91 hata   -6  rota   898 mm
   +2065 ms T        D/C/E/F  95   4  93  85  komut  693/1000  yon    -96 rota    -91 hata   -5  rota   903 mm
   +2077 ms T        D/C/E/F  98   5  93  85  komut  719/1000  yon    -96 rota    -91 hata   -5  rota   908 mm
   +2087 ms T        D/C/E/F  96  20  96  90  komut  821/1000  yon    -95 rota    -91 hata   -4  rota   913 mm
   +2099 ms T        D/C/E/F 100  35  94  84  komut  930/1000  yon    -94 rota    -91 hata   -3  rota   918 mm
   +2109 ms T        D/C/E/F  95  55  92  86  komut 1000/ 950  yon    -92 rota    -91 hata   -2  rota   922 mm
   +2120 ms T        D/C/E/F  94  74  92  90  komut 1000/ 898  yon    -91 rota    -91 hata   -1  rota   927 mm
   +2132 ms T        D/C/E/F  95  86  91  88  komut 1000/ 856  yon    -90 rota    -91 hata   +0  rota   936 mm
   +2143 ms T        D/C/E/F  93  89  85  91  komut 1000/ 927  yon    -90 rota    -91 hata   +1  rota   942 mm
   +2155 ms T        D/C/E/F  92  89  72  90  komut 1000/ 844  yon    -89 rota    -90 hata   +1  rota   948 mm
   +2167 ms T        D/C/E/F  94  89  69  90  komut 1000/ 889  yon    -89 rota    -91 hata   +1  rota   958 mm
   +2179 ms T        D/C/E/F  93  88  67  90  komut 1000/ 907  yon    -89 rota    -91 hata   +1  rota   965 mm
   +2191 ms T        D/C/E/F  94  87  72  89  komut 1000/ 957  yon    -90 rota    -91 hata   +1  rota   975 mm
   +2201 ms T        D/C/E/F  93  88  75  91  komut  990/ 969  yon    -90 rota    -91 hata   +1  rota   983 mm
   +2211 ms T        D/C/E/F  94  87  79  91  komut  967/ 992  yon    -90 rota    -91 hata   +0  rota   990 mm
   +2222 ms T        D/C/E/F  96  86  86  88  komut  934/1000  yon    -90 rota    -91 hata   +0  rota   997 mm
   +2234 ms T        D/C/E/F  95  86  88  86  komut  966/ 993  yon    -90 rota    -91 hata   +0  rota  1004 mm
   +2246 ms T        D/C/E/F  98  82  88  88  komut  953/1000  yon    -91 rota    -91 hata   -0  rota  1016 mm
   +2259 ms T        D/C/E/F  96  80  88  88  komut  933/1000  yon    -91 rota    -91 hata   -0  rota  1023 mm
   +2269 ms T        D/C/E/F  98  81  87  89  komut  960/ 999  yon    -90 rota    -91 hata   +0  rota  1036 mm
   +2280 ms T        D/C/E/F  97  79  86  88  komut  959/1000  yon    -90 rota    -91 hata   +0  rota  1047 mm
   +2291 ms T        D/C/E/F  98  79  84  85  komut  994/ 965  yon    -90 rota    -91 hata   +0  rota  1056 mm
   +2302 ms T        D/C/E/F 100  80  83  88  komut 1000/ 948  yon    -90 rota    -91 hata   +0  rota  1063 mm
   +2322 ms T        D/C/E/F 100  80  83  89  komut  993/ 966  yon    -90 rota    -91 hata   +1  rota  1077 mm
   +2334 ms T        D/C/E/F  98  82  81  88  komut  982/ 977  yon    -90 rota    -91 hata   +1  rota  1085 mm
   +2344 ms T        D/C/E/F  97  81  82  89  komut  984/ 975  yon    -90 rota    -91 hata   +1  rota  1093 mm
   +2355 ms T        D/C/E/F  97  82  81  89  komut  982/ 977  yon    -90 rota    -91 hata   +1  rota  1100 mm
   +2365 ms T        D/C/E/F  95  81  84  88  komut  982/ 977  yon    -90 rota    -91 hata   +1  rota  1111 mm
   +2377 ms T        D/C/E/F  96  80  84  88  komut  978/ 981  yon    -90 rota    -91 hata   +1  rota  1119 mm
   +2389 ms T        D/C/E/F  98  79  82  90  komut  972/ 987  yon    -90 rota    -91 hata   +1  rota  1127 mm
   +2399 ms T        D/C/E/F  97  77  82  90  komut  975/ 984  yon    -90 rota    -91 hata   +1  rota  1135 mm
```

## Kavsaklar
- eleman 13 X, 3.2 sn: K algisi yok, donus [('SOL', 84), ('SAG', -88)], yon degisimi +113 -> ZIKZAKLA gecti (2 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  751 |  1.7 /  0.5 |  0.0 | 0 | 100% | 0
12 R90S  -> 13 X     |  388 |  504 | 42.5 / 14.9 |  4.0 | 4 |  38% | 2

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.96 | SAG |  -63 |  278 | 11 R90C (+11) | kose | 95/92/92/8
  2.12 | SAG |  -93 |  443 | 12 R90S (-57) | kose | 94/81/57/14
  2.87 | SOL |  +23 |  174 | 12 R90S (+246) | ters_kipirti | 25/89/88/91
  3.10 | SOL |  +38 |  234 | 13 X (-117) | kavsakta | 22/1/21/88
  3.65 | SOL |  +84 |  370 | 14 R90S (+108) | TERS | 18/50/89/91
  4.45 | SAG |  -88 |  394 | 13 X (+26) | kavsakta | 96/92/57/17
  5.49 | SAG |  -62 |  278 | 12 R90S (-37) | kose | 95/98/50/28

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.96 | Sağ | 8 | 92 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.12 | Sağ | 14 | 57 | Yay | sağ kare girişi |
| 3 | 2.87 | Sol | 25 | 89 | Yay | sağ kare girişi |
| 4 | 3.10 | Sol | 22 | 1 | Keskin | sağ kare kavşağı (1. geçiş) |
| 5 | 3.65 | Sol | 18 | 50 | Yay | sağ kare 1. köşe |
| 6 | 4.45 | Sağ | 17 | 57 | Yay | sağ kare kavşağı (1. geçiş) |
| 7 | 5.49 | Sağ | 28 | 50 | Yay | sağ kare girişi |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 44 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.08 | 0.14 | Sol | 47 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.88 | 0.90 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.95 | 0.96 | Sağ | 8 | altı | sağ alt yuvarlak köşe | 0.96 sn dönüş başladı (okuma 8), 63° / 278 ms |
| 0.98 | 0.99 | Sağ | 10 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.16 | 1.17 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.19 | 1.20 | Sağ | 8 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.11 | 2.12 | Sağ | 14 | altı | sağ kare girişi | 2.12 sn dönüş başladı (okuma 14), 93° / 443 ms, keskin köşe |
| 2.15 | 2.15 | Sağ | 46 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.49 | 2.49 | Sağ | 25 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.51 | 2.51 | Sağ | 13 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.72 | 2.73 | Sağ | 67 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.73 | 2.73 | Sol | 74 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.84 | 2.88 | Sol | 12 | altı | sağ kare girişi | 2.87 sn dönüş başladı (okuma 25), 23° / 174 ms, keskin köşe |
| 2.96 | 2.98 | Sol | 20 | altı | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.00 | 3.01 | Sağ | 17 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.03 | 3.04 | Sağ | 25 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.03 | 3.10 | Sol | 22 | altı | sağ kare kavşağı (1. geçiş) | 3.10 sn dönüş başladı (okuma 22), 38° / 234 ms |
| 3.14 | 3.15 | Sol | 20 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.21 | 3.24 | Sağ | 14 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.23 | 3.26 | Sol | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.29 | 3.31 | Sol | 28 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.64 | 3.65 | Sol | 18 | altı | sağ kare 1. köşe | 3.65 sn dönüş başladı (okuma 18), 84° / 370 ms, keskin köşe |
| 3.67 | 3.68 | Sol | 16 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 3.95 | 3.96 | Sol | 10 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.45 | 4.45 | Sağ | 17 | altı | sağ kare kavşağı (1. geçiş) | 4.45 sn dönüş başladı (okuma 17), 88° / 394 ms |
| 4.47 | 4.47 | Sağ | 31 | altı | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 4.76 | 4.77 | Sağ | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 4.79 | 4.79 | Sağ | 21 | altı | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 5.49 | 5.49 | Sağ | 28 | altı | sağ kare girişi | 5.49 sn dönüş başladı (okuma 28), 62° / 278 ms, keskin köşe |
| 5.52 | 5.53 | Sağ | 23 | altı | sağ kare girişi | Yeni dönüş yok |
| 5.69 | 5.71 | Sağ | 20 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 5.74 | 5.74 | Sağ | 45 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 6.00 | 6.05 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Kavşak |
| 6.00 | 6.06 | Sol | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 0.9, 12 R90S 2.2, 13 X 3.4, 14 R90S 3.4

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu9/2026-11-27-kuzeyking-r3-cw-kosu9_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu9/2026-11-27-kuzeyking-r3-cw-kosu9_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu9/2026-11-27-kuzeyking-r3-cw-kosu9_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu9/2026-11-27-kuzeyking-r3-cw-kosu9_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu9/2026-11-27-kuzeyking-r3-cw-kosu9_olay1.png
