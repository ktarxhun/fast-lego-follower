# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu3

Kaynak: YOGUN bellek kaydi (1659 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 17.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 90, siyah 25.
Hizalama: robot ve rota yonu arasinda ortalama 4.0 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 7720 / 14096 mm ilerledi).
Son durum: DUR. Donus 22 (kose 11, duzlukte duzeltme 1, kavsakta 1, ters taraf kipirtisi 1, TERS 2), donuslerde toplam 7.4 sn. Ani teker komut degisimi 82 (4.6/sn).

## Kritik olaylar

### 1. TERS_DONUS + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA  (1.41 - 3.50 sn)
Yer: rota 881 mm: onceki eleman 1 R90S (225 mm geride), sonraki 2 L90S (91 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -94 derece farkli
- geri girdigi yer: rota 600 mm, eleman 34 R90S'den 632 mm sonra (robot arada 256 mm yol gitti)
- robot SAG dondu (-92 derece, 425 ms); burada beklenen eleman 2 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 91/81/32/14
- olaydan once cizgi: -49 ms robotun SAGINDA 21 mm, -36 ms robotun SAGINDA 24 mm, -26 ms robotun SAGINDA 14 mm, -15 ms robotun SAGINDA 14 mm, -4 ms robotun SAGINDA 25 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -106 ms T        D/C/E/F  96  82  89  86  komut  973/ 986  yon    -88 rota    -89 hata   +0  rota   806 mm
     -95 ms T        D/C/E/F  95  79  88  87  komut  966/ 993  yon    -88 rota    -89 hata   +0  rota   808 mm
     -85 ms T        D/C/E/F  94  79  85  85  komut  975/ 984  yon    -88 rota    -89 hata   +1  rota   814 mm
     -75 ms T        D/C/E/F  93  79  85  85  komut  973/ 986  yon    -88 rota    -89 hata   +1  rota   824 mm
     -62 ms T        D/C/E/F  96  79  82  82  komut 1000/ 948  yon    -88 rota    -89 hata   +1  rota   834 mm
     -49 ms T        D/C/E/F  93  79  82  77  komut 1000/ 928  yon    -88 rota    -89 hata   +1  rota   843 mm
     -36 ms T        D/C/E/F  94  81  80  76  komut 1000/ 936  yon    -88 rota    -89 hata   +1  rota   852 mm
     -26 ms T        D/C/E/F  95  81  77  84  komut  975/ 984  yon    -88 rota    -89 hata   +2  rota   859 mm
     -15 ms T        D/C/E/F  93  81  74  84  komut 1000/ 943  yon    -88 rota    -90 hata   +2  rota   869 mm
      -4 ms T        D/C/E/F  95  81  71  72  komut 1000/ 864  yon    -88 rota    -90 hata   +3  rota   877 mm
      +0 ms SAG_BAS  D/C/E/F  91  81  32  14  komut 1000/-1000  yon    -88 rota    -91 hata   +3  rota   881 mm
     +11 ms SAG      D/C/E/F  93  81   0   0  komut 1000/-1000  yon    -88 rota    -91 hata   +3  rota   890 mm
     +21 ms SAG      D/C/E/F  90  80  13  43  komut 1000/-1000  yon    -88 rota    -91 hata   +3  rota   897 mm
     +31 ms SAG      D/C/E/F  91  80  67  82  komut 1000/-1000  yon    -88 rota    -91 hata   +3  rota   905 mm
     +41 ms SAG      D/C/E/F  93  82  82  85  komut 1000/-1000  yon    -88 rota    -91 hata   +2  rota   910 mm
     +52 ms SAG      D/C/E/F  97  84  81  82  komut 1000/   0  yon    -89 rota    -90 hata   +2  rota   913 mm
     +62 ms SAG      D/C/E/F  95  84  83  87  komut 1000/   0  yon    -90 rota    -90 hata   +0  rota   918 mm
     +74 ms SAG      D/C/E/F 100  90  83  87  komut 1000/   0  yon    -91 rota    -90 hata   -1  rota   922 mm
     +84 ms SAG      D/C/E/F 100  91  88  92  komut 1000/   0  yon    -92 rota    -90 hata   -2  rota   925 mm
     +94 ms SAG      D/C/E/F  94  88  89  92  komut 1000/   0  yon    -94 rota    -89 hata   -4  rota   930 mm
    +104 ms SAG      D/C/E/F  98  91  89  86  komut 1000/   0  yon    -95 rota    -89 hata   -6  rota   934 mm
    +114 ms SAG      D/C/E/F  98  91  89  90  komut 1000/   0  yon    -97 rota    -89 hata   -8  rota   938 mm
    +125 ms SAG      D/C/E/F  90  92  92  98  komut 1000/   0  yon    -99 rota    -90 hata  -10  rota   941 mm
    +136 ms SAG      D/C/E/F 100  95  92  88  komut 1000/   0  yon   -102 rota    -89 hata  -13  rota   947 mm
    +146 ms SAG      D/C/E/F  96  93  90  88  komut 1000/   0  yon   -104 rota    -89 hata  -15  rota   952 mm
    +157 ms SAG      D/C/E/F  91  94  93  93  komut 1000/   0  yon   -106 rota    -89 hata  -18  rota   956 mm
    +168 ms SAG      D/C/E/F  96  97  93  86  komut 1000/   0  yon   -109 rota    -89 hata  -20  rota   960 mm
    +180 ms SAG      D/C/E/F  89  94  97  98  komut 1000/   0  yon   -112 rota    -88 hata  -23  rota   964 mm
    +190 ms SAG      D/C/E/F 100  96  97  95  komut 1000/   0  yon   -114 rota    -88 hata  -26  rota   968 mm
    +200 ms SAG      D/C/E/F  91  93  98  96  komut 1000/   0  yon   -117 rota    -88 hata  -29  rota   972 mm
    +211 ms SAG      D/C/E/F  89  94 100  93  komut 1000/   0  yon   -119 rota    -87 hata  -32  rota   974 mm
    +221 ms SAG      D/C/E/F  99  92  96  88  komut 1000/   0  yon   -122 rota    -90 hata  -32  rota   968 mm
    +231 ms SAG      D/C/E/F  86  92 100  98  komut 1000/   0  yon   -124  (ROTADAN KOPUK)
    +241 ms SAG      D/C/E/F  94  94  97  88  komut 1000/   0  yon   -127  (ROTADAN KOPUK)
    +251 ms SAG      D/C/E/F  93  93 100  99  komut 1000/   0  yon   -129  (ROTADAN KOPUK)
    +262 ms SAG      D/C/E/F  90  95 100  91  komut 1000/   0  yon   -132  (ROTADAN KOPUK)
    +272 ms SAG      D/C/E/F  88  92  99  90  komut 1000/   0  yon   -135  (ROTADAN KOPUK)
    +283 ms SAG      D/C/E/F  96  93 100  95  komut 1000/   0  yon   -137  (ROTADAN KOPUK)
    +293 ms SAG      D/C/E/F  90  93  99  89  komut 1000/   0  yon   -140  (ROTADAN KOPUK)
    +303 ms SAG      D/C/E/F  92  94 100  99  komut 1000/   0  yon   -143  (ROTADAN KOPUK)
    +314 ms SAG      D/C/E/F  94  94  98  87  komut 1000/   0  yon   -146  (ROTADAN KOPUK)
    +339 ms SAG      D/C/E/F  91  92 100  93  komut 1000/   0  yon   -149  (ROTADAN KOPUK)
    +350 ms SAG      D/C/E/F  94  90  98  73  komut 1000/   0  yon   -156  (ROTADAN KOPUK)
    +361 ms SAG      D/C/E/F  95  89  97  24  komut 1000/   0  yon   -160  (ROTADAN KOPUK)
    +371 ms SAG      D/C/E/F  93  90  98   0  komut 1000/   0  yon   -163  (ROTADAN KOPUK)
    +381 ms SAG      D/C/E/F  96  89  95  16  komut 1000/   0  yon   -166  (ROTADAN KOPUK)
    +391 ms SAG      D/C/E/F  96  87  94  70  komut 1000/   0  yon   -169  (ROTADAN KOPUK)
    +401 ms SAG      D/C/E/F  97  87  91  88  komut 1000/   0  yon   -172  (ROTADAN KOPUK)
    +411 ms SAG      D/C/E/F  97  86  48  91  komut 1000/   0  yon   -175  (ROTADAN KOPUK)
    +413 ms SAG      D/C/E/F  97  86  48  91  komut 1000/   0  yon   -175  (ROTADAN KOPUK)
    +425 ms SAG_BIT  D/C/E/F  93  85   0  87  komut    0/1000  yon   -179  (ROTADAN KOPUK)
    +437 ms T        D/C/E/F  95  86   0  85  komut    0/1000  yon   -183  (ROTADAN KOPUK)
    +447 ms T        D/C/E/F  92  83  49  88  komut    0/1000  yon   -186  (ROTADAN KOPUK)
    +458 ms T        D/C/E/F  94  61  84  86  komut    0/1000  yon   -188  (ROTADAN KOPUK)
    +470 ms T        D/C/E/F  93  20  87  89  komut  414/1000  yon   -190  (ROTADAN KOPUK)
    +483 ms T        D/C/E/F  97   0  86  88  komut  440/1000  yon   -190  (ROTADAN KOPUK)
    +494 ms T        D/C/E/F  97   0  87  87  komut  619/1000  yon   -190  (ROTADAN KOPUK)
    +505 ms T        D/C/E/F 100   0  85  82  komut  696/1000  yon   -190  (ROTADAN KOPUK)
    +517 ms T        D/C/E/F  92   0  85  90  komut  701/1000  yon   -189  (ROTADAN KOPUK)
    +529 ms T        D/C/E/F 100   0  86  87  komut  747/1000  yon   -188  (ROTADAN KOPUK)
    +539 ms T        D/C/E/F  98   0  85  83  komut  764/1000  yon   -187  (ROTADAN KOPUK)
    +549 ms T        D/C/E/F  95   0  83  82  komut  781/1000  yon   -186  (ROTADAN KOPUK)
    +561 ms T        D/C/E/F  92   0  84  84  komut  759/1000  yon   -185  (ROTADAN KOPUK)
    +572 ms T        D/C/E/F  95   7  85  83  komut  753/1000  yon   -184  (ROTADAN KOPUK)
    +583 ms T        D/C/E/F  97  14  88  90  komut  769/1000  yon   -183  (ROTADAN KOPUK)
    +594 ms T        D/C/E/F  96  19  87  84  komut  804/1000  yon   -182  (ROTADAN KOPUK)
    +605 ms T        D/C/E/F  96  24  89  88  komut  803/1000  yon   -182  (ROTADAN KOPUK)
    +615 ms T        D/C/E/F  97  28  91  87  komut  809/1000  yon   -181  (ROTADAN KOPUK)
    +627 ms T        D/C/E/F  99  35  90  85  komut  846/1000  yon   -180  (ROTADAN KOPUK)
    +637 ms T        D/C/E/F  95  42  91  87  komut  903/1000  yon   -179  (ROTADAN KOPUK)
    +647 ms T        D/C/E/F  97  55  91  86  komut  947/1000  yon   -179  (ROTADAN KOPUK)
    +659 ms T        D/C/E/F  95  67  92  87  komut  976/ 983  yon   -178  (ROTADAN KOPUK)
    +670 ms T        D/C/E/F  96  81  92  86  komut 1000/ 944  yon   -177  (ROTADAN KOPUK)
    +681 ms T        D/C/E/F  93  87  92  86  komut 1000/ 916  yon   -177  (ROTADAN KOPUK)
    +692 ms T        D/C/E/F  96  89  93  86  komut 1000/ 929  yon   -176  (ROTADAN KOPUK)
    +703 ms T        D/C/E/F  96  90  91  87  komut  994/ 965  yon   -176  (ROTADAN KOPUK)
    +714 ms T        D/C/E/F  97  90  91  89  komut  979/ 980  yon   -176  (ROTADAN KOPUK)
    +725 ms T        D/C/E/F  93  91  91  89  komut  975/ 984  yon   -176  (ROTADAN KOPUK)
    +736 ms T        D/C/E/F  96  91  91  89  komut  975/ 984  yon   -176  (ROTADAN KOPUK)
    +747 ms T        D/C/E/F  97  90  93  85  komut  978/ 981  yon   -176 rota   -179 hata   +3  rota   571 mm
    +759 ms T        D/C/E/F  98  91  93  85  komut  982/ 977  yon   -176 rota   -179 hata   +2  rota   564 mm
    +769 ms T        D/C/E/F  98  89  91  87  komut  986/ 973  yon   -176 rota   -179 hata   +2  rota   555 mm
    +780 ms T        D/C/E/F  97  90  92  86  komut  976/ 983  yon   -176 rota   -179 hata   +2  rota   547 mm
    +791 ms T        D/C/E/F 100  89  92  73  komut 1000/ 924  yon   -176 rota   -179 hata   +2  rota   539 mm
    +802 ms T        D/C/E/F  97  87  92  57  komut 1000/ 885  yon   -176 rota   -179 hata   +2  rota   531 mm
    +814 ms T        D/C/E/F  97  85  92  54  komut 1000/ 932  yon   -176 rota   -179 hata   +2  rota   524 mm
    +825 ms T        D/C/E/F  96  85  91  65  komut 1000/ 954  yon   -176 rota   -179 hata   +2  rota   512 mm
    +836 ms T        D/C/E/F  97  80  93  86  komut  897/1000  yon   -176 rota   -179 hata   +2  rota   505 mm
    +847 ms T        D/C/E/F  78  74  90  80  komut  880/1000  yon   -177 rota   -179 hata   +2  rota   497 mm
    +855 ms K        D/C/E/F  20  51  86  25  komut  960/ 960  yon   -177 rota   -179 hata   +2  rota   489 mm
    +865 ms K        D/C/E/F   1   8  33   0  komut  960/ 960  yon   -177 rota   -179 hata   +2  rota   481 mm
    +876 ms T        D/C/E/F  48   0   0  39  komut 1000/ 948  yon   -177 rota   -179 hata   +2  rota   473 mm
    +887 ms T        D/C/E/F  95  36  33  82  komut  899/1000  yon   -177 rota   -179 hata   +2  rota   465 mm
    +897 ms T        D/C/E/F  98  59  85  86  komut  878/1000  yon   -177 rota   -179 hata   +2  rota   458 mm
    +908 ms T        D/C/E/F  97  58  88  86  komut  844/1000  yon   -177 rota   -179 hata   +2  rota   450 mm
    +919 ms T        D/C/E/F  95  57  86  83  komut  862/1000  yon   -177 rota   -179 hata   +2  rota   438 mm
    +929 ms T        D/C/E/F  96  57  85  84  komut  877/1000  yon   -177 rota   -179 hata   +2  rota   431 mm
    +939 ms T        D/C/E/F  98  59  85  83  komut  896/1000  yon   -176 rota   -179 hata   +2  rota   424 mm
    +952 ms T        D/C/E/F  98  61  83  84  komut  920/1000  yon   -176 rota   -179 hata   +2  rota   416 mm
    +963 ms T        D/C/E/F  98  70  84  85  komut  961/ 998  yon   -176 rota   -179 hata   +3  rota   407 mm
    +974 ms T        D/C/E/F  97  75  85  85  komut 1000/ 959  yon   -176 rota   -179 hata   +3  rota   398 mm
    +984 ms T        D/C/E/F 100  77  83  85  komut 1000/ 944  yon   -175 rota   -179 hata   +3  rota   391 mm
    +996 ms T        D/C/E/F  98  80  84  85  komut 1000/ 930  yon   -175 rota   -179 hata   +4  rota   383 mm
   +1011 ms T        D/C/E/F  98  81  80  86  komut 1000/ 958  yon   -175 rota   -179 hata   +4  rota   372 mm
   +1021 ms T        D/C/E/F  96  82  75  86  komut 1000/ 943  yon   -175 rota   -179 hata   +4  rota   365 mm
   +1031 ms T        D/C/E/F  96  85  74  87  komut 1000/ 928  yon   -175 rota   -179 hata   +4  rota   358 mm
   +1043 ms T        D/C/E/F  97  87  72  86  komut 1000/ 911  yon   -175 rota   -179 hata   +4  rota   349 mm
   +1054 ms T        D/C/E/F  96  86  72  88  komut 1000/ 928  yon   -175 rota   -179 hata   +4  rota   338 mm
   +1065 ms T        D/C/E/F  96  87  72  84  komut 1000/ 932  yon   -175 rota   -179 hata   +4  rota   330 mm
   +1076 ms T        D/C/E/F  95  88  71  88  komut 1000/ 928  yon   -175 rota   -179 hata   +4  rota   322 mm
   +1086 ms T        D/C/E/F  97  90  74  85  komut 1000/ 927  yon   -175 rota   -179 hata   +3  rota   314 mm
   +1096 ms T        D/C/E/F  96  90  75  90  komut 1000/ 946  yon   -175 rota   -179 hata   +3  rota   306 mm
   +1107 ms T        D/C/E/F  97  91  77  89  komut 1000/ 955  yon   -176 rota   -179 hata   +3  rota   298 mm
   +1119 ms T        D/C/E/F  97  90  79  85  komut  993/ 966  yon   -176 rota   -179 hata   +3  rota   288 mm
   +1129 ms T        D/C/E/F  98  92  83  89  komut  983/ 976  yon   -176 rota   -179 hata   +2  rota   279 mm
   +1142 ms T        D/C/E/F  97  91  87  84  komut  949/1000  yon   -176 rota   -179 hata   +2  rota   272 mm
   +1154 ms T        D/C/E/F  98  91  88  89  komut  935/1000  yon   -176 rota   -179 hata   +2  rota   263 mm
   +1164 ms T        D/C/E/F  97  88  89  88  komut  966/ 993  yon   -177 rota   -179 hata   +2  rota   253 mm
   +1177 ms T        D/C/E/F  97  87  89  84  komut  975/ 984  yon   -177 rota   -178 hata   +2  rota   246 mm
   +1198 ms T        D/C/E/F  96  86  90  84  komut  973/ 986  yon   -177 rota   -179 hata   +2  rota   242 mm
   +1212 ms T        D/C/E/F  98  82  93  89  komut  904/1000  yon   -177 rota   -179 hata   +2  rota   218 mm
   +1223 ms T        D/C/E/F  98  80  93  88  komut  924/1000  yon   -177 rota   -178 hata   +2  rota   208 mm
   +1234 ms T        D/C/E/F  99  78  92  85  komut  919/1000  yon   -177 rota   -178 hata   +2  rota   200 mm
   +1244 ms T        D/C/E/F  96  78  92  86  komut  931/1000  yon   -177 rota   -179 hata   +2  rota   190 mm
   +1254 ms T        D/C/E/F  98  78  92  85  komut  946/1000  yon   -177 rota   -178 hata   +2  rota   183 mm
   +1266 ms T        D/C/E/F  97  80  91  87  komut  954/1000  yon   -176 rota   -178 hata   +2  rota   175 mm
   +1276 ms T        D/C/E/F  97  84  91  86  komut  969/ 990  yon   -176 rota   -178 hata   +2  rota   167 mm
   +1288 ms T        D/C/E/F  93  84  91  87  komut  978/ 981  yon   -176 rota   -178 hata   +2  rota   157 mm
   +1298 ms T        D/C/E/F  87  85  91  84  komut  974/ 985  yon   -176 rota   -178 hata   +2  rota   148 mm
   +1311 ms T        D/C/E/F  89  85  89  79  komut 1000/ 940  yon   -176 rota   -178 hata   +3  rota   140 mm
   +1318 ms SAG_BAS  D/C/E/F  93  85  87  27  komut 1000/-1000  yon   -176 rota   -178 hata   +3  rota   135 mm
   +1329 ms SAG      D/C/E/F  95  81  46   0  komut 1000/-1000  yon   -176 rota   -178 hata   +3  rota   125 mm
   +1339 ms SAG      D/C/E/F  92  83   0  33  komut 1000/-1000  yon   -176 rota   -178 hata   +3  rota   119 mm
   +1349 ms SAG      D/C/E/F  93  84  11  78  komut 1000/-1000  yon   -176 rota   -178 hata   +3  rota   111 mm
   +1359 ms SAG      D/C/E/F  96  86  70  84  komut 1000/-1000  yon   -176 rota   -178 hata   +3  rota   106 mm
   +1370 ms SAG      D/C/E/F  96  85  88  84  komut 1000/   0  yon   -176 rota   -178 hata   +2  rota   103 mm
   +1380 ms SAG      D/C/E/F  90  83  90  86  komut 1000/   0  yon   -177 rota   -178 hata   +2  rota    99 mm
   +1391 ms SAG      D/C/E/F  90  82  88  86  komut 1000/   0  yon   -178 rota   -178 hata   +0  rota    93 mm
   +1401 ms SAG      D/C/E/F 100  87  91  88  komut 1000/   0  yon   -179 rota   -178 hata   -0  rota    91 mm
   +1411 ms SAG      D/C/E/F  98  89  90  90  komut 1000/   0  yon   -180 rota   -178 hata   -2  rota    87 mm
   +1421 ms SAG      D/C/E/F  95  88  90  90  komut 1000/   0  yon   -182 rota   -178 hata   -4  rota    81 mm
   +1431 ms SAG      D/C/E/F 100  91  87  89  komut 1000/   0  yon   -183 rota   -178 hata   -5  rota    78 mm
   +1441 ms SAG      D/C/E/F  96  88  88  87  komut 1000/   0  yon   -185 rota   -179 hata   -6  rota    74 mm
   +1452 ms SAG      D/C/E/F  96  88  89  95  komut 1000/   0  yon   -187 rota   -177 hata   -9  rota    68 mm
   +1462 ms SAG      D/C/E/F 100  86  88  88  komut 1000/   0  yon   -189 rota   -178 hata  -11  rota    65 mm
   +1472 ms SAG      D/C/E/F  94  88  84  89  komut 1000/   0  yon   -191 rota   -178 hata  -13  rota    62 mm
   +1482 ms SAG      D/C/E/F  94  90  88  90  komut 1000/   0  yon   -193 rota   -178 hata  -15  rota    58 mm
   +1492 ms SAG      D/C/E/F  98  88  84  85  komut 1000/   0  yon   -196 rota   -178 hata  -17  rota    54 mm
   +1502 ms SAG      D/C/E/F  92  88  84  92  komut 1000/   0  yon   -198 rota   -178 hata  -20  rota    50 mm
   +1513 ms SAG      D/C/E/F 100  90  87  86  komut 1000/   0  yon   -201 rota   -178 hata  -23  rota    44 mm
   +1523 ms SAG      D/C/E/F  94  88  86  92  komut 1000/   0  yon   -203 rota   -177 hata  -26  rota    39 mm
   +1534 ms SAG      D/C/E/F  97  90  89  93  komut 1000/   0  yon   -206 rota   -178 hata  -27  rota    37 mm
   +1544 ms SAG      D/C/E/F 100  90  86  85  komut 1000/   0  yon   -208 rota   -177 hata  -31  rota    32 mm
   +1555 ms SAG      D/C/E/F  93  90  89  94  komut 1000/   0  yon   -211 rota   -185 hata  -26  rota   131 mm
   +1566 ms SAG      D/C/E/F 100  92  87  87  komut 1000/   0  yon   -214 rota   -189 hata  -25  rota   170 mm
   +1576 ms SAG      D/C/E/F  96  93  90  91  komut 1000/   0  yon   -217  (ROTADAN KOPUK)
   +1586 ms SAG      D/C/E/F  98  93  89  93  komut 1000/   0  yon   -219  (ROTADAN KOPUK)
   +1596 ms SAG      D/C/E/F 100  93  91  87  komut 1000/   0  yon   -222  (ROTADAN KOPUK)
   +1606 ms SAG      D/C/E/F  95  93  92  93  komut 1000/   0  yon   -225  (ROTADAN KOPUK)
   +1617 ms SAG      D/C/E/F  94  94  91  91  komut 1000/   0  yon   -228  (ROTADAN KOPUK)
   +1628 ms SAG      D/C/E/F  99  94  93  87  komut 1000/   0  yon   -231  (ROTADAN KOPUK)
   +1638 ms SAG      D/C/E/F  95  96  93  91  komut 1000/   0  yon   -234  (ROTADAN KOPUK)
   +1648 ms SAG      D/C/E/F  95  94  95  88  komut 1000/   0  yon   -237  (ROTADAN KOPUK)
   +1659 ms SAG      D/C/E/F  96  95  96  91  komut 1000/   0  yon   -241  (ROTADAN KOPUK)
   +1670 ms SAG      D/C/E/F  94  95  97  84  komut 1000/   0  yon   -244  (ROTADAN KOPUK)
   +1681 ms SAG      D/C/E/F  96  95  98  53  komut 1000/   0  yon   -248  (ROTADAN KOPUK)
   +1691 ms SAG      D/C/E/F  93  95  98   5  komut 1000/   0  yon   -250  (ROTADAN KOPUK)
   +1701 ms SAG      D/C/E/F  95  95  98   0  komut 1000/   0  yon   -254  (ROTADAN KOPUK)
   +1712 ms SAG      D/C/E/F  96  95  98  42  komut 1000/   0  yon   -256  (ROTADAN KOPUK)
   +1724 ms SAG      D/C/E/F  95  95  99  92  komut 1000/   0  yon   -260  (ROTADAN KOPUK)
   +1734 ms SAG      D/C/E/F  95  95  95  91  komut 1000/   0  yon   -263 rota   -299 hata  +35  rota  1457 mm
   +1744 ms SAG      D/C/E/F  96  98  61  91  komut 1000/   0  yon   -266 rota   -299 hata  +33  rota  1461 mm
   +1749 ms SAG      D/C/E/F  96  97   6  91  komut 1000/   0  yon   -267 rota   -299 hata  +31  rota  1463 mm
   +1760 ms SAG_BIT  D/C/E/F  93  95   3  89  komut    0/1000  yon   -271 rota   -299 hata  +28  rota  1468 mm
   +1770 ms T        D/C/E/F  92  90  53  87  komut    0/1000  yon   -274 rota   -299 hata  +25  rota  1472 mm
   +1782 ms T        D/C/E/F  91  78  89  87  komut    0/1000  yon   -278 rota   -300 hata  +22  rota  1477 mm
   +1792 ms T        D/C/E/F  93  26  94  89  komut    0/1000  yon   -280 rota   -299 hata  +19  rota  1482 mm
   +1802 ms T        D/C/E/F  95   0  94  88  komut    0/1000  yon   -281 rota   -300 hata  +18  rota  1486 mm
   +1813 ms T        D/C/E/F  99   7  96  86  komut  455/1000  yon   -282 rota   -300 hata  +18  rota  1490 mm
   +1824 ms T        D/C/E/F 100  21  95  90  komut  663/1000  yon   -282 rota   -300 hata  +18  rota  1493 mm
   +1834 ms T        D/C/E/F  99  36  92  83  komut  841/1000  yon   -281 rota   -299 hata  +18  rota  1497 mm
   +1845 ms T        D/C/E/F  97  29  91  87  komut  852/1000  yon   -280 rota   -300 hata  +19  rota  1502 mm
   +1857 ms T        D/C/E/F 100  21  89  82  komut  826/1000  yon   -279 rota   -299 hata  +20  rota  1506 mm
   +1868 ms T        D/C/E/F  98   9  90  86  komut  749/1000  yon   -278 rota   -300 hata  +22  rota  1511 mm
   +1879 ms T        D/C/E/F 100   2  89  86  komut  681/1000  yon   -277 rota   -300 hata  +22  rota  1516 mm
   +1889 ms T        D/C/E/F  94   0  87  86  komut  686/1000  yon   -276 rota   -300 hata  +23  rota  1521 mm
   +1899 ms T        D/C/E/F  91   0  85  83  komut  712/1000  yon   -276 rota   -300 hata  +24  rota  1528 mm
   +1911 ms T        D/C/E/F  96   0  90  91  komut  689/1000  yon   -275 rota   -300 hata  +25  rota  1534 mm
   +1922 ms T        D/C/E/F  98   0  86  87  komut  688/1000  yon   -274 rota   -300 hata  +26  rota  1539 mm
   +1935 ms T        D/C/E/F  99   0  86  88  komut  694/1000  yon   -273 rota   -300 hata  +26  rota  1549 mm
   +1945 ms T        D/C/E/F 100   0  85  87  komut  718/1000  yon   -273 rota   -300 hata  +27  rota  1555 mm
   +1957 ms T        D/C/E/F  99   0  86  86  komut  727/1000  yon   -272 rota   -299 hata  +28  rota  1561 mm
   +1967 ms T        D/C/E/F  99   3  84  86  komut  765/1000  yon   -271 rota   -299 hata  +28  rota  1570 mm
   +1979 ms T        D/C/E/F  97  12  85  87  komut  803/1000  yon   -270 rota   -299 hata  +29  rota  1576 mm
   +1989 ms T        D/C/E/F  95  23  85  88  komut  856/1000  yon   -269 rota   -299 hata  +30  rota  1583 mm
   +1999 ms T        D/C/E/F  97  32  85  88  komut  884/1000  yon   -268 rota   -299 hata  +31  rota  1590 mm
   +2011 ms T        D/C/E/F  94  46  83  88  komut  947/1000  yon   -267 rota   -299 hata  +32  rota  1597 mm
   +2023 ms T        D/C/E/F  94  70  82  87  komut 1000/ 913  yon   -266 rota   -299 hata  +32  rota  1607 mm
   +2034 ms T        D/C/E/F  94  77  81  87  komut 1000/ 897  yon   -266 rota   -299 hata  +33  rota  1614 mm
   +2044 ms T        D/C/E/F  94  80  75  69  komut 1000/ 884  yon   -266 rota   -299 hata  +33  rota  1621 mm
   +2052 ms SAG_BAS  D/C/E/F  93  81  75   8  komut 1000/-1000  yon   -265 rota   -299 hata  +34  rota  1625 mm
   +2062 ms SAG      D/C/E/F  92  80  44   0  komut 1000/-1000  yon   -265 rota   -299 hata  +34  rota  1636 mm
   +2086 ms SAG      D/C/E/F  94  85   0  41  komut 1000/-1000  yon   -265 rota   -299 hata  +34  rota  1643 mm
   +2096 ms SAG      D/C/E/F  94  90  84  82  komut 1000/   0  yon   -266 rota   -299 hata  +34  rota  1653 mm
   +2108 ms SAG      D/C/E/F  93  93  87  88  komut 1000/   0  yon   -266 rota   -299 hata  +33  rota  1658 mm
   +2119 ms SAG      D/C/E/F  91  95  88  88  komut 1000/   0  yon   -267 rota   -300 hata  +32  rota  1661 mm
   +2129 ms SAG      D/C/E/F  93  97  84  89  komut 1000/   0  yon   -269 rota   -300 hata  +31  rota  1665 mm
   +2139 ms SAG      D/C/E/F  97  98  70  85  komut 1000/   0  yon   -270 rota   -300 hata  +29  rota  1670 mm
```

### 2. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (5.13 - 17.87 sn)
Yer: rota 2497 mm: onceki eleman 5 R90C (329 mm geride), sonraki 7 R90C (243 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1264 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan +90 derece farkli
- geri girdigi yer: rota 3920 mm, eleman 9 L90C'den 128 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 1488 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+61 derece, 271 ms); burada beklenen eleman 12 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 8/70/87/86
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -111 ms T        D/C/E/F  97  83  93  86  komut  912/1000  yon   -448 rota   -448 hata   +0  rota  2410 mm
     -99 ms T        D/C/E/F  98  87  92  87  komut  987/ 972  yon   -448 rota   -448 hata   +0  rota  2422 mm
     -88 ms T        D/C/E/F  96  86  92  88  komut  970/ 989  yon   -448 rota   -448 hata   +0  rota  2430 mm
     -77 ms T        D/C/E/F  99  87  91  87  komut 1000/ 954  yon   -448 rota   -448 hata   +0  rota  2438 mm
     -65 ms T        D/C/E/F  96  86  93  88  komut  945/1000  yon   -448 rota   -448 hata   +0  rota  2448 mm
     -54 ms T        D/C/E/F  99  86  91  86  komut 1000/ 956  yon   -448 rota   -448 hata   +1  rota  2457 mm
     -44 ms T        D/C/E/F 100  87  93  87  komut  946/1000  yon   -448 rota   -448 hata   +1  rota  2465 mm
     -34 ms T        D/C/E/F  96  88  93  86  komut  993/ 966  yon   -447 rota   -448 hata   +1  rota  2471 mm
     -24 ms T        D/C/E/F  98  87  92  89  komut  966/ 993  yon   -447 rota   -448 hata   +1  rota  2480 mm
     -13 ms T        D/C/E/F  97  87  93  87  komut  971/ 988  yon   -447 rota   -448 hata   +1  rota  2488 mm
      +0 ms T        D/C/E/F  96  86  92  87  komut  947/1000  yon   -447 rota   -448 hata   +1  rota  2497 mm
     +11 ms T        D/C/E/F  97  83  93  87  komut  919/1000  yon   -447 rota   -448 hata   +1  rota  2507 mm
     +22 ms T        D/C/E/F  96  81  91  84  komut  944/1000  yon   -447 rota   -448 hata   +1  rota  2515 mm
     +34 ms T        D/C/E/F  97  82  93  87  komut  939/1000  yon   -447 rota   -449 hata   +1  rota  2523 mm
     +45 ms T        D/C/E/F  97  81  90  87  komut  952/1000  yon   -447 rota   -450 hata   +3  rota  2530 mm
     +55 ms T        D/C/E/F  96  81  90  86  komut  967/ 992  yon   -447 rota   -452 hata   +5  rota  2541 mm
     +66 ms T        D/C/E/F  96  81  90  86  komut  971/ 988  yon   -447 rota   -454 hata   +7  rota  2549 mm
     +77 ms T        D/C/E/F  98  82  87  86  komut 1000/ 956  yon   -447 rota   -455 hata   +8  rota  2557 mm
     +87 ms T        D/C/E/F  96  83  87  87  komut 1000/ 952  yon   -447 rota   -456 hata   +9  rota  2564 mm
    +100 ms SOL_BAS  D/C/E/F  32  82  85  86  komut -1000/1000  yon   -447 rota   -456 hata  +10  rota  2572 mm
    +110 ms SOL      D/C/E/F   0  58  81  87  komut -1000/1000  yon   -446 rota   -456 hata  +10  rota  2584 mm
    +122 ms SOL      D/C/E/F  26   7  81  84  komut -1000/1000  yon   -446 rota   -454 hata   +8  rota  2592 mm
    +149 ms SOL      D/C/E/F  95  81  85  86  komut    0/1000  yon   -446 rota   -451 hata   +5  rota  2599 mm
    +159 ms SOL      D/C/E/F  99  82  84  85  komut    0/1000  yon   -445 rota   -445 hata   +0  rota  2611 mm
    +169 ms SOL      D/C/E/F  94  61  83  82  komut    0/1000  yon   -444 rota   -444 hata   +0  rota  2613 mm
    +179 ms SOL      D/C/E/F 100  50  84  86  komut    0/1000  yon   -443 rota   -442 hata   -1  rota  2619 mm
    +189 ms SOL      D/C/E/F  94  52  82  83  komut    0/1000  yon   -441 rota   -440 hata   -1  rota  2622 mm
    +201 ms SOL      D/C/E/F 100  66  83  90  komut    0/1000  yon   -439 rota   -439 hata   -0  rota  2629 mm
    +211 ms SOL      D/C/E/F 100  82  86  87  komut    0/1000  yon   -437 rota   -438 hata   +0  rota  2632 mm
    +221 ms SOL      D/C/E/F  97  85  86  87  komut    0/1000  yon   -435 rota   -438 hata   +2  rota  2632 mm
    +231 ms SOL      D/C/E/F 100  90  85  87  komut    0/1000  yon   -433 rota   -438 hata   +4  rota  2632 mm
    +241 ms SOL      D/C/E/F  95  88  86  87  komut    0/1000  yon   -431 rota   -437 hata   +6  rota  2632 mm
    +251 ms SOL      D/C/E/F  98  89  84  84  komut    0/1000  yon   -429 rota   -438 hata   +9  rota  2634 mm
    +261 ms SOL      D/C/E/F 100  93  82  85  komut    0/1000  yon   -427 rota   -439 hata  +12  rota  2638 mm
    +272 ms SOL      D/C/E/F  96  91  87  91  komut    0/1000  yon   -424 rota   -439 hata  +15  rota  2642 mm
    +282 ms SOL      D/C/E/F 100  95  85  84  komut    0/1000  yon   -422 rota   -441 hata  +19  rota  2646 mm
    +292 ms SOL      D/C/E/F 100  93  88  91  komut    0/1000  yon   -419 rota   -441 hata  +22  rota  2648 mm
    +302 ms SOL      D/C/E/F  97  92  86  85  komut    0/1000  yon   -417 rota   -442 hata  +25  rota  2652 mm
    +313 ms SOL      D/C/E/F 100  95  89  84  komut    0/1000  yon   -414 rota   -442 hata  +28  rota  2682 mm
    +323 ms SOL      D/C/E/F 100  95  89  88  komut    0/1000  yon   -411 rota   -436 hata  +25  rota  2761 mm
    +334 ms SOL      D/C/E/F 100  97  91  85  komut    0/1000  yon   -408  (ROTADAN KOPUK)
    +344 ms SOL      D/C/E/F  98  95  91  85  komut    0/1000  yon   -405  (ROTADAN KOPUK)
    +355 ms SOL      D/C/E/F  98  96  93  88  komut    0/1000  yon   -402  (ROTADAN KOPUK)
    +365 ms SOL      D/C/E/F  98  96  93  85  komut    0/1000  yon   -399  (ROTADAN KOPUK)
    +375 ms SOL      D/C/E/F  98  96  93  87  komut    0/1000  yon   -396  (ROTADAN KOPUK)
    +385 ms SOL      D/C/E/F  98  97  95  85  komut    0/1000  yon   -393  (ROTADAN KOPUK)
    +396 ms SOL      D/C/E/F  95  96  96  85  komut    0/1000  yon   -389  (ROTADAN KOPUK)
    +406 ms SOL      D/C/E/F  71  96  98  85  komut    0/1000  yon   -386  (ROTADAN KOPUK)
    +417 ms SOL      D/C/E/F  15  96  97  87  komut    0/1000  yon   -383  (ROTADAN KOPUK)
    +427 ms SOL      D/C/E/F   0  95  96  85  komut    0/1000  yon   -380  (ROTADAN KOPUK)
    +438 ms SOL      D/C/E/F  26  97  97  85  komut    0/1000  yon   -377 rota   -358 hata  -19  rota  3913 mm
    +448 ms SOL      D/C/E/F  84  96  96  84  komut    0/1000  yon   -373 rota   -358 hata  -15  rota  3917 mm
    +458 ms SOL      D/C/E/F  97  88  96  85  komut    0/1000  yon   -371 rota   -358 hata  -12  rota  3921 mm
    +468 ms SOL      D/C/E/F  98  41  96  85  komut    0/1000  yon   -368 rota   -358 hata   -9  rota  3925 mm
    +470 ms SOL      D/C/E/F  98  41  96  85  komut    0/1000  yon   -368 rota   -358 hata   -9  rota  3925 mm
    +482 ms SOL_BIT  D/C/E/F  98   1  95  83  komut 1000/   0  yon   -363 rota   -358 hata   -5  rota  3931 mm
    +492 ms T        D/C/E/F  96   9  91  80  komut 1000/   0  yon   -360 rota   -358 hata   -2  rota  3934 mm
    +503 ms T        D/C/E/F  93  58  89  81  komut 1000/   0  yon   -357 rota   -358 hata   +1  rota  3938 mm
    +515 ms T        D/C/E/F  97  89  48  82  komut 1000/   0  yon   -354 rota   -358 hata   +3  rota  3943 mm
    +525 ms T        D/C/E/F  95  89  16  86  komut 1000/ 402  yon   -354 rota   -358 hata   +4  rota  3946 mm
    +536 ms T        D/C/E/F  97  93   1  89  komut 1000/ 407  yon   -353 rota   -358 hata   +5  rota  3951 mm
    +548 ms T        D/C/E/F  99  91   0  91  komut 1000/ 546  yon   -353 rota   -358 hata   +5  rota  3954 mm
    +558 ms T        D/C/E/F  97  91   0  87  komut 1000/ 685  yon   -353 rota   -358 hata   +5  rota  3960 mm
    +568 ms T        D/C/E/F  98  90   0  90  komut 1000/ 699  yon   -354 rota   -358 hata   +5  rota  3965 mm
    +579 ms T        D/C/E/F  96  88   0  91  komut 1000/ 745  yon   -354 rota   -358 hata   +4  rota  3970 mm
    +589 ms T        D/C/E/F 100  87   0  83  komut 1000/ 749  yon   -355 rota   -358 hata   +3  rota  3975 mm
    +600 ms T        D/C/E/F  92  86  12  98  komut 1000/ 840  yon   -356 rota   -358 hata   +2  rota  3980 mm
    +610 ms T        D/C/E/F 100  86  27  80  komut 1000/ 851  yon   -358 rota   -358 hata   +1  rota  3986 mm
    +622 ms T        D/C/E/F  93  83  46  87  komut  961/ 998  yon   -359 rota   -358 hata   -0  rota  3991 mm
    +633 ms T        D/C/E/F  95  84  68  79  komut  928/1000  yon   -360 rota   -358 hata   -1  rota  3998 mm
    +645 ms T        D/C/E/F  95  81  80  84  komut  860/1000  yon   -361 rota   -358 hata   -2  rota  4006 mm
    +657 ms T        D/C/E/F 100  75  81  87  komut  880/1000  yon   -361 rota   -358 hata   -3  rota  4013 mm
    +668 ms T        D/C/E/F  96  67  82  85  komut  860/1000  yon   -362 rota   -358 hata   -3  rota  4021 mm
    +679 ms T        D/C/E/F  98  59  84  86  komut  837/1000  yon   -362 rota   -358 hata   -3  rota  4029 mm
    +689 ms T        D/C/E/F  96  50  82  84  komut  825/1000  yon   -362 rota   -358 hata   -4  rota  4037 mm
    +701 ms T        D/C/E/F  95  41  83  87  komut  794/1000  yon   -362 rota   -358 hata   -3  rota  4044 mm
    +711 ms T        D/C/E/F  94  40  83  85  komut  817/1000  yon   -362 rota   -358 hata   -3  rota  4051 mm
    +722 ms T        D/C/E/F  96  40  84  87  komut  831/1000  yon   -361 rota   -358 hata   -3  rota  4058 mm
    +735 ms T        D/C/E/F  96  42  84  84  komut  853/1000  yon   -361 rota   -358 hata   -3  rota  4068 mm
    +746 ms T        D/C/E/F  95  45  83  87  komut  875/1000  yon   -360 rota   -358 hata   -2  rota  4075 mm
    +756 ms T        D/C/E/F  94  52  83  86  komut  912/1000  yon   -360 rota   -358 hata   -2  rota  4082 mm
    +769 ms T        D/C/E/F  97  57  85  84  komut  919/1000  yon   -360 rota   -358 hata   -1  rota  4090 mm
    +783 ms T        D/C/E/F  95  64  85  86  komut  944/1000  yon   -359 rota   -358 hata   -1  rota  4100 mm
    +795 ms T        D/C/E/F  95  69  85  84  komut  972/ 987  yon   -359 rota   -358 hata   -1  rota  4110 mm
    +806 ms T        D/C/E/F  96  74  86  86  komut  985/ 974  yon   -358 rota   -358 hata   -0  rota  4118 mm
    +816 ms T        D/C/E/F  97  78  84  86  komut 1000/ 951  yon   -358 rota   -358 hata   +0  rota  4126 mm
    +826 ms T        D/C/E/F  96  83  85  86  komut 1000/ 939  yon   -358 rota   -358 hata   +0  rota  4133 mm
    +839 ms T        D/C/E/F  96  88  85  86  komut 1000/ 959  yon   -358 rota   -358 hata   +1  rota  4142 mm
    +849 ms T        D/C/E/F  96  90  82  87  komut 1000/ 922  yon   -357 rota   -358 hata   +1  rota  4151 mm
    +859 ms T        D/C/E/F  96  91  80  87  komut 1000/ 913  yon   -357 rota   -358 hata   +1  rota  4158 mm
    +871 ms T        D/C/E/F  96  91  77  87  komut 1000/ 919  yon   -357 rota   -358 hata   +1  rota  4166 mm
    +883 ms T        D/C/E/F  94  91  78  87  komut 1000/ 928  yon   -357 rota   -358 hata   +1  rota  4173 mm
    +894 ms T        D/C/E/F  95  91  75  79  komut 1000/ 886  yon   -358 rota   -358 hata   +1  rota  4185 mm
    +906 ms SAG_BAS  D/C/E/F  94  93  71  26  komut 1000/-1000  yon   -358 rota   -358 hata   +1  rota  4193 mm
    +916 ms SAG      D/C/E/F  95  92  45   0  komut 1000/-1000  yon   -358 rota   -358 hata   +0  rota  4201 mm
    +926 ms SAG      D/C/E/F  93  88   7  16  komut 1000/-1000  yon   -358 rota   -358 hata   +0  rota  4208 mm
    +937 ms SAG      D/C/E/F  94  92  58  69  komut 1000/-1000  yon   -358 rota   -359 hata   +0  rota  4215 mm
    +947 ms SAG      D/C/E/F 100  96  91  83  komut 1000/   0  yon   -359 rota   -359 hata   +0  rota  4220 mm
    +958 ms SAG      D/C/E/F 100  98  95  85  komut 1000/   0  yon   -360 rota   -360 hata   +0  rota  4224 mm
    +968 ms SAG      D/C/E/F  92  94  94  84  komut 1000/   0  yon   -361 rota   -361 hata   -0  rota  4228 mm
    +978 ms SAG      D/C/E/F  97  94  94  82  komut 1000/   0  yon   -362 rota   -362 hata   -0  rota  4233 mm
    +988 ms SAG      D/C/E/F 100  95  98  88  komut 1000/   0  yon   -363 rota   -363 hata   -0  rota  4236 mm
    +999 ms SAG      D/C/E/F  99  94  98  89  komut 1000/   0  yon   -365 rota   -365 hata   -0  rota  4242 mm
   +1009 ms SAG      D/C/E/F  99  94 100  93  komut 1000/   0  yon   -367 rota   -366 hata   -1  rota  4245 mm
   +1019 ms SAG      D/C/E/F 100  92  96  91  komut 1000/   0  yon   -369 rota   -368 hata   -1  rota  4249 mm
   +1031 ms SAG      D/C/E/F  94  90  95  94  komut 1000/   0  yon   -371 rota   -370 hata   -0  rota  4254 mm
   +1055 ms SAG      D/C/E/F  96  92  97  87  komut 1000/   0  yon   -373 rota   -373 hata   -0  rota  4258 mm
   +1065 ms SAG      D/C/E/F  99  87  91  94  komut 1000/   0  yon   -379 rota   -378 hata   -0  rota  4267 mm
   +1075 ms SAG      D/C/E/F  98  82  90  84  komut 1000/   0  yon   -381 rota   -381 hata   -0  rota  4272 mm
   +1085 ms SAG      D/C/E/F  91  83  93  95  komut 1000/   0  yon   -383 rota   -383 hata   +0  rota  4276 mm
   +1095 ms SAG      D/C/E/F 100  84  89  89  komut 1000/   0  yon   -386 rota   -386 hata   +0  rota  4281 mm
   +1105 ms SAG      D/C/E/F  91  83  88  96  komut 1000/   0  yon   -388 rota   -388 hata   -0  rota  4283 mm
   +1115 ms SAG      D/C/E/F  92  83  88  86  komut 1000/   0  yon   -391 rota   -390 hata   -1  rota  4288 mm
   +1125 ms SAG      D/C/E/F  97  83  85  95  komut 1000/   0  yon   -393 rota   -392 hata   -1  rota  4291 mm
   +1135 ms SAG      D/C/E/F  90  84  89  89  komut 1000/   0  yon   -396 rota   -395 hata   -1  rota  4296 mm
   +1146 ms SAG      D/C/E/F  97  83  85  89  komut 1000/   0  yon   -398 rota   -397 hata   -1  rota  4299 mm
   +1156 ms SAG      D/C/E/F  96  82  88  94  komut 1000/   0  yon   -401 rota   -399 hata   -2  rota  4303 mm
   +1166 ms SAG      D/C/E/F  95  83  85  88  komut 1000/   0  yon   -404 rota   -402 hata   -2  rota  4308 mm
   +1176 ms SAG      D/C/E/F  93  81  88  96  komut 1000/   0  yon   -406 rota   -407 hata   +0  rota  4316 mm
   +1187 ms SAG      D/C/E/F  97  84  84  89  komut 1000/   0  yon   -410 rota   -411 hata   +1  rota  4324 mm
   +1199 ms SAG      D/C/E/F  92  84  87  94  komut 1000/   0  yon   -413 rota   -414 hata   +0  rota  4328 mm
   +1209 ms SAG      D/C/E/F  98  85  84  91  komut 1000/   0  yon   -416 rota   -416 hata   -1  rota  4332 mm
   +1219 ms SAG      D/C/E/F  93  87  87  92  komut 1000/   0  yon   -419 rota   -418 hata   -1  rota  4336 mm
   +1232 ms SAG      D/C/E/F  96  88  86  34  komut 1000/   0  yon   -423 rota   -421 hata   -2  rota  4340 mm
   +1243 ms SAG      D/C/E/F  96  89  87   0  komut 1000/   0  yon   -426 rota   -425 hata   -2  rota  4348 mm
   +1253 ms SAG      D/C/E/F  98  91  87   2  komut 1000/   0  yon   -430 rota   -430 hata   +0  rota  4356 mm
   +1263 ms SAG      D/C/E/F  96  90  87  47  komut 1000/   0  yon   -432 rota   -433 hata   +1  rota  4362 mm
   +1273 ms SAG      D/C/E/F  98  92  88  88  komut 1000/   0  yon   -435 rota   -435 hata   -0  rota  4366 mm
   +1284 ms SAG      D/C/E/F  97  95  86  90  komut 1000/   0  yon   -439 rota   -438 hata   -1  rota  4372 mm
   +1292 ms SAG      D/C/E/F 100  96  48  88  komut 1000/   0  yon   -441 rota   -441 hata   -1  rota  4376 mm
   +1302 ms SAG_BIT  D/C/E/F  97  96   2  90  komut    0/1000  yon   -445 rota   -444 hata   -1  rota  4388 mm
   +1314 ms T        D/C/E/F  95  94   0  87  komut    0/1000  yon   -448 rota   -446 hata   -2  rota  4394 mm
   +1324 ms T        D/C/E/F  94  92  36  88  komut    0/1000  yon   -451 rota   -447 hata   -4  rota  4401 mm
   +1334 ms T        D/C/E/F  93  90  82  86  komut    0/1000  yon   -453 rota   -447 hata   -6  rota  4405 mm
   +1344 ms T        D/C/E/F  94  66  90  90  komut    0/1000  yon   -455 rota   -448 hata   -7  rota  4408 mm
   +1354 ms T        D/C/E/F  98  26  91  86  komut  416/1000  yon   -456 rota   -448 hata   -8  rota  4412 mm
   +1365 ms T        D/C/E/F  98   7  93  86  komut  497/1000  yon   -456 rota   -448 hata   -8  rota  4416 mm
   +1376 ms T        D/C/E/F 100   2  93  89  komut  607/1000  yon   -456 rota   -448 hata   -7  rota  4419 mm
   +1387 ms T        D/C/E/F  98   1  91  89  komut  704/1000  yon   -455 rota   -448 hata   -7  rota  4425 mm
   +1399 ms T        D/C/E/F  97   4  91  83  komut  768/1000  yon   -454 rota   -448 hata   -5  rota  4430 mm
   +1410 ms T        D/C/E/F  99  18  93  86  komut  839/1000  yon   -452 rota   -448 hata   -4  rota  4435 mm
   +1421 ms T        D/C/E/F  97  34  92  85  komut  938/1000  yon   -451 rota   -448 hata   -3  rota  4440 mm
   +1432 ms T        D/C/E/F  94  59  92  86  komut 1000/ 936  yon   -450 rota   -448 hata   -1  rota  4447 mm
   +1443 ms T        D/C/E/F  93  78  89  90  komut 1000/ 861  yon   -449 rota   -448 hata   -0  rota  4478 mm
   +1455 ms T        D/C/E/F  90  86  80  90  komut 1000/ 880  yon   -448 rota   -448 hata   +0  rota  4508 mm
   +1465 ms T        D/C/E/F  92  88  76  90  komut 1000/ 874  yon   -448 rota   -448 hata   +0  rota  4530 mm
   +1476 ms T        D/C/E/F  91  87  70  89  komut 1000/ 864  yon   -448 rota   -448 hata   +1  rota  4537 mm
   +1487 ms T        D/C/E/F  92  86  66  89  komut 1000/ 877  yon   -447 rota   -448 hata   +1  rota  4545 mm
   +1498 ms T        D/C/E/F  92  85  63  89  komut 1000/ 904  yon   -448 rota   -448 hata   +1  rota  4553 mm
   +1510 ms T        D/C/E/F  93  85  64  90  komut 1000/ 924  yon   -448 rota   -448 hata   +0  rota  4560 mm
   +1520 ms T        D/C/E/F  93  84  70  90  komut  982/ 977  yon   -448 rota   -448 hata   +0  rota  4728 mm
   +1532 ms T        D/C/E/F  92  85  78  88  komut  959/1000  yon   -448 rota   -448 hata   -0  rota  4920 mm
   +1543 ms T        D/C/E/F  94  83  83  89  komut  924/1000  yon   -449 rota   -448 hata   -0  rota  4953 mm
   +1555 ms T        D/C/E/F  93  82  84  86  komut  958/1000  yon   -449 rota   -448 hata   -1  rota  4960 mm
   +1566 ms T        D/C/E/F  95  80  86  89  komut  942/1000  yon   -449 rota   -448 hata   -1  rota  4969 mm
   +1577 ms T        D/C/E/F  94  79  85  88  komut  949/1000  yon   -449 rota   -448 hata   -1  rota  4976 mm
   +1588 ms T        D/C/E/F  96  77  85  87  komut  936/1000  yon   -449 rota   -449 hata   -1  rota  4986 mm
   +1600 ms T        D/C/E/F  96  78  84  87  komut  982/ 977  yon   -449 rota   -449 hata   -1  rota  4994 mm
   +1612 ms T        D/C/E/F  99  77  83  86  komut  959/1000  yon   -449 rota   -449 hata   -0  rota  5003 mm
   +1624 ms T        D/C/E/F 100  80  82  87  komut 1000/ 949  yon   -449 rota   -448 hata   -0  rota  5013 mm
   +1635 ms T        D/C/E/F  98  80  81  88  komut  995/ 964  yon   -449 rota   -448 hata   -0  rota  5020 mm
   +1645 ms T        D/C/E/F  99  80  83  90  komut  989/ 970  yon   -449 rota   -448 hata   -0  rota  5027 mm
   +1656 ms T        D/C/E/F  98  81  81  89  komut  982/ 977  yon   -448 rota   -448 hata   -0  rota  5037 mm
   +1666 ms T        D/C/E/F  97  80  83  89  komut  980/ 979  yon   -448 rota   -448 hata   -0  rota  5044 mm
   +1677 ms T        D/C/E/F  98  81  81  90  komut  983/ 976  yon   -448 rota   -448 hata   -0  rota  5052 mm
   +1687 ms T        D/C/E/F  95  81  82  89  komut  988/ 971  yon   -448 rota   -448 hata   -0  rota  5061 mm
   +1698 ms T        D/C/E/F  97  80  84  88  komut  983/ 976  yon   -448 rota   -448 hata   -0  rota  5070 mm
   +1711 ms T        D/C/E/F  98  78  82  89  komut  982/ 977  yon   -448 rota   -448 hata   -0  rota  5077 mm
   +1721 ms T        D/C/E/F  97  79  83  87  komut  976/ 983  yon   -448 rota   -448 hata   -0  rota  5087 mm
   +1732 ms T        D/C/E/F  98  78  82  91  komut  979/ 980  yon   -448 rota   -448 hata   -0  rota  5095 mm
   +1744 ms T        D/C/E/F  96  78  85  91  komut  946/1000  yon   -448 rota   -448 hata   -0  rota  5104 mm
   +1754 ms T        D/C/E/F  96  77  84  87  komut  932/1000  yon   -448 rota   -448 hata   -0  rota  5112 mm
   +1765 ms T        D/C/E/F  95  75  85  89  komut  940/1000  yon   -448 rota   -448 hata   -0  rota  5119 mm
   +1776 ms T        D/C/E/F  95  71  84  89  komut  922/1000  yon   -448 rota   -448 hata   -0  rota  5140 mm
   +1786 ms T        D/C/E/F  94  69  86  88  komut  923/1000  yon   -448 rota   -448 hata   -0  rota  5237 mm
   +1797 ms T        D/C/E/F  95  71  88  86  komut  930/1000  yon   -448 rota   -448 hata   +0  rota  5328 mm
   +1808 ms T        D/C/E/F  94  69  89  86  komut  921/1000  yon   -448 rota   -448 hata   +0  rota  5336 mm
   +1818 ms T        D/C/E/F  94  73  88  88  komut  950/1000  yon   -448 rota   -448 hata   +1  rota  5345 mm
   +1828 ms T        D/C/E/F  95  75  89  88  komut  953/1000  yon   -447 rota   -448 hata   +1  rota  5353 mm
   +1838 ms T        D/C/E/F  92  79  89  88  komut  978/ 981  yon   -447 rota   -448 hata   +1  rota  5362 mm
   +1848 ms T        D/C/E/F  93  81  89  88  komut  990/ 969  yon   -447 rota   -448 hata   +1  rota  5369 mm
   +1860 ms T        D/C/E/F  91  85  84  88  komut 1000/ 954  yon   -447 rota   -448 hata   +1  rota  5377 mm
   +1870 ms T        D/C/E/F  91  87  67  89  komut 1000/ 864  yon   -447 rota   -448 hata   +2  rota  5385 mm
   +1880 ms T        D/C/E/F  91  89  41  91  komut 1000/ 713  yon   -446 rota   -448 hata   +2  rota  5393 mm
   +1892 ms T        D/C/E/F  93  90  22  90  komut 1000/ 628  yon   -446 rota   -448 hata   +2  rota  5403 mm
   +1919 ms T        D/C/E/F  92  92   0  86  komut 1000/ 585  yon   -447 rota   -448 hata   +2  rota  5422 mm
   +1931 ms T        D/C/E/F  97  95  13  89  komut 1000/ 683  yon   -447 rota   -448 hata   +1  rota  5430 mm
   +1942 ms T        D/C/E/F  93  96  45  66  komut 1000/ 829  yon   -447 rota   -448 hata   +1  rota  5438 mm
   +1947 ms SAG_BAS  D/C/E/F  93  95  81  21  komut 1000/-1000  yon   -447 rota   -448 hata   +1  rota  5442 mm
   +1957 ms SAG      D/C/E/F 100  97  94   0  komut 1000/-1000  yon   -448 rota   -448 hata   +0  rota  5449 mm
   +1969 ms SAG      D/C/E/F  94  95  96   0  komut 1000/-1000  yon   -449 rota   -449 hata   -0  rota  5456 mm
   +1979 ms SAG      D/C/E/F  98  94  97  25  komut 1000/-1000  yon   -450 rota   -450 hata   +0  rota  5466 mm
   +1991 ms SAG      D/C/E/F  97  93  98  56  komut 1000/   0  yon   -452 rota   -452 hata   +0  rota  5475 mm
   +2001 ms SAG      D/C/E/F  96  92 100  93  komut 1000/   0  yon   -453 rota   -453 hata   -0  rota  5479 mm
   +2013 ms SAG      D/C/E/F 100  93  96  90  komut 1000/   0  yon   -455 rota   -455 hata   -1  rota  5482 mm
   +2023 ms SAG      D/C/E/F  97  92  97  96  komut 1000/   0  yon   -457 rota   -456 hata   -1  rota  5488 mm
   +2033 ms SAG      D/C/E/F 100  90  97  92  komut 1000/   0  yon   -459 rota   -458 hata   -1  rota  5491 mm
   +2044 ms SAG      D/C/E/F  96  88  93  88  komut 1000/   0  yon   -462 rota   -460 hata   -2  rota  5496 mm
   +2055 ms SAG      D/C/E/F  97  87  94  95  komut 1000/   0  yon   -465 rota   -463 hata   -2  rota  5502 mm
   +2066 ms SAG      D/C/E/F 100  87  93  91  komut 1000/   0  yon   -467 rota   -466 hata   -1  rota  5508 mm
   +2076 ms SAG      D/C/E/F  92  82  90  90  komut 1000/   0  yon   -470 rota   -470 hata   +0  rota  5514 mm
   +2086 ms SAG      D/C/E/F  98  85  91  96  komut 1000/   0  yon   -472 rota   -474 hata   +2  rota  5522 mm
   +2097 ms SAG      D/C/E/F 100  83  87  87  komut 1000/   0  yon   -475 rota   -476 hata   +1  rota  5526 mm
   +2108 ms SAG      D/C/E/F  90  79  87  89  komut 1000/   0  yon   -478 rota   -478 hata   +1  rota  5529 mm
   +2118 ms SAG      D/C/E/F  96  84  87  80  komut 1000/   0  yon   -480 rota   -480 hata   +0  rota  5533 mm
   +2129 ms SAG      D/C/E/F  89  80  86  72  komut 1000/   0  yon   -483 rota   -483 hata   +0  rota  5537 mm
   +2140 ms SAG      D/C/E/F  95  80  90  56  komut 1000/   0  yon   -486 rota   -486 hata   -0  rota  5542 mm
   +2151 ms SAG      D/C/E/F  94  81  85  36  komut 1000/   0  yon   -489 rota   -488 hata   -0  rota  5547 mm
   +2162 ms SAG      D/C/E/F  88  82  88  13  komut 1000/   0  yon   -491 rota   -491 hata   -1  rota  5551 mm
   +2172 ms SAG      D/C/E/F  94  83  87   0  komut 1000/   0  yon   -494 rota   -493 hata   -1  rota  5555 mm
   +2182 ms SAG      D/C/E/F  89  84  86   0  komut 1000/   0  yon   -497 rota   -495 hata   -2  rota  5558 mm
   +2192 ms SAG      D/C/E/F  95  84  86   3  komut 1000/   0  yon   -500 rota   -498 hata   -1  rota  5564 mm
   +2203 ms SAG      D/C/E/F  92  85  84  31  komut 1000/   0  yon   -502 rota   -503 hata   +0  rota  5572 mm
   +2213 ms SAG      D/C/E/F  95  86  75  71  komut 1000/   0  yon   -506 rota   -507 hata   +1  rota  5578 mm
   +2223 ms SAG      D/C/E/F  89  85  50  89  komut 1000/   0  yon   -509 rota   -509 hata   +0  rota  5582 mm
   +2224 ms SAG      D/C/E/F  89  85  50  89  komut 1000/   0  yon   -509 rota   -509 hata   +0  rota  5582 mm
   +2234 ms SAG_BIT  D/C/E/F  94  87  16  87  komut  150/1000  yon   -512 rota   -512 hata   -0  rota  5588 mm
   +2244 ms T        D/C/E/F  90  86   0  87  komut  150/1000  yon   -515 rota   -515 hata   -1  rota  5592 mm
   +2254 ms T        D/C/E/F  92  86   0  85  komut  150/1000  yon   -518 rota   -517 hata   -1  rota  5595 mm
   +2265 ms T        D/C/E/F  91  87  21  88  komut  150/1000  yon   -520 rota   -519 hata   -1  rota  5600 mm
   +2275 ms T        D/C/E/F  91  87  55  88  komut  150/1000  yon   -522 rota   -522 hata   -0  rota  5604 mm
   +2285 ms T        D/C/E/F 100  89  79  87  komut  771/ 908  yon   -523 rota   -523 hata   +0  rota  5606 mm
   +2298 ms T        D/C/E/F  98  79  88  88  komut  753/1000  yon   -524 rota   -524 hata   -0  rota  5608 mm
   +2309 ms T        D/C/E/F  92  80  86  82  komut  863/1000  yon   -524 rota   -524 hata   -0  rota  5608 mm
   +2319 ms T        D/C/E/F  97  83  89  85  komut  992/ 967  yon   -524 rota   -524 hata   -0  rota  5608 mm
   +2332 ms T        D/C/E/F  98  88  87  85  komut 1000/ 921  yon   -524 rota   -524 hata   -0  rota  5608 mm
   +2344 ms T        D/C/E/F 100  92  79  85  komut 1000/ 858  yon   -524 rota   -524 hata   +0  rota  5608 mm
   +2354 ms T        D/C/E/F  94  91  60  88  komut 1000/ 785  yon   -523 rota   -524 hata   +0  rota  5608 mm
   +2365 ms T        D/C/E/F  99  93  44  84  komut 1000/ 751  yon   -523 rota   -524 hata   +0  rota  5608 mm
   +2376 ms T        D/C/E/F  90  89  29  85  komut 1000/ 732  yon   -524 rota   -524 hata   +0  rota  5608 mm
   +2387 ms T        D/C/E/F  98  97  12  94  komut 1000/ 625  yon   -524 rota   -524 hata   -0  rota  5608 mm
   +2399 ms T        D/C/E/F  96  95   6  87  komut 1000/ 614  yon   -524 rota   -524 hata   -0  rota  5608 mm
   +2410 ms T        D/C/E/F  92  94   2  84  komut 1000/ 637  yon   -525 rota   -525 hata   +0  rota  5610 mm
   +2421 ms T        D/C/E/F  93  95   1  86  komut 1000/ 644  yon   -525 rota   -528 hata   +3  rota  5616 mm
   +2433 ms T        D/C/E/F  98  95   1  89  komut 1000/ 659  yon   -526 rota   -532 hata   +6  rota  5625 mm
   +2445 ms T        D/C/E/F  98  92   2  89  komut 1000/ 689  yon   -527 rota   -534 hata   +8  rota  5633 mm
   +2456 ms T        D/C/E/F  96  90   2  87  komut 1000/ 710  yon   -528 rota   -536 hata   +8  rota  5640 mm
   +2467 ms T        D/C/E/F  92  90   7  85  komut 1000/ 737  yon   -528 rota   -537 hata   +9  rota  5648 mm
   +2477 ms T        D/C/E/F  97  88  17  87  komut 1000/ 802  yon   -529 rota   -538 hata   +9  rota  5654 mm
   +2489 ms T        D/C/E/F  92  87  31  85  komut 1000/ 889  yon   -530 rota   -538 hata   +8  rota  5661 mm
   +2499 ms T        D/C/E/F  94  87  47  84  komut  962/ 997  yon   -531 rota   -538 hata   +7  rota  5670 mm
   +2510 ms T        D/C/E/F  94  85  66  62  komut  962/ 997  yon   -532 rota   -539 hata   +7  rota  5676 mm
   +2521 ms T        D/C/E/F  96  85  91  36  komut  929/1000  yon   -533 rota   -539 hata   +6  rota  5683 mm
   +2525 ms SAG_BAS  D/C/E/F  96  83  91   8  komut 1000/-1000  yon   -533 rota   -539 hata   +5  rota  5686 mm
   +2537 ms SAG      D/C/E/F  95  82  90   0  komut 1000/-1000  yon   -534 rota   -539 hata   +5  rota  5695 mm
   +2548 ms SAG      D/C/E/F  95  84  88  17  komut 1000/-1000  yon   -534 rota   -539 hata   +4  rota  5701 mm
   +2558 ms SAG      D/C/E/F  93  81  86  59  komut 1000/-1000  yon   -535 rota   -538 hata   +3  rota  5707 mm
   +2568 ms SAG      D/C/E/F  95  81  86  84  komut 1000/   0  yon   -536 rota   -539 hata   +3  rota  5711 mm
   +2578 ms SAG      D/C/E/F 100  83  87  85  komut 1000/   0  yon   -537 rota   -538 hata   +1  rota  5820 mm
   +2589 ms SAG      D/C/E/F  96  85  88  90  komut 1000/   0  yon   -538 rota   -538 hata   +0  rota  5955 mm
   +2599 ms SAG      D/C/E/F  92  81  88  91  komut 1000/   0  yon   -539 rota   -538 hata   -2  rota  6090 mm
   +2610 ms SAG      D/C/E/F 100  83  89  91  komut 1000/   0  yon   -541 rota   -539 hata   -2  rota  6145 mm
   +2620 ms SAG      D/C/E/F 100  85  86  85  komut 1000/   0  yon   -543 rota   -539 hata   -4  rota  6149 mm
   +2631 ms SAG      D/C/E/F  93  83  88  93  komut 1000/   0  yon   -544 rota   -540 hata   -5  rota  6154 mm
   +2642 ms SAG      D/C/E/F 100  88  88  88  komut 1000/   0  yon   -547 rota   -541 hata   -5  rota  6158 mm
   +2652 ms SAG      D/C/E/F  93  84  87  88  komut 1000/   0  yon   -549 rota   -544 hata   -5  rota  6162 mm
   +2662 ms SAG      D/C/E/F  92  84  87  94  komut 1000/   0  yon   -551 rota   -546 hata   -4  rota  6165 mm
   +2672 ms SAG      D/C/E/F 100  88  89  92  komut 1000/   0  yon   -553 rota   -551 hata   -2  rota  6170 mm
   +2682 ms SAG      D/C/E/F  96  87  88  89  komut 1000/   0  yon   -555 rota   -557 hata   +2  rota  6175 mm
   +2692 ms SAG      D/C/E/F  94  87  86  85  komut 1000/   0  yon   -557 rota   -559 hata   +2  rota  6176 mm
   +2702 ms SAG      D/C/E/F 100  90  88  94  komut 1000/   0  yon   -560 rota   -559 hata   -1  rota  6176 mm
   +2712 ms SAG      D/C/E/F  97  91  85  90  komut 1000/   0  yon   -562 rota   -562 hata   -0  rota  6178 mm
   +2722 ms SAG      D/C/E/F  93  89  88  85  komut 1000/   0  yon   -564 rota   -568 hata   +4  rota  6182 mm
   +2733 ms SAG      D/C/E/F  97  93  92  93  komut 1000/   0  yon   -567 rota   -572 hata   +5  rota  6184 mm
   +2743 ms SAG      D/C/E/F  98  93  90  90  komut 1000/   0  yon   -570 rota   -573 hata   +3  rota  6184 mm
   +2753 ms SAG      D/C/E/F  92  93  93  98  komut 1000/   0  yon   -572 rota   -572 hata   -0  rota  6184 mm
   +2763 ms SAG      D/C/E/F  97  96  94  90  komut 1000/   0  yon   -574 rota   -572 hata   -2  rota  6184 mm
   +2773 ms SAG      D/C/E/F  96  95  93  95  komut 1000/   0  yon   -577 rota   -574 hata   -3  rota  6185 mm
   +2783 ms SAG      D/C/E/F  93  96  97  93  komut 1000/   0  yon   -579 rota   -582 hata   +2  rota  6189 mm
   +2794 ms SAG      D/C/E/F  99  97  94  88  komut 1000/   0  yon   -582 rota   -586 hata   +4  rota  6192 mm
   +2804 ms SAG      D/C/E/F  97  96  97  92  komut 1000/   0  yon   -585 rota   -587 hata   +2  rota  6192 mm
   +2830 ms SAG      D/C/E/F  94  97  98  85  komut 1000/   0  yon   -588 rota   -587 hata   -1  rota  6192 mm
   +2840 ms SAG      D/C/E/F  96  94  98  80  komut 1000/   0  yon   -595 rota   -596 hata   +0  rota  6197 mm
   +2850 ms SAG      D/C/E/F  92  96  98  37  komut 1000/   0  yon   -598 rota   -601 hata   +2  rota  6200 mm
   +2861 ms SAG      D/C/E/F  95  94  97   0  komut 1000/   0  yon   -602 rota   -601 hata   -0  rota  6200 mm
   +2871 ms SAG      D/C/E/F  94  95  98   0  komut 1000/   0  yon   -605 rota   -601 hata   -4  rota  6200 mm
   +2882 ms SAG      D/C/E/F  94  96  97  31  komut 1000/   0  yon   -608 rota   -606 hata   -1  rota  6203 mm
   +2894 ms SAG      D/C/E/F  95  95  96  78  komut 1000/   0  yon   -612 rota   -615 hata   +3  rota  6210 mm
   +2905 ms SAG      D/C/E/F  92  93  89  87  komut 1000/   0  yon   -615 rota   -618 hata   +4  rota  6213 mm
   +2915 ms SAG      D/C/E/F  95  95  41  89  komut 1000/   0  yon   -618 rota   -622 hata   +4  rota  6217 mm
   +2917 ms SAG      D/C/E/F  95  95  41  89  komut 1000/   0  yon   -618 rota   -622 hata   +4  rota  6217 mm
   +2927 ms SAG_BIT  D/C/E/F  94  91   2  88  komut    0/1000  yon   -621 rota   -624 hata   +3  rota  6221 mm
   +2937 ms T        D/C/E/F  91  89   0  86  komut    0/1000  yon   -625 rota   -626 hata   +2  rota  6225 mm
   +2949 ms T        D/C/E/F  89  85  36  85  komut    0/1000  yon   -628 rota   -628 hata   +0  rota  6231 mm
   +2960 ms T        D/C/E/F  90  84  82  85  komut    0/1000  yon   -630 rota   -629 hata   -1  rota  6235 mm
   +2970 ms T        D/C/E/F  91  50  92  86  komut    0/1000  yon   -631 rota   -630 hata   -2  rota  6238 mm
   +2982 ms T        D/C/E/F  99  22  92  85  komut  470/1000  yon   -632 rota   -630 hata   -3  rota  6244 mm
   +2993 ms T        D/C/E/F  93   0  91  82  komut  541/1000  yon   -632 rota   -630 hata   -3  rota  6248 mm
   +3004 ms T        D/C/E/F  95   0  91  84  komut  649/1000  yon   -632 rota   -630 hata   -2  rota  6253 mm
   +3015 ms T        D/C/E/F  91   0  91  86  komut  669/1000  yon   -631 rota   -629 hata   -2  rota  6257 mm
   +3026 ms T        D/C/E/F 100   1  87  80  komut  744/1000  yon   -631 rota   -629 hata   -2  rota  6263 mm
   +3038 ms T        D/C/E/F  97   5  86  87  komut  761/1000  yon   -630 rota   -629 hata   -1  rota  6268 mm
   +3048 ms T        D/C/E/F  95  15  84  82  komut  868/1000  yon   -629 rota   -629 hata   -0  rota  6274 mm
   +3058 ms T        D/C/E/F  98  28  84  82  komut  912/1000  yon   -628 rota   -629 hata   +1  rota  6279 mm
   +3068 ms T        D/C/E/F  93  52  83  86  komut  995/ 964  yon   -627 rota   -628 hata   +2  rota  6283 mm
   +3080 ms T        D/C/E/F  97  69  82  84  komut 1000/ 932  yon   -626 rota   -629 hata   +2  rota  6289 mm
   +3091 ms T        D/C/E/F  95  77  81  87  komut 1000/ 894  yon   -626 rota   -629 hata   +3  rota  6296 mm
   +3103 ms T        D/C/E/F  94  83  78  87  komut 1000/ 949  yon   -625 rota   -629 hata   +3  rota  6304 mm
   +3113 ms T        D/C/E/F  97  83  76  88  komut 1000/ 925  yon   -625 rota   -628 hata   +3  rota  6312 mm
   +3125 ms T        D/C/E/F  95  82  76  87  komut  997/ 962  yon   -625 rota   -628 hata   +3  rota  6318 mm
   +3136 ms T        D/C/E/F  94  80  80  88  komut  947/1000  yon   -625 rota   -628 hata   +3  rota  6327 mm
   +3147 ms T        D/C/E/F  80  73  81  88  komut  898/1000  yon   -625 rota   -628 hata   +3  rota  6334 mm
   +3160 ms T        D/C/E/F  59  40  84  87  komut  657/1000  yon   -626 rota   -628 hata   +3  rota  6344 mm
   +3170 ms T        D/C/E/F  58  20  84  86  komut  613/1000  yon   -625 rota   -628 hata   +3  rota  6350 mm
   +3181 ms T        D/C/E/F  64   3  86  85  komut  564/1000  yon   -625 rota   -628 hata   +3  rota  6359 mm
   +3192 ms T        D/C/E/F  82   0  86  87  komut  642/1000  yon   -625 rota   -628 hata   +3  rota  6366 mm
   +3202 ms T        D/C/E/F  95  11  86  87  komut  724/1000  yon   -625 rota   -628 hata   +4  rota  6373 mm
   +3214 ms T        D/C/E/F  55  40  87  87  komut  811/1000  yon   -624 rota   -628 hata   +4  rota  6382 mm
   +3218 ms SOL_BAS  D/C/E/F   8  70  87  86  komut -1000/1000  yon   -624 rota   -628 hata   +4  rota  6385 mm
   +3229 ms SOL      D/C/E/F   0  84  87  84  komut -1000/1000  yon   -624 rota   -628 hata   +5  rota  6392 mm
   +3239 ms SOL      D/C/E/F  18  90  86  86  komut -1000/1000  yon   -623 rota   -628 hata   +5  rota  6398 mm
   +3249 ms SOL      D/C/E/F  59  91  88  91  komut -1000/1000  yon   -622 rota   -629 hata   +7  rota  6404 mm
   +3259 ms SOL      D/C/E/F  92  93  92  87  komut -1000/1000  yon   -621 rota   -628 hata   +8  rota  6408 mm
   +3270 ms SOL      D/C/E/F  97  97  96  86  komut    0/1000  yon   -619 rota   -629 hata  +10  rota  6412 mm
   +3280 ms SOL      D/C/E/F 100  98  95  88  komut    0/1000  yon   -617 rota   -628 hata  +11  rota  6415 mm
   +3291 ms SOL      D/C/E/F 100  98  97  88  komut    0/1000  yon   -615 rota   -628 hata  +13  rota  6418 mm
   +3301 ms SOL      D/C/E/F 100 100 100  88  komut    0/1000  yon   -613 rota   -629 hata  +16  rota  6425 mm
   +3311 ms SOL      D/C/E/F  91  96  98  90  komut    0/1000  yon   -611 rota   -628 hata  +18  rota  6428 mm
   +3322 ms SOL      D/C/E/F  98  97  97  85  komut    0/1000  yon   -608 rota   -628 hata  +20  rota  6432 mm
   +3332 ms SOL      D/C/E/F 100 100 100  90  komut    0/1000  yon   -605 rota   -629 hata  +24  rota  6437 mm
   +3343 ms SOL      D/C/E/F  99 100 100  85  komut    0/1000  yon   -603 rota   -628 hata  +25  rota  6440 mm
   +3353 ms SOL      D/C/E/F  93  96  97  88  komut    0/1000  yon   -600 rota   -628 hata  +27  rota  6443 mm
   +3363 ms SOL      D/C/E/F 100 100  97  88  komut    0/1000  yon   -598 rota   -628 hata  +30  rota  6448 mm
   +3373 ms SOL      D/C/E/F  98 100  98  86  komut    0/1000  yon   -595 rota   -625 hata  +30  rota  6432 mm
   +3383 ms SOL      D/C/E/F  95  97  95  84  komut    0/1000  yon   -593  (ROTADAN KOPUK)
   +3395 ms SOL      D/C/E/F  93  98  98  87  komut    0/1000  yon   -590  (ROTADAN KOPUK)
   +3406 ms SOL      D/C/E/F  78  98  94  87  komut    0/1000  yon   -587  (ROTADAN KOPUK)
   +3416 ms SOL      D/C/E/F  42  98  97  87  komut    0/1000  yon   -584  (ROTADAN KOPUK)
   +3426 ms SOL      D/C/E/F   9  96  95  87  komut    0/1000  yon   -581  (ROTADAN KOPUK)
   +3437 ms SOL      D/C/E/F   0  94  96  86  komut    0/1000  yon   -578  (ROTADAN KOPUK)
   +3448 ms SOL      D/C/E/F  10  92  95  85  komut    0/1000  yon   -575  (ROTADAN KOPUK)
   +3458 ms SOL      D/C/E/F  52  93  96  86  komut    0/1000  yon   -572  (ROTADAN KOPUK)
   +3468 ms SOL      D/C/E/F  90  83  93  84  komut    0/1000  yon   -569  (ROTADAN KOPUK)
   +3476 ms SOL      D/C/E/F  97  53  92  85  komut    0/1000  yon   -567  (ROTADAN KOPUK)
   +3489 ms SOL_BIT  D/C/E/F 100  19  90  82  komut 1000/ 150  yon   -563  (ROTADAN KOPUK)
   +3499 ms T        D/C/E/F  98   0  87  82  komut 1000/ 150  yon   -560  (ROTADAN KOPUK)
   +3510 ms T        D/C/E/F  96   0  86  82  komut 1000/ 150  yon   -557  (ROTADAN KOPUK)
   +3522 ms T        D/C/E/F  98  59  85  84  komut 1000/ 150  yon   -554  (ROTADAN KOPUK)
   +3533 ms T        D/C/E/F  97  73  84  84  komut  861/ 818  yon   -553  (ROTADAN KOPUK)
   +3544 ms T        D/C/E/F  97  75  83  85  komut  885/ 894  yon   -553  (ROTADAN KOPUK)
   +3554 ms T        D/C/E/F  97  73  83  88  komut  889/ 990  yon   -553  (ROTADAN KOPUK)
   +3564 ms T        D/C/E/F  88  66  84  84  komut  881/1000  yon   -553  (ROTADAN KOPUK)
   +3575 ms T        D/C/E/F  95  55  84  87  komut  804/1000  yon   -553  (ROTADAN KOPUK)
   +3586 ms T        D/C/E/F  96  39  84  87  komut  686/1000  yon   -554  (ROTADAN KOPUK)
   +3597 ms T        D/C/E/F  94  24  86  88  komut  643/1000  yon   -554  (ROTADAN KOPUK)
   +3607 ms T        D/C/E/F  98   7  86  87  komut  627/1000  yon   -554  (ROTADAN KOPUK)
   +3617 ms T        D/C/E/F  99   0  84  84  komut  667/1000  yon   -554  (ROTADAN KOPUK)
   +3627 ms T        D/C/E/F  98   0  85  84  komut  689/1000  yon   -553  (ROTADAN KOPUK)
   +3639 ms T        D/C/E/F  98   0  84  83  komut  702/1000  yon   -553  (ROTADAN KOPUK)
   +3649 ms T        D/C/E/F  98   0  84  85  komut  695/1000  yon   -552  (ROTADAN KOPUK)
   +3659 ms T        D/C/E/F  98   0  84  84  komut  706/1000  yon   -552  (ROTADAN KOPUK)
   +3669 ms T        D/C/E/F  97   0  83  83  komut  726/1000  yon   -551  (ROTADAN KOPUK)
   +3681 ms T        D/C/E/F  99   0  83  84  komut  738/1000  yon   -550  (ROTADAN KOPUK)
   +3691 ms T        D/C/E/F  99   0  84  83  komut  741/1000  yon   -549  (ROTADAN KOPUK)
   +3701 ms T        D/C/E/F  97   0  86  85  komut  739/1000  yon   -548  (ROTADAN KOPUK)
   +3713 ms T        D/C/E/F  97   0  86  85  komut  751/1000  yon   -547  (ROTADAN KOPUK)
   +3735 ms T        D/C/E/F 100   2  89  86  komut  722/1000  yon   -545  (ROTADAN KOPUK)
   +3746 ms T        D/C/E/F  98   5  91  86  komut  730/1000  yon   -544  (ROTADAN KOPUK)
   +3757 ms T        D/C/E/F  98  15  91  86  komut  778/1000  yon   -543 rota   -538 hata   -5  rota  5663 mm
   +3767 ms T        D/C/E/F  99  22  91  86  komut  798/1000  yon   -542 rota   -539 hata   -4  rota  5669 mm
   +3777 ms T        D/C/E/F  99  28  92  87  komut  815/1000  yon   -542 rota   -539 hata   -3  rota  5676 mm
   +3788 ms T        D/C/E/F  99  35  93  88  komut  839/1000  yon   -541 rota   -539 hata   -2  rota  5683 mm
   +3799 ms T        D/C/E/F  98  42  94  87  komut  863/1000  yon   -540 rota   -539 hata   -1  rota  5690 mm
   +3810 ms T        D/C/E/F  97  50  93  86  komut  902/1000  yon   -539 rota   -539 hata   -1  rota  5699 mm
   +3821 ms T        D/C/E/F  99  61  93  86  komut  948/1000  yon   -539 rota   -539 hata   -0  rota  5706 mm
   +3832 ms T        D/C/E/F  94  69  92  84  komut  979/ 980  yon   -538 rota   -539 hata   +1  rota  5714 mm
   +3844 ms SOL_BAS  D/C/E/F   9  74  91  41  komut -1000/1000  yon   -538 rota   -539 hata   +1  rota  5721 mm
   +3848 ms SOL_BIT  D/C/E/F   9  54  72  41  komut  960/ 960  yon   -537 rota   -539 hata   +1  rota  5725 mm
   +3860 ms K        D/C/E/F   4  11  16  22  komut  960/ 960  yon   -537 rota   -539 hata   +2  rota  5734 mm
   +3871 ms T        D/C/E/F  51   4   0  73  komut  995/ 964  yon   -536 rota   -539 hata   +2  rota  5742 mm
   +3881 ms T        D/C/E/F  98  53  43  85  komut 1000/ 878  yon   -536 rota   -538 hata   +3  rota  5749 mm
   +3893 ms T        D/C/E/F  95  80  82  86  komut  977/ 982  yon   -536 rota   -538 hata   +3  rota  5756 mm
   +3904 ms T        D/C/E/F  97  69  74  86  komut  985/ 974  yon   -536 rota   -538 hata   +3  rota  5764 mm
   +3915 ms T        D/C/E/F  86  63  69  79  komut  998/ 961  yon   -536 rota   -538 hata   +3  rota  5773 mm
   +3928 ms T        D/C/E/F  88  67  67  82  komut  978/ 981  yon   -535 rota   -538 hata   +3  rota  5782 mm
   +3938 ms T        D/C/E/F  94  83  66  86  komut 1000/ 889  yon   -535 rota   -538 hata   +3  rota  5790 mm
   +3948 ms T        D/C/E/F  96  86  64  86  komut 1000/ 836  yon   -535 rota   -538 hata   +3  rota  5797 mm
   +3960 ms T        D/C/E/F  96  85  57  88  komut 1000/ 844  yon   -535 rota   -538 hata   +3  rota  5805 mm
   +3970 ms T        D/C/E/F  96  86  54  87  komut 1000/ 850  yon   -535 rota   -538 hata   +3  rota  5813 mm
   +3982 ms T        D/C/E/F  94  85  53  88  komut 1000/ 859  yon   -536 rota   -538 hata   +3  rota  5822 mm
   +3992 ms T        D/C/E/F  95  85  53  86  komut 1000/ 862  yon   -536 rota   -538 hata   +3  rota  5830 mm
   +4004 ms T        D/C/E/F  95  83  53  86  komut 1000/ 886  yon   -536 rota   -538 hata   +2  rota  5838 mm
   +4015 ms T        D/C/E/F  94  83  54  87  komut 1000/ 906  yon   -536 rota   -538 hata   +2  rota  5845 mm
   +4027 ms T        D/C/E/F  96  84  61  89  komut 1000/ 933  yon   -537 rota   -538 hata   +2  rota  5857 mm
   +4040 ms T        D/C/E/F  97  83  66  88  komut  998/ 961  yon   -537 rota   -538 hata   +1  rota  5864 mm
   +4053 ms T        D/C/E/F  97  83  69  87  komut  982/ 977  yon   -537 rota   -538 hata   +1  rota  5875 mm
   +4063 ms T        D/C/E/F  95  84  73  87  komut  968/ 991  yon   -538 rota   -538 hata   +1  rota  5883 mm
   +4075 ms T        D/C/E/F  96  83  75  86  komut  986/ 973  yon   -538 rota   -538 hata   +0  rota  5890 mm
   +4085 ms T        D/C/E/F  98  85  79  87  komut  968/ 991  yon   -538 rota   -538 hata   +0  rota  5899 mm
   +4097 ms T        D/C/E/F  97  84  81  86  komut  978/ 981  yon   -538 rota   -538 hata   +0  rota  5909 mm
   +4107 ms T        D/C/E/F  98  83  80  88  komut  964/ 995  yon   -538 rota   -538 hata   -0  rota  5917 mm
   +4117 ms T        D/C/E/F  98  80  82  86  komut  985/ 974  yon   -538 rota   -538 hata   -0  rota  5924 mm
   +4128 ms T        D/C/E/F  98  82  80  88  komut  981/ 978  yon   -538 rota   -538 hata   -0  rota  5932 mm
   +4138 ms T        D/C/E/F  98  82  81  87  komut  978/ 981  yon   -538 rota   -538 hata   -0  rota  5939 mm
   +4148 ms T        D/C/E/F  98  83  82  88  komut  982/ 977  yon   -538 rota   -538 hata   +0  rota  5947 mm
   +4159 ms T        D/C/E/F  96  84  80  87  komut  986/ 973  yon   -538 rota   -539 hata   +0  rota  5955 mm
   +4170 ms T        D/C/E/F  96  85  82  87  komut  974/ 985  yon   -538 rota   -539 hata   +0  rota  5965 mm
   +4181 ms T        D/C/E/F  96  85  82  89  komut  969/ 990  yon   -538 rota   -539 hata   +0  rota  5975 mm
   +4192 ms T        D/C/E/F  97  85  83  89  komut  979/ 980  yon   -539 rota   -539 hata   +0  rota  5983 mm
   +4203 ms T        D/C/E/F  96  84  84  88  komut  981/ 978  yon   -539 rota   -539 hata   +0  rota  5990 mm
   +4214 ms T        D/C/E/F  97  84  84  88  komut  983/ 976  yon   -538 rota   -539 hata   +0  rota  6000 mm
   +4226 ms T        D/C/E/F  97  84  85  88  komut  979/ 980  yon   -538 rota   -539 hata   +0  rota  6008 mm
   +4236 ms T        D/C/E/F  96  84  87  87  komut  983/ 976  yon   -538 rota   -539 hata   +0  rota  6016 mm
   +4246 ms T        D/C/E/F  95  86  86  89  komut  977/ 982  yon   -538 rota   -539 hata   +0  rota  6024 mm
   +4256 ms T        D/C/E/F  96  85  87  87  komut  980/ 979  yon   -538 rota   -539 hata   +0  rota  6032 mm
   +4268 ms T        D/C/E/F  96  85  90  89  komut  976/ 983  yon   -538 rota   -539 hata   +0  rota  6040 mm
   +4279 ms T        D/C/E/F  95  81  91  89  komut  938/1000  yon   -538 rota   -539 hata   +0  rota  6050 mm
   +4291 ms T        D/C/E/F  96  85  92  89  komut  937/1000  yon   -538 rota   -539 hata   +0  rota  6057 mm
   +4301 ms T        D/C/E/F  96  87  91  87  komut 1000/ 959  yon   -538 rota   -539 hata   +0  rota  6066 mm
   +4313 ms T        D/C/E/F  99  90  85  79  komut 1000/ 920  yon   -538 rota   -539 hata   +0  rota  6074 mm
   +4324 ms T        D/C/E/F  95  87  70  61  komut 1000/ 778  yon   -538 rota   -539 hata   +0  rota  6082 mm
   +4335 ms T        D/C/E/F  95  92  10  72  komut 1000/ 500  yon   -538 rota   -539 hata   +0  rota  6093 mm
   +4347 ms T        D/C/E/F  94  93   0  88  komut 1000/ 523  yon   -538 rota   -539 hata   +0  rota  6101 mm
   +4357 ms T        D/C/E/F  95  95   8  88  komut 1000/ 607  yon   -538 rota   -539 hata   +0  rota  6108 mm
   +4368 ms T        D/C/E/F  96  94  41  87  komut 1000/ 849  yon   -538 rota   -539 hata   +0  rota  6116 mm
   +4379 ms T        D/C/E/F  94  94  80  43  komut 1000/ 934  yon   -539 rota   -539 hata   -0  rota  6124 mm
   +4383 ms SAG_BAS  D/C/E/F  94  94  96   5  komut 1000/-1000  yon   -539 rota   -539 hata   -0  rota  6127 mm
   +4395 ms SAG      D/C/E/F  98  95  95   0  komut 1000/-1000  yon   -539 rota   -538 hata   -1  rota  6138 mm
   +4405 ms SAG      D/C/E/F  97  93  95  39  komut 1000/-1000  yon   -540 rota   -539 hata   -1  rota  6144 mm
   +4417 ms SAG      D/C/E/F  98  94  96  73  komut 1000/-1000  yon   -541 rota   -539 hata   -2  rota  6148 mm
   +4427 ms SAG      D/C/E/F  97  95  94  86  komut 1000/   0  yon   -542 rota   -540 hata   -3  rota  6152 mm
   +4437 ms SAG      D/C/E/F  98  95  94  88  komut 1000/   0  yon   -544 rota   -541 hata   -3  rota  6156 mm
   +4447 ms SAG      D/C/E/F  74  95  97  95  komut 1000/   0  yon   -545 rota   -542 hata   -3  rota  6160 mm
   +4457 ms SAG      D/C/E/F  81  93  96  91  komut 1000/   0  yon   -547 rota   -546 hata   -2  rota  6164 mm
   +4467 ms SAG      D/C/E/F  96  78  98  95  komut 1000/   0  yon   -549 rota   -549 hata   -1  rota  6168 mm
   +4477 ms SAG      D/C/E/F  97  65  94  91  komut 1000/   0  yon   -552 rota   -549 hata   -3  rota  6168 mm
   +4487 ms SAG      D/C/E/F  98  74  80  84  komut 1000/   0  yon   -554 rota   -550 hata   -4  rota  6169 mm
   +4498 ms SAG      D/C/E/F  97  86  66  81  komut 1000/   0  yon   -556 rota   -554 hata   -2  rota  6172 mm
   +4508 ms SAG      D/C/E/F  95  87  66  91  komut 1000/   0  yon   -559 rota   -559 hata   -0  rota  6176 mm
   +4518 ms SAG      D/C/E/F  99  90  66  88  komut 1000/   0  yon   -562 rota   -558 hata   -3  rota  6176 mm
   +4528 ms SAG      D/C/E/F  97  87  69  89  komut 1000/   0  yon   -564 rota   -559 hata   -5  rota  6176 mm
   +4538 ms SAG      D/C/E/F  94  86  73  95  komut 1000/   0  yon   -567 rota   -567 hata   -0  rota  6181 mm
   +4549 ms SAG      D/C/E/F  95  88  72  84  komut 1000/   0  yon   -570 rota   -572 hata   +2  rota  6184 mm
   +4559 ms SAG      D/C/E/F  94  85  73  97  komut 1000/   0  yon   -572 rota   -572 hata   -0  rota  6184 mm
   +4569 ms SAG      D/C/E/F 100  87  67  89  komut 1000/   0  yon   -575 rota   -572 hata   -3  rota  6184 mm
   +4588 ms SAG      D/C/E/F 100  86  63  75  komut 1000/   0  yon   -576 rota   -576 hata   -0  rota  6186 mm
   +4599 ms SAG      D/C/E/F  93  87  64  45  komut 1000/   0  yon   -584 rota   -587 hata   +4  rota  6192 mm
   +4609 ms SAG      D/C/E/F  96  88  68  12  komut 1000/   0  yon   -586 rota   -587 hata   +1  rota  6192 mm
   +4619 ms SAG      D/C/E/F  95  86  79   0  komut 1000/   0  yon   -589 rota   -587 hata   -3  rota  6192 mm
   +4629 ms SAG      D/C/E/F  94  89  88   8  komut 1000/   0  yon   -592 rota   -587 hata   -5  rota  6192 mm
   +4639 ms SAG      D/C/E/F  98  90  88  43  komut 1000/   0  yon   -595 rota   -591 hata   -5  rota  6194 mm
   +4649 ms SAG      D/C/E/F  94  89  88  89  komut 1000/   0  yon   -598 rota   -597 hata   -1  rota  6198 mm
   +4659 ms SAG      D/C/E/F  98  79  79  92  komut 1000/   0  yon   -601 rota   -601 hata   -0  rota  6200 mm
   +4664 ms SAG      D/C/E/F  91  79  43  94  komut 1000/   0  yon   -602 rota   -601 hata   -1  rota  6200 mm
   +4676 ms SAG_BIT  D/C/E/F  93  60   8  88  komut  150/1000  yon   -607 rota   -604 hata   -3  rota  6202 mm
   +4686 ms T        D/C/E/F  94  83   0  88  komut  150/1000  yon   -609 rota   -610 hata   +1  rota  6206 mm
   +4698 ms T        D/C/E/F  93  88  12  90  komut  150/1000  yon   -613 rota   -616 hata   +3  rota  6210 mm
   +4708 ms T        D/C/E/F  96  88  49  89  komut  150/1000  yon   -615 rota   -620 hata   +5  rota  6214 mm
   +4720 ms T        D/C/E/F  98  82  90  87  komut  681/ 998  yon   -617 rota   -625 hata   +8  rota  6221 mm
   +4732 ms T        D/C/E/F 100  74  93  89  komut  750/1000  yon   -617 rota   -627 hata  +10  rota  6226 mm
   +4743 ms T        D/C/E/F  99  69  93  91  komut  830/1000  yon   -617 rota   -628 hata  +11  rota  6230 mm
   +4755 ms T        D/C/E/F 100  70  92  85  komut  971/ 988  yon   -617 rota   -629 hata  +12  rota  6236 mm
   +4766 ms T        D/C/E/F 100  88  93  90  komut 1000/ 791  yon   -616 rota   -630 hata  +13  rota  6241 mm
   +4776 ms T        D/C/E/F 100  95  80  89  komut 1000/ 767  yon   -615 rota   -630 hata  +14  rota  6246 mm
   +4786 ms T        D/C/E/F 100  95  53  91  komut 1000/ 674  yon   -615 rota   -630 hata  +15  rota  6251 mm
   +4798 ms T        D/C/E/F  98  94  29  91  komut 1000/ 639  yon   -614 rota   -630 hata  +15  rota  6257 mm
   +4809 ms T        D/C/E/F 100  94  13  96  komut 1000/ 602  yon   -614 rota   -630 hata  +15  rota  6265 mm
   +4820 ms T        D/C/E/F  94  89   3  95  komut 1000/ 615  yon   -614 rota   -629 hata  +15  rota  6271 mm
   +4831 ms T        D/C/E/F  97  82   0  95  komut 1000/ 660  yon   -615 rota   -629 hata  +15  rota  6278 mm
   +4841 ms T        D/C/E/F  96  78   0  92  komut 1000/ 688  yon   -615 rota   -629 hata  +14  rota  6284 mm
   +4852 ms T        D/C/E/F  97  76   0  92  komut 1000/ 717  yon   -615 rota   -629 hata  +14  rota  6290 mm
   +4863 ms T        D/C/E/F  95  75   0  91  komut 1000/ 739  yon   -616 rota   -629 hata  +13  rota  6297 mm
   +4874 ms T        D/C/E/F  97  74   0  93  komut 1000/ 762  yon   -617 rota   -629 hata  +12  rota  6306 mm
   +4885 ms T        D/C/E/F  97  73   0  93  komut 1000/ 783  yon   -617 rota   -629 hata  +11  rota  6313 mm
   +4896 ms T        D/C/E/F  98  73   0  94  komut 1000/ 783  yon   -618 rota   -629 hata  +10  rota  6319 mm
   +4907 ms T        D/C/E/F  96  74   0  93  komut 1000/ 776  yon   -619 rota   -629 hata   +9  rota  6326 mm
   +4917 ms T        D/C/E/F  97  73   0  92  komut 1000/ 791  yon   -620 rota   -629 hata   +9  rota  6333 mm
   +4929 ms T        D/C/E/F  95  72   0  92  komut 1000/ 801  yon   -621 rota   -629 hata   +8  rota  6341 mm
   +4939 ms T        D/C/E/F  95  76   7  90  komut 1000/ 824  yon   -622 rota   -629 hata   +6  rota  6350 mm
   +4949 ms T        D/C/E/F  95  84  14  91  komut 1000/ 809  yon   -623 rota   -629 hata   +6  rota  6356 mm
   +4959 ms T        D/C/E/F  94  84  19  89  komut 1000/ 832  yon   -624 rota   -629 hata   +5  rota  6363 mm
   +4970 ms T        D/C/E/F  97  83  25  87  komut 1000/ 855  yon   -625 rota   -629 hata   +4  rota  6371 mm
   +4981 ms T        D/C/E/F  95  82  29  78  komut 1000/ 823  yon   -626 rota   -629 hata   +3  rota  6378 mm
   +4993 ms T        D/C/E/F  95  83  30  73  komut 1000/ 790  yon   -626 rota   -629 hata   +2  rota  6384 mm
   +5004 ms T        D/C/E/F  95  80  27  72  komut 1000/ 791  yon   -627 rota   -629 hata   +1  rota  6393 mm
   +5015 ms T        D/C/E/F  93  80  22  74  komut 1000/ 763  yon   -628 rota   -629 hata   +1  rota  6402 mm
   +5025 ms T        D/C/E/F  95  81  14  84  komut 1000/ 749  yon   -628 rota   -629 hata   +0  rota  6436 mm
   +5037 ms T        D/C/E/F  93  81   0  88  komut 1000/ 670  yon   -629 rota   -629 hata   -0  rota  6632 mm
   +5047 ms T        D/C/E/F  96  83   0  87  komut 1000/ 682  yon   -629 rota   -629 hata   -1  rota  6828 mm
   +5058 ms T        D/C/E/F  94  82  13  86  komut 1000/ 785  yon   -630 rota   -629 hata   -1  rota  6861 mm
   +5069 ms T        D/C/E/F  95  84  37  51  komut 1000/ 799  yon   -631 rota   -629 hata   -2  rota  6872 mm
   +5078 ms SAG_BAS  D/C/E/F  95  84  69   9  komut 1000/-1000  yon   -631 rota   -629 hata   -2  rota  6876 mm
   +5088 ms SAG      D/C/E/F  96  83  83   0  komut 1000/-1000  yon   -632 rota   -629 hata   -3  rota  6884 mm
   +5098 ms SAG      D/C/E/F  94  80  84  30  komut 1000/-1000  yon   -632 rota   -629 hata   -4  rota  6890 mm
   +5108 ms SAG      D/C/E/F  96  82  87  75  komut 1000/-1000  yon   -633 rota   -629 hata   -4  rota  6897 mm
   +5118 ms SAG      D/C/E/F  95  88  86  87  komut 1000/-1000  yon   -634 rota   -630 hata   -4  rota  6900 mm
   +5129 ms SAG      D/C/E/F  83  90  86  90  komut 1000/   0  yon   -635 rota   -631 hata   -4  rota  6907 mm
   +5140 ms SAG      D/C/E/F  76  95  88  92  komut 1000/   0  yon   -637 rota   -633 hata   -4  rota  6909 mm
   +5150 ms SAG      D/C/E/F  95  94  90  95  komut 1000/   0  yon   -639 rota   -635 hata   -3  rota  6913 mm
   +5160 ms SAG      D/C/E/F  95  94  91  91  komut 1000/   0  yon   -641 rota   -640 hata   -1  rota  6918 mm
   +5170 ms SAG      D/C/E/F 100  97  94  92  komut 1000/   0  yon   -643 rota   -643 hata   -0  rota  6920 mm
   +5180 ms SAG      D/C/E/F 100  97  92  91  komut 1000/   0  yon   -645 rota   -642 hata   -2  rota  6920 mm
   +5190 ms SAG      D/C/E/F  91  96  94  99  komut 1000/   0  yon   -647 rota   -644 hata   -3  rota  6921 mm
   +5201 ms SAG      D/C/E/F 100 100  95  89  komut 1000/   0  yon   -650 rota   -651 hata   +1  rota  6926 mm
   +5211 ms SAG      D/C/E/F  98  97  94  89  komut 1000/   0  yon   -652 rota   -654 hata   +2  rota  6928 mm
   +5221 ms SAG      D/C/E/F  94  99  98  95  komut 1000/   0  yon   -655 rota   -654 hata   -1  rota  6928 mm
   +5231 ms SAG      D/C/E/F 100 100  97  89  komut 1000/   0  yon   -657 rota   -656 hata   -1  rota  6929 mm
   +5241 ms SAG      D/C/E/F  97  98 100  98  komut 1000/   0  yon   -660 rota   -666 hata   +6  rota  6935 mm
   +5251 ms SAG      D/C/E/F  96  99 100  92  komut 1000/   0  yon   -662 rota   -669 hata   +6  rota  6936 mm
   +5261 ms SAG      D/C/E/F 100  97  99  95  komut 1000/   0  yon   -665 rota   -668 hata   +3  rota  6936 mm
   +5271 ms SAG      D/C/E/F  92  98 100  97  komut 1000/   0  yon   -668 rota   -667 hata   -0  rota  6936 mm
   +5281 ms SAG      D/C/E/F 100  98 100  89  komut 1000/   0  yon   -671 rota   -668 hata   -2  rota  6936 mm
   +5292 ms SAG      D/C/E/F  96  96 100  97  komut 1000/   0  yon   -673 rota   -672 hata   -2  rota  6938 mm
   +5303 ms SAG      D/C/E/F  98  97 100  90  komut 1000/   0  yon   -676 rota   -679 hata   +3  rota  6942 mm
   +5313 ms SAG      D/C/E/F  93  96  98  86  komut 1000/   0  yon   -679 rota   -682 hata   +3  rota  6944 mm
   +5323 ms SAG      D/C/E/F  98  97 100  64  komut 1000/   0  yon   -682 rota   -682 hata   +1  rota  6944 mm
   +5334 ms SAG      D/C/E/F  93  95 100   0  komut 1000/   0  yon   -685 rota   -683 hata   -2  rota  6944 mm
   +5344 ms SAG      D/C/E/F  95  96  99   0  komut 1000/   0  yon   -688 rota   -683 hata   -6  rota  6944 mm
   +5355 ms SAG      D/C/E/F  95  94  99  61  komut 1000/   0  yon   -691 rota   -687 hata   -4  rota  6947 mm
   +5365 ms SAG      D/C/E/F  94  95  98  89  komut 1000/   0  yon   -694 rota   -693 hata   -1  rota  6950 mm
   +5375 ms SAG      D/C/E/F  96  94  96  91  komut 1000/   0  yon   -697 rota   -699 hata   +1  rota  6954 mm
   +5386 ms SAG      D/C/E/F  94  92  71  90  komut 1000/   0  yon   -701 rota   -705 hata   +4  rota  6958 mm
   +5394 ms SAG      D/C/E/F  96  91  22  90  komut 1000/   0  yon   -703 rota   -708 hata   +5  rota  6962 mm
   +5405 ms SAG_BIT  D/C/E/F  96  88   0  89  komut  150/1000  yon   -707 rota   -712 hata   +5  rota  6966 mm
   +5415 ms T        D/C/E/F  92  86  29  87  komut  150/1000  yon   -709 rota   -714 hata   +5  rota  6969 mm
   +5428 ms T        D/C/E/F  92  85  78  88  komut  150/1000  yon   -713 rota   -717 hata   +4  rota  6975 mm
   +5441 ms T        D/C/E/F  94  75  92  88  komut  150/1000  yon   -716 rota   -719 hata   +3  rota  6980 mm
   +5453 ms T        D/C/E/F 100   8  93  87  komut  360/1000  yon   -718 rota   -720 hata   +2  rota  6986 mm
   +5473 ms T        D/C/E/F 100   0  91  88  komut  456/1000  yon   -718 rota   -720 hata   +2  rota  6986 mm
   +5483 ms T        D/C/E/F 100   0  90  86  komut  640/1000  yon   -718 rota   -720 hata   +2  rota  7000 mm
   +5494 ms T        D/C/E/F  97   1  90  89  komut  718/1000  yon   -717 rota   -720 hata   +3  rota  7005 mm
   +5505 ms T        D/C/E/F 100   6  86  81  komut  858/1000  yon   -716 rota   -720 hata   +4  rota  7009 mm
   +5517 ms T        D/C/E/F  99  25  87  86  komut  953/1000  yon   -715 rota   -720 hata   +5  rota  7013 mm
   +5527 ms T        D/C/E/F 100  47  86  85  komut 1000/ 917  yon   -713 rota   -720 hata   +6  rota  7018 mm
   +5539 ms T        D/C/E/F  98  76  83  85  komut 1000/ 830  yon   -712 rota   -720 hata   +8  rota  7026 mm
   +5550 ms T        D/C/E/F  94  83  82  84  komut 1000/ 903  yon   -711 rota   -719 hata   +8  rota  7031 mm
   +5562 ms T        D/C/E/F  93  83  81  86  komut 1000/ 941  yon   -711 rota   -719 hata   +8  rota  7038 mm
   +5573 ms T        D/C/E/F  98  86  65  88  komut 1000/ 825  yon   -711 rota   -719 hata   +9  rota  7048 mm
   +5584 ms T        D/C/E/F  95  84  53  88  komut 1000/ 819  yon   -710 rota   -719 hata   +9  rota  7054 mm
   +5596 ms T        D/C/E/F  98  86  45  90  komut 1000/ 794  yon   -710 rota   -719 hata   +9  rota  7061 mm
   +5606 ms T        D/C/E/F  97  87  38  88  komut 1000/ 773  yon   -711 rota   -719 hata   +8  rota  7067 mm
   +5617 ms T        D/C/E/F  94  86  36  88  komut 1000/ 801  yon   -711 rota   -719 hata   +8  rota  7075 mm
   +5627 ms T        D/C/E/F  96  87  34  85  komut 1000/ 801  yon   -711 rota   -719 hata   +8  rota  7080 mm
   +5638 ms T        D/C/E/F  97  88  32  85  komut 1000/ 794  yon   -712 rota   -719 hata   +7  rota  7090 mm
   +5649 ms T        D/C/E/F  96  88  30  87  komut 1000/ 783  yon   -712 rota   -719 hata   +7  rota  7097 mm
   +5661 ms T        D/C/E/F  96  89  26  88  komut 1000/ 758  yon   -713 rota   -719 hata   +6  rota  7104 mm
   +5673 ms T        D/C/E/F  94  89  24  86  komut 1000/ 764  yon   -713 rota   -719 hata   +6  rota  7115 mm
   +5684 ms T        D/C/E/F  94  89  19  88  komut 1000/ 743  yon   -714 rota   -719 hata   +5  rota  7122 mm
   +5696 ms T        D/C/E/F  96  89  13  86  komut 1000/ 722  yon   -714 rota   -719 hata   +4  rota  7129 mm
   +5708 ms T        D/C/E/F  93  92   0  88  komut 1000/ 634  yon   -715 rota   -719 hata   +4  rota  7140 mm
   +5719 ms T        D/C/E/F  95  93   0  87  komut 1000/ 669  yon   -716 rota   -719 hata   +3  rota  7147 mm
   +5729 ms T        D/C/E/F  94  91   2  84  komut 1000/ 696  yon   -717 rota   -719 hata   +2  rota  7154 mm
   +5741 ms T        D/C/E/F  94  94  15  84  komut 1000/ 758  yon   -717 rota   -719 hata   +1  rota  7161 mm
   +5752 ms T        D/C/E/F  95  94  34  71  komut 1000/ 804  yon   -718 rota   -719 hata   +1  rota  7170 mm
   +5761 ms SAG_BAS  D/C/E/F  95  94  61  30  komut 1000/-1000  yon   -719 rota   -719 hata   +0  rota  7175 mm
   +5772 ms SAG      D/C/E/F  95  95  88   0  komut 1000/-1000  yon   -720 rota   -719 hata   -1  rota  7193 mm
   +5782 ms SAG      D/C/E/F  95  94  95   6  komut 1000/-1000  yon   -720 rota   -719 hata   -1  rota  7200 mm
   +5792 ms SAG      D/C/E/F  93  95  95  48  komut 1000/-1000  yon   -721 rota   -719 hata   -2  rota  7206 mm
   +5802 ms SAG      D/C/E/F  97  98  96  79  komut 1000/-1000  yon   -722 rota   -719 hata   -3  rota  7209 mm
   +5812 ms SAG      D/C/E/F 100  99  96  86  komut 1000/   0  yon   -723 rota   -719 hata   -4  rota  7213 mm
   +5822 ms SAG      D/C/E/F  98  98  83  90  komut 1000/   0  yon   -725 rota   -720 hata   -5  rota  7217 mm
   +5832 ms SAG      D/C/E/F 100 100  68  93  komut 1000/   0  yon   -726 rota   -721 hata   -5  rota  7220 mm
   +5842 ms SAG      D/C/E/F 100  98  67  90  komut 1000/   0  yon   -728 rota   -723 hata   -5  rota  7225 mm
   +5852 ms SAG      D/C/E/F  96  92  80  91  komut 1000/   0  yon   -730 rota   -725 hata   -5  rota  7229 mm
   +5862 ms SAG      D/C/E/F 100  90  93  92  komut 1000/   0  yon   -732 rota   -728 hata   -4  rota  7232 mm
   +5872 ms SAG      D/C/E/F 100  94  97  89  komut 1000/   0  yon   -734 rota   -733 hata   -1  rota  7237 mm
   +5882 ms SAG      D/C/E/F 100  95 100  91  komut 1000/   0  yon   -736 rota   -737 hata   +1  rota  7240 mm
   +5892 ms SAG      D/C/E/F 100  93  97  91  komut 1000/   0  yon   -738 rota   -737 hata   -1  rota  7240 mm
   +5902 ms SAG      D/C/E/F  92  91  96  85  komut 1000/   0  yon   -741 rota   -739 hata   -2  rota  7241 mm
   +5912 ms SAG      D/C/E/F  99  93  96  91  komut 1000/   0  yon   -743 rota   -746 hata   +3  rota  7246 mm
   +5922 ms SAG      D/C/E/F 100  91  93  88  komut 1000/   0  yon   -746 rota   -750 hata   +4  rota  7248 mm
   +5933 ms SAG      D/C/E/F  92  89  96  96  komut 1000/   0  yon   -748 rota   -750 hata   +1  rota  7248 mm
   +5945 ms SAG      D/C/E/F 100  89  92  85  komut 1000/   0  yon   -751 rota   -750 hata   -2  rota  7248 mm
   +5955 ms SAG      D/C/E/F  94  84  92  96  komut 1000/   0  yon   -754 rota   -750 hata   -4  rota  7248 mm
   +5966 ms SAG      D/C/E/F  95  86  93  89  komut 1000/   0  yon   -756 rota   -751 hata   -5  rota  7249 mm
   +5976 ms SAG      D/C/E/F  99  84  89  87  komut 1000/   0  yon   -759 rota   -759 hata   -0  rota  7253 mm
   +5986 ms SAG      D/C/E/F  91  83  87  94  komut 1000/   0  yon   -761 rota   -764 hata   +3  rota  7256 mm
   +5997 ms SAG      D/C/E/F  95  85  87  85  komut 1000/   0  yon   -764 rota   -764 hata   -1  rota  7256 mm
   +6007 ms SAG      D/C/E/F  96  83  88  90  komut 1000/   0  yon   -767 rota   -764 hata   -3  rota  7256 mm
   +6017 ms SAG      D/C/E/F  97  86  86  65  komut 1000/   0  yon   -770 rota   -764 hata   -5  rota  7256 mm
   +6027 ms SAG      D/C/E/F  92  84  88  32  komut 1000/   0  yon   -773 rota   -769 hata   -4  rota  7259 mm
   +6038 ms SAG      D/C/E/F  99  84  87   2  komut 1000/   0  yon   -776 rota   -775 hata   -1  rota  7262 mm
   +6048 ms SAG      D/C/E/F  93  84  87  28  komut 1000/   0  yon   -778 rota   -778 hata   -0  rota  7264 mm
   +6058 ms SAG      D/C/E/F  97  83  86  69  komut 1000/   0  yon   -782 rota   -778 hata   -3  rota  7264 mm
   +6068 ms SAG      D/C/E/F  95  84  86  89  komut 1000/   0  yon   -784 rota   -783 hata   -2  rota  7267 mm
   +6078 ms SAG      D/C/E/F  94  84  82  88  komut 1000/   0  yon   -787 rota   -790 hata   +2  rota  7271 mm
   +6082 ms SAG      D/C/E/F  94  84  51  88  komut 1000/   0  yon   -788 rota   -791 hata   +2  rota  7272 mm
   +6093 ms SAG_BIT  D/C/E/F  92  84  12  92  komut  150/1000  yon   -792 rota   -791 hata   -1  rota  7272 mm
   +6103 ms T        D/C/E/F  92  84   0  88  komut  150/1000  yon   -795 rota   -791 hata   -4  rota  7272 mm
   +6114 ms T        D/C/E/F  89  84  17  86  komut  150/1000  yon   -798 rota   -795 hata   -3  rota  7275 mm
   +6126 ms T        D/C/E/F  92  82  55  81  komut  150/1000  yon   -801 rota   -800 hata   -1  rota  7280 mm
   +6137 ms T        D/C/E/F  90  76  80  83  komut  687/ 992  yon   -802 rota   -800 hata   -2  rota  7280 mm
   +6149 ms T        D/C/E/F  95  62  85  82  komut  665/1000  yon   -803 rota   -800 hata   -3  rota  7280 mm
   +6159 ms T        D/C/E/F  93  48  84  85  komut  723/1000  yon   -804 rota   -800 hata   -4  rota  7280 mm
   +6170 ms T        D/C/E/F 100  43  87  81  komut  790/1000  yon   -804 rota   -800 hata   -4  rota  7280 mm
   +6181 ms T        D/C/E/F  99  43  89  86  komut  801/1000  yon   -804 rota   -800 hata   -4  rota  7280 mm
   +6193 ms T        D/C/E/F 100  45  87  80  komut  921/1000  yon   -804 rota   -800 hata   -4  rota  7280 mm
   +6205 ms T        D/C/E/F 100  54  90  85  komut  934/1000  yon   -803 rota   -800 hata   -3  rota  7280 mm
   +6216 ms T        D/C/E/F 100  81  88  81  komut 1000/ 816  yon   -802 rota   -800 hata   -2  rota  7280 mm
   +6226 ms T        D/C/E/F  88  87  86  83  komut 1000/ 910  yon   -802 rota   -800 hata   -2  rota  7280 mm
   +6237 ms T        D/C/E/F  88  85  73  78  komut 1000/ 856  yon   -801 rota   -800 hata   -1  rota  7280 mm
   +6250 ms T        D/C/E/F  86  87  67  78  komut 1000/ 843  yon   -801 rota   -800 hata   -1  rota  7280 mm
   +6260 ms T        D/C/E/F 100  95  66  90  komut 1000/ 830  yon   -801 rota   -800 hata   -1  rota  7280 mm
   +6270 ms T        D/C/E/F  99  94  57  86  komut 1000/ 819  yon   -801 rota   -800 hata   -1  rota  7280 mm
   +6280 ms T        D/C/E/F  94  92  52  87  komut 1000/ 836  yon   -801 rota   -800 hata   -1  rota  7280 mm
   +6292 ms T        D/C/E/F  98  95  50  87  komut 1000/ 822  yon   -801 rota   -800 hata   -2  rota  7280 mm
   +6303 ms T        D/C/E/F  99  95  48  86  komut 1000/ 828  yon   -802 rota   -800 hata   -2  rota  7280 mm
   +6313 ms T        D/C/E/F  96  92  52  87  komut 1000/ 883  yon   -802 rota   -802 hata   -0  rota  7283 mm
   +6324 ms T        D/C/E/F  96  92  55  87  komut 1000/ 893  yon   -803 rota   -805 hata   +2  rota  7288 mm
   +6336 ms T        D/C/E/F  95  90  61  87  komut 1000/ 933  yon   -803 rota   -805 hata   +2  rota  7288 mm
   +6358 ms T        D/C/E/F  95  90  61  88  komut 1000/ 932  yon   -804 rota   -805 hata   +2  rota  7288 mm
   +6371 ms T        D/C/E/F  95  86  77  86  komut  933/1000  yon   -805 rota   -805 hata   +1  rota  7288 mm
   +6381 ms T        D/C/E/F  96  85  78  86  komut  973/ 986  yon   -805 rota   -805 hata   +0  rota  7288 mm
   +6393 ms T        D/C/E/F  95  83  79  86  komut  956/1000  yon   -805 rota   -805 hata   +0  rota  7288 mm
   +6404 ms T        D/C/E/F  95  84  78  84  komut  977/ 982  yon   -805 rota   -805 hata   +0  rota  7288 mm
   +6414 ms T        D/C/E/F  96  84  78  85  komut 1000/ 944  yon   -805 rota   -805 hata   -0  rota  7288 mm
   +6425 ms T        D/C/E/F  94  83  76  86  komut 1000/ 946  yon   -805 rota   -805 hata   -0  rota  7288 mm
   +6436 ms T        D/C/E/F  95  82  77  87  komut  968/ 991  yon   -805 rota   -805 hata   -0  rota  7288 mm
   +6447 ms T        D/C/E/F  95  81  75  88  komut  979/ 980  yon   -806 rota   -805 hata   -0  rota  7288 mm
   +6459 ms T        D/C/E/F  90  81  74  85  komut 1000/ 952  yon   -806 rota   -805 hata   -0  rota  7288 mm
   +6470 ms T        D/C/E/F  42  82  69  52  komut 1000/ 952  yon   -806 rota   -805 hata   -0  rota  7288 mm
   +6474 ms K        D/C/E/F   0  57  69   3  komut  960/ 960  yon   -806 rota   -805 hata   -0  rota  7288 mm
   +6485 ms K        D/C/E/F  28   5   0   6  komut  960/ 960  yon   -806 rota   -805 hata   -1  rota  7288 mm
   +6496 ms T        D/C/E/F  87   4  22  59  komut  944/1000  yon   -806 rota   -805 hata   -1  rota  7288 mm
   +6507 ms T        D/C/E/F  96  58  68  85  komut  902/1000  yon   -806 rota   -805 hata   -1  rota  7288 mm
   +6517 ms T        D/C/E/F  95  83  67  85  komut 1000/ 871  yon   -806 rota   -805 hata   -1  rota  7288 mm
   +6530 ms T        D/C/E/F  96  80  61  77  komut 1000/ 861  yon   -806 rota   -805 hata   -1  rota  7288 mm
   +6542 ms T        D/C/E/F  89  81  68  82  komut 1000/ 958  yon   -807 rota   -805 hata   -1  rota  7288 mm
   +6553 ms T        D/C/E/F  96  84  78  85  komut  970/ 989  yon   -807 rota   -805 hata   -1  rota  7288 mm
   +6564 ms T        D/C/E/F  97  86  80  87  komut  956/1000  yon   -807 rota   -808 hata   +1  rota  7294 mm
   +6574 ms T        D/C/E/F  98  86  81  85  komut  940/1000  yon   -807 rota   -809 hata   +1  rota  7296 mm
   +6584 ms T        D/C/E/F  97  87  82  88  komut  966/ 993  yon   -807 rota   -808 hata   +1  rota  7296 mm
   +6596 ms T        D/C/E/F  98  86  81  84  komut  972/ 987  yon   -807 rota   -809 hata   +1  rota  7296 mm
   +6606 ms T        D/C/E/F 100  85  82  86  komut  973/ 986  yon   -807 rota   -809 hata   +1  rota  7296 mm
   +6616 ms T        D/C/E/F  98  86  82  87  komut  978/ 981  yon   -808 rota   -809 hata   +1  rota  7296 mm
   +6626 ms T        D/C/E/F  98  87  84  87  komut  984/ 975  yon   -808 rota   -809 hata   +1  rota  7296 mm
   +6636 ms T        D/C/E/F  97  87  83  87  komut  988/ 971  yon   -807 rota   -808 hata   +1  rota  7296 mm
   +6647 ms T        D/C/E/F  98  90  85  87  komut  987/ 972  yon   -807 rota   -809 hata   +1  rota  7296 mm
   +6658 ms T        D/C/E/F  97  91  86  88  komut  982/ 977  yon   -807 rota   -809 hata   +1  rota  7296 mm
   +6669 ms T        D/C/E/F  97  90  87  88  komut  981/ 978  yon   -807 rota   -810 hata   +2  rota  7303 mm
   +6680 ms T        D/C/E/F  97  90  87  88  komut  993/ 966  yon   -807 rota   -811 hata   +3  rota  7312 mm
   +6692 ms T        D/C/E/F  95  91  87  89  komut  981/ 978  yon   -807 rota   -810 hata   +3  rota  7322 mm
   +6702 ms T        D/C/E/F  97  92  88  86  komut  972/ 987  yon   -807 rota   -810 hata   +3  rota  7330 mm
   +6715 ms T        D/C/E/F  95  90  87  85  komut  964/ 995  yon   -807 rota   -810 hata   +3  rota  7338 mm
   +6725 ms T        D/C/E/F  96  89  87  89  komut  968/ 991  yon   -807 rota   -810 hata   +2  rota  7345 mm
   +6736 ms T        D/C/E/F  95  87  89  86  komut  974/ 985  yon   -808 rota   -810 hata   +2  rota  7355 mm
   +6747 ms T        D/C/E/F  97  88  89  87  komut  974/ 985  yon   -808 rota   -810 hata   +2  rota  7364 mm
   +6757 ms T        D/C/E/F  95  90  89  86  komut  983/ 976  yon   -808 rota   -810 hata   +2  rota  7372 mm
   +6767 ms T        D/C/E/F  96  89  90  87  komut  983/ 976  yon   -808 rota   -809 hata   +2  rota  7379 mm
   +6778 ms T        D/C/E/F  96  89  90  86  komut  985/ 974  yon   -808 rota   -809 hata   +2  rota  7386 mm
   +6790 ms T        D/C/E/F  94  89  90  89  komut  983/ 976  yon   -808 rota   -810 hata   +2  rota  7394 mm
   +6802 ms T        D/C/E/F  95  89  89  89  komut  978/ 981  yon   -807 rota   -809 hata   +2  rota  7406 mm
   +6815 ms T        D/C/E/F  93  87  90  87  komut  969/ 990  yon   -808 rota   -810 hata   +2  rota  7414 mm
   +6825 ms T        D/C/E/F  93  86  91  87  komut  971/ 988  yon   -808 rota   -809 hata   +2  rota  7422 mm
   +6835 ms T        D/C/E/F  95  86  89  88  komut  979/ 980  yon   -808 rota   -809 hata   +2  rota  7432 mm
   +6845 ms T        D/C/E/F  95  87  90  89  komut  982/ 977  yon   -808 rota   -809 hata   +2  rota  7438 mm
   +6856 ms T        D/C/E/F  96  85  90  86  komut  986/ 973  yon   -808 rota   -809 hata   +2  rota  7449 mm
   +6867 ms T        D/C/E/F  95  85  88  86  komut  981/ 978  yon   -808 rota   -809 hata   +2  rota  7457 mm
   +6878 ms T        D/C/E/F  97  85  86  87  komut  976/ 983  yon   -808 rota   -809 hata   +2  rota  7465 mm
   +6890 ms T        D/C/E/F  96  85  86  89  komut  981/ 978  yon   -808 rota   -809 hata   +2  rota  7473 mm
   +6901 ms T        D/C/E/F  96  85  83  88  komut  972/ 987  yon   -808 rota   -809 hata   +2  rota  7482 mm
   +6911 ms T        D/C/E/F  99  85  81  65  komut 1000/ 911  yon   -808 rota   -809 hata   +2  rota  7492 mm
   +6915 ms SAG_BAS  D/C/E/F  99  85  81   9  komut 1000/-1000  yon   -808 rota   -809 hata   +2  rota  7494 mm
   +6926 ms SAG      D/C/E/F  96  84  45   0  komut 1000/-1000  yon   -808 rota   -809 hata   +1  rota  7503 mm
   +6936 ms SAG      D/C/E/F  96  82   7  48  komut 1000/-1000  yon   -808 rota   -809 hata   +1  rota  7510 mm
   +6948 ms SAG      D/C/E/F  94  80  64  80  komut 1000/-1000  yon   -808 rota   -809 hata   +1  rota  7518 mm
   +6959 ms SAG      D/C/E/F  91  82  80  85  komut 1000/   0  yon   -808 rota   -809 hata   +1  rota  7523 mm
   +6969 ms SAG      D/C/E/F  98  84  83  83  komut 1000/   0  yon   -809 rota   -809 hata   +0  rota  7526 mm
   +6979 ms SAG      D/C/E/F  93  83  84  89  komut 1000/   0  yon   -810 rota   -810 hata   -0  rota  7529 mm
   +6989 ms SAG      D/C/E/F  98  84  83  88  komut 1000/   0  yon   -810 rota   -810 hata   -1  rota  7535 mm
   +6999 ms SAG      D/C/E/F 100  88  87  89  komut 1000/   0  yon   -811 rota   -810 hata   -1  rota  7538 mm
   +7009 ms SAG      D/C/E/F 100  87  90  94  komut 1000/   0  yon   -813 rota   -811 hata   -2  rota  7541 mm
   +7019 ms SAG      D/C/E/F  97  88  88  90  komut 1000/   0  yon   -814 rota   -813 hata   -2  rota  7547 mm
   +7029 ms SAG      D/C/E/F 100  89  89  95  komut 1000/   0  yon   -816 rota   -814 hata   -2  rota  7549 mm
   +7040 ms SAG      D/C/E/F  98  84  88  97  komut 1000/   0  yon   -818 rota   -816 hata   -2  rota  7552 mm
   +7050 ms SAG      D/C/E/F  98  86  90  92  komut 1000/   0  yon   -820 rota   -816 hata   -3  rota  7553 mm
   +7060 ms SAG      D/C/E/F 100  87  87  97  komut 1000/   0  yon   -822 rota   -820 hata   -2  rota  7556 mm
   +7070 ms SAG      D/C/E/F  93  85  89  90  komut 1000/   0  yon   -824 rota   -824 hata   +0  rota  7560 mm
   +7080 ms SAG      D/C/E/F  98  86  90  94  komut 1000/   0  yon   -826 rota   -824 hata   -2  rota  7560 mm
   +7090 ms SAG      D/C/E/F  95  87  88  92  komut 1000/   0  yon   -828 rota   -824 hata   -4  rota  7560 mm
   +7100 ms SAG      D/C/E/F  96  87  86  86  komut 1000/   0  yon   -830 rota   -829 hata   -1  rota  7564 mm
   +7111 ms SAG      D/C/E/F  94  90  90  94  komut 1000/   0  yon   -833 rota   -835 hata   +2  rota  7568 mm
   +7123 ms SAG      D/C/E/F  94  91  91  91  komut 1000/   0  yon   -837 rota   -836 hata   -1  rota  7568 mm
   +7134 ms SAG      D/C/E/F  93  91  89  87  komut 1000/   0  yon   -839 rota   -838 hata   -1  rota  7570 mm
   +7145 ms SAG      D/C/E/F  92  92  92  92  komut 1000/   0  yon   -842 rota   -847 hata   +5  rota  7575 mm
   +7155 ms SAG      D/C/E/F  94  93  93  93  komut 1000/   0  yon   -845 rota   -850 hata   +4  rota  7576 mm
   +7165 ms SAG      D/C/E/F  93  94  94  94  komut 1000/   0  yon   -848 rota   -850 hata   +2  rota  7576 mm
   +7175 ms SAG      D/C/E/F  93  95  96  94  komut 1000/   0  yon   -851 rota   -849 hata   -2  rota  7576 mm
   +7185 ms SAG      D/C/E/F  96  96  96  88  komut 1000/   0  yon   -853 rota   -849 hata   -4  rota  7576 mm
   +7196 ms SAG      D/C/E/F  93  97  97  89  komut 1000/   0  yon   -857 rota   -855 hata   -1  rota  7579 mm
   +7207 ms SAG      D/C/E/F  96  96 100  95  komut 1000/   0  yon   -860 rota   -862 hata   +3  rota  7583 mm
   +7231 ms SAG      D/C/E/F  96  95 100  90  komut 1000/   0  yon   -862 rota   -863 hata   +1  rota  7584 mm
   +7243 ms SAG      D/C/E/F  96  95  99  94  komut 1000/   0  yon   -870 rota   -872 hata   +2  rota  7589 mm
   +7253 ms SAG      D/C/E/F  95  97  98  91  komut 1000/   0  yon   -873 rota   -877 hata   +5  rota  7592 mm
   +7263 ms SAG      D/C/E/F  96  97  99  91  komut 1000/   0  yon   -876 rota   -877 hata   +2  rota  7592 mm
   +7273 ms SAG      D/C/E/F  96  98  97  91  komut 1000/   0  yon   -879 rota   -877 hata   -1  rota  7592 mm
   +7283 ms SAG      D/C/E/F  97  97  98  80  komut 1000/   0  yon   -882 rota   -883 hata   +1  rota  7596 mm
   +7295 ms SAG      D/C/E/F  97  97  99  31  komut 1000/   0  yon   -885 rota   -889 hata   +4  rota  7602 mm
   +7305 ms SAG      D/C/E/F  97  96  99   0  komut 1000/   0  yon   -888 rota   -892 hata   +4  rota  7606 mm
   +7316 ms SAG      D/C/E/F  96  96  99   5  komut 1000/   0  yon   -892 rota   -895 hata   +3  rota  7609 mm
   +7327 ms SAG      D/C/E/F  97  95  98  57  komut 1000/   0  yon   -895 rota   -897 hata   +2  rota  7613 mm
   +7337 ms SAG      D/C/E/F  97  93  98  91  komut 1000/   0  yon   -898 rota   -898 hata   +0  rota  7617 mm
   +7349 ms SAG      D/C/E/F  98  90  40  91  komut 1000/   0  yon   -902 rota   -900 hata   -2  rota  7623 mm
   +7351 ms SAG      D/C/E/F  98  90  40  91  komut 1000/   0  yon   -902 rota   -900 hata   -2  rota  7623 mm
   +7363 ms SAG_BIT  D/C/E/F  95  88   0  88  komut    0/1000  yon   -906 rota   -900 hata   -7  rota  7630 mm
   +7375 ms T        D/C/E/F  95  86   4  88  komut    0/1000  yon   -910 rota   -901 hata   -9  rota  7633 mm
   +7385 ms T        D/C/E/F  95  80  53  85  komut    0/1000  yon   -912 rota   -901 hata  -11  rota  7637 mm
   +7396 ms T        D/C/E/F  88  39  85  84  komut    0/1000  yon   -915 rota   -901 hata  -14  rota  7643 mm
   +7408 ms T        D/C/E/F  96   3  88  84  komut  356/1000  yon   -916 rota   -901 hata  -15  rota  7646 mm
   +7419 ms T        D/C/E/F  95   0  87  85  komut  466/1000  yon   -917 rota   -901 hata  -16  rota  7650 mm
   +7429 ms T        D/C/E/F  90   0  87  87  komut  586/1000  yon   -917 rota   -901 hata  -16  rota  7654 mm
   +7440 ms T        D/C/E/F 100   0  84  81  komut  708/1000  yon   -916 rota   -901 hata  -16  rota  7660 mm
   +7450 ms T        D/C/E/F  91   2  84  86  komut  712/1000  yon   -916 rota   -900 hata  -16  rota  7665 mm
   +7463 ms T        D/C/E/F  97   2  83  79  komut  783/1000  yon   -915 rota   -900 hata  -15  rota  7670 mm
   +7474 ms T        D/C/E/F  93   0  85  83  komut  736/1000  yon   -914 rota   -900 hata  -14  rota  7674 mm
   +7486 ms T        D/C/E/F  97   0  80  82  komut  785/1000  yon   -913 rota   -900 hata  -13  rota  7680 mm
   +7496 ms T        D/C/E/F  82   0  77  80  komut  789/1000  yon   -912 rota   -900 hata  -12  rota  7685 mm
   +7507 ms T        D/C/E/F  81   0  71  71  komut  825/1000  yon   -911 rota   -900 hata  -11  rota  7690 mm
   +7518 ms T        D/C/E/F  76   0  72  72  komut  793/1000  yon   -910 rota   -900 hata  -10  rota  7697 mm
   +7528 ms T        D/C/E/F  87   0  81  80  komut  721/1000  yon   -909 rota   -900 hata  -10  rota  7702 mm
   +7538 ms T        D/C/E/F 100   0  88  93  komut  668/1000  yon   -909 rota   -900 hata   -9  rota  7710 mm
   +7548 ms T        D/C/E/F  92   0  84  84  komut  715/1000  yon   -908 rota   -900 hata   -8  rota  7716 mm
   +7558 ms T        D/C/E/F  92   2  84  84  komut  729/1000  yon   -907 rota   -900 hata   -8  rota  7721 mm
   +7569 ms T        D/C/E/F  97   4  82  85  komut  761/1000  yon   -907 rota   -900 hata   -7  rota  7728 mm
   +7579 ms T        D/C/E/F  97   7  85  84  komut  752/1000  yon   -906 rota   -900 hata   -6  rota  7735 mm
   +7589 ms T        D/C/E/F  94  12  83  84  komut  810/1000  yon   -905 rota   -900 hata   -5  rota  7742 mm
   +7600 ms T        D/C/E/F  87  19  82  82  komut  817/1000  yon   -904 rota   -900 hata   -4  rota  7750 mm
   +7612 ms T        D/C/E/F  94  27  82  83  komut  862/1000  yon   -903 rota   -900 hata   -4  rota  7757 mm
   +7623 ms T        D/C/E/F  86  31  82  81  komut  858/1000  yon   -902 rota   -900 hata   -3  rota  7765 mm
   +7635 ms T        D/C/E/F  95  43  90  90  komut  868/1000  yon   -902 rota   -900 hata   -2  rota  7772 mm
   +7646 ms T        D/C/E/F  94  63  91  89  komut  951/1000  yon   -901 rota   -900 hata   -2  rota  7781 mm
   +7656 ms T        D/C/E/F  95  71  89  72  komut 1000/ 924  yon   -901 rota   -900 hata   -1  rota  7788 mm
   +7668 ms T        D/C/E/F  95  76  88  66  komut 1000/ 895  yon   -900 rota   -900 hata   -1  rota  7797 mm
   +7679 ms T        D/C/E/F  93  81  87  71  komut 1000/ 892  yon   -900 rota   -900 hata   -0  rota  7804 mm
   +7690 ms T        D/C/E/F  99  84  75  86  komut 1000/ 898  yon   -900 rota   -900 hata   +0  rota  7813 mm
   +7700 ms T        D/C/E/F 100  89  32  88  komut 1000/ 634  yon   -900 rota   -900 hata   +0  rota  7820 mm
   +7711 ms T        D/C/E/F  98  93   1  89  komut 1000/ 511  yon   -900 rota   -900 hata   +0  rota  7827 mm
   +7721 ms T        D/C/E/F  98  94   8  89  komut 1000/ 631  yon   -900 rota   -900 hata   +0  rota  7834 mm
   +7732 ms T        D/C/E/F  94  93  45  68  komut 1000/ 826  yon   -900 rota   -900 hata   -0  rota  7842 mm
   +7736 ms SAG_BAS  D/C/E/F  94  95  87  30  komut 1000/-1000  yon   -900 rota   -900 hata   -0  rota  7845 mm
   +7746 ms SAG      D/C/E/F  95  92  92   2  komut 1000/-1000  yon   -900 rota   -900 hata   -1  rota  7852 mm
   +7758 ms SAG      D/C/E/F  90  89  92   0  komut 1000/-1000  yon   -901 rota   -899 hata   -1  rota  7861 mm
   +7768 ms SAG      D/C/E/F  91  93  94  14  komut 1000/-1000  yon   -901 rota   -899 hata   -2  rota  7866 mm
   +7778 ms SAG      D/C/E/F  76  93  97  43  komut 1000/   0  yon   -902 rota   -899 hata   -3  rota  7869 mm
   +7788 ms SAG      D/C/E/F  78  78  96  46  komut 1000/   0  yon   -903 rota   -899 hata   -4  rota  7874 mm
   +7799 ms SAG      D/C/E/F  76  55  77  46  komut 1000/   0  yon   -905 rota   -900 hata   -5  rota  7877 mm
   +7810 ms SAG      D/C/E/F  71  64  78  68  komut 1000/   0  yon   -907 rota   -899 hata   -7  rota  7882 mm
   +7820 ms SAG      D/C/E/F  76  71  83  69  komut 1000/   0  yon   -908 rota   -899 hata   -9  rota  7886 mm
   +7831 ms SAG      D/C/E/F  77  73  79  62  komut 1000/   0  yon   -910 rota   -900 hata  -11  rota  7889 mm
   +7841 ms SAG      D/C/E/F  70  68  80  58  komut 1000/   0  yon   -912 rota   -899 hata  -13  rota  7894 mm
   +7851 ms SAG      D/C/E/F  72  68  80  48  komut 1000/   0  yon   -915 rota   -899 hata  -15  rota  7898 mm
   +7861 ms SAG      D/C/E/F  74  64  77  37  komut 1000/   0  yon   -917 rota   -899 hata  -18  rota  7902 mm
   +7871 ms SAG      D/C/E/F  68  65  76  22  komut 1000/   0  yon   -919 rota   -900 hata  -19  rota  7905 mm
   +7881 ms SAG      D/C/E/F  71  75  80   6  komut 1000/   0  yon   -922 rota   -899 hata  -22  rota  7910 mm
   +7891 ms SAG      D/C/E/F  91  88  96   1  komut 1000/   0  yon   -924 rota   -900 hata  -24  rota  7913 mm
   +7902 ms SAG      D/C/E/F 100  92 100   5  komut 1000/   0  yon   -927 rota   -900 hata  -27  rota  7920 mm
   +7912 ms SAG      D/C/E/F 100  91  98  28  komut 1000/   0  yon   -929 rota   -900 hata  -29  rota  7922 mm
   +7922 ms SAG      D/C/E/F  96  90  96  64  komut 1000/   0  yon   -932 rota   -900 hata  -31  rota  7925 mm
   +7932 ms SAG      D/C/E/F 100  94  97 100  komut 1000/   0  yon   -934 rota   -900 hata  -34  rota  7928 mm
   +7943 ms SAG      D/C/E/F 100  93  97 100  komut 1000/   0  yon   -937 rota   -903 hata  -34  rota  7928 mm
   +7954 ms SAG      D/C/E/F  93  89  76 100  komut 1000/   0  yon   -940  (ROTADAN KOPUK)
   +7964 ms SAG      D/C/E/F  98  92  32  85  komut 1000/   0  yon   -942  (ROTADAN KOPUK)
   +7965 ms SAG      D/C/E/F  98  92  32  85  komut 1000/   0  yon   -942  (ROTADAN KOPUK)
   +7975 ms SAG_BIT  D/C/E/F  97  92   4  86  komut  150/1000  yon   -945  (ROTADAN KOPUK)
   +7985 ms T        D/C/E/F  95  90   0  81  komut  150/1000  yon   -948  (ROTADAN KOPUK)
   +7995 ms T        D/C/E/F 100  92  20  91  komut  150/1000  yon   -950  (ROTADAN KOPUK)
   +8006 ms T        D/C/E/F  95  85  54  89  komut  150/1000  yon   -952  (ROTADAN KOPUK)
   +8016 ms T        D/C/E/F  94  81  83 100  komut  150/1000  yon   -954  (ROTADAN KOPUK)
   +8026 ms T        D/C/E/F 100  79  86  95  komut  732/ 947  yon   -955  (ROTADAN KOPUK)
   +8036 ms T        D/C/E/F 100  66  87  99  komut  772/1000  yon   -955  (ROTADAN KOPUK)
   +8046 ms T        D/C/E/F 100  54  87  94  komut  823/1000  yon   -955  (ROTADAN KOPUK)
   +8057 ms T        D/C/E/F 100  52  84  90  komut  919/1000  yon   -955  (ROTADAN KOPUK)
   +8067 ms T        D/C/E/F  97  58  85  84  komut  957/1000  yon   -954  (ROTADAN KOPUK)
   +8079 ms T        D/C/E/F 100  67  86  62  komut 1000/ 866  yon   -953  (ROTADAN KOPUK)
   +8089 ms T        D/C/E/F  97  77  84  70  komut 1000/ 858  yon   -953  (ROTADAN KOPUK)
   +8111 ms T        D/C/E/F  98  77  84  70  komut 1000/ 879  yon   -952  (ROTADAN KOPUK)
   +8122 ms T        D/C/E/F  98  78  81  79  komut 1000/ 930  yon   -952  (ROTADAN KOPUK)
   +8134 ms T        D/C/E/F 100  89  92  95  komut  956/1000  yon   -952  (ROTADAN KOPUK)
   +8145 ms T        D/C/E/F 100  85  91  85  komut  916/1000  yon   -953  (ROTADAN KOPUK)
   +8157 ms T        D/C/E/F  97  85  92  85  komut  924/1000  yon   -953  (ROTADAN KOPUK)
   +8167 ms T        D/C/E/F 100  82  93  85  komut  911/1000  yon   -953  (ROTADAN KOPUK)
   +8179 ms T        D/C/E/F 100  78  94  84  komut  909/1000  yon   -953  (ROTADAN KOPUK)
   +8193 ms T        D/C/E/F 100  79  94  86  komut  935/1000  yon   -953  (ROTADAN KOPUK)
   +8203 ms T        D/C/E/F 100  81  93  86  komut  961/ 998  yon   -953  (ROTADAN KOPUK)
   +8214 ms T        D/C/E/F 100  84  94  86  komut  968/ 991  yon   -952  (ROTADAN KOPUK)
   +8224 ms T        D/C/E/F 100  86  92  87  komut  983/ 976  yon   -952  (ROTADAN KOPUK)
   +8235 ms T        D/C/E/F 100  87  91  89  komut 1000/ 948  yon   -952  (ROTADAN KOPUK)
   +8247 ms T        D/C/E/F 100  90  91  87  komut 1000/ 948  yon   -952  (ROTADAN KOPUK)
   +8258 ms T        D/C/E/F  99  90  91  88  komut  983/ 976  yon   -952  (ROTADAN KOPUK)
   +8269 ms T        D/C/E/F  99  89  91  86  komut  981/ 978  yon   -952  (ROTADAN KOPUK)
   +8280 ms T        D/C/E/F  97  89  91  87  komut  985/ 974  yon   -952  (ROTADAN KOPUK)
   +8293 ms T        D/C/E/F 100  87  92  88  komut  976/ 983  yon   -952  (ROTADAN KOPUK)
   +8304 ms T        D/C/E/F 100  87  92  88  komut  964/ 995  yon   -952  (ROTADAN KOPUK)
   +8314 ms T        D/C/E/F  97  84  92  88  komut  914/1000  yon   -952  (ROTADAN KOPUK)
   +8324 ms T        D/C/E/F  92  81  91  89  komut  916/1000  yon   -952  (ROTADAN KOPUK)
   +8335 ms T        D/C/E/F  88  80  90  86  komut  934/1000  yon   -952  (ROTADAN KOPUK)
   +8347 ms T        D/C/E/F  64  78  89  87  komut  888/1000  yon   -952  (ROTADAN KOPUK)
   +8360 ms T        D/C/E/F  64  79  89  85  komut  915/1000  yon   -952  (ROTADAN KOPUK)
   +8370 ms T        D/C/E/F  76  78  86  86  komut  949/1000  yon   -952  (ROTADAN KOPUK)
   +8380 ms T        D/C/E/F  88  81  85  88  komut 1000/ 925  yon   -951  (ROTADAN KOPUK)
   +8392 ms T        D/C/E/F  96  80  83  86  komut 1000/ 954  yon   -951  (ROTADAN KOPUK)
   +8402 ms T        D/C/E/F  96  81  83  87  komut  996/ 963  yon   -951  (ROTADAN KOPUK)
   +8413 ms T        D/C/E/F  92  82  80  85  komut  990/ 969  yon   -951  (ROTADAN KOPUK)
   +8424 ms T        D/C/E/F  44  80  80  88  komut  877/1000  yon   -951  (ROTADAN KOPUK)
   +8428 ms SOL_BAS  D/C/E/F   0  80  80  87  komut -1000/1000  yon   -951  (ROTADAN KOPUK)
   +8439 ms SOL      D/C/E/F  16  27  81  85  komut -1000/1000  yon   -951  (ROTADAN KOPUK)
   +8452 ms SOL      D/C/E/F  76   0  82  83  komut -1000/1000  yon   -951  (ROTADAN KOPUK)
   +8462 ms SOL      D/C/E/F  94  17  81  83  komut -1000/1000  yon   -951  (ROTADAN KOPUK)
   +8472 ms SOL      D/C/E/F  96  68  85  82  komut    0/1000  yon   -950  (ROTADAN KOPUK)
   +8482 ms SOL      D/C/E/F  95  82  86  85  komut    0/1000  yon   -950  (ROTADAN KOPUK)
   +8493 ms SOL      D/C/E/F 100  83  83  82  komut    0/1000  yon   -949  (ROTADAN KOPUK)
   +8503 ms SOL      D/C/E/F 100  83  85  85  komut    0/1000  yon   -948  (ROTADAN KOPUK)
   +8513 ms SOL      D/C/E/F  97  83  84  85  komut    0/1000  yon   -946  (ROTADAN KOPUK)
   +8523 ms SOL      D/C/E/F 100  85  85  87  komut    0/1000  yon   -945  (ROTADAN KOPUK)
   +8534 ms SOL      D/C/E/F 100  91  90  92  komut    0/1000  yon   -943  (ROTADAN KOPUK)
   +8544 ms SOL      D/C/E/F  95  87  86  83  komut    0/1000  yon   -941  (ROTADAN KOPUK)
   +8554 ms SOL      D/C/E/F  99  87  86  87  komut    0/1000  yon   -940  (ROTADAN KOPUK)
   +8565 ms SOL      D/C/E/F 100  92  91  90  komut    0/1000  yon   -937  (ROTADAN KOPUK)
   +8575 ms SOL      D/C/E/F  98  92  90  82  komut    0/1000  yon   -935  (ROTADAN KOPUK)
   +8586 ms SOL      D/C/E/F 100  96  89  86  komut    0/1000  yon   -933  (ROTADAN KOPUK)
   +8596 ms SOL      D/C/E/F  98  93  94  92  komut    0/1000  yon   -931  (ROTADAN KOPUK)
   +8606 ms SOL      D/C/E/F  97  98  91  84  komut    0/1000  yon   -928  (ROTADAN KOPUK)
   +8616 ms SOL      D/C/E/F 100 100  95  85  komut    0/1000  yon   -926  (ROTADAN KOPUK)
   +8626 ms SOL      D/C/E/F 100  99  94  88  komut    0/1000  yon   -924  (ROTADAN KOPUK)
   +8638 ms SOL      D/C/E/F  99  98  96  85  komut    0/1000  yon   -921  (ROTADAN KOPUK)
   +8648 ms SOL      D/C/E/F 100 100  98  84  komut    0/1000  yon   -918  (ROTADAN KOPUK)
   +8658 ms SOL      D/C/E/F 100  99  98  84  komut    0/1000  yon   -916  (ROTADAN KOPUK)
   +8668 ms SOL      D/C/E/F 100  99  98  83  komut    0/1000  yon   -913  (ROTADAN KOPUK)
   +8679 ms SOL      D/C/E/F 100 100 100  88  komut    0/1000  yon   -911  (ROTADAN KOPUK)
   +8689 ms SOL      D/C/E/F  98  99  98  84  komut    0/1000  yon   -908  (ROTADAN KOPUK)
   +8699 ms SOL      D/C/E/F 100 100  97  89  komut    0/1000  yon   -906  (ROTADAN KOPUK)
   +8709 ms SOL      D/C/E/F 100 100  97  85  komut    0/1000  yon   -903  (ROTADAN KOPUK)
   +8719 ms SOL      D/C/E/F 100 100  97  84  komut    0/1000  yon   -900  (ROTADAN KOPUK)
   +8729 ms SOL      D/C/E/F 100 100  99  85  komut    0/1000  yon   -897  (ROTADAN KOPUK)
   +8740 ms SOL      D/C/E/F 100 100  98  86  komut    0/1000  yon   -894  (ROTADAN KOPUK)
   +8750 ms SOL      D/C/E/F 100 100  98  87  komut    0/1000  yon   -891  (ROTADAN KOPUK)
   +8760 ms SOL      D/C/E/F 100  99  99  86  komut    0/1000  yon   -888  (ROTADAN KOPUK)
   +8770 ms SOL      D/C/E/F 100  97  97  85  komut    0/1000  yon   -885  (ROTADAN KOPUK)
   +8780 ms SOL      D/C/E/F 100  95  98  85  komut    0/1000  yon   -882  (ROTADAN KOPUK)
   +8791 ms SOL      D/C/E/F 100  94  97  85  komut    0/1000  yon   -879  (ROTADAN KOPUK)
   +8802 ms SOL      D/C/E/F 100  92  97  87  komut    0/1000  yon   -876  (ROTADAN KOPUK)
   +8812 ms SOL      D/C/E/F 100  90  96  87  komut    0/1000  yon   -872  (ROTADAN KOPUK)
   +8823 ms SOL      D/C/E/F 100  90  94  87  komut    0/1000  yon   -869  (ROTADAN KOPUK)
   +8833 ms SOL      D/C/E/F  97  89  94  87  komut    0/1000  yon   -866  (ROTADAN KOPUK)
   +8843 ms SOL      D/C/E/F  57  89  93  88  komut    0/1000  yon   -863  (ROTADAN KOPUK)
   +8853 ms SOL      D/C/E/F   3  86  92  87  komut    0/1000  yon   -860  (ROTADAN KOPUK)
   +8864 ms SOL      D/C/E/F   1  86  91  87  komut    0/1000  yon   -857  (ROTADAN KOPUK)
   +8874 ms SOL      D/C/E/F  95  85  89  87  komut    0/1000  yon   -854  (ROTADAN KOPUK)
   +8885 ms SOL      D/C/E/F  98  84  87  86  komut    0/1000  yon   -850  (ROTADAN KOPUK)
   +8897 ms SOL      D/C/E/F  98  70  88  87  komut    0/1000  yon   -847  (ROTADAN KOPUK)
   +8902 ms SOL      D/C/E/F  98  17  88  88  komut    0/1000  yon   -845  (ROTADAN KOPUK)
   +8914 ms SOL_BIT  D/C/E/F  94   0  84  86  komut 1000/   0  yon   -841  (ROTADAN KOPUK)
   +8927 ms T        D/C/E/F  95  26  83  83  komut 1000/   0  yon   -838  (ROTADAN KOPUK)
   +8937 ms T        D/C/E/F  92  73  71  84  komut 1000/   0  yon   -835  (ROTADAN KOPUK)
   +8947 ms T        D/C/E/F  94  83  21  85  komut 1000/   0  yon   -833  (ROTADAN KOPUK)
   +8959 ms T        D/C/E/F  94  83   0  90  komut 1000/ 343  yon   -831  (ROTADAN KOPUK)
   +8971 ms T        D/C/E/F  97  85   0  88  komut 1000/ 473  yon   -830  (ROTADAN KOPUK)
   +8981 ms T        D/C/E/F  94  86  26  88  komut 1000/ 716  yon   -830  (ROTADAN KOPUK)
   +8994 ms T        D/C/E/F  95  87  32  93  komut 1000/ 847  yon   -831  (ROTADAN KOPUK)
   +9007 ms T        D/C/E/F  96  88  37  97  komut 1000/ 859  yon   -832  (ROTADAN KOPUK)
   +9030 ms T        D/C/E/F  89  88  39  97  komut 1000/ 864  yon   -832  (ROTADAN KOPUK)
   +9040 ms T        D/C/E/F  95  91  10  91  komut 1000/ 703  yon   -834  (ROTADAN KOPUK)
   +9051 ms T        D/C/E/F  96  92   6  85  komut 1000/ 661  yon   -835  (ROTADAN KOPUK)
   +9063 ms T        D/C/E/F  94  90   3  86  komut 1000/ 697  yon   -836  (ROTADAN KOPUK)
   +9074 ms T        D/C/E/F 100  94   1  94  komut 1000/ 669  yon   -837  (ROTADAN KOPUK)
   +9084 ms T        D/C/E/F  96  96   0  88  komut 1000/ 657  yon   -838  (ROTADAN KOPUK)
   +9094 ms T        D/C/E/F  97  95   0  92  komut 1000/ 665  yon   -838  (ROTADAN KOPUK)
   +9105 ms T        D/C/E/F  98  96   0  89  komut 1000/ 669  yon   -839  (ROTADAN KOPUK)
   +9117 ms T        D/C/E/F  96  97   0  90  komut 1000/ 691  yon   -840  (ROTADAN KOPUK)
   +9128 ms T        D/C/E/F  96  95   0  87  komut 1000/ 706  yon   -841  (ROTADAN KOPUK)
   +9140 ms T        D/C/E/F  97  94   3  90  komut 1000/ 727  yon   -842  (ROTADAN KOPUK)
   +9150 ms T        D/C/E/F  98  94  15  89  komut 1000/ 792  yon   -843  (ROTADAN KOPUK)
   +9160 ms T        D/C/E/F  93  91  26  86  komut 1000/ 859  yon   -844  (ROTADAN KOPUK)
   +9172 ms T        D/C/E/F  96  91  42  89  komut 1000/ 933  yon   -845  (ROTADAN KOPUK)
   +9182 ms T        D/C/E/F  94  91  62  86  komut  949/1000  yon   -846  (ROTADAN KOPUK)
   +9193 ms T        D/C/E/F  95  89  87  88  komut  851/1000  yon   -847  (ROTADAN KOPUK)
   +9203 ms T        D/C/E/F  94  87  90  84  komut  885/1000  yon   -847  (ROTADAN KOPUK)
   +9215 ms T        D/C/E/F  96  81  89  71  komut  958/1000  yon   -848  (ROTADAN KOPUK)
   +9219 ms SAG_BAS  D/C/E/F  96  81  89  17  komut 1000/-1000  yon   -848  (ROTADAN KOPUK)
   +9229 ms SAG      D/C/E/F  94  76  49   0  komut 1000/-1000  yon   -848  (ROTADAN KOPUK)
   +9239 ms SAG      D/C/E/F  94  68   0  40  komut 1000/-1000  yon   -848  (ROTADAN KOPUK)
   +9249 ms SAG      D/C/E/F  94  72  14  81  komut 1000/-1000  yon   -848  (ROTADAN KOPUK)
   +9259 ms SAG      D/C/E/F  93  87  70  84  komut 1000/-1000  yon   -849  (ROTADAN KOPUK)
   +9270 ms SAG      D/C/E/F 100  90  96  86  komut 1000/   0  yon   -849  (ROTADAN KOPUK)
   +9280 ms SAG      D/C/E/F  93  90  93  88  komut 1000/   0  yon   -850  (ROTADAN KOPUK)
   +9290 ms SAG      D/C/E/F  88  84  91  84  komut 1000/   0  yon   -851  (ROTADAN KOPUK)
   +9300 ms SAG      D/C/E/F  96  88  92  83  komut 1000/   0  yon   -852  (ROTADAN KOPUK)
   +9310 ms SAG      D/C/E/F  97  89  93  85  komut 1000/   0  yon   -854  (ROTADAN KOPUK)
   +9321 ms SAG      D/C/E/F  95  86  95  91  komut 1000/   0  yon   -856  (ROTADAN KOPUK)
   +9331 ms SAG      D/C/E/F 100  85  90  82  komut 1000/   0  yon   -857  (ROTADAN KOPUK)
   +9341 ms SAG      D/C/E/F  60  84  94  89  komut 1000/   0  yon   -859  (ROTADAN KOPUK)
   +9351 ms SAG      D/C/E/F  65  89  92  92  komut 1000/   0  yon   -861  (ROTADAN KOPUK)
   +9361 ms SAG      D/C/E/F  64  86  88  93  komut 1000/   0  yon   -863  (ROTADAN KOPUK)
   +9371 ms SAG      D/C/E/F  94  86  90  87  komut 1000/   0  yon   -865  (ROTADAN KOPUK)
   +9381 ms SAG      D/C/E/F 100  88  85  85  komut 1000/   0  yon   -868  (ROTADAN KOPUK)
   +9391 ms SAG      D/C/E/F  91  87  86  97  komut 1000/   0  yon   -870  (ROTADAN KOPUK)
   +9402 ms SAG      D/C/E/F 100  87  87  81  komut 1000/   0  yon   -873  (ROTADAN KOPUK)
   +9416 ms SAG      D/C/E/F  96  86  90  90  komut 1000/   0  yon   -876  (ROTADAN KOPUK)
   +9426 ms SAG      D/C/E/F  97  88  85  90  komut 1000/   0  yon   -879  (ROTADAN KOPUK)
   +9437 ms SAG      D/C/E/F  93  87  86  85  komut 1000/   0  yon   -881  (ROTADAN KOPUK)
   +9447 ms SAG      D/C/E/F 100  89  87  97  komut 1000/   0  yon   -884  (ROTADAN KOPUK)
   +9458 ms SAG      D/C/E/F  95  85  85  95  komut 1000/   0  yon   -887  (ROTADAN KOPUK)
   +9468 ms SAG      D/C/E/F  98  86  88  89  komut 1000/   0  yon   -889  (ROTADAN KOPUK)
   +9479 ms SAG      D/C/E/F  98  84  85  89  komut 1000/   0  yon   -892  (ROTADAN KOPUK)
   +9489 ms SAG      D/C/E/F  94  85  86  91  komut 1000/   0  yon   -895  (ROTADAN KOPUK)
   +9499 ms SAG      D/C/E/F  98  85  86  88  komut 1000/   0  yon   -898  (ROTADAN KOPUK)
   +9510 ms SAG      D/C/E/F  93  85  86  91  komut 1000/   0  yon   -901  (ROTADAN KOPUK)
   +9520 ms SAG      D/C/E/F  96  85  83  89  komut 1000/   0  yon   -904  (ROTADAN KOPUK)
   +9531 ms SAG      D/C/E/F  96  87  85  92  komut 1000/   0  yon   -907  (ROTADAN KOPUK)
   +9541 ms SAG      D/C/E/F  96  88  85  89  komut 1000/   0  yon   -910  (ROTADAN KOPUK)
   +9551 ms SAG      D/C/E/F  93  91  89  88  komut 1000/   0  yon   -913  (ROTADAN KOPUK)
   +9561 ms SAG      D/C/E/F  94  91  90  52  komut 1000/   0  yon   -916  (ROTADAN KOPUK)
   +9571 ms SAG      D/C/E/F  93  92  89   7  komut 1000/   0  yon   -919  (ROTADAN KOPUK)
   +9581 ms SAG      D/C/E/F  95  92  91   0  komut 1000/   0  yon   -922  (ROTADAN KOPUK)
   +9592 ms SAG      D/C/E/F  94  93  92  42  komut 1000/   0  yon   -925  (ROTADAN KOPUK)
   +9603 ms SAG      D/C/E/F  94  94  94  90  komut 1000/   0  yon   -929  (ROTADAN KOPUK)
   +9614 ms SAG      D/C/E/F  94  95  93  89  komut 1000/   0  yon   -932  (ROTADAN KOPUK)
   +9624 ms SAG      D/C/E/F  94  95  14  90  komut 1000/   0  yon   -935  (ROTADAN KOPUK)
   +9625 ms SAG      D/C/E/F  94  95  14  90  komut 1000/   0  yon   -935  (ROTADAN KOPUK)
   +9636 ms SAG_BIT  D/C/E/F  93  90   0  90  komut    0/1000  yon   -939  (ROTADAN KOPUK)
   +9646 ms T        D/C/E/F  92  90  40  90  komut    0/1000  yon   -942  (ROTADAN KOPUK)
   +9658 ms T        D/C/E/F  91  90  87  86  komut    0/1000  yon   -946  (ROTADAN KOPUK)
   +9668 ms T        D/C/E/F  92  61  92  86  komut    0/1000  yon   -948  (ROTADAN KOPUK)
   +9678 ms T        D/C/E/F  89  15  95  89  komut    0/1000  yon   -949  (ROTADAN KOPUK)
   +9691 ms T        D/C/E/F  98   1  94  87  komut  404/1000  yon   -950  (ROTADAN KOPUK)
   +9702 ms T        D/C/E/F  97   4  95  91  komut  587/1000  yon   -950  (ROTADAN KOPUK)
   +9713 ms T        D/C/E/F 100  18  95  85  komut  730/1000  yon   -950  (ROTADAN KOPUK)
   +9724 ms T        D/C/E/F  93  16  99  91  komut  713/1000  yon   -949  (ROTADAN KOPUK)
   +9735 ms T        D/C/E/F 100  15  94  84  komut  765/1000  yon   -949  (ROTADAN KOPUK)
   +9745 ms T        D/C/E/F 100   7  97  86  komut  731/1000  yon   -948  (ROTADAN KOPUK)
   +9756 ms T        D/C/E/F  98   1  95  85  komut  739/1000  yon   -946  (ROTADAN KOPUK)
   +9767 ms T        D/C/E/F 100   1  94  92  komut  729/1000  yon   -945  (ROTADAN KOPUK)
   +9777 ms T        D/C/E/F  95   8  95  85  komut  743/1000  yon   -944  (ROTADAN KOPUK)
   +9789 ms T        D/C/E/F  95  20  92  89  komut  825/1000  yon   -943  (ROTADAN KOPUK)
   +9800 ms T        D/C/E/F 100  40  91  88  komut  917/1000  yon   -942  (ROTADAN KOPUK)
   +9810 ms T        D/C/E/F  94  53  90  88  komut  940/1000  yon   -941  (ROTADAN KOPUK)
   +9821 ms T        D/C/E/F  99  62  89  88  komut  968/ 991  yon   -941  (ROTADAN KOPUK)
   +9833 ms T        D/C/E/F  97  69  89  86  komut  983/ 976  yon   -940  (ROTADAN KOPUK)
   +9845 ms T        D/C/E/F 100  75  88  88  komut  998/ 961  yon   -940  (ROTADAN KOPUK)
   +9857 ms T        D/C/E/F  97  76  85  90  komut 1000/ 957  yon   -939  (ROTADAN KOPUK)
   +9869 ms T        D/C/E/F  96  78  84  88  komut 1000/ 950  yon   -939  (ROTADAN KOPUK)
   +9880 ms T        D/C/E/F  95  81  83  90  komut  998/ 961  yon   -938  (ROTADAN KOPUK)
   +9893 ms T        D/C/E/F  98  81  83  89  komut  984/ 975  yon   -938  (ROTADAN KOPUK)
   +9919 ms T        D/C/E/F  94  80  82  89  komut  972/ 987  yon   -938  (ROTADAN KOPUK)
   +9931 ms T        D/C/E/F  77  80  83  89  komut  936/1000  yon   -938  (ROTADAN KOPUK)
   +9942 ms T        D/C/E/F  61  77  82  90  komut  903/1000  yon   -938  (ROTADAN KOPUK)
   +9954 ms T        D/C/E/F  65  77  84  88  komut  902/1000  yon   -939  (ROTADAN KOPUK)
   +9964 ms T        D/C/E/F  70  74  84  89  komut  884/1000  yon   -939  (ROTADAN KOPUK)
   +9975 ms T        D/C/E/F  91  73  84  90  komut  938/1000  yon   -938  (ROTADAN KOPUK)
   +9987 ms T        D/C/E/F  97  76  82  87  komut  966/ 993  yon   -938  (ROTADAN KOPUK)
   +9997 ms T        D/C/E/F  96  76  84  87  komut  969/ 990  yon   -938  (ROTADAN KOPUK)
  +10008 ms T        D/C/E/F  76  74  82  83  komut  958/1000  yon   -938  (ROTADAN KOPUK)
  +10011 ms SOL_BAS  D/C/E/F  16  74  80  83  komut -1000/1000  yon   -938  (ROTADAN KOPUK)
  +10021 ms SOL      D/C/E/F   0  37  77  81  komut -1000/1000  yon   -938  (ROTADAN KOPUK)
  +10032 ms SOL      D/C/E/F  41   1  80  81  komut -1000/1000  yon   -938  (ROTADAN KOPUK)
  +10043 ms SOL      D/C/E/F  88  14  78  84  komut -1000/1000  yon   -937  (ROTADAN KOPUK)
  +10053 ms SOL      D/C/E/F  96  69  85  86  komut    0/1000  yon   -937  (ROTADAN KOPUK)
  +10063 ms SOL      D/C/E/F  95  93  88  89  komut    0/1000  yon   -936  (ROTADAN KOPUK)
  +10074 ms SOL      D/C/E/F 100  97  90  86  komut    0/1000  yon   -935  (ROTADAN KOPUK)
  +10084 ms SOL      D/C/E/F  98  98  90  87  komut    0/1000  yon   -933  (ROTADAN KOPUK)
  +10095 ms SOL      D/C/E/F 100  97  93  84  komut    0/1000  yon   -931  (ROTADAN KOPUK)
  +10106 ms SOL      D/C/E/F 100 100  99  89  komut    0/1000  yon   -929  (ROTADAN KOPUK)
  +10116 ms SOL      D/C/E/F  99  99  98  91  komut    0/1000  yon   -927  (ROTADAN KOPUK)
  +10126 ms SOL      D/C/E/F  98  97  96  85  komut    0/1000  yon   -925  (ROTADAN KOPUK)
  +10137 ms SOL      D/C/E/F 100 100 100  87  komut    0/1000  yon   -923  (ROTADAN KOPUK)
  +10148 ms SOL      D/C/E/F 100  99  98  92  komut    0/1000  yon   -920  (ROTADAN KOPUK)
  +10158 ms SOL      D/C/E/F  97  97  96  87  komut    0/1000  yon   -917  (ROTADAN KOPUK)
  +10168 ms SOL      D/C/E/F 100 100  99  87  komut    0/1000  yon   -915  (ROTADAN KOPUK)
  +10178 ms SOL      D/C/E/F 100  98  99  90  komut    0/1000  yon   -912  (ROTADAN KOPUK)
  +10188 ms SOL      D/C/E/F  97  97  99  88  komut    0/1000  yon   -910  (ROTADAN KOPUK)
  +10199 ms SOL      D/C/E/F 100 100  98  88  komut    0/1000  yon   -907  (ROTADAN KOPUK)
  +10210 ms SOL      D/C/E/F  96  98  99  88  komut    0/1000  yon   -905  (ROTADAN KOPUK)
  +10221 ms SOL      D/C/E/F 100  97  99  88  komut    0/1000  yon   -902  (ROTADAN KOPUK)
  +10231 ms SOL      D/C/E/F  96  93  97  89  komut    0/1000  yon   -899  (ROTADAN KOPUK)
  +10243 ms SOL      D/C/E/F  97  94  97  86  komut    0/1000  yon   -896  (ROTADAN KOPUK)
  +10253 ms SOL      D/C/E/F 100  92  99  89  komut    0/1000  yon   -893  (ROTADAN KOPUK)
  +10263 ms SOL      D/C/E/F  94  91  96  87  komut    0/1000  yon   -890  (ROTADAN KOPUK)
  +10273 ms SOL      D/C/E/F 100  90  96  88  komut    0/1000  yon   -887  (ROTADAN KOPUK)
  +10283 ms SOL      D/C/E/F  95  87  95  88  komut    0/1000  yon   -884  (ROTADAN KOPUK)
  +10293 ms SOL      D/C/E/F  95  86  94  90  komut    0/1000  yon   -882  (ROTADAN KOPUK)
  +10304 ms SOL      D/C/E/F  82  85  94  89  komut    0/1000  yon   -878  (ROTADAN KOPUK)
  +10314 ms SOL      D/C/E/F  36  85  92  88  komut    0/1000  yon   -875  (ROTADAN KOPUK)
  +10324 ms SOL      D/C/E/F   0  85  92  87  komut    0/1000  yon   -872  (ROTADAN KOPUK)
  +10334 ms SOL      D/C/E/F   3  84  89  88  komut    0/1000  yon   -869  (ROTADAN KOPUK)
  +10344 ms SOL      D/C/E/F  52  84  91  89  komut    0/1000  yon   -866  (ROTADAN KOPUK)
  +10354 ms SOL      D/C/E/F  95  84  88  90  komut    0/1000  yon   -863  (ROTADAN KOPUK)
  +10364 ms SOL      D/C/E/F  96  80  87  89  komut    0/1000  yon   -860  (ROTADAN KOPUK)
  +10368 ms SOL      D/C/E/F  96  48  87  89  komut    0/1000  yon   -859  (ROTADAN KOPUK)
  +10378 ms SOL_BIT  D/C/E/F  97   4  86  88  komut 1000/   0  yon   -856  (ROTADAN KOPUK)
  +10388 ms T        D/C/E/F  95   0  84  85  komut 1000/   0  yon   -853  (ROTADAN KOPUK)
  +10398 ms T        D/C/E/F  94  30  83  83  komut 1000/   0  yon   -850  (ROTADAN KOPUK)
  +10408 ms T        D/C/E/F  97  75  84  85  komut 1000/   0  yon   -847  (ROTADAN KOPUK)
  +10418 ms T        D/C/E/F  97  84  81  86  komut 1000/   0  yon   -845  (ROTADAN KOPUK)
  +10431 ms T        D/C/E/F  97  84  59  89  komut 1000/ 672  yon   -844  (ROTADAN KOPUK)
  +10443 ms T        D/C/E/F  96  85  23  87  komut 1000/ 601  yon   -844  (ROTADAN KOPUK)
  +10454 ms T        D/C/E/F  93  87  22  92  komut 1000/ 699  yon   -845  (ROTADAN KOPUK)
  +10465 ms T        D/C/E/F  92  86  27  86  komut 1000/ 820  yon   -845  (ROTADAN KOPUK)
  +10476 ms T        D/C/E/F  96  88  34  96  komut 1000/ 861  yon   -846  (ROTADAN KOPUK)
  +10488 ms T        D/C/E/F  94  87  61  91  komut  963/ 996  yon   -847  (ROTADAN KOPUK)
  +10499 ms T        D/C/E/F  92  88  74  88  komut  873/1000  yon   -848  (ROTADAN KOPUK)
  +10511 ms T        D/C/E/F  97  87  84  87  komut  850/1000  yon   -849  (ROTADAN KOPUK)
  +10523 ms T        D/C/E/F  96  81  83  87  komut  919/1000  yon   -849  (ROTADAN KOPUK)
  +10535 ms T        D/C/E/F  92  62  82  82  komut  854/1000  yon   -849  (ROTADAN KOPUK)
  +10546 ms T        D/C/E/F  98  61  89  91  komut  828/1000  yon   -850  (ROTADAN KOPUK)
  +10556 ms T        D/C/E/F 100  56  90  87  komut  827/1000  yon   -850  (ROTADAN KOPUK)
  +10568 ms T        D/C/E/F  94  51  90  88  komut  816/1000  yon   -849  (ROTADAN KOPUK)
  +10579 ms T        D/C/E/F  97  48  92  89  komut  809/1000  yon   -849  (ROTADAN KOPUK)
  +10590 ms T        D/C/E/F  96  46  93  89  komut  802/1000  yon   -849  (ROTADAN KOPUK)
  +10601 ms T        D/C/E/F  97  47  93  88  komut  837/1000  yon   -849  (ROTADAN KOPUK)
  +10613 ms T        D/C/E/F  94  49  94  88  komut  855/1000  yon   -848  (ROTADAN KOPUK)
  +10623 ms T        D/C/E/F  95  61  94  87  komut  921/1000  yon   -848  (ROTADAN KOPUK)
  +10633 ms T        D/C/E/F  95  68  94  87  komut  958/1000  yon   -847  (ROTADAN KOPUK)
  +10644 ms T        D/C/E/F  96  73  92  88  komut  991/ 968  yon   -847  (ROTADAN KOPUK)
  +10654 ms T        D/C/E/F  93  79  94  89  komut  998/ 961  yon   -846  (ROTADAN KOPUK)
  +10665 ms T        D/C/E/F  94  83  93  88  komut  997/ 962  yon   -846  (ROTADAN KOPUK)
  +10678 ms T        D/C/E/F  92  86  94  89  komut  973/ 986  yon   -845  (ROTADAN KOPUK)
  +10688 ms T        D/C/E/F  92  87  91  88  komut 1000/ 936  yon   -845  (ROTADAN KOPUK)
  +10700 ms T        D/C/E/F  89  88  88  91  komut  998/ 961  yon   -845  (ROTADAN KOPUK)
  +10711 ms T        D/C/E/F  92  88  84  90  komut  988/ 971  yon   -845  (ROTADAN KOPUK)
  +10723 ms T        D/C/E/F  82  88  81  87  komut 1000/ 931  yon   -845  (ROTADAN KOPUK)
  +10735 ms T        D/C/E/F  83  85  80  90  komut  961/ 998  yon   -845  (ROTADAN KOPUK)
  +10746 ms T        D/C/E/F  91  88  76  88  komut 1000/ 915  yon   -845  (ROTADAN KOPUK)
  +10756 ms T        D/C/E/F  94  88  78  89  komut  999/ 960  yon   -845  (ROTADAN KOPUK)
  +10767 ms T        D/C/E/F  95  86  79  84  komut  983/ 976  yon   -845  (ROTADAN KOPUK)
  +10777 ms T        D/C/E/F  95  88  80  85  komut 1000/ 959  yon   -845  (ROTADAN KOPUK)
  +10790 ms T        D/C/E/F  91  82  61  82  komut 1000/ 923  yon   -845  (ROTADAN KOPUK)
  +10810 ms T        D/C/E/F  91  82  61  82  komut 1000/ 924  yon   -845  (ROTADAN KOPUK)
  +10820 ms T        D/C/E/F  93  81  15  69  komut 1000/ 510  yon   -846  (ROTADAN KOPUK)
  +10828 ms SAG_BAS  D/C/E/F  98  85  60  31  komut 1000/-1000  yon   -846  (ROTADAN KOPUK)
  +10839 ms SAG      D/C/E/F  92  81  82   1  komut 1000/-1000  yon   -846  (ROTADAN KOPUK)
  +10849 ms SAG      D/C/E/F  93  81  83   3  komut 1000/-1000  yon   -846  (ROTADAN KOPUK)
  +10859 ms SAG      D/C/E/F  96  84  85  38  komut 1000/-1000  yon   -846  (ROTADAN KOPUK)
  +10869 ms SAG      D/C/E/F  98  85  86  71  komut 1000/-1000  yon   -847  (ROTADAN KOPUK)
  +10879 ms SAG      D/C/E/F 100  84  85  85  komut 1000/   0  yon   -847  (ROTADAN KOPUK)
  +10889 ms SAG      D/C/E/F  97  81  87  89  komut 1000/   0  yon   -848  (ROTADAN KOPUK)
  +10899 ms SAG      D/C/E/F 100  84  86  87  komut 1000/   0  yon   -849  (ROTADAN KOPUK)
  +10909 ms SAG      D/C/E/F 100  84  89  92  komut 1000/   0  yon   -850  (ROTADAN KOPUK)
  +10919 ms SAG      D/C/E/F  95  82  88  89  komut 1000/   0  yon   -852  (ROTADAN KOPUK)
  +10931 ms SAG      D/C/E/F  96  84  89  91  komut 1000/   0  yon   -853  (ROTADAN KOPUK)
  +10941 ms SAG      D/C/E/F  99  86  88  93  komut 1000/   0  yon   -855  (ROTADAN KOPUK)
  +10951 ms SAG      D/C/E/F  94  84  90  91  komut 1000/   0  yon   -857  (ROTADAN KOPUK)
  +10961 ms SAG      D/C/E/F  97  87  89  92  komut 1000/   0  yon   -859  (ROTADAN KOPUK)
  +10971 ms SAG      D/C/E/F  93  87  90  93  komut 1000/   0  yon   -861  (ROTADAN KOPUK)
  +10981 ms SAG      D/C/E/F  98  87  89  92  komut 1000/   0  yon   -864  (ROTADAN KOPUK)
  +10993 ms SAG      D/C/E/F  96  91  90  93  komut 1000/   0  yon   -866  (ROTADAN KOPUK)
  +11003 ms SAG      D/C/E/F  93  90  91  91  komut 1000/   0  yon   -869  (ROTADAN KOPUK)
  +11015 ms SAG      D/C/E/F 100  92  93  92  komut 1000/   0  yon   -872  (ROTADAN KOPUK)
  +11025 ms SAG      D/C/E/F  97  92  94  93  komut 1000/   0  yon   -874  (ROTADAN KOPUK)
  +11035 ms SAG      D/C/E/F  95  94  93  90  komut 1000/   0  yon   -877  (ROTADAN KOPUK)
  +11045 ms SAG      D/C/E/F  96  95  93  93  komut 1000/   0  yon   -880  (ROTADAN KOPUK)
  +11055 ms SAG      D/C/E/F  96  96  94  84  komut 1000/   0  yon   -883  (ROTADAN KOPUK)
  +11065 ms SAG      D/C/E/F  95  98  98  91  komut 1000/   0  yon   -885  (ROTADAN KOPUK)
  +11075 ms SAG      D/C/E/F 100  98  98  90  komut 1000/   0  yon   -888  (ROTADAN KOPUK)
  +11085 ms SAG      D/C/E/F  99  99 100  90  komut 1000/   0  yon   -891  (ROTADAN KOPUK)
  +11097 ms SAG      D/C/E/F 100 100 100  91  komut 1000/   0  yon   -895  (ROTADAN KOPUK)
  +11108 ms SAG      D/C/E/F 100  99  98  87  komut 1000/   0  yon   -898  (ROTADAN KOPUK)
  +11118 ms SAG      D/C/E/F  97  99  99  91  komut 1000/   0  yon   -901  (ROTADAN KOPUK)
  +11128 ms SAG      D/C/E/F  98  99  99  89  komut 1000/   0  yon   -904  (ROTADAN KOPUK)
  +11138 ms SAG      D/C/E/F  99  98  99  89  komut 1000/   0  yon   -907  (ROTADAN KOPUK)
  +11148 ms SAG      D/C/E/F 100  98  99  90  komut 1000/   0  yon   -910  (ROTADAN KOPUK)
  +11158 ms SAG      D/C/E/F 100  99  99  90  komut 1000/   0  yon   -913  (ROTADAN KOPUK)
  +11168 ms SAG      D/C/E/F 100  98  98  90  komut 1000/   0  yon   -916  (ROTADAN KOPUK)
  +11178 ms SAG      D/C/E/F 100  97  98  90  komut 1000/   0  yon   -919  (ROTADAN KOPUK)
  +11188 ms SAG      D/C/E/F 100  99  98  88  komut 1000/   0  yon   -922  (ROTADAN KOPUK)
  +11199 ms SAG      D/C/E/F  99  97  97  88  komut 1000/   0  yon   -926  (ROTADAN KOPUK)
  +11209 ms SAG      D/C/E/F  98  96  99  88  komut 1000/   0  yon   -929  (ROTADAN KOPUK)
  +11219 ms SAG      D/C/E/F  97  93  98  89  komut 1000/   0  yon   -932  (ROTADAN KOPUK)
  +11229 ms SAG      D/C/E/F  98  92  98  87  komut 1000/   0  yon   -935  (ROTADAN KOPUK)
  +11240 ms SAG      D/C/E/F  98  90  98  89  komut 1000/   0  yon   -938  (ROTADAN KOPUK)
  +11252 ms SAG      D/C/E/F  98  90  95  89  komut 1000/   0  yon   -942  (ROTADAN KOPUK)
  +11262 ms SAG_BIT  D/C/E/F  98  88  95  88  komut  520/ 520  yon   -945  (ROTADAN KOPUK)
  +11272 ms T        D/C/E/F  98  86  94  88  komut  520/ 520  yon   -948  (ROTADAN KOPUK)
  +11282 ms T        D/C/E/F  95  85  94  89  komut  520/ 520  yon   -952  (ROTADAN KOPUK)
  +11293 ms T        D/C/E/F  96  84  92  90  komut  520/ 520  yon   -954  (ROTADAN KOPUK)
  +11303 ms T        D/C/E/F  95  83  92  89  komut  520/ 520  yon   -957  (ROTADAN KOPUK)
  +11313 ms T        D/C/E/F  97  84  91  88  komut  520/ 520  yon   -960  (ROTADAN KOPUK)
  +11325 ms T        D/C/E/F  95  83  88  87  komut  520/ 520  yon   -962  (ROTADAN KOPUK)
  +11335 ms T        D/C/E/F  99  83  86  73  komut  520/ 520  yon   -964  (ROTADAN KOPUK)
  +11346 ms T        D/C/E/F  98  85  86  67  komut  520/ 520  yon   -964  (ROTADAN KOPUK)
  +11356 ms T        D/C/E/F  99  85  86  66  komut  520/ 520  yon   -965  (ROTADAN KOPUK)
  +11368 ms T        D/C/E/F  99  86  87  67  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11378 ms T        D/C/E/F  98  86  87  70  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11389 ms T        D/C/E/F  96  84  88  74  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11399 ms T        D/C/E/F  95  85  88  80  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11409 ms T        D/C/E/F  98  84  85  84  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11422 ms T        D/C/E/F  97  85  86  83  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11434 ms T        D/C/E/F  98  88  87  85  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11444 ms T        D/C/E/F  99  90  85  86  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11455 ms T        D/C/E/F  97  89  86  85  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11465 ms T        D/C/E/F 100  91  87  85  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11476 ms T        D/C/E/F 100  93  88  85  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11486 ms T        D/C/E/F  98  94  88  88  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11499 ms T        D/C/E/F  98  93  89  88  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11509 ms T        D/C/E/F  97  94  90  88  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11519 ms T        D/C/E/F  97  96  91  86  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11532 ms T        D/C/E/F  98  96  91  86  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11542 ms T        D/C/E/F  97  97  91  88  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11554 ms T        D/C/E/F  99  98  93  88  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11566 ms T        D/C/E/F  99  98  95  89  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +11576 ms T        D/C/E/F  97  98  94  87  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11586 ms T        D/C/E/F 100  96  95  85  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11599 ms T        D/C/E/F  98  96  97  87  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11611 ms T        D/C/E/F  96  96  97  86  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11623 ms T        D/C/E/F  95  95  96  88  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11634 ms T        D/C/E/F  98  95  97  87  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11644 ms T        D/C/E/F  96  94  96  86  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11656 ms T        D/C/E/F  97  96  96  87  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11669 ms T        D/C/E/F  96  94  96  85  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11679 ms T        D/C/E/F  95  92  98  87  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11690 ms T        D/C/E/F  95  92  98  88  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11701 ms T        D/C/E/F  95  90  96  88  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11713 ms T        D/C/E/F  96  90  96  86  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11723 ms T        D/C/E/F  97  89  96  88  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11733 ms T        D/C/E/F  98  87  95  89  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11745 ms T        D/C/E/F  98  88  93  88  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11758 ms T        D/C/E/F 100  88  91  88  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11776 ms T        D/C/E/F  93  81  87  83  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11787 ms T        D/C/E/F  94  81  85  84  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11799 ms T        D/C/E/F  97  82  83  84  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11809 ms T        D/C/E/F  99  82  83  83  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11822 ms T        D/C/E/F  98  78  80  83  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11833 ms T        D/C/E/F  89  78  73  80  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11843 ms T        D/C/E/F  78  74  71  76  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11853 ms T        D/C/E/F  79  75  73  74  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11865 ms T        D/C/E/F  75  73  75  77  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11875 ms T        D/C/E/F  75  73  74  77  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11885 ms T        D/C/E/F  84  72  73  77  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11895 ms T        D/C/E/F  92  71  74  76  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11905 ms T        D/C/E/F 100  71  73  77  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11918 ms T        D/C/E/F 100  72  75  77  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11928 ms T        D/C/E/F  97  71  72  75  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11938 ms T        D/C/E/F 100  75  71  75  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11950 ms T        D/C/E/F 100  77  74  77  komut  520/ 520  yon   -968  (ROTADAN KOPUK)
  +11960 ms T        D/C/E/F  99  75  75  77  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11970 ms T        D/C/E/F  96  77  74  76  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11980 ms T        D/C/E/F 100  78  75  74  komut  520/ 520  yon   -967  (ROTADAN KOPUK)
  +11993 ms T        D/C/E/F  87  78  80  81  komut  520/ 520  yon   -966  (ROTADAN KOPUK)
  +12005 ms SAG_BAS  D/C/E/F  63  86  88  88  komut -380/ 380  yon   -965  (ROTADAN KOPUK)
  +12015 ms SAG      D/C/E/F  61  93  98 100  komut -380/ 380  yon   -965  (ROTADAN KOPUK)
  +12028 ms SAG      D/C/E/F  74  96 100 100  komut -380/ 380  yon   -964  (ROTADAN KOPUK)
  +12040 ms SAG      D/C/E/F  83  97 100 100  komut -380/ 380  yon   -963  (ROTADAN KOPUK)
  +12050 ms SAG      D/C/E/F 100  94  95  96  komut -380/ 380  yon   -962  (ROTADAN KOPUK)
  +12060 ms SAG      D/C/E/F 100  96  96 100  komut -380/ 380  yon   -960  (ROTADAN KOPUK)
  +12070 ms SAG      D/C/E/F 100 100 100 100  komut -380/ 380  yon   -959  (ROTADAN KOPUK)
  +12081 ms SAG      D/C/E/F  94  97  94  71  komut -380/ 380  yon   -957  (ROTADAN KOPUK)
  +12091 ms SAG      D/C/E/F  44  80  79  64  komut -380/ 380  yon   -956  (ROTADAN KOPUK)
  +12101 ms SAG      D/C/E/F  25  79  74  59  komut -380/ 380  yon   -954  (ROTADAN KOPUK)
  +12111 ms SAG      D/C/E/F   5  77  79  70  komut -380/ 380  yon   -953  (ROTADAN KOPUK)
  +12121 ms SAG      D/C/E/F   0  80  73  64  komut -380/ 380  yon   -952  (ROTADAN KOPUK)
  +12131 ms SAG      D/C/E/F   0  97  71  61  komut -380/ 380  yon   -951  (ROTADAN KOPUK)
  +12142 ms SAG      D/C/E/F   0  88  72  62  komut -380/ 380  yon   -951  (ROTADAN KOPUK)
  +12154 ms SAG      D/C/E/F   0  88  71  61  komut -380/ 380  yon   -951  (ROTADAN KOPUK)
  +12166 ms SAG      D/C/E/F   0  89  71  63  komut -380/ 380  yon   -950  (ROTADAN KOPUK)
  +12176 ms SAG      D/C/E/F   0  86  74  66  komut -380/ 380  yon   -950  (ROTADAN KOPUK)
  +12187 ms SAG      D/C/E/F   0 100  73  61  komut -380/ 380  yon   -949  (ROTADAN KOPUK)
  +12197 ms SAG      D/C/E/F   0 100  71  61  komut -380/ 380  yon   -948  (ROTADAN KOPUK)
  +12207 ms SAG      D/C/E/F   0 100  71  62  komut -380/ 380  yon   -948  (ROTADAN KOPUK)
  +12219 ms SAG      D/C/E/F   0 100  72  65  komut -380/ 380  yon   -947  (ROTADAN KOPUK)
  +12232 ms SAG      D/C/E/F   0 100  71  65  komut -380/ 380  yon   -946  (ROTADAN KOPUK)
  +12244 ms SAG      D/C/E/F   0 100  71  62  komut -380/ 380  yon   -945  (ROTADAN KOPUK)
  +12254 ms SAG      D/C/E/F   0 100  74  63  komut -380/ 380  yon   -944  (ROTADAN KOPUK)
  +12264 ms SAG      D/C/E/F   0 100  72  64  komut -380/ 380  yon   -944  (ROTADAN KOPUK)
  +12275 ms SAG      D/C/E/F   0 100  74  63  komut -380/ 380  yon   -943  (ROTADAN KOPUK)
  +12285 ms SAG      D/C/E/F   0 100  74  64  komut -380/ 380  yon   -942  (ROTADAN KOPUK)
  +12295 ms SAG      D/C/E/F   0 100  73  61  komut -380/ 380  yon   -941  (ROTADAN KOPUK)
  +12305 ms SAG      D/C/E/F   0 100  75  61  komut -380/ 380  yon   -940  (ROTADAN KOPUK)
  +12315 ms SAG      D/C/E/F   0 100  75  61  komut -380/ 380  yon   -939  (ROTADAN KOPUK)
  +12325 ms SAG      D/C/E/F   0 100  76  63  komut -380/ 380  yon   -938  (ROTADAN KOPUK)
  +12335 ms SAG      D/C/E/F   0 100  78  61  komut -380/ 380  yon   -937  (ROTADAN KOPUK)
  +12345 ms SAG      D/C/E/F   0 100  79  64  komut -380/ 380  yon   -936  (ROTADAN KOPUK)
  +12355 ms SAG      D/C/E/F   0 100  82  68  komut -380/ 380  yon   -935  (ROTADAN KOPUK)
  +12365 ms SAG      D/C/E/F   0 100  85  71  komut -380/ 380  yon   -935  (ROTADAN KOPUK)
  +12375 ms SAG      D/C/E/F  18  92  87  81  komut -380/ 380  yon   -935  (ROTADAN KOPUK)
  +12385 ms SAG      D/C/E/F  48  71  89  89  komut -380/ 380  yon   -936  (ROTADAN KOPUK)
  +12395 ms SAG      D/C/E/F  81  83  89  95  komut -380/ 380  yon   -936  (ROTADAN KOPUK)
  +12406 ms SAG      D/C/E/F 100  88  87 100  komut -380/ 380  yon   -937  (ROTADAN KOPUK)
  +12417 ms SAG      D/C/E/F 100  60  94 100  komut -380/ 380  yon   -937  (ROTADAN KOPUK)
  +12427 ms SAG_BIT  D/C/E/F 100  79  93 100  komut  782/ 897  yon   -938  (ROTADAN KOPUK)
  +12439 ms T        D/C/E/F 100  70  83 100  komut  906/ 873  yon   -937  (ROTADAN KOPUK)
  +12450 ms T        D/C/E/F 100  66  81 100  komut  899/ 980  yon   -937  (ROTADAN KOPUK)
  +12460 ms T        D/C/E/F 100  73  81 100  komut  976/ 983  yon   -937  (ROTADAN KOPUK)
  +12470 ms T        D/C/E/F 100  73  82 100  komut  954/1000  yon   -937  (ROTADAN KOPUK)
  +12482 ms T        D/C/E/F 100  76  81 100  komut  969/ 990  yon   -937  (ROTADAN KOPUK)
  +12493 ms T        D/C/E/F 100  82  81 100  komut  975/ 984  yon   -937  (ROTADAN KOPUK)
  +12504 ms T        D/C/E/F 100  78  79 100  komut  938/1000  yon   -937  (ROTADAN KOPUK)
  +12515 ms T        D/C/E/F 100  73  74 100  komut  892/1000  yon   -937  (ROTADAN KOPUK)
  +12526 ms T        D/C/E/F 100  68  72 100  komut  863/1000  yon   -938  (ROTADAN KOPUK)
  +12538 ms T        D/C/E/F 100  62  68  94  komut  806/1000  yon   -939  (ROTADAN KOPUK)
  +12548 ms T        D/C/E/F 100  59  63  80  komut  840/1000  yon   -940  (ROTADAN KOPUK)
  +12558 ms T        D/C/E/F 100  55  57  67  komut  860/1000  yon   -941  (ROTADAN KOPUK)
  +12569 ms T        D/C/E/F 100  52  53  57  komut  895/1000  yon   -942  (ROTADAN KOPUK)
  +12580 ms T        D/C/E/F 100  49  47  40  komut  923/1000  yon   -944  (ROTADAN KOPUK)
  +12590 ms SAG_BAS  D/C/E/F  54  44  41  32  komut 1000/-1000  yon   -945  (ROTADAN KOPUK)
  +12594 ms SAG_BIT  D/C/E/F  47  40  35  32  komut  960/ 960  yon   -946  (ROTADAN KOPUK)
  +12607 ms T        D/C/E/F  41  35  30  25  komut  898/1000  yon   -947  (ROTADAN KOPUK)
  +12618 ms T        D/C/E/F  38  31  25  20  komut  965/ 994  yon   -948  (ROTADAN KOPUK)
  +12629 ms T        D/C/E/F  34  27  21  12  komut 1000/ 959  yon   -949  (ROTADAN KOPUK)
  +12641 ms K        D/C/E/F  30  17  14   8  komut  960/ 960  yon   -949  (ROTADAN KOPUK)
  +12652 ms K        D/C/E/F  25  12  11   5  komut  960/ 960  yon   -950  (ROTADAN KOPUK)
  +12662 ms K        D/C/E/F  20   7   7   2  komut  960/ 960  yon   -950  (ROTADAN KOPUK)
  +12672 ms K        D/C/E/F  15   2   4   0  komut  960/ 960  yon   -950  (ROTADAN KOPUK)
  +12692 ms K        D/C/E/F   9   2   4   0  komut  960/ 960  yon   -950  (ROTADAN KOPUK)
  +12702 ms T        D/C/E/F   0   0   0   0  komut  938/1000  yon   -951  (ROTADAN KOPUK)
  +12713 ms T        D/C/E/F   0   0   0   0  komut  903/1000  yon   -952  (ROTADAN KOPUK)
  +12724 ms T        D/C/E/F   0   0   0   0  komut  883/1000  yon   -953  (ROTADAN KOPUK)
  +12735 ms T        D/C/E/F   0   0   0   0  komut  868/1000  yon   -954  (ROTADAN KOPUK)
  +12745 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   -956  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X, 10.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 17 X, 12.8 sn: K algisi yok, donus [('SAG', -45)], yon degisimi -42 -> ZIKZAKLA gecti (1 donus)
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
 1 R90S  ->  2 L90S  |  316 |  763 |  1.6 /  0.5 |  0.0 | 0 |  89% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.28 | SAG |  -60 |  258 | 1 R90S (-29) | kose | 94/89/79/21
  1.41 | SAG |  -92 |  425 | 2 L90S (-91) | TERS | 91/81/32/14
  2.73 | SAG |  -96 |  442 | 34 R90S (+243) | kose | 93/85/87/27
  3.46 | SAG |  -83 |  376 | 4 R60S (-95) | kose | 93/81/75/8
  4.12 | SAG |  -94 |  428 | 5 R90C (-36) | kose | 94/90/42/6
  5.23 | SOL |  +84 |  382 | 6 GAP (+340) | duzeltme | 32/82/85/86
  6.03 | SAG |  -87 |  396 | 10 R90C (-31) | kose | 94/93/71/26
  7.08 | SAG |  -65 |  287 | 11 R90C (-22) | kose | 93/95/81/21
  7.65 | SAG |  -88 |  402 | 11 R90C (+222) | kose | 96/83/91/8
  8.35 | SOL |  +61 |  271 | 12 R90S (+229) | TERS | 8/70/87/86
  8.97 | SOL |   +0 |    4 | 11 R90C (+257) | ters_kipirti | 9/74/91/41
  9.51 | SAG |  -68 |  293 | 12 R90S (-29) | kose | 94/94/96/5
 10.21 | SAG |  -76 |  327 | 14 R90S (-28) | kose | 95/84/69/9
 10.89 | SAG |  -73 |  332 | 15 R90S (-45) | kose | 95/94/61/30
 12.04 | SAG |  -99 |  448 | 16 R90S (-50) | kose | 99/85/81/9
 12.86 | SAG |  -45 |  239 | 17 X (-63) | kavsakta | 94/95/87/30
 13.56 | SOL | +110 |  486 | - | kopukken | 0/80/80/87
 14.35 | SAG |  -91 |  417 | - | kopukken | 96/81/89/17
 15.14 | SOL |  +82 |  367 | - | kopukken | 16/74/80/83
 15.96 | SAG | -100 |  434 | - | kopukken | 98/85/60/31
 17.13 | SAG |  +28 |  422 | - | kopukken | 63/86/88/88
 17.72 | SAG |   -1 |    4 | - | kopukken | 54/44/41/32

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 22 tetik, 3 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.28 | Sağ | 21 | 79 | Yay | üst kenar sonu köşesi |
| 2 | 1.41 | Sağ | 14 | 32 | Keskin | iç basamak |
| 3 | 2.73 | Sağ | 27 | 87 | Yay | sol üst köşe (bitişten önce) |
| 4 | 3.46 | Sağ | 8 | 75 | Yay | çapraz sonu |
| 5 | 4.12 | Sağ | 6 | 42 | Keskin | sağ üst yuvarlak köşe |
| 6 | 5.23 | Sol | 32 | 82 | Yay | kesikli bölüm |
| 7 | 6.03 | Sağ | 26 | 71 | Yay | S viraj sonu |
| 8 | 7.08 | Sağ | 21 | 81 | Yay | sağ alt yuvarlak köşe |
| 9 | 7.65 | Sağ | 8 | 91 | Yay | sağ alt yuvarlak köşe |
| 10 | 8.35 | Sol | 8 | 70 | Yay | sağ kare girişi |
| 11 | 8.97 | Sol | 9 | 74 | Yay | sağ alt yuvarlak köşe |
| 12 | 9.51 | Sağ | 5 | 96 | Yay | sağ kare girişi |
| 13 | 10.21 | Sağ | 9 | 69 | Yay | sağ kare 1. köşe |
| 14 | 10.89 | Sağ | 30 | 61 | Yay | sağ kare 2. köşe |
| 15 | 12.04 | Sağ | 9 | 81 | Yay | sağ kare 3. köşe |
| 16 | 12.86 | Sağ | 30 | 87 | Yay | sağ kare kavşağı (2. geçiş) |
| 17 | 13.56 | Sol | 0 | 80 | Yay | Konum belirsiz |
| 18 | 14.35 | Sağ | 17 | 89 | Yay | Konum belirsiz |
| 19 | 15.14 | Sol | 16 | 74 | Yay | Konum belirsiz |
| 20 | 15.96 | Sağ | 31 | 60 | Yay | Konum belirsiz |
| 21 | 17.13 | Sağ | 88 | 88 | Yay | Konum belirsiz |
| 22 | 17.72 | Sağ | 32 | 41 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.05 | 0.15 | Sağ | 39 | üstü veya eşit | sol üst köşe (bitişten önce) ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 0.06 | 0.14 | Sol | 47 | üstü veya eşit | sol üst köşe (bitişten önce) ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 0.20 | 0.24 | Sağ | 52 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.27 | 0.28 | Sağ | 21 | altı | üst kenar sonu köşesi | 0.28 sn dönüş başladı (okuma 21), 60° / 258 ms, keskin köşe |
| 0.31 | 0.32 | Sağ | 29 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 0.45 | 0.46 | Sağ | 37 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 0.50 | 0.50 | Sağ | 35 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 1.41 | 1.41 | Sağ | 14 | altı | iç basamak | 1.41 sn dönüş başladı (okuma 14), 92° / 425 ms, keskin köşe |
| 1.43 | 1.43 | Sağ | 43 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 1.76 | 1.77 | Sağ | 24 | altı | Konum belirsiz | Yeni dönüş yok |
| 1.79 | 1.80 | Sağ | 16 | altı | Konum belirsiz | Yeni dönüş yok |
| 2.20 | 2.23 | Sağ | 54 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 2.26 | 2.26 | Sağ | 25 | altı | üst kenar sonu köşesi | Kavşak |
| 2.26 | 2.26 | Sol | 20 | altı | üst kenar sonu köşesi | Kavşak |
| 2.29 | 2.29 | Sağ | 39 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 2.29 | 2.29 | Sol | 48 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 2.73 | 2.73 | Sağ | 27 | altı | sol üst köşe (bitişten önce) | 2.73 sn dönüş başladı (okuma 27), 96° / 442 ms, keskin köşe |
| 2.75 | 2.75 | Sağ | 33 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 3.09 | 3.09 | Sağ | 53 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.12 | 3.12 | Sağ | 42 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.45 | 3.46 | Sağ | 8 | altı | çapraz sonu | 3.46 sn dönüş başladı (okuma 8), 83° / 376 ms, keskin köşe |
| 3.50 | 3.50 | Sağ | 41 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 3.76 | 3.77 | Sağ | 31 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 3.79 | 3.80 | Sağ | 8 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 4.12 | 4.12 | Sağ | 51 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.14 | 4.15 | Sağ | 11 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 4.47 | 4.47 | Sağ | 36 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 4.49 | 4.50 | Sağ | 12 | altı | kesikli bölüm | Yeni dönüş yok |
| 4.74 | 4.78 | Sol | 63 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 4.83 | 4.83 | Sağ | 55 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 4.83 | 4.83 | Sol | 45 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 4.85 | 4.86 | Sol | 10 | altı | sağ üst yuvarlak köşe sonrası | Kavşak |
| 4.86 | 4.86 | Sağ | 56 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 5.23 | 5.23 | Sol | 32 | altı | kesikli bölüm | 5.23 sn dönüş başladı (okuma 32), 84° / 382 ms |
| 5.25 | 5.25 | Sol | 26 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 5.53 | 5.54 | Sol | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 5.57 | 5.57 | Sol | 26 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.03 | 6.03 | Sağ | 26 | altı | S viraj sonu | 6.03 sn dönüş başladı (okuma 26), 87° / 396 ms |
| 6.05 | 6.07 | Sağ | 16 | altı | S viraj sonu | Yeni dönüş yok |
| 6.36 | 6.36 | Sağ | 34 | altı | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 6.39 | 6.39 | Sağ | 47 | üstü veya eşit | S viraj 2 ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.07 | 7.08 | Sağ | 21 | altı | sağ alt yuvarlak köşe | 7.08 sn dönüş başladı (okuma 21), 65° / 287 ms |
| 7.11 | 7.12 | Sağ | 25 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 7.26 | 7.29 | Sağ | 13 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 7.33 | 7.34 | Sağ | 31 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 7.64 | 7.65 | Sağ | 8 | altı | sağ alt yuvarlak köşe | 7.65 sn dönüş başladı (okuma 8), 88° / 402 ms |
| 7.68 | 7.69 | Sağ | 17 | altı | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 7.98 | 7.98 | Sağ | 37 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.01 | 8.01 | Sağ | 31 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 8.29 | 8.31 | Sol | 58 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 8.34 | 8.35 | Sol | 8 | altı | sağ kare girişi | 8.35 sn dönüş başladı (okuma 8), 61° / 271 ms, keskin köşe |
| 8.37 | 8.38 | Sol | 18 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 8.54 | 8.55 | Sol | 9 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.58 | 8.59 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.97 | 8.98 | Sol | 9 | altı | sağ alt yuvarlak köşe | 8.97 sn dönüş başladı (okuma 9), 0° / 4 ms |
| 8.97 | 9.00 | Sağ | 22 | altı | sağ alt yuvarlak köşe sonrası | Kavşak |
| 9.00 | 9.00 | Sol | 51 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.45 | 9.46 | Sağ | 61 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 9.51 | 9.51 | Sağ | 43 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 9.53 | 9.54 | Sağ | 39 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 9.57 | 9.57 | Sol | 74 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.73 | 9.74 | Sağ | 12 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.76 | 9.77 | Sağ | 8 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.12 | 10.14 | Sağ | 72 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 10.20 | 10.21 | Sağ | 9 | altı | sağ kare 1. köşe | 10.21 sn dönüş başladı (okuma 9), 76° / 327 ms, keskin köşe |
| 10.23 | 10.23 | Sağ | 30 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 10.45 | 10.45 | Sağ | 64 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 10.48 | 10.48 | Sağ | 61 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 10.88 | 10.89 | Sağ | 30 | altı | sağ kare 2. köşe | 10.89 sn dönüş başladı (okuma 30), 73° / 332 ms, keskin köşe |
| 10.92 | 10.92 | Sağ | 48 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 11.14 | 11.15 | Sağ | 32 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 11.18 | 11.19 | Sağ | 28 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 11.60 | 11.60 | Sağ | 52 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 11.60 | 11.60 | Sol | 42 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 11.61 | 11.61 | Sol | 28 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Kavşak |
| 11.62 | 11.62 | Sağ | 59 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 12.04 | 12.04 | Sağ | 9 | altı | sağ kare 3. köşe | 12.04 sn dönüş başladı (okuma 9), 99° / 448 ms, keskin köşe |
| 12.06 | 12.06 | Sağ | 48 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 12.42 | 12.42 | Sağ | 31 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.46 | 12.46 | Sağ | 57 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.63 | 12.65 | Sağ | 71 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 12.78 | 12.81 | Sağ | 66 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.86 | 12.86 | Sağ | 30 | altı | sağ kare kavşağı (2. geçiş) | 12.86 sn dönüş başladı (okuma 30), 45° / 239 ms |
| 12.90 | 13.00 | Sağ | 14 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.94 | 12.94 | Sol | 71 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.97 | 13.01 | Sol | 68 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 13.04 | 13.05 | Sağ | 28 | altı | sağ kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 13.21 | 13.24 | Sağ | 62 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.47 | 13.49 | Sol | 64 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.55 | 13.55 | Sol | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.57 | 13.57 | Sol | 16 | altı | Konum belirsiz | Yeni dönüş yok |
| 13.97 | 13.97 | Sol | 57 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.34 | 14.35 | Sağ | 17 | altı | Konum belirsiz | 14.35 sn dönüş başladı (okuma 17), 91° / 417 ms |
| 14.37 | 14.37 | Sağ | 40 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.47 | 14.49 | Sol | 60 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.69 | 14.69 | Sağ | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.72 | 14.72 | Sağ | 42 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.07 | 15.09 | Sol | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.14 | 15.14 | Sol | 16 | altı | Konum belirsiz | 15.14 sn dönüş başladı (okuma 16), 82° / 367 ms |
| 15.16 | 15.16 | Sol | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.44 | 15.44 | Sol | 36 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.47 | 15.47 | Sol | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.95 | 15.96 | Sağ | 31 | altı | Konum belirsiz | 15.96 sn dönüş başladı (okuma 31), 100° / 434 ms |
| 15.99 | 16.00 | Sağ | 38 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 16.46 | 16.52 | Sağ | 66 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 16.98 | 16.98 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.11 | 17.11 | Sağ | 74 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.13 | 17.16 | Sol | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.21 | 17.49 | Sağ | 59 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.22 | 17.23 | Sol | 25 | altı | Konum belirsiz | Yeni dönüş yok |
| 17.50 | 17.51 | Sol | 18 | altı | Konum belirsiz | Yeni dönüş yok |
| 17.69 | 17.77 | Sağ | 8 | altı | Konum belirsiz | 17.72 sn dönüş başladı (okuma 32), 1° / 4 ms |
| 17.72 | 17.82 | Sol | 9 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
1 R90S 0.3, 2 L90S 1.6, 3 L60S 3.1, 4 R60S 3.7, 5 R90C 4.2, 6 GAP 4.7, 7 R90C 5.5, 8 L90C 5.6, 9 L90C 5.6, 10 R90C 6.1, 11 R90C 7.1, 12 R90S 7.8, 13 X 10.2, 14 R90S 10.3, 15 R90S 11.0, 16 R90S 12.1, 17 X 13.0

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu3/2026-11-27-kuzeyking-r3-cw-kosu3_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu3/2026-11-27-kuzeyking-r3-cw-kosu3_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu3/2026-11-27-kuzeyking-r3-cw-kosu3_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu3/2026-11-27-kuzeyking-r3-cw-kosu3_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu3/2026-11-27-kuzeyking-r3-cw-kosu3_olay1.png
- docs/analiz/kuzeyking_r3_cw_kosu3/2026-11-27-kuzeyking-r3-cw-kosu3_olay2.png
