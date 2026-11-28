# Kosu analizi: 2026-11-28-kuzeyking-hiz2yon-cw-dolu-kosu2

Kaynak: YOGUN bellek kaydi (2667 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 30.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 3.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +1 derece (duzeltildi).
TUR SURESI: 26.08 sn.
Son durum: DUR. Donus 39 (kose 28, duzlukte duzeltme 0, kavsakta 1, ters taraf kipirtisi 4, TERS 6), donuslerde toplam 11.6 sn. Ani teker komut degisimi 236 (7.8/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (19.78 - 30.24 sn)
Yer: rota 11392 mm: onceki eleman 4 R60S (180 mm geride), sonraki 5 R90C (28 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan +93 derece farkli
- geri girdigi yer: rota 208 mm, eleman 10 R90C'den 484 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 840 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+93 derece, 394 ms); burada beklenen eleman 7 R90C (-87 derece)
- donusu tetikleyen okuma D/C/E/F = 4/44/88/85
- olaydan once cizgi: -55 ms robotun SOLUNDA 5 mm, -45 ms robotun SOLUNDA 7 mm, -35 ms robotun SOLUNDA 14 mm, -24 ms robotun SOLUNDA 15 mm, -12 ms robotun SOLUNDA 14 mm
```
    -114 ms T        D/C/E/F  88  46  76  80  komut  894/1000  yon  -1004 rota   -994 hata  -10  rota 11309 mm
    -103 ms T        D/C/E/F  93  54  82  86  komut  934/1000  yon  -1004 rota   -994 hata  -10  rota 11315 mm
     -91 ms T        D/C/E/F 100  59  89  92  komut  926/1000  yon  -1003 rota   -994 hata   -9  rota 11324 mm
     -79 ms T        D/C/E/F 100  53  82  87  komut  943/1000  yon  -1003 rota   -994 hata   -9  rota 11333 mm
     -66 ms T        D/C/E/F  99  51  63  90  komut 1000/ 995  yon  -1002 rota   -994 hata   -8  rota 11343 mm
     -55 ms T        D/C/E/F  98  21  54  89  komut  940/1000  yon  -1002 rota   -994 hata   -8  rota 11352 mm
     -45 ms T        D/C/E/F  99   4  57  89  komut  792/1000  yon  -1001 rota   -994 hata   -7  rota 11359 mm
     -35 ms T        D/C/E/F  96   0  82  92  komut  605/1000  yon  -1001 rota   -994 hata   -7  rota 11368 mm
     -24 ms T        D/C/E/F  97   3  86  92  komut  680/1000  yon  -1001 rota   -994 hata   -6  rota 11374 mm
     -12 ms T        D/C/E/F  99  29  85  89  komut  818/1000  yon  -1000 rota   -994 hata   -6  rota 11383 mm
      +0 ms T        D/C/E/F  98  66  64  86  komut 1000/ 812  yon  -1000 rota   -994 hata   -5  rota 11392 mm
     +11 ms T        D/C/E/F  97  84  12  66  komut 1000/ 413  yon   -999 rota   -994 hata   -5  rota 11400 mm
     +21 ms SAG_BAS  D/C/E/F 100  87   0   9  komut 1000/-800  yon   -999 rota   -994 hata   -4  rota 11407 mm
     +31 ms SAG      D/C/E/F  92  85  40   1  komut 1000/-800  yon   -999 rota   -995 hata   -4  rota 11414 mm
     +42 ms SAG      D/C/E/F  96  87  81  53  komut 1000/-800  yon   -998 rota   -996 hata   -3  rota 11421 mm
     +52 ms SAG      D/C/E/F  93  88  86  84  komut 1000/-800  yon   -998 rota   -997 hata   -2  rota 11427 mm
     +62 ms SAG      D/C/E/F  97  97  90  87  komut 1000/-800  yon   -998 rota   -998 hata   -0  rota 11432 mm
     +72 ms SAG      D/C/E/F 100  96  92  89  komut 1000/-300  yon   -999 rota   -998 hata   -0  rota 11435 mm
     +83 ms SAG      D/C/E/F  98  97  94  89  komut 1000/-300  yon  -1000 rota  -1000 hata   -0  rota 11439 mm
     +94 ms SAG      D/C/E/F  97  96  98  90  komut 1000/-300  yon  -1001 rota  -1001 hata   +0  rota 11443 mm
    +106 ms SAG      D/C/E/F  95  94 100  92  komut 1000/-300  yon  -1004 rota  -1004 hata   +0  rota 11449 mm
    +117 ms SAG      D/C/E/F 100  97 100  93  komut 1000/-300  yon  -1006 rota  -1006 hata   +0  rota 11453 mm
    +127 ms SAG      D/C/E/F 100  97  99  87  komut 1000/-300  yon  -1008 rota  -1008 hata   +0  rota 11456 mm
    +140 ms SAG      D/C/E/F  94  97 100  95  komut 1000/-105  yon  -1010 rota  -1010 hata   +0  rota 11461 mm
    +151 ms SAG      D/C/E/F 100  96 100  91  komut 1000/   0  yon  -1012 rota  -1013 hata   +0  rota 11466 mm
    +162 ms SAG      D/C/E/F  93  94  96  88  komut 1000/   0  yon  -1015 rota  -1015 hata   +0  rota 11468 mm
    +172 ms SAG      D/C/E/F  96  94 100  94  komut 1000/   0  yon  -1017 rota  -1017 hata   -0  rota 11473 mm
    +183 ms SAG      D/C/E/F 100  96  96  85  komut 1000/   0  yon  -1020 rota  -1020 hata   +0  rota 11478 mm
    +194 ms SAG      D/C/E/F  88  92  95  91  komut 1000/-300  yon  -1022 rota  -1023 hata   +0  rota 11483 mm
    +204 ms SAG      D/C/E/F  92  95  99  89  komut 1000/   0  yon  -1025 rota  -1025 hata   +0  rota 11486 mm
    +216 ms SAG      D/C/E/F  95  92  94  86  komut 1000/-300  yon  -1028 rota  -1028 hata   +0  rota 11492 mm
    +226 ms SAG      D/C/E/F  94  89  96  95  komut 1000/-300  yon  -1030 rota  -1031 hata   +1  rota 11497 mm
    +237 ms SAG      D/C/E/F  89  92  95  88  komut 1000/-300  yon  -1033 rota  -1033 hata   +0  rota 11499 mm
    +247 ms SAG      D/C/E/F  87  88  97  88  komut 1000/-300  yon  -1036 rota  -1035 hata   -1  rota 11504 mm
    +257 ms SAG      D/C/E/F  95  86  92  93  komut 1000/-300  yon  -1039 rota  -1038 hata   -1  rota 11507 mm
    +268 ms SAG      D/C/E/F  88  83  90  92  komut 1000/-300  yon  -1042 rota  -1040 hata   -2  rota 11512 mm
    +279 ms SAG      D/C/E/F  92  84  92  88  komut 1000/-300  yon  -1045 rota  -1046 hata   +0  rota 11522 mm
    +289 ms SAG      D/C/E/F  90  80  89  87  komut 1000/-300  yon  -1049 rota  -1050 hata   +1  rota 11530 mm
    +299 ms SAG      D/C/E/F  89  80  93  90  komut 1000/   0  yon  -1052 rota  -1052 hata   -0  rota 11533 mm
    +309 ms SAG      D/C/E/F  93  79  89  88  komut 1000/   0  yon  -1055 rota  -1054 hata   -1  rota 11536 mm
    +321 ms SAG      D/C/E/F  86  78  89  94  komut 1000/   0  yon  -1059 rota  -1057 hata   -2  rota 11540 mm
    +331 ms SAG      D/C/E/F  89  76  87  84  komut 1000/   0  yon  -1062 rota  -1059 hata   -3  rota 11544 mm
    +344 ms SAG      D/C/E/F  87  77  86  92  komut 1000/   0  yon  -1066 rota  -1063 hata   -3  rota 11550 mm
    +354 ms SAG      D/C/E/F  86  79  84  89  komut 1000/   0  yon  -1070 rota  -1068 hata   -1  rota 11562 mm
    +365 ms SAG      D/C/E/F  87  80  84  87  komut 1000/   0  yon  -1073 rota  -1073 hata   -0  rota 11572 mm
    +376 ms SAG      D/C/E/F  88  78  83  90  komut 1000/   0  yon  -1076 rota  -1077 hata   +1  rota 11650 mm
    +387 ms SAG      D/C/E/F  88  79  82  86  komut 1000/-300  yon  -1080 rota  -1081 hata   +2  rota 11761 mm
    +398 ms SAG      D/C/E/F  88  78  81  87  komut 1000/-300  yon  -1083 rota  -1085 hata   +1  rota 11946 mm
    +411 ms SAG      D/C/E/F  90  78  62  86  komut 1000/-300  yon  -1087 rota  -1086 hata   -1  rota 12131 mm
    +422 ms SAG      D/C/E/F  90  80  76  88  komut 1000/-300  yon  -1091 rota  -1088 hata   -2  rota 12177 mm
    +433 ms SAG      D/C/E/F  89  69  84  89  komut 1000/-300  yon  -1094 rota  -1091 hata   -3  rota 12192 mm
    +438 ms SAG      D/C/E/F  92  17  84  89  komut 1000/-300  yon  -1095 rota  -1091 hata   -4  rota 12194 mm
    +450 ms SAG_BIT  D/C/E/F  89   0  82  87  komut    0/1000  yon  -1100 rota  -1093 hata   -7  rota 12199 mm
    +462 ms T        D/C/E/F  87  48  81  87  komut  476/1000  yon  -1104 rota  -1094 hata   -9  rota 12204 mm
    +473 ms T        D/C/E/F  84  84  81  90  komut  636/1000  yon  -1107 rota  -1096 hata  -11  rota 12208 mm
    +486 ms T        D/C/E/F   0  86  84  90  komut   15/1000  yon  -1111 rota  -1099 hata  -11  rota 12214 mm
    +496 ms T        D/C/E/F  46  88  85  89  komut  568/1000  yon  -1112 rota  -1101 hata  -11  rota 12218 mm
    +508 ms T        D/C/E/F  90  90  87  90  komut  895/1000  yon  -1113 rota  -1104 hata   -9  rota 12224 mm
    +521 ms T        D/C/E/F  87  88  87  83  komut  958/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +532 ms T        D/C/E/F  97  90  87  87  komut  977/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +544 ms T        D/C/E/F  95  91  89  87  komut 1000/ 978  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +554 ms T        D/C/E/F 100  92  92  83  komut 1000/ 941  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +566 ms T        D/C/E/F  97  93  91  88  komut 1000/ 959  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +579 ms T        D/C/E/F  81  88  86  78  komut 1000/ 964  yon  -1114 rota  -1104 hata   -9  rota 12224 mm
    +592 ms T        D/C/E/F  80  79  80  72  komut 1000/ 904  yon  -1114 rota  -1104 hata   -9  rota 12224 mm
    +604 ms T        D/C/E/F  83  85  88  88  komut  988/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +617 ms T        D/C/E/F  99  95  98  91  komut  977/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +628 ms T        D/C/E/F  90  97  96  86  komut  981/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +638 ms T        D/C/E/F 100  94  94  89  komut  995/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +650 ms T        D/C/E/F  95  89  95  89  komut  983/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +661 ms T        D/C/E/F  99  85  94  87  komut  962/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +672 ms T        D/C/E/F  95  82  96  87  komut  942/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +682 ms T        D/C/E/F  95  88  95  87  komut  973/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +695 ms T        D/C/E/F  65  89  95  86  komut  783/1000  yon  -1114 rota  -1104 hata  -10  rota 12224 mm
    +707 ms T        D/C/E/F  67  90  95  90  komut  834/1000  yon  -1113 rota  -1104 hata   -9  rota 12224 mm
    +733 ms T        D/C/E/F  71  89  95  90  komut  829/1000  yon  -1113 rota  -1104 hata   -9  rota 12224 mm
    +747 ms T        D/C/E/F  99  85  90  87  komut 1000/ 956  yon  -1113 rota  -1104 hata   -9  rota 12224 mm
    +759 ms T        D/C/E/F  98  84  88  86  komut 1000/ 954  yon  -1112 rota  -1104 hata   -8  rota 12224 mm
    +770 ms T        D/C/E/F  98  83  88  86  komut 1000/ 933  yon  -1112 rota  -1104 hata   -8  rota 12224 mm
    +782 ms T        D/C/E/F  96  83  88  88  komut 1000/ 945  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +795 ms T        D/C/E/F  98  81  87  88  komut 1000/ 994  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +807 ms T        D/C/E/F  99  82  86  90  komut 1000/ 964  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +820 ms T        D/C/E/F  97  82  86  90  komut 1000/ 983  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
    +832 ms T        D/C/E/F  96  81  84  90  komut 1000/ 994  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
    +845 ms T        D/C/E/F  98  83  84  88  komut  997/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
    +858 ms T        D/C/E/F  95  81  82  88  komut  988/1000  yon  -1110 rota  -1104 hata   -7  rota 12224 mm
    +868 ms T        D/C/E/F  97  81  81  89  komut  986/1000  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +880 ms T        D/C/E/F  94  83  85  90  komut 1000/ 998  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +892 ms T        D/C/E/F  95  83  84  90  komut 1000/ 994  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +903 ms T        D/C/E/F  96  84  84  87  komut 1000/ 997  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +916 ms T        D/C/E/F  95  83  83  87  komut 1000/ 996  yon  -1111 rota  -1104 hata   -7  rota 12224 mm
    +927 ms T        D/C/E/F  97  86  82  87  komut 1000/ 990  yon  -1110 rota  -1104 hata   -7  rota 12224 mm
    +941 ms T        D/C/E/F  96  84  84  89  komut 1000/ 996  yon  -1110 rota  -1104 hata   -7  rota 12224 mm
    +953 ms T        D/C/E/F  98  87  82  89  komut 1000/ 990  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
    +965 ms T        D/C/E/F  94  88  86  89  komut 1000/ 989  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
    +975 ms T        D/C/E/F  92  88  86  89  komut 1000/ 995  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
    +988 ms T        D/C/E/F  94  89  88  86  komut 1000/ 989  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1001 ms T        D/C/E/F  90  89  91  89  komut 1000/ 992  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1013 ms T        D/C/E/F  92  90  90  90  komut  996/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1026 ms T        D/C/E/F  89  92  88  89  komut  994/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1038 ms T        D/C/E/F  92  94  92  87  komut  999/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1048 ms T        D/C/E/F  96  92  93  88  komut 1000/ 998  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1060 ms T        D/C/E/F  96  93  95  88  komut 1000/ 997  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1071 ms T        D/C/E/F  96  93  97  87  komut 1000/ 990  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1083 ms T        D/C/E/F  96  92  96  88  komut 1000/ 994  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1096 ms T        D/C/E/F  97  93  95  89  komut 1000/ 994  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1109 ms T        D/C/E/F  98  92  95  88  komut 1000/ 992  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1121 ms T        D/C/E/F  98  93  95  87  komut 1000/ 986  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1132 ms T        D/C/E/F  93  95  94  87  komut 1000/ 987  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1142 ms T        D/C/E/F  94  95  97  88  komut 1000/ 986  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1154 ms T        D/C/E/F  93  93  95  90  komut 1000/ 992  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1167 ms T        D/C/E/F  91  93  94  90  komut 1000/ 989  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1179 ms T        D/C/E/F  43  91  97  89  komut  493/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1191 ms SOL_BAS  D/C/E/F   0  89  98  90  komut -800/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1201 ms SOL      D/C/E/F  14  85  94  90  komut -800/1000  yon  -1110 rota  -1104 hata   -6  rota 12224 mm
   +1211 ms SOL      D/C/E/F  74  58  91  90  komut -800/1000  yon  -1109 rota  -1104 hata   -6  rota 12224 mm
   +1223 ms SOL      D/C/E/F  92   4  89  90  komut -800/1000  yon  -1109 rota  -1104 hata   -6  rota 12224 mm
   +1233 ms SOL      D/C/E/F  97   4  62  90  komut -800/1000  yon  -1109 rota  -1104 hata   -5  rota 12224 mm
   +1241 ms SOL_BIT  D/C/E/F  98  56   5  40  komut 1000/1000  yon  -1108 rota  -1104 hata   -5  rota 12224 mm
   +1251 ms T        D/C/E/F  97  82   3   0  komut 1000/-100  yon  -1107 rota  -1103 hata   -4  rota 12224 mm
   +1263 ms T        D/C/E/F 100  84  85  20  komut 1000/ 301  yon  -1106 rota  -1104 hata   -2  rota 12224 mm
   +1276 ms T        D/C/E/F  99  81  84  76  komut 1000/ 988  yon  -1104 rota  -1103 hata   -1  rota 12224 mm
   +1286 ms T        D/C/E/F 100  81  83  83  komut 1000/ 852  yon  -1103 rota  -1104 hata   +0  rota 12224 mm
   +1298 ms T        D/C/E/F  93  80  82  86  komut 1000/ 924  yon  -1102 rota  -1104 hata   +1  rota 12224 mm
   +1311 ms T        D/C/E/F 100  84  85  90  komut 1000/ 943  yon  -1102 rota  -1104 hata   +2  rota 12224 mm
   +1324 ms T        D/C/E/F  99  82  85  87  komut 1000/ 980  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1338 ms T        D/C/E/F  95  82  87  91  komut  934/1000  yon  -1101 rota  -1104 hata   +2  rota 12224 mm
   +1351 ms T        D/C/E/F  95  83  86  92  komut  942/1000  yon  -1102 rota  -1104 hata   +2  rota 12224 mm
   +1361 ms T        D/C/E/F  95  82  85  92  komut  978/1000  yon  -1102 rota  -1104 hata   +1  rota 12224 mm
   +1373 ms T        D/C/E/F 100  83  84  87  komut 1000/ 983  yon  -1102 rota  -1104 hata   +1  rota 12224 mm
   +1384 ms T        D/C/E/F  97  84  84  89  komut 1000/ 977  yon  -1102 rota  -1104 hata   +1  rota 12224 mm
   +1396 ms T        D/C/E/F  98  86  85  92  komut 1000/ 986  yon  -1102 rota  -1104 hata   +2  rota 12224 mm
   +1407 ms T        D/C/E/F  95  88  85  90  komut 1000/ 992  yon  -1102 rota  -1104 hata   +2  rota 12224 mm
   +1419 ms T        D/C/E/F  97  88  85  92  komut 1000/ 985  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1432 ms T        D/C/E/F  97  89  84  89  komut 1000/ 988  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1442 ms T        D/C/E/F  96  85  87  90  komut  997/1000  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1455 ms T        D/C/E/F  98  90  91  91  komut 1000/ 997  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1466 ms T        D/C/E/F 100  91  91  90  komut 1000/ 998  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1478 ms T        D/C/E/F  96  92  91  92  komut 1000/ 998  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1490 ms T        D/C/E/F  98  93  92  91  komut 1000/ 991  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1502 ms T        D/C/E/F 100  96  93  90  komut 1000/ 994  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1527 ms T        D/C/E/F 100  96  94  90  komut 1000/ 999  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1537 ms T        D/C/E/F 100  96  97  91  komut 1000/ 996  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1548 ms T        D/C/E/F 100  96  99  91  komut  998/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1560 ms T        D/C/E/F 100  96  99  90  komut 1000/ 996  yon  -1102 rota  -1103 hata   +2  rota 12224 mm
   +1571 ms T        D/C/E/F 100  97  98  89  komut 1000/ 987  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1582 ms T        D/C/E/F 100  96  98  91  komut 1000/ 992  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1593 ms T        D/C/E/F 100  96  97  91  komut 1000/ 995  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1604 ms T        D/C/E/F 100  96  97  91  komut 1000/ 999  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1616 ms T        D/C/E/F 100  94  99  91  komut 1000/ 996  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1627 ms T        D/C/E/F 100  94  98  91  komut  999/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1640 ms T        D/C/E/F 100  92  99  92  komut  953/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1651 ms T        D/C/E/F  98  91  98  91  komut  971/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1663 ms T        D/C/E/F 100  89  98  91  komut  958/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1675 ms T        D/C/E/F 100  86  98  90  komut  949/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1686 ms T        D/C/E/F  99  86  96  90  komut  978/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1697 ms T        D/C/E/F  96  86  95  90  komut  982/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1710 ms T        D/C/E/F  94  84  93  89  komut  996/1000  yon  -1101 rota  -1103 hata   +2  rota 12224 mm
   +1722 ms T        D/C/E/F  91  83  92  90  komut  993/1000  yon  -1100 rota  -1103 hata   +3  rota 12224 mm
   +1733 ms SOL_BAS  D/C/E/F   0  80  91  90  komut -800/1000  yon  -1100 rota  -1103 hata   +3  rota 12224 mm
   +1744 ms SOL      D/C/E/F  20  79  86  88  komut -800/1000  yon  -1100 rota  -1103 hata   +3  rota 12224 mm
   +1754 ms SOL      D/C/E/F  85  31  67  86  komut -800/1000  yon  -1100 rota  -1103 hata   +4  rota 12224 mm
   +1761 ms SOL_BIT  D/C/E/F  97   0  67  39  komut 1000/1000  yon  -1099 rota  -1103 hata   +4  rota 12224 mm
   +1773 ms T        D/C/E/F  97  32   7   0  komut 1000/ -94  yon  -1099 rota  -1103 hata   +4  rota 12224 mm
   +1785 ms T        D/C/E/F  93  79  63  37  komut 1000/ 245  yon  -1098 rota  -1103 hata   +5  rota 12224 mm
   +1798 ms T        D/C/E/F  62  81  85  85  komut  650/1000  yon  -1097 rota  -1103 hata   +6  rota 12224 mm
   +1810 ms T        D/C/E/F  97  66  81  87  komut 1000/ 987  yon  -1096 rota  -1103 hata   +7  rota 12224 mm
   +1820 ms T        D/C/E/F  97  53  55  57  komut 1000/ 756  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1833 ms T        D/C/E/F 100  83  71  73  komut 1000/ 727  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1845 ms T        D/C/E/F  97  83  88  90  komut 1000/ 977  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +1857 ms T        D/C/E/F  97  85  86  90  komut  994/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +1870 ms T        D/C/E/F  97  84  88  91  komut  948/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +1881 ms T        D/C/E/F  93  82  83  90  komut  894/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +1894 ms T        D/C/E/F  87  80  80  84  komut  940/1000  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1906 ms T        D/C/E/F  98  87  87  91  komut 1000/ 981  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1918 ms T        D/C/E/F  97  88  87  87  komut 1000/ 979  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1930 ms T        D/C/E/F  98  88  89  92  komut 1000/ 984  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1942 ms T        D/C/E/F  96  93  90  90  komut 1000/ 985  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1954 ms T        D/C/E/F  96  91  90  87  komut 1000/ 990  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1968 ms T        D/C/E/F  97  92  93  93  komut 1000/ 995  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1980 ms T        D/C/E/F  92  92  93  90  komut  998/1000  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +1993 ms T        D/C/E/F  92  93  96  92  komut 1000/ 992  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +2004 ms T        D/C/E/F  93  94  97  92  komut 1000/ 993  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +2016 ms T        D/C/E/F  92  92  98  93  komut  963/1000  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +2029 ms T        D/C/E/F  96  95  99  91  komut 1000/ 991  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +2041 ms T        D/C/E/F  92  93  99  92  komut  971/1000  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +2054 ms T        D/C/E/F  98  92  97  92  komut 1000/ 984  yon  -1095 rota  -1103 hata   +8  rota 12224 mm
   +2066 ms T        D/C/E/F  96  92  98  91  komut  993/1000  yon  -1094 rota  -1103 hata   +8  rota 12224 mm
   +2078 ms T        D/C/E/F  92  94  99  91  komut 1000/ 990  yon  -1094 rota  -1103 hata   +8  rota 12224 mm
   +2090 ms T        D/C/E/F  94  94  98  90  komut 1000/ 989  yon  -1094 rota  -1103 hata   +8  rota 12224 mm
   +2102 ms T        D/C/E/F  93  92  97  90  komut 1000/ 989  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2115 ms T        D/C/E/F  93  91  99  90  komut  968/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2127 ms T        D/C/E/F  93  89  97  90  komut  951/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2140 ms T        D/C/E/F  96  87  96  89  komut  971/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2152 ms T        D/C/E/F  96  86  95  89  komut  974/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2165 ms T        D/C/E/F  93  85  94  90  komut  979/1000  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2178 ms T        D/C/E/F  95  86  92  91  komut 1000/ 998  yon  -1094 rota  -1103 hata   +9  rota 12224 mm
   +2190 ms T        D/C/E/F  96  84  93  91  komut  987/1000  yon  -1093 rota  -1103 hata   +9  rota 12224 mm
   +2201 ms T        D/C/E/F  95  84  92  91  komut  987/1000  yon  -1093 rota  -1103 hata   +9  rota 12224 mm
   +2214 ms T        D/C/E/F  95  84  90  90  komut 1000/ 993  yon  -1093 rota  -1103 hata  +10  rota 12224 mm
   +2226 ms T        D/C/E/F  97  83  90  90  komut  991/1000  yon  -1093 rota  -1103 hata  +10  rota 12224 mm
   +2236 ms T        D/C/E/F  89  82  85  88  komut 1000/ 981  yon  -1093 rota  -1103 hata  +10  rota 12224 mm
   +2249 ms T        D/C/E/F  72  74  62  58  komut 1000/ 763  yon  -1092 rota  -1103 hata  +10  rota 12224 mm
   +2254 ms SAG_BAS  D/C/E/F  72  74   2   1  komut 1000/-800  yon  -1092 rota  -1103 hata  +10  rota 12224 mm
   +2264 ms SAG      D/C/E/F  70  67   5  14  komut 1000/-800  yon  -1092 rota  -1103 hata  +10  rota 12224 mm
   +2274 ms SAG      D/C/E/F  85  60  62  77  komut 1000/-800  yon  -1092 rota  -1103 hata  +10  rota 12224 mm
   +2285 ms SAG      D/C/E/F  97  44  82  88  komut 1000/-800  yon  -1092 rota  -1103 hata  +10  rota 12224 mm
   +2295 ms SAG      D/C/E/F  95  33  82  84  komut 1000/-800  yon  -1092 rota  -1103 hata  +10  rota 12224 mm
   +2323 ms SAG      D/C/E/F  97   8  87  90  komut 1000/-300  yon  -1093 rota  -1102 hata   +9  rota 12224 mm
   +2334 ms SAG      D/C/E/F  92   0  86  91  komut 1000/-300  yon  -1096 rota  -1103 hata   +8  rota 12224 mm
   +2347 ms SAG      D/C/E/F  96  12  89  93  komut 1000/-300  yon  -1098 rota  -1102 hata   +5  rota 12224 mm
   +2358 ms SAG      D/C/E/F 100  45  89  92  komut 1000/-105  yon  -1099 rota  -1102 hata   +3  rota 12224 mm
   +2369 ms SAG      D/C/E/F  92  75  89  95  komut 1000/-105  yon  -1101 rota  -1103 hata   +2  rota 12225 mm
   +2380 ms SAG      D/C/E/F  82  85  89  91  komut 1000/-105  yon  -1103 rota  -1105 hata   +2  rota 12227 mm
   +2390 ms SAG      D/C/E/F  22  86  90 100  komut 1000/   0  yon  -1106 rota  -1107 hata   +2  rota 12233 mm
   +2402 ms SAG      D/C/E/F   0  87  90  92  komut 1000/   0  yon  -1108 rota  -1110 hata   +2  rota 12238 mm
   +2414 ms SAG      D/C/E/F  32  90  91  98  komut 1000/   0  yon  -1111 rota  -1113 hata   +2  rota 12242 mm
   +2425 ms SAG      D/C/E/F  85  89  93  93  komut 1000/-300  yon  -1114 rota  -1116 hata   +2  rota 12247 mm
   +2438 ms SAG      D/C/E/F  87  91  95  96  komut 1000/-300  yon  -1117 rota  -1119 hata   +2  rota 12254 mm
   +2448 ms SAG      D/C/E/F  91  91  95  91  komut 1000/-300  yon  -1120 rota  -1122 hata   +2  rota 12257 mm
   +2460 ms SAG      D/C/E/F  90  89  94  87  komut 1000/-300  yon  -1123 rota  -1125 hata   +2  rota 12263 mm
   +2472 ms SAG      D/C/E/F  88  94  96  96  komut 1000/-300  yon  -1127 rota  -1128 hata   +1  rota 12267 mm
   +2483 ms SAG      D/C/E/F  91  92  96  87  komut 1000/-300  yon  -1130 rota  -1131 hata   +0  rota 12272 mm
   +2494 ms SAG      D/C/E/F  88  91  97  94  komut 1000/-300  yon  -1134 rota  -1133 hata   -0  rota 12277 mm
   +2506 ms SAG      D/C/E/F  93  93  99  91  komut 1000/-300  yon  -1137 rota  -1137 hata   -0  rota 12284 mm
   +2519 ms SAG      D/C/E/F  89  93  97  88  komut 1000/   0  yon  -1141 rota  -1141 hata   -0  rota 12288 mm
   +2530 ms SAG      D/C/E/F  89  94  99  97  komut 1000/   0  yon  -1144 rota  -1144 hata   -0  rota 12298 mm
   +2541 ms SAG      D/C/E/F  91  96  99  93  komut 1000/   0  yon  -1148 rota  -1147 hata   -1  rota 12302 mm
   +2552 ms SAG      D/C/E/F  91  95 100  97  komut 1000/   0  yon  -1151 rota  -1150 hata   -1  rota 12308 mm
   +2563 ms SAG      D/C/E/F  92  95  97  88  komut 1000/   0  yon  -1155 rota  -1155 hata   -0  rota 12316 mm
   +2574 ms SAG      D/C/E/F  92  95 100  81  komut 1000/   0  yon  -1158 rota  -1158 hata   +0  rota 12322 mm
   +2585 ms SAG      D/C/E/F  93  94  98  24  komut 1000/ 600  yon  -1162 rota  -1161 hata   -1  rota 12328 mm
   +2596 ms SAG      D/C/E/F  89  92  98   0  komut 1000/ 600  yon  -1165 rota  -1165 hata   -1  rota 12334 mm
   +2607 ms SAG      D/C/E/F  94  90  99  25  komut 1000/ 600  yon  -1168 rota  -1167 hata   -1  rota 12344 mm
   +2618 ms SAG      D/C/E/F  96  89  97  89  komut 1000/ 600  yon  -1171 rota  -1170 hata   -1  rota 12352 mm
   +2630 ms SAG      D/C/E/F  93  89  93  91  komut 1000/ 600  yon  -1175 rota  -1171 hata   -3  rota 12363 mm
   +2641 ms SAG      D/C/E/F  93  86  63  90  komut 1000/ 600  yon  -1178 rota  -1172 hata   -6  rota 12369 mm
   +2646 ms SAG      D/C/E/F  93  86  12  90  komut 1000/-300  yon  -1179 rota  -1172 hata   -7  rota 12372 mm
   +2658 ms SAG_BIT  D/C/E/F  93  84   0  87  komut    0/1000  yon  -1181 rota  -1173 hata   -9  rota 12378 mm
   +2668 ms T        D/C/E/F  99  83  15  87  komut    0/1000  yon  -1183 rota  -1173 hata  -10  rota 12383 mm
   +2678 ms T        D/C/E/F  98  81  52  87  komut    0/1000  yon  -1185 rota  -1173 hata  -12  rota 12390 mm
   +2688 ms T        D/C/E/F  97  77  80  87  komut  883/1000  yon  -1186 rota  -1173 hata  -13  rota 12395 mm
   +2700 ms T        D/C/E/F  95  64  86  89  komut  875/1000  yon  -1186 rota  -1173 hata  -14  rota 12402 mm
   +2710 ms T        D/C/E/F  98  50  84  86  komut  852/1000  yon  -1186 rota  -1173 hata  -14  rota 12405 mm
   +2723 ms T        D/C/E/F  98  43  84  88  komut  879/1000  yon  -1186 rota  -1173 hata  -13  rota 12413 mm
   +2737 ms T        D/C/E/F  94  43  85  87  komut  902/1000  yon  -1185 rota  -1173 hata  -12  rota 12422 mm
   +2749 ms T        D/C/E/F  95  47  85  87  komut  964/1000  yon  -1184 rota  -1173 hata  -11  rota 12427 mm
   +2759 ms T        D/C/E/F 100  55  85  86  komut 1000/ 999  yon  -1183 rota  -1173 hata  -10  rota 12432 mm
   +2771 ms T        D/C/E/F  95  64  84  86  komut 1000/ 965  yon  -1182 rota  -1173 hata   -9  rota 12442 mm
   +2783 ms T        D/C/E/F  94  73  84  89  komut 1000/ 979  yon  -1182 rota  -1173 hata   -9  rota 12448 mm
   +2794 ms T        D/C/E/F  93  73  83  88  komut  995/1000  yon  -1181 rota  -1173 hata   -9  rota 12457 mm
   +2807 ms T        D/C/E/F  95  73  83  88  komut  980/1000  yon  -1181 rota  -1172 hata   -8  rota 12466 mm
   +2820 ms T        D/C/E/F  95  72  83  88  komut  962/1000  yon  -1181 rota  -1172 hata   -8  rota 12476 mm
   +2831 ms T        D/C/E/F  97  69  84  87  komut  937/1000  yon  -1181 rota  -1172 hata   -8  rota 12485 mm
   +2843 ms T        D/C/E/F  97  64  85  88  komut  914/1000  yon  -1180 rota  -1172 hata   -8  rota 12493 mm
   +2855 ms T        D/C/E/F  95  53  84  87  komut  893/1000  yon  -1180 rota  -1172 hata   -8  rota 12505 mm
   +2867 ms T        D/C/E/F  64  49  86  86  komut  603/1000  yon  -1180 rota  -1172 hata   -8  rota 12514 mm
   +2875 ms SOL_BAS  D/C/E/F   4  44  88  85  komut -800/1000  yon  -1180 rota  -1172 hata   -7  rota 12521 mm
   +2887 ms SOL      D/C/E/F   6  17  85  87  komut -800/1000  yon  -1179 rota  -1172 hata   -7  rota 12529 mm
   +2897 ms SOL      D/C/E/F  66   0  87  85  komut -800/1000  yon  -1179 rota  -1172 hata   -7  rota 12537 mm
   +2907 ms SOL      D/C/E/F  96  20  87  84  komut -800/1000  yon  -1179 rota  -1172 hata   -6  rota 12544 mm
   +2918 ms SOL      D/C/E/F  96  82  90  89  komut -800/1000  yon  -1178 rota  -1172 hata   -6  rota 12548 mm
   +2928 ms SOL      D/C/E/F  98  95  90  83  komut -300/1000  yon  -1177 rota  -1172 hata   -5  rota 12553 mm
   +2941 ms SOL      D/C/E/F  95  83  91  86  komut -300/1000  yon  -1176 rota  -1172 hata   -4  rota 12557 mm
   +2951 ms SOL      D/C/E/F  99  69  93  86  komut -300/1000  yon  -1174 rota  -1172 hata   -2  rota 12588 mm
   +2963 ms SOL      D/C/E/F  99  65  93  82  komut -300/1000  yon  -1172 rota  -1172 hata   +0  rota 12658 mm
   +2974 ms SOL      D/C/E/F 100  74  99  88  komut -105/1000  yon  -1170 rota  -1171 hata   +1  rota 12702 mm
   +2984 ms SOL      D/C/E/F 100  92  97  88  komut -300/1000  yon  -1169 rota  -1170 hata   +1  rota 12762 mm
   +2994 ms SOL      D/C/E/F  96  93  94  88  komut -300/1000  yon  -1166 rota  -1167 hata   +1  rota 12794 mm
   +3006 ms SOL      D/C/E/F  98  93  94  83  komut -105/1000  yon  -1163 rota  -1162 hata   -1  rota 12808 mm
   +3016 ms SOL      D/C/E/F 100  96  97  89  komut    0/1000  yon  -1161 rota  -1160 hata   -1  rota 12811 mm
   +3026 ms SOL      D/C/E/F  98  93  96  87  komut    0/1000  yon  -1158 rota  -1158 hata   -0  rota 12816 mm
   +3038 ms SOL      D/C/E/F 100  94  94  83  komut    0/1000  yon  -1155 rota  -1155 hata   +0  rota 12819 mm
   +3050 ms SOL      D/C/E/F  95  89  95  89  komut -300/1000  yon  -1152 rota  -1153 hata   +1  rota 12827 mm
   +3062 ms SOL      D/C/E/F 100  91  93  86  komut    0/1000  yon  -1149 rota  -1150 hata   +1  rota 12831 mm
   +3074 ms SOL      D/C/E/F 100  88  98  91  komut    0/1000  yon  -1146 rota  -1147 hata   +1  rota 12836 mm
   +3087 ms SOL      D/C/E/F  99  88  96  81  komut -105/1000  yon  -1143 rota  -1144 hata   +1  rota 12841 mm
   +3099 ms SOL      D/C/E/F  93  87  94  89  komut -300/1000  yon  -1140 rota  -1141 hata   +2  rota 12846 mm
   +3109 ms SOL      D/C/E/F 100  88  93  84  komut -300/1000  yon  -1137 rota  -1138 hata   +1  rota 12852 mm
   +3121 ms SOL      D/C/E/F  95  85  91  86  komut -300/1000  yon  -1133 rota  -1131 hata   -2  rota 12864 mm
   +3148 ms SOL      D/C/E/F  95  83  91  87  komut -300/1000  yon  -1130 rota  -1129 hata   -1  rota 12869 mm
   +3158 ms SOL      D/C/E/F  98  83  88  88  komut -300/1000  yon  -1121 rota  -1123 hata   +2  rota 12877 mm
   +3170 ms SOL      D/C/E/F  97  83  88  86  komut -300/1000  yon  -1118 rota  -1120 hata   +3  rota 12884 mm
   +3182 ms SOL      D/C/E/F  96  82  86  85  komut    0/1000  yon  -1114 rota  -1115 hata   +2  rota 12892 mm
   +3194 ms SOL      D/C/E/F  93  83  85  87  komut    0/1000  yon  -1110 rota  -1111 hata   +2  rota 12897 mm
   +3205 ms SOL      D/C/E/F  56  83  84  85  komut    0/1000  yon  -1106 rota  -1108 hata   +3  rota 12903 mm
   +3217 ms SOL      D/C/E/F   0  84  83  84  komut  600/1000  yon  -1102 rota  -1104 hata   +2  rota 12910 mm
   +3227 ms SOL      D/C/E/F  48  82  82  83  komut  600/1000  yon  -1099 rota  -1099 hata   -0  rota 12920 mm
   +3237 ms SOL      D/C/E/F  94  81  82  84  komut  600/1000  yon  -1096 rota  -1096 hata   +1  rota 12924 mm
   +3249 ms SOL      D/C/E/F  96  80  84  85  komut  600/1000  yon  -1092 rota  -1094 hata   +2  rota 12929 mm
   +3258 ms SOL      D/C/E/F  96  47  84  86  komut  600/1000  yon  -1090 rota  -1092 hata   +2  rota 12934 mm
   +3269 ms SOL_BIT  D/C/E/F  96   4  85  88  komut  993/1000  yon  -1087 rota  -1089 hata   +3  rota 12939 mm
   +3281 ms T        D/C/E/F  93   0  84  87  komut  823/1000  yon  -1084 rota  -1087 hata   +3  rota 12947 mm
   +3293 ms T        D/C/E/F  92  15  83  83  komut  951/1000  yon  -1082 rota  -1085 hata   +3  rota 12953 mm
   +3306 ms T        D/C/E/F  91  68  81  86  komut 1000/ 816  yon  -1080 rota  -1084 hata   +3  rota 12960 mm
   +3317 ms T        D/C/E/F  94  81  77  85  komut 1000/ 795  yon  -1079 rota  -1084 hata   +5  rota 12960 mm
   +3330 ms T        D/C/E/F  96  85  61  86  komut 1000/ 763  yon  -1078 rota  -1084 hata   +6  rota 12960 mm
   +3343 ms T        D/C/E/F  91  87  40  88  komut 1000/ 670  yon  -1077 rota  -1084 hata   +7  rota 12960 mm
   +3355 ms T        D/C/E/F  92  88  12  88  komut 1000/ 551  yon  -1076 rota  -1084 hata   +7  rota 12960 mm
   +3368 ms T        D/C/E/F  89  87   2  89  komut 1000/ 582  yon  -1076 rota  -1084 hata   +7  rota 12960 mm
   +3381 ms T        D/C/E/F  91  88   0  89  komut 1000/ 597  yon  -1076 rota  -1084 hata   +7  rota 12960 mm
   +3393 ms T        D/C/E/F  92  92   0  90  komut 1000/ 609  yon  -1076 rota  -1084 hata   +7  rota 12960 mm
   +3405 ms T        D/C/E/F  93  90   0  90  komut 1000/ 660  yon  -1076 rota  -1084 hata   +7  rota 12960 mm
   +3417 ms T        D/C/E/F  90  91   0  90  komut 1000/ 706  yon  -1077 rota  -1084 hata   +7  rota 12960 mm
   +3430 ms T        D/C/E/F  89  91   0  88  komut 1000/ 723  yon  -1078 rota  -1084 hata   +6  rota 12960 mm
   +3442 ms T        D/C/E/F  90  89   0  89  komut 1000/ 747  yon  -1079 rota  -1084 hata   +4  rota 12960 mm
   +3454 ms T        D/C/E/F  89  88   3  89  komut 1000/ 762  yon  -1080 rota  -1084 hata   +3  rota 12960 mm
   +3466 ms T        D/C/E/F  87  88  10  87  komut 1000/ 795  yon  -1081 rota  -1084 hata   +2  rota 12960 mm
   +3477 ms T        D/C/E/F  89  88  21  86  komut 1000/ 876  yon  -1082 rota  -1083 hata   +1  rota 12960 mm
   +3487 ms T        D/C/E/F  78  88  33  73  komut 1000/ 722  yon  -1083 rota  -1084 hata   +0  rota 12960 mm
   +3495 ms K        D/C/E/F  22  85  50  28  komut 1000/1000  yon  -1084 rota  -1083 hata   -0  rota 12960 mm
   +3506 ms K        D/C/E/F   0  53  47   1  komut 1000/1000  yon  -1085 rota  -1084 hata   -1  rota 12960 mm
   +3518 ms T        D/C/E/F  43   6  13   7  komut  955/1000  yon  -1086 rota  -1084 hata   -2  rota 12960 mm
   +3531 ms T        D/C/E/F  88  39  34  50  komut 1000/ 586  yon  -1087 rota  -1083 hata   -3  rota 12960 mm
   +3541 ms T        D/C/E/F  91  40  87  84  komut  617/1000  yon  -1087 rota  -1083 hata   -4  rota 12960 mm
   +3554 ms T        D/C/E/F  58  29  90  83  komut  415/1000  yon  -1088 rota  -1083 hata   -4  rota 12960 mm
   +3566 ms T        D/C/E/F  55  19  89  83  komut  350/1000  yon  -1088 rota  -1083 hata   -5  rota 12960 mm
   +3579 ms T        D/C/E/F  68   2  90  85  komut  408/1000  yon  -1089 rota  -1083 hata   -5  rota 12960 mm
   +3591 ms T        D/C/E/F  92   0  89  86  komut  630/1000  yon  -1089 rota  -1083 hata   -5  rota 12960 mm
   +3602 ms T        D/C/E/F  94   0  90  88  komut  694/1000  yon  -1088 rota  -1083 hata   -5  rota 12960 mm
   +3615 ms T        D/C/E/F  98   0  89  87  komut  733/1000  yon  -1088 rota  -1083 hata   -4  rota 12960 mm
   +3628 ms T        D/C/E/F  97   0  88  87  komut  747/1000  yon  -1086 rota  -1083 hata   -3  rota 12960 mm
   +3638 ms T        D/C/E/F  97   4  86  85  komut  780/1000  yon  -1086 rota  -1083 hata   -2  rota 12960 mm
   +3651 ms T        D/C/E/F  91  15  85  83  komut  846/1000  yon  -1084 rota  -1083 hata   -1  rota 12960 mm
   +3662 ms T        D/C/E/F  98  28  82  83  komut  945/1000  yon  -1083 rota  -1083 hata   -0  rota 12963 mm
   +3676 ms T        D/C/E/F  95  43  82  84  komut 1000/ 948  yon  -1082 rota  -1082 hata   +1  rota 12968 mm
   +3686 ms T        D/C/E/F  93  77  81  84  komut 1000/ 811  yon  -1081 rota  -1082 hata   +2  rota 12968 mm
   +3698 ms T        D/C/E/F  95  82  77  86  komut 1000/ 853  yon  -1080 rota  -1082 hata   +3  rota 12968 mm
   +3710 ms T        D/C/E/F  93  81  67  89  komut 1000/ 840  yon  -1079 rota  -1082 hata   +3  rota 12968 mm
   +3722 ms T        D/C/E/F  92  80  35  89  komut 1000/ 740  yon  -1078 rota  -1082 hata   +4  rota 12968 mm
   +3734 ms T        D/C/E/F  90  80  27  87  komut 1000/ 733  yon  -1078 rota  -1082 hata   +4  rota 12968 mm
   +3744 ms T        D/C/E/F  92  81  22  87  komut 1000/ 725  yon  -1078 rota  -1082 hata   +4  rota 12968 mm
   +3755 ms T        D/C/E/F  89  79  19  87  komut 1000/ 751  yon  -1078 rota  -1082 hata   +4  rota 12968 mm
   +3767 ms T        D/C/E/F  89  79  17  88  komut 1000/ 762  yon  -1078 rota  -1082 hata   +4  rota 12968 mm
   +3779 ms T        D/C/E/F  89  80  17  87  komut 1000/ 764  yon  -1079 rota  -1082 hata   +3  rota 12968 mm
   +3790 ms T        D/C/E/F  89  83  18  89  komut 1000/ 762  yon  -1079 rota  -1082 hata   +3  rota 12968 mm
   +3802 ms T        D/C/E/F  90  84  21  88  komut 1000/ 795  yon  -1080 rota  -1082 hata   +3  rota 12968 mm
   +3815 ms T        D/C/E/F  89  84  24  86  komut 1000/ 802  yon  -1080 rota  -1082 hata   +2  rota 12968 mm
   +3827 ms T        D/C/E/F  90  85  32  88  komut 1000/ 851  yon  -1081 rota  -1082 hata   +1  rota 12968 mm
   +3840 ms T        D/C/E/F  90  84  40  87  komut 1000/ 921  yon  -1082 rota  -1082 hata   +1  rota 12968 mm
   +3853 ms T        D/C/E/F  91  87  53  87  komut 1000/ 971  yon  -1082 rota  -1082 hata   -0  rota 12968 mm
   +3864 ms T        D/C/E/F  88  87  74  86  komut  935/1000  yon  -1083 rota  -1082 hata   -1  rota 12968 mm
   +3876 ms T        D/C/E/F  89  89  83  88  komut  923/1000  yon  -1084 rota  -1082 hata   -2  rota 12968 mm
   +3889 ms T        D/C/E/F  92  86  87  88  komut  909/1000  yon  -1084 rota  -1082 hata   -2  rota 12968 mm
   +3902 ms T        D/C/E/F  93  74  90  87  komut  891/1000  yon  -1085 rota  -1082 hata   -3  rota 12968 mm
   +3915 ms T        D/C/E/F  95  68  91  87  komut  871/1000  yon  -1085 rota  -1082 hata   -3  rota 12968 mm
   +3926 ms T        D/C/E/F  95  64  92  86  komut  867/1000  yon  -1085 rota  -1082 hata   -3  rota 12968 mm
   +3939 ms T        D/C/E/F  96  61  92  87  komut  863/1000  yon  -1085 rota  -1082 hata   -3  rota 12968 mm
   +3964 ms T        D/C/E/F  98  62  92  85  komut  901/1000  yon  -1085 rota  -1082 hata   -3  rota 12968 mm
   +3975 ms T        D/C/E/F  94  65  91  86  komut  936/1000  yon  -1084 rota  -1082 hata   -2  rota 12968 mm
   +3988 ms T        D/C/E/F  94  68  91  86  komut  958/1000  yon  -1084 rota  -1082 hata   -2  rota 12968 mm
   +4000 ms T        D/C/E/F  96  76  90  86  komut 1000/ 987  yon  -1084 rota  -1082 hata   -1  rota 12968 mm
   +4011 ms T        D/C/E/F  93  78  91  86  komut 1000/ 986  yon  -1083 rota  -1082 hata   -1  rota 12968 mm
   +4023 ms T        D/C/E/F  95  82  89  87  komut 1000/ 947  yon  -1082 rota  -1082 hata   -0  rota 12968 mm
   +4037 ms T        D/C/E/F  93  83  88  86  komut 1000/ 926  yon  -1082 rota  -1082 hata   -0  rota 12974 mm
   +4049 ms T        D/C/E/F  90  84  77  86  komut 1000/ 935  yon  -1082 rota  -1081 hata   -0  rota 12983 mm
   +4062 ms T        D/C/E/F  88  81  71  87  komut 1000/ 911  yon  -1081 rota  -1081 hata   +0  rota 12995 mm
   +4075 ms T        D/C/E/F  86  79  67  89  komut 1000/ 933  yon  -1081 rota  -1081 hata   +0  rota 13003 mm
   +4086 ms T        D/C/E/F  88  80  58  88  komut 1000/ 881  yon  -1081 rota  -1081 hata   +0  rota 13013 mm
   +4097 ms T        D/C/E/F  88  79  55  87  komut 1000/ 888  yon  -1081 rota  -1081 hata   +0  rota 13023 mm
   +4109 ms T        D/C/E/F  87  77  55  88  komut 1000/ 911  yon  -1081 rota  -1081 hata   +0  rota 13031 mm
   +4122 ms T        D/C/E/F  72  68  55  87  komut  915/1000  yon  -1081 rota  -1081 hata   +0  rota 13032 mm
   +4126 ms SOL_BAS  D/C/E/F  12  13  59  87  komut -800/1000  yon  -1081 rota  -1081 hata   +0  rota 13032 mm
   +4137 ms SOL      D/C/E/F   2   0  63  86  komut -800/1000  yon  -1081 rota  -1081 hata   -0  rota 13032 mm
   +4147 ms SOL      D/C/E/F  57  41  73  86  komut -800/1000  yon  -1081 rota  -1081 hata   -1  rota 13039 mm
   +4157 ms SOL      D/C/E/F  85  76  80  85  komut -800/1000  yon  -1081 rota  -1080 hata   -1  rota 13047 mm
   +4167 ms SOL      D/C/E/F  91  75  81  87  komut -800/1000  yon  -1081 rota  -1079 hata   -2  rota 13052 mm
   +4179 ms SOL      D/C/E/F  87  73  79  85  komut -300/1000  yon  -1080 rota  -1078 hata   -2  rota 13056 mm
   +4191 ms SOL      D/C/E/F  95  76  84  88  komut -300/1000  yon  -1079 rota  -1076 hata   -3  rota 13062 mm
   +4202 ms SOL      D/C/E/F 100  83  87  93  komut -300/1000  yon  -1078 rota  -1075 hata   -3  rota 13066 mm
   +4215 ms SOL      D/C/E/F  90  81  84  90  komut -300/1000  yon  -1076 rota  -1073 hata   -3  rota 13069 mm
   +4225 ms SOL      D/C/E/F  96  83  85  89  komut -300/1000  yon  -1074 rota  -1071 hata   -3  rota 13077 mm
   +4237 ms SOL      D/C/E/F  94  82  85  84  komut -105/1000  yon  -1072 rota  -1069 hata   -3  rota 13079 mm
   +4247 ms SOL      D/C/E/F 100  87  85  89  komut -105/1000  yon  -1070 rota  -1067 hata   -2  rota 13085 mm
   +4259 ms SOL      D/C/E/F  94  85  86  87  komut -105/1000  yon  -1067 rota  -1065 hata   -2  rota 13087 mm
   +4270 ms SOL      D/C/E/F  94  86  85  86  komut    0/1000  yon  -1064 rota  -1062 hata   -2  rota 13094 mm
   +4283 ms SOL      D/C/E/F 100  92  88  89  komut    0/1000  yon  -1061 rota  -1059 hata   -2  rota 13098 mm
   +4294 ms SOL      D/C/E/F  96  88  85  88  komut    0/1000  yon  -1058 rota  -1056 hata   -2  rota 13103 mm
   +4306 ms SOL      D/C/E/F 100  94  91  90  komut -105/1000  yon  -1055 rota  -1053 hata   -2  rota 13110 mm
   +4318 ms SOL      D/C/E/F  92  91  90  93  komut -300/1000  yon  -1052 rota  -1050 hata   -2  rota 13114 mm
   +4329 ms SOL      D/C/E/F  92  92  88  84  komut -300/1000  yon  -1049 rota  -1048 hata   -2  rota 13117 mm
   +4341 ms SOL      D/C/E/F 100  98  93  91  komut -300/1000  yon  -1046 rota  -1045 hata   -1  rota 13124 mm
   +4352 ms SOL      D/C/E/F  92  94  92  86  komut -300/1000  yon  -1044 rota  -1042 hata   -2  rota 13128 mm
   +4363 ms SOL      D/C/E/F 100  97  93  89  komut -300/1000  yon  -1041 rota  -1039 hata   -1  rota 13132 mm
   +4374 ms SOL      D/C/E/F  91  93  94  87  komut -300/1000  yon  -1038 rota  -1037 hata   -1  rota 13137 mm
   +4386 ms SOL      D/C/E/F  98  95  95  85  komut -300/1000  yon  -1035 rota  -1033 hata   -1  rota 13143 mm
   +4398 ms SOL      D/C/E/F  96  93  98  91  komut -300/1000  yon  -1032 rota  -1031 hata   -0  rota 13147 mm
   +4409 ms SOL      D/C/E/F  97  91  94  87  komut -300/1000  yon  -1028 rota  -1029 hata   +0  rota 13151 mm
   +4421 ms SOL      D/C/E/F  92  90  96  89  komut -300/1000  yon  -1024 rota  -1026 hata   +2  rota 13156 mm
   +4433 ms SOL      D/C/E/F  97  93  96  90  komut -300/1000  yon  -1020 rota  -1023 hata   +3  rota 13160 mm
   +4444 ms SOL      D/C/E/F  89  91  94  90  komut -300/1000  yon  -1017 rota  -1019 hata   +2  rota 13166 mm
   +4456 ms SOL      D/C/E/F  73  92  97  89  komut    0/1000  yon  -1013 rota  -1014 hata   +1  rota 13177 mm
   +4467 ms SOL      D/C/E/F   0  90  97  89  komut  600/1000  yon  -1009 rota  -1012 hata   +2  rota 13181 mm
   +4477 ms SOL      D/C/E/F  53  89  94  88  komut  600/1000  yon  -1006 rota  -1009 hata   +3  rota 13186 mm
   +4487 ms SOL      D/C/E/F  92  88  96  87  komut  600/1000  yon  -1002 rota  -1005 hata   +2  rota 13194 mm
   +4497 ms SOL      D/C/E/F  96  86  94  87  komut  600/1000  yon   -999 rota  -1001 hata   +2  rota 13202 mm
   +4507 ms SOL      D/C/E/F  92  67  93  88  komut  600/1000  yon   -996 rota   -999 hata   +3  rota 13207 mm
   +4512 ms SOL      D/C/E/F  92  12  93  88  komut  600/1000  yon   -995 rota   -998 hata   +3  rota 13210 mm
   +4523 ms SOL_BIT  D/C/E/F  92   0  93  90  komut  933/1000  yon   -992 rota   -997 hata   +4  rota 13215 mm
   +4535 ms T        D/C/E/F  89  28  91  88  komut  995/1000  yon   -990 rota   -995 hata   +5  rota 13220 mm
   +4548 ms T        D/C/E/F  87  67  83  83  komut 1000/ 697  yon   -987 rota   -993 hata   +6  rota 13230 mm
   +4558 ms T        D/C/E/F  87  81  60  87  komut 1000/ 679  yon   -986 rota   -992 hata   +6  rota 13235 mm
   +4569 ms T        D/C/E/F  88  81  25  85  komut 1000/ 500  yon   -984 rota   -992 hata   +7  rota 13242 mm
   +4582 ms T        D/C/E/F  91  81   3  88  komut 1000/ 516  yon   -983 rota   -991 hata   +8  rota 13252 mm
   +4593 ms T        D/C/E/F  88  80   0  88  komut 1000/ 592  yon   -983 rota   -991 hata   +8  rota 13259 mm
   +4606 ms T        D/C/E/F  94  82  10  89  komut 1000/ 657  yon   -982 rota   -991 hata   +9  rota 13264 mm
   +4618 ms T        D/C/E/F  92  82  23  90  komut 1000/ 816  yon   -982 rota   -991 hata   +9  rota 13264 mm
   +4631 ms T        D/C/E/F  94  82  35  88  komut 1000/ 894  yon   -983 rota   -991 hata   +8  rota 13264 mm
   +4642 ms T        D/C/E/F  89  82  48  90  komut 1000/ 952  yon   -983 rota   -991 hata   +8  rota 13264 mm
   +4654 ms T        D/C/E/F  92  83  51  91  komut 1000/ 962  yon   -984 rota   -991 hata   +7  rota 13264 mm
   +4666 ms T        D/C/E/F  92  82  53  92  komut 1000/ 989  yon   -985 rota   -991 hata   +6  rota 13264 mm
   +4678 ms T        D/C/E/F  92  81  50  91  komut 1000/ 975  yon   -986 rota   -991 hata   +5  rota 13264 mm
   +4689 ms T        D/C/E/F  93  82  42  89  komut 1000/ 900  yon   -987 rota   -991 hata   +5  rota 13264 mm
   +4701 ms T        D/C/E/F  95  83  37  89  komut 1000/ 835  yon   -987 rota   -991 hata   +4  rota 13264 mm
   +4713 ms T        D/C/E/F  95  84  38  90  komut 1000/ 828  yon   -988 rota   -991 hata   +4  rota 13264 mm
   +4725 ms T        D/C/E/F  93  82  42  88  komut 1000/ 866  yon   -988 rota   -991 hata   +3  rota 13264 mm
   +4738 ms T        D/C/E/F  93  81  49  90  komut 1000/ 920  yon   -988 rota   -991 hata   +3  rota 13264 mm
   +4749 ms T        D/C/E/F  92  84  55  90  komut 1000/ 909  yon   -988 rota   -991 hata   +3  rota 13264 mm
   +4761 ms T        D/C/E/F  93  85  59  88  komut 1000/ 934  yon   -989 rota   -991 hata   +2  rota 13264 mm
   +4773 ms T        D/C/E/F  91  85  61  89  komut 1000/ 959  yon   -989 rota   -991 hata   +2  rota 13264 mm
   +4799 ms T        D/C/E/F  92  86  63  89  komut 1000/ 961  yon   -990 rota   -991 hata   +2  rota 13264 mm
   +4810 ms T        D/C/E/F  92  88  66  91  komut 1000/ 939  yon   -990 rota   -991 hata   +1  rota 13264 mm
   +4822 ms T        D/C/E/F  93  89  67  91  komut 1000/ 932  yon   -991 rota   -991 hata   +0  rota 13264 mm
   +4832 ms T        D/C/E/F  91  92  69  91  komut 1000/ 926  yon   -991 rota   -991 hata   +0  rota 13264 mm
   +4842 ms T        D/C/E/F  91  90  72  90  komut 1000/ 959  yon   -991 rota   -991 hata   +0  rota 13264 mm
   +4853 ms T        D/C/E/F  90  89  77  90  komut 1000/ 987  yon   -991 rota   -991 hata   -0  rota 13264 mm
   +4865 ms T        D/C/E/F  91  90  79  90  komut 1000/ 972  yon   -991 rota   -991 hata   -0  rota 13264 mm
   +4875 ms T        D/C/E/F  91  90  83  90  komut 1000/ 994  yon   -992 rota   -991 hata   -1  rota 13264 mm
   +4888 ms T        D/C/E/F  93  91  85  91  komut 1000/ 991  yon   -992 rota   -991 hata   -1  rota 13272 mm
   +4898 ms T        D/C/E/F  92  93  87  90  komut 1000/ 986  yon   -992 rota   -991 hata   -1  rota 13281 mm
   +4910 ms T        D/C/E/F  91  92  90  90  komut  982/1000  yon   -992 rota   -991 hata   -1  rota 13292 mm
   +4922 ms T        D/C/E/F  91  95  93  91  komut  992/1000  yon   -992 rota   -991 hata   -1  rota 13301 mm
   +4933 ms T        D/C/E/F  91  93  93  89  komut 1000/ 997  yon   -992 rota   -991 hata   -1  rota 13309 mm
   +4945 ms T        D/C/E/F  93  94  94  89  komut 1000/ 990  yon   -992 rota   -991 hata   -1  rota 13322 mm
   +4957 ms T        D/C/E/F  95  92  94  87  komut 1000/ 995  yon   -992 rota   -991 hata   -1  rota 13330 mm
   +4968 ms T        D/C/E/F  94  93  94  88  komut 1000/ 989  yon   -992 rota   -991 hata   -1  rota 13339 mm
   +4980 ms T        D/C/E/F  94  91  95  90  komut 1000/ 992  yon   -992 rota   -991 hata   -1  rota 13351 mm
   +4991 ms T        D/C/E/F  92  90  94  90  komut 1000/ 998  yon   -992 rota   -991 hata   -1  rota 13360 mm
   +5003 ms T        D/C/E/F  95  90  94  90  komut  999/1000  yon   -992 rota   -991 hata   -1  rota 13368 mm
   +5014 ms T        D/C/E/F  94  89  93  89  komut 1000/ 995  yon   -992 rota   -991 hata   -1  rota 13376 mm
   +5025 ms T        D/C/E/F  95  87  91  88  komut 1000/ 995  yon   -992 rota   -991 hata   -1  rota 13388 mm
   +5038 ms T        D/C/E/F  95  83  91  87  komut  956/1000  yon   -992 rota   -991 hata   -1  rota 13397 mm
   +5050 ms T        D/C/E/F  93  83  88  86  komut 1000/ 972  yon   -992 rota   -991 hata   -1  rota 13409 mm
   +5061 ms T        D/C/E/F  94  83  89  86  komut  974/1000  yon   -992 rota   -991 hata   -1  rota 13417 mm
   +5073 ms T        D/C/E/F  92  82  88  86  komut  983/1000  yon   -991 rota   -991 hata   -1  rota 13426 mm
   +5086 ms T        D/C/E/F  93  82  86  85  komut 1000/ 992  yon   -991 rota   -991 hata   -0  rota 13439 mm
   +5096 ms T        D/C/E/F  93  78  85  85  komut  988/1000  yon   -991 rota   -991 hata   -0  rota 13448 mm
   +5109 ms T        D/C/E/F  94  80  85  85  komut  991/1000  yon   -991 rota   -991 hata   -0  rota 13456 mm
   +5122 ms T        D/C/E/F  93  79  83  84  komut 1000/ 987  yon   -991 rota   -991 hata   -0  rota 13469 mm
   +5134 ms T        D/C/E/F  93  78  83  84  komut 1000/ 966  yon   -991 rota   -991 hata   -0  rota 13477 mm
   +5146 ms T        D/C/E/F  93  79  83  85  komut  998/1000  yon   -991 rota   -991 hata   -0  rota 13489 mm
   +5158 ms T        D/C/E/F  92  79  84  86  komut 1000/ 981  yon   -991 rota   -991 hata   -0  rota 13498 mm
   +5170 ms T        D/C/E/F  93  79  85  85  komut  967/1000  yon   -991 rota   -991 hata   +0  rota 13510 mm
   +5183 ms T        D/C/E/F  92  80  83  87  komut 1000/ 975  yon   -991 rota   -991 hata   +0  rota 13519 mm
   +5193 ms T        D/C/E/F  94  63  84  86  komut  883/1000  yon   -991 rota   -991 hata   +0  rota 13528 mm
   +5204 ms T        D/C/E/F  94  51  81  88  komut  854/1000  yon   -990 rota   -991 hata   +0  rota 13540 mm
   +5217 ms T        D/C/E/F  94  69  51  90  komut 1000/ 827  yon   -990 rota   -991 hata   +0  rota 13548 mm
   +5228 ms T        D/C/E/F  94  84   0  90  komut 1000/ 492  yon   -990 rota   -991 hata   +1  rota 13556 mm
   +5238 ms T        D/C/E/F  94  79  11  89  komut 1000/ 627  yon   -990 rota   -991 hata   +1  rota 13564 mm
   +5250 ms T        D/C/E/F  69  36  56  89  komut  547/1000  yon   -990 rota   -991 hata   +1  rota 13575 mm
   +5258 ms SOL_BAS  D/C/E/F   7   0  87  91  komut -800/1000  yon   -990 rota   -991 hata   +1  rota 13582 mm
   +5269 ms SOL      D/C/E/F   0  18  89  88  komut -800/1000  yon   -990 rota   -991 hata   +1  rota 13592 mm
   +5280 ms SOL      D/C/E/F  48  73  89  85  komut -800/1000  yon   -990 rota   -991 hata   +1  rota 13599 mm
   +5290 ms SOL      D/C/E/F  86  86  89  85  komut -800/1000  yon   -990 rota   -991 hata   +1  rota 13606 mm
   +5300 ms SOL      D/C/E/F  90  91  92  91  komut -800/1000  yon   -990 rota   -991 hata   +1  rota 13610 mm
   +5312 ms SOL      D/C/E/F  91  93  93  87  komut -300/1000  yon   -990 rota   -991 hata   +2  rota 13613 mm
   +5323 ms SOL      D/C/E/F  93  94  98  90  komut -300/1000  yon   -989 rota   -991 hata   +2  rota 13616 mm
   +5335 ms SOL      D/C/E/F 100  97 100  90  komut -300/1000  yon   -988 rota   -991 hata   +3  rota 13621 mm
   +5346 ms SOL      D/C/E/F  98  95  96  88  komut -300/1000  yon   -987 rota   -991 hata   +4  rota 13626 mm
   +5357 ms SOL      D/C/E/F  98  96  96  88  komut    0/1000  yon   -985 rota   -991 hata   +6  rota 13630 mm
   +5368 ms SOL      D/C/E/F  97  97  97  95  komut -105/1000  yon   -983 rota   -991 hata   +7  rota 13635 mm
   +5380 ms SOL      D/C/E/F  95  95  97  86  komut    0/1000  yon   -981 rota   -991 hata   +9  rota 13640 mm
   +5391 ms SOL      D/C/E/F  93  96 100  92  komut    0/1000  yon   -979 rota   -991 hata  +12  rota 13644 mm
   +5403 ms SOL      D/C/E/F  92  95  97  89  komut    0/1000  yon   -976 rota   -991 hata  +15  rota 13648 mm
   +5415 ms SOL      D/C/E/F  95  95  98  90  komut    0/1000  yon   -974 rota   -992 hata  +18  rota 13656 mm
   +5425 ms SOL      D/C/E/F  97  94  99  93  komut -105/1000  yon   -971 rota   -992 hata  +21  rota 13659 mm
   +5435 ms SOL      D/C/E/F  89  90  96  89  komut -105/1000  yon   -969 rota   -994 hata  +24  rota 13663 mm
   +5447 ms SOL      D/C/E/F  96  91  94  85  komut -105/1000  yon   -966 rota   -995 hata  +29  rota 13668 mm
   +5458 ms SOL      D/C/E/F  85  90  93  94  komut -105/1000  yon   -964 rota   -996 hata  +33  rota 13672 mm
   +5469 ms SOL      D/C/E/F  96  89  94  85  komut -300/1000  yon   -961 rota   -993 hata  +32  rota 13679 mm
   +5480 ms SOL      D/C/E/F  99  85  93  90  komut -300/1000  yon   -958  (ROTADAN KOPUK)
   +5491 ms SOL      D/C/E/F  90  83  90  84  komut -300/1000  yon   -955  (ROTADAN KOPUK)
   +5501 ms SOL      D/C/E/F 100  84  92  90  komut -300/1000  yon   -952  (ROTADAN KOPUK)
   +5511 ms SOL      D/C/E/F  91  79  90  88  komut -300/1000  yon   -949  (ROTADAN KOPUK)
   +5523 ms SOL      D/C/E/F  96  79  88  88  komut -300/1000  yon   -945  (ROTADAN KOPUK)
   +5533 ms SOL      D/C/E/F  98  76  88  89  komut -300/1000  yon   -942  (ROTADAN KOPUK)
   +5545 ms SOL      D/C/E/F  96  80  88  89  komut    0/1000  yon   -938  (ROTADAN KOPUK)
   +5555 ms SOL      D/C/E/F  95  80  87  88  komut    0/1000  yon   -935  (ROTADAN KOPUK)
   +5565 ms SOL      D/C/E/F  99  82  86  89  komut    0/1000  yon   -932  (ROTADAN KOPUK)
   +5577 ms SOL      D/C/E/F  93  81  83  89  komut    0/1000  yon   -928  (ROTADAN KOPUK)
   +5587 ms SOL      D/C/E/F  67  82  84  88  komut -300/1000  yon   -925  (ROTADAN KOPUK)
   +5598 ms SOL      D/C/E/F  10  82  83  89  komut  600/1000  yon   -921  (ROTADAN KOPUK)
   +5622 ms SOL      D/C/E/F   0  82  84  87  komut  600/1000  yon   -919  (ROTADAN KOPUK)
   +5632 ms SOL      D/C/E/F  95  82  88  87  komut  600/1000  yon   -911  (ROTADAN KOPUK)
   +5644 ms SOL      D/C/E/F  95  63  87  87  komut  600/1000  yon   -907  (ROTADAN KOPUK)
   +5649 ms SOL      D/C/E/F  95  13  87  87  komut  600/1000  yon   -906  (ROTADAN KOPUK)
   +5660 ms SOL_BIT  D/C/E/F  95   0  86  89  komut  950/1000  yon   -903  (ROTADAN KOPUK)
   +5670 ms T        D/C/E/F  96  19  87  88  komut  955/1000  yon   -901  (ROTADAN KOPUK)
   +5683 ms T        D/C/E/F  92  54  83  85  komut 1000/ 792  yon   -899  (ROTADAN KOPUK)
   +5696 ms T        D/C/E/F  92  85  81  89  komut 1000/ 748  yon   -897  (ROTADAN KOPUK)
   +5708 ms T        D/C/E/F  87  87  31  87  komut 1000/ 570  yon   -896  (ROTADAN KOPUK)
   +5719 ms T        D/C/E/F  87  90  10  86  komut 1000/ 498  yon   -895  (ROTADAN KOPUK)
   +5732 ms T        D/C/E/F  90  87   0  90  komut 1000/ 525  yon   -894  (ROTADAN KOPUK)
   +5742 ms T        D/C/E/F  90  90   0  92  komut 1000/ 554  yon   -894  (ROTADAN KOPUK)
   +5754 ms T        D/C/E/F  88  91   0  90  komut 1000/ 614  yon   -894  (ROTADAN KOPUK)
   +5767 ms T        D/C/E/F  94  93   2  90  komut 1000/ 679  yon   -894  (ROTADAN KOPUK)
   +5778 ms T        D/C/E/F  89  91   3  90  komut 1000/ 726  yon   -895  (ROTADAN KOPUK)
   +5791 ms T        D/C/E/F  90  92   3  91  komut 1000/ 740  yon   -896  (ROTADAN KOPUK)
   +5803 ms T        D/C/E/F  89  90   0  91  komut 1000/ 735  yon   -897  (ROTADAN KOPUK)
   +5816 ms T        D/C/E/F  87  90   0  93  komut 1000/ 738  yon   -898  (ROTADAN KOPUK)
   +5827 ms T        D/C/E/F  88  89   0  90  komut 1000/ 760  yon   -899  (ROTADAN KOPUK)
   +5840 ms T        D/C/E/F  88  89   0  90  komut 1000/ 763  yon   -900  (ROTADAN KOPUK)
   +5851 ms T        D/C/E/F  89  89  19  90  komut 1000/ 854  yon   -902  (ROTADAN KOPUK)
   +5863 ms T        D/C/E/F  86  87  33  88  komut 1000/ 932  yon   -903  (ROTADAN KOPUK)
   +5874 ms T        D/C/E/F  88  87  52  87  komut 1000/ 990  yon   -904  (ROTADAN KOPUK)
   +5885 ms T        D/C/E/F  91  85  70  86  komut  944/1000  yon   -905  (ROTADAN KOPUK)
   +5898 ms T        D/C/E/F  89  84  82  86  komut  878/1000  yon   -905  (ROTADAN KOPUK)
   +5911 ms T        D/C/E/F  92  79  88  87  komut  931/1000  yon   -906  (ROTADAN KOPUK)
   +5921 ms T        D/C/E/F  90  76  91  88  komut  898/1000  yon   -906  (ROTADAN KOPUK)
   +5933 ms T        D/C/E/F  91  75  90  88  komut  912/1000  yon   -906  (ROTADAN KOPUK)
   +5946 ms T        D/C/E/F  91  74  89  87  komut  945/1000  yon   -906  (ROTADAN KOPUK)
   +5958 ms T        D/C/E/F  95  72  89  85  komut  950/1000  yon   -906  (ROTADAN KOPUK)
   +5971 ms T        D/C/E/F  98  75  87  86  komut  991/1000  yon   -906  (ROTADAN KOPUK)
   +5984 ms T        D/C/E/F  96  78  86  85  komut 1000/ 974  yon   -905  (ROTADAN KOPUK)
   +5995 ms T        D/C/E/F  98  80  85  86  komut 1000/ 943  yon   -905  (ROTADAN KOPUK)
   +6008 ms T        D/C/E/F  98  82  79  87  komut 1000/ 954  yon   -904  (ROTADAN KOPUK)
   +6020 ms T        D/C/E/F  99  82  77  90  komut 1000/ 982  yon   -904  (ROTADAN KOPUK)
   +6032 ms T        D/C/E/F  99  83  74  88  komut 1000/ 931  yon   -904  (ROTADAN KOPUK)
   +6044 ms T        D/C/E/F  97  82  69  89  komut 1000/ 930  yon   -904  (ROTADAN KOPUK)
   +6056 ms T        D/C/E/F  95  82  67  88  komut 1000/ 932  yon   -904  (ROTADAN KOPUK)
   +6068 ms T        D/C/E/F  95  82  66  87  komut 1000/ 933  yon   -904  (ROTADAN KOPUK)
   +6080 ms T        D/C/E/F  94  83  64  89  komut 1000/ 923  yon   -904  (ROTADAN KOPUK)
   +6091 ms T        D/C/E/F  93  83  64  87  komut 1000/ 937  yon   -904  (ROTADAN KOPUK)
   +6103 ms T        D/C/E/F  93  83  65  88  komut 1000/ 943  yon   -904  (ROTADAN KOPUK)
   +6116 ms T        D/C/E/F  93  81  65  89  komut 1000/ 959  yon   -904  (ROTADAN KOPUK)
   +6128 ms T        D/C/E/F  93  81  67  87  komut 1000/ 965  yon   -905  (ROTADAN KOPUK)
   +6139 ms T        D/C/E/F  90  80  72  87  komut 1000/ 989  yon   -905  (ROTADAN KOPUK)
   +6151 ms T        D/C/E/F  91  81  73  86  komut 1000/ 990  yon   -905  (ROTADAN KOPUK)
   +6162 ms T        D/C/E/F  92  80  76  85  komut  977/1000  yon   -905  (ROTADAN KOPUK)
   +6176 ms T        D/C/E/F  90  83  78  87  komut  966/1000  yon   -905  (ROTADAN KOPUK)
   +6187 ms T        D/C/E/F  88  81  81  84  komut 1000/ 998  yon   -905  (ROTADAN KOPUK)
   +6199 ms T        D/C/E/F  90  82  83  85  komut 1000/ 998  yon   -905  (ROTADAN KOPUK)
   +6210 ms T        D/C/E/F  89  81  82  83  komut 1000/ 997  yon   -905  (ROTADAN KOPUK)
   +6223 ms T        D/C/E/F  92  82  84  84  komut 1000/ 991  yon   -905  (ROTADAN KOPUK)
   +6236 ms T        D/C/E/F  90  84  86  87  komut 1000/ 995  yon   -905  (ROTADAN KOPUK)
   +6248 ms T        D/C/E/F  92  84  87  85  komut 1000/ 997  yon   -905  (ROTADAN KOPUK)
   +6259 ms T        D/C/E/F  91  84  88  86  komut 1000/ 998  yon   -905  (ROTADAN KOPUK)
   +6272 ms T        D/C/E/F  92  84  88  86  komut 1000/ 999  yon   -905  (ROTADAN KOPUK)
   +6285 ms T        D/C/E/F  92  84  89  85  komut  996/1000  yon   -905  (ROTADAN KOPUK)
   +6296 ms T        D/C/E/F  96  85  90  86  komut 1000/ 991  yon   -905  (ROTADAN KOPUK)
   +6308 ms T        D/C/E/F  95  84  89  85  komut  998/1000  yon   -905 rota   -900 hata   -5  rota 14302 mm
   +6321 ms T        D/C/E/F  96  85  90  85  komut  992/1000  yon   -905 rota   -900 hata   -5  rota 14292 mm
   +6334 ms T        D/C/E/F  94  84  90  86  komut  975/1000  yon   -905 rota   -900 hata   -5  rota 14280 mm
   +6345 ms T        D/C/E/F  95  84  90  88  komut  971/1000  yon   -905 rota   -900 hata   -5  rota 14272 mm
   +6358 ms T        D/C/E/F  94  86  91  87  komut 1000/ 978  yon   -905 rota   -900 hata   -5  rota 14261 mm
   +6371 ms T        D/C/E/F  95  85  90  88  komut 1000/ 985  yon   -905 rota   -900 hata   -5  rota 14250 mm
   +6383 ms T        D/C/E/F  93  85  89  86  komut 1000/ 974  yon   -905 rota   -900 hata   -5  rota 14239 mm
   +6394 ms T        D/C/E/F  94  86  90  87  komut 1000/ 985  yon   -905 rota   -900 hata   -4  rota 14228 mm
   +6407 ms T        D/C/E/F  95  86  91  88  komut 1000/ 986  yon   -905 rota   -900 hata   -4  rota 14218 mm
   +6428 ms T        D/C/E/F  93  85  87  87  komut 1000/ 995  yon   -904 rota   -900 hata   -4  rota 14201 mm
   +6438 ms T        D/C/E/F  93  85  85  87  komut 1000/ 994  yon   -904 rota   -900 hata   -4  rota 14193 mm
   +6450 ms T        D/C/E/F  94  84  84  86  komut 1000/ 999  yon   -904 rota   -900 hata   -4  rota 14183 mm
   +6462 ms T        D/C/E/F  93  82  83  86  komut 1000/ 998  yon   -904 rota   -900 hata   -4  rota 14173 mm
   +6475 ms T        D/C/E/F  94  81  79  89  komut 1000/ 995  yon   -904 rota   -900 hata   -4  rota 14163 mm
   +6488 ms T        D/C/E/F  91  80  79  87  komut  996/1000  yon   -904 rota   -900 hata   -4  rota 14152 mm
   +6501 ms T        D/C/E/F  92  79  78  87  komut  998/1000  yon   -904 rota   -900 hata   -4  rota 14141 mm
   +6514 ms T        D/C/E/F  92  79  75  89  komut 1000/ 998  yon   -904 rota   -900 hata   -4  rota 14128 mm
   +6526 ms T        D/C/E/F  91  78  75  87  komut 1000/ 995  yon   -904 rota   -900 hata   -4  rota 14120 mm
   +6539 ms T        D/C/E/F  91  78  72  86  komut 1000/ 972  yon   -904 rota   -900 hata   -4  rota 14107 mm
   +6551 ms T        D/C/E/F  90  78  72  89  komut 1000/ 952  yon   -904 rota   -900 hata   -4  rota 14098 mm
   +6563 ms T        D/C/E/F  89  79  71  86  komut 1000/ 962  yon   -904 rota   -900 hata   -4  rota 14085 mm
   +6575 ms T        D/C/E/F  91  79  67  90  komut 1000/ 941  yon   -904 rota   -900 hata   -4  rota 14077 mm
   +6587 ms T        D/C/E/F  90  78  67  90  komut 1000/ 944  yon   -904 rota   -900 hata   -4  rota 14066 mm
   +6599 ms T        D/C/E/F  89  78  65  88  komut 1000/ 935  yon   -904 rota   -900 hata   -4  rota 14056 mm
   +6612 ms T        D/C/E/F  90  78  63  89  komut 1000/ 940  yon   -904 rota   -900 hata   -4  rota 14046 mm
   +6625 ms T        D/C/E/F  91  80  65  87  komut 1000/ 926  yon   -904 rota   -900 hata   -4  rota 14036 mm
   +6638 ms T        D/C/E/F  89  80  68  86  komut 1000/ 962  yon   -904 rota   -900 hata   -4  rota 14026 mm
   +6650 ms T        D/C/E/F  84  80  70  84  komut 1000/ 971  yon   -904 rota   -900 hata   -4  rota 14016 mm
   +6661 ms T        D/C/E/F  89  82  73  86  komut 1000/ 978  yon   -904 rota   -900 hata   -4  rota 14006 mm
   +6675 ms T        D/C/E/F  90  84  75  85  komut 1000/ 984  yon   -905 rota   -900 hata   -4  rota 13996 mm
   +6688 ms T        D/C/E/F  89  84  81  86  komut  974/1000  yon   -905 rota   -900 hata   -5  rota 13983 mm
   +6698 ms T        D/C/E/F  91  85  84  85  komut  987/1000  yon   -905 rota   -900 hata   -5  rota 13974 mm
   +6709 ms T        D/C/E/F  90  85  83  85  komut  995/1000  yon   -905 rota   -900 hata   -5  rota 13966 mm
   +6722 ms T        D/C/E/F  86  82  84  85  komut 1000/ 997  yon   -905 rota   -900 hata   -4  rota 13955 mm
   +6734 ms T        D/C/E/F  95  78  90  85  komut  939/1000  yon   -905 rota   -900 hata   -4  rota 13944 mm
   +6746 ms T        D/C/E/F  91  70  89  84  komut  888/1000  yon   -905 rota   -900 hata   -4  rota 13934 mm
   +6757 ms T        D/C/E/F  95  58  91  85  komut  841/1000  yon   -905 rota   -900 hata   -4  rota 13923 mm
   +6768 ms T        D/C/E/F  96  40  92  85  komut  745/1000  yon   -905 rota   -900 hata   -4  rota 13916 mm
   +6781 ms T        D/C/E/F  65  24  93  87  komut  458/1000  yon   -904 rota   -900 hata   -4  rota 13906 mm
   +6791 ms T        D/C/E/F  65   8  94  82  komut  383/1000  yon   -904 rota   -900 hata   -4  rota 13900 mm
   +6803 ms T        D/C/E/F  74   2  84  75  komut  615/1000  yon   -904 rota   -900 hata   -4  rota 13888 mm
   +6816 ms T        D/C/E/F  82  14  80  74  komut  857/1000  yon   -904 rota   -900 hata   -3  rota 13879 mm
   +6829 ms T        D/C/E/F  75  29  81  71  komut  847/1000  yon   -903 rota   -900 hata   -3  rota 13870 mm
   +6839 ms T        D/C/E/F  72  45  74  72  komut  918/1000  yon   -902 rota   -900 hata   -2  rota 13862 mm
   +6850 ms T        D/C/E/F  51  69  76  76  komut  713/1000  yon   -901 rota   -900 hata   -1  rota 13855 mm
   +6859 ms SOL_BAS  D/C/E/F  21  75  74  81  komut -800/1000  yon   -900 rota   -900 hata   -0  rota 13847 mm
   +6869 ms SOL      D/C/E/F   3  68  74  79  komut -800/1000  yon   -899 rota   -899 hata   +0  rota 13839 mm
   +6879 ms SOL      D/C/E/F   0  63  71  74  komut -800/1000  yon   -898 rota   -899 hata   +0  rota 13832 mm
   +6889 ms SOL      D/C/E/F   9  60  69  75  komut -800/1000  yon   -898 rota   -898 hata   +0  rota 13825 mm
   +6899 ms SOL      D/C/E/F  26  59  69  74  komut -800/1000  yon   -896 rota   -896 hata   -0  rota 13820 mm
   +6909 ms SOL      D/C/E/F  48  58  67  73  komut    0/1000  yon   -895 rota   -895 hata   +0  rota 13815 mm
   +6920 ms SOL      D/C/E/F  63  61  72  74  komut    0/1000  yon   -893 rota   -893 hata   +0  rota 13812 mm
   +6930 ms SOL      D/C/E/F  67  61  71  77  komut    0/1000  yon   -891 rota   -892 hata   +0  rota 13807 mm
   +6942 ms SOL      D/C/E/F  66  63  71  78  komut    0/1000  yon   -889 rota   -889 hata   +1  rota 13803 mm
   +6952 ms SOL      D/C/E/F  85  64  76  80  komut    0/1000  yon   -886 rota   -887 hata   +0  rota 13796 mm
   +6963 ms SOL      D/C/E/F  85  60  76  80  komut    0/1000  yon   -884 rota   -884 hata   +0  rota 13792 mm
   +6974 ms SOL      D/C/E/F  99  64  78  78  komut    0/1000  yon   -881 rota   -882 hata   +0  rota 13787 mm
   +6985 ms SOL      D/C/E/F  95  67  77  82  komut    0/1000  yon   -878 rota   -879 hata   +0  rota 13783 mm
   +6996 ms SOL      D/C/E/F  91  66  75  79  komut    0/1000  yon   -876 rota   -876 hata   +1  rota 13779 mm
   +7006 ms SOL      D/C/E/F 100  69  74  79  komut    0/1000  yon   -873 rota   -874 hata   +1  rota 13774 mm
   +7017 ms SOL      D/C/E/F  97  80  73  87  komut    0/1000  yon   -870 rota   -871 hata   +0  rota 13769 mm
   +7028 ms SOL      D/C/E/F  92  82  67  80  komut    0/1000  yon   -868 rota   -868 hata   +1  rota 13764 mm
   +7038 ms SOL      D/C/E/F  95  84  72  82  komut    0/1000  yon   -865 rota   -866 hata   +1  rota 13761 mm
   +7049 ms SOL      D/C/E/F  82  81  80  82  komut    0/1000  yon   -862 rota   -864 hata   +1  rota 13756 mm
   +7060 ms SOL      D/C/E/F  67  84  84  82  komut    0/1000  yon   -859 rota   -861 hata   +2  rota 13753 mm
   +7071 ms SOL      D/C/E/F  39  83  82  86  komut    0/1000  yon   -857 rota   -858 hata   +1  rota 13747 mm
   +7082 ms SOL      D/C/E/F  16  83  81  79  komut    0/1000  yon   -854 rota   -855 hata   +1  rota 13742 mm
   +7094 ms SOL      D/C/E/F   0  86  83  89  komut    0/1000  yon   -851 rota   -852 hata   +1  rota 13737 mm
   +7104 ms SOL      D/C/E/F  22  87  83  83  komut    0/1000  yon   -848 rota   -849 hata   +1  rota 13733 mm
   +7115 ms SOL      D/C/E/F  60  88  83  84  komut    0/1000  yon   -845 rota   -847 hata   +2  rota 13728 mm
   +7126 ms SOL      D/C/E/F  95  85  85  84  komut    0/1000  yon   -842 rota   -844 hata   +2  rota 13724 mm
   +7138 ms SOL      D/C/E/F  96  62  84  84  komut    0/1000  yon   -838 rota   -842 hata   +3  rota 13718 mm
   +7147 ms SOL      D/C/E/F  93  30  84  84  komut    0/1000  yon   -836 rota   -839 hata   +4  rota 13716 mm
   +7160 ms SOL_BIT  D/C/E/F  92   2  83  81  komut 1000/ 180  yon   -832 rota   -836 hata   +5  rota 13710 mm
   +7170 ms T        D/C/E/F  79   2  85  81  komut 1000/ 180  yon   -829 rota   -834 hata   +5  rota 13707 mm
   +7180 ms T        D/C/E/F  79  31  85  82  komut 1000/ 180  yon   -826 rota   -832 hata   +6  rota 13703 mm
   +7190 ms T        D/C/E/F  80  70  85  81  komut  922/1000  yon   -824 rota   -830 hata   +6  rota 13699 mm
   +7202 ms T        D/C/E/F  89  85  74  82  komut 1000/ 729  yon   -822 rota   -827 hata   +5  rota 13694 mm
   +7214 ms T        D/C/E/F  89  88  33  87  komut 1000/ 623  yon   -821 rota   -823 hata   +3  rota 13688 mm
   +7227 ms T        D/C/E/F  92  85  27  88  komut 1000/ 711  yon   -820 rota   -823 hata   +3  rota 13688 mm
   +7251 ms T        D/C/E/F  84  87  34  95  komut 1000/ 837  yon   -820 rota   -823 hata   +3  rota 13688 mm
   +7261 ms T        D/C/E/F  92  88  44  87  komut 1000/ 896  yon   -821 rota   -823 hata   +2  rota 13688 mm
   +7271 ms T        D/C/E/F  92  85  77  92  komut  862/1000  yon   -822 rota   -824 hata   +2  rota 13688 mm
   +7284 ms T        D/C/E/F  87  83  87  85  komut  881/1000  yon   -823 rota   -824 hata   +1  rota 13688 mm
   +7294 ms T        D/C/E/F  89  71  91  88  komut  853/1000  yon   -823 rota   -823 hata   +0  rota 13688 mm
   +7307 ms T        D/C/E/F  72  53  91  85  komut  672/1000  yon   -824 rota   -823 hata   -0  rota 13688 mm
   +7320 ms T        D/C/E/F  61  39  93  84  komut  442/1000  yon   -824 rota   -824 hata   -0  rota 13688 mm
   +7332 ms T        D/C/E/F  60  23  94  87  komut  405/1000  yon   -824 rota   -823 hata   -0  rota 13688 mm
   +7342 ms T        D/C/E/F  59  18  93  87  komut  378/1000  yon   -823 rota   -824 hata   +0  rota 13688 mm
   +7355 ms T        D/C/E/F  60  15  94  89  komut  380/1000  yon   -823 rota   -824 hata   +1  rota 13688 mm
   +7367 ms T        D/C/E/F  60  13  94  90  komut  367/1000  yon   -822 rota   -823 hata   +1  rota 13688 mm
   +7380 ms T        D/C/E/F  62  20  93  90  komut  440/1000  yon   -821 rota   -819 hata   -2  rota 13680 mm
   +7393 ms T        D/C/E/F  70  28  94  89  komut  579/1000  yon   -819 rota   -819 hata   -0  rota 13680 mm
   +7405 ms T        D/C/E/F  86  40  93  91  komut  986/1000  yon   -818 rota   -816 hata   -2  rota 13673 mm
   +7418 ms T        D/C/E/F  99  59  88  90  komut 1000/ 855  yon   -816 rota   -816 hata   -0  rota 13672 mm
   +7430 ms T        D/C/E/F 100  82  85  88  komut 1000/ 792  yon   -814 rota   -814 hata   -1  rota 13666 mm
   +7443 ms T        D/C/E/F 100  81  79  89  komut 1000/ 815  yon   -813 rota   -812 hata   -1  rota 13657 mm
   +7456 ms T        D/C/E/F  98  83  45  88  komut 1000/ 712  yon   -812 rota   -811 hata   -1  rota 13649 mm
   +7466 ms T        D/C/E/F  98  84  27  92  komut 1000/ 661  yon   -811 rota   -810 hata   -1  rota 13642 mm
   +7479 ms T        D/C/E/F  98  84  20  90  komut 1000/ 648  yon   -811 rota   -810 hata   -1  rota 13632 mm
   +7491 ms T        D/C/E/F  95  82  13  93  komut 1000/ 679  yon   -811 rota   -810 hata   -1  rota 13625 mm
   +7501 ms T        D/C/E/F 100  82   6  92  komut 1000/ 660  yon   -811 rota   -810 hata   -1  rota 13618 mm
   +7514 ms T        D/C/E/F  97  82   5  92  komut 1000/ 691  yon   -811 rota   -810 hata   -1  rota 13609 mm
   +7526 ms T        D/C/E/F  99  82   6  91  komut 1000/ 718  yon   -811 rota   -810 hata   -1  rota 13600 mm
   +7537 ms T        D/C/E/F 100  82  10  90  komut 1000/ 773  yon   -812 rota   -810 hata   -2  rota 13593 mm
   +7549 ms T        D/C/E/F 100  80  17  90  komut 1000/ 840  yon   -812 rota   -810 hata   -2  rota 13585 mm
   +7560 ms T        D/C/E/F  95  80  32  90  komut 1000/ 919  yon   -813 rota   -810 hata   -3  rota 13576 mm
   +7573 ms T        D/C/E/F  96  81  43  91  komut 1000/ 962  yon   -814 rota   -810 hata   -4  rota 13568 mm
   +7584 ms T        D/C/E/F  98  80  59  90  komut  944/1000  yon   -815 rota   -810 hata   -5  rota 13559 mm
   +7596 ms T        D/C/E/F  95  82  73  89  komut  856/1000  yon   -816 rota   -810 hata   -6  rota 13552 mm
   +7607 ms T        D/C/E/F  97  80  83  88  komut  889/1000  yon   -817 rota   -810 hata   -7  rota 13542 mm
   +7619 ms T        D/C/E/F 100  72  85  88  komut  929/1000  yon   -818 rota   -810 hata   -7  rota 13532 mm
   +7630 ms T        D/C/E/F  99  67  87  87  komut  886/1000  yon   -818 rota   -810 hata   -8  rota 13524 mm
   +7643 ms T        D/C/E/F  98  62  87  87  komut  866/1000  yon   -818 rota   -810 hata   -8  rota 13514 mm
   +7654 ms T        D/C/E/F 100  56  89  88  komut  852/1000  yon   -818 rota   -810 hata   -8  rota 13504 mm
   +7666 ms T        D/C/E/F 100  53  90  89  komut  855/1000  yon   -817 rota   -810 hata   -7  rota 13494 mm
   +7678 ms T        D/C/E/F  98  52  92  89  komut  851/1000  yon   -817 rota   -810 hata   -7  rota 13484 mm
   +7691 ms T        D/C/E/F  95  50  93  90  komut  836/1000  yon   -817 rota   -810 hata   -7  rota 13477 mm
   +7702 ms T        D/C/E/F 100  51  93  89  komut  869/1000  yon   -817 rota   -810 hata   -7  rota 13467 mm
   +7712 ms T        D/C/E/F  98  54  93  89  komut  896/1000  yon   -816 rota   -810 hata   -6  rota 13462 mm
   +7724 ms T        D/C/E/F  97  64  93  87  komut  938/1000  yon   -816 rota   -810 hata   -6  rota 13451 mm
   +7735 ms T        D/C/E/F  98  69  91  89  komut  989/1000  yon   -815 rota   -810 hata   -5  rota 13444 mm
   +7747 ms T        D/C/E/F  97  72  92  88  komut  977/1000  yon   -815 rota   -810 hata   -5  rota 13435 mm
   +7758 ms T        D/C/E/F 100  78  93  90  komut 1000/ 995  yon   -814 rota   -810 hata   -4  rota 13425 mm
   +7770 ms T        D/C/E/F 100  84  91  89  komut 1000/ 955  yon   -814 rota   -810 hata   -4  rota 13417 mm
   +7781 ms T        D/C/E/F 100  89  91  91  komut 1000/ 942  yon   -813 rota   -810 hata   -3  rota 13407 mm
   +7792 ms T        D/C/E/F  98  90  89  94  komut 1000/ 980  yon   -813 rota   -810 hata   -3  rota 13399 mm
   +7803 ms T        D/C/E/F 100  90  84  92  komut 1000/ 951  yon   -813 rota   -810 hata   -3  rota 13389 mm
   +7816 ms T        D/C/E/F 100  89  83  94  komut 1000/ 964  yon   -813 rota   -810 hata   -3  rota 13380 mm
   +7828 ms T        D/C/E/F  98  89  81  94  komut 1000/ 967  yon   -813 rota   -810 hata   -3  rota 13370 mm
   +7839 ms T        D/C/E/F  99  87  79  93  komut 1000/ 977  yon   -813 rota   -810 hata   -3  rota 13358 mm
   +7850 ms T        D/C/E/F  98  87  81  94  komut 1000/ 992  yon   -813 rota   -810 hata   -3  rota 13351 mm
   +7861 ms T        D/C/E/F  99  85  79  93  komut  996/1000  yon   -813 rota   -810 hata   -3  rota 13341 mm
   +7873 ms T        D/C/E/F  96  84  82  95  komut  955/1000  yon   -814 rota   -810 hata   -4  rota 13331 mm
   +7885 ms T        D/C/E/F 100  82  85  94  komut  977/1000  yon   -814 rota   -810 hata   -4  rota 13323 mm
   +7897 ms T        D/C/E/F  97  79  87  93  komut  925/1000  yon   -814 rota   -810 hata   -4  rota 13313 mm
   +7910 ms T        D/C/E/F  94  78  87  92  komut  940/1000  yon   -814 rota   -810 hata   -4  rota 13303 mm
   +7923 ms T        D/C/E/F  95  78  85  92  komut  971/1000  yon   -814 rota   -810 hata   -4  rota 13293 mm
   +7934 ms T        D/C/E/F  95  78  77  72  komut 1000/ 866  yon   -814 rota   -810 hata   -4  rota 13282 mm
   +7947 ms T        D/C/E/F  96  80  67  63  komut 1000/ 714  yon   -814 rota   -810 hata   -4  rota 13272 mm
   +7957 ms T        D/C/E/F  93  80  43  66  komut 1000/ 619  yon   -814 rota   -810 hata   -4  rota 13264 mm
   +7970 ms T        D/C/E/F  93  80  20  66  komut 1000/ 496  yon   -814 rota   -810 hata   -4  rota 13253 mm
   +7982 ms T        D/C/E/F  94  81   0  91  komut 1000/ 582  yon   -814 rota   -811 hata   -4  rota 13241 mm
   +7995 ms T        D/C/E/F  92  80  10  90  komut 1000/ 742  yon   -814 rota   -811 hata   -3  rota 13232 mm
   +8019 ms T        D/C/E/F  89  79  36  54  komut 1000/ 496  yon   -815 rota   -813 hata   -2  rota 13224 mm
   +8024 ms SAG_BAS  D/C/E/F  91  81  83   0  komut 1000/-800  yon   -816 rota   -815 hata   -1  rota 13216 mm
   +8034 ms SAG      D/C/E/F  92  85  88  39  komut 1000/-800  yon   -817 rota   -817 hata   -0  rota 13211 mm
   +8045 ms SAG      D/C/E/F  90  84  86  81  komut 1000/-800  yon   -818 rota   -817 hata   -0  rota 13208 mm
   +8055 ms SAG      D/C/E/F  89  84  88  92  komut 1000/-800  yon   -819 rota   -818 hata   -1  rota 13206 mm
   +8066 ms SAG      D/C/E/F  64  86  88  91  komut 1000/-800  yon   -820 rota   -820 hata   -0  rota 13202 mm
   +8078 ms SAG      D/C/E/F  78  88  92  97  komut 1000/   0  yon   -822 rota   -822 hata   -0  rota 13195 mm
   +8089 ms SAG      D/C/E/F  99  91  93  96  komut 1000/   0  yon   -825 rota   -825 hata   -0  rota 13192 mm
   +8100 ms SAG      D/C/E/F  96  92  94  99  komut 1000/   0  yon   -827 rota   -827 hata   -0  rota 13186 mm
   +8111 ms SAG      D/C/E/F  99  92  94  98  komut 1000/   0  yon   -830 rota   -830 hata   -0  rota 13183 mm
   +8122 ms SAG      D/C/E/F 100  93  91  91  komut 1000/   0  yon   -833 rota   -833 hata   -0  rota 13177 mm
   +8133 ms SAG      D/C/E/F  96  97  94  98  komut 1000/   0  yon   -836 rota   -835 hata   -1  rota 13172 mm
   +8145 ms SAG      D/C/E/F  94  95  94  97  komut 1000/   0  yon   -839 rota   -837 hata   -1  rota 13168 mm
   +8156 ms SAG      D/C/E/F  94  95  99  96  komut 1000/   0  yon   -842 rota   -840 hata   -1  rota 13164 mm
   +8167 ms SAG      D/C/E/F  92  97 100  96  komut 1000/   0  yon   -845 rota   -843 hata   -2  rota 13157 mm
   +8178 ms SAG      D/C/E/F  93  95 100  91  komut 1000/   0  yon   -848 rota   -846 hata   -2  rota 13154 mm
   +8189 ms SAG      D/C/E/F  91  96 100 100  komut 1000/   0  yon   -851 rota   -849 hata   -2  rota 13148 mm
   +8201 ms SAG      D/C/E/F  91  96 100  92  komut 1000/   0  yon   -854 rota   -854 hata   -0  rota 13140 mm
   +8212 ms SAG      D/C/E/F  93  94 100  99  komut 1000/   0  yon   -858 rota   -858 hata   +0  rota 13132 mm
   +8223 ms SAG      D/C/E/F  93  93  99  90  komut 1000/   0  yon   -861 rota   -861 hata   -0  rota 13128 mm
   +8234 ms SAG      D/C/E/F  92  94 100  73  komut 1000/   0  yon   -864 rota   -863 hata   -1  rota 13125 mm
   +8245 ms SAG      D/C/E/F  93  94  98  32  komut 1000/   0  yon   -868 rota   -865 hata   -3  rota 13121 mm
   +8256 ms SAG      D/C/E/F  91  93 100   0  komut 1000/   0  yon   -871 rota   -869 hata   -2  rota 13112 mm
   +8266 ms SAG      D/C/E/F  93  93 100   3  komut 1000/ 600  yon   -874 rota   -873 hata   -1  rota 13106 mm
   +8276 ms SAG      D/C/E/F  88  91  98  42  komut 1000/ 600  yon   -878 rota   -877 hata   -1  rota 13100 mm
   +8287 ms SAG      D/C/E/F  87  90  96  83  komut 1000/ 600  yon   -881 rota   -880 hata   -1  rota 13094 mm
   +8297 ms SAG      D/C/E/F  89  89  95  92  komut 1000/ 600  yon   -884 rota   -882 hata   -1  rota 13090 mm
   +8307 ms SAG      D/C/E/F  91  88  71  91  komut 1000/ 600  yon   -887 rota   -885 hata   -2  rota 13084 mm
   +8312 ms SAG      D/C/E/F  91  86  29  92  komut 1000/ 600  yon   -888 rota   -886 hata   -2  rota 13083 mm
   +8323 ms SAG_BIT  D/C/E/F  90  84   1  87  komut 1000/ 961  yon   -890 rota   -889 hata   -1  rota 13075 mm
   +8333 ms T        D/C/E/F  89  82   0  85  komut 1000/ 859  yon   -893 rota   -892 hata   -1  rota 13070 mm
   +8346 ms T        D/C/E/F  93  83  11  85  komut 1000/ 931  yon   -895 rota   -894 hata   -1  rota 13064 mm
   +8357 ms T        D/C/E/F  90  82  44  88  komut  940/1000  yon   -896 rota   -896 hata   -0  rota 13057 mm
   +8369 ms T        D/C/E/F  90  81  60  89  komut  910/1000  yon   -898 rota   -898 hata   -0  rota 13049 mm
   +8381 ms T        D/C/E/F  98  82  71  87  komut  906/1000  yon   -899 rota   -899 hata   -0  rota 13041 mm
   +8394 ms T        D/C/E/F 100  82  77  90  komut  880/1000  yon   -900 rota   -900 hata   -0  rota 13032 mm
   +8407 ms T        D/C/E/F  98  80  80  89  komut  952/1000  yon   -900 rota   -900 hata   -1  rota 13021 mm
   +8419 ms T        D/C/E/F 100  82  81  87  komut  977/1000  yon   -901 rota   -900 hata   -1  rota 13014 mm
   +8431 ms T        D/C/E/F 100  83  80  90  komut  999/1000  yon   -901 rota   -900 hata   -1  rota 13007 mm
   +8443 ms T        D/C/E/F  97  82  74  86  komut 1000/ 959  yon   -901 rota   -900 hata   -1  rota 12996 mm
   +8456 ms T        D/C/E/F  99  83  71  86  komut 1000/ 924  yon   -901 rota   -900 hata   -1  rota 12988 mm
   +8468 ms T        D/C/E/F  97  82  65  90  komut 1000/ 924  yon   -901 rota   -900 hata   -1  rota 12976 mm
   +8480 ms T        D/C/E/F  95  83  58  87  komut 1000/ 876  yon   -901 rota   -900 hata   -0  rota 12968 mm
   +8491 ms T        D/C/E/F  93  85  40  90  komut 1000/ 801  yon   -901 rota   -900 hata   -0  rota 12968 mm
   +8504 ms T        D/C/E/F  94  85  31  89  komut 1000/ 774  yon   -901 rota   -901 hata   -0  rota 12964 mm
   +8514 ms T        D/C/E/F  94  86  22  85  komut 1000/ 736  yon   -901 rota   -901 hata   +0  rota 12960 mm
   +8526 ms T        D/C/E/F  93  86  12  88  komut 1000/ 707  yon   -902 rota   -901 hata   -0  rota 12960 mm
   +8539 ms T        D/C/E/F  90  85   0  62  komut 1000/ 343  yon   -902 rota   -901 hata   -1  rota 12960 mm
   +8553 ms T        D/C/E/F  88  84   0  60  komut 1000/ 366  yon   -903 rota   -903 hata   +0  rota 12952 mm
   +8565 ms T        D/C/E/F  90  85   2  79  komut 1000/ 600  yon   -903 rota   -903 hata   -0  rota 12952 mm
   +8575 ms T        D/C/E/F  87  81  16  88  komut 1000/ 846  yon   -904 rota   -903 hata   -0  rota 12951 mm
   +8588 ms T        D/C/E/F  87  85  61  67  komut 1000/ 760  yon   -905 rota   -905 hata   +1  rota 12944 mm
   +8600 ms SAG_BAS  D/C/E/F  91  92  85   5  komut 1000/-800  yon   -906 rota   -906 hata   +0  rota 12942 mm
   +8610 ms SAG      D/C/E/F  89  92  90   0  komut 1000/-800  yon   -907 rota   -909 hata   +1  rota 12936 mm
   +8621 ms SAG      D/C/E/F  90  91  93  19  komut 1000/-800  yon   -909 rota   -909 hata   +1  rota 12934 mm
   +8631 ms SAG      D/C/E/F  93  93  93  53  komut 1000/-800  yon   -910 rota   -912 hata   +2  rota 12929 mm
   +8641 ms SAG      D/C/E/F  93  92  96  79  komut 1000/-800  yon   -912 rota   -914 hata   +2  rota 12924 mm
   +8653 ms SAG      D/C/E/F  96  92  97  87  komut 1000/   0  yon   -914 rota   -916 hata   +2  rota 12921 mm
   +8663 ms SAG      D/C/E/F  99  93 100  89  komut 1000/   0  yon   -916 rota   -918 hata   +2  rota 12917 mm
   +8673 ms SAG      D/C/E/F  96  94  99  94  komut 1000/   0  yon   -919 rota   -920 hata   +1  rota 12913 mm
   +8685 ms SAG      D/C/E/F 100  92  99  87  komut 1000/   0  yon   -921 rota   -922 hata   +1  rota 12910 mm
   +8695 ms SAG      D/C/E/F  89  94 100  96  komut 1000/   0  yon   -924 rota   -925 hata   +1  rota 12905 mm
   +8709 ms SAG      D/C/E/F  93  95  99  89  komut 1000/   0  yon   -927 rota   -928 hata   +1  rota 12898 mm
   +8720 ms SAG      D/C/E/F  91  94 100  91  komut 1000/   0  yon   -930 rota   -931 hata   +1  rota 12895 mm
   +8730 ms SAG      D/C/E/F  93  95 100  94  komut 1000/   0  yon   -933 rota   -933 hata   +1  rota 12891 mm
   +8742 ms SAG      D/C/E/F  93  92  94  90  komut 1000/   0  yon   -936 rota   -936 hata   +1  rota 12885 mm
   +8753 ms SAG      D/C/E/F  93  93 100  95  komut 1000/   0  yon   -939 rota   -940 hata   +1  rota 12880 mm
   +8763 ms SAG      D/C/E/F  94  94  98  85  komut 1000/   0  yon   -942 rota   -942 hata   +1  rota 12877 mm
   +8774 ms SAG      D/C/E/F  88  91  97  84  komut 1000/   0  yon   -944 rota   -944 hata   -0  rota 12872 mm
   +8785 ms SAG      D/C/E/F  96  93  98  57  komut 1000/   0  yon   -948 rota   -947 hata   -0  rota 12869 mm
   +8797 ms SAG      D/C/E/F  92  90 100  32  komut 1000/   0  yon   -951 rota   -949 hata   -1  rota 12862 mm
   +8807 ms SAG      D/C/E/F  92  89  95   2  komut 1000/   0  yon   -954 rota   -952 hata   -2  rota 12859 mm
   +8819 ms SAG      D/C/E/F  92  86  93   0  komut 1000/   0  yon   -957 rota   -956 hata   -2  rota 12852 mm
   +8842 ms SAG      D/C/E/F  93  85  90  89  komut 1000/   0  yon   -959 rota   -960 hata   +0  rota 12844 mm
   +8854 ms SAG      D/C/E/F  92  83  83  89  komut 1000/   0  yon   -968 rota   -967 hata   -1  rota 12832 mm
   +8859 ms SAG      D/C/E/F  87  80  45  89  komut 1000/   0  yon   -969 rota   -968 hata   -2  rota 12830 mm
   +8869 ms SAG_BIT  D/C/E/F  88  80  10  88  komut  180/1000  yon   -973 rota   -971 hata   -2  rota 12826 mm
   +8880 ms T        D/C/E/F  89  81   0  89  komut  180/1000  yon   -976 rota   -972 hata   -4  rota 12820 mm
   +8890 ms T        D/C/E/F  88  81   3  90  komut  180/1000  yon   -979 rota   -975 hata   -4  rota 12817 mm
   +8900 ms T        D/C/E/F  89  79  38  89  komut  827/1000  yon   -981 rota   -977 hata   -5  rota 12815 mm
   +8913 ms T        D/C/E/F  90  72  81  87  komut  704/1000  yon   -984 rota   -980 hata   -4  rota 12808 mm
   +8925 ms T        D/C/E/F  99  57  82  84  komut  749/1000  yon   -985 rota   -982 hata   -3  rota 12803 mm
   +8939 ms T        D/C/E/F  99  35  84  85  komut  726/1000  yon   -985 rota   -983 hata   -2  rota 12800 mm
   +8950 ms T        D/C/E/F 100  35  83  87  komut  792/1000  yon   -986 rota   -983 hata   -2  rota 12800 mm
   +8962 ms T        D/C/E/F 100  42  83  87  komut  898/1000  yon   -985 rota   -983 hata   -2  rota 12800 mm
   +8975 ms T        D/C/E/F  92  57  81  87  komut 1000/ 957  yon   -984 rota   -983 hata   -1  rota 12800 mm
   +8988 ms T        D/C/E/F  99  80  79  87  komut 1000/ 882  yon   -984 rota   -983 hata   -1  rota 12800 mm
   +9000 ms T        D/C/E/F  95  80  54  88  komut 1000/ 824  yon   -983 rota   -983 hata   +0  rota 12800 mm
   +9012 ms T        D/C/E/F  98  82  36  87  komut 1000/ 753  yon   -983 rota   -983 hata   +0  rota 12800 mm
   +9024 ms T        D/C/E/F  94  83  24  89  komut 1000/ 688  yon   -983 rota   -983 hata   +0  rota 12800 mm
   +9036 ms T        D/C/E/F  95  86  15  90  komut 1000/ 690  yon   -983 rota   -983 hata   -0  rota 12800 mm
   +9049 ms T        D/C/E/F  94  87   1  89  komut 1000/ 636  yon   -983 rota   -983 hata   -0  rota 12800 mm
   +9060 ms T        D/C/E/F  93  90   0  90  komut 1000/ 630  yon   -984 rota   -983 hata   -1  rota 12800 mm
   +9070 ms T        D/C/E/F  93  89   0  89  komut 1000/ 673  yon   -984 rota   -983 hata   -1  rota 12800 mm
   +9083 ms T        D/C/E/F  92  91   0  90  komut 1000/ 674  yon   -984 rota   -984 hata   -1  rota 12797 mm
   +9095 ms T        D/C/E/F  94  93   0  90  komut 1000/ 677  yon   -985 rota   -986 hata   +0  rota 12792 mm
   +9106 ms T        D/C/E/F  95  92   0  88  komut 1000/ 691  yon   -986 rota   -986 hata   -0  rota 12792 mm
   +9119 ms T        D/C/E/F  96  94   0  88  komut 1000/ 700  yon   -987 rota   -986 hata   -0  rota 12789 mm
   +9130 ms T        D/C/E/F  95  95   0  89  komut 1000/ 702  yon   -988 rota   -987 hata   -0  rota 12784 mm
   +9143 ms T        D/C/E/F  97  94   3  88  komut 1000/ 736  yon   -989 rota   -988 hata   -0  rota 12780 mm
   +9154 ms T        D/C/E/F  94  93   8  90  komut 1000/ 773  yon   -990 rota   -989 hata   -0  rota 12773 mm
   +9166 ms T        D/C/E/F  92  91  18  90  komut 1000/ 849  yon   -991 rota   -990 hata   -1  rota 12763 mm
   +9177 ms T        D/C/E/F  92  92  28  88  komut 1000/ 877  yon   -992 rota   -990 hata   -2  rota 12755 mm
   +9190 ms T        D/C/E/F  92  91  40  90  komut 1000/ 950  yon   -993 rota   -990 hata   -3  rota 12752 mm
   +9202 ms T        D/C/E/F  92  90  75  88  komut  842/1000  yon   -994 rota   -990 hata   -4  rota 12752 mm
   +9214 ms T        D/C/E/F  93  87  87  88  komut  871/1000  yon   -995 rota   -990 hata   -5  rota 12752 mm
   +9225 ms T        D/C/E/F  95  81  90  86  komut  885/1000  yon   -996 rota   -990 hata   -6  rota 12750 mm
   +9239 ms T        D/C/E/F  96  71  92  86  komut  860/1000  yon   -996 rota   -990 hata   -6  rota 12742 mm
   +9251 ms T        D/C/E/F  94  55  92  85  komut  810/1000  yon   -997 rota   -990 hata   -7  rota 12731 mm
   +9263 ms T        D/C/E/F  92  51  92  85  komut  803/1000  yon   -997 rota   -990 hata   -7  rota 12724 mm
   +9274 ms T        D/C/E/F  94  50  91  89  komut  827/1000  yon   -997 rota   -990 hata   -7  rota 12716 mm
   +9284 ms T        D/C/E/F  92  48  90  88  komut  840/1000  yon   -996 rota   -990 hata   -7  rota 12709 mm
   +9296 ms T        D/C/E/F  92  47  88  87  komut  840/1000  yon   -996 rota   -990 hata   -6  rota 12698 mm
   +9309 ms T        D/C/E/F  93  48  88  88  komut  855/1000  yon   -996 rota   -990 hata   -6  rota 12690 mm
   +9322 ms T        D/C/E/F  93  50  86  85  komut  903/1000  yon   -996 rota   -990 hata   -6  rota 12678 mm
   +9334 ms T        D/C/E/F  93  56  85  85  komut  949/1000  yon   -995 rota   -990 hata   -6  rota 12671 mm
   +9347 ms T        D/C/E/F  92  63  83  86  komut  991/1000  yon   -995 rota   -990 hata   -5  rota 12659 mm
   +9358 ms T        D/C/E/F  92  67  83  86  komut 1000/ 995  yon   -994 rota   -990 hata   -5  rota 12651 mm
   +9371 ms T        D/C/E/F  89  76  81  86  komut 1000/ 894  yon   -994 rota   -990 hata   -4  rota 12639 mm
   +9384 ms T        D/C/E/F  91  78  75  86  komut 1000/ 919  yon   -993 rota   -990 hata   -4  rota 12631 mm
   +9395 ms T        D/C/E/F  92  78  66  84  komut 1000/ 877  yon   -992 rota   -990 hata   -3  rota 12618 mm
   +9407 ms T        D/C/E/F  92  80  56  88  komut 1000/ 854  yon   -992 rota   -990 hata   -3  rota 12611 mm
   +9420 ms T        D/C/E/F  91  80  48  89  komut 1000/ 833  yon   -992 rota   -990 hata   -3  rota 12600 mm
   +9431 ms T        D/C/E/F  90  81  36  89  komut 1000/ 772  yon   -992 rota   -990 hata   -2  rota 12591 mm
   +9444 ms T        D/C/E/F  90  81  33  91  komut 1000/ 791  yon   -992 rota   -990 hata   -2  rota 12583 mm
   +9456 ms T        D/C/E/F  90  84  30  89  komut 1000/ 764  yon   -992 rota   -990 hata   -3  rota 12572 mm
   +9469 ms T        D/C/E/F  93  86  29  89  komut 1000/ 779  yon   -992 rota   -990 hata   -3  rota 12564 mm
   +9480 ms T        D/C/E/F  92  86  28  88  komut 1000/ 780  yon   -993 rota   -990 hata   -3  rota 12555 mm
   +9492 ms T        D/C/E/F  93  87  28  88  komut 1000/ 776  yon   -993 rota   -990 hata   -3  rota 12545 mm
   +9505 ms T        D/C/E/F  93  87  29  88  komut 1000/ 790  yon   -993 rota   -990 hata   -4  rota 12535 mm
   +9518 ms T        D/C/E/F  94  88  32  86  komut 1000/ 815  yon   -994 rota   -990 hata   -4  rota 12526 mm
   +9530 ms T        D/C/E/F  92  89  35  89  komut 1000/ 824  yon   -994 rota   -990 hata   -5  rota 12516 mm
   +9542 ms T        D/C/E/F  94  90  38  88  komut 1000/ 853  yon   -995 rota   -990 hata   -5  rota 12506 mm
   +9553 ms T        D/C/E/F  92  90  44  87  komut 1000/ 896  yon   -995 rota   -990 hata   -6  rota 12498 mm
   +9564 ms T        D/C/E/F  91  90  52  88  komut 1000/ 933  yon   -996 rota   -990 hata   -6  rota 12488 mm
   +9576 ms T        D/C/E/F  89  86  72  86  komut  921/1000  yon   -997 rota   -990 hata   -7  rota 12479 mm
   +9588 ms T        D/C/E/F  89  84  80  85  komut  880/1000  yon   -998 rota   -990 hata   -8  rota 12471 mm
   +9599 ms T        D/C/E/F  89  82  87  86  komut  918/1000  yon   -998 rota   -990 hata   -8  rota 12464 mm
   +9628 ms T        D/C/E/F  92  53  91  87  komut  765/1000  yon   -999 rota   -990 hata   -9  rota 12452 mm
   +9641 ms T        D/C/E/F  92  40  91  87  komut  766/1000  yon   -999 rota   -990 hata   -9  rota 12429 mm
   +9651 ms T        D/C/E/F  92  26  92  86  komut  704/1000  yon   -999 rota   -990 hata   -9  rota 12422 mm
   +9661 ms T        D/C/E/F  89   1  92  86  komut  604/1000  yon   -998 rota   -990 hata   -8  rota 12414 mm
   +9674 ms T        D/C/E/F  91   1  93  86  komut  635/1000  yon   -998 rota   -990 hata   -8  rota 12406 mm
   +9687 ms T        D/C/E/F  88  16  93  86  komut  756/1000  yon   -998 rota   -990 hata   -8  rota 12395 mm
   +9700 ms T        D/C/E/F  62  40  94  86  komut  570/1000  yon   -997 rota   -990 hata   -7  rota 12384 mm
   +9709 ms SOL_BAS  D/C/E/F  24  67  94  88  komut -800/1000  yon   -996 rota   -990 hata   -7  rota 12380 mm
   +9719 ms SOL      D/C/E/F   0  86  94  87  komut -800/1000  yon   -995 rota   -989 hata   -6  rota 12368 mm
   +9729 ms SOL      D/C/E/F   3  87  93  87  komut -800/1000  yon   -994 rota   -989 hata   -6  rota 12364 mm
   +9741 ms SOL      D/C/E/F  31  84  93  90  komut -800/1000  yon   -993 rota   -988 hata   -5  rota 12356 mm
   +9751 ms SOL      D/C/E/F  61  85  91  86  komut -800/1000  yon   -991 rota   -987 hata   -5  rota 12351 mm
   +9761 ms SOL      D/C/E/F  86  85  91  87  komut    0/1000  yon   -990 rota   -986 hata   -4  rota 12348 mm
   +9772 ms SOL      D/C/E/F  97  87  90  88  komut    0/1000  yon   -988 rota   -985 hata   -3  rota 12344 mm
   +9782 ms SOL      D/C/E/F  96  87  92  87  komut    0/1000  yon   -985 rota   -983 hata   -2  rota 12339 mm
   +9792 ms SOL      D/C/E/F  91  83  90  85  komut    0/1000  yon   -983 rota   -981 hata   -2  rota 12335 mm
   +9804 ms SOL      D/C/E/F 100  84  88  87  komut    0/1000  yon   -980 rota   -978 hata   -2  rota 12328 mm
   +9816 ms SOL      D/C/E/F  96  84  87  88  komut    0/1000  yon   -976 rota   -976 hata   -1  rota 12324 mm
   +9826 ms SOL      D/C/E/F  91  81  86  86  komut    0/1000  yon   -974 rota   -974 hata   +0  rota 12320 mm
   +9838 ms SOL      D/C/E/F 100  84  87  87  komut    0/1000  yon   -971 rota   -972 hata   +0  rota 12315 mm
   +9850 ms SOL      D/C/E/F  92  81  84  91  komut    0/1000  yon   -967 rota   -968 hata   +1  rota 12310 mm
   +9861 ms SOL      D/C/E/F 100  86  84  90  komut    0/1000  yon   -964 rota   -966 hata   +2  rota 12305 mm
   +9872 ms SOL      D/C/E/F  88  84  85  89  komut    0/1000  yon   -961 rota   -962 hata   +1  rota 12298 mm
   +9883 ms SOL      D/C/E/F  88  84  85  85  komut    0/1000  yon   -958 rota   -957 hata   -1  rota 12290 mm
   +9894 ms SOL      D/C/E/F  64  85  85  92  komut    0/1000  yon   -955 rota   -954 hata   -1  rota 12282 mm
   +9905 ms SOL      D/C/E/F  14  81  83  86  komut    0/1000  yon   -952 rota   -951 hata   -0  rota 12279 mm
   +9918 ms SOL      D/C/E/F   0  82  85  88  komut    0/1000  yon   -948 rota   -948 hata   +1  rota 12274 mm
   +9930 ms SOL      D/C/E/F   3  84  85  87  komut    0/1000  yon   -944 rota   -945 hata   +1  rota 12268 mm
   +9941 ms SOL      D/C/E/F  32  83  83  89  komut    0/1000  yon   -941 rota   -943 hata   +2  rota 12263 mm
   +9952 ms SOL      D/C/E/F  67  78  82  85  komut    0/1000  yon   -937 rota   -940 hata   +3  rota 12259 mm
   +9957 ms SOL      D/C/E/F  92  55  82  84  komut    0/1000  yon   -936 rota   -939 hata   +3  rota 12257 mm
   +9968 ms SOL_BIT  D/C/E/F  87  27  78  81  komut 1000/ 180  yon   -932 rota   -936 hata   +4  rota 12251 mm
   +9979 ms T        D/C/E/F  85   3  79  81  komut 1000/ 180  yon   -929 rota   -933 hata   +4  rota 12247 mm
   +9992 ms T        D/C/E/F  89   0  84  82  komut 1000/ 180  yon   -925 rota   -930 hata   +5  rota 12244 mm
  +10004 ms T        D/C/E/F  92  38  83  84  komut 1000/ 830  yon   -922 rota   -927 hata   +5  rota 12238 mm
  +10017 ms T        D/C/E/F  88  62  85  89  komut 1000/ 902  yon   -921 rota   -924 hata   +3  rota 12232 mm
  +10029 ms T        D/C/E/F  87  73  83  87  komut 1000/ 936  yon   -920 rota   -920 hata   +1  rota 12226 mm
  +10041 ms T        D/C/E/F  85  77  83  86  komut 1000/ 986  yon   -919 rota   -919 hata   +0  rota 12224 mm
  +10054 ms T        D/C/E/F  91  69  87  85  komut  874/1000  yon   -919 rota   -919 hata   +0  rota 12224 mm
  +10064 ms T        D/C/E/F  88  69  87  91  komut  847/1000  yon   -919 rota   -919 hata   +0  rota 12224 mm
  +10075 ms T        D/C/E/F  87  53  90  85  komut  817/1000  yon   -919 rota   -920 hata   +0  rota 12224 mm
  +10086 ms T        D/C/E/F  93  73  92  88  komut  954/1000  yon   -919 rota   -920 hata   +0  rota 12224 mm
  +10098 ms T        D/C/E/F  94  85  93  83  komut 1000/ 942  yon   -919 rota   -919 hata   +1  rota 12224 mm
  +10111 ms T        D/C/E/F  95  89  93  84  komut 1000/ 916  yon   -918 rota   -919 hata   +1  rota 12224 mm
  +10124 ms T        D/C/E/F  97  90  93  85  komut 1000/ 965  yon   -918 rota   -919 hata   +1  rota 12224 mm
  +10135 ms T        D/C/E/F  93  91  93  84  komut 1000/ 956  yon   -918 rota   -919 hata   +2  rota 12224 mm
  +10146 ms T        D/C/E/F  99  91  96  87  komut 1000/ 965  yon   -917 rota   -917 hata   -1  rota 12219 mm
  +10156 ms T        D/C/E/F  97  74  95  87  komut  888/1000  yon   -917 rota   -915 hata   -2  rota 12216 mm
  +10168 ms T        D/C/E/F  97  19  95  88  komut  567/1000  yon   -917 rota   -915 hata   -2  rota 12216 mm
  +10181 ms T        D/C/E/F  99   7  95  89  komut  617/1000  yon   -917 rota   -915 hata   -2  rota 12216 mm
  +10191 ms T        D/C/E/F 100  27  94  86  komut  749/1000  yon   -917 rota   -915 hata   -1  rota 12216 mm
  +10203 ms T        D/C/E/F 100  36  96  86  komut  799/1000  yon   -916 rota   -915 hata   -1  rota 12216 mm
  +10216 ms T        D/C/E/F 100  39  61  89  komut 1000/ 923  yon   -916 rota   -915 hata   -1  rota 12216 mm
  +10226 ms T        D/C/E/F 100  57  59  93  komut 1000/ 872  yon   -916 rota   -915 hata   -0  rota 12216 mm
  +10238 ms T        D/C/E/F 100  61  63  79  komut 1000/ 964  yon   -915 rota   -915 hata   +0  rota 12216 mm
  +10250 ms T        D/C/E/F 100  62  77  73  komut 1000/ 992  yon   -915 rota   -915 hata   +0  rota 12216 mm
  +10263 ms T        D/C/E/F 100  62  77  73  komut 1000/ 954  yon   -916 rota   -915 hata   -0  rota 12216 mm
  +10276 ms T        D/C/E/F  85  60  80  82  komut  892/1000  yon   -916 rota   -915 hata   -1  rota 12216 mm
  +10287 ms T        D/C/E/F  81  61  76  78  komut  968/1000  yon   -916 rota   -915 hata   -1  rota 12216 mm
  +10299 ms T        D/C/E/F  63  44  65  66  komut  891/1000  yon   -915 rota   -915 hata   +0  rota 12216 mm
  +10312 ms T        D/C/E/F  64  33  55  52  komut 1000/ 956  yon   -914 rota   -915 hata   +1  rota 12216 mm
  +10324 ms T        D/C/E/F  55  23  38  41  komut 1000/ 912  yon   -913 rota   -913 hata   -1  rota 12211 mm
  +10338 ms T        D/C/E/F  36  21  22  33  komut 1000/ 998  yon   -913 rota   -912 hata   -1  rota 12208 mm
  +10346 ms SOL_BAS  D/C/E/F  26  15  12  38  komut -800/1000  yon   -913 rota   -912 hata   -1  rota 12208 mm
  +10351 ms SOL_BIT  D/C/E/F  26  13  12  38  komut 1000/1000  yon   -913 rota   -912 hata   -1  rota 12208 mm
  +10362 ms T        D/C/E/F  17   9  19  61  komut  427/1000  yon   -912 rota   -912 hata   -1  rota 12208 mm
  +10374 ms T        D/C/E/F   7  10  31  52  komut  347/1000  yon   -912 rota   -912 hata   -0  rota 12208 mm
  +10387 ms T        D/C/E/F   4  13  51  66  komut   74/1000  yon   -912 rota   -911 hata   -1  rota 12205 mm
  +10400 ms T        D/C/E/F   1  12  43  70  komut    9/1000  yon   -910 rota   -908 hata   -3  rota 12197 mm
  +10410 ms T        D/C/E/F   0  11  30  74  komut   52/1000  yon   -910 rota   -907 hata   -3  rota 12195 mm
  +10422 ms T        D/C/E/F   0   8  16  84  komut   -5/1000  yon   -908 rota   -906 hata   -3  rota 12189 mm
  +10447 ms T        D/C/E/F   0   0   3 100  komut   37/1000  yon   -906 rota   -904 hata   -2  rota 12179 mm
  +10459 ms T        D/C/E/F   0   0   1  90  komut   15/1000  yon   -903 rota   -902 hata   -1  rota 12175 mm
  +10471 ms T        D/C/E/F   0   3   4  84  komut   15/1000  yon   -901 rota   -902 hata   +1  rota 12172 mm
  +10483 ms T        D/C/E/F   0  20   9  92  komut   86/1000  yon   -899 rota   -901 hata   +2  rota 12169 mm
  +10491 ms DUR      D/C/E/F   0  40  16 100  komut    0/   0  yon   -897 rota   -900 hata   +3  rota 12166 mm
```

## Kavsaklar
- eleman 13 X, 3.0 sn: K algisi yok, donus -, yon degisimi +2 -> duz gecti
- eleman 17 X, 5.5 sn: K algisi yok, donus -, yon degisimi -9 -> duz gecti
- eleman 23 X, 9.5 sn: K algisi yok, donus -, yon degisimi +5 -> duz gecti
- eleman 27 X, 11.8 sn: K algisi yok, donus [('SOL', 0)], yon degisimi +1 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  765 | 12.0 /  3.5 |  5.5 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  775 |  4.9 /  1.4 |  8.0 | 4 |  93% | 0
13 X     -> 14 R90S  |  288 |  805 |  2.2 /  0.8 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  660 | 21.1 /  7.4 |  6.0 | 1 |  86% | 1
18 L90S  -> 19 R90S  |  340 |  714 | 13.9 /  4.9 |  5.8 | 1 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  766 |  8.3 /  2.5 |  3.0 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  741 | 11.5 /  3.6 |  6.3 | 2 |  95% | 1
23 X     -> 24 R90C  |  280 |  774 |  1.5 /  0.5 |  0.0 | 0 |  89% | 1
27 X     -> 28 R90S  |  344 |  811 |  2.6 /  0.9 |  0.0 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  738 |  9.6 /  2.8 |  0.0 | 4 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  634 | 13.6 /  4.5 |  6.4 | 0 |  67% | 1
31 R90S  -> 32 L90S  |  316 |  645 | 12.6 /  4.5 |  7.6 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  782 |  3.4 /  1.1 | 10.3 | 2 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  783 |  8.6 /  2.3 |  2.1 | 1 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  571 | 11.7 /  3.1 | 15.0 | 1 |  81% | 0
 3 L60S  ->  4 R60S  |  396 |  788 |  7.0 /  2.4 |  4.2 | 1 | 100% | 0
 7 R90C  ->  8 L90C  |  428 |  625 | 15.4 /  3.7 |  6.4 | 0 |  57% | 1
 9 L90C  -> 10 R90C  |  432 |  836 |  2.1 /  0.7 |  0.0 | 3 |  97% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.08 | SAG |  -62 |  254 | 11 R90C (+9) | kose | 94/90/93/29
  2.21 | SAG |  -83 |  367 | 12 R90S (-39) | kose | 91/76/0/0
  3.40 | SAG |  -95 |  440 | 14 R90S (-52) | kose | 91/89/44/0
  4.08 | SAG |  -84 |  387 | 15 R90S (-45) | kose | 95/43/42/0
  4.71 | SAG |  -96 |  443 | 16 R90S (-63) | kose | 88/90/26/1
  5.38 | SOL |   +2 |   18 | 16 R90S (+213) | ters_kipirti | 19/27/92/86
  5.82 | SOL |  +91 |  397 | 18 L90S (-34) | kose | 0/44/83/88
  6.58 | SAG |  -85 |  371 | 19 R90S (-41) | kose | 93/60/44/0
  7.52 | SAG |  -70 |  300 | 20 R90C (-24) | kose | 100/95/92/0
  8.04 | SAG |  -64 |  261 | 21 R90C (-12) | kose | 87/91/86/29
  8.62 | SOL |  +70 |  295 | 22 L90C (-16) | kose | 11/64/97/86
  9.23 | SOL |   +0 |    5 | 22 L90C (+337) | kose | 16/69/83/44
  9.75 | SAG |  -55 |  238 | 24 R90C (-75) | kose | 93/84/67/26
 10.23 | SAG |  -51 |  278 | 24 R90C (+128) | kose | 94/81/69/17
 10.64 | SAG |  -39 |  202 | 25 R90C (+84) | kose | 93/80/86/18
 11.14 | SAG |  -79 |  348 | 26 R90C (-22) | kose | 99/83/83/3
 11.84 | SOL |   +0 |   11 | 27 X (-45) | kavsakta | 6/60/92/82
 12.28 | SAG |  -98 |  430 | 28 R90S (-40) | kose | 91/89/75/7
 13.03 | SAG |  -50 |  283 | 29 R45S (+8) | kose | 91/80/45/21
 13.71 | SOL | +102 |  433 | 30 L90S (-58) | kose | 1/88/60/88
 14.40 | SAG |  -95 |  432 | 31 R90S (-135) | kose | 97/81/78/9
 15.16 | SOL |  +80 |  336 | 32 L90S (-30) | kose | 2/49/48/83
 15.88 | SAG | -140 |  569 | 33 R45S (-57) | kose | 88/80/81/13
 17.16 | SAG |  -99 |  450 | 1 R90S (-56) | kose | 96/83/73/8
 17.85 | SOL |  +92 |  380 | 2 L90S (-43) | kose | 0/33/83/87
 18.56 | SOL |  +43 |  200 | 3 L60S (-23) | kose | 29/31/88/85
 19.27 | SAG |  -57 |  261 | 4 R60S (-28) | kose | 96/83/73/7
 19.80 | SAG | -102 |  429 | 5 R90C (-13) | kose | 100/87/0/9
 20.97 | SOL |   +1 |   50 | 7 R90C (+56) | ters_kipirti | 0/89/98/90
 21.52 | SOL |   +1 |   28 | 7 R90C (+56) | ters_kipirti | 0/80/91/90
 22.04 | SAG |  -89 |  404 | 7 R90C (+56) | kose | 72/74/2/1
 22.66 | SOL |  +93 |  394 | 7 R90C (+353) | TERS | 4/44/88/85
 23.91 | SOL |  +89 |  397 | 9 L90C (-12) | kose | 12/13/59/87
 25.04 | SOL |  +86 |  402 | 10 R90C (-70) | TERS | 7/0/87/91
 26.64 | SOL |  +69 |  301 | 10 R90C (+195) | TERS | 21/75/74/81
 27.81 | SAG |  -75 |  299 | 9 L90C (+172) | TERS | 91/81/83/0
 28.38 | SAG |  -67 |  269 | 9 L90C (-102) | TERS | 91/92/85/5
 29.49 | SOL |  +64 |  259 | 7 R90C (+212) | TERS | 24/67/94/88
 30.13 | SOL |   +0 |    5 | 7 R90C (+40) | ters_kipirti | 26/15/12/38

## Numaralı dış sensör dönüşleri
İlk tur: 34 tetik, 16 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.08 | Sağ | 29 | 93 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.21 | Sağ | 0 | 0 | Keskin | sağ kare girişi |
| 3 | 3.40 | Sağ | 0 | 44 | Keskin | sağ kare 1. köşe |
| 4 | 4.08 | Sağ | 0 | 42 | Keskin | sağ kare 2. köşe |
| 5 | 4.71 | Sağ | 1 | 26 | Keskin | sağ kare 3. köşe |
| 6 | 5.38 | Sol | 19 | 27 | Keskin | sağ kare 3. köşe |
| 7 | 5.82 | Sol | 0 | 44 | Keskin | kare çıkışı |
| 8 | 6.58 | Sağ | 0 | 44 | Keskin | alt basamak |
| 9 | 7.52 | Sağ | 0 | 92 | Yay | sol alt yuvarlak köşe |
| 10 | 8.04 | Sağ | 29 | 86 | Yay | sol alt yuvarlak köşe 2 |
| 11 | 8.62 | Sol | 11 | 64 | Yay | yuvarlak kare girişi |
| 12 | 9.23 | Sol | 16 | 69 | Yay | yuvarlak kare girişi |
| 13 | 9.75 | Sağ | 26 | 67 | Yay | yuvarlak kare 1. köşe |
| 14 | 10.23 | Sağ | 17 | 69 | Yay | yuvarlak kare 1. köşe |
| 15 | 10.64 | Sağ | 18 | 86 | Yay | yuvarlak kare 2. köşe |
| 16 | 11.14 | Sağ | 3 | 83 | Yay | yuvarlak kare 3. köşe |
| 17 | 11.84 | Sol | 6 | 60 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 12.28 | Sağ | 7 | 75 | Yay | sol kenar köşesi |
| 19 | 13.03 | Sağ | 21 | 45 | Keskin | zikzak girişi |
| 20 | 13.71 | Sol | 1 | 88 | Yay | zikzak 1. köşe |
| 21 | 14.40 | Sağ | 9 | 78 | Yay | zikzak 2. köşe |
| 22 | 15.16 | Sol | 2 | 49 | Keskin | zikzak 3. köşe |
| 23 | 15.88 | Sağ | 13 | 81 | Yay | zikzak çıkışı |
| 24 | 17.16 | Sağ | 8 | 73 | Yay | üst kenar sonu köşesi |
| 25 | 17.85 | Sol | 0 | 33 | Keskin | iç basamak |
| 26 | 18.56 | Sol | 29 | 31 | Keskin | çapraz başlangıcı |
| 27 | 19.27 | Sağ | 7 | 73 | Yay | çapraz sonu |
| 28 | 19.80 | Sağ | 9 | 0 | Keskin | sağ üst yuvarlak köşe |
| 29 | 20.97 | Sol | 0 | 89 | Yay | kesikli bölümün alt köşesi |
| 30 | 21.52 | Sol | 0 | 80 | Yay | kesikli bölümün alt köşesi |
| 31 | 22.04 | Sağ | 1 | 2 | Keskin | kesikli bölümün alt köşesi |
| 32 | 22.66 | Sol | 4 | 44 | Keskin | kesikli bölümün alt köşesi |
| 33 | 23.91 | Sol | 12 | 13 | Keskin | S viraj 2 |
| 34 | 25.04 | Sol | 7 | 0 | Keskin | S viraj sonu |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.14 | Sağ | 40 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.15 | Sol | 40 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 1.01 | 1.04 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.08 | 1.08 | Sağ | 29 | altı | sağ alt yuvarlak köşe | 1.08 sn dönüş başladı (okuma 29), 62° / 254 ms |
| 1.11 | 1.14 | Sağ | 16 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.24 | 1.25 | Sağ | 14 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.29 | 1.30 | Sağ | 16 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.15 | 2.15 | Sağ | 62 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.20 | 2.20 | Sağ | 30 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.22 | 2.22 | Sağ | 23 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.50 | 2.50 | Sağ | 42 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.53 | 2.53 | Sağ | 52 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.89 | 2.91 | Sağ | 53 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.95 | 2.95 | Sol | 62 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.95 | 2.95 | Sağ | 18 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 2.97 | 2.97 | Sağ | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 2.97 | 2.97 | Sol | 63 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.39 | 3.39 | Sağ | 33 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 3.41 | 3.41 | Sağ | 31 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 3.76 | 3.77 | Sağ | 23 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.79 | 3.79 | Sağ | 23 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.08 | 4.08 | Sağ | 40 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.10 | 4.10 | Sağ | 24 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.43 | 4.43 | Sağ | 55 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.71 | 4.71 | Sağ | 45 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 4.72 | 4.72 | Sağ | 26 | altı | sağ kare 3. köşe | Yeni dönüş yok |
| 5.09 | 5.09 | Sağ | 33 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.11 | 5.11 | Sağ | 23 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.38 | 5.38 | Sol | 19 | altı | sağ kare 3. köşe | 5.38 sn dönüş başladı (okuma 19), 2° / 18 ms, keskin köşe |
| 5.39 | 5.39 | Sağ | 66 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.41 | 5.41 | Sol | 53 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.42 | 5.42 | Sağ | 51 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.81 | 5.81 | Sol | 42 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 5.83 | 5.83 | Sol | 21 | altı | kare çıkışı | Yeni dönüş yok |
| 6.14 | 6.14 | Sol | 47 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.17 | 6.17 | Sol | 62 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.59 | 6.60 | Sağ | 15 | altı | alt basamak | Yeni dönüş yok |
| 6.88 | 6.89 | Sağ | 18 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.91 | 6.91 | Sağ | 27 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.54 | 7.54 | Sağ | 39 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.74 | 7.76 | Sağ | 8 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.79 | 7.79 | Sağ | 42 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.98 | 8.00 | Sağ | 63 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.03 | 8.04 | Sağ | 29 | altı | sol alt yuvarlak köşe 2 | 8.04 sn dönüş başladı (okuma 29), 64° / 261 ms |
| 8.07 | 8.09 | Sağ | 23 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.22 | 8.23 | Sağ | 8 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.27 | 8.28 | Sağ | 20 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.58 | 8.58 | Sol | 74 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 8.61 | 8.62 | Sol | 11 | altı | yuvarlak kare girişi | 8.62 sn dönüş başladı (okuma 11), 70° / 295 ms |
| 8.64 | 8.64 | Sol | 27 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 8.88 | 8.88 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.22 | 9.24 | Sol | 16 | altı | yuvarlak kare girişi | 9.23 sn dönüş başladı (okuma 16), 0° / 5 ms |
| 9.23 | 9.24 | Sağ | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.70 | 9.70 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 9.75 | 9.75 | Sağ | 26 | altı | yuvarlak kare 1. köşe | 9.75 sn dönüş başladı (okuma 26), 55° / 238 ms |
| 9.78 | 9.80 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.83 | 9.84 | Sol | 67 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.86 | 9.89 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 9.94 | 9.95 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.21 | 10.23 | Sağ | 17 | altı | yuvarlak kare 1. köşe | 10.23 sn dönüş başladı (okuma 17), 51° / 278 ms |
| 10.27 | 10.30 | Sağ | 12 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.38 | 10.41 | Sağ | 22 | altı | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.45 | 10.46 | Sağ | 31 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.49 | 10.49 | Sol | 59 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.62 | 10.64 | Sağ | 18 | altı | yuvarlak kare 2. köşe | 10.64 sn dönüş başladı (okuma 18), 39° / 202 ms |
| 10.68 | 10.74 | Sağ | 18 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.77 | 10.79 | Sağ | 8 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.15 | 11.16 | Sağ | 8 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 11.40 | 11.41 | Sağ | 23 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.43 | 11.44 | Sağ | 17 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.83 | 11.83 | Sol | 67 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.85 | 11.85 | Sağ | 24 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.86 | 11.86 | Sol | 61 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.87 | 11.87 | Sağ | 39 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.27 | 12.27 | Sağ | 68 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.30 | 12.30 | Sağ | 62 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.64 | 12.64 | Sağ | 55 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.67 | 12.67 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.03 | 13.03 | Sağ | 21 | altı | zikzak girişi | 13.03 sn dönüş başladı (okuma 21), 50° / 283 ms, keskin köşe |
| 13.05 | 13.14 | Sağ | 13 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.07 | 13.09 | Sol | 64 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.12 | 13.15 | Sol | 69 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.21 | 13.21 | Sağ | 33 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.24 | 13.26 | Sağ | 18 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.34 | 13.35 | Sağ | 65 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.40 | 13.42 | Sağ | 67 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.64 | 13.66 | Sol | 57 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.71 | 13.71 | Sol | 59 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.74 | 13.74 | Sol | 60 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.08 | 14.08 | Sol | 52 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.11 | 14.11 | Sol | 61 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.39 | 14.40 | Sağ | 9 | altı | zikzak 2. köşe | 14.40 sn dönüş başladı (okuma 9), 95° / 432 ms, keskin köşe |
| 14.42 | 14.42 | Sağ | 57 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 14.53 | 14.55 | Sol | 59 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.76 | 14.76 | Sağ | 40 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.78 | 14.79 | Sağ | 14 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.09 | 15.12 | Sol | 61 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.16 | 15.16 | Sol | 54 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.18 | 15.18 | Sol | 56 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.43 | 15.43 | Sol | 40 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.46 | 15.46 | Sol | 57 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.78 | 15.78 | Sol | 70 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 15.86 | 15.88 | Sağ | 13 | altı | zikzak çıkışı | 15.88 sn dönüş başladı (okuma 13), 140° / 569 ms, keskin köşe |
| 15.89 | 15.91 | Sağ | 22 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.37 | 16.38 | Sağ | 14 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 16.40 | 16.40 | Sağ | 24 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.12 | 17.12 | Sağ | 73 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.16 | 17.16 | Sağ | 8 | altı | üst kenar sonu köşesi | 17.16 sn dönüş başladı (okuma 8), 99° / 450 ms, keskin köşe |
| 17.19 | 17.19 | Sağ | 48 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.54 | 17.54 | Sağ | 19 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.57 | 17.57 | Sağ | 34 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 17.84 | 17.84 | Sol | 32 | altı | iç basamak | Yeni dönüş yok |
| 17.86 | 17.86 | Sol | 31 | altı | iç basamak | Yeni dönüş yok |
| 18.19 | 18.19 | Sol | 56 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.56 | 18.56 | Sol | 29 | altı | çapraz başlangıcı | 18.56 sn dönüş başladı (okuma 29), 43° / 200 ms, keskin köşe |
| 18.59 | 18.61 | Sol | 19 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 18.67 | 18.68 | Sol | 25 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.72 | 18.75 | Sol | 25 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.25 | 19.25 | Sağ | 45 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 19.29 | 19.30 | Sağ | 30 | altı | çapraz sonu | Yeni dönüş yok |
| 19.43 | 19.43 | Sağ | 24 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.47 | 19.48 | Sağ | 31 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.79 | 19.80 | Sağ | 9 | altı | sağ üst yuvarlak köşe | 19.80 sn dönüş başladı (okuma 9), 102° / 429 ms |
| 19.82 | 19.82 | Sağ | 53 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 20.28 | 20.28 | Sol | 46 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 20.38 | 20.38 | Sağ | 72 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 20.48 | 20.52 | Sol | 65 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 20.96 | 20.96 | Sol | 43 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 20.98 | 20.99 | Sol | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.02 | 21.02 | Sağ | 40 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.05 | 21.05 | Sağ | 20 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.53 | 21.53 | Sol | 20 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.54 | 21.54 | Sağ | 39 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.57 | 21.57 | Sağ | 37 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.58 | 21.58 | Sol | 62 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.60 | 21.62 | Sağ | 57 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.03 | 22.03 | Sağ | 58 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.03 | 22.05 | Sol | 70 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.05 | 22.05 | Sağ | 14 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 22.17 | 22.17 | Sol | 22 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.20 | 22.20 | Sol | 32 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.37 | 22.37 | Sağ | 24 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.39 | 22.39 | Sağ | 25 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.65 | 22.65 | Sol | 64 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 22.68 | 22.68 | Sol | 66 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 22.99 | 22.99 | Sol | 56 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.01 | 23.01 | Sol | 48 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.27 | 23.28 | Sağ | 28 | altı | S viraj 2 | Kavşak |
| 23.28 | 23.28 | Sol | 22 | altı | S viraj 2 | Kavşak |
| 23.30 | 23.30 | Sol | 43 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.31 | 23.31 | Sağ | 50 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.34 | 23.36 | Sol | 55 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 23.91 | 23.91 | Sol | 12 | altı | S viraj 2 | 23.91 sn dönüş başladı (okuma 12), 89° / 397 ms |
| 23.93 | 23.93 | Sol | 57 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 24.24 | 24.24 | Sol | 73 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 24.26 | 24.26 | Sol | 53 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 25.03 | 25.03 | Sol | 69 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.06 | 25.06 | Sol | 48 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 25.37 | 25.38 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |
| 26.56 | 26.59 | Sol | 65 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 26.60 | 26.62 | Sağ | 71 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 26.62 | 26.64 | Sol | 21 | altı | S viraj sonu | 26.64 sn dönüş başladı (okuma 21), 69° / 301 ms |
| 26.66 | 26.66 | Sağ | 74 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 26.67 | 26.73 | Sol | 9 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 26.68 | 26.70 | Sağ | 73 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.84 | 26.86 | Sol | 16 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 26.89 | 26.90 | Sol | 22 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.09 | 27.18 | Sol | 59 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 27.72 | 27.75 | Sağ | 63 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 27.80 | 27.80 | Sağ | 54 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 27.82 | 27.82 | Sağ | 39 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 27.85 | 27.85 | Sol | 64 | üstü veya eşit | S viraj 1 ile S viraj sonu arası | Yeni dönüş yok |
| 28.02 | 28.03 | Sağ | 32 | altı | S viraj 1 sonrası | Yeni dönüş yok |
| 28.06 | 28.06 | Sağ | 42 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 28.32 | 28.34 | Sağ | 60 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 28.37 | 28.37 | Sağ | 67 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 28.40 | 28.41 | Sağ | 19 | altı | S viraj 2 | Yeni dönüş yok |
| 28.57 | 28.58 | Sağ | 32 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 29.48 | 29.49 | Sol | 24 | altı | kesikli bölümün alt köşesi | 29.49 sn dönüş başladı (okuma 24), 64° / 259 ms |
| 29.52 | 29.53 | Sol | 31 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 29.68 | 29.69 | Sol | 14 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 29.72 | 29.73 | Sol | 32 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 30.03 | 30.05 | Sağ | 73 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 30.08 | 30.14 | Sol | 17 | altı | kesikli bölümün alt köşesi | 30.13 sn dönüş başladı (okuma 26), 0° / 5 ms |
| 30.08 | 30.19 | Sağ | 33 | altı | kesikli bölüm sonrası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.3, 13 X 3.1, 14 R90S 3.5, 15 R90S 4.2, 16 R90S 4.9, 17 X 5.6, 18 L90S 5.9, 19 R90S 6.7, 20 R90C 7.6, 21 R90C 8.1, 22 L90C 8.6, 23 X 9.6, 24 R90C 9.8, 25 R90C 10.4, 26 R90C 11.2, 27 X 11.9, 28 R90S 12.4, 29 R45S 12.9, 30 L90S 13.8, 31 R90S 14.5, 32 L90S 15.2, 33 R45S 16.0, 34 R90S 16.2, 1 R90S 17.3, 2 L90S 17.9, 3 L60S 18.6, 4 R60S 19.3, 5 R90C 19.8, 6 GAP 20.2, 7 R90C 20.2, 8 L90C 22.8, 9 L90C 23.9, 10 R90C 25.2

Gorseller:
- docs/analiz/kuzeyking_hiz2yon_cw_dolu_kosu2/2026-11-28-kuzeyking-hiz2yon-cw-dolu-kosu2_kart.png
- docs/analiz/kuzeyking_hiz2yon_cw_dolu_kosu2/2026-11-28-kuzeyking-hiz2yon-cw-dolu-kosu2_donusler.png
- docs/analiz/kuzeyking_hiz2yon_cw_dolu_kosu2/2026-11-28-kuzeyking-hiz2yon-cw-dolu-kosu2_genel.png
- docs/analiz/kuzeyking_hiz2yon_cw_dolu_kosu2/2026-11-28-kuzeyking-hiz2yon-cw-dolu-kosu2_yon.png
- docs/analiz/kuzeyking_hiz2yon_cw_dolu_kosu2/2026-11-28-kuzeyking-hiz2yon-cw-dolu-kosu2_olay1.png
