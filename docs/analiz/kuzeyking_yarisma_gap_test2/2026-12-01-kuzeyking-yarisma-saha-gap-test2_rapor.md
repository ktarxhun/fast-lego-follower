# Kosu analizi: 2026-12-01-kuzeyking-yarisma-saha-gap-test2

Kaynak: YOGUN bellek kaydi (549 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 5.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 83, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 6.6 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 3344 / 14096 mm ilerledi).
Son durum: DUR. Donus 7 (kose 2, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 0, TERS 3), donuslerde toplam 2.6 sn. Ani teker komut degisimi 26 (4.4/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (2.18 - 5.95 sn)
Yer: rota 1049 mm: onceki eleman 2 L90S (5 mm geride), sonraki 3 L60S (211 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1488 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -97 derece farkli
- geri girdigi yer: rota 2744 mm, eleman 6 GAP'den 140 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 1704 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SAG dondu (-238 derece, 983 ms); burada beklenen eleman 3 L60S (+58 derece)
- donusu tetikleyen okuma D/C/E/F = 80/71/80/22
- olaydan once cizgi: -68 ms robotun SOLUNDA 33 mm, -58 ms robotun SOLUNDA 34 mm, -48 ms robotun SOLUNDA 32 mm, -17 ms robotun SOLUNDA 10 mm, -10 ms robotun SOLUNDA 15 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SOL tarafindaydi ama robot SAG dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -100 ms SOL      D/C/E/F  98  69  76  89  komut    0/1000  yon    -29 rota    -32 hata   +3  rota  1017 mm
     -89 ms SOL      D/C/E/F  96  74  76  87  komut    0/1000  yon    -25 rota    -24 hata   -1  rota  1022 mm
     -79 ms SOL      D/C/E/F  92  76  75  84  komut    0/1000  yon    -22 rota    -20 hata   -3  rota  1024 mm
     -68 ms SOL      D/C/E/F   5  81  73  84  komut    0/1000  yon    -19 rota    -20 hata   +1  rota  1024 mm
     -58 ms SOL      D/C/E/F   3  82  73  84  komut    0/1000  yon    -16 rota    -16 hata   +0  rota  1027 mm
     -48 ms SOL      D/C/E/F  26  83  74  86  komut    0/1000  yon    -13 rota    -11 hata   -1  rota  1031 mm
     -38 ms SOL      D/C/E/F  84  86  76  90  komut    0/1000  yon    -10 rota     -8 hata   -2  rota  1035 mm
     -28 ms SOL      D/C/E/F 100  85  78  94  komut    0/1000  yon     -7 rota     -5 hata   -2  rota  1039 mm
     -17 ms SOL      D/C/E/F 100  69  80  93  komut    0/1000  yon     -3 rota     -3 hata   +0  rota  1043 mm
     -10 ms SOL      D/C/E/F 100  22  82  93  komut    0/1000  yon     -1 rota     -2 hata   +1  rota  1045 mm
      +0 ms SOL_BIT  D/C/E/F 100   3  81  89  komut 1000/   0  yon     +2 rota     -1 hata   +3  rota  1049 mm
     +13 ms T        D/C/E/F 100  10  81  80  komut 1000/   0  yon     +6 rota     -0 hata   +6  rota  1055 mm
     +26 ms T        D/C/E/F 100  58  77  77  komut 1000/   0  yon    +10 rota     +1 hata   +9  rota  1059 mm
     +36 ms T        D/C/E/F 100  83  39  84  komut 1000/   0  yon    +12 rota     +1 hata  +12  rota  1063 mm
     +46 ms T        D/C/E/F 100  88   5  90  komut 1000/ 280  yon    +14 rota     +1 hata  +13  rota  1064 mm
     +57 ms T        D/C/E/F  90  85  12  80  komut 1000/ 447  yon    +16 rota     +1 hata  +15  rota  1064 mm
     +69 ms T        D/C/E/F  88  85  37  76  komut 1000/ 737  yon    +17 rota     +1 hata  +16  rota  1068 mm
     +81 ms T        D/C/E/F  83  83  55  79  komut 1000/ 904  yon    +18 rota     +1 hata  +17  rota  1072 mm
     +92 ms T        D/C/E/F  86  84  68  81  komut 1000/ 991  yon    +18 rota     +1 hata  +17  rota  1077 mm
    +103 ms T        D/C/E/F  82  81  72  78  komut  955/1000  yon    +17 rota     +1 hata  +17  rota  1083 mm
    +114 ms T        D/C/E/F  74  76  72  77  komut  893/1000  yon    +17 rota     +0 hata  +17  rota  1089 mm
    +125 ms T        D/C/E/F  73  71  72  75  komut  912/1000  yon    +16 rota     +0 hata  +16  rota  1095 mm
    +136 ms T        D/C/E/F  71  69  73  77  komut  927/1000  yon    +15 rota     -0 hata  +16  rota  1101 mm
    +149 ms T        D/C/E/F  68  69  74  72  komut  962/1000  yon    +15 rota     -0 hata  +15  rota  1109 mm
    +161 ms T        D/C/E/F  70  71  76  74  komut 1000/ 989  yon    +15 rota     -0 hata  +15  rota  1117 mm
    +172 ms T        D/C/E/F  80  72  80  71  komut 1000/ 996  yon    +15 rota     -0 hata  +16  rota  1124 mm
    +184 ms T        D/C/E/F  82  73  81  60  komut 1000/ 944  yon    +15 rota     -1 hata  +16  rota  1133 mm
    +196 ms T        D/C/E/F  80  71  80  42  komut 1000/ 915  yon    +16 rota     -0 hata  +16  rota  1139 mm
    +201 ms SAG_BAS  D/C/E/F  80  71  80  22  komut 1000/-1000  yon    +16 rota     -1 hata  +16  rota  1143 mm
    +211 ms SAG      D/C/E/F  80  70  76   6  komut 1000/-1000  yon    +16 rota     -1 hata  +17  rota  1149 mm
    +221 ms SAG      D/C/E/F  82  69  74   0  komut 1000/-1000  yon    +16 rota     -1 hata  +17  rota  1156 mm
    +231 ms SAG      D/C/E/F  84  70  72   0  komut 1000/-1000  yon    +17 rota     -0 hata  +17  rota  1162 mm
    +242 ms SAG      D/C/E/F  88  71  75   0  komut 1000/   0  yon    +17 rota     -0 hata  +17  rota  1167 mm
    +252 ms SAG      D/C/E/F 100  80  81   1  komut 1000/   0  yon    +16 rota     -0 hata  +17  rota  1170 mm
    +262 ms SAG      D/C/E/F  97  74  81   4  komut 1000/   0  yon    +16 rota     -1 hata  +16  rota  1173 mm
    +273 ms SAG      D/C/E/F  90  72  77   1  komut 1000/   0  yon    +15 rota     -0 hata  +15  rota  1179 mm
    +283 ms SAG      D/C/E/F  94  77  81   0  komut 1000/   0  yon    +14 rota     -0 hata  +15  rota  1182 mm
    +293 ms SAG      D/C/E/F 100  78  84  38  komut 1000/   0  yon    +13 rota     -0 hata  +14  rota  1186 mm
    +303 ms SAG      D/C/E/F 100  76  81  73  komut 1000/   0  yon    +12 rota     -0 hata  +13  rota  1190 mm
    +313 ms SAG      D/C/E/F  92  73  76  82  komut 1000/   0  yon    +11 rota     -1 hata  +12  rota  1193 mm
    +323 ms SAG      D/C/E/F  96  73  53  83  komut 1000/   0  yon    +10 rota     -0 hata  +10  rota  1197 mm
    +347 ms SAG      D/C/E/F  96  73  16  83  komut 1000/   0  yon     +9 rota     -0 hata   +9  rota  1199 mm
    +358 ms SAG      D/C/E/F  93  48  28  86  komut 1000/   0  yon     +4 rota     -0 hata   +5  rota  1209 mm
    +369 ms SAG      D/C/E/F  92   8  61  85  komut 1000/   0  yon     +2 rota     -0 hata   +2  rota  1213 mm
    +379 ms SAG      D/C/E/F  81  16  71  85  komut 1000/   0  yon     +0 rota     -1 hata   +1  rota  1216 mm
    +389 ms SAG      D/C/E/F   4  59  72  87  komut 1000/   0  yon     -2 rota     -0 hata   -2  rota  1220 mm
    +399 ms SAG      D/C/E/F  24  78  72  88  komut 1000/   0  yon     -4 rota     -0 hata   -4  rota  1223 mm
    +409 ms SAG      D/C/E/F  83  81  73  89  komut 1000/   0  yon     -6 rota     -1 hata   -6  rota  1226 mm
    +419 ms SAG      D/C/E/F  94  80  76  91  komut 1000/   0  yon     -8 rota     -0 hata   -8  rota  1230 mm
    +430 ms SAG      D/C/E/F  96  80  77  91  komut 1000/   0  yon    -11 rota     -1 hata  -11  rota  1233 mm
    +441 ms SAG      D/C/E/F  94  79  82  91  komut 1000/   0  yon    -14 rota     -0 hata  -14  rota  1237 mm
    +451 ms SAG      D/C/E/F  93  78  82  90  komut 1000/   0  yon    -16 rota     -1 hata  -16  rota  1240 mm
    +461 ms SAG      D/C/E/F  92  78  82  89  komut 1000/   0  yon    -19 rota     -1 hata  -18  rota  1244 mm
    +471 ms SAG      D/C/E/F  89  77  78  88  komut 1000/   0  yon    -22 rota     -0 hata  -21  rota  1248 mm
    +481 ms SAG      D/C/E/F  89  78  78  86  komut 1000/   0  yon    -24 rota     -0 hata  -24  rota  1251 mm
    +491 ms SAG      D/C/E/F  88  79  81  87  komut 1000/   0  yon    -27 rota     +1 hata  -28  rota  1255 mm
    +501 ms SAG      D/C/E/F  89  80  83  89  komut 1000/   0  yon    -30 rota     -3 hata  -26  rota  1317 mm
    +511 ms SAG      D/C/E/F  89  80  83  89  komut 1000/   0  yon    -32 rota    -11 hata  -22  rota  1439 mm
    +522 ms SAG      D/C/E/F  90  80  85  87  komut 1000/   0  yon    -35  (ROTADAN KOPUK)
    +533 ms SAG      D/C/E/F  95  84  85  91  komut 1000/   0  yon    -39  (ROTADAN KOPUK)
    +544 ms SAG      D/C/E/F  96  85  86  96  komut 1000/   0  yon    -42  (ROTADAN KOPUK)
    +554 ms SAG      D/C/E/F  97  87  87  98  komut 1000/   0  yon    -45  (ROTADAN KOPUK)
    +565 ms SAG      D/C/E/F  98  87  88  99  komut 1000/   0  yon    -48  (ROTADAN KOPUK)
    +575 ms SAG      D/C/E/F  98  85  87 100  komut 1000/   0  yon    -51  (ROTADAN KOPUK)
    +585 ms SAG      D/C/E/F  99  87  92 100  komut 1000/   0  yon    -54  (ROTADAN KOPUK)
    +595 ms SAG      D/C/E/F  99  88  96 100  komut 1000/   0  yon    -56  (ROTADAN KOPUK)
    +605 ms SAG      D/C/E/F  95  84  96 100  komut 1000/   0  yon    -59  (ROTADAN KOPUK)
    +615 ms SAG      D/C/E/F  93  86  93 100  komut 1000/   0  yon    -62  (ROTADAN KOPUK)
    +625 ms SAG      D/C/E/F  90  86  94 100  komut 1000/   0  yon    -65 rota    -91 hata  +26  rota  2720 mm
    +635 ms SAG      D/C/E/F  94  86  96 100  komut 1000/   0  yon    -68 rota    -91 hata  +24  rota  2723 mm
    +645 ms SAG      D/C/E/F  98  84  96 100  komut 1000/   0  yon    -71 rota    -91 hata  +21  rota  2727 mm
    +655 ms SAG      D/C/E/F  99  83  95 100  komut 1000/   0  yon    -73 rota    -92 hata  +18  rota  2730 mm
    +666 ms SAG      D/C/E/F  91  82  95  98  komut 1000/   0  yon    -76 rota    -92 hata  +15  rota  2734 mm
    +677 ms SAG      D/C/E/F  90  85  93  96  komut 1000/   0  yon    -79 rota    -93 hata  +13  rota  2737 mm
    +689 ms SAG      D/C/E/F  87  86  92  94  komut 1000/   0  yon    -83 rota    -93 hata  +10  rota  2742 mm
    +699 ms SAG      D/C/E/F  88  84  90  88  komut 1000/   0  yon    -86 rota    -94 hata   +8  rota  2746 mm
    +710 ms SAG      D/C/E/F  89  83  82  83  komut 1000/   0  yon    -88 rota    -94 hata   +6  rota  2750 mm
    +720 ms SAG      D/C/E/F  88  80  78  82  komut 1000/   0  yon    -91 rota    -96 hata   +4  rota  2753 mm
    +731 ms SAG      D/C/E/F  87  76  76  79  komut 1000/   0  yon    -95 rota    -97 hata   +2  rota  2757 mm
    +742 ms SAG      D/C/E/F  78  71  73  76  komut 1000/   0  yon    -98 rota    -98 hata   -0  rota  2763 mm
    +753 ms SAG      D/C/E/F  73  69  72  73  komut 1000/   0  yon   -101 rota    -99 hata   -2  rota  2766 mm
    +763 ms SAG      D/C/E/F  70  66  70  72  komut 1000/   0  yon   -103 rota   -101 hata   -2  rota  2772 mm
    +773 ms SAG      D/C/E/F  67  64  67  70  komut 1000/   0  yon   -106 rota   -104 hata   -2  rota  2778 mm
    +783 ms SAG      D/C/E/F  68  63  65  70  komut 1000/   0  yon   -109 rota   -107 hata   -2  rota  2786 mm
    +793 ms SAG      D/C/E/F  70  60  65  74  komut 1000/   0  yon   -112 rota   -111 hata   -1  rota  2794 mm
    +803 ms SAG      D/C/E/F  72  61  66  74  komut 1000/   0  yon   -115 rota   -115 hata   +0  rota  2800 mm
    +813 ms SAG      D/C/E/F  74  64  70  84  komut 1000/   0  yon   -118 rota   -117 hata   -1  rota  2804 mm
    +824 ms SAG      D/C/E/F  73  66  78  86  komut 1000/   0  yon   -121 rota   -119 hata   -2  rota  2807 mm
    +835 ms SAG      D/C/E/F  73  70  80  84  komut 1000/   0  yon   -124 rota   -122 hata   -1  rota  2812 mm
    +846 ms SAG      D/C/E/F  79  71  81  81  komut 1000/   0  yon   -127 rota   -127 hata   +0  rota  2820 mm
    +857 ms SAG      D/C/E/F  79  74  80  79  komut 1000/   0  yon   -130 rota   -131 hata   +1  rota  2827 mm
    +867 ms SAG      D/C/E/F  80  74  80  77  komut 1000/   0  yon   -132 rota   -133 hata   +0  rota  2830 mm
    +877 ms SAG      D/C/E/F  80  77  82  75  komut 1000/   0  yon   -135 rota   -135 hata   -0  rota  2834 mm
    +887 ms SAG      D/C/E/F  79  78  82  74  komut 1000/   0  yon   -138 rota   -137 hata   -1  rota  2838 mm
    +897 ms SAG      D/C/E/F  77  80  80  73  komut 1000/   0  yon   -141 rota   -140 hata   -2  rota  2842 mm
    +907 ms SAG      D/C/E/F  79  83  79  74  komut 1000/   0  yon   -144 rota   -141 hata   -2  rota  2845 mm
    +917 ms SAG      D/C/E/F  82  86  78  78  komut 1000/   0  yon   -147 rota   -144 hata   -3  rota  2850 mm
    +927 ms SAG      D/C/E/F  89  88  80  80  komut 1000/   0  yon   -149 rota   -148 hata   -1  rota  2858 mm
    +939 ms SAG      D/C/E/F  93  89  80  83  komut 1000/   0  yon   -153 rota   -152 hata   -0  rota  2865 mm
    +949 ms SAG      D/C/E/F  94  91  78  84  komut 1000/   0  yon   -156 rota   -155 hata   -1  rota  2869 mm
    +959 ms SAG      D/C/E/F  97  91  79  84  komut 1000/   0  yon   -158 rota   -157 hata   -2  rota  2874 mm
    +970 ms SAG      D/C/E/F 100  91  80  84  komut 1000/   0  yon   -161 rota   -161 hata   -1  rota  2880 mm
    +980 ms SAG      D/C/E/F 100  90  81  82  komut 1000/   0  yon   -164 rota   -164 hata   -0  rota  2886 mm
    +991 ms SAG      D/C/E/F 100  90  82  82  komut 1000/   0  yon   -167 rota   -165 hata   -2  rota  2893 mm
   +1001 ms SAG      D/C/E/F 100  91  81  83  komut 1000/   0  yon   -170 rota   -168 hata   -2  rota  2894 mm
   +1011 ms SAG      D/C/E/F 100  90  83  81  komut 1000/   0  yon   -173 rota   -170 hata   -3  rota  2897 mm
   +1022 ms SAG      D/C/E/F 100  87  83  80  komut 1000/   0  yon   -176 rota   -172 hata   -4  rota  2903 mm
   +1032 ms SAG      D/C/E/F 100  86  80  79  komut 1000/   0  yon   -179 rota   -173 hata   -6  rota  2906 mm
   +1043 ms SAG      D/C/E/F 100  85  81  81  komut 1000/   0  yon   -182 rota   -174 hata   -8  rota  2910 mm
   +1055 ms SAG      D/C/E/F 100  85  86  92  komut 1000/   0  yon   -185 rota   -176 hata   -9  rota  2913 mm
   +1068 ms SAG      D/C/E/F 100  88  87  98  komut 1000/   0  yon   -189 rota   -177 hata  -12  rota  2919 mm
   +1078 ms SAG      D/C/E/F 100  85  87  99  komut 1000/   0  yon   -192 rota   -178 hata  -14  rota  2922 mm
   +1090 ms SAG      D/C/E/F 100  84  87 100  komut 1000/   0  yon   -195 rota   -179 hata  -16  rota  2925 mm
   +1100 ms SAG      D/C/E/F 100  85  86 100  komut 1000/   0  yon   -198 rota   -179 hata  -19  rota  2929 mm
   +1110 ms SAG      D/C/E/F 100  84  88  98  komut 1000/   0  yon   -201 rota   -180 hata  -21  rota  2933 mm
   +1121 ms SAG      D/C/E/F  97  80  83   3  komut 1000/   0  yon   -204 rota   -179 hata  -25  rota  2939 mm
   +1132 ms SAG      D/C/E/F  91  77  82   3  komut 1000/   0  yon   -207 rota   -180 hata  -27  rota  2942 mm
   +1143 ms SAG      D/C/E/F  94  76  82  40  komut 1000/   0  yon   -210 rota   -181 hata  -30  rota  2946 mm
   +1155 ms SAG      D/C/E/F  94  78  83  84  komut 1000/   0  yon   -214 rota   -181 hata  -33  rota  2950 mm
   +1166 ms SAG      D/C/E/F  92  78  80  92  komut 1000/   0  yon   -217 rota   -179 hata  -37  rota  2956 mm
   +1171 ms SAG      D/C/E/F  90  78  40  97  komut 1000/   0  yon   -218 rota   -181 hata  -37  rota  2956 mm
   +1184 ms SAG_BIT  D/C/E/F  88  76   0  99  komut    0/1000  yon   -222 rota   -181 hata  -41  rota  2961 mm
   +1197 ms T        D/C/E/F  89  75   1  99  komut    0/1000  yon   -226 rota   -181 hata  -45  rota  2966 mm
   +1207 ms T        D/C/E/F  90  43  25  96  komut    0/1000  yon   -228 rota   -181 hata  -47  rota  2969 mm
   +1225 ms T        D/C/E/F  90  43  65  96  komut    0/1000  yon   -229 rota   -181 hata  -48  rota  2972 mm
   +1235 ms T        D/C/E/F  89  11  81  91  komut  321/1000  yon   -232 rota   -181 hata  -51  rota  2979 mm
   +1247 ms T        D/C/E/F  16  38  86  92  komut  580/1000  yon   -233 rota   -181 hata  -52  rota  2984 mm
   +1258 ms T        D/C/E/F   4  61  85  85  komut  878/1000  yon   -233 rota   -181 hata  -52  rota  2988 mm
   +1270 ms T        D/C/E/F   2  69  83  85  komut  882/1000  yon   -232 rota   -181 hata  -51  rota  2993 mm
   +1281 ms T        D/C/E/F   2  69  84  87  komut  916/1000  yon   -231 rota   -181 hata  -50  rota  2999 mm
   +1293 ms T        D/C/E/F   1  66  78  78  komut  978/1000  yon   -230 rota   -181 hata  -49  rota  3005 mm
   +1303 ms T        D/C/E/F   0  66  75  77  komut  973/1000  yon   -229 rota   -181 hata  -48  rota  3009 mm
   +1313 ms T        D/C/E/F   0  67  72  74  komut 1000/ 979  yon   -227 rota   -181 hata  -47  rota  3015 mm
   +1317 ms SOL_BAS  D/C/E/F   0  67  72  74  komut -1000/1000  yon   -227 rota   -181 hata  -46  rota  3018 mm
   +1328 ms SOL      D/C/E/F   0  65  66  67  komut    0/1000  yon   -226 rota   -181 hata  -45  rota  3024 mm
   +1340 ms SOL      D/C/E/F   4  66  68  69  komut    0/1000  yon   -225 rota   -181 hata  -44  rota  3029 mm
   +1351 ms SOL      D/C/E/F   9  77  70  75  komut    0/1000  yon   -223 rota   -181 hata  -43  rota  3035 mm
   +1363 ms SOL      D/C/E/F  28  83  79  91  komut    0/1000  yon   -222 rota   -181 hata  -41  rota  3043 mm
   +1373 ms SOL      D/C/E/F  32  83  78  88  komut    0/1000  yon   -220 rota   -181 hata  -40  rota  3047 mm
   +1383 ms SOL      D/C/E/F  34  84  76  88  komut    0/1000  yon   -219 rota   -181 hata  -38  rota  3051 mm
   +1393 ms SOL      D/C/E/F  36  83  75  81  komut    0/1000  yon   -217 rota   -181 hata  -37  rota  3055 mm
   +1403 ms SOL      D/C/E/F  32  86  77  79  komut    0/1000  yon   -215 rota   -181 hata  -35  rota  3059 mm
   +1414 ms SOL      D/C/E/F  22  93  83  85  komut    0/1000  yon   -213 rota   -181 hata  -33  rota  3063 mm
   +1424 ms SOL      D/C/E/F  10  95  85  85  komut    0/1000  yon   -211 rota   -180 hata  -31  rota  3066 mm
   +1435 ms SOL      D/C/E/F   4  88  82  82  komut    0/1000  yon   -209 rota   -180 hata  -29  rota  3071 mm
   +1446 ms SOL      D/C/E/F   2  84  83  84  komut    0/1000  yon   -207 rota   -181 hata  -26  rota  3077 mm
   +1456 ms SOL      D/C/E/F   3  82  87  91  komut    0/1000  yon   -204 rota   -180 hata  -24  rota  3081 mm
   +1466 ms SOL      D/C/E/F  17  83  85  89  komut    0/1000  yon   -202 rota   -181 hata  -21  rota  3085 mm
   +1476 ms SOL      D/C/E/F  45  77  80  84  komut    0/1000  yon   -199 rota   -180 hata  -19  rota  3089 mm
   +1486 ms SOL      D/C/E/F  77  61  81  80  komut    0/1000  yon   -197 rota   -181 hata  -16  rota  3094 mm
   +1496 ms SOL      D/C/E/F  86  29  78  75  komut    0/1000  yon   -194 rota   -181 hata  -14  rota  3098 mm
   +1497 ms SOL      D/C/E/F  86  29  78  75  komut    0/1000  yon   -194 rota   -181 hata  -14  rota  3098 mm
   +1507 ms SOL_BIT  D/C/E/F  88   5  42  41  komut 1000/   0  yon   -191 rota   -180 hata  -11  rota  3102 mm
   +1517 ms T        D/C/E/F  85   3   6   5  komut 1000/   0  yon   -188 rota   -180 hata   -8  rota  3106 mm
   +1527 ms T        D/C/E/F  87   4   3   3  komut 1000/   0  yon   -186 rota   -180 hata   -5  rota  3110 mm
   +1538 ms T        D/C/E/F  87  24  11  45  komut 1000/   0  yon   -183 rota   -180 hata   -3  rota  3114 mm
   +1549 ms T        D/C/E/F  88  53  42  79  komut 1000/   0  yon   -181 rota   -179 hata   -2  rota  3116 mm
   +1562 ms T        D/C/E/F  90  74  71  87  komut 1000/ 834  yon   -180 rota   -180 hata   +1  rota  3121 mm
   +1573 ms T        D/C/E/F  84  75  73  80  komut 1000/ 968  yon   -179 rota   -180 hata   +1  rota  3125 mm
   +1585 ms T        D/C/E/F  84  72  74  83  komut  978/1000  yon   -179 rota   -180 hata   +2  rota  3130 mm
   +1595 ms T        D/C/E/F  83  72  75  84  komut  964/1000  yon   -179 rota   -180 hata   +1  rota  3137 mm
   +1607 ms T        D/C/E/F  87  74  76  85  komut  922/1000  yon   -179 rota   -180 hata   +1  rota  3142 mm
   +1617 ms T        D/C/E/F  81  72  73  84  komut  925/1000  yon   -180 rota   -181 hata   +1  rota  3149 mm
   +1628 ms T        D/C/E/F  78  68  70  79  komut  942/1000  yon   -180 rota   -180 hata   +0  rota  3156 mm
   +1639 ms T        D/C/E/F  74  63  67  70  komut  961/1000  yon   -181 rota   -180 hata   -0  rota  3163 mm
   +1649 ms T        D/C/E/F  78  63  68  72  komut 1000/ 996  yon   -181 rota   -180 hata   -0  rota  3169 mm
   +1661 ms T        D/C/E/F  87  66  72  77  komut  985/1000  yon   -181 rota   -181 hata   -1  rota  3179 mm
   +1672 ms T        D/C/E/F  98  76  76  84  komut 1000/ 968  yon   -181 rota   -180 hata   -0  rota  3185 mm
   +1684 ms T        D/C/E/F  99  75  75  84  komut 1000/ 969  yon   -181 rota   -180 hata   -0  rota  3192 mm
   +1694 ms T        D/C/E/F  92  71  72  79  komut 1000/ 956  yon   -181 rota   -180 hata   -0  rota  3198 mm
   +1705 ms T        D/C/E/F  96  73  71  79  komut 1000/ 942  yon   -180 rota   -180 hata   +0  rota  3205 mm
   +1716 ms T        D/C/E/F 100  76  72  82  komut 1000/ 974  yon   -180 rota   -180 hata   +0  rota  3215 mm
   +1729 ms T        D/C/E/F 100  79  73  87  komut 1000/ 934  yon   -180 rota   -180 hata   +0  rota  3222 mm
   +1741 ms T        D/C/E/F  98  78  71  87  komut 1000/ 947  yon   -180 rota   -180 hata   +1  rota  3233 mm
   +1751 ms T        D/C/E/F  96  78  71  87  komut 1000/ 960  yon   -180 rota   -181 hata   +1  rota  3240 mm
   +1764 ms T        D/C/E/F  97  77  71  87  komut 1000/ 969  yon   -180 rota   -181 hata   +1  rota  3247 mm
   +1776 ms T        D/C/E/F  98  78  74  88  komut 1000/ 995  yon   -180 rota   -181 hata   +1  rota  3258 mm
   +1787 ms T        D/C/E/F  92  80  72  85  komut 1000/ 920  yon   -179 rota   -181 hata   +1  rota  3266 mm
   +1798 ms T        D/C/E/F  91  80  73  85  komut 1000/ 948  yon   -179 rota   -181 hata   +2  rota  3273 mm
   +1810 ms T        D/C/E/F  90  81  74  85  komut 1000/ 952  yon   -179 rota   -181 hata   +2  rota  3285 mm
   +1821 ms T        D/C/E/F  96  84  76  88  komut 1000/ 945  yon   -179 rota   -181 hata   +2  rota  3293 mm
   +1833 ms T        D/C/E/F  96  82  76  87  komut 1000/ 953  yon   -179 rota   -181 hata   +2  rota  3301 mm
   +1845 ms T        D/C/E/F  93  81  74  85  komut 1000/ 949  yon   -179 rota   -181 hata   +2  rota  3313 mm
   +1855 ms T        D/C/E/F  87  80  74  87  komut 1000/ 960  yon   -179 rota   -181 hata   +2  rota  3320 mm
   +1868 ms T        D/C/E/F  87  82  75  88  komut 1000/ 969  yon   -178 rota   -181 hata   +2  rota  3327 mm
   +1880 ms T        D/C/E/F  87  82  75  87  komut 1000/ 933  yon   -178 rota   -181 hata   +2  rota  3335 mm
   +1891 ms T        D/C/E/F  86  83  77  90  komut 1000/ 947  yon   -178 rota   -179 hata   +1  rota  3346 mm
   +1902 ms T        D/C/E/F  88  84  78  94  komut 1000/ 959  yon   -178 rota   -178 hata   +1  rota  3352 mm
   +1913 ms T        D/C/E/F  88  86  80  95  komut 1000/ 964  yon   -178 rota   -178 hata   +1  rota  3352 mm
   +1925 ms T        D/C/E/F  89  84  81  94  komut  992/1000  yon   -178 rota   -178 hata   +1  rota  3352 mm
   +1938 ms T        D/C/E/F  90  86  83  91  komut 1000/ 992  yon   -178 rota   -178 hata   +1  rota  3352 mm
   +1949 ms T        D/C/E/F  91  85  82  90  komut 1000/ 981  yon   -178 rota   -178 hata   +1  rota  3352 mm
   +1959 ms T        D/C/E/F  89  84  79  84  komut 1000/ 977  yon   -178 rota   -178 hata   +1  rota  3352 mm
   +1969 ms T        D/C/E/F  88  83  78  85  komut 1000/ 977  yon   -177 rota   -177 hata   +0  rota  3356 mm
   +1979 ms T        D/C/E/F  93  84  78  89  komut 1000/ 932  yon   -177 rota   -176 hata   -1  rota  3360 mm
   +1991 ms T        D/C/E/F  97  84  79  93  komut 1000/ 978  yon   -177 rota   -176 hata   -0  rota  3360 mm
   +2003 ms T        D/C/E/F  95  84  81  91  komut 1000/ 969  yon   -177 rota   -176 hata   -0  rota  3360 mm
   +2015 ms T        D/C/E/F  92  79  80  89  komut 1000/ 968  yon   -176 rota   -176 hata   +0  rota  3360 mm
   +2026 ms T        D/C/E/F  92  79  81  92  komut 1000/ 984  yon   -176 rota   -176 hata   +0  rota  3360 mm
   +2038 ms T        D/C/E/F  99  79  83  93  komut 1000/ 985  yon   -176 rota   -176 hata   +0  rota  3360 mm
   +2061 ms T        D/C/E/F  97  77  81  90  komut 1000/ 962  yon   -176 rota   -177 hata   +0  rota  3360 mm
   +2073 ms T        D/C/E/F  99  78  79  87  komut 1000/ 968  yon   -176 rota   -176 hata   +1  rota  3360 mm
   +2083 ms T        D/C/E/F 100  79  81  89  komut 1000/ 972  yon   -175 rota   -176 hata   +1  rota  3360 mm
   +2093 ms T        D/C/E/F 100  79  82  88  komut 1000/ 973  yon   -175 rota   -175 hata   -0  rota  3365 mm
   +2103 ms T        D/C/E/F 100  79  79  87  komut 1000/ 974  yon   -175 rota   -174 hata   -1  rota  3368 mm
   +2115 ms T        D/C/E/F 100  76  79  83  komut 1000/ 975  yon   -175 rota   -174 hata   -1  rota  3368 mm
   +2128 ms T        D/C/E/F 100  75  77  80  komut 1000/ 932  yon   -175 rota   -174 hata   -1  rota  3368 mm
   +2139 ms T        D/C/E/F 100  77  78  79  komut 1000/ 917  yon   -174 rota   -174 hata   -1  rota  3368 mm
   +2150 ms T        D/C/E/F 100  78  79  82  komut 1000/ 962  yon   -174 rota   -174 hata   -0  rota  3368 mm
   +2160 ms T        D/C/E/F 100  78  80  80  komut 1000/ 919  yon   -174 rota   -174 hata   -0  rota  3368 mm
   +2171 ms T        D/C/E/F 100  81  81  80  komut 1000/ 927  yon   -174 rota   -174 hata   +0  rota  3368 mm
   +2182 ms T        D/C/E/F 100  83  77  80  komut 1000/ 891  yon   -173 rota   -174 hata   +0  rota  3368 mm
   +2192 ms T        D/C/E/F 100  81  75  80  komut 1000/ 902  yon   -173 rota   -174 hata   +1  rota  3368 mm
   +2202 ms T        D/C/E/F 100  80  76  80  komut 1000/ 943  yon   -173 rota   -174 hata   +1  rota  3368 mm
   +2214 ms T        D/C/E/F 100  77  76  78  komut 1000/ 935  yon   -173 rota   -174 hata   +1  rota  3368 mm
   +2224 ms T        D/C/E/F  96  74  76  78  komut 1000/ 945  yon   -173 rota   -174 hata   +1  rota  3368 mm
   +2235 ms T        D/C/E/F  94  72  74  81  komut 1000/ 961  yon   -173 rota   -174 hata   +1  rota  3368 mm
   +2246 ms T        D/C/E/F  94  73  76  83  komut 1000/ 982  yon   -173 rota   -174 hata   +1  rota  3368 mm
   +2258 ms T        D/C/E/F  95  75  78  80  komut 1000/ 950  yon   -172 rota   -174 hata   +1  rota  3368 mm
   +2269 ms T        D/C/E/F  92  76  77  79  komut 1000/ 956  yon   -172 rota   -174 hata   +1  rota  3368 mm
   +2281 ms T        D/C/E/F  94  77  76  81  komut 1000/ 960  yon   -172 rota   -174 hata   +2  rota  3368 mm
   +2291 ms T        D/C/E/F  98  79  75  82  komut 1000/ 975  yon   -172 rota   -172 hata   -0  rota  3373 mm
   +2301 ms T        D/C/E/F  97  78  79  83  komut 1000/ 964  yon   -172 rota   -170 hata   -2  rota  3376 mm
   +2312 ms T        D/C/E/F  99  78  83  84  komut 1000/ 962  yon   -172 rota   -170 hata   -1  rota  3376 mm
   +2322 ms T        D/C/E/F 100  80  85  87  komut 1000/ 969  yon   -171 rota   -170 hata   -1  rota  3376 mm
   +2332 ms T        D/C/E/F 100  82  86  89  komut 1000/ 977  yon   -171 rota   -170 hata   -1  rota  3376 mm
   +2344 ms T        D/C/E/F 100  82  84  85  komut 1000/ 977  yon   -171 rota   -170 hata   -1  rota  3376 mm
   +2355 ms T        D/C/E/F 100  83  85  84  komut 1000/ 972  yon   -171 rota   -170 hata   -1  rota  3376 mm
   +2365 ms T        D/C/E/F 100  82  84  84  komut 1000/ 973  yon   -171 rota   -170 hata   -0  rota  3376 mm
   +2377 ms T        D/C/E/F 100  84  83  84  komut 1000/ 970  yon   -171 rota   -170 hata   -0  rota  3376 mm
   +2388 ms T        D/C/E/F  96  82  80  81  komut 1000/ 939  yon   -170 rota   -170 hata   +0  rota  3376 mm
   +2400 ms T        D/C/E/F  90  82  79  74  komut 1000/ 945  yon   -170 rota   -170 hata   +0  rota  3376 mm
   +2412 ms T        D/C/E/F  92  83  79  72  komut 1000/ 932  yon   -170 rota   -170 hata   +0  rota  3376 mm
   +2423 ms T        D/C/E/F  89  85  76  66  komut 1000/ 858  yon   -170 rota   -170 hata   +1  rota  3376 mm
   +2435 ms T        D/C/E/F  86  80  76  46  komut 1000/ 906  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2440 ms SAG_BAS  D/C/E/F  84  80  77  19  komut 1000/-1000  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2450 ms SAG      D/C/E/F  87  78  77   1  komut 1000/-1000  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2460 ms SAG      D/C/E/F  89  80  79   1  komut 1000/-1000  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2473 ms SAG      D/C/E/F  90  81  81   4  komut 1000/-1000  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2483 ms SAG      D/C/E/F  98  81  85  25  komut 1000/   0  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2493 ms SAG      D/C/E/F  95  86  87  56  komut 1000/   0  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2503 ms SAG      D/C/E/F  84  88  80  77  komut 1000/   0  yon   -169 rota   -170 hata   +1  rota  3376 mm
   +2513 ms SAG      D/C/E/F  82  82  71  75  komut 1000/   0  yon   -170 rota   -170 hata   +0  rota  3376 mm
   +2523 ms SAG      D/C/E/F 100  90  52  78  komut 1000/   0  yon   -171 rota   -170 hata   -0  rota  3376 mm
   +2533 ms SAG      D/C/E/F  94  87  19  92  komut 1000/   0  yon   -171 rota   -170 hata   -1  rota  3376 mm
   +2545 ms SAG      D/C/E/F  82  78   3  78  komut 1000/   0  yon   -172 rota   -170 hata   -2  rota  3376 mm
   +2555 ms SAG      D/C/E/F  81  78   3  77  komut 1000/   0  yon   -173 rota   -170 hata   -3  rota  3376 mm
   +2565 ms SAG      D/C/E/F 100  80  23  92  komut 1000/   0  yon   -175 rota   -171 hata   -4  rota  3376 mm
   +2575 ms SAG      D/C/E/F 100  40  59  87  komut 1000/   0  yon   -176 rota   -170 hata   -5  rota  3376 mm
   +2585 ms SAG      D/C/E/F  90   6  75  80  komut 1000/   0  yon   -177 rota   -170 hata   -7  rota  3376 mm
   +2595 ms SAG      D/C/E/F  86   4  75  77  komut 1000/   0  yon   -179 rota   -170 hata   -9  rota  3376 mm
   +2605 ms SAG      D/C/E/F 100  26  78  86  komut 1000/   0  yon   -180 rota   -171 hata  -10  rota  3376 mm
   +2615 ms SAG      D/C/E/F  67  68  81  85  komut 1000/   0  yon   -182 rota   -170 hata  -12  rota  3376 mm
   +2625 ms SAG      D/C/E/F   8  75  77  77  komut 1000/   0  yon   -184 rota   -170 hata  -14  rota  3376 mm
   +2636 ms SAG      D/C/E/F  54  79  73  73  komut 1000/   0  yon   -186 rota   -170 hata  -16  rota  3376 mm
   +2647 ms SAG      D/C/E/F  90  82  79  78  komut 1000/   0  yon   -188 rota   -170 hata  -18  rota  3376 mm
   +2657 ms SAG      D/C/E/F  88  77  77  80  komut 1000/   0  yon   -190 rota   -170 hata  -20  rota  3376 mm
   +2667 ms SAG      D/C/E/F  93  75  76  77  komut 1000/   0  yon   -192 rota   -170 hata  -22  rota  3376 mm
   +2678 ms SAG      D/C/E/F  94  78  78  77  komut 1000/   0  yon   -195 rota   -167 hata  -27  rota  3382 mm
   +2688 ms SAG      D/C/E/F  89  76  79  81  komut 1000/   0  yon   -197 rota   -168 hata  -29  rota  3384 mm
   +2699 ms SAG      D/C/E/F  88  75  78  84  komut 1000/   0  yon   -199 rota   -170 hata  -29  rota  3384 mm
   +2709 ms SAG      D/C/E/F  86  75  76  82  komut 1000/   0  yon   -202  (ROTADAN KOPUK)
   +2719 ms SAG      D/C/E/F  86  76  75  81  komut 1000/   0  yon   -204  (ROTADAN KOPUK)
   +2730 ms SAG      D/C/E/F  88  78  76  84  komut 1000/   0  yon   -207  (ROTADAN KOPUK)
   +2741 ms SAG      D/C/E/F  87  77  76  81  komut 1000/   0  yon   -210  (ROTADAN KOPUK)
   +2751 ms SAG      D/C/E/F  89  76  72  77  komut 1000/   0  yon   -212  (ROTADAN KOPUK)
   +2761 ms SAG      D/C/E/F  91  76  76  79  komut 1000/   0  yon   -215  (ROTADAN KOPUK)
   +2771 ms SAG      D/C/E/F  91  79  78  84  komut 1000/   0  yon   -217  (ROTADAN KOPUK)
   +2781 ms SAG      D/C/E/F  88  77  76  86  komut 1000/   0  yon   -220  (ROTADAN KOPUK)
   +2791 ms SAG      D/C/E/F  85  77  78  85  komut 1000/   0  yon   -223  (ROTADAN KOPUK)
   +2801 ms SAG      D/C/E/F  87  82  81  88  komut 1000/   0  yon   -225  (ROTADAN KOPUK)
   +2811 ms SAG      D/C/E/F  86  81  81  89  komut 1000/   0  yon   -228  (ROTADAN KOPUK)
   +2821 ms SAG      D/C/E/F  86  80  82  52  komut 1000/   0  yon   -231  (ROTADAN KOPUK)
   +2832 ms SAG      D/C/E/F  86  81  82   7  komut 1000/   0  yon   -234  (ROTADAN KOPUK)
   +2843 ms SAG      D/C/E/F  87  82  84   3  komut 1000/   0  yon   -237  (ROTADAN KOPUK)
   +2853 ms SAG      D/C/E/F  86  85  85  70  komut 1000/   0  yon   -240  (ROTADAN KOPUK)
   +2864 ms SAG      D/C/E/F  85  85  84  82  komut 1000/   0  yon   -243  (ROTADAN KOPUK)
   +2874 ms SAG      D/C/E/F  87  86  83  81  komut 1000/   0  yon   -246  (ROTADAN KOPUK)
   +2893 ms SAG      D/C/E/F  87  86   9  76  komut 1000/   0  yon   -247  (ROTADAN KOPUK)
   +2894 ms SAG      D/C/E/F  87  86   9  76  komut 1000/   0  yon   -247  (ROTADAN KOPUK)
   +2904 ms SAG_BIT  D/C/E/F  89  78  26  75  komut    0/1000  yon   -255  (ROTADAN KOPUK)
   +2916 ms T        D/C/E/F  91  45  69  74  komut    0/1000  yon   -259  (ROTADAN KOPUK)
   +2926 ms T        D/C/E/F  92   6  78  76  komut    0/1000  yon   -261  (ROTADAN KOPUK)
   +2938 ms T        D/C/E/F  90   4  79  77  komut    0/1000  yon   -264  (ROTADAN KOPUK)
   +2948 ms T        D/C/E/F  91  36  82  80  komut    0/1000  yon   -266  (ROTADAN KOPUK)
   +2958 ms T        D/C/E/F  69  73  79  80  komut  663/1000  yon   -267  (ROTADAN KOPUK)
   +2970 ms T        D/C/E/F   4  77  76  78  komut  812/1000  yon   -268  (ROTADAN KOPUK)
   +2982 ms T        D/C/E/F   5  81  77  73  komut  863/1000  yon   -269  (ROTADAN KOPUK)
   +2992 ms T        D/C/E/F   6  78  75  72  komut  891/1000  yon   -268  (ROTADAN KOPUK)
   +3003 ms T        D/C/E/F  13  77  75  76  komut  970/1000  yon   -268  (ROTADAN KOPUK)
   +3014 ms T        D/C/E/F  24  72  71  71  komut 1000/ 984  yon   -267  (ROTADAN KOPUK)
   +3025 ms T        D/C/E/F  30  70  72  68  komut 1000/ 958  yon   -266  (ROTADAN KOPUK)
   +3035 ms T        D/C/E/F  36  73  75  75  komut 1000/ 976  yon   -265  (ROTADAN KOPUK)
   +3047 ms T        D/C/E/F  56  71  73  70  komut 1000/ 954  yon   -265  (ROTADAN KOPUK)
   +3058 ms T        D/C/E/F  64  67  70  71  komut 1000/ 946  yon   -264  (ROTADAN KOPUK)
   +3071 ms T        D/C/E/F  76  67  69  72  komut 1000/ 952  yon   -264  (ROTADAN KOPUK)
   +3081 ms T        D/C/E/F  81  71  70  74  komut 1000/ 951  yon   -263  (ROTADAN KOPUK)
   +3093 ms T        D/C/E/F  85  73  70  75  komut 1000/ 948  yon   -263  (ROTADAN KOPUK)
   +3104 ms T        D/C/E/F  87  72  69  74  komut 1000/ 948  yon   -263  (ROTADAN KOPUK)
   +3114 ms T        D/C/E/F  86  71  70  77  komut 1000/ 955  yon   -263  (ROTADAN KOPUK)
   +3124 ms T        D/C/E/F  83  69  69  79  komut 1000/ 984  yon   -263  (ROTADAN KOPUK)
   +3135 ms T        D/C/E/F  84  70  73  80  komut 1000/ 990  yon   -262  (ROTADAN KOPUK)
   +3148 ms T        D/C/E/F  82  71  77  84  komut 1000/ 999  yon   -262  (ROTADAN KOPUK)
   +3160 ms T        D/C/E/F  84  73  79  86  komut  999/1000  yon   -262  (ROTADAN KOPUK)
   +3171 ms T        D/C/E/F  86  74  81  95  komut  973/1000  yon   -262  (ROTADAN KOPUK)
   +3182 ms T        D/C/E/F  90  76  82  95  komut  998/1000  yon   -262  (ROTADAN KOPUK)
   +3193 ms T        D/C/E/F  91  76  79  92  komut 1000/ 947  yon   -261  (ROTADAN KOPUK)
   +3204 ms T        D/C/E/F  90  73  78  90  komut 1000/ 962  yon   -261  (ROTADAN KOPUK)
   +3215 ms T        D/C/E/F  87  73  74  88  komut 1000/ 973  yon   -261  (ROTADAN KOPUK)
   +3226 ms T        D/C/E/F  85  72  73  88  komut 1000/ 977  yon   -261  (ROTADAN KOPUK)
   +3239 ms T        D/C/E/F  84  74  73  87  komut 1000/ 973  yon   -261  (ROTADAN KOPUK)
   +3250 ms T        D/C/E/F  85  76  77  87  komut 1000/ 961  yon   -260  (ROTADAN KOPUK)
   +3262 ms T        D/C/E/F  84  76  78  88  komut 1000/ 955  yon   -260  (ROTADAN KOPUK)
   +3273 ms T        D/C/E/F  78  75  81  91  komut  975/1000  yon   -260  (ROTADAN KOPUK)
   +3286 ms T        D/C/E/F  74  75  83  94  komut  936/1000  yon   -259  (ROTADAN KOPUK)
   +3298 ms T        D/C/E/F  76  80  88  91  komut  938/1000  yon   -259  (ROTADAN KOPUK)
   +3311 ms T        D/C/E/F  80  83  86  85  komut 1000/ 943  yon   -259  (ROTADAN KOPUK)
   +3322 ms T        D/C/E/F  82  82  80  81  komut 1000/ 928  yon   -259  (ROTADAN KOPUK)
   +3334 ms T        D/C/E/F  85  82  78  81  komut 1000/ 954  yon   -258  (ROTADAN KOPUK)
   +3346 ms T        D/C/E/F  89  82  81  84  komut 1000/ 961  yon   -258  (ROTADAN KOPUK)
   +3356 ms T        D/C/E/F  91  81  81  83  komut 1000/ 965  yon   -258  (ROTADAN KOPUK)
   +3368 ms T        D/C/E/F  90  76  80  79  komut 1000/ 944  yon   -257  (ROTADAN KOPUK)
   +3378 ms T        D/C/E/F  92  77  81  75  komut 1000/ 930  yon   -257  (ROTADAN KOPUK)
   +3388 ms T        D/C/E/F 100  79  82  74  komut 1000/ 909  yon   -257  (ROTADAN KOPUK)
   +3399 ms T        D/C/E/F 100  82  80  76  komut 1000/ 928  yon   -257  (ROTADAN KOPUK)
   +3409 ms T        D/C/E/F 100  83  78  73  komut 1000/ 931  yon   -257  (ROTADAN KOPUK)
   +3420 ms T        D/C/E/F 100  85  79  68  komut 1000/ 879  yon   -257  (ROTADAN KOPUK)
   +3433 ms SAG_BAS  D/C/E/F 100  90  93  21  komut 1000/-1000  yon   -256  (ROTADAN KOPUK)
   +3445 ms SAG      D/C/E/F 100 100  84   0  komut 1000/-1000  yon   -256  (ROTADAN KOPUK)
   +3455 ms SAG      D/C/E/F 100  96  27  16  komut 1000/-1000  yon   -256  (ROTADAN KOPUK)
   +3464 ms SAG_BIT  D/C/E/F  41  24   0  77  komut 1000/1000  yon   -256  (ROTADAN KOPUK)
   +3475 ms T        D/C/E/F   0   0   6 100  komut  770/1000  yon   -256  (ROTADAN KOPUK)
   +3487 ms T        D/C/E/F   2  13  88 100  komut  400/1000  yon   -257  (ROTADAN KOPUK)
   +3497 ms T        D/C/E/F 100 100 100 100  komut  764/1000  yon   -257  (ROTADAN KOPUK)
   +3507 ms T        D/C/E/F 100 100 100  88  komut 1000/ 879  yon   -258  (ROTADAN KOPUK)
   +3518 ms T        D/C/E/F 100 100 100  79  komut  998/1000  yon   -258  (ROTADAN KOPUK)
   +3528 ms T        D/C/E/F 100 100  82  70  komut 1000/ 904  yon   -258  (ROTADAN KOPUK)
   +3540 ms T        D/C/E/F 100 100  75  63  komut 1000/ 807  yon   -259  (ROTADAN KOPUK)
   +3550 ms T        D/C/E/F 100 100  76  61  komut 1000/ 799  yon   -259  (ROTADAN KOPUK)
   +3561 ms T        D/C/E/F 100 100  73  59  komut 1000/ 779  yon   -259  (ROTADAN KOPUK)
   +3574 ms T        D/C/E/F 100 100  71  56  komut 1000/ 731  yon   -259  (ROTADAN KOPUK)
   +3585 ms T        D/C/E/F 100 100  71  54  komut 1000/ 770  yon   -258  (ROTADAN KOPUK)
   +3596 ms T        D/C/E/F  98 100  70  49  komut 1000/ 849  yon   -259  (ROTADAN KOPUK)
   +3607 ms T        D/C/E/F  73 100  70  44  komut 1000/ 923  yon   -259  (ROTADAN KOPUK)
   +3618 ms T        D/C/E/F  62  99  68  40  komut 1000/ 926  yon   -260  (ROTADAN KOPUK)
   +3630 ms T        D/C/E/F  54  71  64  37  komut  958/1000  yon   -261  (ROTADAN KOPUK)
   +3635 ms SAG_BAS  D/C/E/F  54  71  56  32  komut 1000/-1000  yon   -261  (ROTADAN KOPUK)
   +3640 ms SAG_BIT  D/C/E/F  43  51  56  32  komut 1000/1000  yon   -261  (ROTADAN KOPUK)
   +3652 ms K        D/C/E/F  32  35  48  25  komut 1000/1000  yon   -262  (ROTADAN KOPUK)
   +3662 ms K        D/C/E/F  22  23  30  24  komut 1000/1000  yon   -262  (ROTADAN KOPUK)
   +3672 ms K        D/C/E/F  14  13  22  20  komut 1000/1000  yon   -262  (ROTADAN KOPUK)
   +3682 ms K        D/C/E/F   8   5  13  17  komut 1000/1000  yon   -262  (ROTADAN KOPUK)
   +3706 ms K        D/C/E/F   0   0   0  11  komut 1000/1000  yon   -262  (ROTADAN KOPUK)
   +3716 ms K        D/C/E/F   0   0   0   8  komut 1000/1000  yon   -263  (ROTADAN KOPUK)
   +3726 ms T        D/C/E/F   0   0   0   6  komut  911/1000  yon   -264  (ROTADAN KOPUK)
   +3739 ms T        D/C/E/F   0   0   0   3  komut  911/1000  yon   -264  (ROTADAN KOPUK)
   +3750 ms T        D/C/E/F   0   0   0   0  komut  898/1000  yon   -265  (ROTADAN KOPUK)
   +3761 ms T        D/C/E/F   0   0   0   0  komut  889/1000  yon   -266  (ROTADAN KOPUK)
   +3769 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   -266  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  662 | 24.9 /  7.4 |  5.4 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.81 | SAG | -103 |  521 | 1 R90S (-42) | kose | 86/79/37/3
  1.77 | SOL |  +88 |  407 | 2 L90S (-37) | kose | 32/68/11/80
  2.38 | SAG | -238 |  983 | 3 L60S (-117) | TERS | 80/71/80/22
  3.50 | SOL |  +36 |  190 | 7 R90C (+278) | TERS | 0/67/72/74
  4.62 | SAG |  -86 |  464 | 8 L90C (+28) | TERS | 84/80/77/19
  5.61 | SAG |   +0 |   31 | - | kopukken | 100/90/93/21
  5.81 | SAG |   -0 |    5 | - | kopukken | 54/71/56/32

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 7 tetik, 1 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.81 | Sağ | 3 | 37 | Keskin | üst kenar sonu köşesi |
| 2 | 1.77 | Sol | 32 | 68 | Yay | iç basamak |
| 3 | 2.38 | Sağ | 22 | 80 | Yay | çapraz başlangıcı |
| 4 | 3.50 | Sol | 0 | 67 | Yay | kesikli bölümün alt köşesi |
| 5 | 4.62 | Sağ | 19 | 77 | Yay | S viraj 1 |
| 6 | 5.61 | Sağ | 21 | 93 | Yay | Konum belirsiz |
| 7 | 5.81 | Sağ | 32 | 56 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.10 | Sağ | 71 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.08 | 0.09 | Sol | 67 | üstü veya eşit | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 0.81 | 0.81 | Sağ | 49 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.83 | 0.83 | Sağ | 33 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 1.24 | 1.25 | Sağ | 21 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.28 | 1.28 | Sağ | 44 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.47 | 1.50 | Sağ | 67 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.48 | 1.50 | Sol | 70 | üstü veya eşit | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 1.77 | 1.77 | Sol | 32 | altı | iç basamak | 1.77 sn dönüş başladı (okuma 32), 88° / 407 ms, keskin köşe |
| 1.80 | 1.80 | Sol | 52 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 1.88 | 1.88 | Sağ | 74 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.13 | 2.13 | Sol | 26 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 2.29 | 2.34 | Sol | 68 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.33 | 2.38 | Sağ | 22 | altı | çapraz başlangıcı | 2.38 sn dönüş başladı (okuma 22), 238° / 983 ms, keskin köşe |
| 2.47 | 2.48 | Sağ | 38 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 2.58 | 2.58 | Sol | 24 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 2.93 | 2.98 | Sağ | 70 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 2.93 | 3.01 | Sol | 67 | üstü veya eşit | kesikli bölüm sonrası | Yeni dönüş yok |
| 3.07 | 3.09 | Sağ | 73 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 3.32 | 3.32 | Sağ | 40 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.43 | 3.43 | Sol | 16 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.49 | 3.52 | Sağ | 67 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.53 | 3.60 | Sol | 9 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.65 | 3.65 | Sol | 17 | altı | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.69 | 3.69 | Sağ | 41 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.72 | 3.72 | Sağ | 45 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 3.82 | 3.82 | Sol | 74 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 1 arası | Yeni dönüş yok |
| 3.82 | 3.83 | Sağ | 70 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 1 arası | Yeni dönüş yok |
| 4.58 | 4.62 | Sağ | 19 | altı | S viraj 1 | 4.62 sn dönüş başladı (okuma 19), 86° / 464 ms |
| 4.66 | 4.67 | Sağ | 25 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 4.79 | 4.82 | Sol | 8 | altı | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 4.82 | 4.82 | Sağ | 73 | üstü veya eşit | kesikli bölümün alt köşesi ile S viraj 2 arası | Yeni dönüş yok |
| 5.00 | 5.00 | Sağ | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.03 | 5.03 | Sağ | 70 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.09 | 5.09 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.14 | 5.14 | Sol | 69 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.16 | 5.17 | Sağ | 72 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.18 | 5.24 | Sol | 13 | altı | Konum belirsiz | Yeni dönüş yok |
| 5.19 | 5.20 | Sağ | 68 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.23 | 5.26 | Sağ | 70 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.28 | 5.28 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.46 | 5.46 | Sol | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.57 | 5.57 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.59 | 5.61 | Sağ | 21 | altı | Konum belirsiz | 5.61 sn dönüş başladı (okuma 21), 0° / 31 ms |
| 5.63 | 5.63 | Sağ | 16 | altı | Konum belirsiz | Yeni dönüş yok |
| 5.64 | 5.64 | Sol | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.71 | 5.89 | Sağ | 8 | altı | Konum belirsiz | 5.81 sn dönüş başladı (okuma 32), 0° / 5 ms |
| 5.79 | 5.86 | Sol | 8 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.9, 2 L90S 1.9, 3 L60S 2.7, 4 R60S 2.8, 5 R90C 2.8, 6 GAP 2.8, 7 R90C 2.9, 8 L90C 4.1

Gorseller:
- docs/analiz/kuzeyking_yarisma_gap_test2/2026-12-01-kuzeyking-yarisma-saha-gap-test2_kart.png
- docs/analiz/kuzeyking_yarisma_gap_test2/2026-12-01-kuzeyking-yarisma-saha-gap-test2_donusler.png
- docs/analiz/kuzeyking_yarisma_gap_test2/2026-12-01-kuzeyking-yarisma-saha-gap-test2_genel.png
- docs/analiz/kuzeyking_yarisma_gap_test2/2026-12-01-kuzeyking-yarisma-saha-gap-test2_yon.png
- docs/analiz/kuzeyking_yarisma_gap_test2/2026-12-01-kuzeyking-yarisma-saha-gap-test2_olay1.png
