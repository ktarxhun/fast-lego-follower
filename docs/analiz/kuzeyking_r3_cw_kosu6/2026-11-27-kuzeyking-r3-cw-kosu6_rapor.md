# Kosu analizi: 2026-11-27-kuzeyking-r3-cw-kosu6

Kaynak: YOGUN bellek kaydi (2007 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 21.6 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 26.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 6120 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 28 (kose 10, duzlukte duzeltme 0, kavsakta 2, ters taraf kipirtisi 1, TERS 9), donuslerde toplam 9.0 sn. Ani teker komut degisimi 105 (4.9/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (1.06 - 21.61 sn)
Yer: rota 592 mm: onceki eleman 20 R90C (32 mm geride), sonraki 21 R90C (32 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan -97 derece farkli
- geri girdigi yer: rota 1384 mm, eleman 22 L90C'den 232 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 24 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SAG dondu (-94 derece, 423 ms); burada beklenen eleman 22 L90C (+88 derece)
- donusu tetikleyen okuma D/C/E/F = 91/82/31/0
- olaydan once cizgi: -55 ms robotun SAGINDA 14 mm, -43 ms robotun SAGINDA 15 mm, -33 ms robotun SAGINDA 12 mm, -22 ms robotun SAGINDA 9 mm, -10 ms robotun SAGINDA 4 mm
```
    -109 ms T        D/C/E/F  95  89   3  86  komut 1000/ 697  yon    -87 rota    -88 hata   +1  rota   560 mm
     -98 ms T        D/C/E/F  95  88   1  86  komut 1000/ 702  yon    -88 rota    -88 hata   +0  rota   560 mm
     -88 ms T        D/C/E/F  95  86   0  87  komut 1000/ 704  yon    -89 rota    -89 hata   +0  rota   566 mm
     -76 ms T        D/C/E/F  94  87   2  86  komut 1000/ 702  yon    -90 rota    -90 hata   -0  rota   568 mm
     -66 ms T        D/C/E/F  92  86  11  87  komut 1000/ 768  yon    -90 rota    -90 hata   -0  rota   575 mm
     -55 ms T        D/C/E/F  92  83  23  87  komut 1000/ 850  yon    -91 rota    -90 hata   -1  rota   582 mm
     -43 ms T        D/C/E/F  91  83  35  86  komut 1000/ 906  yon    -92 rota    -91 hata   -1  rota   589 mm
     -33 ms T        D/C/E/F  88  79  51  85  komut  933/1000  yon    -93 rota    -91 hata   -2  rota   592 mm
     -22 ms T        D/C/E/F  89  79  66  87  komut  887/1000  yon    -94 rota    -91 hata   -3  rota   592 mm
     -10 ms T        D/C/E/F  90  78  83  86  komut  854/1000  yon    -94 rota    -91 hata   -4  rota   592 mm
      +0 ms T        D/C/E/F  90  77  83  87  komut  864/1000  yon    -95 rota    -91 hata   -4  rota   592 mm
     +13 ms T        D/C/E/F  92  68  82  85  komut  867/1000  yon    -96 rota    -91 hata   -5  rota   592 mm
     +23 ms T        D/C/E/F  93  45  82  84  komut  795/1000  yon    -96 rota    -91 hata   -5  rota   592 mm
     +33 ms T        D/C/E/F  95  35  82  85  komut  750/1000  yon    -96 rota    -91 hata   -5  rota   592 mm
     +43 ms T        D/C/E/F  94  30  81  85  komut  750/1000  yon    -96 rota    -91 hata   -5  rota   592 mm
     +53 ms T        D/C/E/F  95  29  82  83  komut  755/1000  yon    -96 rota    -91 hata   -5  rota   592 mm
     +63 ms T        D/C/E/F  95  27  83  84  komut  765/1000  yon    -95 rota    -91 hata   -5  rota   592 mm
     +74 ms T        D/C/E/F  95  25  81  84  komut  775/1000  yon    -95 rota    -91 hata   -5  rota   592 mm
     +85 ms T        D/C/E/F  94  24  83  83  komut  755/1000  yon    -95 rota    -91 hata   -4  rota   592 mm
     +95 ms T        D/C/E/F  96  23  83  84  komut  766/1000  yon    -95 rota    -91 hata   -4  rota   592 mm
    +106 ms T        D/C/E/F  97  24  83  85  komut  782/1000  yon    -94 rota    -91 hata   -4  rota   592 mm
    +117 ms T        D/C/E/F  96  26  84  85  komut  804/1000  yon    -94 rota    -91 hata   -3  rota   592 mm
    +127 ms T        D/C/E/F  96  29  84  83  komut  829/1000  yon    -93 rota    -91 hata   -3  rota   592 mm
    +137 ms T        D/C/E/F  97  36  82  84  komut  882/1000  yon    -93 rota    -91 hata   -2  rota   594 mm
    +147 ms T        D/C/E/F  97  45  82  83  komut  938/1000  yon    -92 rota    -91 hata   -1  rota   600 mm
    +159 ms T        D/C/E/F  98  55  82  84  komut  976/ 983  yon    -91 rota    -91 hata   -1  rota   600 mm
    +170 ms T        D/C/E/F  96  73  83  82  komut 1000/ 913  yon    -90 rota    -91 hata   +0  rota   600 mm
    +181 ms T        D/C/E/F  98  81  82  82  komut 1000/ 886  yon    -90 rota    -91 hata   +1  rota   600 mm
    +191 ms T        D/C/E/F  98  85  83  82  komut 1000/ 906  yon    -89 rota    -91 hata   +1  rota   600 mm
    +202 ms T        D/C/E/F  97  88  84  84  komut  996/ 963  yon    -89 rota    -91 hata   +2  rota   600 mm
    +214 ms T        D/C/E/F  95  88  82  85  komut 1000/ 957  yon    -89 rota    -91 hata   +2  rota   600 mm
    +226 ms T        D/C/E/F  95  90  83  85  komut 1000/ 945  yon    -89 rota    -91 hata   +2  rota   600 mm
    +237 ms T        D/C/E/F  93  88  86  85  komut  952/1000  yon    -89 rota    -91 hata   +1  rota   600 mm
    +247 ms T        D/C/E/F  93  89  86  82  komut  959/1000  yon    -89 rota    -91 hata   +1  rota   600 mm
    +258 ms T        D/C/E/F  93  87  88  84  komut  956/1000  yon    -89 rota    -91 hata   +1  rota   600 mm
    +270 ms T        D/C/E/F  94  82  88  82  komut  937/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +280 ms T        D/C/E/F  92  80  87  82  komut  928/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +290 ms T        D/C/E/F  94  77  87  83  komut  929/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +302 ms T        D/C/E/F  93  75  86  80  komut  956/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +313 ms T        D/C/E/F  91  73  83  83  komut  930/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +324 ms T        D/C/E/F  94  72  83  84  komut  928/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +334 ms T        D/C/E/F  92  72  83  82  komut  932/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +345 ms T        D/C/E/F  93  71  87  81  komut  928/1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +356 ms T        D/C/E/F  93  71  38  34  komut 1000/ 705  yon    -90 rota    -91 hata   +1  rota   600 mm
    +361 ms SAG_BAS  D/C/E/F  91  71  38   0  komut 1000/-1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +371 ms SAG      D/C/E/F  91  72   0  17  komut 1000/-1000  yon    -90 rota    -91 hata   +1  rota   600 mm
    +381 ms SAG      D/C/E/F  88  81  15  70  komut 1000/-1000  yon    -90 rota    -91 hata   +1  rota   605 mm
    +391 ms SAG      D/C/E/F  89  83  72  82  komut 1000/-1000  yon    -90 rota    -91 hata   +1  rota   612 mm
    +401 ms SAG      D/C/E/F  89  85  88  80  komut 1000/-1000  yon    -90 rota    -91 hata   +1  rota   618 mm
    +412 ms SAG      D/C/E/F  92  84  86  79  komut 1000/   0  yon    -91 rota    -92 hata   +1  rota   622 mm
    +422 ms SAG      D/C/E/F  94  86  90  85  komut 1000/   0  yon    -91 rota    -93 hata   +1  rota   627 mm
    +432 ms SAG      D/C/E/F  91  84  88  84  komut 1000/   0  yon    -92 rota    -94 hata   +1  rota   630 mm
    +442 ms SAG      D/C/E/F  97  86  90  90  komut 1000/   0  yon    -93 rota    -95 hata   +1  rota   634 mm
    +452 ms SAG      D/C/E/F  93  86  90  91  komut 1000/   0  yon    -95 rota    -96 hata   +1  rota   639 mm
    +463 ms SAG      D/C/E/F  95  84  89  86  komut 1000/   0  yon    -97 rota    -97 hata   +1  rota   643 mm
    +473 ms SAG      D/C/E/F  96  83  87  89  komut 1000/   0  yon    -99 rota    -99 hata   +0  rota   645 mm
    +483 ms SAG      D/C/E/F  92  84  85  85  komut 1000/   0  yon   -101 rota   -100 hata   -0  rota   651 mm
    +493 ms SAG      D/C/E/F  98  86  88  92  komut 1000/   0  yon   -103 rota   -102 hata   -1  rota   655 mm
    +503 ms SAG      D/C/E/F  93  85  82  87  komut 1000/   0  yon   -105 rota   -104 hata   -1  rota   658 mm
    +513 ms SAG      D/C/E/F  90  83  84  85  komut 1000/   0  yon   -108 rota   -106 hata   -1  rota   663 mm
    +524 ms SAG      D/C/E/F 100  85  85  92  komut 1000/   0  yon   -110 rota   -109 hata   -2  rota   667 mm
    +534 ms SAG      D/C/E/F  94  82  82  88  komut 1000/   0  yon   -113 rota   -111 hata   -2  rota   670 mm
    +545 ms SAG      D/C/E/F  90  83  84  92  komut 1000/   0  yon   -115 rota   -115 hata   -1  rota   678 mm
    +556 ms SAG      D/C/E/F  96  83  83  84  komut 1000/   0  yon   -118 rota   -120 hata   +2  rota   688 mm
    +566 ms SAG      D/C/E/F  88  80  85  97  komut 1000/   0  yon   -121 rota   -123 hata   +2  rota   690 mm
    +577 ms SAG      D/C/E/F  94  82  81  84  komut 1000/   0  yon   -123 rota   -126 hata   +2  rota   698 mm
    +587 ms SAG      D/C/E/F  94  81  83  88  komut 1000/   0  yon   -126 rota   -128 hata   +2  rota   700 mm
    +597 ms SAG      D/C/E/F  86  82  83  94  komut 1000/   0  yon   -128 rota   -130 hata   +2  rota   705 mm
    +607 ms SAG      D/C/E/F  89  82  82  85  komut 1000/   0  yon   -131 rota   -132 hata   +1  rota   708 mm
    +618 ms SAG      D/C/E/F  92  80  84  94  komut 1000/   0  yon   -134 rota   -134 hata   +0  rota   711 mm
    +628 ms SAG      D/C/E/F  92  83  83  87  komut 1000/   0  yon   -137 rota   -137 hata   -0  rota   715 mm
    +638 ms SAG      D/C/E/F  87  85  86  90  komut 1000/   0  yon   -140 rota   -139 hata   -1  rota   719 mm
    +648 ms SAG      D/C/E/F  93  86  86  89  komut 1000/   0  yon   -142 rota   -141 hata   -1  rota   723 mm
    +659 ms SAG      D/C/E/F  89  87  87  89  komut 1000/   0  yon   -146 rota   -144 hata   -2  rota   726 mm
    +681 ms SAG      D/C/E/F  93  86  88  91  komut 1000/   0  yon   -148 rota   -147 hata   -1  rota   734 mm
    +693 ms SAG      D/C/E/F  92  90  91  71  komut 1000/   0  yon   -156 rota   -156 hata   +0  rota   749 mm
    +703 ms SAG      D/C/E/F  90  91  90  24  komut 1000/   0  yon   -159 rota   -158 hata   -0  rota   753 mm
    +714 ms SAG      D/C/E/F  90  91  92   0  komut 1000/   0  yon   -162 rota   -161 hata   -1  rota   757 mm
    +724 ms SAG      D/C/E/F  92  92  93  15  komut 1000/   0  yon   -165 rota   -164 hata   -1  rota   764 mm
    +734 ms SAG      D/C/E/F  91  92  93  66  komut 1000/   0  yon   -168 rota   -167 hata   -1  rota   772 mm
    +744 ms SAG      D/C/E/F  90  93  95  88  komut 1000/   0  yon   -171 rota   -171 hata   -1  rota   777 mm
    +754 ms SAG      D/C/E/F  93  92  87  87  komut 1000/   0  yon   -174 rota   -172 hata   -2  rota   781 mm
    +760 ms SAG      D/C/E/F  93  94  36  90  komut 1000/   0  yon   -176 rota   -173 hata   -3  rota   783 mm
    +772 ms SAG_BIT  D/C/E/F  88  94   0  88  komut    0/1000  yon   -180 rota   -175 hata   -5  rota   788 mm
    +783 ms T        D/C/E/F  90  92  15  87  komut    0/1000  yon   -183 rota   -176 hata   -8  rota   792 mm
    +793 ms T        D/C/E/F  89  88  68  85  komut    0/1000  yon   -186 rota   -177 hata   -9  rota   796 mm
    +803 ms T        D/C/E/F  90  69  89  87  komut    0/1000  yon   -188 rota   -178 hata  -10  rota   800 mm
    +813 ms T        D/C/E/F  91  21  93  86  komut    0/1000  yon   -190 rota   -179 hata  -11  rota   803 mm
    +825 ms T        D/C/E/F  97   0  93  86  komut  321/1000  yon   -191 rota   -179 hata  -12  rota   807 mm
    +836 ms T        D/C/E/F  92  11  93  86  komut  580/1000  yon   -191 rota   -180 hata  -12  rota   811 mm
    +849 ms T        D/C/E/F  98  14  94  86  komut  743/1000  yon   -191 rota   -180 hata  -11  rota   817 mm
    +861 ms T        D/C/E/F  94  13  95  89  komut  733/1000  yon   -190 rota   -180 hata  -10  rota   820 mm
    +871 ms T        D/C/E/F 100  11  93  90  komut  764/1000  yon   -189 rota   -181 hata   -8  rota   828 mm
    +882 ms T        D/C/E/F  93   4  95  84  komut  736/1000  yon   -188 rota   -181 hata   -7  rota   832 mm
    +893 ms T        D/C/E/F 100   1  93  87  komut  743/1000  yon   -186 rota   -180 hata   -6  rota   837 mm
    +903 ms T        D/C/E/F  96   0  90  83  komut  724/1000  yon   -185 rota   -181 hata   -5  rota   843 mm
    +914 ms T        D/C/E/F  92   0  89  82  komut  704/1000  yon   -184 rota   -181 hata   -4  rota   849 mm
    +925 ms T        D/C/E/F  94   3  89  85  komut  724/1000  yon   -184 rota   -181 hata   -3  rota   855 mm
    +936 ms T        D/C/E/F  97   8  91  86  komut  737/1000  yon   -183 rota   -181 hata   -2  rota   864 mm
    +947 ms T        D/C/E/F  94  13  89  86  komut  770/1000  yon   -182 rota   -181 hata   -1  rota   870 mm
    +958 ms T        D/C/E/F  98  20  87  85  komut  810/1000  yon   -181 rota   -180 hata   -1  rota   876 mm
    +969 ms T        D/C/E/F  95  25  87  84  komut  825/1000  yon   -180 rota   -181 hata   +0  rota   883 mm
    +980 ms T        D/C/E/F  94  34  84  85  komut  901/1000  yon   -179 rota   -181 hata   +1  rota   889 mm
    +991 ms T        D/C/E/F  95  46  84  84  komut  946/1000  yon   -179 rota   -181 hata   +2  rota   898 mm
   +1002 ms T        D/C/E/F  93  68  83  85  komut 1000/ 904  yon   -178 rota   -181 hata   +3  rota   905 mm
   +1013 ms T        D/C/E/F  90  74  82  85  komut 1000/ 924  yon   -177 rota   -181 hata   +4  rota   912 mm
   +1026 ms T        D/C/E/F  92  77  82  85  komut 1000/ 917  yon   -177 rota   -181 hata   +4  rota   920 mm
   +1036 ms T        D/C/E/F  93  78  76  87  komut 1000/ 953  yon   -176 rota   -181 hata   +5  rota   929 mm
   +1048 ms T        D/C/E/F  91  79  73  88  komut 1000/ 929  yon   -176 rota   -181 hata   +5  rota   937 mm
   +1059 ms T        D/C/E/F  92  79  73  89  komut 1000/ 953  yon   -176 rota   -181 hata   +5  rota   944 mm
   +1070 ms T        D/C/E/F  92  79  73  87  komut 1000/ 959  yon   -176 rota   -181 hata   +5  rota   953 mm
   +1081 ms T        D/C/E/F  92  81  72  86  komut 1000/ 949  yon   -176 rota   -181 hata   +5  rota   962 mm
   +1092 ms T        D/C/E/F  94  81  73  85  komut 1000/ 958  yon   -176 rota   -180 hata   +4  rota   970 mm
   +1103 ms T        D/C/E/F  93  83  75  85  komut 1000/ 947  yon   -176 rota   -179 hata   +3  rota   977 mm
   +1114 ms T        D/C/E/F  92  84  75  89  komut 1000/ 952  yon   -176 rota   -178 hata   +1  rota   984 mm
   +1126 ms T        D/C/E/F  93  85  76  76  komut 1000/ 923  yon   -176 rota   -178 hata   +1  rota   984 mm
   +1138 ms T        D/C/E/F  91  84  78  59  komut 1000/ 903  yon   -177 rota   -178 hata   +1  rota   984 mm
   +1150 ms T        D/C/E/F  91  86  79  54  komut 1000/ 885  yon   -177 rota   -178 hata   +1  rota   984 mm
   +1160 ms T        D/C/E/F  92  85  82  82  komut  936/1000  yon   -177 rota   -178 hata   +1  rota   984 mm
   +1170 ms T        D/C/E/F  93  85  83  85  komut  944/1000  yon   -177 rota   -178 hata   +0  rota   984 mm
   +1181 ms T        D/C/E/F  79  83  85  81  komut  951/1000  yon   -177 rota   -178 hata   +0  rota   984 mm
   +1189 ms SOL_BAS  D/C/E/F  22  72  85  81  komut -1000/1000  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1200 ms SOL_BIT  D/C/E/F   0  22  21   0  komut  960/ 960  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1212 ms T        D/C/E/F  43   2   0  30  komut  966/ 993  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1223 ms T        D/C/E/F  92  29  42  78  komut  973/ 986  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1235 ms T        D/C/E/F  95  67  87  83  komut  894/1000  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1247 ms T        D/C/E/F  95  72  91  87  komut  937/1000  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1257 ms T        D/C/E/F  93  78  90  84  komut  982/ 977  yon   -177 rota   -178 hata   +0  rota   984 mm
   +1269 ms T        D/C/E/F  95  84  89  84  komut 1000/ 899  yon   -177 rota   -178 hata   +1  rota   984 mm
   +1280 ms T        D/C/E/F  97  87  89  85  komut 1000/ 890  yon   -176 rota   -178 hata   +1  rota   984 mm
   +1292 ms T        D/C/E/F  96  90  85  86  komut 1000/ 922  yon   -176 rota   -178 hata   +2  rota   984 mm
   +1303 ms T        D/C/E/F  96  90  79  87  komut 1000/ 867  yon   -175 rota   -178 hata   +2  rota   984 mm
   +1313 ms T        D/C/E/F  95  91  72  88  komut 1000/ 876  yon   -175 rota   -177 hata   +2  rota   984 mm
   +1324 ms T        D/C/E/F  93  89  65  88  komut 1000/ 887  yon   -175 rota   -177 hata   +2  rota   984 mm
   +1334 ms T        D/C/E/F  94  88  60  87  komut 1000/ 876  yon   -175 rota   -178 hata   +2  rota   984 mm
   +1344 ms T        D/C/E/F  94  87  59  87  komut 1000/ 884  yon   -176 rota   -178 hata   +2  rota   984 mm
   +1356 ms T        D/C/E/F  92  86  61  86  komut 1000/ 908  yon   -176 rota   -178 hata   +2  rota   984 mm
   +1367 ms T        D/C/E/F  93  84  63  87  komut 1000/ 940  yon   -176 rota   -178 hata   +1  rota   984 mm
   +1378 ms T        D/C/E/F  93  84  66  86  komut 1000/ 958  yon   -176 rota   -178 hata   +1  rota   984 mm
   +1389 ms T        D/C/E/F  94  85  71  88  komut  979/ 980  yon   -177 rota   -178 hata   +1  rota   984 mm
   +1400 ms T        D/C/E/F  95  84  74  86  komut  974/ 985  yon   -177 rota   -178 hata   +0  rota   984 mm
   +1411 ms T        D/C/E/F  92  82  78  86  komut  920/1000  yon   -177 rota   -178 hata   +0  rota   984 mm
   +1422 ms T        D/C/E/F  93  82  82  89  komut  961/ 998  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1432 ms T        D/C/E/F  94  83  82  85  komut  972/ 987  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1443 ms T        D/C/E/F  94  79  81  87  komut  976/ 983  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1453 ms T        D/C/E/F  94  80  82  84  komut  982/ 977  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1464 ms T        D/C/E/F  93  82  81  86  komut  991/ 968  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1475 ms T        D/C/E/F  95  82  81  85  komut  994/ 965  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1487 ms T        D/C/E/F  92  81  80  87  komut  981/ 978  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1497 ms T        D/C/E/F  96  82  80  89  komut  980/ 979  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1509 ms T        D/C/E/F  93  82  80  86  komut  979/ 980  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1519 ms T        D/C/E/F  92  82  80  87  komut  974/ 985  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1540 ms T        D/C/E/F  94  82  80  87  komut  971/ 988  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1550 ms T        D/C/E/F  95  80  83  88  komut  977/ 982  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1562 ms T        D/C/E/F  96  81  82  88  komut  978/ 981  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1574 ms T        D/C/E/F  95  81  83  89  komut  977/ 982  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1584 ms T        D/C/E/F  96  81  83  88  komut  979/ 980  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1596 ms T        D/C/E/F  95  81  82  85  komut  981/ 978  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1606 ms T        D/C/E/F  95  81  83  87  komut  975/ 984  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1617 ms T        D/C/E/F  95  83  82  86  komut  979/ 980  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1629 ms T        D/C/E/F  91  84  83  87  komut  976/ 983  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1639 ms T        D/C/E/F  89  83  84  86  komut  981/ 978  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1649 ms T        D/C/E/F  87  84  85  85  komut  979/ 980  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1660 ms T        D/C/E/F  88  83  81  82  komut  979/ 980  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1672 ms SAG_BAS  D/C/E/F  91  82  31   0  komut 1000/-1000  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1683 ms SAG      D/C/E/F  93  81   0  20  komut 1000/-1000  yon   -178 rota   -178 hata   -0  rota   984 mm
   +1693 ms SAG      D/C/E/F  93  86  22  73  komut 1000/-1000  yon   -178 rota   -177 hata   -0  rota   984 mm
   +1703 ms SAG      D/C/E/F  91  89  82  85  komut 1000/-1000  yon   -178 rota   -177 hata   -1  rota   984 mm
   +1714 ms SAG      D/C/E/F  91  90  92  83  komut 1000/   0  yon   -178 rota   -177 hata   -1  rota   984 mm
   +1724 ms SAG      D/C/E/F  94  91  92  83  komut 1000/   0  yon   -179 rota   -177 hata   -2  rota   984 mm
   +1734 ms SAG      D/C/E/F  88  92  96  88  komut 1000/   0  yon   -180 rota   -178 hata   -2  rota   984 mm
   +1744 ms SAG      D/C/E/F  94  93  97  88  komut 1000/   0  yon   -181 rota   -177 hata   -3  rota   984 mm
   +1754 ms SAG      D/C/E/F  99  97 100  91  komut 1000/   0  yon   -182 rota   -177 hata   -5  rota   984 mm
   +1764 ms SAG      D/C/E/F  92  97 100  92  komut 1000/   0  yon   -183 rota   -178 hata   -6  rota   984 mm
   +1775 ms SAG      D/C/E/F  92  96 100  93  komut 1000/   0  yon   -185 rota   -177 hata   -7  rota   984 mm
   +1785 ms SAG      D/C/E/F  98  97  97  88  komut 1000/   0  yon   -187 rota   -177 hata   -9  rota   984 mm
   +1795 ms SAG      D/C/E/F  92  94  99  85  komut 1000/   0  yon   -189 rota   -178 hata  -11  rota   984 mm
   +1805 ms SAG      D/C/E/F  93  97  98  91  komut 1000/   0  yon   -191 rota   -177 hata  -13  rota   984 mm
   +1815 ms SAG      D/C/E/F  98  94  98  89  komut 1000/   0  yon   -193 rota   -178 hata  -15  rota   984 mm
   +1825 ms SAG      D/C/E/F  94  93  95  89  komut 1000/   0  yon   -195 rota   -176 hata  -19  rota   986 mm
   +1836 ms SAG      D/C/E/F  90  94  97  88  komut 1000/   0  yon   -198 rota   -176 hata  -21  rota   989 mm
   +1846 ms SAG      D/C/E/F  94  93  96  86  komut 1000/   0  yon   -200 rota   -175 hata  -25  rota   993 mm
   +1857 ms SAG      D/C/E/F  92  91  99  94  komut 1000/   0  yon   -203 rota   -172 hata  -31  rota   999 mm
   +1867 ms SAG      D/C/E/F 100  92  97  85  komut 1000/   0  yon   -206 rota   -177 hata  -29  rota  1017 mm
   +1877 ms SAG      D/C/E/F  90  90  96  93  komut 1000/   0  yon   -208 rota   -184 hata  -24  rota  1050 mm
   +1888 ms SAG      D/C/E/F 100  91  97  90  komut 1000/   0  yon   -211  (ROTADAN KOPUK)
   +1899 ms SAG      D/C/E/F  97  88  92  85  komut 1000/   0  yon   -214  (ROTADAN KOPUK)
   +1910 ms SAG      D/C/E/F  93  87  95  93  komut 1000/   0  yon   -216  (ROTADAN KOPUK)
   +1922 ms SAG      D/C/E/F  93  87  90  93  komut 1000/   0  yon   -220  (ROTADAN KOPUK)
   +1933 ms SAG      D/C/E/F  97  86  91  88  komut 1000/   0  yon   -223  (ROTADAN KOPUK)
   +1944 ms SAG      D/C/E/F  94  86  88  89  komut 1000/   0  yon   -226  (ROTADAN KOPUK)
   +1954 ms SAG      D/C/E/F  96  84  89  89  komut 1000/   0  yon   -229  (ROTADAN KOPUK)
   +1965 ms SAG      D/C/E/F  96  83  86  87  komut 1000/   0  yon   -232  (ROTADAN KOPUK)
   +1976 ms SAG      D/C/E/F  95  82  86  88  komut 1000/   0  yon   -236  (ROTADAN KOPUK)
   +1986 ms SAG      D/C/E/F  97  82  85  85  komut 1000/   0  yon   -238  (ROTADAN KOPUK)
   +1996 ms SAG      D/C/E/F  94  82  85  89  komut 1000/   0  yon   -242 rota   -271 hata  +29  rota  1397 mm
   +2006 ms SAG      D/C/E/F  95  83  85  86  komut 1000/   0  yon   -244 rota   -270 hata  +26  rota  1393 mm
   +2016 ms SAG      D/C/E/F  93  81  85  83  komut 1000/   0  yon   -248 rota   -271 hata  +23  rota  1389 mm
   +2027 ms SAG      D/C/E/F  92  82  86   0  komut 1000/   0  yon   -251 rota   -271 hata  +20  rota  1385 mm
   +2037 ms SAG      D/C/E/F  91  81  86   6  komut 1000/   0  yon   -254 rota   -271 hata  +17  rota  1381 mm
   +2047 ms SAG      D/C/E/F  92  81  85  56  komut 1000/   0  yon   -257 rota   -271 hata  +14  rota  1377 mm
   +2058 ms SAG      D/C/E/F  93  80  85  85  komut 1000/   0  yon   -260 rota   -270 hata  +10  rota  1371 mm
   +2068 ms SAG      D/C/E/F  92  82  84  88  komut 1000/   0  yon   -264 rota   -270 hata   +6  rota  1366 mm
   +2079 ms SAG      D/C/E/F  92  83  65  88  komut 1000/   0  yon   -266 rota   -270 hata   +4  rota  1363 mm
   +2085 ms SAG      D/C/E/F  93  84  12  88  komut 1000/   0  yon   -269 rota   -271 hata   +2  rota  1361 mm
   +2095 ms SAG_BIT  D/C/E/F  90  85   0  85  komut    0/1000  yon   -272 rota   -270 hata   -2  rota  1356 mm
   +2105 ms T        D/C/E/F  89  84  30  85  komut    0/1000  yon   -275 rota   -271 hata   -4  rota  1353 mm
   +2115 ms T        D/C/E/F  87  82  79  82  komut    0/1000  yon   -278 rota   -270 hata   -7  rota  1349 mm
   +2125 ms T        D/C/E/F  88  59  85  86  komut    0/1000  yon   -280 rota   -271 hata   -9  rota  1346 mm
   +2135 ms T        D/C/E/F  90  15  88  87  komut    0/1000  yon   -282 rota   -271 hata  -11  rota  1341 mm
   +2145 ms T        D/C/E/F  96   0  88  83  komut  360/1000  yon   -283 rota   -271 hata  -12  rota  1337 mm
   +2157 ms T        D/C/E/F  95   5  91  85  komut  520/1000  yon   -283 rota   -271 hata  -13  rota  1335 mm
   +2168 ms T        D/C/E/F  94  30  91  84  komut  713/1000  yon   -283 rota   -271 hata  -13  rota  1330 mm
   +2179 ms T        D/C/E/F 100  36  91  80  komut  873/1000  yon   -283 rota   -271 hata  -12  rota  1325 mm
   +2190 ms T        D/C/E/F  96  38  92  87  komut  842/1000  yon   -282 rota   -271 hata  -12  rota  1319 mm
   +2201 ms T        D/C/E/F  99  37  94  85  komut  879/1000  yon   -282 rota   -270 hata  -11  rota  1315 mm
   +2213 ms T        D/C/E/F  94  26  95  81  komut  836/1000  yon   -281 rota   -271 hata  -10  rota  1308 mm
   +2224 ms T        D/C/E/F  98  18  92  81  komut  764/1000  yon   -280 rota   -270 hata   -9  rota  1302 mm
   +2236 ms T        D/C/E/F  86  11  89  77  komut  743/1000  yon   -279 rota   -271 hata   -8  rota  1296 mm
   +2246 ms T        D/C/E/F  86   7  89  74  komut  747/1000  yon   -278 rota   -271 hata   -8  rota  1290 mm
   +2258 ms T        D/C/E/F 100   5  97  89  komut  653/1000  yon   -277 rota   -270 hata   -7  rota  1283 mm
   +2268 ms T        D/C/E/F 100   4  97  87  komut  640/1000  yon   -277 rota   -270 hata   -6  rota  1277 mm
   +2278 ms T        D/C/E/F  95   2  96  84  komut  660/1000  yon   -276 rota   -271 hata   -6  rota  1270 mm
   +2288 ms T        D/C/E/F 100   1  95  85  komut  682/1000  yon   -275 rota   -271 hata   -5  rota  1264 mm
   +2299 ms T        D/C/E/F  97   0  95  85  komut  682/1000  yon   -275 rota   -271 hata   -4  rota  1255 mm
   +2310 ms T        D/C/E/F  98   0  95  86  komut  686/1000  yon   -274 rota   -271 hata   -3  rota  1249 mm
   +2323 ms T        D/C/E/F  96   0  95  86  komut  681/1000  yon   -273 rota   -270 hata   -2  rota  1243 mm
   +2333 ms T        D/C/E/F  98   2  94  87  komut  701/1000  yon   -272 rota   -271 hata   -1  rota  1236 mm
   +2345 ms T        D/C/E/F  95  17  92  84  komut  785/1000  yon   -271 rota   -271 hata   -0  rota  1226 mm
   +2355 ms T        D/C/E/F  95  26  90  84  komut  845/1000  yon   -270 rota   -270 hata   +1  rota  1220 mm
   +2366 ms T        D/C/E/F  94  37  89  83  komut  900/1000  yon   -269 rota   -270 hata   +1  rota  1213 mm
   +2376 ms T        D/C/E/F  96  54  88  82  komut 1000/ 949  yon   -268 rota   -271 hata   +2  rota  1206 mm
   +2386 ms T        D/C/E/F  95  66  85  53  komut 1000/ 841  yon   -267 rota   -270 hata   +3  rota  1200 mm
   +2393 ms SAG_BAS  D/C/E/F  92  76  75   3  komut 1000/-1000  yon   -267 rota   -270 hata   +3  rota  1195 mm
   +2404 ms SAG      D/C/E/F  91  75  23   2  komut 1000/-1000  yon   -266 rota   -270 hata   +4  rota  1187 mm
   +2429 ms SAG      D/C/E/F  88  78   0  52  komut 1000/-1000  yon   -266 rota   -270 hata   +4  rota  1181 mm
   +2441 ms SAG      D/C/E/F  92  79  79  82  komut 1000/   0  yon   -266 rota   -271 hata   +5  rota  1169 mm
   +2453 ms SAG      D/C/E/F  90  78  82  83  komut 1000/   0  yon   -267 rota   -271 hata   +4  rota  1163 mm
   +2463 ms SAG      D/C/E/F  85  78  78  83  komut 1000/   0  yon   -268 rota   -272 hata   +4  rota  1159 mm
   +2473 ms SAG      D/C/E/F  91  81  70  88  komut 1000/   0  yon   -269 rota   -272 hata   +3  rota  1156 mm
   +2483 ms SAG      D/C/E/F  93  82  61  87  komut 1000/   0  yon   -270 rota   -273 hata   +3  rota  1152 mm
   +2493 ms SAG      D/C/E/F  90  82  62  90  komut 1000/   0  yon   -272 rota   -274 hata   +2  rota  1147 mm
   +2503 ms SAG      D/C/E/F  96  82  64  88  komut 1000/   0  yon   -274 rota   -275 hata   +1  rota  1144 mm
   +2513 ms SAG      D/C/E/F  91  80  70  92  komut 1000/   0  yon   -276 rota   -276 hata   +1  rota  1140 mm
   +2523 ms SAG      D/C/E/F  97  84  79  85  komut 1000/   0  yon   -278 rota   -278 hata   +0  rota  1136 mm
   +2533 ms SAG      D/C/E/F  92  85  85  93  komut 1000/   0  yon   -280 rota   -279 hata   -1  rota  1131 mm
   +2544 ms SAG      D/C/E/F  96  85  81  85  komut 1000/   0  yon   -283 rota   -281 hata   -2  rota  1128 mm
   +2554 ms SAG      D/C/E/F  92  85  86  82  komut 1000/   0  yon   -285 rota   -285 hata   -0  rota  1120 mm
   +2564 ms SAG      D/C/E/F  94  86  85  93  komut 1000/   0  yon   -288 rota   -289 hata   +1  rota  1111 mm
   +2574 ms SAG      D/C/E/F  97  88  83  83  komut 1000/   0  yon   -290 rota   -291 hata   +1  rota  1108 mm
   +2584 ms SAG      D/C/E/F  91  89  88  90  komut 1000/   0  yon   -293 rota   -293 hata   +0  rota  1104 mm
   +2594 ms SAG      D/C/E/F  98  90  84  92  komut 1000/   0  yon   -296 rota   -295 hata   -1  rota  1100 mm
   +2604 ms SAG      D/C/E/F  92  88  87  84  komut 1000/   0  yon   -298 rota   -297 hata   -1  rota  1097 mm
   +2615 ms SAG      D/C/E/F  94  92  89  83  komut 1000/   0  yon   -301 rota   -299 hata   -2  rota  1092 mm
   +2625 ms SAG      D/C/E/F  97  94  86  88  komut 1000/   0  yon   -304 rota   -302 hata   -2  rota  1089 mm
   +2635 ms SAG      D/C/E/F  92  92  90  89  komut 1000/   0  yon   -306 rota   -305 hata   -1  rota  1082 mm
   +2645 ms SAG      D/C/E/F  98  95  90  86  komut 1000/   0  yon   -309 rota   -310 hata   +1  rota  1074 mm
   +2656 ms SAG      D/C/E/F  93  95  92  88  komut 1000/   0  yon   -312 rota   -313 hata   +0  rota  1069 mm
   +2666 ms SAG      D/C/E/F  96  97  92  86  komut 1000/   0  yon   -316 rota   -315 hata   -1  rota  1066 mm
   +2676 ms SAG      D/C/E/F  93  97  92  89  komut 1000/   0  yon   -319 rota   -317 hata   -1  rota  1062 mm
   +2686 ms SAG      D/C/E/F  96  96  93  86  komut 1000/   0  yon   -321 rota   -319 hata   -2  rota  1058 mm
   +2696 ms SAG      D/C/E/F  92  94  94  87  komut 1000/   0  yon   -324 rota   -323 hata   -1  rota  1052 mm
   +2706 ms SAG      D/C/E/F  95  93  95  85  komut 1000/   0  yon   -327 rota   -329 hata   +2  rota  1042 mm
   +2716 ms SAG      D/C/E/F  92  93  94  84  komut 1000/   0  yon   -330 rota   -332 hata   +2  rota  1037 mm
   +2726 ms SAG      D/C/E/F  94  94  94  73  komut 1000/   0  yon   -333 rota   -334 hata   +1  rota  1033 mm
   +2736 ms SAG      D/C/E/F  93  92  95  28  komut 1000/   0  yon   -336 rota   -337 hata   +1  rota  1029 mm
   +2746 ms SAG      D/C/E/F  92  93  95   0  komut 1000/   0  yon   -339 rota   -339 hata   -0  rota  1025 mm
   +2758 ms SAG      D/C/E/F  93  93  95  11  komut 1000/   0  yon   -343 rota   -342 hata   -1  rota  1019 mm
   +2768 ms SAG      D/C/E/F  91  93  95  58  komut 1000/   0  yon   -346 rota   -344 hata   -2  rota  1016 mm
   +2778 ms SAG      D/C/E/F  93  94  95  87  komut 1000/   0  yon   -349 rota   -346 hata   -3  rota  1012 mm
   +2788 ms SAG      D/C/E/F  91  92  85  85  komut 1000/   0  yon   -352 rota   -348 hata   -4  rota  1008 mm
   +2795 ms SAG      D/C/E/F  92  91  33  85  komut 1000/   0  yon   -354 rota   -350 hata   -4  rota  1006 mm
   +2806 ms SAG_BIT  D/C/E/F  89  88   0  87  komut    0/1000  yon   -357 rota   -352 hata   -6  rota  1002 mm
   +2816 ms T        D/C/E/F  89  86  17  84  komut    0/1000  yon   -360 rota   -353 hata   -8  rota   997 mm
   +2828 ms T        D/C/E/F  87  83  68  84  komut    0/1000  yon   -364 rota   -355 hata   -9  rota   994 mm
   +2840 ms T        D/C/E/F  89  66  90  85  komut    0/1000  yon   -367 rota   -357 hata  -10  rota   988 mm
   +2853 ms T        D/C/E/F  89   0  90  84  komut  344/1000  yon   -368 rota   -357 hata  -11  rota   984 mm
   +2863 ms T        D/C/E/F  95   0  89  81  komut  461/1000  yon   -369 rota   -358 hata  -11  rota   981 mm
   +2873 ms T        D/C/E/F  91   1  91  86  komut  563/1000  yon   -369 rota   -359 hata  -10  rota   977 mm
   +2884 ms T        D/C/E/F  99   3  89  81  komut  690/1000  yon   -369 rota   -360 hata   -9  rota   973 mm
   +2896 ms T        D/C/E/F  94   3  88  82  komut  684/1000  yon   -368 rota   -360 hata   -8  rota   967 mm
   +2908 ms T        D/C/E/F 100   3  85  81  komut  774/1000  yon   -368 rota   -361 hata   -7  rota   961 mm
   +2919 ms T        D/C/E/F  94   0  84  87  komut  735/1000  yon   -367 rota   -361 hata   -6  rota   955 mm
   +2931 ms T        D/C/E/F 100   0  83  81  komut  828/1000  yon   -365 rota   -361 hata   -5  rota   949 mm
   +2942 ms T        D/C/E/F  96   0  83  85  komut  728/1000  yon   -364 rota   -361 hata   -4  rota   943 mm
   +2953 ms T        D/C/E/F  92   6  81  81  komut  776/1000  yon   -364 rota   -361 hata   -3  rota   937 mm
   +2965 ms T        D/C/E/F  93  14  78  82  komut  832/1000  yon   -363 rota   -361 hata   -2  rota   929 mm
   +2976 ms T        D/C/E/F  99  23  83  85  komut  833/1000  yon   -362 rota   -361 hata   -1  rota   922 mm
   +2987 ms T        D/C/E/F  95  30  82  84  komut  873/1000  yon   -361 rota   -361 hata   -1  rota   915 mm
   +2999 ms T        D/C/E/F  95  39  82  84  komut  892/1000  yon   -361 rota   -361 hata   +0  rota   907 mm
   +3011 ms T        D/C/E/F  97  62  82  83  komut 1000/ 958  yon   -360 rota   -361 hata   +1  rota   899 mm
   +3022 ms T        D/C/E/F  95  70  81  83  komut 1000/ 921  yon   -359 rota   -360 hata   +1  rota   893 mm
   +3033 ms T        D/C/E/F  97  77  80  83  komut 1000/ 908  yon   -359 rota   -360 hata   +2  rota   884 mm
   +3045 ms T        D/C/E/F  95  81  79  83  komut 1000/ 919  yon   -358 rota   -360 hata   +2  rota   877 mm
   +3057 ms T        D/C/E/F  94  81  78  84  komut  993/ 966  yon   -358 rota   -360 hata   +2  rota   871 mm
   +3068 ms T        D/C/E/F  93  81  75  82  komut 1000/ 958  yon   -358 rota   -360 hata   +2  rota   860 mm
   +3078 ms T        D/C/E/F  92  84  73  57  komut 1000/ 856  yon   -358 rota   -360 hata   +2  rota   853 mm
   +3090 ms SAG_BAS  D/C/E/F  91  85  66  10  komut 1000/-1000  yon   -358 rota   -360 hata   +2  rota   845 mm
   +3100 ms SAG      D/C/E/F  89  84   0   3  komut 1000/-1000  yon   -358 rota   -360 hata   +2  rota   838 mm
   +3110 ms SAG      D/C/E/F  87  85  14  50  komut 1000/-1000  yon   -358 rota   -360 hata   +2  rota   833 mm
   +3122 ms SAG      D/C/E/F  88  85  67  82  komut 1000/-1000  yon   -359 rota   -360 hata   +1  rota   824 mm
   +3132 ms SAG      D/C/E/F  87  87  84  83  komut 1000/   0  yon   -359 rota   -360 hata   +1  rota   824 mm
   +3142 ms SAG      D/C/E/F  93  91  88  82  komut 1000/   0  yon   -360 rota   -360 hata   -0  rota   824 mm
   +3152 ms SAG      D/C/E/F  87  91  91  84  komut 1000/   0  yon   -361 rota   -360 hata   -1  rota   824 mm
   +3163 ms SAG      D/C/E/F  90  92  92  86  komut 1000/   0  yon   -363 rota   -360 hata   -3  rota   824 mm
   +3173 ms SAG      D/C/E/F  92  94  95  88  komut 1000/   0  yon   -364 rota   -360 hata   -4  rota   824 mm
   +3183 ms SAG      D/C/E/F  91  95  95  88  komut 1000/   0  yon   -366 rota   -360 hata   -6  rota   824 mm
   +3193 ms SAG      D/C/E/F  88  93  98  92  komut 1000/   0  yon   -367 rota   -360 hata   -7  rota   824 mm
   +3203 ms SAG      D/C/E/F  97  95  97  85  komut 1000/   0  yon   -369 rota   -360 hata  -10  rota   820 mm
   +3213 ms SAG      D/C/E/F  87  94  96  95  komut 1000/   0  yon   -371 rota   -360 hata  -11  rota   817 mm
   +3223 ms SAG      D/C/E/F  94  95  99  86  komut 1000/   0  yon   -374 rota   -359 hata  -14  rota   812 mm
   +3233 ms SAG      D/C/E/F  96  97  96  85  komut 1000/   0  yon   -376 rota   -359 hata  -17  rota   808 mm
   +3244 ms SAG      D/C/E/F  89  95  95  91  komut 1000/   0  yon   -378 rota   -359 hata  -19  rota   805 mm
   +3254 ms SAG      D/C/E/F  94  96  96  87  komut 1000/   0  yon   -381 rota   -358 hata  -23  rota   800 mm
   +3265 ms SAG      D/C/E/F  96  95  97  87  komut 1000/   0  yon   -384 rota   -357 hata  -27  rota   796 mm
   +3276 ms SAG      D/C/E/F  99  96  96  91  komut 1000/   0  yon   -386 rota   -357 hata  -30  rota   795 mm
   +3287 ms SAG      D/C/E/F  91  94  95  83  komut 1000/   0  yon   -389 rota   -362 hata  -28  rota   812 mm
   +3297 ms SAG      D/C/E/F  95  95  97  95  komut 1000/   0  yon   -392  (ROTADAN KOPUK)
   +3325 ms SAG      D/C/E/F  98  90  92  89  komut 1000/   0  yon   -399  (ROTADAN KOPUK)
   +3335 ms SAG      D/C/E/F  91  90  92  87  komut 1000/   0  yon   -402  (ROTADAN KOPUK)
   +3345 ms SAG      D/C/E/F  95  88  90  91  komut 1000/   0  yon   -405  (ROTADAN KOPUK)
   +3355 ms SAG      D/C/E/F  94  86  90  87  komut 1000/   0  yon   -408  (ROTADAN KOPUK)
   +3367 ms SAG      D/C/E/F  94  85  90  88  komut 1000/   0  yon   -412  (ROTADAN KOPUK)
   +3377 ms SAG      D/C/E/F  94  83  87  92  komut 1000/   0  yon   -415  (ROTADAN KOPUK)
   +3387 ms SAG      D/C/E/F  93  81  89  88  komut 1000/   0  yon   -418  (ROTADAN KOPUK)
   +3398 ms SAG      D/C/E/F  94  81  88  88  komut 1000/   0  yon   -421  (ROTADAN KOPUK)
   +3409 ms SAG      D/C/E/F  90  81  87  57  komut 1000/   0  yon   -424  (ROTADAN KOPUK)
   +3419 ms SAG      D/C/E/F  91  82  86  14  komut 1000/   0  yon   -427  (ROTADAN KOPUK)
   +3430 ms SAG      D/C/E/F  92  81  85   0  komut 1000/   0  yon   -431  (ROTADAN KOPUK)
   +3440 ms SAG      D/C/E/F  92  80  85  28  komut 1000/   0  yon   -434  (ROTADAN KOPUK)
   +3451 ms SAG      D/C/E/F  92  82  86  75  komut 1000/   0  yon   -437  (ROTADAN KOPUK)
   +3462 ms SAG      D/C/E/F  92  82  84  89  komut 1000/   0  yon   -440  (ROTADAN KOPUK)
   +3472 ms SAG      D/C/E/F  91  81  66  89  komut 1000/   0  yon   -443  (ROTADAN KOPUK)
   +3476 ms SAG      D/C/E/F  92  81  19  91  komut 1000/   0  yon   -445  (ROTADAN KOPUK)
   +3486 ms SAG_BIT  D/C/E/F  88  82   0  90  komut    0/1000  yon   -448  (ROTADAN KOPUK)
   +3496 ms T        D/C/E/F  89  79  22  87  komut    0/1000  yon   -451  (ROTADAN KOPUK)
   +3509 ms T        D/C/E/F  87  75  68  85  komut    0/1000  yon   -454  (ROTADAN KOPUK)
   +3519 ms T        D/C/E/F  87  75  81  87  komut    0/1000  yon   -457 rota   -465 hata   +8  rota  1120 mm
   +3529 ms T        D/C/E/F  87   6  83  87  komut    0/1000  yon   -458 rota   -463 hata   +5  rota  1124 mm
   +3539 ms T        D/C/E/F  93   0  84  86  komut  427/1000  yon   -459 rota   -461 hata   +2  rota  1128 mm
   +3549 ms T        D/C/E/F  93   0  85  90  komut  526/1000  yon   -459 rota   -460 hata   +0  rota  1132 mm
   +3560 ms T        D/C/E/F  93   3  86  84  komut  630/1000  yon   -459 rota   -458 hata   -1  rota  1136 mm
   +3570 ms T        D/C/E/F  98   3  84  88  komut  722/1000  yon   -458 rota   -458 hata   -0  rota  1136 mm
   +3581 ms T        D/C/E/F  95   3  84  84  komut  719/1000  yon   -458 rota   -457 hata   -1  rota  1138 mm
   +3592 ms T        D/C/E/F  99   2  88  85  komut  705/1000  yon   -457 rota   -455 hata   -2  rota  1143 mm
   +3603 ms T        D/C/E/F  93   1  88  90  komut  713/1000  yon   -456 rota   -454 hata   -2  rota  1149 mm
   +3614 ms T        D/C/E/F  99   2  89  84  komut  750/1000  yon   -455 rota   -453 hata   -2  rota  1153 mm
   +3626 ms T        D/C/E/F  95   5  91  91  komut  739/1000  yon   -454 rota   -452 hata   -2  rota  1160 mm
   +3637 ms T        D/C/E/F  95  23  88  84  komut  829/1000  yon   -453 rota   -451 hata   -2  rota  1165 mm
   +3647 ms T        D/C/E/F  94  35  88  86  komut  882/1000  yon   -452 rota   -451 hata   -1  rota  1173 mm
   +3658 ms T        D/C/E/F  98  45  93  89  komut  892/1000  yon   -451 rota   -450 hata   -1  rota  1179 mm
   +3669 ms T        D/C/E/F  90  53  92  87  komut  904/1000  yon   -451 rota   -450 hata   -0  rota  1185 mm
   +3680 ms T        D/C/E/F  78  64  92  88  komut  926/1000  yon   -450 rota   -450 hata   +0  rota  1193 mm
   +3692 ms T        D/C/E/F  70  74  92  88  komut  960/ 999  yon   -450 rota   -450 hata   +1  rota  1201 mm
   +3704 ms T        D/C/E/F  72  81  91  87  komut 1000/ 956  yon   -449 rota   -450 hata   +1  rota  1208 mm
   +3716 ms T        D/C/E/F  76  89  90  86  komut 1000/ 938  yon   -448 rota   -450 hata   +2  rota  1216 mm
   +3727 ms T        D/C/E/F  92  87  88  86  komut 1000/ 946  yon   -448 rota   -450 hata   +2  rota  1225 mm
   +3739 ms T        D/C/E/F  95  86  86  88  komut 1000/ 953  yon   -448 rota   -450 hata   +2  rota  1232 mm
   +3750 ms T        D/C/E/F  97  88  83  88  komut  991/ 968  yon   -448 rota   -450 hata   +3  rota  1241 mm
   +3761 ms T        D/C/E/F  95  87  81  87  komut 1000/ 942  yon   -448 rota   -450 hata   +3  rota  1248 mm
   +3772 ms K        D/C/E/F   6  87  78  15  komut  960/ 960  yon   -448 rota   -450 hata   +3  rota  1255 mm
   +3783 ms K        D/C/E/F   2  50   7   0  komut  960/ 960  yon   -448 rota   -450 hata   +3  rota  1265 mm
   +3793 ms T        D/C/E/F  57   5   0  39  komut  996/ 963  yon   -448 rota   -450 hata   +3  rota  1273 mm
   +3803 ms T        D/C/E/F  92  60  35  82  komut 1000/ 863  yon   -448 rota   -450 hata   +2  rota  1281 mm
   +3815 ms T        D/C/E/F  93  85  69  87  komut 1000/ 870  yon   -448 rota   -450 hata   +2  rota  1290 mm
   +3828 ms T        D/C/E/F  94  84  70  87  komut 1000/ 952  yon   -448 rota   -450 hata   +2  rota  1300 mm
   +3839 ms T        D/C/E/F  89  81  67  86  komut 1000/ 942  yon   -448 rota   -450 hata   +2  rota  1307 mm
   +3851 ms T        D/C/E/F  90  81  65  86  komut 1000/ 918  yon   -448 rota   -450 hata   +2  rota  1316 mm
   +3862 ms T        D/C/E/F  90  81  67  88  komut 1000/ 932  yon   -449 rota   -450 hata   +2  rota  1326 mm
   +3874 ms T        D/C/E/F  93  80  66  87  komut 1000/ 940  yon   -449 rota   -450 hata   +2  rota  1333 mm
   +3884 ms T        D/C/E/F  90  80  67  85  komut 1000/ 941  yon   -449 rota   -450 hata   +2  rota  1342 mm
   +3894 ms T        D/C/E/F  92  79  66  86  komut 1000/ 936  yon   -449 rota   -450 hata   +1  rota  1350 mm
   +3904 ms T        D/C/E/F  90  78  65  88  komut 1000/ 938  yon   -449 rota   -450 hata   +1  rota  1357 mm
   +3916 ms T        D/C/E/F  92  80  65  89  komut 1000/ 937  yon   -449 rota   -450 hata   +1  rota  1364 mm
   +3928 ms T        D/C/E/F  90  80  69  89  komut  996/ 963  yon   -449 rota   -450 hata   +1  rota  1374 mm
   +3939 ms T        D/C/E/F  93  80  71  88  komut  981/ 978  yon   -450 rota   -450 hata   +1  rota  1384 mm
   +3951 ms T        D/C/E/F  89  78  72  87  komut  948/1000  yon   -450 rota   -450 hata   +1  rota  1392 mm
   +3963 ms T        D/C/E/F  96  83  77  89  komut  972/ 987  yon   -450 rota   -450 hata   +0  rota  1402 mm
   +3974 ms T        D/C/E/F  92  82  80  88  komut  963/ 996  yon   -450 rota   -450 hata   +0  rota  1412 mm
   +3986 ms T        D/C/E/F  98  83  80  86  komut  969/ 990  yon   -450 rota   -450 hata   -0  rota  1420 mm
   +3996 ms T        D/C/E/F  94  82  81  88  komut  982/ 977  yon   -450 rota   -450 hata   -0  rota  1428 mm
   +4006 ms T        D/C/E/F  96  81  80  87  komut  974/ 985  yon   -450 rota   -450 hata   -0  rota  1435 mm
   +4018 ms T        D/C/E/F  96  81  83  88  komut  979/ 980  yon   -450 rota   -450 hata   -0  rota  1445 mm
   +4029 ms T        D/C/E/F  95  83  83  85  komut  978/ 981  yon   -450 rota   -450 hata   -0  rota  1455 mm
   +4040 ms T        D/C/E/F  96  82  81  85  komut  978/ 981  yon   -450 rota   -450 hata   -0  rota  1462 mm
   +4050 ms T        D/C/E/F  96  83  82  87  komut  975/ 984  yon   -450 rota   -450 hata   -0  rota  1470 mm
   +4063 ms T        D/C/E/F  94  83  82  86  komut  985/ 974  yon   -450 rota   -450 hata   -0  rota  1479 mm
   +4074 ms T        D/C/E/F  97  84  84  88  komut  985/ 974  yon   -450 rota   -450 hata   -0  rota  1489 mm
   +4085 ms T        D/C/E/F  94  83  86  86  komut  987/ 972  yon   -450 rota   -450 hata   -0  rota  1497 mm
   +4095 ms T        D/C/E/F  95  85  86  88  komut  988/ 971  yon   -450 rota   -450 hata   -0  rota  1504 mm
   +4107 ms T        D/C/E/F  96  84  86  87  komut  989/ 970  yon   -450 rota   -450 hata   +0  rota  1512 mm
   +4118 ms T        D/C/E/F  92  86  86  87  komut  979/ 980  yon   -450 rota   -450 hata   +0  rota  1521 mm
   +4130 ms T        D/C/E/F  94  86  88  88  komut  979/ 980  yon   -450 rota   -450 hata   +0  rota  1531 mm
   +4142 ms T        D/C/E/F  93  86  87  88  komut  981/ 978  yon   -450 rota   -450 hata   +0  rota  1541 mm
   +4152 ms T        D/C/E/F  76  86  88  88  komut  954/1000  yon   -450 rota   -450 hata   +0  rota  1549 mm
   +4165 ms SOL_BAS  D/C/E/F  17  84  89  87  komut -1000/1000  yon   -450 rota   -450 hata   +0  rota  1559 mm
   +4188 ms SOL      D/C/E/F   0  62  90  88  komut -1000/1000  yon   -450 rota   -450 hata   +0  rota  1565 mm
   +4200 ms SOL      D/C/E/F  91  59  91  85  komut -1000/1000  yon   -450 rota   -450 hata   +0  rota  1585 mm
   +4210 ms SOL      D/C/E/F  91  89  94  85  komut    0/1000  yon   -450 rota   -451 hata   +1  rota  1589 mm
   +4221 ms SOL      D/C/E/F  95  91  97  90  komut    0/1000  yon   -449 rota   -450 hata   +2  rota  1593 mm
   +4231 ms SOL      D/C/E/F  89  68  94  82  komut    0/1000  yon   -448 rota   -451 hata   +3  rota  1598 mm
   +4241 ms SOL      D/C/E/F  94  55  94  86  komut    0/1000  yon   -447 rota   -450 hata   +4  rota  1601 mm
   +4251 ms SOL      D/C/E/F  94  56  93  85  komut    0/1000  yon   -445 rota   -450 hata   +5  rota  1605 mm
   +4263 ms SOL      D/C/E/F  98  63  96  86  komut    0/1000  yon   -443 rota   -450 hata   +7  rota  1610 mm
   +4273 ms SOL      D/C/E/F  96  90  97  88  komut    0/1000  yon   -441 rota   -450 hata   +9  rota  1615 mm
   +4283 ms SOL      D/C/E/F  97  94  97  86  komut    0/1000  yon   -440 rota   -450 hata  +11  rota  1618 mm
   +4293 ms SOL      D/C/E/F 100  93  96  91  komut    0/1000  yon   -438 rota   -450 hata  +13  rota  1622 mm
   +4303 ms SOL      D/C/E/F  97  89  94  88  komut    0/1000  yon   -435 rota   -451 hata  +15  rota  1627 mm
   +4315 ms SOL      D/C/E/F  98  90  92  87  komut    0/1000  yon   -433 rota   -450 hata  +18  rota  1631 mm
   +4325 ms SOL      D/C/E/F 100  91  93  88  komut    0/1000  yon   -430 rota   -451 hata  +20  rota  1635 mm
   +4335 ms SOL      D/C/E/F  94  87  93  89  komut    0/1000  yon   -428 rota   -450 hata  +22  rota  1638 mm
   +4345 ms SOL      D/C/E/F  99  85  92  87  komut    0/1000  yon   -425 rota   -450 hata  +25  rota  1642 mm
   +4356 ms SOL      D/C/E/F 100  88  92  87  komut    0/1000  yon   -423 rota   -450 hata  +27  rota  1647 mm
   +4367 ms SOL      D/C/E/F  97  86  90  89  komut    0/1000  yon   -420 rota   -450 hata  +30  rota  1652 mm
   +4377 ms SOL      D/C/E/F 100  87  88  86  komut    0/1000  yon   -417 rota   -450 hata  +33  rota  1656 mm
   +4387 ms SOL      D/C/E/F  98  84  85  87  komut    0/1000  yon   -415 rota   -443 hata  +29  rota  1761 mm
   +4397 ms SOL      D/C/E/F  97  84  85  87  komut    0/1000  yon   -412 rota   -437 hata  +25  rota  1840 mm
   +4407 ms SOL      D/C/E/F 100  87  85  87  komut    0/1000  yon   -409  (ROTADAN KOPUK)
   +4417 ms SOL      D/C/E/F  98  84  84  85  komut    0/1000  yon   -406  (ROTADAN KOPUK)
   +4428 ms SOL      D/C/E/F 100  85  85  88  komut    0/1000  yon   -403  (ROTADAN KOPUK)
   +4438 ms SOL      D/C/E/F  98  84  86  86  komut    0/1000  yon   -400  (ROTADAN KOPUK)
   +4448 ms SOL      D/C/E/F  98  85  85  89  komut    0/1000  yon   -397  (ROTADAN KOPUK)
   +4459 ms SOL      D/C/E/F  97  83  85  86  komut    0/1000  yon   -394  (ROTADAN KOPUK)
   +4469 ms SOL      D/C/E/F  97  83  83  86  komut    0/1000  yon   -391  (ROTADAN KOPUK)
   +4479 ms SOL      D/C/E/F  92  84  85  85  komut    0/1000  yon   -388  (ROTADAN KOPUK)
   +4489 ms SOL      D/C/E/F  55  83  84  86  komut    0/1000  yon   -385  (ROTADAN KOPUK)
   +4499 ms SOL      D/C/E/F   5  83  86  85  komut    0/1000  yon   -382  (ROTADAN KOPUK)
   +4510 ms SOL      D/C/E/F   0  83  85  87  komut    0/1000  yon   -379 rota   -360 hata  -19  rota  2922 mm
   +4521 ms SOL      D/C/E/F  41  85  85  86  komut    0/1000  yon   -375 rota   -360 hata  -15  rota  2927 mm
   +4531 ms SOL      D/C/E/F  92  85  84  86  komut    0/1000  yon   -372 rota   -360 hata  -12  rota  2931 mm
   +4541 ms SOL      D/C/E/F  96  73  86  85  komut    0/1000  yon   -369 rota   -360 hata   -9  rota  2935 mm
   +4548 ms SOL      D/C/E/F  95  24  86  86  komut    0/1000  yon   -367 rota   -360 hata   -7  rota  2937 mm
   +4560 ms SOL_BIT  D/C/E/F  96   0  85  85  komut 1000/   0  yon   -363 rota   -360 hata   -3  rota  2942 mm
   +4570 ms T        D/C/E/F  93  18  85  82  komut 1000/   0  yon   -360 rota   -360 hata   -1  rota  2945 mm
   +4582 ms T        D/C/E/F  92  65  85  84  komut 1000/   0  yon   -357 rota   -360 hata   +3  rota  2951 mm
   +4595 ms T        D/C/E/F  93  86  64  83  komut 1000/   0  yon   -354 rota   -359 hata   +5  rota  2954 mm
   +4609 ms T        D/C/E/F  91  91   2  85  komut 1000/ 357  yon   -353 rota   -360 hata   +7  rota  2960 mm
   +4619 ms T        D/C/E/F  94  92   0  86  komut 1000/ 446  yon   -352 rota   -360 hata   +7  rota  2963 mm
   +4630 ms T        D/C/E/F  90  93   0  93  komut 1000/ 596  yon   -353 rota   -360 hata   +8  rota  2968 mm
   +4640 ms T        D/C/E/F  97  92   0  81  komut 1000/ 643  yon   -353 rota   -360 hata   +7  rota  2972 mm
   +4651 ms T        D/C/E/F  88  91   0  97  komut 1000/ 718  yon   -354 rota   -360 hata   +6  rota  2978 mm
   +4663 ms T        D/C/E/F  96  93   0  81  komut 1000/ 670  yon   -355 rota   -360 hata   +5  rota  2985 mm
   +4673 ms T        D/C/E/F  90  95   0  92  komut 1000/ 677  yon   -356 rota   -360 hata   +4  rota  2989 mm
   +4683 ms T        D/C/E/F  93  95   3  88  komut 1000/ 719  yon   -357 rota   -360 hata   +4  rota  2994 mm
   +4694 ms T        D/C/E/F  95  93  15  82  komut 1000/ 777  yon   -358 rota   -360 hata   +3  rota  3000 mm
   +4705 ms T        D/C/E/F  95  91  45  87  komut 1000/ 942  yon   -359 rota   -360 hata   +2  rota  3005 mm
   +4718 ms T        D/C/E/F  91  89  64  86  komut  924/1000  yon   -360 rota   -361 hata   +1  rota  3012 mm
   +4728 ms T        D/C/E/F  95  90  78  85  komut  885/1000  yon   -361 rota   -361 hata   -0  rota  3020 mm
   +4739 ms T        D/C/E/F  93  87  87  88  komut  855/1000  yon   -362 rota   -361 hata   -1  rota  3027 mm
   +4749 ms T        D/C/E/F  95  81  89  84  komut  875/1000  yon   -362 rota   -361 hata   -1  rota  3033 mm
   +4761 ms T        D/C/E/F  94  76  90  86  komut  873/1000  yon   -362 rota   -360 hata   -2  rota  3040 mm
   +4772 ms T        D/C/E/F  94  69  91  84  komut  867/1000  yon   -362 rota   -360 hata   -2  rota  3048 mm
   +4785 ms T        D/C/E/F  94  61  90  85  komut  859/1000  yon   -362 rota   -360 hata   -2  rota  3057 mm
   +4796 ms T        D/C/E/F  95  60  91  87  komut  860/1000  yon   -362 rota   -360 hata   -2  rota  3065 mm
   +4807 ms T        D/C/E/F  95  60  90  85  komut  877/1000  yon   -362 rota   -361 hata   -2  rota  3074 mm
   +4818 ms T        D/C/E/F  95  60  90  86  komut  886/1000  yon   -362 rota   -360 hata   -1  rota  3081 mm
   +4828 ms T        D/C/E/F  94  61  90  85  komut  894/1000  yon   -362 rota   -360 hata   -1  rota  3088 mm
   +4838 ms T        D/C/E/F  95  63  88  85  komut  916/1000  yon   -361 rota   -360 hata   -1  rota  3095 mm
   +4848 ms T        D/C/E/F  95  64  85  85  komut  942/1000  yon   -361 rota   -360 hata   -1  rota  3102 mm
   +4860 ms T        D/C/E/F  94  67  85  85  komut  953/1000  yon   -361 rota   -360 hata   -1  rota  3109 mm
   +4871 ms T        D/C/E/F  95  74  84  85  komut  997/ 962  yon   -360 rota   -360 hata   -0  rota  3119 mm
   +4882 ms T        D/C/E/F  94  77  83  84  komut 1000/ 955  yon   -360 rota   -360 hata   +0  rota  3127 mm
   +4893 ms T        D/C/E/F  93  77  80  85  komut 1000/ 928  yon   -360 rota   -360 hata   +0  rota  3135 mm
   +4903 ms T        D/C/E/F  94  77  78  85  komut 1000/ 945  yon   -359 rota   -360 hata   +1  rota  3142 mm
   +4915 ms T        D/C/E/F  94  80  74  85  komut 1000/ 933  yon   -359 rota   -360 hata   +1  rota  3149 mm
   +4925 ms T        D/C/E/F  93  79  67  86  komut 1000/ 916  yon   -359 rota   -360 hata   +1  rota  3157 mm
   +4936 ms T        D/C/E/F  93  79  68  86  komut 1000/ 940  yon   -359 rota   -360 hata   +1  rota  3167 mm
   +4948 ms T        D/C/E/F  94  79  64  85  komut 1000/ 922  yon   -359 rota   -360 hata   +1  rota  3176 mm
   +4959 ms T        D/C/E/F  92  80  63  84  komut 1000/ 923  yon   -359 rota   -360 hata   +1  rota  3184 mm
   +4971 ms T        D/C/E/F  94  80  60  81  komut 1000/ 885  yon   -360 rota   -360 hata   +0  rota  3194 mm
   +4983 ms T        D/C/E/F  92  81  31  40  komut 1000/ 609  yon   -360 rota   -360 hata   +0  rota  3203 mm
   +4988 ms SAG_BAS  D/C/E/F  92  81  31   0  komut 1000/-1000  yon   -360 rota   -360 hata   +0  rota  3207 mm
   +5000 ms SAG      D/C/E/F  90  82   0   5  komut 1000/-1000  yon   -360 rota   -360 hata   -0  rota  3218 mm
   +5010 ms SAG      D/C/E/F  89  83   8  58  komut 1000/-1000  yon   -360 rota   -360 hata   -0  rota  3230 mm
   +5020 ms SAG      D/C/E/F  91  85  58  83  komut 1000/-1000  yon   -361 rota   -360 hata   -0  rota  3237 mm
   +5030 ms SAG      D/C/E/F  94  88  81  81  komut 1000/   0  yon   -361 rota   -360 hata   -1  rota  3240 mm
   +5041 ms SAG      D/C/E/F  92  89  84  83  komut 1000/   0  yon   -362 rota   -360 hata   -2  rota  3245 mm
   +5051 ms SAG      D/C/E/F  92  88  84  82  komut 1000/   0  yon   -363 rota   -360 hata   -2  rota  3249 mm
   +5062 ms SAG      D/C/E/F  95  91  88  85  komut 1000/   0  yon   -364 rota   -361 hata   -4  rota  3254 mm
   +5072 ms SAG      D/C/E/F  98  92  90  86  komut 1000/   0  yon   -366 rota   -361 hata   -5  rota  3260 mm
   +5096 ms SAG      D/C/E/F  93  94  94  86  komut 1000/   0  yon   -367 rota   -362 hata   -5  rota  3262 mm
   +5108 ms SAG      D/C/E/F  93  96  94  84  komut 1000/   0  yon   -372 rota   -368 hata   -4  rota  3274 mm
   +5118 ms SAG      D/C/E/F  96  98  95  94  komut 1000/   0  yon   -375 rota   -372 hata   -2  rota  3278 mm
   +5128 ms SAG      D/C/E/F  97  96  93  85  komut 1000/   0  yon   -377 rota   -375 hata   -2  rota  3280 mm
   +5138 ms SAG      D/C/E/F  86  94  97  88  komut 1000/   0  yon   -379 rota   -375 hata   -4  rota  3280 mm
   +5148 ms SAG      D/C/E/F  98  97  95  91  komut 1000/   0  yon   -381 rota   -378 hata   -3  rota  3283 mm
   +5159 ms SAG      D/C/E/F  91  94  95  90  komut 1000/   0  yon   -383 rota   -382 hata   -1  rota  3285 mm
   +5169 ms SAG      D/C/E/F  89  94  98  90  komut 1000/   0  yon   -386 rota   -385 hata   -1  rota  3288 mm
   +5180 ms SAG      D/C/E/F  98  94  94  85  komut 1000/   0  yon   -388 rota   -386 hata   -2  rota  3288 mm
   +5190 ms SAG      D/C/E/F  89  91  97  96  komut 1000/   0  yon   -391 rota   -386 hata   -5  rota  3288 mm
   +5200 ms SAG      D/C/E/F  93  92  96  84  komut 1000/   0  yon   -394 rota   -394 hata   +1  rota  3293 mm
   +5210 ms SAG      D/C/E/F  89  91  96  94  komut 1000/   0  yon   -396 rota   -400 hata   +4  rota  3296 mm
   +5220 ms SAG      D/C/E/F  94  92  97  84  komut 1000/   0  yon   -399 rota   -400 hata   +2  rota  3296 mm
   +5231 ms SAG      D/C/E/F  87  92  95  85  komut 1000/   0  yon   -402 rota   -403 hata   +1  rota  3298 mm
   +5241 ms SAG      D/C/E/F  92  91  94  89  komut 1000/   0  yon   -405 rota   -409 hata   +4  rota  3301 mm
   +5251 ms SAG      D/C/E/F  90  89  96  87  komut 1000/   0  yon   -407 rota   -413 hata   +6  rota  3303 mm
   +5262 ms SAG      D/C/E/F  91  87  93  93  komut 1000/   0  yon   -411 rota   -414 hata   +3  rota  3304 mm
   +5272 ms SAG      D/C/E/F  91  86  93  87  komut 1000/   0  yon   -414 rota   -414 hata   +1  rota  3304 mm
   +5282 ms SAG      D/C/E/F  90  86  93  91  komut 1000/   0  yon   -417 rota   -414 hata   -2  rota  3304 mm
   +5292 ms SAG      D/C/E/F  91  86  92  86  komut 1000/   0  yon   -420 rota   -416 hata   -4  rota  3305 mm
   +5302 ms SAG      D/C/E/F  89  85  91  70  komut 1000/   0  yon   -423 rota   -423 hata   +0  rota  3309 mm
   +5314 ms SAG      D/C/E/F  89  83  92  26  komut 1000/   0  yon   -426 rota   -428 hata   +2  rota  3312 mm
   +5324 ms SAG      D/C/E/F  91  84  91   0  komut 1000/   0  yon   -429 rota   -428 hata   -1  rota  3312 mm
   +5334 ms SAG      D/C/E/F  92  83  88   6  komut 1000/   0  yon   -432 rota   -429 hata   -3  rota  3313 mm
   +5344 ms SAG      D/C/E/F  92  81  87  53  komut 1000/   0  yon   -435 rota   -435 hata   -1  rota  3317 mm
   +5354 ms SAG      D/C/E/F  93  83  87  87  komut 1000/   0  yon   -438 rota   -439 hata   +1  rota  3321 mm
   +5365 ms SAG      D/C/E/F  94  85  85  88  komut 1000/   0  yon   -442 rota   -443 hata   +1  rota  3325 mm
   +5375 ms SAG      D/C/E/F  93  85  64  87  komut 1000/   0  yon   -445 rota   -446 hata   +1  rota  3329 mm
   +5380 ms SAG      D/C/E/F  93  85  14  87  komut 1000/   0  yon   -446 rota   -446 hata   +0  rota  3331 mm
   +5390 ms SAG_BIT  D/C/E/F  93  83   0  84  komut    0/1000  yon   -449 rota   -449 hata   -1  rota  3336 mm
   +5400 ms T        D/C/E/F  88  81  17  83  komut    0/1000  yon   -453 rota   -449 hata   -3  rota  3340 mm
   +5410 ms T        D/C/E/F  89  76  63  80  komut    0/1000  yon   -455 rota   -451 hata   -4  rota  3342 mm
   +5423 ms T        D/C/E/F  89  37  80  85  komut    0/1000  yon   -458 rota   -452 hata   -7  rota  3347 mm
   +5435 ms T        D/C/E/F  88   2  80  85  komut  375/1000  yon   -460 rota   -452 hata   -8  rota  3351 mm
   +5445 ms T        D/C/E/F  96   0  83  84  komut  485/1000  yon   -461 rota   -452 hata   -9  rota  3356 mm
   +5456 ms T        D/C/E/F  97   0  83  85  komut  634/1000  yon   -461 rota   -452 hata   -9  rota  3360 mm
   +5467 ms T        D/C/E/F  95   2  83  85  komut  718/1000  yon   -460 rota   -452 hata   -9  rota  3360 mm
   +5481 ms T        D/C/E/F  92   1  83  87  komut  703/1000  yon   -459 rota   -452 hata   -8  rota  3360 mm
   +5491 ms T        D/C/E/F  97   1  80  80  komut  774/1000  yon   -459 rota   -452 hata   -7  rota  3360 mm
   +5501 ms T        D/C/E/F  96   0  83  86  komut  767/1000  yon   -458 rota   -452 hata   -6  rota  3360 mm
   +5512 ms T        D/C/E/F  96   0  82  84  komut  794/1000  yon   -457 rota   -452 hata   -5  rota  3360 mm
   +5523 ms T        D/C/E/F  98   0  83  85  komut  757/1000  yon   -456 rota   -452 hata   -4  rota  3360 mm
   +5536 ms T        D/C/E/F  90   4  83  81  komut  773/1000  yon   -454 rota   -452 hata   -3  rota  3360 mm
   +5546 ms T        D/C/E/F  91  23  83  87  komut  840/1000  yon   -454 rota   -452 hata   -2  rota  3360 mm
   +5557 ms T        D/C/E/F  92  31  85  84  komut  854/1000  yon   -453 rota   -452 hata   -1  rota  3365 mm
   +5567 ms T        D/C/E/F  90  40  85  85  komut  891/1000  yon   -452 rota   -451 hata   -1  rota  3371 mm
   +5580 ms T        D/C/E/F  91  52  86  82  komut  945/1000  yon   -451 rota   -451 hata   -0  rota  3378 mm
   +5592 ms T        D/C/E/F  93  65  86  83  komut  995/ 964  yon   -451 rota   -451 hata   +0  rota  3387 mm
   +5603 ms T        D/C/E/F  92  74  86  87  komut 1000/ 920  yon   -450 rota   -451 hata   +1  rota  3393 mm
   +5613 ms T        D/C/E/F  92  82  87  86  komut 1000/ 897  yon   -450 rota   -451 hata   +1  rota  3401 mm
   +5623 ms T        D/C/E/F  91  86  84  87  komut 1000/ 947  yon   -449 rota   -450 hata   +1  rota  3407 mm
   +5634 ms T        D/C/E/F  89  87  79  84  komut 1000/ 909  yon   -449 rota   -450 hata   +1  rota  3414 mm
   +5645 ms T        D/C/E/F  93  87  73  85  komut 1000/ 910  yon   -449 rota   -450 hata   +1  rota  3423 mm
   +5656 ms T        D/C/E/F  91  88  72  84  komut 1000/ 907  yon   -449 rota   -450 hata   +1  rota  3433 mm
   +5666 ms T        D/C/E/F  91  90  69  86  komut 1000/ 894  yon   -449 rota   -450 hata   +1  rota  3440 mm
   +5678 ms T        D/C/E/F  91  88  68  85  komut 1000/ 900  yon   -449 rota   -450 hata   +1  rota  3447 mm
   +5690 ms T        D/C/E/F  93  88  68  85  komut 1000/ 924  yon   -449 rota   -450 hata   +1  rota  3456 mm
   +5701 ms T        D/C/E/F  89  88  69  86  komut 1000/ 928  yon   -450 rota   -450 hata   +0  rota  3465 mm
   +5712 ms T        D/C/E/F  93  88  73  86  komut 1000/ 949  yon   -450 rota   -450 hata   +0  rota  3473 mm
   +5723 ms T        D/C/E/F  94  90  75  83  komut 1000/ 950  yon   -450 rota   -450 hata   -0  rota  3480 mm
   +5733 ms T        D/C/E/F  94  88  78  84  komut  989/ 970  yon   -450 rota   -450 hata   -0  rota  3488 mm
   +5745 ms T        D/C/E/F  95  87  79  85  komut  977/ 982  yon   -451 rota   -451 hata   +0  rota  3496 mm
   +5756 ms T        D/C/E/F  96  86  82  85  komut  952/1000  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5767 ms T        D/C/E/F  94  85  84  85  komut  939/1000  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5779 ms T        D/C/E/F  95  84  85  85  komut  962/ 997  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5790 ms T        D/C/E/F  93  82  87  87  komut  977/ 982  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5801 ms T        D/C/E/F  95  74  86  85  komut  908/1000  yon   -451 rota   -451 hata   -1  rota  3496 mm
   +5812 ms T        D/C/E/F  94  73  83  84  komut  932/1000  yon   -451 rota   -451 hata   -1  rota  3496 mm
   +5824 ms T        D/C/E/F  95  72  81  81  komut  990/ 969  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5837 ms T        D/C/E/F  94  72  80  84  komut  966/ 993  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5849 ms T        D/C/E/F  93  72  80  81  komut  991/ 968  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5860 ms T        D/C/E/F  94  73  79  85  komut  995/ 964  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +5870 ms T        D/C/E/F  92  72  77  83  komut 1000/ 946  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +5882 ms T        D/C/E/F  92  74  78  84  komut 1000/ 949  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +5893 ms T        D/C/E/F  91  74  79  87  komut  985/ 974  yon   -450 rota   -451 hata   +1  rota  3496 mm
   +5904 ms T        D/C/E/F  89  72  77  84  komut  978/ 981  yon   -450 rota   -451 hata   +1  rota  3496 mm
   +5918 ms T        D/C/E/F  89  72  76  86  komut  973/ 986  yon   -450 rota   -451 hata   +1  rota  3496 mm
   +5929 ms T        D/C/E/F  88  71  76  86  komut  972/ 987  yon   -450 rota   -451 hata   +1  rota  3496 mm
   +5939 ms T        D/C/E/F  90  71  79  84  komut  919/1000  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +5964 ms T        D/C/E/F  90  75  70  85  komut  991/ 968  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +5974 ms T        D/C/E/F  92  77  58  87  komut 1000/ 857  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +5984 ms T        D/C/E/F  91  80  38  85  komut 1000/ 746  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +5995 ms T        D/C/E/F  92  83  20  86  komut 1000/ 667  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +6006 ms T        D/C/E/F  89  83   2  83  komut 1000/ 605  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +6017 ms T        D/C/E/F  86  85   0  85  komut 1000/ 619  yon   -450 rota   -451 hata   +0  rota  3496 mm
   +6028 ms T        D/C/E/F  92  89   0  85  komut 1000/ 611  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +6039 ms T        D/C/E/F  91  91  45  65  komut 1000/ 838  yon   -451 rota   -451 hata   -0  rota  3496 mm
   +6048 ms SAG_BAS  D/C/E/F  91  92  45  18  komut 1000/-1000  yon   -451 rota   -451 hata   -1  rota  3496 mm
   +6059 ms SAG      D/C/E/F  93  94  87   0  komut 1000/-1000  yon   -452 rota   -451 hata   -1  rota  3497 mm
   +6070 ms SAG      D/C/E/F  96  96  91   3  komut 1000/-1000  yon   -452 rota   -453 hata   +0  rota  3504 mm
   +6080 ms SAG      D/C/E/F  97  97  92  40  komut 1000/-1000  yon   -453 rota   -453 hata   -0  rota  3504 mm
   +6092 ms SAG      D/C/E/F  94  96  92  84  komut 1000/   0  yon   -454 rota   -454 hata   -0  rota  3506 mm
   +6102 ms SAG      D/C/E/F 100  99  98  91  komut 1000/   0  yon   -455 rota   -456 hata   +0  rota  3509 mm
   +6114 ms SAG      D/C/E/F  98  98  98  91  komut 1000/   0  yon   -457 rota   -457 hata   +0  rota  3512 mm
   +6124 ms SAG      D/C/E/F 100 100  99  90  komut 1000/   0  yon   -459 rota   -457 hata   -2  rota  3512 mm
   +6134 ms SAG      D/C/E/F  94  96  98  90  komut 1000/   0  yon   -460 rota   -459 hata   -1  rota  3514 mm
   +6144 ms SAG      D/C/E/F  98  99  97  92  komut 1000/   0  yon   -462 rota   -463 hata   +1  rota  3520 mm
   +6154 ms SAG      D/C/E/F 100  98  96  88  komut 1000/   0  yon   -464 rota   -464 hata   +0  rota  3520 mm
   +6165 ms SAG      D/C/E/F  96  95  94  85  komut 1000/   0  yon   -466 rota   -463 hata   -3  rota  3520 mm
   +6176 ms SAG      D/C/E/F  95  98  97  91  komut 1000/   0  yon   -468 rota   -466 hata   -2  rota  3524 mm
   +6186 ms SAG      D/C/E/F 100  98  95  86  komut 1000/   0  yon   -471 rota   -470 hata   -1  rota  3528 mm
   +6196 ms SAG      D/C/E/F  95  94  96  86  komut 1000/   0  yon   -473 rota   -474 hata   +1  rota  3533 mm
   +6206 ms SAG      D/C/E/F  96  94  97  91  komut 1000/   0  yon   -475 rota   -477 hata   +2  rota  3536 mm
   +6216 ms SAG      D/C/E/F 100  92  96  86  komut 1000/   0  yon   -478 rota   -481 hata   +3  rota  3540 mm
   +6226 ms SAG      D/C/E/F  91  88  96  87  komut 1000/   0  yon   -480 rota   -485 hata   +4  rota  3546 mm
   +6236 ms SAG      D/C/E/F  94  90  96  91  komut 1000/   0  yon   -483 rota   -487 hata   +4  rota  3548 mm
   +6246 ms SAG      D/C/E/F  96  88  94  85  komut 1000/   0  yon   -486 rota   -489 hata   +4  rota  3553 mm
   +6257 ms SAG      D/C/E/F  87  86  95  88  komut 1000/   0  yon   -488 rota   -491 hata   +3  rota  3558 mm
   +6267 ms SAG      D/C/E/F  91  86  94  85  komut 1000/   0  yon   -491 rota   -493 hata   +2  rota  3561 mm
   +6277 ms SAG      D/C/E/F  88  81  91  94  komut 1000/   0  yon   -493 rota   -494 hata   +0  rota  3565 mm
   +6287 ms SAG      D/C/E/F  96  82  93  85  komut 1000/   0  yon   -496 rota   -494 hata   -2  rota  3570 mm
   +6297 ms SAG      D/C/E/F  87  83  88  91  komut 1000/   0  yon   -498 rota   -495 hata   -3  rota  3573 mm
   +6307 ms SAG      D/C/E/F  93  81  88  89  komut 1000/   0  yon   -501 rota   -495 hata   -6  rota  3577 mm
   +6319 ms SAG      D/C/E/F  91  82  88  83  komut 1000/   0  yon   -504 rota   -495 hata   -9  rota  3582 mm
   +6329 ms SAG      D/C/E/F  90  80  87  58  komut 1000/   0  yon   -507 rota   -495 hata  -11  rota  3586 mm
   +6339 ms SAG      D/C/E/F  93  81  85  17  komut 1000/   0  yon   -509 rota   -496 hata  -14  rota  3589 mm
   +6349 ms SAG      D/C/E/F  91  81  86   0  komut 1000/   0  yon   -512 rota   -496 hata  -17  rota  3593 mm
   +6360 ms SAG      D/C/E/F  96  81  82   4  komut 1000/   0  yon   -516 rota   -496 hata  -20  rota  3597 mm
   +6370 ms SAG      D/C/E/F  90  81  83  46  komut 1000/   0  yon   -519 rota   -495 hata  -23  rota  3601 mm
   +6380 ms SAG      D/C/E/F  93  83  81  83  komut 1000/   0  yon   -522 rota   -495 hata  -27  rota  3605 mm
   +6391 ms SAG      D/C/E/F  93  83  76  87  komut 1000/   0  yon   -525 rota   -495 hata  -29  rota  3608 mm
   +6395 ms SAG      D/C/E/F  93  83  34  87  komut 1000/   0  yon   -526 rota   -498 hata  -29  rota  3607 mm
   +6405 ms SAG_BIT  D/C/E/F  92  85   0  88  komut    0/1000  yon   -529 rota   -502 hata  -28  rota  3606 mm
   +6415 ms T        D/C/E/F  89  80   0  87  komut    0/1000  yon   -532  (ROTADAN KOPUK)
   +6425 ms T        D/C/E/F  87  80  24  81  komut    0/1000  yon   -535  (ROTADAN KOPUK)
   +6435 ms T        D/C/E/F  90  80  65  88  komut    0/1000  yon   -537  (ROTADAN KOPUK)
   +6445 ms T        D/C/E/F  93  77  80  87  komut    0/1000  yon   -539  (ROTADAN KOPUK)
   +6457 ms T        D/C/E/F  93  57  81  88  komut  614/1000  yon   -540  (ROTADAN KOPUK)
   +6467 ms T        D/C/E/F  99  35  82  85  komut  660/1000  yon   -541  (ROTADAN KOPUK)
   +6477 ms T        D/C/E/F  92  30  83  87  komut  763/1000  yon   -540  (ROTADAN KOPUK)
   +6488 ms T        D/C/E/F  93  38  81  88  komut  901/1000  yon   -540  (ROTADAN KOPUK)
   +6498 ms T        D/C/E/F 100  49  83  80  komut  997/ 962  yon   -539  (ROTADAN KOPUK)
   +6510 ms T        D/C/E/F  95  66  81  87  komut 1000/ 900  yon   -538  (ROTADAN KOPUK)
   +6521 ms T        D/C/E/F  93  81  82  83  komut 1000/ 894  yon   -537  (ROTADAN KOPUK)
   +6531 ms T        D/C/E/F  95  83  76  84  komut 1000/ 898  yon   -537  (ROTADAN KOPUK)
   +6543 ms T        D/C/E/F  85  80  64  79  komut 1000/ 873  yon   -537  (ROTADAN KOPUK)
   +6554 ms T        D/C/E/F  85  81  56  77  komut 1000/ 815  yon   -537  (ROTADAN KOPUK)
   +6565 ms T        D/C/E/F 100  92  55  91  komut 1000/ 805  yon   -537  (ROTADAN KOPUK)
   +6576 ms T        D/C/E/F  95  89  40  77  komut 1000/ 734  yon   -537  (ROTADAN KOPUK)
   +6587 ms T        D/C/E/F  91  90  29  58  komut 1000/ 650  yon   -537  (ROTADAN KOPUK)
   +6598 ms T        D/C/E/F  95  91  12  53  komut 1000/ 559  yon   -537  (ROTADAN KOPUK)
   +6610 ms T        D/C/E/F  93  90   1  54  komut 1000/ 537  yon   -538  (ROTADAN KOPUK)
   +6622 ms T        D/C/E/F  90  91   1  72  komut 1000/ 605  yon   -538  (ROTADAN KOPUK)
   +6633 ms T        D/C/E/F  90  90   7  85  komut 1000/ 702  yon   -539  (ROTADAN KOPUK)
   +6645 ms T        D/C/E/F  92  91  49  84  komut 1000/ 903  yon   -540  (ROTADAN KOPUK)
   +6658 ms T        D/C/E/F  90  90  76  49  komut  991/ 968  yon   -540  (ROTADAN KOPUK)
   +6663 ms SAG_BAS  D/C/E/F  90  90  92  16  komut 1000/-1000  yon   -541  (ROTADAN KOPUK)
   +6673 ms SAG      D/C/E/F  90  89  91   0  komut 1000/-1000  yon   -541  (ROTADAN KOPUK)
   +6685 ms SAG      D/C/E/F  90  89  93  12  komut 1000/-1000  yon   -542  (ROTADAN KOPUK)
   +6695 ms SAG      D/C/E/F  91  91  93  47  komut 1000/-1000  yon   -543  (ROTADAN KOPUK)
   +6705 ms SAG      D/C/E/F  95  90  93  73  komut 1000/   0  yon   -544  (ROTADAN KOPUK)
   +6716 ms SAG      D/C/E/F  92  90  95  87  komut 1000/   0  yon   -546  (ROTADAN KOPUK)
   +6726 ms SAG      D/C/E/F  96  89  96  90  komut 1000/   0  yon   -548  (ROTADAN KOPUK)
   +6736 ms SAG      D/C/E/F  92  89  97  93  komut 1000/   0  yon   -550  (ROTADAN KOPUK)
   +6746 ms SAG      D/C/E/F  90  87  93  89  komut 1000/   0  yon   -552  (ROTADAN KOPUK)
   +6757 ms SAG      D/C/E/F  96  89  96  91  komut 1000/   0  yon   -555  (ROTADAN KOPUK)
   +6767 ms SAG      D/C/E/F  93  88  93  86  komut 1000/   0  yon   -557  (ROTADAN KOPUK)
   +6777 ms SAG      D/C/E/F  88  85  92  92  komut 1000/   0  yon   -560  (ROTADAN KOPUK)
   +6787 ms SAG      D/C/E/F  96  88  91  92  komut 1000/   0  yon   -562  (ROTADAN KOPUK)
   +6797 ms SAG      D/C/E/F  93  85  87  89  komut 1000/   0  yon   -565  (ROTADAN KOPUK)
   +6807 ms SAG      D/C/E/F  89  83  90  95  komut 1000/   0  yon   -567  (ROTADAN KOPUK)
   +6817 ms SAG      D/C/E/F  93  85  88  90  komut 1000/   0  yon   -570  (ROTADAN KOPUK)
   +6827 ms SAG      D/C/E/F  93  85  90  96  komut 1000/   0  yon   -573  (ROTADAN KOPUK)
   +6853 ms SAG      D/C/E/F  90  83  88  92  komut 1000/   0  yon   -576  (ROTADAN KOPUK)
   +6863 ms SAG      D/C/E/F  93  84  88  84  komut 1000/   0  yon   -583  (ROTADAN KOPUK)
   +6875 ms SAG      D/C/E/F  93  83  85  31  komut 1000/   0  yon   -586  (ROTADAN KOPUK)
   +6885 ms SAG      D/C/E/F  91  82  84   2  komut 1000/   0  yon   -589  (ROTADAN KOPUK)
   +6895 ms SAG      D/C/E/F  94  82  88   0  komut 1000/   0  yon   -592  (ROTADAN KOPUK)
   +6905 ms SAG      D/C/E/F  92  81  84   8  komut 1000/   0  yon   -595  (ROTADAN KOPUK)
   +6916 ms SAG      D/C/E/F  90  83  85  44  komut 1000/   0  yon   -598  (ROTADAN KOPUK)
   +6926 ms SAG      D/C/E/F  93  83  82  81  komut 1000/   0  yon   -602  (ROTADAN KOPUK)
   +6936 ms SAG      D/C/E/F  88  81  63  88  komut 1000/   0  yon   -604  (ROTADAN KOPUK)
   +6944 ms SAG      D/C/E/F  88  83  29  88  komut 1000/   0  yon   -607 rota   -643 hata  +36  rota  3520 mm
   +6954 ms SAG_BIT  D/C/E/F  87  80   1  87  komut  150/1000  yon   -610 rota   -640 hata  +30  rota  3516 mm
   +6964 ms T        D/C/E/F  87  78   0  85  komut  150/1000  yon   -613 rota   -638 hata  +25  rota  3513 mm
   +6974 ms T        D/C/E/F  87  81   8  82  komut  150/1000  yon   -616 rota   -636 hata  +20  rota  3509 mm
   +6984 ms T        D/C/E/F  86  78  42  85  komut  150/1000  yon   -618 rota   -634 hata  +15  rota  3505 mm
   +6995 ms T        D/C/E/F  88  80  74  84  komut  150/1000  yon   -620 rota   -632 hata  +12  rota  3500 mm
   +7008 ms T        D/C/E/F  94  60  85  86  komut  673/1000  yon   -621 rota   -631 hata   +9  rota  3495 mm
   +7018 ms T        D/C/E/F  95  52  88  86  komut  764/1000  yon   -621 rota   -630 hata   +9  rota  3490 mm
   +7028 ms T        D/C/E/F  95  52  88  85  komut  879/1000  yon   -621 rota   -630 hata   +9  rota  3485 mm
   +7039 ms T        D/C/E/F  93  62  86  85  komut  976/ 983  yon   -621 rota   -630 hata   +9  rota  3480 mm
   +7049 ms T        D/C/E/F  92  72  84  80  komut 1000/ 869  yon   -620 rota   -630 hata  +10  rota  3475 mm
   +7060 ms T        D/C/E/F  94  87  79  85  komut 1000/ 786  yon   -619 rota   -630 hata  +10  rota  3470 mm
   +7070 ms T        D/C/E/F  94  89  59  85  komut 1000/ 714  yon   -619 rota   -630 hata  +11  rota  3465 mm
   +7081 ms T        D/C/E/F  93  90  35  88  komut 1000/ 663  yon   -618 rota   -630 hata  +12  rota  3460 mm
   +7092 ms T        D/C/E/F  92  90  19  88  komut 1000/ 631  yon   -618 rota   -630 hata  +12  rota  3453 mm
   +7103 ms T        D/C/E/F  92  90   6  87  komut 1000/ 610  yon   -618 rota   -630 hata  +12  rota  3445 mm
   +7113 ms T        D/C/E/F  90  92   0  92  komut 1000/ 601  yon   -618 rota   -630 hata  +12  rota  3437 mm
   +7123 ms T        D/C/E/F  94  94   0  90  komut 1000/ 632  yon   -619 rota   -630 hata  +11  rota  3431 mm
   +7134 ms T        D/C/E/F  93  94   0  87  komut 1000/ 663  yon   -619 rota   -630 hata  +11  rota  3424 mm
   +7145 ms T        D/C/E/F  92  92   0  89  komut 1000/ 694  yon   -620 rota   -630 hata  +10  rota  3417 mm
   +7157 ms T        D/C/E/F  95  93   0  87  komut 1000/ 691  yon   -621 rota   -630 hata   +9  rota  3411 mm
   +7168 ms T        D/C/E/F  93  93   4  90  komut 1000/ 727  yon   -622 rota   -630 hata   +8  rota  3402 mm
   +7178 ms T        D/C/E/F  94  93  13  88  komut 1000/ 786  yon   -623 rota   -630 hata   +7  rota  3396 mm
   +7188 ms T        D/C/E/F  94  91  31  90  komut 1000/ 899  yon   -624 rota   -631 hata   +7  rota  3389 mm
   +7198 ms T        D/C/E/F  81  90  53  87  komut  939/1000  yon   -625 rota   -631 hata   +6  rota  3383 mm
   +7209 ms T        D/C/E/F  68  87  78  88  komut  772/1000  yon   -626 rota   -631 hata   +5  rota  3377 mm
   +7220 ms T        D/C/E/F  63  68  94  88  komut  624/1000  yon   -627 rota   -631 hata   +4  rota  3370 mm
   +7232 ms T        D/C/E/F  68   4  93  87  komut  380/1000  yon   -628 rota   -631 hata   +4  rota  3360 mm
   +7243 ms T        D/C/E/F  90   2  93  86  komut  560/1000  yon   -628 rota   -631 hata   +3  rota  3353 mm
   +7254 ms T        D/C/E/F  81  26  92  88  komut  724/1000  yon   -628 rota   -631 hata   +3  rota  3346 mm
   +7260 ms SOL_BAS  D/C/E/F  24  26  91  87  komut -1000/1000  yon   -628 rota   -630 hata   +2  rota  3343 mm
   +7270 ms SOL      D/C/E/F   0  76  87  85  komut -1000/1000  yon   -628 rota   -629 hata   +1  rota  3337 mm
   +7283 ms SOL      D/C/E/F   7  80  89  88  komut -1000/1000  yon   -628 rota   -629 hata   +1  rota  3336 mm
   +7295 ms SOL      D/C/E/F  44  80  88  88  komut -1000/1000  yon   -627 rota   -627 hata   +0  rota  3332 mm
   +7305 ms SOL      D/C/E/F  83  81  87  85  komut    0/1000  yon   -626 rota   -625 hata   -0  rota  3329 mm
   +7316 ms SOL      D/C/E/F 100  84  88  88  komut    0/1000  yon   -624 rota   -622 hata   -1  rota  3325 mm
   +7326 ms SOL      D/C/E/F  96  84  88  88  komut    0/1000  yon   -622 rota   -620 hata   -3  rota  3322 mm
   +7336 ms SOL      D/C/E/F  97  83  87  88  komut    0/1000  yon   -620 rota   -618 hata   -2  rota  3320 mm
   +7346 ms SOL      D/C/E/F  96  82  86  86  komut    0/1000  yon   -619 rota   -618 hata   -0  rota  3320 mm
   +7357 ms SOL      D/C/E/F  99  84  89  90  komut    0/1000  yon   -616 rota   -618 hata   +2  rota  3320 mm
   +7368 ms SOL      D/C/E/F  92  80  87  89  komut    0/1000  yon   -614 rota   -618 hata   +5  rota  3320 mm
   +7378 ms SOL      D/C/E/F  93  84  85  86  komut    0/1000  yon   -611 rota   -613 hata   +2  rota  3316 mm
   +7390 ms SOL      D/C/E/F 100  84  88  90  komut    0/1000  yon   -608 rota   -608 hata   -0  rota  3312 mm
   +7401 ms SOL      D/C/E/F  93  80  87  88  komut    0/1000  yon   -606 rota   -608 hata   +3  rota  3312 mm
   +7411 ms SOL      D/C/E/F  93  85  86  84  komut    0/1000  yon   -603 rota   -608 hata   +4  rota  3312 mm
   +7421 ms SOL      D/C/E/F  92  85  86  88  komut    0/1000  yon   -601 rota   -601 hata   +0  rota  3308 mm
   +7431 ms SOL      D/C/E/F  91  83  84  83  komut    0/1000  yon   -598 rota   -594 hata   -4  rota  3304 mm
   +7442 ms SOL      D/C/E/F  96  88  85  88  komut    0/1000  yon   -595 rota   -595 hata   -0  rota  3304 mm
   +7452 ms SOL      D/C/E/F  89  88  85  86  komut    0/1000  yon   -592 rota   -592 hata   -0  rota  3303 mm
   +7463 ms SOL      D/C/E/F  69  91  86  89  komut    0/1000  yon   -589 rota   -587 hata   -3  rota  3300 mm
   +7474 ms SOL      D/C/E/F  33  91  86  87  komut    0/1000  yon   -586 rota   -580 hata   -7  rota  3296 mm
   +7484 ms SOL      D/C/E/F   4  91  87  86  komut    0/1000  yon   -583 rota   -579 hata   -4  rota  3296 mm
   +7494 ms SOL      D/C/E/F   0  92  87  87  komut    0/1000  yon   -581 rota   -580 hata   -1  rota  3296 mm
   +7504 ms SOL      D/C/E/F  12  91  89  86  komut    0/1000  yon   -577 rota   -580 hata   +2  rota  3296 mm
   +7514 ms SOL      D/C/E/F  56  92  90  85  komut    0/1000  yon   -575 rota   -580 hata   +5  rota  3296 mm
   +7524 ms SOL      D/C/E/F  89  87  91  83  komut    0/1000  yon   -572 rota   -574 hata   +3  rota  3293 mm
   +7534 ms SOL      D/C/E/F  96  61  91  84  komut    0/1000  yon   -569 rota   -568 hata   -1  rota  3289 mm
   +7539 ms SOL      D/C/E/F  97  27  92  84  komut    0/1000  yon   -568 rota   -566 hata   -2  rota  3288 mm
   +7549 ms SOL_BIT  D/C/E/F  97   2  91  83  komut 1000/ 150  yon   -564 rota   -566 hata   +2  rota  3288 mm
   +7560 ms T        D/C/E/F  96   1  91  82  komut 1000/ 150  yon   -561 rota   -564 hata   +3  rota  3287 mm
   +7570 ms T        D/C/E/F  95  30  90  82  komut 1000/ 150  yon   -558 rota   -559 hata   +1  rota  3284 mm
   +7581 ms T        D/C/E/F  98  71  89  80  komut 1000/ 150  yon   -556 rota   -554 hata   -2  rota  3280 mm
   +7591 ms T        D/C/E/F  97  91  81  84  komut 1000/ 150  yon   -554 rota   -554 hata   +0  rota  3280 mm
   +7604 ms T        D/C/E/F  98  93  44  86  komut 1000/ 594  yon   -553 rota   -554 hata   +1  rota  3280 mm
   +7615 ms T        D/C/E/F  96  92  40  87  komut 1000/ 722  yon   -553 rota   -554 hata   +1  rota  3280 mm
   +7626 ms T        D/C/E/F  93  91  46  86  komut 1000/ 867  yon   -553 rota   -554 hata   +1  rota  3280 mm
   +7637 ms T        D/C/E/F  97  91  63  87  komut  962/ 997  yon   -554 rota   -554 hata   +0  rota  3280 mm
   +7647 ms T        D/C/E/F  92  88  80  86  komut  858/1000  yon   -555 rota   -554 hata   -0  rota  3280 mm
   +7658 ms T        D/C/E/F  91  79  89  85  komut  768/1000  yon   -555 rota   -554 hata   -1  rota  3280 mm
   +7670 ms T        D/C/E/F  93  60  91  86  komut  678/1000  yon   -556 rota   -554 hata   -2  rota  3280 mm
   +7681 ms T        D/C/E/F  94  30  94  84  komut  576/1000  yon   -557 rota   -554 hata   -3  rota  3280 mm
   +7691 ms T        D/C/E/F  97   0  95  84  komut  504/1000  yon   -557 rota   -554 hata   -3  rota  3280 mm
   +7702 ms T        D/C/E/F  99   0  93  82  komut  604/1000  yon   -557 rota   -554 hata   -3  rota  3280 mm
   +7713 ms T        D/C/E/F  97   3  93  83  komut  631/1000  yon   -557 rota   -554 hata   -3  rota  3280 mm
   +7724 ms T        D/C/E/F  98   8  91  82  komut  679/1000  yon   -557 rota   -554 hata   -3  rota  3280 mm
   +7751 ms T        D/C/E/F  98  20  90  85  komut  794/1000  yon   -556 rota   -554 hata   -2  rota  3280 mm
   +7762 ms T        D/C/E/F  94  21  90  86  komut  795/1000  yon   -555 rota   -554 hata   -0  rota  3280 mm
   +7773 ms T        D/C/E/F  95  21  88  86  komut  822/1000  yon   -554 rota   -554 hata   +0  rota  3280 mm
   +7783 ms T        D/C/E/F  96  19  87  86  komut  808/1000  yon   -553 rota   -554 hata   +1  rota  3280 mm
   +7795 ms T        D/C/E/F  96  16  88  87  komut  793/1000  yon   -552 rota   -554 hata   +2  rota  3280 mm
   +7805 ms T        D/C/E/F  96  12  87  87  komut  794/1000  yon   -551 rota   -554 hata   +3  rota  3280 mm
   +7816 ms T        D/C/E/F  96   7  85  86  komut  768/1000  yon   -550 rota   -549 hata   -1  rota  3275 mm
   +7827 ms T        D/C/E/F  94   2  86  85  komut  728/1000  yon   -549 rota   -546 hata   -3  rota  3272 mm
   +7837 ms T        D/C/E/F  96   0  87  87  komut  694/1000  yon   -548 rota   -546 hata   -2  rota  3272 mm
   +7848 ms T        D/C/E/F  96   0  86  87  komut  705/1000  yon   -547 rota   -546 hata   -1  rota  3272 mm
   +7860 ms T        D/C/E/F  96   0  87  86  komut  696/1000  yon   -546 rota   -546 hata   -1  rota  3272 mm
   +7871 ms T        D/C/E/F  97   0  86  85  komut  696/1000  yon   -546 rota   -545 hata   -1  rota  3270 mm
   +7881 ms T        D/C/E/F  97   0  85  86  komut  695/1000  yon   -545 rota   -541 hata   -4  rota  3261 mm
   +7892 ms T        D/C/E/F  92   0  85  86  komut  708/1000  yon   -544 rota   -540 hata   -4  rota  3254 mm
   +7903 ms T        D/C/E/F  52   0  83  77  komut  659/1000  yon   -544 rota   -540 hata   -4  rota  3247 mm
   +7908 ms SOL_BAS  D/C/E/F   6   4  83  77  komut -1000/1000  yon   -543 rota   -540 hata   -3  rota  3244 mm
   +7913 ms SOL_BIT  D/C/E/F   6   4  72  25  komut  960/ 960  yon   -543 rota   -540 hata   -3  rota  3241 mm
   +7925 ms T        D/C/E/F  45   0  23   0  komut 1000/ 928  yon   -542 rota   -540 hata   -2  rota  3234 mm
   +7935 ms T        D/C/E/F  87   0   0  33  komut 1000/ 721  yon   -542 rota   -540 hata   -2  rota  3227 mm
   +7945 ms T        D/C/E/F  93   4  27  78  komut  955/1000  yon   -541 rota   -540 hata   -1  rota  3221 mm
   +7957 ms T        D/C/E/F  95  43  76  82  komut  887/1000  yon   -540 rota   -540 hata   -0  rota  3211 mm
   +7968 ms T        D/C/E/F  95  55  83  82  komut  931/1000  yon   -540 rota   -540 hata   +0  rota  3204 mm
   +7978 ms T        D/C/E/F  92  57  79  79  komut  991/ 968  yon   -539 rota   -540 hata   +0  rota  3198 mm
   +7990 ms T        D/C/E/F  84  61  80  76  komut  979/ 980  yon   -539 rota   -540 hata   +1  rota  3190 mm
   +8001 ms T        D/C/E/F  92  68  82  82  komut  966/ 993  yon   -538 rota   -540 hata   +1  rota  3180 mm
   +8011 ms T        D/C/E/F  92  80  83  84  komut 1000/ 924  yon   -538 rota   -540 hata   +2  rota  3173 mm
   +8023 ms T        D/C/E/F  94  85  82  85  komut 1000/ 947  yon   -538 rota   -540 hata   +2  rota  3166 mm
   +8034 ms T        D/C/E/F  91  86  79  84  komut 1000/ 925  yon   -538 rota   -540 hata   +2  rota  3160 mm
   +8045 ms T        D/C/E/F  93  87  72  84  komut 1000/ 908  yon   -538 rota   -540 hata   +2  rota  3152 mm
   +8057 ms T        D/C/E/F  92  88  70  84  komut 1000/ 905  yon   -538 rota   -540 hata   +2  rota  3140 mm
   +8069 ms T        D/C/E/F  92  88  68  82  komut 1000/ 906  yon   -538 rota   -540 hata   +2  rota  3133 mm
   +8080 ms T        D/C/E/F  91  88  65  83  komut 1000/ 898  yon   -538 rota   -540 hata   +2  rota  3125 mm
   +8090 ms T        D/C/E/F  91  89  65  84  komut 1000/ 900  yon   -538 rota   -540 hata   +2  rota  3115 mm
   +8101 ms T        D/C/E/F  94  89  65  84  komut 1000/ 912  yon   -538 rota   -540 hata   +1  rota  3106 mm
   +8113 ms T        D/C/E/F  94  89  66  83  komut 1000/ 923  yon   -539 rota   -540 hata   +1  rota  3099 mm
   +8125 ms T        D/C/E/F  92  88  67  84  komut 1000/ 932  yon   -539 rota   -540 hata   +1  rota  3091 mm
   +8135 ms T        D/C/E/F  91  89  70  82  komut 1000/ 950  yon   -539 rota   -540 hata   +1  rota  3084 mm
   +8145 ms T        D/C/E/F  93  89  73  85  komut 1000/ 952  yon   -540 rota   -540 hata   +0  rota  3076 mm
   +8155 ms T        D/C/E/F  94  89  76  84  komut  986/ 973  yon   -540 rota   -540 hata   +0  rota  3069 mm
   +8167 ms T        D/C/E/F  92  89  77  82  komut  992/ 967  yon   -540 rota   -540 hata   -0  rota  3057 mm
   +8178 ms T        D/C/E/F  93  88  80  85  komut  982/ 977  yon   -541 rota   -540 hata   -0  rota  3050 mm
   +8189 ms T        D/C/E/F  93  85  81  83  komut  940/1000  yon   -541 rota   -540 hata   -1  rota  3042 mm
   +8199 ms T        D/C/E/F  93  85  83  85  komut  959/1000  yon   -541 rota   -540 hata   -1  rota  3035 mm
   +8211 ms T        D/C/E/F  95  83  84  84  komut  969/ 990  yon   -541 rota   -540 hata   -1  rota  3025 mm
   +8222 ms T        D/C/E/F  96  83  83  83  komut  980/ 979  yon   -541 rota   -540 hata   -1  rota  3014 mm
   +8233 ms T        D/C/E/F  95  82  81  84  komut  977/ 982  yon   -541 rota   -540 hata   -1  rota  3006 mm
   +8243 ms T        D/C/E/F  93  82  81  84  komut  976/ 983  yon   -541 rota   -540 hata   -1  rota  2999 mm
   +8253 ms T        D/C/E/F  96  82  80  85  komut  978/ 981  yon   -541 rota   -540 hata   -1  rota  2991 mm
   +8265 ms T        D/C/E/F  95  82  80  85  komut  990/ 969  yon   -541 rota   -540 hata   -1  rota  2983 mm
   +8275 ms T        D/C/E/F  94  83  76  85  komut 1000/ 929  yon   -541 rota   -540 hata   -1  rota  2974 mm
   +8285 ms T        D/C/E/F  95  81  76  84  komut  970/ 989  yon   -541 rota   -540 hata   -1  rota  2966 mm
   +8295 ms T        D/C/E/F  95  81  72  85  komut 1000/ 919  yon   -541 rota   -540 hata   -1  rota  2959 mm
   +8305 ms T        D/C/E/F  94  82  72  85  komut 1000/ 930  yon   -541 rota   -540 hata   -1  rota  2951 mm
   +8317 ms T        D/C/E/F  95  81  70  87  komut 1000/ 940  yon   -541 rota   -540 hata   -1  rota  2941 mm
   +8328 ms T        D/C/E/F  95  81  72  86  komut  998/ 961  yon   -541 rota   -540 hata   -1  rota  2934 mm
   +8338 ms T        D/C/E/F  95  81  74  84  komut  987/ 972  yon   -541 rota   -540 hata   -2  rota  2926 mm
   +8349 ms T        D/C/E/F  93  78  75  85  komut  950/1000  yon   -541 rota   -540 hata   -2  rota  2918 mm
   +8361 ms T        D/C/E/F  97  79  77  84  komut  963/ 996  yon   -541 rota   -540 hata   -2  rota  2908 mm
   +8371 ms T        D/C/E/F  96  79  72  84  komut 1000/ 951  yon   -542 rota   -540 hata   -2  rota  2899 mm
   +8383 ms T        D/C/E/F  95  78  63  71  komut 1000/ 852  yon   -542 rota   -540 hata   -2  rota  2891 mm
   +8395 ms T        D/C/E/F  95  79  44  57  komut 1000/ 711  yon   -542 rota   -540 hata   -2  rota  2884 mm
   +8408 ms T        D/C/E/F  91  83  21  69  komut 1000/ 624  yon   -542 rota   -540 hata   -2  rota  2872 mm
   +8419 ms T        D/C/E/F  92  86   0  85  komut 1000/ 584  yon   -542 rota   -540 hata   -2  rota  2865 mm
   +8430 ms T        D/C/E/F  95  85  11  85  komut 1000/ 717  yon   -542 rota   -540 hata   -3  rota  2857 mm
   +8442 ms T        D/C/E/F  94  86  41  86  komut 1000/ 892  yon   -543 rota   -540 hata   -3  rota  2845 mm
   +8455 ms SAG_BAS  D/C/E/F  91  87  77   8  komut 1000/-1000  yon   -543 rota   -540 hata   -3  rota  2838 mm
   +8466 ms SAG      D/C/E/F  93  92  86   0  komut 1000/-1000  yon   -544 rota   -540 hata   -4  rota  2827 mm
   +8476 ms SAG      D/C/E/F  95  90  86  30  komut 1000/-1000  yon   -544 rota   -540 hata   -4  rota  2821 mm
   +8486 ms SAG      D/C/E/F  93  92  86  67  komut 1000/-1000  yon   -545 rota   -540 hata   -5  rota  2817 mm
   +8496 ms SAG      D/C/E/F  95  95  89  81  komut 1000/   0  yon   -546 rota   -540 hata   -6  rota  2813 mm
   +8506 ms SAG      D/C/E/F  92  97  92  85  komut 1000/   0  yon   -547 rota   -540 hata   -7  rota  2809 mm
   +8517 ms SAG      D/C/E/F  69  99  93  87  komut 1000/   0  yon   -549 rota   -540 hata   -9  rota  2805 mm
   +8527 ms SAG      D/C/E/F  86  97  96  89  komut 1000/   0  yon   -550 rota   -540 hata  -10  rota  2800 mm
   +8538 ms SAG      D/C/E/F  94  76  97  88  komut 1000/   0  yon   -553 rota   -540 hata  -13  rota  2796 mm
   +8549 ms SAG      D/C/E/F  95  71  87  83  komut 1000/   0  yon   -555 rota   -540 hata  -15  rota  2792 mm
   +8559 ms SAG      D/C/E/F  96  86  75  74  komut 1000/   0  yon   -557 rota   -540 hata  -17  rota  2789 mm
   +8569 ms SAG      D/C/E/F  91  97  73  77  komut 1000/   0  yon   -560 rota   -540 hata  -20  rota  2784 mm
   +8580 ms SAG      D/C/E/F  97  97  72  65  komut 1000/   0  yon   -562 rota   -540 hata  -23  rota  2778 mm
   +8605 ms SAG      D/C/E/F  94  97  80  69  komut 1000/   0  yon   -565 rota   -540 hata  -25  rota  2774 mm
   +8616 ms SAG      D/C/E/F  93  97  96  80  komut 1000/   0  yon   -572 rota   -540 hata  -32  rota  2764 mm
   +8627 ms SAG      D/C/E/F  94  98  97  86  komut 1000/   0  yon   -575 rota   -541 hata  -34  rota  2750 mm
   +8637 ms SAG      D/C/E/F  98  97  94  88  komut 1000/   0  yon   -577 rota   -545 hata  -32  rota  2732 mm
   +8647 ms SAG      D/C/E/F  90  96  90  91  komut 1000/   0  yon   -580 rota   -551 hata  -29  rota  2694 mm
   +8658 ms SAG      D/C/E/F  96  96  81  82  komut 1000/   0  yon   -583  (ROTADAN KOPUK)
   +8668 ms SAG      D/C/E/F  93  94  72  69  komut 1000/   0  yon   -586  (ROTADAN KOPUK)
   +8678 ms SAG      D/C/E/F  96  93  69  36  komut 1000/   0  yon   -589  (ROTADAN KOPUK)
   +8688 ms SAG      D/C/E/F  91  91  75   5  komut 1000/   0  yon   -592  (ROTADAN KOPUK)
   +8699 ms SAG      D/C/E/F  96  90  87   0  komut 1000/   0  yon   -595  (ROTADAN KOPUK)
   +8709 ms SAG      D/C/E/F  91  90  91  14  komut 1000/   0  yon   -598  (ROTADAN KOPUK)
   +8719 ms SAG      D/C/E/F  95  86  90  57  komut 1000/   0  yon   -601  (ROTADAN KOPUK)
   +8729 ms SAG      D/C/E/F  94  86  89  90  komut 1000/   0  yon   -604  (ROTADAN KOPUK)
   +8739 ms SAG      D/C/E/F  92  72  62  91  komut 1000/   0  yon   -607  (ROTADAN KOPUK)
   +8748 ms SAG      D/C/E/F  93  72  22  90  komut 1000/   0  yon   -609  (ROTADAN KOPUK)
   +8758 ms SAG_BIT  D/C/E/F  90  54   0  86  komut  150/1000  yon   -613 rota   -614 hata   +1  rota  2305 mm
   +8768 ms T        D/C/E/F  91  59   1  85  komut  150/1000  yon   -616 rota   -616 hata   +0  rota  2310 mm
   +8780 ms T        D/C/E/F  90  78  33  85  komut  150/1000  yon   -619 rota   -619 hata   -0  rota  2315 mm
   +8790 ms T        D/C/E/F  92  75  72  85  komut  150/1000  yon   -622 rota   -621 hata   -0  rota  2320 mm
   +8800 ms T        D/C/E/F  94  59  82  87  komut  150/1000  yon   -624 rota   -624 hata   -0  rota  2325 mm
   +8811 ms T        D/C/E/F  97  38  84  87  komut  561/1000  yon   -624 rota   -624 hata   +0  rota  2328 mm
   +8822 ms T        D/C/E/F  97  29  85  89  komut  612/1000  yon   -625 rota   -625 hata   +0  rota  2328 mm
   +8833 ms T        D/C/E/F 100  28  82  84  komut  766/1000  yon   -624 rota   -625 hata   +0  rota  2328 mm
   +8844 ms T        D/C/E/F  99  34  84  86  komut  897/1000  yon   -624 rota   -624 hata   +1  rota  2328 mm
   +8854 ms T        D/C/E/F 100  52  82  83  komut 1000/ 940  yon   -623 rota   -624 hata   +2  rota  2328 mm
   +8866 ms T        D/C/E/F  98  81  81  83  komut 1000/ 793  yon   -622 rota   -625 hata   +4  rota  2331 mm
   +8876 ms T        D/C/E/F  96  84  73  86  komut 1000/ 806  yon   -621 rota   -627 hata   +6  rota  2336 mm
   +8886 ms T        D/C/E/F  96  84  57  88  komut 1000/ 790  yon   -620 rota   -627 hata   +7  rota  2340 mm
   +8896 ms T        D/C/E/F  90  84  32  88  komut 1000/ 684  yon   -620 rota   -629 hata   +8  rota  2346 mm
   +8907 ms T        D/C/E/F  91  86  19  92  komut 1000/ 661  yon   -620 rota   -629 hata   +9  rota  2352 mm
   +8919 ms T        D/C/E/F  94  84   1  90  komut 1000/ 608  yon   -620 rota   -630 hata   +9  rota  2358 mm
   +8931 ms T        D/C/E/F  96  81   0  88  komut 1000/ 656  yon   -620 rota   -630 hata   +9  rota  2368 mm
   +8941 ms T        D/C/E/F  93  76   0  89  komut 1000/ 721  yon   -621 rota   -630 hata   +9  rota  2375 mm
   +8951 ms T        D/C/E/F  92  75   0  87  komut 1000/ 734  yon   -621 rota   -630 hata   +9  rota  2381 mm
   +8963 ms T        D/C/E/F  96  75   0  89  komut 1000/ 762  yon   -622 rota   -630 hata   +8  rota  2388 mm
   +8974 ms T        D/C/E/F  93  78   0  90  komut 1000/ 760  yon   -623 rota   -630 hata   +7  rota  2396 mm
   +8985 ms T        D/C/E/F  97  83   0  88  komut 1000/ 744  yon   -624 rota   -630 hata   +6  rota  2405 mm
   +8996 ms T        D/C/E/F  94  86   6  89  komut 1000/ 763  yon   -625 rota   -630 hata   +5  rota  2412 mm
   +9007 ms T        D/C/E/F  95  92  14  88  komut 1000/ 782  yon   -626 rota   -630 hata   +4  rota  2418 mm
   +9020 ms T        D/C/E/F  95  90  23  87  komut 1000/ 833  yon   -627 rota   -630 hata   +3  rota  2426 mm
   +9030 ms T        D/C/E/F  95  91  32  88  komut 1000/ 902  yon   -628 rota   -630 hata   +2  rota  2434 mm
   +9040 ms T        D/C/E/F  95  88  38  88  komut 1000/ 924  yon   -629 rota   -630 hata   +1  rota  2441 mm
   +9050 ms T        D/C/E/F  93  87  48  70  komut 1000/ 914  yon   -630 rota   -630 hata   -0  rota  2448 mm
   +9062 ms T        D/C/E/F  95  87  63  64  komut 1000/ 916  yon   -631 rota   -630 hata   -1  rota  2456 mm
   +9072 ms T        D/C/E/F  94  86  59  61  komut 1000/ 883  yon   -632 rota   -630 hata   -2  rota  2463 mm
   +9083 ms T        D/C/E/F  91  87  51  62  komut 1000/ 829  yon   -632 rota   -630 hata   -2  rota  2471 mm
   +9096 ms T        D/C/E/F  93  89  41  75  komut 1000/ 780  yon   -633 rota   -630 hata   -3  rota  2480 mm
   +9107 ms T        D/C/E/F  96  90  25  85  komut 1000/ 734  yon   -633 rota   -630 hata   -3  rota  2488 mm
   +9118 ms T        D/C/E/F  93  89   6  83  komut 1000/ 649  yon   -634 rota   -630 hata   -4  rota  2494 mm
   +9128 ms T        D/C/E/F  92  89   0  84  komut 1000/ 616  yon   -634 rota   -630 hata   -4  rota  2501 mm
   +9139 ms T        D/C/E/F  93  90  27  73  komut 1000/ 746  yon   -635 rota   -631 hata   -4  rota  2510 mm
   +9148 ms SAG_BAS  D/C/E/F  95  89  27  27  komut 1000/-1000  yon   -635 rota   -631 hata   -4  rota  2515 mm
   +9158 ms SAG      D/C/E/F  89  86  86   0  komut 1000/-1000  yon   -636 rota   -633 hata   -3  rota  2524 mm
   +9168 ms SAG      D/C/E/F  89  82  91  11  komut 1000/-1000  yon   -637 rota   -635 hata   -1  rota  2531 mm
   +9178 ms SAG      D/C/E/F  86  83  90  58  komut 1000/-1000  yon   -637 rota   -638 hata   +0  rota  2537 mm
   +9188 ms SAG      D/C/E/F  75  85  91  84  komut 1000/-1000  yon   -638 rota   -640 hata   +1  rota  2542 mm
   +9198 ms SAG      D/C/E/F  62  86  90  87  komut 1000/   0  yon   -640 rota   -641 hata   +2  rota  2546 mm
   +9209 ms SAG      D/C/E/F  69  86  92  90  komut 1000/   0  yon   -641 rota   -643 hata   +2  rota  2549 mm
   +9220 ms SAG      D/C/E/F  89  86  94  92  komut 1000/   0  yon   -643 rota   -645 hata   +2  rota  2552 mm
   +9230 ms SAG      D/C/E/F  92  85  92  90  komut 1000/   0  yon   -645 rota   -647 hata   +2  rota  2557 mm
   +9241 ms SAG      D/C/E/F  98  88  90  93  komut 1000/   0  yon   -647 rota   -650 hata   +3  rota  2561 mm
   +9252 ms SAG      D/C/E/F  89  87  86  99  komut 1000/   0  yon   -649 rota   -652 hata   +3  rota  2565 mm
   +9263 ms SAG      D/C/E/F  99  88  88  88  komut 1000/   0  yon   -652 rota   -656 hata   +3  rota  2571 mm
   +9274 ms SAG      D/C/E/F  94  86  86  92  komut 1000/   0  yon   -655 rota   -658 hata   +3  rota  2575 mm
   +9284 ms SAG      D/C/E/F  91  86  88  96  komut 1000/   0  yon   -657 rota   -661 hata   +3  rota  2579 mm
   +9294 ms SAG      D/C/E/F 100  88  84  88  komut 1000/   0  yon   -660 rota   -663 hata   +3  rota  2583 mm
   +9304 ms SAG      D/C/E/F  94  85  86  90  komut 1000/   0  yon   -662 rota   -665 hata   +3  rota  2588 mm
   +9315 ms SAG      D/C/E/F  93  86  87  97  komut 1000/   0  yon   -665 rota   -668 hata   +2  rota  2591 mm
   +9325 ms SAG      D/C/E/F  97  86  86  93  komut 1000/   0  yon   -668 rota   -670 hata   +2  rota  2595 mm
   +9335 ms SAG      D/C/E/F  91  85  89  97  komut 1000/   0  yon   -671 rota   -673 hata   +2  rota  2599 mm
   +9345 ms SAG      D/C/E/F  95  88  84  91  komut 1000/   0  yon   -673 rota   -675 hata   +1  rota  2603 mm
   +9355 ms SAG      D/C/E/F  92  86  85  92  komut 1000/   0  yon   -676 rota   -677 hata   +1  rota  2607 mm
   +9367 ms SAG      D/C/E/F  97  87  86  92  komut 1000/   0  yon   -679 rota   -679 hata   -0  rota  2611 mm
   +9377 ms SAG      D/C/E/F  94  86  85  84  komut 1000/   0  yon   -682 rota   -681 hata   -1  rota  2615 mm
   +9387 ms SAG      D/C/E/F  96  86  86  28  komut 1000/   0  yon   -685 rota   -684 hata   -2  rota  2618 mm
   +9397 ms SAG      D/C/E/F  94  86  87   0  komut 1000/   0  yon   -688 rota   -686 hata   -2  rota  2623 mm
   +9407 ms SAG      D/C/E/F  94  88  86   9  komut 1000/   0  yon   -691 rota   -689 hata   -2  rota  2630 mm
   +9417 ms SAG      D/C/E/F  95  88  88  53  komut 1000/   0  yon   -694 rota   -693 hata   -1  rota  2636 mm
   +9427 ms SAG      D/C/E/F  92  90  88  89  komut 1000/   0  yon   -697 rota   -697 hata   -0  rota  2642 mm
   +9438 ms SAG      D/C/E/F  94  90  86  89  komut 1000/   0  yon   -700 rota   -700 hata   -1  rota  2648 mm
   +9448 ms SAG      D/C/E/F  93  92  55  90  komut 1000/   0  yon   -704 rota   -703 hata   -0  rota  2654 mm
   +9450 ms SAG      D/C/E/F  93  92  55  90  komut 1000/   0  yon   -704 rota   -703 hata   -0  rota  2654 mm
   +9460 ms SAG_BIT  D/C/E/F  92  93  10  89  komut  150/1000  yon   -708 rota   -708 hata   -0  rota  2662 mm
   +9470 ms T        D/C/E/F  90  91   0  89  komut  150/1000  yon   -711 rota   -710 hata   -1  rota  2667 mm
   +9493 ms T        D/C/E/F  90  89  33  86  komut  150/1000  yon   -712 rota   -711 hata   -1  rota  2669 mm
   +9503 ms T        D/C/E/F  92  65  90  88  komut  150/1000  yon   -718 rota   -718 hata   -0  rota  2689 mm
   +9513 ms T        D/C/E/F  96  65  94  85  komut  631/1000  yon   -719 rota   -718 hata   -1  rota  2693 mm
   +9525 ms T        D/C/E/F  95  33  96  90  komut  564/1000  yon   -719 rota   -719 hata   -0  rota  2699 mm
   +9535 ms T        D/C/E/F  96  30  96  86  komut  672/1000  yon   -719 rota   -719 hata   +0  rota  2704 mm
   +9545 ms T        D/C/E/F  94  33  96  88  komut  769/1000  yon   -719 rota   -720 hata   +1  rota  2707 mm
   +9555 ms T        D/C/E/F  98  42  94  86  komut  866/1000  yon   -718 rota   -720 hata   +2  rota  2713 mm
   +9566 ms T        D/C/E/F 100  61  94  85  komut  986/ 973  yon   -717 rota   -720 hata   +2  rota  2717 mm
   +9578 ms T        D/C/E/F  93  79  92  87  komut 1000/ 880  yon   -716 rota   -720 hata   +3  rota  2722 mm
   +9590 ms T        D/C/E/F  97  88  91  87  komut 1000/ 847  yon   -716 rota   -720 hata   +4  rota  2730 mm
   +9601 ms T        D/C/E/F  93  91  88  82  komut 1000/ 958  yon   -715 rota   -720 hata   +5  rota  2736 mm
   +9612 ms T        D/C/E/F  93  89  85  85  komut  990/ 969  yon   -715 rota   -720 hata   +5  rota  2743 mm
   +9622 ms T        D/C/E/F  95  90  79  90  komut 1000/ 915  yon   -715 rota   -720 hata   +5  rota  2751 mm
   +9633 ms T        D/C/E/F  94  90  68  88  komut 1000/ 857  yon   -715 rota   -720 hata   +5  rota  2758 mm
   +9644 ms T        D/C/E/F  95  89  55  89  komut 1000/ 828  yon   -715 rota   -720 hata   +5  rota  2766 mm
   +9655 ms T        D/C/E/F  95  90  47  87  komut 1000/ 781  yon   -715 rota   -720 hata   +5  rota  2773 mm
   +9666 ms T        D/C/E/F  95  90  42  88  komut 1000/ 797  yon   -715 rota   -720 hata   +5  rota  2779 mm
   +9677 ms T        D/C/E/F  95  88  38  86  komut 1000/ 809  yon   -716 rota   -720 hata   +4  rota  2786 mm
   +9688 ms T        D/C/E/F  93  86  37  86  komut 1000/ 824  yon   -716 rota   -720 hata   +4  rota  2795 mm
   +9700 ms T        D/C/E/F  93  85  33  88  komut 1000/ 804  yon   -717 rota   -720 hata   +3  rota  2803 mm
   +9711 ms T        D/C/E/F  95  84  29  86  komut 1000/ 791  yon   -717 rota   -720 hata   +3  rota  2811 mm
   +9722 ms T        D/C/E/F  94  84  26  89  komut 1000/ 776  yon   -717 rota   -720 hata   +2  rota  2819 mm
   +9733 ms T        D/C/E/F  95  82  22  88  komut 1000/ 788  yon   -718 rota   -720 hata   +2  rota  2827 mm
   +9744 ms T        D/C/E/F  95  81  10  86  komut 1000/ 746  yon   -719 rota   -720 hata   +1  rota  2835 mm
   +9755 ms T        D/C/E/F  94  81   4  87  komut 1000/ 718  yon   -719 rota   -720 hata   +1  rota  2906 mm
   +9766 ms T        D/C/E/F  93  81   0  86  komut 1000/ 701  yon   -720 rota   -720 hata   -0  rota  3062 mm
   +9776 ms T        D/C/E/F  93  80   0  85  komut 1000/ 714  yon   -721 rota   -720 hata   -1  rota  3201 mm
   +9787 ms T        D/C/E/F  93  80   1  84  komut 1000/ 732  yon   -721 rota   -720 hata   -2  rota  3210 mm
   +9798 ms T        D/C/E/F  91  80  14  83  komut 1000/ 782  yon   -722 rota   -720 hata   -2  rota  3217 mm
   +9809 ms T        D/C/E/F  94  80  32  79  komut 1000/ 895  yon   -723 rota   -720 hata   -3  rota  3225 mm
   +9820 ms T        D/C/E/F  91  81  57  36  komut 1000/ 907  yon   -723 rota   -720 hata   -3  rota  3233 mm
   +9824 ms SAG_BAS  D/C/E/F  95  81  82   5  komut 1000/-1000  yon   -724 rota   -720 hata   -4  rota  3237 mm
   +9835 ms SAG      D/C/E/F  92  82  83   2  komut 1000/-1000  yon   -724 rota   -720 hata   -4  rota  3243 mm
   +9845 ms SAG      D/C/E/F  93  80  83  42  komut 1000/-1000  yon   -725 rota   -720 hata   -5  rota  3250 mm
   +9855 ms SAG      D/C/E/F  92  81  83  78  komut 1000/-1000  yon   -726 rota   -720 hata   -6  rota  3257 mm
   +9865 ms SAG      D/C/E/F  92  82  82  86  komut 1000/-1000  yon   -727 rota   -721 hata   -6  rota  3261 mm
   +9875 ms SAG      D/C/E/F  99  89  67  86  komut 1000/   0  yon   -728 rota   -722 hata   -6  rota  3264 mm
   +9885 ms SAG      D/C/E/F  95  88  56  89  komut 1000/   0  yon   -729 rota   -724 hata   -6  rota  3268 mm
   +9895 ms SAG      D/C/E/F  93  91  55  89  komut 1000/   0  yon   -731 rota   -726 hata   -5  rota  3272 mm
   +9905 ms SAG      D/C/E/F  99  90  62  94  komut 1000/   0  yon   -733 rota   -730 hata   -3  rota  3276 mm
   +9915 ms SAG      D/C/E/F  94  92  73  93  komut 1000/   0  yon   -735 rota   -734 hata   -1  rota  3280 mm
   +9926 ms SAG      D/C/E/F 100  96  93  93  komut 1000/   0  yon   -737 rota   -734 hata   -3  rota  3280 mm
   +9936 ms SAG      D/C/E/F  91  93  90  92  komut 1000/   0  yon   -739 rota   -734 hata   -5  rota  3280 mm
   +9946 ms SAG      D/C/E/F  92  94  93  91  komut 1000/   0  yon   -741 rota   -744 hata   +2  rota  3287 mm
   +9957 ms SAG      D/C/E/F  98  98  92  85  komut 1000/   0  yon   -744 rota   -746 hata   +2  rota  3288 mm
   +9968 ms SAG      D/C/E/F  89  97  95  91  komut 1000/   0  yon   -747 rota   -746 hata   -1  rota  3288 mm
   +9979 ms SAG      D/C/E/F  98  97  95  86  komut 1000/   0  yon   -749 rota   -753 hata   +4  rota  3293 mm
   +9989 ms SAG      D/C/E/F  99  97  97  88  komut 1000/   0  yon   -752 rota   -758 hata   +6  rota  3295 mm
  +10000 ms SAG      D/C/E/F  91  97 100  95  komut 1000/   0  yon   -755 rota   -760 hata   +5  rota  3296 mm
  +10011 ms SAG      D/C/E/F 100  98  99  88  komut 1000/   0  yon   -757 rota   -759 hata   +2  rota  3296 mm
  +10021 ms SAG      D/C/E/F  92  97 100  96  komut 1000/   0  yon   -760 rota   -760 hata   +0  rota  3296 mm
  +10031 ms SAG      D/C/E/F  97  97  99  92  komut 1000/   0  yon   -763 rota   -760 hata   -3  rota  3296 mm
  +10041 ms SAG      D/C/E/F  91  98  97  87  komut 1000/   0  yon   -765 rota   -768 hata   +3  rota  3301 mm
  +10051 ms SAG      D/C/E/F  98  97  97  87  komut 1000/   0  yon   -768 rota   -774 hata   +6  rota  3304 mm
  +10062 ms SAG      D/C/E/F  95  96  99  92  komut 1000/   0  yon   -771 rota   -773 hata   +2  rota  3304 mm
  +10073 ms SAG      D/C/E/F  96  97  98  83  komut 1000/   0  yon   -775 rota   -774 hata   -1  rota  3304 mm
  +10083 ms SAG      D/C/E/F  96  95  97  52  komut 1000/   0  yon   -777 rota   -774 hata   -3  rota  3304 mm
  +10093 ms SAG      D/C/E/F  93  95  98  16  komut 1000/   0  yon   -780 rota   -774 hata   -6  rota  3304 mm
  +10103 ms SAG      D/C/E/F  98  94  98   0  komut 1000/   0  yon   -783 rota   -781 hata   -2  rota  3308 mm
  +10114 ms SAG      D/C/E/F  94  92  98  18  komut 1000/   0  yon   -786 rota   -788 hata   +1  rota  3312 mm
  +10125 ms SAG      D/C/E/F  96  90  98  61  komut 1000/   0  yon   -790 rota   -788 hata   -2  rota  3312 mm
  +10135 ms SAG      D/C/E/F  92  88  96  88  komut 1000/   0  yon   -793 rota   -789 hata   -4  rota  3313 mm
  +10147 ms SAG      D/C/E/F  93  88  93  86  komut 1000/   0  yon   -796 rota   -797 hata   +0  rota  3319 mm
  +10158 ms SAG      D/C/E/F  91  86  13  91  komut 1000/   0  yon   -799 rota   -800 hata   +1  rota  3323 mm
  +10160 ms SAG      D/C/E/F  91  86  13  91  komut 1000/   0  yon   -799 rota   -800 hata   +1  rota  3323 mm
  +10173 ms SAG_BIT  D/C/E/F  92  80   0  88  komut    0/1000  yon   -804 rota   -805 hata   +1  rota  3328 mm
  +10183 ms T        D/C/E/F  85  76  29  82  komut    0/1000  yon   -807 rota   -807 hata   -0  rota  3331 mm
  +10195 ms T        D/C/E/F  86  75  83  83  komut    0/1000  yon   -811 rota   -809 hata   -2  rota  3337 mm
  +10205 ms T        D/C/E/F  86  53  85  84  komut    0/1000  yon   -813 rota   -810 hata   -3  rota  3340 mm
  +10215 ms T        D/C/E/F  91  19  86  84  komut  389/1000  yon   -814 rota   -811 hata   -3  rota  3342 mm
  +10225 ms T        D/C/E/F  99   1  88  87  komut  374/1000  yon   -815 rota   -811 hata   -4  rota  3347 mm
  +10237 ms T        D/C/E/F  92   0  87  86  komut  552/1000  yon   -815 rota   -811 hata   -4  rota  3351 mm
  +10247 ms T        D/C/E/F  97   0  84  81  komut  662/1000  yon   -815 rota   -811 hata   -4  rota  3354 mm
  +10257 ms T        D/C/E/F  97   1  86  88  komut  672/1000  yon   -815 rota   -811 hata   -4  rota  3360 mm
  +10269 ms T        D/C/E/F  91   0  83  80  komut  726/1000  yon   -815 rota   -811 hata   -3  rota  3366 mm
  +10280 ms T        D/C/E/F  93   0  84  83  komut  746/1000  yon   -814 rota   -811 hata   -3  rota  3371 mm
  +10290 ms T        D/C/E/F  97   0  84  85  komut  775/1000  yon   -813 rota   -811 hata   -2  rota  3376 mm
  +10301 ms T        D/C/E/F  97   6  83  82  komut  808/1000  yon   -812 rota   -810 hata   -1  rota  3380 mm
  +10312 ms T        D/C/E/F  95  24  85  84  komut  853/1000  yon   -811 rota   -810 hata   -0  rota  3386 mm
  +10323 ms T        D/C/E/F  97  38  85  85  komut  905/1000  yon   -810 rota   -810 hata   +1  rota  3394 mm
  +10333 ms T        D/C/E/F  93  55  84  85  komut  996/ 963  yon   -809 rota   -810 hata   +1  rota  3399 mm
  +10345 ms T        D/C/E/F  96  69  83  86  komut 1000/ 928  yon   -808 rota   -810 hata   +2  rota  3405 mm
  +10355 ms T        D/C/E/F  95  79  82  86  komut 1000/ 899  yon   -808 rota   -810 hata   +2  rota  3411 mm
  +10374 ms T        D/C/E/F  94  85  75  87  komut 1000/ 891  yon   -808 rota   -810 hata   +2  rota  3414 mm
  +10384 ms T        D/C/E/F  95  87  71  85  komut 1000/ 887  yon   -807 rota   -810 hata   +3  rota  3432 mm
  +10394 ms T        D/C/E/F  96  89  66  87  komut 1000/ 869  yon   -807 rota   -810 hata   +3  rota  3439 mm
  +10405 ms T        D/C/E/F  94  90  61  85  komut 1000/ 859  yon   -807 rota   -810 hata   +3  rota  3446 mm
  +10417 ms T        D/C/E/F  94  89  55  86  komut 1000/ 849  yon   -807 rota   -810 hata   +2  rota  3456 mm
  +10428 ms T        D/C/E/F  93  89  53  86  komut 1000/ 855  yon   -808 rota   -810 hata   +2  rota  3463 mm
  +10440 ms T        D/C/E/F  94  90  54  86  komut 1000/ 865  yon   -808 rota   -810 hata   +2  rota  3471 mm
  +10450 ms T        D/C/E/F  91  90  54  86  komut 1000/ 870  yon   -808 rota   -810 hata   +1  rota  3472 mm
  +10463 ms T        D/C/E/F  92  90  55  86  komut 1000/ 885  yon   -809 rota   -810 hata   +1  rota  3472 mm
  +10473 ms T        D/C/E/F  92  89  59  88  komut 1000/ 916  yon   -809 rota   -810 hata   +1  rota  3478 mm
  +10483 ms T        D/C/E/F  91  88  63  85  komut 1000/ 936  yon   -809 rota   -810 hata   +0  rota  3485 mm
  +10494 ms T        D/C/E/F  91  88  70  86  komut  984/ 975  yon   -810 rota   -810 hata   +0  rota  3494 mm
  +10505 ms T        D/C/E/F  89  88  77  86  komut  959/1000  yon   -810 rota   -810 hata   -0  rota  3496 mm
  +10516 ms T        D/C/E/F  91  86  81  85  komut  903/1000  yon   -811 rota   -810 hata   -0  rota  3496 mm
  +10528 ms T        D/C/E/F  90  87  86  86  komut  937/1000  yon   -811 rota   -810 hata   -1  rota  3496 mm
  +10540 ms T        D/C/E/F  64  86  87  79  komut  925/1000  yon   -811 rota   -810 hata   -1  rota  3496 mm
  +10544 ms SAG_BAS  D/C/E/F  64  84  87  32  komut 1000/-1000  yon   -812 rota   -811 hata   -0  rota  3499 mm
  +10552 ms SAG_BIT  D/C/E/F   8  36  44  32  komut  960/ 960  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10563 ms K        D/C/E/F   5   0   2  21  komut  960/ 960  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10574 ms T        D/C/E/F  62  22  13  72  komut  977/ 982  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10584 ms T        D/C/E/F  92  74  64  83  komut 1000/ 943  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10595 ms T        D/C/E/F  91  83  78  84  komut  955/1000  yon   -812 rota   -813 hata   +0  rota  3504 mm
  +10608 ms T        D/C/E/F  88  79  71  84  komut  978/ 981  yon   -813 rota   -813 hata   +0  rota  3504 mm
  +10619 ms T        D/C/E/F  82  75  69  77  komut  934/1000  yon   -813 rota   -813 hata   -0  rota  3504 mm
  +10629 ms T        D/C/E/F  88  73  81  81  komut  896/1000  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +10640 ms T        D/C/E/F  90  68  89  85  komut  817/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10650 ms T        D/C/E/F  93  61  89  84  komut  805/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10661 ms T        D/C/E/F  97  54  89  84  komut  808/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10672 ms T        D/C/E/F  98  50  88  82  komut  809/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10682 ms T        D/C/E/F  97  50  87  84  komut  829/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10694 ms T        D/C/E/F  98  49  86  82  komut  846/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10705 ms T        D/C/E/F  97  51  85  84  komut  868/1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +10717 ms T        D/C/E/F  93  54  83  83  komut  903/1000  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +10727 ms T        D/C/E/F  94  64  84  84  komut  947/1000  yon   -813 rota   -813 hata   -0  rota  3504 mm
  +10738 ms T        D/C/E/F  95  69  83  85  komut  981/ 978  yon   -813 rota   -813 hata   +0  rota  3504 mm
  +10749 ms T        D/C/E/F  94  74  83  83  komut 1000/ 945  yon   -812 rota   -813 hata   +0  rota  3504 mm
  +10761 ms T        D/C/E/F  94  78  82  85  komut 1000/ 902  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10771 ms T        D/C/E/F  97  80  82  83  komut 1000/ 899  yon   -811 rota   -813 hata   +1  rota  3504 mm
  +10781 ms T        D/C/E/F  96  81  78  83  komut 1000/ 948  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10791 ms T        D/C/E/F  95  83  73  82  komut 1000/ 920  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10803 ms T        D/C/E/F  95  82  70  86  komut 1000/ 901  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10815 ms T        D/C/E/F  92  80  67  85  komut 1000/ 924  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10825 ms T        D/C/E/F  93  78  63  86  komut 1000/ 911  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10835 ms T        D/C/E/F  89  80  62  87  komut 1000/ 916  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10845 ms T        D/C/E/F  92  82  61  84  komut 1000/ 898  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10856 ms T        D/C/E/F  90  83  62  85  komut 1000/ 903  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10867 ms T        D/C/E/F  92  84  64  84  komut 1000/ 915  yon   -811 rota   -813 hata   +2  rota  3504 mm
  +10877 ms T        D/C/E/F  89  84  66  86  komut 1000/ 936  yon   -811 rota   -813 hata   +1  rota  3504 mm
  +10888 ms T        D/C/E/F  91  87  68  83  komut 1000/ 945  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10899 ms T        D/C/E/F  89  86  72  85  komut  987/ 972  yon   -812 rota   -813 hata   +1  rota  3504 mm
  +10910 ms T        D/C/E/F  91  85  77  85  komut  942/1000  yon   -812 rota   -813 hata   +0  rota  3504 mm
  +10921 ms T        D/C/E/F  90  86  79  86  komut  951/1000  yon   -813 rota   -813 hata   -0  rota  3504 mm
  +10932 ms T        D/C/E/F  92  85  83  86  komut  928/1000  yon   -813 rota   -813 hata   -0  rota  3504 mm
  +10943 ms T        D/C/E/F  92  84  86  82  komut  967/ 992  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +10955 ms T        D/C/E/F  92  84  86  83  komut  984/ 975  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +10967 ms T        D/C/E/F  92  83  87  80  komut 1000/ 946  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +10978 ms T        D/C/E/F  94  84  89  82  komut  983/ 976  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +10991 ms T        D/C/E/F  92  85  87  84  komut  979/ 980  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +11002 ms T        D/C/E/F  94  88  68  46  komut 1000/ 789  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +11006 ms SAG_BAS  D/C/E/F  93  88  68   0  komut 1000/-1000  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +11017 ms SAG      D/C/E/F  91  88   8   7  komut 1000/-1000  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +11027 ms SAG      D/C/E/F  92  85   0  61  komut 1000/-1000  yon   -813 rota   -813 hata   -1  rota  3504 mm
  +11037 ms SAG      D/C/E/F  86  86  48  77  komut 1000/-1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +11047 ms SAG      D/C/E/F  87  88  86  77  komut 1000/-1000  yon   -814 rota   -813 hata   -1  rota  3504 mm
  +11058 ms SAG      D/C/E/F  93  92  88  83  komut 1000/   0  yon   -814 rota   -813 hata   -2  rota  3504 mm
  +11068 ms SAG      D/C/E/F  94  93  91  88  komut 1000/   0  yon   -815 rota   -814 hata   -1  rota  3507 mm
  +11078 ms SAG      D/C/E/F  89  91  92  87  komut 1000/   0  yon   -816 rota   -816 hata   +0  rota  3511 mm
  +11088 ms SAG      D/C/E/F  96  93  98  91  komut 1000/   0  yon   -817 rota   -817 hata   -0  rota  3512 mm
  +11098 ms SAG      D/C/E/F  96  95  97  93  komut 1000/   0  yon   -819 rota   -817 hata   -2  rota  3512 mm
  +11109 ms SAG      D/C/E/F  98  92  97  94  komut 1000/   0  yon   -820 rota   -819 hata   -1  rota  3515 mm
  +11120 ms SAG      D/C/E/F  96  89  93  88  komut 1000/   0  yon   -823 rota   -823 hata   +0  rota  3520 mm
  +11130 ms SAG      D/C/E/F  93  88  95  96  komut 1000/   0  yon   -825 rota   -822 hata   -2  rota  3520 mm
  +11140 ms SAG      D/C/E/F 100  88  92  91  komut 1000/   0  yon   -827 rota   -824 hata   -3  rota  3521 mm
  +11150 ms SAG      D/C/E/F  88  83  94  97  komut 1000/   0  yon   -829 rota   -828 hata   -1  rota  3526 mm
  +11161 ms SAG      D/C/E/F  96  83  91  84  komut 1000/   0  yon   -832 rota   -831 hata   -0  rota  3530 mm
  +11172 ms SAG      D/C/E/F  93  81  89  98  komut 1000/   0  yon   -834 rota   -835 hata   +0  rota  3533 mm
  +11182 ms SAG      D/C/E/F  90  82  90  90  komut 1000/   0  yon   -837 rota   -838 hata   +1  rota  3538 mm
  +11193 ms SAG      D/C/E/F  94  82  86  86  komut 1000/   0  yon   -840 rota   -842 hata   +2  rota  3542 mm
  +11203 ms SAG      D/C/E/F  89  80  87  91  komut 1000/   0  yon   -843 rota   -845 hata   +2  rota  3545 mm
  +11213 ms SAG      D/C/E/F  93  82  84  92  komut 1000/   0  yon   -846 rota   -847 hata   +1  rota  3549 mm
  +11238 ms SAG      D/C/E/F  90  82  81  89  komut 1000/   0  yon   -849 rota   -849 hata   +1  rota  3553 mm
  +11250 ms SAG      D/C/E/F  92  77  83  88  komut 1000/   0  yon   -856 rota   -853 hata   -3  rota  3565 mm
  +11261 ms SAG      D/C/E/F  87  79  83  89  komut 1000/   0  yon   -859 rota   -854 hata   -5  rota  3570 mm
  +11271 ms SAG      D/C/E/F  92  81  82  94  komut 1000/   0  yon   -861 rota   -855 hata   -7  rota  3574 mm
  +11282 ms SAG      D/C/E/F  92  80  82  88  komut 1000/   0  yon   -864 rota   -855 hata   -9  rota  3578 mm
  +11292 ms SAG      D/C/E/F  89  80  85  93  komut 1000/   0  yon   -867 rota   -855 hata  -12  rota  3582 mm
  +11302 ms SAG      D/C/E/F  92  82  83  92  komut 1000/   0  yon   -870 rota   -855 hata  -15  rota  3586 mm
  +11312 ms SAG      D/C/E/F  90  82  84  92  komut 1000/   0  yon   -873 rota   -856 hata  -17  rota  3589 mm
  +11323 ms SAG      D/C/E/F  94  84  82  93  komut 1000/   0  yon   -876 rota   -855 hata  -21  rota  3594 mm
  +11333 ms SAG      D/C/E/F  92  86  84  91  komut 1000/   0  yon   -879 rota   -856 hata  -23  rota  3597 mm
  +11343 ms SAG      D/C/E/F  92  86  83  76  komut 1000/   0  yon   -882 rota   -855 hata  -27  rota  3602 mm
  +11353 ms SAG      D/C/E/F  91  88  84  29  komut 1000/   0  yon   -885 rota   -856 hata  -29  rota  3605 mm
  +11364 ms SAG      D/C/E/F  94  90  85   0  komut 1000/   0  yon   -888 rota   -857 hata  -31  rota  3612 mm
  +11374 ms SAG      D/C/E/F  95  92  87   5  komut 1000/   0  yon   -891 rota   -860 hata  -31  rota  3615 mm
  +11384 ms SAG      D/C/E/F  96  93  86  55  komut 1000/   0  yon   -895  (ROTADAN KOPUK)
  +11394 ms SAG      D/C/E/F  94  94  88  92  komut 1000/   0  yon   -897  (ROTADAN KOPUK)
  +11405 ms SAG      D/C/E/F  96  93  69  90  komut 1000/   0  yon   -901  (ROTADAN KOPUK)
  +11415 ms SAG      D/C/E/F  94  94  17  92  komut 1000/   0  yon   -904  (ROTADAN KOPUK)
  +11416 ms SAG      D/C/E/F  94  94  17  92  komut 1000/   0  yon   -904  (ROTADAN KOPUK)
  +11427 ms SAG_BIT  D/C/E/F  94  94   0  90  komut    0/1000  yon   -908  (ROTADAN KOPUK)
  +11438 ms T        D/C/E/F  92  92  17  90  komut    0/1000  yon   -911  (ROTADAN KOPUK)
  +11450 ms T        D/C/E/F  88  86  65  82  komut    0/1000  yon   -914  (ROTADAN KOPUK)
  +11462 ms T        D/C/E/F  88  11  85  88  komut    0/1000  yon   -917  (ROTADAN KOPUK)
  +11474 ms T        D/C/E/F  93   0  89  85  komut  351/1000  yon   -918  (ROTADAN KOPUK)
  +11485 ms T        D/C/E/F  94   0  91  84  komut  454/1000  yon   -919  (ROTADAN KOPUK)
  +11495 ms T        D/C/E/F  89   2  91  87  komut  583/1000  yon   -919  (ROTADAN KOPUK)
  +11507 ms T        D/C/E/F  98   6  91  88  komut  684/1000  yon   -919  (ROTADAN KOPUK)
  +11517 ms T        D/C/E/F  95   6  94  86  komut  674/1000  yon   -918  (ROTADAN KOPUK)
  +11529 ms T        D/C/E/F 100   7  90  85  komut  771/1000  yon   -917  (ROTADAN KOPUK)
  +11540 ms T        D/C/E/F  96   0  93  89  komut  731/1000  yon   -916  (ROTADAN KOPUK)
  +11551 ms T        D/C/E/F  99   0  89  83  komut  736/1000  yon   -915  (ROTADAN KOPUK)
  +11562 ms T        D/C/E/F  87   0  88  85  komut  736/1000  yon   -914  (ROTADAN KOPUK)
  +11574 ms T        D/C/E/F  88   0  87  80  komut  740/1000  yon   -913  (ROTADAN KOPUK)
  +11584 ms T        D/C/E/F  92   2  91  89  komut  697/1000  yon   -912  (ROTADAN KOPUK)
  +11594 ms T        D/C/E/F  88   6  88  87  komut  741/1000  yon   -911  (ROTADAN KOPUK)
  +11605 ms T        D/C/E/F  93  10  90  88  komut  739/1000  yon   -910  (ROTADAN KOPUK)
  +11617 ms T        D/C/E/F  91  13  87  85  komut  773/1000  yon   -910  (ROTADAN KOPUK)
  +11629 ms T        D/C/E/F  92  25  87  87  komut  836/1000  yon   -909  (ROTADAN KOPUK)
  +11641 ms T        D/C/E/F  95  41  85  84  komut  930/1000  yon   -908  (ROTADAN KOPUK)
  +11652 ms T        D/C/E/F  92  50  83  85  komut  997/ 962  yon   -907  (ROTADAN KOPUK)
  +11663 ms T        D/C/E/F  91  62  82  88  komut 1000/ 950  yon   -906  (ROTADAN KOPUK)
  +11673 ms T        D/C/E/F  86  69  80  85  komut 1000/ 938  yon   -905  (ROTADAN KOPUK)
  +11685 ms T        D/C/E/F  88  74  74  88  komut 1000/ 919  yon   -905  (ROTADAN KOPUK)
  +11695 ms T        D/C/E/F  81  72  69  80  komut 1000/ 942  yon   -905  (ROTADAN KOPUK)
  +11705 ms T        D/C/E/F  84  75  73  85  komut  982/ 977  yon   -905  (ROTADAN KOPUK)
  +11717 ms T        D/C/E/F  97  81  76  90  komut  982/ 977  yon   -905  (ROTADAN KOPUK)
  +11731 ms T        D/C/E/F  90  80  74  68  komut 1000/ 913  yon   -905  (ROTADAN KOPUK)
  +11743 ms T        D/C/E/F  94  80  73  67  komut 1000/ 893  yon   -905  (ROTADAN KOPUK)
  +11753 ms T        D/C/E/F  91  78  72  75  komut 1000/ 950  yon   -905  (ROTADAN KOPUK)
  +11765 ms T        D/C/E/F  95  80  45  88  komut 1000/ 828  yon   -905  (ROTADAN KOPUK)
  +11776 ms T        D/C/E/F  96  84   6  88  komut 1000/ 604  yon   -905  (ROTADAN KOPUK)
  +11788 ms T        D/C/E/F  95  84   0  88  komut 1000/ 561  yon   -906  (ROTADAN KOPUK)
  +11798 ms T        D/C/E/F  94  83  52  70  komut 1000/ 873  yon   -906  (ROTADAN KOPUK)
  +11807 ms SAG_BAS  D/C/E/F  92  84  52  32  komut 1000/-1000  yon   -906  (ROTADAN KOPUK)
  +11817 ms SAG      D/C/E/F  91  83  79   4  komut 1000/-1000  yon   -907  (ROTADAN KOPUK)
  +11827 ms SAG      D/C/E/F  88  82  77   0  komut 1000/-1000  yon   -907  (ROTADAN KOPUK)
  +11837 ms SAG      D/C/E/F  91  86  81  11  komut 1000/-1000  yon   -908  (ROTADAN KOPUK)
  +11847 ms SAG      D/C/E/F  65  87  82  37  komut 1000/-1000  yon   -908  (ROTADAN KOPUK)
  +11859 ms SAG      D/C/E/F  68  70  76  42  komut 1000/   0  yon   -910  (ROTADAN KOPUK)
  +11870 ms SAG      D/C/E/F  77  52  57  46  komut 1000/   0  yon   -911  (ROTADAN KOPUK)
  +11881 ms SAG      D/C/E/F  76  67  59  59  komut 1000/   0  yon   -913  (ROTADAN KOPUK)
  +11891 ms SAG      D/C/E/F  71  73  73  71  komut 1000/   0  yon   -915  (ROTADAN KOPUK)
  +11901 ms SAG      D/C/E/F  75  74  73  66  komut 1000/   0  yon   -916  (ROTADAN KOPUK)
  +11911 ms SAG      D/C/E/F  72  76  74  66  komut 1000/   0  yon   -918  (ROTADAN KOPUK)
  +11921 ms SAG      D/C/E/F  65  73  73  48  komut 1000/   0  yon   -921  (ROTADAN KOPUK)
  +11931 ms SAG      D/C/E/F  73  74  76  30  komut 1000/   0  yon   -923  (ROTADAN KOPUK)
  +11942 ms SAG      D/C/E/F  69  74  77  16  komut 1000/   0  yon   -926  (ROTADAN KOPUK)
  +11952 ms SAG      D/C/E/F  68  83  89   1  komut 1000/   0  yon   -928  (ROTADAN KOPUK)
  +11962 ms SAG      D/C/E/F  87  97 100   3  komut 1000/   0  yon   -931  (ROTADAN KOPUK)
  +11974 ms SAG      D/C/E/F  95 100 100  23  komut 1000/   0  yon   -934  (ROTADAN KOPUK)
  +11984 ms SAG      D/C/E/F  99  99 100  58  komut 1000/   0  yon   -936  (ROTADAN KOPUK)
  +11994 ms SAG      D/C/E/F  92  96 100  98  komut 1000/   0  yon   -939  (ROTADAN KOPUK)
  +12004 ms SAG      D/C/E/F  99  99 100 100  komut 1000/   0  yon   -942  (ROTADAN KOPUK)
  +12015 ms SAG      D/C/E/F  95  99  96 100  komut 1000/   0  yon   -944  (ROTADAN KOPUK)
  +12025 ms SAG      D/C/E/F  91  96  65  94  komut 1000/   0  yon   -947  (ROTADAN KOPUK)
  +12030 ms SAG      D/C/E/F  91  96  19  83  komut 1000/   0  yon   -948  (ROTADAN KOPUK)
  +12040 ms SAG_BIT  D/C/E/F  98  94   2  82  komut  150/1000  yon   -951  (ROTADAN KOPUK)
  +12051 ms T        D/C/E/F  94  94  10 100  komut  150/1000  yon   -954  (ROTADAN KOPUK)
  +12061 ms T        D/C/E/F  94  91  51 100  komut  150/1000  yon   -957  (ROTADAN KOPUK)
  +12071 ms T        D/C/E/F  98  85  86 100  komut  150/1000  yon   -959  (ROTADAN KOPUK)
  +12081 ms T        D/C/E/F  95  58  92 100  komut  150/1000  yon   -961  (ROTADAN KOPUK)
  +12091 ms T        D/C/E/F 100  28  94 100  komut  387/1000  yon   -962  (ROTADAN KOPUK)
  +12102 ms T        D/C/E/F 100   7  92 100  komut  408/1000  yon   -963  (ROTADAN KOPUK)
  +12113 ms T        D/C/E/F 100   1  92 100  komut  507/1000  yon   -963  (ROTADAN KOPUK)
  +12135 ms T        D/C/E/F 100   1  92  94  komut  588/1000  yon   -963  (ROTADAN KOPUK)
  +12147 ms T        D/C/E/F  98   1  90  97  komut  706/1000  yon   -962  (ROTADAN KOPUK)
  +12158 ms T        D/C/E/F 100   6  86  87  komut  779/1000  yon   -961  (ROTADAN KOPUK)
  +12169 ms T        D/C/E/F  97  21  86  63  komut  942/1000  yon   -960  (ROTADAN KOPUK)
  +12181 ms T        D/C/E/F 100  37  85  85  komut  952/1000  yon   -958  (ROTADAN KOPUK)
  +12192 ms T        D/C/E/F 100  64  86  92  komut 1000/ 915  yon   -957  (ROTADAN KOPUK)
  +12202 ms T        D/C/E/F  97  75  83  89  komut 1000/ 836  yon   -957  (ROTADAN KOPUK)
  +12214 ms T        D/C/E/F  99  82  81  94  komut 1000/ 901  yon   -956  (ROTADAN KOPUK)
  +12226 ms T        D/C/E/F 100  83  73  91  komut 1000/ 904  yon   -956  (ROTADAN KOPUK)
  +12236 ms T        D/C/E/F  98  81  68  91  komut 1000/ 892  yon   -955  (ROTADAN KOPUK)
  +12247 ms T        D/C/E/F  98  81  65  93  komut 1000/ 911  yon   -955  (ROTADAN KOPUK)
  +12258 ms T        D/C/E/F 100  82  64  92  komut 1000/ 930  yon   -955  (ROTADAN KOPUK)
  +12269 ms T        D/C/E/F  99  83  63  93  komut 1000/ 924  yon   -956  (ROTADAN KOPUK)
  +12280 ms T        D/C/E/F 100  84  66  92  komut 1000/ 928  yon   -956  (ROTADAN KOPUK)
  +12291 ms T        D/C/E/F 100  85  67  91  komut 1000/ 939  yon   -956  (ROTADAN KOPUK)
  +12302 ms T        D/C/E/F  97  84  69  92  komut  993/ 966  yon   -956  (ROTADAN KOPUK)
  +12314 ms T        D/C/E/F 100  86  72  92  komut  995/ 964  yon   -957  (ROTADAN KOPUK)
  +12324 ms T        D/C/E/F  99  86  75  94  komut  985/ 974  yon   -957  (ROTADAN KOPUK)
  +12335 ms T        D/C/E/F 100  85  76  91  komut  983/ 976  yon   -957  (ROTADAN KOPUK)
  +12345 ms T        D/C/E/F  98  85  80  91  komut  923/1000  yon   -958  (ROTADAN KOPUK)
  +12356 ms T        D/C/E/F  96  84  85  92  komut  945/1000  yon   -958  (ROTADAN KOPUK)
  +12367 ms T        D/C/E/F  96  84  86  92  komut  954/1000  yon   -958  (ROTADAN KOPUK)
  +12379 ms T        D/C/E/F  96  81  87  91  komut  936/1000  yon   -958  (ROTADAN KOPUK)
  +12391 ms T        D/C/E/F 100  80  88  91  komut  932/1000  yon   -958  (ROTADAN KOPUK)
  +12402 ms T        D/C/E/F  95  78  88  92  komut  926/1000  yon   -958  (ROTADAN KOPUK)
  +12414 ms T        D/C/E/F  81  73  90  90  komut  871/1000  yon   -958  (ROTADAN KOPUK)
  +12425 ms T        D/C/E/F  63  72  89  93  komut  828/1000  yon   -959  (ROTADAN KOPUK)
  +12435 ms T        D/C/E/F  64  70  93  90  komut  816/1000  yon   -959  (ROTADAN KOPUK)
  +12445 ms T        D/C/E/F  66  69  91  91  komut  847/1000  yon   -958  (ROTADAN KOPUK)
  +12455 ms T        D/C/E/F  73  70  92  89  komut  862/1000  yon   -958  (ROTADAN KOPUK)
  +12466 ms T        D/C/E/F  88  71  91  90  komut  925/1000  yon   -958  (ROTADAN KOPUK)
  +12477 ms T        D/C/E/F  96  72  91  88  komut  932/1000  yon   -958  (ROTADAN KOPUK)
  +12487 ms T        D/C/E/F  96  74  91  90  komut  953/1000  yon   -958  (ROTADAN KOPUK)
  +12499 ms T        D/C/E/F  89  76  90  90  komut  982/ 977  yon   -957  (ROTADAN KOPUK)
  +12510 ms SOL_BAS  D/C/E/F   0  78  91  90  komut -1000/1000  yon   -957  (ROTADAN KOPUK)
  +12520 ms SOL      D/C/E/F  13  38  88  90  komut -1000/1000  yon   -957  (ROTADAN KOPUK)
  +12530 ms SOL      D/C/E/F  70   0  87  88  komut -1000/1000  yon   -956  (ROTADAN KOPUK)
  +12540 ms SOL      D/C/E/F  93   9  87  90  komut -1000/1000  yon   -956  (ROTADAN KOPUK)
  +12550 ms SOL      D/C/E/F  94  61  89  87  komut -1000/1000  yon   -955  (ROTADAN KOPUK)
  +12561 ms SOL      D/C/E/F  95  87  94  92  komut    0/1000  yon   -955  (ROTADAN KOPUK)
  +12572 ms SOL      D/C/E/F 100  90  94  85  komut    0/1000  yon   -953  (ROTADAN KOPUK)
  +12583 ms SOL      D/C/E/F  96  88  94  91  komut    0/1000  yon   -952  (ROTADAN KOPUK)
  +12593 ms SOL      D/C/E/F  99  87  94  91  komut    0/1000  yon   -951  (ROTADAN KOPUK)
  +12603 ms SOL      D/C/E/F  95  85  92  90  komut    0/1000  yon   -949  (ROTADAN KOPUK)
  +12615 ms SOL      D/C/E/F 100  88  96  97  komut    0/1000  yon   -947  (ROTADAN KOPUK)
  +12626 ms SOL      D/C/E/F  95  88  92  93  komut    0/1000  yon   -945  (ROTADAN KOPUK)
  +12636 ms SOL      D/C/E/F 100  84  92  90  komut    0/1000  yon   -943  (ROTADAN KOPUK)
  +12646 ms SOL      D/C/E/F 100  85  92  95  komut    0/1000  yon   -941  (ROTADAN KOPUK)
  +12656 ms SOL      D/C/E/F  94  83  88  91  komut    0/1000  yon   -938  (ROTADAN KOPUK)
  +12666 ms SOL      D/C/E/F  98  85  88  90  komut    0/1000  yon   -936  (ROTADAN KOPUK)
  +12677 ms SOL      D/C/E/F 100  83  90  94  komut    0/1000  yon   -933  (ROTADAN KOPUK)
  +12687 ms SOL      D/C/E/F  95  81  87  91  komut    0/1000  yon   -931  (ROTADAN KOPUK)
  +12697 ms SOL      D/C/E/F  97  85  85  90  komut    0/1000  yon   -928  (ROTADAN KOPUK)
  +12707 ms SOL      D/C/E/F 100  83  88  94  komut    0/1000  yon   -926  (ROTADAN KOPUK)
  +12717 ms SOL      D/C/E/F  92  83  86  90  komut    0/1000  yon   -923  (ROTADAN KOPUK)
  +12728 ms SOL      D/C/E/F 100  86  85  89  komut    0/1000  yon   -920  (ROTADAN KOPUK)
  +12738 ms SOL      D/C/E/F  98  86  86  92  komut    0/1000  yon   -917  (ROTADAN KOPUK)
  +12748 ms SOL      D/C/E/F 100  87  85  89  komut    0/1000  yon   -915  (ROTADAN KOPUK)
  +12759 ms SOL      D/C/E/F  97  87  85  91  komut    0/1000  yon   -911  (ROTADAN KOPUK)
  +12770 ms SOL      D/C/E/F  99  86  87  92  komut    0/1000  yon   -908  (ROTADAN KOPUK)
  +12781 ms SOL      D/C/E/F  98  88  86  90  komut    0/1000  yon   -905  (ROTADAN KOPUK)
  +12791 ms SOL      D/C/E/F  98  87  86  91  komut    0/1000  yon   -902  (ROTADAN KOPUK)
  +12802 ms SOL      D/C/E/F 100  90  86  90  komut    0/1000  yon   -898  (ROTADAN KOPUK)
  +12813 ms SOL      D/C/E/F 100  92  86  91  komut    0/1000  yon   -895  (ROTADAN KOPUK)
  +12823 ms SOL      D/C/E/F  98  91  87  91  komut    0/1000  yon   -892  (ROTADAN KOPUK)
  +12833 ms SOL      D/C/E/F 100  93  88  91  komut    0/1000  yon   -889  (ROTADAN KOPUK)
  +12843 ms SOL      D/C/E/F 100  94  89  92  komut    0/1000  yon   -886  (ROTADAN KOPUK)
  +12853 ms SOL      D/C/E/F  98  96  90  92  komut    0/1000  yon   -883  (ROTADAN KOPUK)
  +12863 ms SOL      D/C/E/F  98  95  91  92  komut    0/1000  yon   -880  (ROTADAN KOPUK)
  +12873 ms SOL      D/C/E/F  74  96  92  92  komut    0/1000  yon   -877  (ROTADAN KOPUK)
  +12883 ms SOL      D/C/E/F  20  96  92  91  komut    0/1000  yon   -874  (ROTADAN KOPUK)
  +12893 ms SOL      D/C/E/F   0  96  95  91  komut    0/1000  yon   -871  (ROTADAN KOPUK)
  +12903 ms SOL      D/C/E/F  25  97  96  92  komut    0/1000  yon   -868  (ROTADAN KOPUK)
  +12914 ms SOL      D/C/E/F  82  97  97  92  komut    0/1000  yon   -865  (ROTADAN KOPUK)
  +12925 ms SOL      D/C/E/F  96  95  97  92  komut    0/1000  yon   -861  (ROTADAN KOPUK)
  +12935 ms SOL      D/C/E/F  97  61  96  92  komut    0/1000  yon   -858  (ROTADAN KOPUK)
  +12943 ms SOL      D/C/E/F  96  10  97  92  komut    0/1000  yon   -856  (ROTADAN KOPUK)
  +12953 ms SOL_BIT  D/C/E/F  97   1  94  88  komut 1000/   0  yon   -852  (ROTADAN KOPUK)
  +12965 ms T        D/C/E/F  94  41  91  86  komut 1000/   0  yon   -849  (ROTADAN KOPUK)
  +12977 ms T        D/C/E/F  92  84  86  87  komut 1000/   0  yon   -846  (ROTADAN KOPUK)
  +12988 ms T        D/C/E/F  91  89  46  89  komut 1000/   0  yon   -843  (ROTADAN KOPUK)
  +12998 ms T        D/C/E/F  91  90   3  90  komut 1000/   0  yon   -842  (ROTADAN KOPUK)
  +13008 ms T        D/C/E/F  94  92   0  94  komut 1000/ 326  yon   -841  (ROTADAN KOPUK)
  +13019 ms T        D/C/E/F  95  93  28  93  komut 1000/ 614  yon   -840  (ROTADAN KOPUK)
  +13029 ms T        D/C/E/F  89  91  42  93  komut 1000/ 821  yon   -840  (ROTADAN KOPUK)
  +13051 ms T        D/C/E/F  85  88  48 100  komut  980/ 979  yon   -842  (ROTADAN KOPUK)
  +13063 ms T        D/C/E/F  89  87  36  85  komut 1000/ 899  yon   -843  (ROTADAN KOPUK)
  +13073 ms T        D/C/E/F  86  86  28 100  komut 1000/ 870  yon   -844  (ROTADAN KOPUK)
  +13084 ms T        D/C/E/F  98  89  12  89  komut 1000/ 731  yon   -845  (ROTADAN KOPUK)
  +13096 ms T        D/C/E/F  90  86   0  95  komut 1000/ 690  yon   -846  (ROTADAN KOPUK)
  +13108 ms T        D/C/E/F  95  88   0  94  komut 1000/ 680  yon   -846  (ROTADAN KOPUK)
  +13119 ms T        D/C/E/F  95  85   0  92  komut 1000/ 721  yon   -847  (ROTADAN KOPUK)
  +13129 ms T        D/C/E/F  94  85   0  94  komut 1000/ 707  yon   -848  (ROTADAN KOPUK)
  +13140 ms T        D/C/E/F  93  85   0  95  komut 1000/ 707  yon   -849  (ROTADAN KOPUK)
  +13151 ms T        D/C/E/F  95  87   1  95  komut 1000/ 715  yon   -849  (ROTADAN KOPUK)
  +13163 ms T        D/C/E/F  95  86  21  94  komut 1000/ 863  yon   -850  (ROTADAN KOPUK)
  +13173 ms T        D/C/E/F  92  85  34  93  komut 1000/ 923  yon   -851  (ROTADAN KOPUK)
  +13184 ms T        D/C/E/F  92  84  53  93  komut  940/1000  yon   -852  (ROTADAN KOPUK)
  +13195 ms T        D/C/E/F  94  83  71  91  komut  869/1000  yon   -853  (ROTADAN KOPUK)
  +13205 ms T        D/C/E/F  96  82  82  91  komut  862/1000  yon   -854  (ROTADAN KOPUK)
  +13215 ms T        D/C/E/F  96  75  83  91  komut  861/1000  yon   -855  (ROTADAN KOPUK)
  +13227 ms T        D/C/E/F  97  65  84  91  komut  832/1000  yon   -855  (ROTADAN KOPUK)
  +13237 ms T        D/C/E/F  96  56  85  90  komut  805/1000  yon   -855  (ROTADAN KOPUK)
  +13248 ms T        D/C/E/F  98  48  83  87  komut  790/1000  yon   -855  (ROTADAN KOPUK)
  +13260 ms T        D/C/E/F  98  40  64  74  komut  951/1000  yon   -856  (ROTADAN KOPUK)
  +13265 ms SAG_BAS  D/C/E/F  95  36  64  18  komut 1000/-1000  yon   -856  (ROTADAN KOPUK)
  +13275 ms SAG      D/C/E/F  96  33  10   0  komut 1000/-1000  yon   -855  (ROTADAN KOPUK)
  +13285 ms SAG      D/C/E/F  95  57   0  46  komut 1000/-1000  yon   -855  (ROTADAN KOPUK)
  +13295 ms SAG      D/C/E/F  91  81  45  84  komut 1000/-1000  yon   -855  (ROTADAN KOPUK)
  +13305 ms SAG      D/C/E/F  96  83  79  87  komut 1000/-1000  yon   -855  (ROTADAN KOPUK)
  +13315 ms SAG      D/C/E/F  95  84  82  86  komut 1000/   0  yon   -855  (ROTADAN KOPUK)
  +13325 ms SAG      D/C/E/F  92  85  85  87  komut 1000/   0  yon   -856  (ROTADAN KOPUK)
  +13335 ms SAG      D/C/E/F  90  88  88  89  komut 1000/   0  yon   -857  (ROTADAN KOPUK)
  +13345 ms SAG      D/C/E/F  95  89  90  89  komut 1000/   0  yon   -858  (ROTADAN KOPUK)
  +13355 ms SAG      D/C/E/F  94  91  92  90  komut 1000/   0  yon   -860  (ROTADAN KOPUK)
  +13365 ms SAG      D/C/E/F  93  91  93  93  komut 1000/   0  yon   -862  (ROTADAN KOPUK)
  +13375 ms SAG      D/C/E/F  98  92  92  88  komut 1000/   0  yon   -864  (ROTADAN KOPUK)
  +13385 ms SAG      D/C/E/F  56  91  94  93  komut 1000/   0  yon   -866  (ROTADAN KOPUK)
  +13395 ms SAG      D/C/E/F  62  96  96  90  komut 1000/   0  yon   -869  (ROTADAN KOPUK)
  +13405 ms SAG      D/C/E/F  76  93  95  85  komut 1000/   0  yon   -871  (ROTADAN KOPUK)
  +13416 ms SAG      D/C/E/F  89  90  95  93  komut 1000/   0  yon   -874  (ROTADAN KOPUK)
  +13426 ms SAG      D/C/E/F  95  95  96  89  komut 1000/   0  yon   -876  (ROTADAN KOPUK)
  +13436 ms SAG      D/C/E/F  92  96  94  85  komut 1000/   0  yon   -878  (ROTADAN KOPUK)
  +13446 ms SAG      D/C/E/F  93  94  95  94  komut 1000/   0  yon   -881  (ROTADAN KOPUK)
  +13456 ms SAG      D/C/E/F  96  97  97  90  komut 1000/   0  yon   -883  (ROTADAN KOPUK)
  +13466 ms SAG      D/C/E/F  94  97  94  87  komut 1000/   0  yon   -886  (ROTADAN KOPUK)
  +13476 ms SAG      D/C/E/F  94  96  98  95  komut 1000/   0  yon   -888  (ROTADAN KOPUK)
  +13486 ms SAG      D/C/E/F  95  97  97  91  komut 1000/   0  yon   -891  (ROTADAN KOPUK)
  +13496 ms SAG      D/C/E/F  92  96  95  91  komut 1000/   0  yon   -893  (ROTADAN KOPUK)
  +13506 ms SAG      D/C/E/F  93  95  97  95  komut 1000/   0  yon   -896  (ROTADAN KOPUK)
  +13516 ms SAG      D/C/E/F  95  94  96  90  komut 1000/   0  yon   -899  (ROTADAN KOPUK)
  +13526 ms SAG      D/C/E/F  93  93  97  93  komut 1000/   0  yon   -902  (ROTADAN KOPUK)
  +13536 ms SAG      D/C/E/F  95  94  95  91  komut 1000/   0  yon   -904  (ROTADAN KOPUK)
  +13548 ms SAG      D/C/E/F  94  92  93  90  komut 1000/   0  yon   -907  (ROTADAN KOPUK)
  +13560 ms SAG      D/C/E/F  96  90  92  90  komut 1000/   0  yon   -911  (ROTADAN KOPUK)
  +13571 ms SAG      D/C/E/F  94  88  91  91  komut 1000/   0  yon   -915  (ROTADAN KOPUK)
  +13582 ms SAG      D/C/E/F  96  88  93  83  komut 1000/   0  yon   -918  (ROTADAN KOPUK)
  +13592 ms SAG      D/C/E/F  93  86  93  40  komut 1000/   0  yon   -921  (ROTADAN KOPUK)
  +13602 ms SAG      D/C/E/F  94  85  91   0  komut 1000/   0  yon   -924  (ROTADAN KOPUK)
  +13612 ms SAG      D/C/E/F  95  83  92   6  komut 1000/   0  yon   -927  (ROTADAN KOPUK)
  +13622 ms SAG      D/C/E/F  95  82  89  51  komut 1000/   0  yon   -930  (ROTADAN KOPUK)
  +13632 ms SAG      D/C/E/F  93  80  87  92  komut 1000/   0  yon   -933  (ROTADAN KOPUK)
  +13642 ms SAG      D/C/E/F  95  80  78  92  komut 1000/   0  yon   -936  (ROTADAN KOPUK)
  +13652 ms SAG      D/C/E/F  92  80  32  92  komut 1000/   0  yon   -939  (ROTADAN KOPUK)
  +13654 ms SAG      D/C/E/F  92  80  32  92  komut 1000/   0  yon   -939  (ROTADAN KOPUK)
  +13664 ms SAG_BIT  D/C/E/F  91  81   0  89  komut    0/1000  yon   -943  (ROTADAN KOPUK)
  +13674 ms T        D/C/E/F  89  78  13  89  komut    0/1000  yon   -946  (ROTADAN KOPUK)
  +13684 ms T        D/C/E/F  88  77  61  87  komut    0/1000  yon   -948  (ROTADAN KOPUK)
  +13694 ms T        D/C/E/F  89  77  83  90  komut    0/1000  yon   -951  (ROTADAN KOPUK)
  +13706 ms T        D/C/E/F  90  18  84  90  komut    0/1000  yon   -953  (ROTADAN KOPUK)
  +13718 ms T        D/C/E/F  93   0  83  87  komut  395/1000  yon   -954  (ROTADAN KOPUK)
  +13728 ms T        D/C/E/F  90   0  84  90  komut  493/1000  yon   -955  (ROTADAN KOPUK)
  +13740 ms T        D/C/E/F  97   0  83  89  komut  632/1000  yon   -954  (ROTADAN KOPUK)
  +13750 ms T        D/C/E/F  90   0  85  86  komut  718/1000  yon   -954  (ROTADAN KOPUK)
  +13761 ms T        D/C/E/F  94   0  83  82  komut  742/1000  yon   -953  (ROTADAN KOPUK)
  +13773 ms T        D/C/E/F  97   0  85  90  komut  792/1000  yon   -952  (ROTADAN KOPUK)
  +13783 ms T        D/C/E/F  92   4  83  85  komut  835/1000  yon   -950  (ROTADAN KOPUK)
  +13793 ms T        D/C/E/F 100  22  83  90  komut  895/1000  yon   -949  (ROTADAN KOPUK)
  +13804 ms T        D/C/E/F  92  39  84  88  komut  923/1000  yon   -948  (ROTADAN KOPUK)
  +13816 ms T        D/C/E/F  95  57  85  90  komut  977/ 982  yon   -947  (ROTADAN KOPUK)
  +13827 ms T        D/C/E/F  92  67  84  90  komut 1000/ 932  yon   -947  (ROTADAN KOPUK)
  +13838 ms T        D/C/E/F  95  76  86  89  komut 1000/ 943  yon   -946  (ROTADAN KOPUK)
  +13850 ms T        D/C/E/F  97  81  86  87  komut 1000/ 920  yon   -946  (ROTADAN KOPUK)
  +13863 ms T        D/C/E/F  96  87  87  90  komut  994/ 965  yon   -945  (ROTADAN KOPUK)
  +13874 ms T        D/C/E/F  94  86  88  88  komut  992/ 967  yon   -945  (ROTADAN KOPUK)
  +13884 ms T        D/C/E/F  95  87  88  91  komut  985/ 974  yon   -945  (ROTADAN KOPUK)
  +13894 ms T        D/C/E/F  96  87  89  90  komut  982/ 977  yon   -945  (ROTADAN KOPUK)
  +13905 ms T        D/C/E/F  96  84  89  89  komut  982/ 977  yon   -945  (ROTADAN KOPUK)
  +13932 ms T        D/C/E/F  95  86  90  87  komut  973/ 986  yon   -945  (ROTADAN KOPUK)
  +13943 ms T        D/C/E/F  95  83  91  88  komut  932/1000  yon   -945  (ROTADAN KOPUK)
  +13957 ms T        D/C/E/F  93  82  90  90  komut  948/1000  yon   -945  (ROTADAN KOPUK)
  +13969 ms T        D/C/E/F  64  82  90  90  komut  900/1000  yon   -945  (ROTADAN KOPUK)
  +13979 ms T        D/C/E/F  61  79  90  89  komut  876/1000  yon   -945  (ROTADAN KOPUK)
  +13991 ms T        D/C/E/F  64  72  91  90  komut  866/1000  yon   -945  (ROTADAN KOPUK)
  +14001 ms T        D/C/E/F  78  72  89  88  komut  904/1000  yon   -945  (ROTADAN KOPUK)
  +14012 ms T        D/C/E/F  93  72  88  88  komut  949/1000  yon   -944  (ROTADAN KOPUK)
  +14023 ms T        D/C/E/F  93  76  88  86  komut  964/ 995  yon   -944  (ROTADAN KOPUK)
  +14033 ms T        D/C/E/F  55  77  87  87  komut  910/1000  yon   -944  (ROTADAN KOPUK)
  +14044 ms SOL_BAS  D/C/E/F   3  74  84  85  komut -1000/1000  yon   -944  (ROTADAN KOPUK)
  +14054 ms SOL      D/C/E/F   4  37  81  84  komut -1000/1000  yon   -943  (ROTADAN KOPUK)
  +14065 ms SOL      D/C/E/F  55   0  76  84  komut -1000/1000  yon   -943  (ROTADAN KOPUK)
  +14075 ms SOL      D/C/E/F  89  14  81  85  komut -1000/1000  yon   -943  (ROTADAN KOPUK)
  +14085 ms SOL      D/C/E/F  93  66  86  86  komut    0/1000  yon   -942  (ROTADAN KOPUK)
  +14095 ms SOL      D/C/E/F  95  81  87  90  komut    0/1000  yon   -942  (ROTADAN KOPUK)
  +14105 ms SOL      D/C/E/F  95  81  82  87  komut    0/1000  yon   -941  (ROTADAN KOPUK)
  +14115 ms SOL      D/C/E/F  91  79  83  86  komut    0/1000  yon   -939  (ROTADAN KOPUK)
  +14125 ms SOL      D/C/E/F  97  81  84  88  komut    0/1000  yon   -938  (ROTADAN KOPUK)
  +14135 ms SOL      D/C/E/F  97  86  86  86  komut    0/1000  yon   -936  (ROTADAN KOPUK)
  +14145 ms SOL      D/C/E/F  98  86  86  94  komut    0/1000  yon   -934  (ROTADAN KOPUK)
  +14155 ms SOL      D/C/E/F 100  87  82  88  komut    0/1000  yon   -932  (ROTADAN KOPUK)
  +14165 ms SOL      D/C/E/F 100  85  84  90  komut    0/1000  yon   -930  (ROTADAN KOPUK)
  +14175 ms SOL      D/C/E/F  97  83  82  90  komut    0/1000  yon   -927  (ROTADAN KOPUK)
  +14185 ms SOL      D/C/E/F  92  89  83  87  komut    0/1000  yon   -925  (ROTADAN KOPUK)
  +14195 ms SOL      D/C/E/F 100  88  83  91  komut    0/1000  yon   -922  (ROTADAN KOPUK)
  +14205 ms SOL      D/C/E/F  94  85  82  90  komut    0/1000  yon   -920  (ROTADAN KOPUK)
  +14216 ms SOL      D/C/E/F 100  88  81  88  komut    0/1000  yon   -917  (ROTADAN KOPUK)
  +14226 ms SOL      D/C/E/F  98  86  82  89  komut    0/1000  yon   -914  (ROTADAN KOPUK)
  +14236 ms SOL      D/C/E/F  96  86  82  87  komut    0/1000  yon   -912  (ROTADAN KOPUK)
  +14246 ms SOL      D/C/E/F 100  89  82  88  komut    0/1000  yon   -909  (ROTADAN KOPUK)
  +14256 ms SOL      D/C/E/F  97  88  83  89  komut    0/1000  yon   -906  (ROTADAN KOPUK)
  +14268 ms SOL      D/C/E/F 100  88  83  89  komut    0/1000  yon   -902  (ROTADAN KOPUK)
  +14278 ms SOL      D/C/E/F  96  89  82  89  komut    0/1000  yon   -899  (ROTADAN KOPUK)
  +14288 ms SOL      D/C/E/F 100  90  85  90  komut    0/1000  yon   -896  (ROTADAN KOPUK)
  +14298 ms SOL      D/C/E/F  96  90  85  89  komut    0/1000  yon   -893  (ROTADAN KOPUK)
  +14309 ms SOL      D/C/E/F  97  91  87  89  komut    0/1000  yon   -890  (ROTADAN KOPUK)
  +14319 ms SOL      D/C/E/F  94  90  86  89  komut    0/1000  yon   -887  (ROTADAN KOPUK)
  +14329 ms SOL      D/C/E/F  94  93  88  89  komut    0/1000  yon   -884  (ROTADAN KOPUK)
  +14340 ms SOL      D/C/E/F  59  93  89  91  komut    0/1000  yon   -881  (ROTADAN KOPUK)
  +14351 ms SOL      D/C/E/F  10  95  89  90  komut    0/1000  yon   -878  (ROTADAN KOPUK)
  +14362 ms SOL      D/C/E/F   0  94  91  89  komut    0/1000  yon   -874  (ROTADAN KOPUK)
  +14372 ms SOL      D/C/E/F  30  96  93  89  komut    0/1000  yon   -871  (ROTADAN KOPUK)
  +14382 ms SOL      D/C/E/F  83  93  93  89  komut    0/1000  yon   -868  (ROTADAN KOPUK)
  +14393 ms SOL      D/C/E/F  95  86  94  89  komut    0/1000  yon   -865  (ROTADAN KOPUK)
  +14401 ms SOL      D/C/E/F  96  46  94  90  komut    0/1000  yon   -863  (ROTADAN KOPUK)
  +14413 ms SOL_BIT  D/C/E/F  94   2  91  89  komut 1000/   0  yon   -858  (ROTADAN KOPUK)
  +14423 ms T        D/C/E/F  90   4  90  87  komut 1000/   0  yon   -856  (ROTADAN KOPUK)
  +14433 ms T        D/C/E/F  94  45  89  86  komut 1000/   0  yon   -853  (ROTADAN KOPUK)
  +14444 ms T        D/C/E/F  94  85  86  85  komut 1000/   0  yon   -850  (ROTADAN KOPUK)
  +14454 ms T        D/C/E/F  90  88  61  85  komut 1000/ 596  yon   -849  (ROTADAN KOPUK)
  +14464 ms T        D/C/E/F  93  91  31  88  komut 1000/ 514  yon   -848  (ROTADAN KOPUK)
  +14474 ms T        D/C/E/F  90  92  17  91  komut 1000/ 598  yon   -848  (ROTADAN KOPUK)
  +14485 ms T        D/C/E/F  92  92   7  96  komut 1000/ 663  yon   -848  (ROTADAN KOPUK)
  +14497 ms T        D/C/E/F  94  92  16  91  komut 1000/ 783  yon   -849  (ROTADAN KOPUK)
  +14509 ms T        D/C/E/F  91  89  26  95  komut 1000/ 861  yon   -850  (ROTADAN KOPUK)
  +14520 ms T        D/C/E/F  92  89  40  89  komut 1000/ 938  yon   -851  (ROTADAN KOPUK)
  +14530 ms T        D/C/E/F  91  85  62  94  komut  863/1000  yon   -852  (ROTADAN KOPUK)
  +14541 ms T        D/C/E/F  95  86  79  92  komut  815/1000  yon   -853  (ROTADAN KOPUK)
  +14551 ms T        D/C/E/F  94  80  87  90  komut  813/1000  yon   -855  (ROTADAN KOPUK)
  +14562 ms T        D/C/E/F  99  66  87  88  komut  822/1000  yon   -855  (ROTADAN KOPUK)
  +14573 ms T        D/C/E/F  96  51  87  88  komut  781/1000  yon   -855  (ROTADAN KOPUK)
  +14586 ms T        D/C/E/F  97  40  86  88  komut  759/1000  yon   -855  (ROTADAN KOPUK)
  +14596 ms T        D/C/E/F  98  35  84  89  komut  769/1000  yon   -855  (ROTADAN KOPUK)
  +14609 ms T        D/C/E/F  95  31  85  89  komut  774/1000  yon   -855  (ROTADAN KOPUK)
  +14621 ms T        D/C/E/F  95  31  83  90  komut  798/1000  yon   -855  (ROTADAN KOPUK)
  +14631 ms T        D/C/E/F  94  31  83  90  komut  821/1000  yon   -854  (ROTADAN KOPUK)
  +14641 ms T        D/C/E/F  94  33  82  90  komut  838/1000  yon   -854  (ROTADAN KOPUK)
  +14651 ms T        D/C/E/F  94  37  82  90  komut  870/1000  yon   -854  (ROTADAN KOPUK)
  +14663 ms T        D/C/E/F  95  42  81  90  komut  898/1000  yon   -853  (ROTADAN KOPUK)
  +14673 ms T        D/C/E/F  94  49  82  91  komut  924/1000  yon   -852  (ROTADAN KOPUK)
  +14684 ms T        D/C/E/F  93  63  81  87  komut  978/ 981  yon   -852  (ROTADAN KOPUK)
  +14695 ms T        D/C/E/F  95  68  81  90  komut 1000/ 958  yon   -851  (ROTADAN KOPUK)
  +14707 ms T        D/C/E/F  93  72  81  90  komut  992/ 967  yon   -851  (ROTADAN KOPUK)
  +14719 ms T        D/C/E/F  92  75  80  91  komut 1000/ 944  yon   -851  (ROTADAN KOPUK)
  +14729 ms T        D/C/E/F  90  76  80  92  komut 1000/ 942  yon   -850  (ROTADAN KOPUK)
  +14740 ms T        D/C/E/F  88  78  80  91  komut  985/ 974  yon   -850  (ROTADAN KOPUK)
  +14750 ms T        D/C/E/F  79  79  78  92  komut  949/1000  yon   -850  (ROTADAN KOPUK)
  +14762 ms T        D/C/E/F  76  79  77  91  komut  932/1000  yon   -850  (ROTADAN KOPUK)
  +14772 ms T        D/C/E/F  86  81  78  90  komut  967/ 992  yon   -850  (ROTADAN KOPUK)
  +14782 ms T        D/C/E/F  91  82  78  89  komut  962/ 997  yon   -851  (ROTADAN KOPUK)
  +14793 ms T        D/C/E/F  92  81  81  82  komut  976/ 983  yon   -851  (ROTADAN KOPUK)
  +14814 ms T        D/C/E/F  92  81  81  82  komut  976/ 983  yon   -851  (ROTADAN KOPUK)
  +14824 ms T        D/C/E/F  91  84  21  87  komut 1000/ 660  yon   -851 rota   -902 hata  +51  rota  5790 mm
  +14835 ms T        D/C/E/F  92  88   0  87  komut 1000/ 499  yon   -851 rota   -902 hata  +51  rota  5798 mm
  +14846 ms T        D/C/E/F  89  89  15  82  komut 1000/ 661  yon   -851 rota   -902 hata  +51  rota  5807 mm
  +14858 ms T        D/C/E/F  92  89  62  46  komut 1000/ 890  yon   -851 rota   -902 hata  +51  rota  5814 mm
  +14863 ms SAG_BAS  D/C/E/F  90  91  89  12  komut 1000/-1000  yon   -851 rota   -902 hata  +51  rota  5818 mm
  +14873 ms SAG      D/C/E/F  87  89  90   0  komut 1000/-1000  yon   -851 rota   -902 hata  +50  rota  5825 mm
  +14885 ms SAG      D/C/E/F  92  91  92  16  komut 1000/-1000  yon   -852 rota   -901 hata  +50  rota  5834 mm
  +14895 ms SAG      D/C/E/F  94  94  94  55  komut 1000/-1000  yon   -852 rota   -901 hata  +49  rota  5839 mm
  +14905 ms SAG      D/C/E/F  97  96  94  80  komut 1000/   0  yon   -853 rota   -902 hata  +49  rota  5842 mm
  +14916 ms SAG      D/C/E/F  97  95  94  89  komut 1000/   0  yon   -854 rota   -902 hata  +48  rota  5846 mm
  +14926 ms SAG      D/C/E/F  95  96  97  93  komut 1000/   0  yon   -855 rota   -901 hata  +46  rota  5853 mm
  +14936 ms SAG      D/C/E/F 100  97  97  97  komut 1000/   0  yon   -856 rota   -902 hata  +46  rota  5854 mm
  +14947 ms SAG      D/C/E/F  95  95  96  95  komut 1000/   0  yon   -858 rota   -901 hata  +43  rota  5862 mm
  +14958 ms SAG      D/C/E/F  96  97  97  94  komut 1000/   0  yon   -860 rota   -902 hata  +42  rota  5865 mm
  +14968 ms SAG      D/C/E/F  94  96  96  92  komut 1000/   0  yon   -862 rota   -902 hata  +40  rota  5868 mm
  +14978 ms SAG      D/C/E/F  93  95  97  99  komut 1000/   0  yon   -864 rota   -901 hata  +37  rota  5874 mm
  +14988 ms SAG      D/C/E/F 100  95  96  91  komut 1000/   0  yon   -866 rota   -902 hata  +36  rota  5877 mm
  +14998 ms SAG      D/C/E/F  94  92  95  91  komut 1000/   0  yon   -868 rota   -902 hata  +34  rota  5881 mm
  +15009 ms SAG      D/C/E/F  94  92  98  98  komut 1000/   0  yon   -870 rota   -902 hata  +31  rota  5885 mm
  +15019 ms SAG      D/C/E/F 100  90  95  93  komut 1000/   0  yon   -873 rota   -901 hata  +29  rota  5890 mm
  +15029 ms SAG      D/C/E/F  92  87  92  92  komut 1000/   0  yon   -875 rota   -902 hata  +27  rota  5893 mm
  +15039 ms SAG      D/C/E/F  93  89  94 100  komut 1000/   0  yon   -877 rota   -901 hata  +24  rota  5898 mm
  +15049 ms SAG      D/C/E/F  99  86  91  91  komut 1000/   0  yon   -880 rota   -902 hata  +22  rota  5901 mm
  +15059 ms SAG      D/C/E/F  89  82  93  94  komut 1000/   0  yon   -882 rota   -902 hata  +19  rota  5905 mm
  +15070 ms SAG      D/C/E/F  94  84  91  98  komut 1000/   0  yon   -885 rota   -902 hata  +17  rota  5909 mm
  +15080 ms SAG      D/C/E/F  96  79  89  90  komut 1000/   0  yon   -888 rota   -901 hata  +14  rota  5914 mm
  +15090 ms SAG      D/C/E/F  88  80  92  92  komut 1000/   0  yon   -890 rota   -902 hata  +12  rota  5917 mm
  +15100 ms SAG      D/C/E/F  96  82  89  97  komut 1000/   0  yon   -893 rota   -902 hata   +9  rota  5921 mm
  +15110 ms SAG      D/C/E/F  95  82  88  97  komut 1000/   0  yon   -895 rota   -901 hata   +6  rota  5926 mm
  +15121 ms SAG      D/C/E/F  94  82  86  89  komut 1000/   0  yon   -898 rota   -902 hata   +4  rota  5930 mm
  +15131 ms SAG      D/C/E/F  91  80  86  99  komut 1000/   0  yon   -900 rota   -902 hata   +2  rota  5934 mm
  +15141 ms SAG      D/C/E/F  95  82  84  90  komut 1000/   0  yon   -903 rota   -904 hata   +0  rota  5938 mm
  +15151 ms SAG      D/C/E/F  92  82  86  94  komut 1000/   0  yon   -906 rota   -905 hata   -2  rota  5942 mm
  +15162 ms SAG      D/C/E/F  92  81  84  93  komut 1000/   0  yon   -909 rota   -907 hata   -2  rota  5946 mm
  +15173 ms SAG      D/C/E/F  91  83  84  92  komut 1000/   0  yon   -913 rota   -911 hata   -2  rota  5950 mm
  +15183 ms SAG      D/C/E/F  93  81  84  95  komut 1000/   0  yon   -916 rota   -915 hata   -1  rota  5954 mm
  +15193 ms SAG      D/C/E/F  94  83  84  94  komut 1000/   0  yon   -919 rota   -920 hata   +1  rota  5958 mm
  +15203 ms SAG      D/C/E/F  94  83  84  94  komut 1000/   0  yon   -922 rota   -922 hata   +1  rota  5960 mm
  +15214 ms SAG      D/C/E/F  94  84  85  92  komut 1000/   0  yon   -925 rota   -922 hata   -3  rota  5960 mm
  +15225 ms SAG      D/C/E/F  94  84  86  93  komut 1000/   0  yon   -928 rota   -925 hata   -4  rota  5961 mm
  +15238 ms SAG      D/C/E/F  95  85  86  92  komut 1000/   0  yon   -932 rota   -934 hata   +2  rota  5967 mm
  +15249 ms SAG      D/C/E/F  94  86  84  91  komut 1000/   0  yon   -936 rota   -936 hata   +0  rota  5968 mm
  +15259 ms SAG      D/C/E/F  95  88  86  95  komut 1000/   0  yon   -939 rota   -936 hata   -3  rota  5968 mm
  +15269 ms SAG      D/C/E/F  95  89  86  94  komut 1000/   0  yon   -942 rota   -941 hata   -1  rota  5971 mm
  +15280 ms SAG      D/C/E/F  95  91  88  95  komut 1000/   0  yon   -945 rota   -948 hata   +4  rota  5975 mm
  +15290 ms SAG      D/C/E/F  94  91  87  93  komut 1000/   0  yon   -948 rota   -951 hata   +2  rota  5976 mm
  +15300 ms SAG      D/C/E/F  97  93  90  94  komut 1000/   0  yon   -951 rota   -951 hata   -1  rota  5976 mm
  +15312 ms SAG      D/C/E/F  96  96  92  92  komut 1000/   0  yon   -955 rota   -950 hata   -5  rota  5976 mm
  +15323 ms SAG      D/C/E/F  95  94  93  92  komut 1000/   0  yon   -959 rota   -954 hata   -4  rota  5978 mm
  +15333 ms SAG      D/C/E/F  96  96  94  92  komut 1000/   0  yon   -961 rota   -961 hata   -0  rota  5982 mm
  +15343 ms SAG      D/C/E/F  97  96  94  83  komut 1000/   0  yon   -964 rota   -964 hata   +0  rota  5984 mm
  +15353 ms SAG      D/C/E/F  96  97  94  38  komut 1000/   0  yon   -968 rota   -965 hata   -3  rota  5984 mm
  +15365 ms SAG      D/C/E/F  96  96  96   0  komut 1000/   0  yon   -971 rota   -969 hata   -2  rota  5988 mm
  +15375 ms SAG      D/C/E/F  97  95  97   3  komut 1000/   0  yon   -974 rota   -973 hata   -1  rota  5989 mm
  +15386 ms SAG      D/C/E/F  95  95  97  46  komut 1000/   0  yon   -978 rota   -979 hata   +2  rota  5995 mm
  +15398 ms SAG      D/C/E/F  95  94  97  91  komut 1000/   0  yon   -981 rota   -984 hata   +3  rota  5999 mm
  +15409 ms SAG      D/C/E/F  95  95  96  93  komut 1000/   0  yon   -984 rota   -987 hata   +3  rota  6003 mm
  +15420 ms SAG      D/C/E/F  93  93  18  94  komut 1000/   0  yon   -988 rota   -989 hata   +1  rota  6009 mm
  +15421 ms SAG      D/C/E/F  93  93  18  94  komut 1000/   0  yon   -988 rota   -989 hata   +1  rota  6009 mm
  +15431 ms SAG_BIT  D/C/E/F  94  90   0  93  komut    0/1000  yon   -991 rota   -991 hata   -0  rota  6012 mm
  +15441 ms T        D/C/E/F  93  88  22  94  komut    0/1000  yon   -994 rota   -992 hata   -2  rota  6016 mm
  +15452 ms T        D/C/E/F  88  85  72  90  komut    0/1000  yon   -997 rota   -992 hata   -5  rota  6020 mm
  +15462 ms T        D/C/E/F  89  66  91  93  komut    0/1000  yon   -999 rota   -993 hata   -6  rota  6023 mm
  +15475 ms T        D/C/E/F  90  21  95  91  komut    0/1000  yon  -1001 rota   -993 hata   -8  rota  6029 mm
  +15487 ms T        D/C/E/F  97   0  95  91  komut  449/1000  yon  -1002 rota   -993 hata   -9  rota  6032 mm
  +15497 ms T        D/C/E/F  95   0  96  94  komut  574/1000  yon  -1002 rota   -993 hata   -9  rota  6036 mm
  +15507 ms T        D/C/E/F  98   0  94  88  komut  645/1000  yon  -1002 rota   -993 hata   -9  rota  6040 mm
  +15517 ms T        D/C/E/F  99   0  93  95  komut  679/1000  yon  -1001 rota   -993 hata   -8  rota  6045 mm
  +15527 ms T        D/C/E/F  87   0  91  88  komut  686/1000  yon  -1000 rota   -993 hata   -8  rota  6050 mm
  +15539 ms T        D/C/E/F  97   0  92  90  komut  736/1000  yon   -999 rota   -992 hata   -7  rota  6055 mm
  +15549 ms T        D/C/E/F  97   0  91  92  komut  755/1000  yon   -998 rota   -992 hata   -6  rota  6061 mm
  +15559 ms T        D/C/E/F  96   3  87  85  komut  784/1000  yon   -997 rota   -992 hata   -5  rota  6065 mm
  +15571 ms T        D/C/E/F  88  19  84  88  komut  842/1000  yon   -996 rota   -992 hata   -4  rota  6071 mm
  +15582 ms T        D/C/E/F  88  30  78  84  komut  954/1000  yon   -995 rota   -992 hata   -3  rota  6077 mm
  +15594 ms T        D/C/E/F  83  48  85  91  komut  968/ 991  yon   -994 rota   -992 hata   -2  rota  6084 mm
  +15604 ms T        D/C/E/F  98  73  85  91  komut 1000/ 925  yon   -993 rota   -992 hata   -2  rota  6091 mm
  +15615 ms T        D/C/E/F  92  76  82  91  komut 1000/ 932  yon   -993 rota   -992 hata   -1  rota  6098 mm
  +15627 ms T        D/C/E/F  97  80  82  91  komut 1000/ 935  yon   -992 rota   -992 hata   -1  rota  6105 mm
  +15639 ms T        D/C/E/F  93  80  79  92  komut 1000/ 946  yon   -992 rota   -992 hata   -0  rota  6114 mm
  +15649 ms T        D/C/E/F  96  81  75  93  komut 1000/ 940  yon   -992 rota   -992 hata   -0  rota  6121 mm
  +15660 ms T        D/C/E/F  96  83  74  91  komut 1000/ 913  yon   -992 rota   -992 hata   -0  rota  6130 mm
  +15672 ms T        D/C/E/F  97  83  72  90  komut 1000/ 936  yon   -992 rota   -992 hata   -0  rota  6136 mm
  +15683 ms T        D/C/E/F  95  84  70  91  komut 1000/ 928  yon   -992 rota   -992 hata   -0  rota  6145 mm
  +15696 ms T        D/C/E/F  94  83  69  91  komut 1000/ 919  yon   -992 rota   -992 hata   -0  rota  6154 mm
  +15716 ms T        D/C/E/F  94  83  68  90  komut 1000/ 927  yon   -992 rota   -992 hata   -0  rota  6156 mm
  +15728 ms T        D/C/E/F  93  83  71  91  komut  997/ 962  yon   -992 rota   -992 hata   -1  rota  6178 mm
  +15739 ms T        D/C/E/F  93  82  73  92  komut  980/ 979  yon   -993 rota   -992 hata   -1  rota  6186 mm
  +15750 ms T        D/C/E/F  92  82  76  90  komut  967/ 992  yon   -993 rota   -992 hata   -1  rota  6195 mm
  +15761 ms T        D/C/E/F  93  81  77  90  komut  928/1000  yon   -993 rota   -992 hata   -1  rota  6204 mm
  +15771 ms T        D/C/E/F  93  81  80  90  komut  956/1000  yon   -993 rota   -992 hata   -2  rota  6211 mm
  +15781 ms T        D/C/E/F  93  80  82  90  komut  963/ 996  yon   -994 rota   -992 hata   -1  rota  6219 mm
  +15793 ms T        D/C/E/F  93  80  84  90  komut  978/ 981  yon   -994 rota   -993 hata   -1  rota  6228 mm
  +15805 ms T        D/C/E/F  92  81  85  90  komut  978/ 981  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15817 ms T        D/C/E/F  92  82  86  91  komut  982/ 977  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15828 ms T        D/C/E/F  92  83  87  91  komut  985/ 974  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15839 ms T        D/C/E/F  90  82  87  90  komut  980/ 979  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15850 ms T        D/C/E/F  93  84  87  90  komut  980/ 979  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15861 ms T        D/C/E/F  92  85  89  89  komut  986/ 973  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15872 ms T        D/C/E/F  93  86  88  90  komut  990/ 969  yon   -994 rota   -993 hata   -0  rota  6232 mm
  +15882 ms T        D/C/E/F  95  86  89  91  komut  985/ 974  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15894 ms T        D/C/E/F  93  86  88  89  komut  977/ 982  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15904 ms T        D/C/E/F  91  85  90  91  komut  986/ 973  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15917 ms T        D/C/E/F  94  86  88  89  komut  984/ 975  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15928 ms T        D/C/E/F  90  89  87  88  komut  983/ 976  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15939 ms T        D/C/E/F  95  88  87  89  komut  982/ 977  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15950 ms T        D/C/E/F  95  90  86  89  komut  984/ 975  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15961 ms T        D/C/E/F  93  90  84  91  komut 1000/ 958  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15973 ms T        D/C/E/F  94  89  83  91  komut 1000/ 946  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15983 ms T        D/C/E/F  96  88  84  92  komut  952/1000  yon   -993 rota   -993 hata   -0  rota  6232 mm
  +15995 ms T        D/C/E/F  93  88  86  91  komut  961/ 998  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16006 ms T        D/C/E/F  95  87  86  90  komut  971/ 988  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16017 ms T        D/C/E/F  96  86  85  90  komut  975/ 984  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16028 ms T        D/C/E/F  96  84  84  89  komut  978/ 981  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16039 ms T        D/C/E/F  94  82  83  89  komut  973/ 986  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16050 ms T        D/C/E/F  96  82  81  90  komut  978/ 981  yon   -994 rota   -994 hata   -0  rota  6240 mm
  +16062 ms T        D/C/E/F  94  81  77  90  komut  984/ 975  yon   -994 rota   -994 hata   -0  rota  6240 mm
  +16072 ms T        D/C/E/F  93  79  78  90  komut  985/ 974  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16083 ms T        D/C/E/F  91  77  77  90  komut  978/ 981  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16093 ms T        D/C/E/F  94  76  78  90  komut  977/ 982  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16104 ms T        D/C/E/F  89  74  76  86  komut  981/ 978  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16116 ms T        D/C/E/F  88  74  73  85  komut  980/ 979  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16127 ms T        D/C/E/F  92  76  75  88  komut  977/ 982  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16138 ms T        D/C/E/F  94  77  76  88  komut  982/ 977  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16150 ms T        D/C/E/F  93  76  76  88  komut  977/ 982  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16162 ms T        D/C/E/F  93  76  77  89  komut  975/ 984  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16173 ms T        D/C/E/F  94  77  77  83  komut  976/ 983  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16184 ms T        D/C/E/F  94  79  78  70  komut 1000/ 928  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16195 ms T        D/C/E/F  93  78  76  70  komut 1000/ 930  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16207 ms T        D/C/E/F  94  79  78  74  komut 1000/ 944  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16218 ms T        D/C/E/F  93  79  76  73  komut 1000/ 943  yon   -994 rota   -994 hata   +0  rota  6240 mm
  +16228 ms SAG_BAS  D/C/E/F  92  79  66  17  komut 1000/-1000  yon   -994 rota   -994 hata   +0  rota  6243 mm
  +16239 ms SAG      D/C/E/F  90  80  12   0  komut 1000/-1000  yon   -994 rota   -994 hata   +0  rota  6252 mm
  +16249 ms SAG      D/C/E/F  91  80   0  30  komut 1000/-1000  yon   -994 rota   -994 hata   +0  rota  6259 mm
  +16259 ms SAG      D/C/E/F  91  81  33  80  komut 1000/-1000  yon   -994 rota   -994 hata   -0  rota  6266 mm
  +16269 ms SAG      D/C/E/F  88  84  82  86  komut 1000/-1000  yon   -995 rota   -993 hata   -1  rota  6272 mm
  +16279 ms SAG      D/C/E/F  94  91  87  86  komut 1000/   0  yon   -995 rota   -993 hata   -2  rota  6276 mm
  +16289 ms SAG      D/C/E/F  94  93  86  87  komut 1000/   0  yon   -996 rota   -993 hata   -3  rota  6280 mm
  +16299 ms SAG      D/C/E/F  88  90  87  87  komut 1000/   0  yon   -997 rota   -992 hata   -5  rota  6285 mm
  +16309 ms SAG      D/C/E/F  94  93  91  89  komut 1000/   0  yon   -998 rota   -993 hata   -5  rota  6287 mm
  +16319 ms SAG      D/C/E/F  97  98  97  96  komut 1000/   0  yon  -1000 rota   -992 hata   -7  rota  6292 mm
  +16329 ms SAG      D/C/E/F  96  99  96  96  komut 1000/   0  yon  -1001 rota   -992 hata   -9  rota  6296 mm
  +16339 ms SAG      D/C/E/F  99  99  97  91  komut 1000/   0  yon  -1003 rota   -993 hata  -10  rota  6299 mm
  +16349 ms SAG      D/C/E/F  95  97  97  95  komut 1000/   0  yon  -1005 rota   -992 hata  -13  rota  6304 mm
  +16359 ms SAG      D/C/E/F 100  98  96  90  komut 1000/   0  yon  -1007 rota   -992 hata  -15  rota  6308 mm
  +16369 ms SAG      D/C/E/F  94  97 100  92  komut 1000/   0  yon  -1009 rota   -992 hata  -17  rota  6312 mm
  +16380 ms SAG      D/C/E/F 100  98  99 100  komut 1000/   0  yon  -1012 rota   -992 hata  -20  rota  6316 mm
  +16390 ms SAG      D/C/E/F  95  97  98  89  komut 1000/   0  yon  -1014 rota   -992 hata  -22  rota  6320 mm
  +16400 ms SAG      D/C/E/F  96  99 100  98  komut 1000/   0  yon  -1017 rota   -991 hata  -26  rota  6324 mm
  +16410 ms SAG      D/C/E/F 100  98  96  88  komut 1000/   0  yon  -1019 rota   -991 hata  -29  rota  6328 mm
  +16420 ms SAG      D/C/E/F  95  96  97  95  komut 1000/   0  yon  -1022 rota   -999 hata  -23  rota  6252 mm
  +16430 ms SAG      D/C/E/F  96  96 100  95  komut 1000/   0  yon  -1025  (ROTADAN KOPUK)
  +16441 ms SAG      D/C/E/F  99  96  96  87  komut 1000/   0  yon  -1027  (ROTADAN KOPUK)
  +16451 ms SAG      D/C/E/F  90  93  98  99  komut 1000/   0  yon  -1030  (ROTADAN KOPUK)
  +16462 ms SAG      D/C/E/F  97  94  98  91  komut 1000/   0  yon  -1033  (ROTADAN KOPUK)
  +16473 ms SAG      D/C/E/F  90  90  96  96  komut 1000/   0  yon  -1036  (ROTADAN KOPUK)
  +16483 ms SAG      D/C/E/F  97  89  98  93  komut 1000/   0  yon  -1038  (ROTADAN KOPUK)
  +16493 ms SAG      D/C/E/F  89  87  96  91  komut 1000/   0  yon  -1041  (ROTADAN KOPUK)
  +16503 ms SAG      D/C/E/F  95  87  94  97  komut 1000/   0  yon  -1044  (ROTADAN KOPUK)
  +16514 ms SAG      D/C/E/F  91  86  94  88  komut 1000/   0  yon  -1047  (ROTADAN KOPUK)
  +16524 ms SAG      D/C/E/F  92  85  93  96  komut 1000/   0  yon  -1050  (ROTADAN KOPUK)
  +16534 ms SAG      D/C/E/F  94  86  92  90  komut 1000/   0  yon  -1053 rota  -1082 hata  +29  rota  5599 mm
  +16544 ms SAG      D/C/E/F  93  84  90  92  komut 1000/   0  yon  -1056 rota  -1082 hata  +26  rota  5595 mm
  +16554 ms SAG      D/C/E/F  95  82  89  93  komut 1000/   0  yon  -1059 rota  -1082 hata  +23  rota  5591 mm
  +16565 ms SAG      D/C/E/F  93  81  90  58  komut 1000/   0  yon  -1062 rota  -1082 hata  +20  rota  5587 mm
  +16585 ms SAG      D/C/E/F  94  83  87   0  komut 1000/   0  yon  -1068 rota  -1082 hata  +14  rota  5580 mm
  +16595 ms SAG      D/C/E/F  94  85  85  39  komut 1000/   0  yon  -1071 rota  -1082 hata  +11  rota  5576 mm
  +16605 ms SAG      D/C/E/F  95  84  86  86  komut 1000/   0  yon  -1074 rota  -1082 hata   +8  rota  5572 mm
  +16616 ms SAG      D/C/E/F  94  85  85  90  komut 1000/   0  yon  -1077 rota  -1082 hata   +5  rota  5568 mm
  +16626 ms SAG      D/C/E/F  93  84  84  92  komut 1000/   0  yon  -1081 rota  -1082 hata   +2  rota  5560 mm
  +16631 ms SAG      D/C/E/F  93  84  44  92  komut 1000/   0  yon  -1082 rota  -1082 hata   +0  rota  5556 mm
  +16643 ms SAG_BIT  D/C/E/F  93  84   0  91  komut    0/1000  yon  -1086 rota  -1082 hata   -4  rota  5544 mm
  +16653 ms T        D/C/E/F  94  85   5  90  komut    0/1000  yon  -1089 rota  -1082 hata   -7  rota  5535 mm
  +16664 ms T        D/C/E/F  91  83  55  90  komut    0/1000  yon  -1092 rota  -1083 hata   -9  rota  5532 mm
  +16675 ms T        D/C/E/F  92  55  79  88  komut    0/1000  yon  -1094 rota  -1082 hata  -12  rota  5528 mm
  +16685 ms T        D/C/E/F  95  15  82  90  komut    0/1000  yon  -1096 rota  -1082 hata  -14  rota  5523 mm
  +16695 ms T        D/C/E/F 100   0  83  85  komut  408/1000  yon  -1097 rota  -1082 hata  -15  rota  5520 mm
  +16706 ms T        D/C/E/F  96   0  82  90  komut  526/1000  yon  -1097 rota  -1082 hata  -15  rota  5516 mm
  +16716 ms T        D/C/E/F 100   1  82  86  komut  630/1000  yon  -1097 rota  -1082 hata  -15  rota  5511 mm
  +16727 ms T        D/C/E/F 100   2  86  89  komut  727/1000  yon  -1096 rota  -1082 hata  -14  rota  5506 mm
  +16738 ms T        D/C/E/F  96   2  82  90  komut  739/1000  yon  -1096 rota  -1082 hata  -14  rota  5502 mm
  +16749 ms T        D/C/E/F  96   0  85  91  komut  780/1000  yon  -1095 rota  -1082 hata  -13  rota  5498 mm
  +16760 ms T        D/C/E/F 100   0  84  83  komut  778/1000  yon  -1093 rota  -1082 hata  -11  rota  5493 mm
  +16771 ms T        D/C/E/F  91   6  83  85  komut  778/1000  yon  -1092 rota  -1082 hata  -10  rota  5488 mm
  +16781 ms T        D/C/E/F  91  17  81  84  komut  835/1000  yon  -1091 rota  -1082 hata   -9  rota  5482 mm
  +16794 ms T        D/C/E/F  89  26  86  85  komut  852/1000  yon  -1090 rota  -1082 hata   -8  rota  5475 mm
  +16804 ms T        D/C/E/F  97  34  89  92  komut  856/1000  yon  -1089 rota  -1082 hata   -7  rota  5469 mm
  +16815 ms T        D/C/E/F  95  41  87  89  komut  876/1000  yon  -1089 rota  -1082 hata   -7  rota  5463 mm
  +16826 ms T        D/C/E/F  96  50  88  86  komut  934/1000  yon  -1088 rota  -1082 hata   -6  rota  5454 mm
  +16836 ms T        D/C/E/F  91  60  89  90  komut  960/ 999  yon  -1088 rota  -1082 hata   -5  rota  5448 mm
  +16848 ms T        D/C/E/F  93  68  90  88  komut  973/ 986  yon  -1087 rota  -1082 hata   -5  rota  5440 mm
  +16859 ms T        D/C/E/F  91  80  89  89  komut 1000/ 947  yon  -1086 rota  -1082 hata   -4  rota  5434 mm
  +16870 ms T        D/C/E/F  90  81  87  83  komut 1000/ 950  yon  -1086 rota  -1082 hata   -4  rota  5427 mm
  +16881 ms T        D/C/E/F  90  83  88  84  komut 1000/ 948  yon  -1086 rota  -1082 hata   -4  rota  5420 mm
  +16893 ms T        D/C/E/F  91  86  87  89  komut 1000/ 958  yon  -1085 rota  -1082 hata   -4  rota  5409 mm
  +16904 ms T        D/C/E/F  89  86  87  89  komut  971/ 988  yon  -1085 rota  -1081 hata   -4  rota  5401 mm
  +16916 ms T        D/C/E/F  89  85  86  90  komut  972/ 987  yon  -1085 rota  -1081 hata   -4  rota  5393 mm
  +16927 ms T        D/C/E/F  92  82  85  89  komut  965/ 994  yon  -1086 rota  -1081 hata   -5  rota  5383 mm
  +16939 ms T        D/C/E/F  82  79  88  87  komut  935/1000  yon  -1086 rota  -1081 hata   -5  rota  5375 mm
  +16942 ms SOL_BAS  D/C/E/F  29  79  88  89  komut -1000/1000  yon  -1086 rota  -1081 hata   -5  rota  5371 mm
  +16955 ms SOL      D/C/E/F   0  50  87  84  komut -1000/1000  yon  -1086 rota  -1081 hata   -4  rota  5363 mm
  +16965 ms SOL      D/C/E/F  27   3  87  86  komut -1000/1000  yon  -1086 rota  -1082 hata   -4  rota  5356 mm
  +16975 ms SOL      D/C/E/F  80   1  89  86  komut -1000/1000  yon  -1085 rota  -1082 hata   -3  rota  5349 mm
  +16985 ms SOL      D/C/E/F  89  52  85  88  komut    0/1000  yon  -1085 rota  -1083 hata   -2  rota  5344 mm
  +16996 ms SOL      D/C/E/F  91  89  82  91  komut    0/1000  yon  -1084 rota  -1083 hata   -1  rota  5338 mm
  +17006 ms SOL      D/C/E/F  97  85  85  89  komut    0/1000  yon  -1083 rota  -1083 hata   -1  rota  5335 mm
  +17016 ms SOL      D/C/E/F  99  87  88  89  komut    0/1000  yon  -1082 rota  -1083 hata   +1  rota  5330 mm
  +17027 ms SOL      D/C/E/F  97  87  88  85  komut    0/1000  yon  -1080 rota  -1082 hata   +1  rota  5326 mm
  +17037 ms SOL      D/C/E/F 100  87  88  90  komut    0/1000  yon  -1079 rota  -1081 hata   +2  rota  5321 mm
  +17047 ms SOL      D/C/E/F 100  86  89  92  komut    0/1000  yon  -1077 rota  -1079 hata   +3  rota  5317 mm
  +17057 ms SOL      D/C/E/F  98  85  85  84  komut    0/1000  yon  -1075 rota  -1078 hata   +3  rota  5313 mm
  +17068 ms SOL      D/C/E/F 100  88  85  91  komut    0/1000  yon  -1072 rota  -1074 hata   +2  rota  5308 mm
  +17078 ms SOL      D/C/E/F 100  88  87  88  komut    0/1000  yon  -1070 rota  -1072 hata   +2  rota  5305 mm
  +17089 ms SOL      D/C/E/F  94  84  80  85  komut    0/1000  yon  -1067 rota  -1066 hata   -1  rota  5300 mm
  +17099 ms SOL      D/C/E/F 100  87  85  87  komut    0/1000  yon  -1065 rota  -1061 hata   -4  rota  5296 mm
  +17110 ms SOL      D/C/E/F  99  87  82  91  komut    0/1000  yon  -1062 rota  -1061 hata   -1  rota  5296 mm
  +17120 ms SOL      D/C/E/F 100  87  83  84  komut    0/1000  yon  -1059 rota  -1061 hata   +2  rota  5296 mm
  +17130 ms SOL      D/C/E/F 100  87  83  92  komut    0/1000  yon  -1057 rota  -1057 hata   -1  rota  5293 mm
  +17140 ms SOL      D/C/E/F  99  81  81  87  komut    0/1000  yon  -1054 rota  -1051 hata   -3  rota  5290 mm
  +17151 ms SOL      D/C/E/F  99  83  83  86  komut    0/1000  yon  -1052 rota  -1048 hata   -4  rota  5288 mm
  +17161 ms SOL      D/C/E/F  97  85  83  87  komut    0/1000  yon  -1049 rota  -1048 hata   -1  rota  5288 mm
  +17171 ms SOL      D/C/E/F  97  85  82  89  komut    0/1000  yon  -1046 rota  -1048 hata   +2  rota  5288 mm
  +17181 ms SOL      D/C/E/F  98  85  82  89  komut    0/1000  yon  -1043 rota  -1048 hata   +5  rota  5288 mm
  +17191 ms SOL      D/C/E/F  96  86  82  90  komut    0/1000  yon  -1040 rota  -1041 hata   +2  rota  5284 mm
  +17203 ms SOL      D/C/E/F  95  86  82  88  komut    0/1000  yon  -1036 rota  -1036 hata   -1  rota  5281 mm
  +17213 ms SOL      D/C/E/F  96  86  83  88  komut    0/1000  yon  -1034 rota  -1033 hata   -0  rota  5280 mm
  +17223 ms SOL      D/C/E/F  93  87  84  88  komut    0/1000  yon  -1030 rota  -1034 hata   +3  rota  5280 mm
  +17233 ms SOL      D/C/E/F  93  89  85  89  komut    0/1000  yon  -1028 rota  -1029 hata   +1  rota  5277 mm
  +17244 ms SOL      D/C/E/F  77  89  86  88  komut    0/1000  yon  -1024 rota  -1022 hata   -2  rota  5273 mm
  +17254 ms SOL      D/C/E/F   0  90  88  90  komut    0/1000  yon  -1021 rota  -1020 hata   -2  rota  5272 mm
  +17265 ms SOL      D/C/E/F   0  91  87  89  komut    0/1000  yon  -1018 rota  -1020 hata   +2  rota  5272 mm
  +17275 ms SOL      D/C/E/F  37  92  87  90  komut    0/1000  yon  -1015 rota  -1017 hata   +2  rota  5270 mm
  +17286 ms SOL      D/C/E/F  89  92  90  89  komut    0/1000  yon  -1012 rota  -1008 hata   -4  rota  5264 mm
  +17296 ms SOL      D/C/E/F  95  91  90  89  komut    0/1000  yon  -1009 rota  -1009 hata   +0  rota  5264 mm
  +17306 ms SOL      D/C/E/F  96  59  91  90  komut    0/1000  yon  -1006 rota  -1009 hata   +4  rota  5264 mm
  +17311 ms SOL      D/C/E/F  96  12  92  90  komut    0/1000  yon  -1004 rota  -1008 hata   +4  rota  5264 mm
  +17324 ms SOL_BIT  D/C/E/F  90   0  86  88  komut 1000/   0  yon  -1000 rota  -1002 hata   +1  rota  5258 mm
  +17337 ms T        D/C/E/F  81  15  84  80  komut 1000/   0  yon   -997 rota   -998 hata   +1  rota  5253 mm
  +17347 ms T        D/C/E/F  89  60  82  80  komut 1000/   0  yon   -994 rota   -995 hata   +1  rota  5249 mm
  +17360 ms T        D/C/E/F  89  89  29  82  komut 1000/   0  yon   -991 rota   -993 hata   +2  rota  5243 mm
  +17370 ms T        D/C/E/F  90  92   5  84  komut 1000/ 356  yon   -991 rota   -993 hata   +2  rota  5241 mm
  +17381 ms T        D/C/E/F  94  95   0  89  komut 1000/ 403  yon   -990 rota   -992 hata   +2  rota  5236 mm
  +17392 ms T        D/C/E/F  96  95   0  97  komut 1000/ 578  yon   -990 rota   -992 hata   +2  rota  5231 mm
  +17402 ms T        D/C/E/F  95  95   0  85  komut 1000/ 653  yon   -991 rota   -992 hata   +1  rota  5227 mm
  +17413 ms T        D/C/E/F  98  95   0  95  komut 1000/ 651  yon   -991 rota   -992 hata   +1  rota  5222 mm
  +17425 ms T        D/C/E/F  92  94   0  93  komut 1000/ 677  yon   -992 rota   -992 hata   +0  rota  5217 mm
  +17437 ms T        D/C/E/F  93  92   2  86  komut 1000/ 714  yon   -993 rota   -993 hata   -1  rota  5210 mm
  +17448 ms T        D/C/E/F  90  88   9  96  komut 1000/ 816  yon   -994 rota   -993 hata   -1  rota  5205 mm
  +17459 ms T        D/C/E/F  93  85  23  86  komut 1000/ 895  yon   -995 rota   -993 hata   -2  rota  5200 mm
  +17470 ms T        D/C/E/F  89  83  39  84  komut  986/ 973  yon   -996 rota   -994 hata   -3  rota  5193 mm
  +17495 ms T        D/C/E/F  91  80  59  84  komut  899/1000  yon   -997 rota   -994 hata   -3  rota  5189 mm
  +17508 ms T        D/C/E/F  95  62  85  85  komut  738/1000  yon   -999 rota   -994 hata   -5  rota  5176 mm
  +17519 ms T        D/C/E/F 100  48  86  87  komut  761/1000  yon   -999 rota   -994 hata   -5  rota  5176 mm
  +17530 ms T        D/C/E/F  93  37  85  91  komut  733/1000  yon  -1000 rota   -994 hata   -5  rota  5176 mm
  +17540 ms T        D/C/E/F  97  30  83  87  komut  716/1000  yon  -1000 rota   -994 hata   -5  rota  5176 mm
  +17550 ms T        D/C/E/F  94  26  83  89  komut  749/1000  yon  -1000 rota   -994 hata   -5  rota  5176 mm
  +17562 ms T        D/C/E/F  97  24  82  88  komut  770/1000  yon   -999 rota   -994 hata   -5  rota  5176 mm
  +17574 ms T        D/C/E/F  93  25  82  90  komut  789/1000  yon   -999 rota   -994 hata   -5  rota  5176 mm
  +17585 ms T        D/C/E/F  94  28  81  88  komut  823/1000  yon   -998 rota   -994 hata   -4  rota  5176 mm
  +17597 ms T        D/C/E/F  93  31  81  87  komut  836/1000  yon   -998 rota   -994 hata   -3  rota  5176 mm
  +17607 ms T        D/C/E/F  95  35  82  89  komut  855/1000  yon   -997 rota   -994 hata   -3  rota  5176 mm
  +17619 ms T        D/C/E/F  94  40  81  88  komut  883/1000  yon   -997 rota   -994 hata   -2  rota  5176 mm
  +17630 ms T        D/C/E/F  93  47  81  90  komut  944/1000  yon   -996 rota   -994 hata   -2  rota  5176 mm
  +17641 ms T        D/C/E/F  92  62  82  88  komut 1000/ 956  yon   -995 rota   -994 hata   -1  rota  5176 mm
  +17651 ms T        D/C/E/F  93  67  81  91  komut 1000/ 939  yon   -995 rota   -994 hata   -0  rota  5175 mm
  +17662 ms T        D/C/E/F  93  74  80  90  komut 1000/ 925  yon   -994 rota   -994 hata   +0  rota  5168 mm
  +17674 ms T        D/C/E/F  91  77  77  90  komut 1000/ 924  yon   -994 rota   -994 hata   +0  rota  5161 mm
  +17684 ms T        D/C/E/F  92  77  80  90  komut  989/ 970  yon   -994 rota   -994 hata   +0  rota  5160 mm
  +17695 ms T        D/C/E/F  89  59  80  74  komut  922/1000  yon   -993 rota   -993 hata   -0  rota  5152 mm
  +17706 ms T        D/C/E/F  91  17  81  69  komut  702/1000  yon   -993 rota   -993 hata   -0  rota  5152 mm
  +17718 ms T        D/C/E/F  89   0  83  70  komut  544/1000  yon   -993 rota   -993 hata   -0  rota  5152 mm
  +17730 ms T        D/C/E/F  70  43  85  92  komut  764/1000  yon   -993 rota   -993 hata   -0  rota  5152 mm
  +17734 ms SOL_BAS  D/C/E/F  23  43  86  92  komut -1000/1000  yon   -993 rota   -993 hata   -0  rota  5152 mm
  +17745 ms SOL      D/C/E/F   0  82  83  90  komut -1000/1000  yon   -993 rota   -993 hata   -0  rota  5146 mm
  +17759 ms SOL      D/C/E/F   1  86  82  84  komut -1000/1000  yon   -993 rota   -992 hata   -1  rota  5137 mm
  +17769 ms SOL      D/C/E/F  70  94  85  95  komut -1000/1000  yon   -992 rota   -991 hata   -1  rota  5132 mm
  +17779 ms SOL      D/C/E/F  95  96  91  92  komut    0/1000  yon   -991 rota   -991 hata   -1  rota  5128 mm
  +17790 ms SOL      D/C/E/F  96  99  96  96  komut    0/1000  yon   -989 rota   -989 hata   -0  rota  5123 mm
  +17800 ms SOL      D/C/E/F 100 100  96  92  komut    0/1000  yon   -988 rota   -988 hata   +0  rota  5118 mm
  +17811 ms SOL      D/C/E/F  98  99  97  93  komut    0/1000  yon   -985 rota   -986 hata   +0  rota  5113 mm
  +17822 ms SOL      D/C/E/F  97  98  97  94  komut    0/1000  yon   -983 rota   -983 hata   -0  rota  5110 mm
  +17832 ms SOL      D/C/E/F 100 100  98  90  komut    0/1000  yon   -981 rota   -980 hata   -1  rota  5105 mm
  +17842 ms SOL      D/C/E/F  98  98  97  97  komut    0/1000  yon   -978 rota   -977 hata   -2  rota  5100 mm
  +17852 ms SOL      D/C/E/F  80  95  96  92  komut    0/1000  yon   -975 rota   -973 hata   -2  rota  5098 mm
  +17862 ms SOL      D/C/E/F  58  98  98  91  komut    0/1000  yon   -973 rota   -972 hata   -1  rota  5096 mm
  +17873 ms SOL      D/C/E/F  30  97  98  95  komut    0/1000  yon   -970 rota   -972 hata   +2  rota  5096 mm
  +17883 ms SOL      D/C/E/F   0  94  95  92  komut    0/1000  yon   -967 rota   -969 hata   +2  rota  5093 mm
  +17893 ms SOL      D/C/E/F   8  96  95  96  komut    0/1000  yon   -965 rota   -966 hata   +1  rota  5089 mm
  +17903 ms SOL      D/C/E/F  43  92  97  88  komut    0/1000  yon   -962 rota   -962 hata   +0  rota  5086 mm
  +17913 ms SOL      D/C/E/F  88  92  94  93  komut    0/1000  yon   -960 rota   -959 hata   -1  rota  5081 mm
  +17923 ms SOL      D/C/E/F  97  90  95  92  komut    0/1000  yon   -957 rota   -956 hata   -1  rota  5078 mm
  +17933 ms SOL      D/C/E/F  98  75  95  90  komut    0/1000  yon   -954 rota   -954 hata   -0  rota  5074 mm
  +17937 ms SOL      D/C/E/F  98  32  95  90  komut    0/1000  yon   -952 rota   -952 hata   -0  rota  5072 mm
  +17947 ms SOL_BIT  D/C/E/F  96   0  92  88  komut 1000/ 150  yon   -949 rota   -950 hata   +1  rota  5069 mm
  +17958 ms T        D/C/E/F  92   0  90  85  komut 1000/ 150  yon   -947 rota   -949 hata   +2  rota  5065 mm
  +17969 ms T        D/C/E/F  94  32  88  87  komut 1000/ 150  yon   -944 rota   -948 hata   +4  rota  5061 mm
  +17979 ms T        D/C/E/F  92  72  86  87  komut 1000/ 150  yon   -941 rota   -947 hata   +6  rota  5057 mm
  +17991 ms T        D/C/E/F  94  82  70  91  komut 1000/ 646  yon   -939 rota   -947 hata   +8  rota  5051 mm
  +18002 ms T        D/C/E/F  90  83  17  92  komut 1000/ 428  yon   -938 rota   -947 hata   +9  rota  5048 mm
  +18014 ms T        D/C/E/F  92  83   6  94  komut 1000/ 588  yon   -938 rota   -947 hata   +9  rota  5044 mm
  +18024 ms T        D/C/E/F  92  81   2  97  komut 1000/ 660  yon   -938 rota   -947 hata   +9  rota  5039 mm
  +18035 ms T        D/C/E/F  87  83   3  93  komut 1000/ 694  yon   -939 rota   -947 hata   +8  rota  5032 mm
  +18047 ms T        D/C/E/F  88  83   4 100  komut 1000/ 707  yon   -939 rota   -947 hata   +8  rota  5027 mm
  +18059 ms T        D/C/E/F  94  84  10  88  komut 1000/ 771  yon   -940 rota   -947 hata   +7  rota  5022 mm
  +18069 ms T        D/C/E/F  89  83  30 100  komut 1000/ 931  yon   -941 rota   -947 hata   +6  rota  5015 mm
  +18079 ms T        D/C/E/F  91  83  53  90  komut  921/1000  yon   -942 rota   -947 hata   +5  rota  5010 mm
  +18091 ms T        D/C/E/F  92  81  72  95  komut  852/1000  yon   -943 rota   -947 hata   +4  rota  5002 mm
  +18102 ms T        D/C/E/F  92  79  82  90  komut  887/1000  yon   -944 rota   -947 hata   +3  rota  4996 mm
  +18112 ms T        D/C/E/F  94  53  83  92  komut  740/1000  yon   -944 rota   -947 hata   +3  rota  4990 mm
  +18122 ms T        D/C/E/F  96  37  83  91  komut  710/1000  yon   -944 rota   -947 hata   +3  rota  4984 mm
  +18132 ms T        D/C/E/F  94  28  84  90  komut  694/1000  yon   -945 rota   -947 hata   +2  rota  4977 mm
  +18144 ms T        D/C/E/F  97  21  84  88  komut  697/1000  yon   -945 rota   -947 hata   +2  rota  4967 mm
  +18154 ms T        D/C/E/F  97  16  84  90  komut  696/1000  yon   -945 rota   -947 hata   +2  rota  4960 mm
  +18166 ms T        D/C/E/F  97  11  84  89  komut  694/1000  yon   -944 rota   -947 hata   +3  rota  4953 mm
  +18176 ms T        D/C/E/F  96   9  84  91  komut  696/1000  yon   -944 rota   -947 hata   +3  rota  4946 mm
  +18186 ms T        D/C/E/F  97   8  83  92  komut  716/1000  yon   -944 rota   -947 hata   +3  rota  4939 mm
  +18199 ms T        D/C/E/F  97   9  85  92  komut  738/1000  yon   -943 rota   -947 hata   +4  rota  4932 mm
  +18210 ms T        D/C/E/F  96  17  87  92  komut  793/1000  yon   -942 rota   -947 hata   +5  rota  4922 mm
  +18221 ms T        D/C/E/F  95  24  85  89  komut  851/1000  yon   -941 rota   -947 hata   +5  rota  4916 mm
  +18233 ms T        D/C/E/F  97  33  88  91  komut  886/1000  yon   -940 rota   -947 hata   +6  rota  4909 mm
  +18244 ms T        D/C/E/F  96  45  88  90  komut  953/1000  yon   -939 rota   -947 hata   +8  rota  4899 mm
  +18256 ms T        D/C/E/F  96  62  88  90  komut 1000/ 923  yon   -938 rota   -947 hata   +9  rota  4893 mm
  +18268 ms T        D/C/E/F  94  75  87  90  komut 1000/ 900  yon   -937 rota   -947 hata  +10  rota  4886 mm
  +18279 ms T        D/C/E/F  93  87  78  91  komut 1000/ 854  yon   -937 rota   -947 hata  +10  rota  4876 mm
  +18290 ms T        D/C/E/F  93  87  73  91  komut 1000/ 866  yon   -936 rota   -947 hata  +11  rota  4869 mm
  +18302 ms T        D/C/E/F  92  89  71  91  komut 1000/ 872  yon   -936 rota   -947 hata  +11  rota  4863 mm
  +18313 ms T        D/C/E/F  94  88  68  90  komut 1000/ 877  yon   -936 rota   -947 hata  +11  rota  4855 mm
  +18324 ms T        D/C/E/F  93  90  67  91  komut 1000/ 882  yon   -936 rota   -947 hata  +11  rota  4844 mm
  +18334 ms T        D/C/E/F  93  88  68  91  komut 1000/ 917  yon   -936 rota   -947 hata  +11  rota  4836 mm
  +18344 ms T        D/C/E/F  92  89  69  91  komut 1000/ 920  yon   -936 rota   -947 hata  +11  rota  4829 mm
  +18356 ms T        D/C/E/F  93  90  74  92  komut 1000/ 952  yon   -936 rota   -947 hata  +10  rota  4821 mm
  +18376 ms T        D/C/E/F  92  90  74  92  komut 1000/ 959  yon   -936 rota   -947 hata  +10  rota  4818 mm
  +18388 ms T        D/C/E/F  94  86  84  92  komut  915/1000  yon   -937 rota   -947 hata  +10  rota  4798 mm
  +18400 ms T        D/C/E/F  92  83  87  92  komut  937/1000  yon   -938 rota   -947 hata   +9  rota  4787 mm
  +18411 ms T        D/C/E/F  96  83  88  92  komut  969/ 990  yon   -938 rota   -946 hata   +8  rota  4779 mm
  +18421 ms T        D/C/E/F  95  84  87  92  komut  974/ 985  yon   -938 rota   -946 hata   +8  rota  4772 mm
  +18431 ms T        D/C/E/F  96  84  84  92  komut  978/ 981  yon   -938 rota   -946 hata   +8  rota  4764 mm
  +18442 ms T        D/C/E/F  92  84  79  91  komut  981/ 978  yon   -938 rota   -946 hata   +8  rota  4760 mm
  +18454 ms T        D/C/E/F  82  84  24  90  komut 1000/ 679  yon   -938 rota   -946 hata   +8  rota  4760 mm
  +18464 ms T        D/C/E/F  86  86   0  91  komut 1000/ 522  yon   -938 rota   -946 hata   +8  rota  4760 mm
  +18474 ms T        D/C/E/F  94  88  17  72  komut 1000/ 584  yon   -938 rota   -946 hata   +8  rota  4760 mm
  +18481 ms SAG_BAS  D/C/E/F  94  88  61  27  komut 1000/-1000  yon   -938 rota   -946 hata   +8  rota  4760 mm
  +18493 ms SAG      D/C/E/F  87  86  82   0  komut 1000/-1000  yon   -938 rota   -946 hata   +7  rota  4760 mm
  +18503 ms SAG      D/C/E/F  91  82  86  10  komut 1000/-1000  yon   -939 rota   -946 hata   +7  rota  4760 mm
  +18513 ms SAG      D/C/E/F  93  82  86  49  komut 1000/-1000  yon   -939 rota   -946 hata   +6  rota  4760 mm
  +18523 ms SAG      D/C/E/F  97  83  86  79  komut 1000/   0  yon   -940 rota   -946 hata   +6  rota  4760 mm
  +18533 ms SAG      D/C/E/F  95  84  88  92  komut 1000/   0  yon   -941 rota   -946 hata   +5  rota  4756 mm
  +18545 ms SAG      D/C/E/F  95  85  86  93  komut 1000/   0  yon   -943 rota   -946 hata   +3  rota  4750 mm
  +18555 ms SAG      D/C/E/F  97  83  88  98  komut 1000/   0  yon   -944 rota   -946 hata   +2  rota  4746 mm
  +18565 ms SAG      D/C/E/F  92  83  86  97  komut 1000/   0  yon   -946 rota   -948 hata   +2  rota  4742 mm
  +18576 ms SAG      D/C/E/F  97  84  87  97  komut 1000/   0  yon   -948 rota   -949 hata   +1  rota  4738 mm
  +18586 ms SAG      D/C/E/F  93  82  87  98  komut 1000/   0  yon   -950 rota   -950 hata   +0  rota  4733 mm
  +18596 ms SAG      D/C/E/F  92  82  85  90  komut 1000/   0  yon   -952 rota   -952 hata   +0  rota  4730 mm
  +18606 ms SAG      D/C/E/F  96  82  90 100  komut 1000/   0  yon   -955 rota   -955 hata   +0  rota  4727 mm
  +18616 ms SAG      D/C/E/F  89  81  86  90  komut 1000/   0  yon   -957 rota   -959 hata   +2  rota  4722 mm
  +18626 ms SAG      D/C/E/F  96  80  85  87  komut 1000/   0  yon   -960 rota   -961 hata   +1  rota  4720 mm
  +18636 ms SAG      D/C/E/F  92  79  90  63  komut 1000/   0  yon   -963 rota   -961 hata   -2  rota  4720 mm
  +18647 ms SAG      D/C/E/F  96  83  85  24  komut 1000/   0  yon   -966 rota   -964 hata   -1  rota  4718 mm
  +18658 ms SAG      D/C/E/F  87  82  87   2  komut 1000/   0  yon   -969 rota   -970 hata   +2  rota  4714 mm
  +18669 ms SAG      D/C/E/F  94  84  89   2  komut 1000/   0  yon   -972 rota   -973 hata   +1  rota  4712 mm
  +18679 ms SAG      D/C/E/F  91  85  87  32  komut 1000/   0  yon   -975 rota   -974 hata   -0  rota  4711 mm
  +18689 ms SAG      D/C/E/F  90  86  89  84  komut 1000/   0  yon   -978 rota   -980 hata   +3  rota  4708 mm
  +18699 ms SAG      D/C/E/F  95  88  86  87  komut 1000/   0  yon   -980 rota   -987 hata   +6  rota  4704 mm
  +18709 ms SAG      D/C/E/F  89  91  84  97  komut 1000/   0  yon   -984 rota   -987 hata   +4  rota  4704 mm
  +18714 ms SAG      D/C/E/F  94  91  41  92  komut 1000/   0  yon   -985 rota   -987 hata   +2  rota  4704 mm
  +18724 ms SAG_BIT  D/C/E/F  89  92   3  93  komut  150/1000  yon   -988 rota   -986 hata   -2  rota  4704 mm
  +18737 ms T        D/C/E/F  92  89   2  91  komut  150/1000  yon   -992 rota   -987 hata   -4  rota  4704 mm
  +18747 ms T        D/C/E/F  87  89  41  89  komut  150/1000  yon   -994 rota   -987 hata   -7  rota  4704 mm
  +18757 ms T        D/C/E/F  88  88  83  91  komut  150/1000  yon   -997 rota   -987 hata  -10  rota  4704 mm
  +18768 ms T        D/C/E/F  90  30  90  91  komut  150/1000  yon   -999 rota   -987 hata  -12  rota  4704 mm
  +18778 ms T        D/C/E/F  93  11  92  90  komut  436/1000  yon   -999 rota   -987 hata  -13  rota  4704 mm
  +18788 ms T        D/C/E/F  92   4  94  88  komut  471/1000  yon  -1000 rota   -987 hata  -13  rota  4704 mm
  +18800 ms T        D/C/E/F 100   3  93  88  komut  556/1000  yon   -999 rota   -987 hata  -13  rota  4704 mm
  +18812 ms T        D/C/E/F 100   2  96  95  komut  611/1000  yon   -999 rota   -987 hata  -12  rota  4704 mm
  +18824 ms T        D/C/E/F  90   2  94  90  komut  630/1000  yon   -999 rota   -987 hata  -12  rota  4704 mm
  +18834 ms T        D/C/E/F  98   2  94  86  komut  689/1000  yon   -998 rota   -987 hata  -11  rota  4704 mm
  +18845 ms T        D/C/E/F  97   3  96  92  komut  741/1000  yon   -997 rota   -987 hata  -10  rota  4704 mm
  +18855 ms T        D/C/E/F 100   7  96  87  komut  773/1000  yon   -996 rota   -987 hata   -9  rota  4704 mm
  +18865 ms T        D/C/E/F  97  20  93  88  komut  841/1000  yon   -995 rota   -987 hata   -8  rota  4704 mm
  +18876 ms T        D/C/E/F  95  57  91  91  komut  993/ 966  yon   -994 rota   -987 hata   -7  rota  4704 mm
  +18888 ms T        D/C/E/F  95  73  92  92  komut 1000/ 917  yon   -993 rota   -987 hata   -6  rota  4704 mm
  +18898 ms T        D/C/E/F  94  83  92  90  komut 1000/ 905  yon   -992 rota   -987 hata   -5  rota  4704 mm
  +18909 ms T        D/C/E/F  95  85  89  88  komut 1000/ 905  yon   -992 rota   -987 hata   -5  rota  4704 mm
  +18920 ms T        D/C/E/F  96  85  85  82  komut 1000/ 925  yon   -991 rota   -987 hata   -4  rota  4704 mm
  +18932 ms T        D/C/E/F  95  87  75  64  komut 1000/ 810  yon   -991 rota   -987 hata   -4  rota  4704 mm
  +18944 ms T        D/C/E/F  92  86  45  66  komut 1000/ 720  yon   -991 rota   -987 hata   -4  rota  4704 mm
  +18954 ms T        D/C/E/F  94  84  28  86  komut 1000/ 712  yon   -991 rota   -987 hata   -4  rota  4704 mm
  +18966 ms T        D/C/E/F  87  82   7  85  komut 1000/ 645  yon   -991 rota   -987 hata   -4  rota  4704 mm
  +18977 ms T        D/C/E/F  89  83   0  89  komut 1000/ 612  yon   -991 rota   -987 hata   -4  rota  4704 mm
  +18988 ms T        D/C/E/F  91  83   1  88  komut 1000/ 658  yon   -992 rota   -987 hata   -5  rota  4704 mm
  +18999 ms T        D/C/E/F  92  81  39  88  komut 1000/ 883  yon   -992 rota   -987 hata   -5  rota  4704 mm
  +19010 ms T        D/C/E/F  89  79  65  82  komut  914/1000  yon   -992 rota   -987 hata   -6  rota  4704 mm
  +19022 ms SAG_BAS  D/C/E/F  92  79  84   6  komut 1000/-1000  yon   -993 rota   -987 hata   -6  rota  4704 mm
  +19032 ms SAG      D/C/E/F  94  79  83   0  komut 1000/-1000  yon   -994 rota   -987 hata   -7  rota  4704 mm
  +19043 ms SAG      D/C/E/F  89  79  85  38  komut 1000/-1000  yon   -994 rota  -1001 hata   +7  rota  4696 mm
  +19055 ms SAG      D/C/E/F  94  81  84  76  komut 1000/-1000  yon   -995 rota  -1001 hata   +6  rota  4696 mm
  +19066 ms SAG      D/C/E/F  92  81  83  88  komut 1000/   0  yon   -996 rota  -1001 hata   +5  rota  4696 mm
  +19077 ms SAG      D/C/E/F  94  83  86  89  komut 1000/   0  yon   -998 rota  -1002 hata   +4  rota  4696 mm
  +19088 ms SAG      D/C/E/F  97  84  89  97  komut 1000/   0  yon  -1000 rota  -1001 hata   +1  rota  4696 mm
  +19098 ms SAG      D/C/E/F  94  85  88  96  komut 1000/   0  yon  -1002 rota  -1001 hata   -1  rota  4696 mm
  +19110 ms SAG      D/C/E/F  96  85  87  95  komut 1000/   0  yon  -1005 rota  -1001 hata   -3  rota  4696 mm
  +19120 ms SAG      D/C/E/F  94  85  90 100  komut 1000/   0  yon  -1007 rota  -1003 hata   -4  rota  4695 mm
  +19130 ms SAG      D/C/E/F  98  86  86  92  komut 1000/   0  yon  -1010 rota  -1009 hata   -1  rota  4692 mm
  +19140 ms SAG      D/C/E/F  95  87  85  91  komut 1000/   0  yon  -1012 rota  -1015 hata   +3  rota  4688 mm
  +19150 ms SAG      D/C/E/F  93  90  88  98  komut 1000/   0  yon  -1015 rota  -1015 hata   +0  rota  4688 mm
  +19161 ms SAG      D/C/E/F  97  90  89  94  komut 1000/   0  yon  -1017 rota  -1016 hata   -1  rota  4687 mm
  +19171 ms SAG      D/C/E/F  91  88  85  91  komut 1000/   0  yon  -1020 rota  -1022 hata   +2  rota  4683 mm
  +19181 ms SAG      D/C/E/F  98  91  90 100  komut 1000/   0  yon  -1023 rota  -1027 hata   +4  rota  4679 mm
  +19191 ms SAG      D/C/E/F  93  92  90  89  komut 1000/   0  yon  -1025 rota  -1029 hata   +4  rota  4676 mm
  +19201 ms SAG      D/C/E/F  90  91  92  98  komut 1000/   0  yon  -1028 rota  -1033 hata   +5  rota  4672 mm
  +19211 ms SAG      D/C/E/F  97  95  90  91  komut 1000/   0  yon  -1030 rota  -1034 hata   +3  rota  4668 mm
  +19221 ms SAG      D/C/E/F  89  94  93  91  komut 1000/   0  yon  -1033 rota  -1036 hata   +2  rota  4665 mm
  +19231 ms SAG      D/C/E/F  97  96  91  96  komut 1000/   0  yon  -1036 rota  -1036 hata   +0  rota  4661 mm
  +19241 ms SAG      D/C/E/F  92  95  93  87  komut 1000/   0  yon  -1039 rota  -1037 hata   -2  rota  4657 mm
  +19251 ms SAG      D/C/E/F  94  96  95  89  komut 1000/   0  yon  -1042 rota  -1037 hata   -5  rota  4653 mm
  +19271 ms SAG      D/C/E/F  92  95  95  86  komut 1000/   0  yon  -1043 rota  -1037 hata   -6  rota  4651 mm
  +19281 ms SAG      D/C/E/F  96  93  94  89  komut 1000/   0  yon  -1050 rota  -1037 hata  -13  rota  4642 mm
  +19291 ms SAG      D/C/E/F  91  93  96  88  komut 1000/   0  yon  -1054 rota  -1037 hata  -16  rota  4638 mm
  +19301 ms SAG      D/C/E/F  95  94  93  90  komut 1000/   0  yon  -1057 rota  -1037 hata  -19  rota  4634 mm
  +19312 ms SAG      D/C/E/F  91  93  94  89  komut 1000/   0  yon  -1060 rota  -1037 hata  -23  rota  4628 mm
  +19322 ms SAG      D/C/E/F  93  93  93  90  komut 1000/   0  yon  -1063 rota  -1037 hata  -26  rota  4623 mm
  +19332 ms SAG      D/C/E/F  89  92  93  90  komut 1000/   0  yon  -1066 rota  -1037 hata  -29  rota  4619 mm
  +19343 ms SAG      D/C/E/F  87  88  90  88  komut 1000/   0  yon  -1069 rota  -1038 hata  -32  rota  4616 mm
  +19353 ms SAG      D/C/E/F  87  88  93  90  komut 1000/   0  yon  -1072 rota  -1041 hata  -32  rota  4616 mm
  +19364 ms SAG      D/C/E/F  91  90  94  88  komut 1000/   0  yon  -1076  (ROTADAN KOPUK)
  +19374 ms SAG      D/C/E/F  89  91  91  90  komut 1000/   0  yon  -1079  (ROTADAN KOPUK)
  +19384 ms SAG      D/C/E/F  89  88  94  88  komut 1000/   0  yon  -1082  (ROTADAN KOPUK)
  +19394 ms SAG      D/C/E/F  92  89  95  95  komut 1000/   0  yon  -1085  (ROTADAN KOPUK)
  +19404 ms SAG      D/C/E/F  92  87  94  91  komut 1000/   0  yon  -1088  (ROTADAN KOPUK)
  +19415 ms SAG      D/C/E/F  92  88  94  92  komut 1000/   0  yon  -1091  (ROTADAN KOPUK)
  +19425 ms SAG      D/C/E/F  91  87  93  91  komut 1000/   0  yon  -1094  (ROTADAN KOPUK)
  +19435 ms SAG      D/C/E/F  64  88  93  91  komut 1000/   0  yon  -1097  (ROTADAN KOPUK)
  +19439 ms SAG      D/C/E/F   2  88  93  91  komut 1000/   0  yon  -1098  (ROTADAN KOPUK)
  +19449 ms SAG_BIT  D/C/E/F  14  87  93  91  komut    0/1000  yon  -1101  (ROTADAN KOPUK)
  +19459 ms T        D/C/E/F  78  85  88  89  komut    0/1000  yon  -1105  (ROTADAN KOPUK)
  +19469 ms T        D/C/E/F  91  84  87  88  komut    0/1000  yon  -1107  (ROTADAN KOPUK)
  +19479 ms T        D/C/E/F  91  83  88  89  komut    0/1000  yon  -1110  (ROTADAN KOPUK)
  +19489 ms T        D/C/E/F  92  82  89  90  komut    0/1000  yon  -1112  (ROTADAN KOPUK)
  +19502 ms T        D/C/E/F  96  85  86  91  komut  775/ 904  yon  -1113  (ROTADAN KOPUK)
  +19515 ms T        D/C/E/F  96  85  85  90  komut  934/ 845  yon  -1113  (ROTADAN KOPUK)
  +19526 ms T        D/C/E/F 100  86  82  85  komut 1000/ 866  yon  -1113  (ROTADAN KOPUK)
  +19537 ms T        D/C/E/F  97  85  81  89  komut 1000/ 907  yon  -1113  (ROTADAN KOPUK)
  +19550 ms T        D/C/E/F 100  86  82  84  komut 1000/ 888  yon  -1112  (ROTADAN KOPUK)
  +19561 ms T        D/C/E/F  97  83  80  89  komut 1000/ 933  yon  -1111  (ROTADAN KOPUK)
  +19572 ms T        D/C/E/F  94  82  82  90  komut  978/ 981  yon  -1111  (ROTADAN KOPUK)
  +19584 ms T        D/C/E/F  92  82  80  86  komut  975/ 984  yon  -1111  (ROTADAN KOPUK)
  +19596 ms T        D/C/E/F  97  84  87  92  komut  976/ 983  yon  -1111  (ROTADAN KOPUK)
  +19607 ms T        D/C/E/F  96  83  83  91  komut  971/ 988  yon  -1111  (ROTADAN KOPUK)
  +19617 ms T        D/C/E/F  96  84  85  93  komut  965/ 994  yon  -1111  (ROTADAN KOPUK)
  +19627 ms T        D/C/E/F  93  84  82  90  komut  966/ 993  yon  -1111  (ROTADAN KOPUK)
  +19639 ms T        D/C/E/F  95  86  84  92  komut  965/ 994  yon  -1111  (ROTADAN KOPUK)
  +19650 ms T        D/C/E/F  96  86  83  91  komut  984/ 975  yon  -1112  (ROTADAN KOPUK)
  +19661 ms T        D/C/E/F  95  86  83  91  komut  992/ 967  yon  -1111  (ROTADAN KOPUK)
  +19672 ms T        D/C/E/F  94  88  86  90  komut  983/ 976  yon  -1111  (ROTADAN KOPUK)
  +19683 ms T        D/C/E/F  95  89  87  90  komut  973/ 986  yon  -1111  (ROTADAN KOPUK)
  +19694 ms T        D/C/E/F  94  89  88  91  komut  988/ 971  yon  -1111  (ROTADAN KOPUK)
  +19705 ms T        D/C/E/F  95  90  89  91  komut  987/ 972  yon  -1111  (ROTADAN KOPUK)
  +19716 ms T        D/C/E/F  95  92  91  91  komut  978/ 981  yon  -1111  (ROTADAN KOPUK)
  +19726 ms T        D/C/E/F  96  93  92  90  komut  972/ 987  yon  -1111  (ROTADAN KOPUK)
  +19737 ms T        D/C/E/F  95  92  92  91  komut  981/ 978  yon  -1111  (ROTADAN KOPUK)
  +19748 ms T        D/C/E/F  96  92  93  90  komut  982/ 977  yon  -1111  (ROTADAN KOPUK)
  +19760 ms T        D/C/E/F  94  92  95  91  komut  972/ 987  yon  -1111  (ROTADAN KOPUK)
  +19771 ms T        D/C/E/F  95  92  95  91  komut  978/ 981  yon  -1112  (ROTADAN KOPUK)
  +19783 ms T        D/C/E/F  95  94  96  91  komut  985/ 974  yon  -1111  (ROTADAN KOPUK)
  +19794 ms T        D/C/E/F  96  95  97  91  komut  977/ 982  yon  -1111  (ROTADAN KOPUK)
  +19805 ms T        D/C/E/F  97  95  95  89  komut  971/ 988  yon  -1112  (ROTADAN KOPUK)
  +19817 ms T        D/C/E/F  96  96  94  90  komut  979/ 980  yon  -1112  (ROTADAN KOPUK)
  +19828 ms T        D/C/E/F  96  96  95  88  komut  981/ 978  yon  -1112  (ROTADAN KOPUK)
  +19840 ms T        D/C/E/F  97  96  95  89  komut  976/ 983  yon  -1112  (ROTADAN KOPUK)
  +19852 ms T        D/C/E/F  96  97  94  91  komut  978/ 981  yon  -1112  (ROTADAN KOPUK)
  +19864 ms T        D/C/E/F  96  95  94  89  komut  987/ 972  yon  -1112  (ROTADAN KOPUK)
  +19875 ms T        D/C/E/F  98  94  95  90  komut  986/ 973  yon  -1112  (ROTADAN KOPUK)
  +19885 ms T        D/C/E/F  98  93  96  89  komut  984/ 975  yon  -1111  (ROTADAN KOPUK)
  +19896 ms T        D/C/E/F  95  90  94  92  komut  984/ 975  yon  -1111  (ROTADAN KOPUK)
  +19908 ms T        D/C/E/F  96  90  93  93  komut  984/ 975  yon  -1111  (ROTADAN KOPUK)
  +19919 ms T        D/C/E/F  98  90  93  88  komut  985/ 974  yon  -1111  (ROTADAN KOPUK)
  +19929 ms T        D/C/E/F  97  88  91  90  komut  991/ 968  yon  -1111  (ROTADAN KOPUK)
  +19939 ms T        D/C/E/F  97  88  90  88  komut  994/ 965  yon  -1111  (ROTADAN KOPUK)
  +19950 ms T        D/C/E/F  96  86  89  91  komut  984/ 975  yon  -1111  (ROTADAN KOPUK)
  +19961 ms T        D/C/E/F  95  85  87  90  komut  974/ 985  yon  -1111  (ROTADAN KOPUK)
  +19971 ms T        D/C/E/F  93  82  87  94  komut  976/ 983  yon  -1111  (ROTADAN KOPUK)
  +19983 ms T        D/C/E/F  95  83  86  90  komut  965/ 994  yon  -1111  (ROTADAN KOPUK)
  +19994 ms T        D/C/E/F  93  81  86  89  komut  984/ 975  yon  -1111  (ROTADAN KOPUK)
  +20006 ms T        D/C/E/F  95  82  84  90  komut  970/ 989  yon  -1111  (ROTADAN KOPUK)
  +20018 ms T        D/C/E/F  95  82  82  89  komut  977/ 982  yon  -1111  (ROTADAN KOPUK)
  +20029 ms T        D/C/E/F  95  83  83  90  komut  972/ 987  yon  -1111  (ROTADAN KOPUK)
  +20041 ms T        D/C/E/F  97  80  84  90  komut  975/ 984  yon  -1111  (ROTADAN KOPUK)
  +20053 ms T        D/C/E/F  95  80  84  91  komut  978/ 981  yon  -1111  (ROTADAN KOPUK)
  +20065 ms T        D/C/E/F  95  81  84  90  komut  982/ 977  yon  -1111  (ROTADAN KOPUK)
  +20076 ms T        D/C/E/F  96  82  83  92  komut  978/ 981  yon  -1111  (ROTADAN KOPUK)
  +20087 ms T        D/C/E/F  95  82  84  92  komut  983/ 976  yon  -1111  (ROTADAN KOPUK)
  +20097 ms T        D/C/E/F  96  83  83  91  komut  983/ 976  yon  -1111  (ROTADAN KOPUK)
  +20110 ms T        D/C/E/F  95  83  83  92  komut  979/ 980  yon  -1111  (ROTADAN KOPUK)
  +20129 ms T        D/C/E/F  95  85  83  90  komut  978/ 981  yon  -1111  (ROTADAN KOPUK)
  +20139 ms T        D/C/E/F  95  87  84  89  komut  988/ 971  yon  -1111  (ROTADAN KOPUK)
  +20151 ms T        D/C/E/F  97  90  85  90  komut  979/ 980  yon  -1111  (ROTADAN KOPUK)
  +20161 ms T        D/C/E/F  94  91  86  90  komut  984/ 975  yon  -1111  (ROTADAN KOPUK)
  +20173 ms T        D/C/E/F  97  92  86  93  komut 1000/ 952  yon  -1111  (ROTADAN KOPUK)
  +20183 ms T        D/C/E/F  95  93  87  90  komut  977/ 982  yon  -1111  (ROTADAN KOPUK)
  +20194 ms T        D/C/E/F  94  93  88  90  komut  875/1000  yon  -1112  (ROTADAN KOPUK)
  +20206 ms T        D/C/E/F  97  94  89  87  komut  831/1000  yon  -1113  (ROTADAN KOPUK)
  +20217 ms T        D/C/E/F  92  94  89  87  komut  799/1000  yon  -1114  (ROTADAN KOPUK)
  +20227 ms T        D/C/E/F  46  95  90  91  komut  737/1000  yon  -1115  (ROTADAN KOPUK)
  +20238 ms SOL_BAS  D/C/E/F   0  93  91  91  komut -1000/1000  yon  -1116  (ROTADAN KOPUK)
  +20251 ms SOL      D/C/E/F  17  91  91  87  komut -1000/1000  yon  -1116  (ROTADAN KOPUK)
  +20262 ms SOL      D/C/E/F  75  85  92  87  komut -1000/1000  yon  -1116  (ROTADAN KOPUK)
  +20272 ms SOL      D/C/E/F  92  27  92  88  komut -1000/1000  yon  -1115  (ROTADAN KOPUK)
  +20282 ms SOL      D/C/E/F  96   1  87  88  komut    0/1000  yon  -1115  (ROTADAN KOPUK)
  +20292 ms SOL      D/C/E/F 100  54  24  90  komut    0/1000  yon  -1115  (ROTADAN KOPUK)
  +20302 ms SOL      D/C/E/F 100 100   0  50  komut    0/1000  yon  -1116  (ROTADAN KOPUK)
  +20313 ms SOL      D/C/E/F 100 100  37   8  komut    0/1000  yon  -1116  (ROTADAN KOPUK)
  +20323 ms SOL      D/C/E/F 100 100  91   0  komut    0/1000  yon  -1116  (ROTADAN KOPUK)
  +20333 ms SOL      D/C/E/F 100 100 100   8  komut    0/1000  yon  -1116  (ROTADAN KOPUK)
  +20343 ms SOL      D/C/E/F 100 100 100  22  komut    0/1000  yon  -1117  (ROTADAN KOPUK)
  +20353 ms SOL      D/C/E/F 100 100 100  33  komut    0/1000  yon  -1118  (ROTADAN KOPUK)
  +20363 ms SOL      D/C/E/F 100 100 100  43  komut    0/1000  yon  -1119  (ROTADAN KOPUK)
  +20373 ms SOL      D/C/E/F 100 100 100  54  komut    0/1000  yon  -1120  (ROTADAN KOPUK)
  +20385 ms SOL      D/C/E/F 100 100 100  68  komut    0/1000  yon  -1121  (ROTADAN KOPUK)
  +20395 ms SOL      D/C/E/F 100 100 100  88  komut    0/1000  yon  -1122  (ROTADAN KOPUK)
  +20406 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon  -1124  (ROTADAN KOPUK)
  +20416 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon  -1125  (ROTADAN KOPUK)
  +20427 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon  -1127  (ROTADAN KOPUK)
  +20437 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon  -1128  (ROTADAN KOPUK)
  +20447 ms SOL      D/C/E/F  68  67  88  90  komut    0/1000  yon  -1129  (ROTADAN KOPUK)
  +20458 ms SOL      D/C/E/F  38  38  57  56  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20469 ms SOL      D/C/E/F  20  16  14  34  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20479 ms SOL      D/C/E/F   8   4   3  18  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20489 ms SOL      D/C/E/F   0   0   0   9  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20500 ms SOL      D/C/E/F   0   0   0   3  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20510 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20520 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon  -1130  (ROTADAN KOPUK)
  +20530 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon  -1129  (ROTADAN KOPUK)
  +20540 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon  -1128  (ROTADAN KOPUK)
  +20550 ms SOL      D/C/E/F   0   0   0   0  komut    0/1000  yon  -1127  (ROTADAN KOPUK)
  +20554 ms SOL_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon  -1127  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 23 X, 5.2 sn: K algisi yok, donus [('SOL', 87)], yon degisimi +38 -> ZIKZAKLA gecti (1 donus)
- eleman 27 X, 5.6 sn: K algisi yok, donus [('SAG', -90), ('SAG', -78), ('SAG', -69), ('SOL', 64), ('SOL', 0), ('SAG', -70), ('SAG', -72)], yon degisimi -335 -> ZIKZAKLA gecti (7 donus)
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.26 | SAG |  -58 |  250 | 20 R90C (-7) | kose | 94/88/80/19
  1.42 | SAG |  -90 |  411 | 21 R90C (-24) | kose | 91/71/38/0
  2.25 | SOL |   -0 |   11 | 22 L90C (+8) | kose | 22/72/85/81
  2.73 | SAG |  -94 |  423 | 22 L90C (+8) | TERS | 91/82/31/0
  3.45 | SAG |  -90 |  413 | 22 L90C (+219) | TERS | 92/76/75/3
  4.15 | SAG |  -90 |  396 | 22 L90C (-131) | TERS | 91/85/66/10
  5.22 | SOL |  +87 |  395 | 23 X (-45) | kavsakta | 17/84/89/87
  6.05 | SAG |  -90 |  402 | 28 R90S (-57) | kose | 92/81/31/0
  7.11 | SAG |  -78 |  357 | 29 R45S (-4) | kose | 91/92/45/18
  7.72 | SAG |  -69 |  291 | - | kopukken | 90/90/92/16
  8.32 | SOL |  +64 |  289 | 28 R90S (+79) | TERS | 24/26/91/87
  8.97 | SOL |   +0 |    5 | 28 R90S (-20) | ters_kipirti | 6/4/83/77
  9.52 | SAG |  -70 |  303 | 27 X (-82) | kavsakta | 91/87/77/8
 10.21 | SAG |  -72 |  312 | 26 R90C (-1) | kose | 95/89/27/27
 10.88 | SAG |  -80 |  349 | 28 R90S (-27) | kose | 95/81/82/5
 11.60 | SAG |   -0 |    8 | 29 R45S (-1) | kose | 64/84/87/32
 12.07 | SAG |  -94 |  421 | 29 R45S (+4) | kose | 93/88/68/0
 12.87 | SAG |  -45 |  233 | - | kopukken | 92/84/52/32
 13.57 | SOL | +104 |  443 | - | kopukken | 0/78/91/90
 14.32 | SAG |  -87 |  399 | - | kopukken | 95/36/64/18
 15.10 | SOL |  +85 |  369 | - | kopukken | 3/74/84/85
 15.92 | SAG | -140 |  568 | 1 R90S (-118) | kose | 90/91/89/12
 17.29 | SAG |  -92 |  415 | 2 L90S (-81) | TERS | 92/79/66/17
 18.00 | SOL |  +85 |  382 | 34 R90S (+127) | TERS | 29/79/88/89
 18.79 | SOL |  +44 |  213 | 33 R45S (+88) | TERS | 23/43/86/92
 19.54 | SAG |  -50 |  243 | 32 L90S (+92) | TERS | 94/88/61/27
 20.08 | SAG | -108 |  427 | 32 L90S (+36) | TERS | 92/79/84/6
 21.30 | SOL |  -11 |  316 | - | kopukken | 0/93/91/91

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 28 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.26 | Sağ | 19 | 80 | Yay | sol alt yuvarlak köşe |
| 2 | 1.42 | Sağ | 0 | 38 | Keskin | sol alt yuvarlak köşe 2 |
| 3 | 2.25 | Sol | 22 | 72 | Yay | yuvarlak kare girişi |
| 4 | 2.73 | Sağ | 0 | 31 | Keskin | yuvarlak kare girişi |
| 5 | 3.45 | Sağ | 3 | 75 | Yay | yuvarlak kare girişi |
| 6 | 4.15 | Sağ | 10 | 66 | Yay | yuvarlak kare girişi |
| 7 | 5.22 | Sol | 17 | 84 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 8 | 6.05 | Sağ | 0 | 31 | Keskin | sol kenar köşesi |
| 9 | 7.11 | Sağ | 18 | 45 | Keskin | zikzak girişi |
| 10 | 7.72 | Sağ | 16 | 92 | Yay | Konum belirsiz |
| 11 | 8.32 | Sol | 24 | 26 | Keskin | sol kenar köşesi |
| 12 | 8.97 | Sol | 6 | 4 | Keskin | sol kenar köşesi |
| 13 | 9.52 | Sağ | 8 | 77 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 14 | 10.21 | Sağ | 27 | 27 | Keskin | yuvarlak kare 3. köşe |
| 15 | 10.88 | Sağ | 5 | 82 | Yay | sol kenar köşesi |
| 16 | 11.60 | Sağ | 32 | 87 | Yay | zikzak girişi |
| 17 | 12.07 | Sağ | 0 | 68 | Yay | zikzak girişi |
| 18 | 12.87 | Sağ | 32 | 52 | Yay | Konum belirsiz |
| 19 | 13.57 | Sol | 0 | 78 | Yay | Konum belirsiz |
| 20 | 14.32 | Sağ | 18 | 64 | Yay | Konum belirsiz |
| 21 | 15.10 | Sol | 3 | 74 | Yay | Konum belirsiz |
| 22 | 15.92 | Sağ | 12 | 89 | Yay | üst kenar sonu köşesi |
| 23 | 17.29 | Sağ | 17 | 66 | Yay | iç basamak |
| 24 | 18.00 | Sol | 29 | 79 | Yay | sol üst köşe (bitişten önce) |
| 25 | 18.79 | Sol | 23 | 43 | Keskin | zikzak çıkışı |
| 26 | 19.54 | Sağ | 27 | 61 | Yay | zikzak 3. köşe |
| 27 | 20.08 | Sağ | 6 | 84 | Yay | zikzak 3. köşe |
| 28 | 21.30 | Sol | 0 | 93 | Yay | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.21 | Sağ | 36 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 0.08 | 0.16 | Sol | 41 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 0.24 | 0.26 | Sağ | 19 | altı | sol alt yuvarlak köşe | 0.26 sn dönüş başladı (okuma 19), 58° / 250 ms |
| 0.29 | 0.31 | Sağ | 20 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 0.41 | 0.42 | Sağ | 34 | altı | alt basamak ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 0.46 | 0.47 | Sağ | 28 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 1.42 | 1.42 | Sağ | 34 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 1.43 | 1.44 | Sağ | 17 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 1.75 | 1.76 | Sağ | 24 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 1.78 | 1.79 | Sağ | 15 | altı | sol alt yuvarlak köşe ile yuvarlak kare girişi arası | Yeni dönüş yok |
| 2.20 | 2.21 | Sağ | 54 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 2.25 | 2.25 | Sol | 22 | altı | yuvarlak kare girişi | 2.25 sn dönüş başladı (okuma 22), 0° / 11 ms |
| 2.27 | 2.27 | Sağ | 30 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 2.27 | 2.27 | Sol | 43 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 2.74 | 2.75 | Sağ | 20 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 3.11 | 3.11 | Sağ | 56 | üstü veya eşit | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.31 | 3.31 | Sağ | 74 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 3.45 | 3.45 | Sağ | 53 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 3.49 | 3.49 | Sağ | 52 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 3.79 | 3.80 | Sağ | 28 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.82 | 3.83 | Sağ | 11 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 4.14 | 4.15 | Sağ | 10 | altı | yuvarlak kare girişi | 4.15 sn dönüş başladı (okuma 10), 90° / 396 ms |
| 4.17 | 4.17 | Sağ | 50 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 4.47 | 4.48 | Sağ | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 4.50 | 4.50 | Sağ | 28 | altı | Konum belirsiz | Yeni dönüş yok |
| 4.75 | 4.76 | Sol | 70 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 4.83 | 4.83 | Sağ | 15 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 4.85 | 4.85 | Sağ | 39 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 4.85 | 4.85 | Sol | 57 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 5.22 | 5.22 | Sol | 17 | altı | yuvarlak kare kavşağı (1. geçiş) | 5.22 sn dönüş başladı (okuma 17), 87° / 395 ms |
| 5.55 | 5.55 | Sol | 55 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 5.58 | 5.58 | Sol | 41 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 6.04 | 6.04 | Sağ | 40 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 6.07 | 6.07 | Sağ | 58 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 6.36 | 6.37 | Sağ | 26 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 6.40 | 6.40 | Sağ | 53 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 7.10 | 7.11 | Sağ | 18 | altı | zikzak girişi | 7.11 sn dönüş başladı (okuma 18), 78° / 357 ms, keskin köşe |
| 7.14 | 7.14 | Sağ | 40 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 7.39 | 7.40 | Sağ | 17 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 7.43 | 7.43 | Sağ | 46 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 7.65 | 7.68 | Sağ | 53 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 7.72 | 7.72 | Sağ | 16 | altı | Konum belirsiz | 7.72 sn dönüş başladı (okuma 16), 69° / 291 ms |
| 7.75 | 7.76 | Sağ | 12 | altı | Konum belirsiz | Yeni dönüş yok |
| 7.93 | 7.93 | Sağ | 31 | altı | Konum belirsiz | Yeni dönüş yok |
| 7.96 | 7.98 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 8.27 | 8.29 | Sol | 63 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 8.32 | 8.32 | Sol | 24 | altı | sol kenar köşesi | 8.32 sn dönüş başladı (okuma 24), 64° / 289 ms, keskin köşe |
| 8.36 | 8.36 | Sol | 44 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 8.52 | 8.53 | Sol | 33 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 8.56 | 8.57 | Sol | 12 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 8.96 | 8.96 | Sol | 52 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 8.97 | 8.97 | Sağ | 25 | altı | sol kenar köşesi | Yeni dönüş yok |
| 8.98 | 8.98 | Sol | 45 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 8.99 | 8.99 | Sağ | 33 | altı | sol kenar köşesi | Yeni dönüş yok |
| 9.44 | 9.47 | Sağ | 57 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.52 | 9.52 | Sağ | 8 | altı | yuvarlak kare kavşağı (2. geçiş) | 9.52 sn dönüş başladı (okuma 8), 70° / 303 ms |
| 9.54 | 9.55 | Sağ | 30 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.58 | 9.58 | Sol | 69 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.62 | 9.62 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.64 | 9.66 | Sağ | 65 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 9.73 | 9.74 | Sağ | 36 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 9.77 | 9.78 | Sağ | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 10.11 | 10.14 | Sağ | 61 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 10.20 | 10.21 | Sağ | 27 | altı | yuvarlak kare 3. köşe | 10.21 sn dönüş başladı (okuma 27), 72° / 312 ms |
| 10.23 | 10.24 | Sağ | 11 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 10.26 | 10.27 | Sol | 62 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.45 | 10.45 | Sağ | 28 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.47 | 10.48 | Sağ | 9 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 10.88 | 10.88 | Sağ | 36 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 10.90 | 10.90 | Sağ | 42 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 11.14 | 11.15 | Sağ | 16 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.17 | 11.19 | Sağ | 18 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 11.60 | 11.61 | Sol | 8 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 11.60 | 11.63 | Sağ | 21 | altı | zikzak girişi | 11.60 sn dönüş başladı (okuma 32), 0° / 8 ms, keskin köşe |
| 11.63 | 11.63 | Sol | 62 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.06 | 12.06 | Sağ | 46 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.09 | 12.09 | Sağ | 61 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 12.41 | 12.41 | Sağ | 29 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 12.44 | 12.44 | Sağ | 55 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.79 | 12.80 | Sağ | 67 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.86 | 12.87 | Sağ | 32 | altı | Konum belirsiz | 12.87 sn dönüş başladı (okuma 32), 45° / 233 ms |
| 12.90 | 13.00 | Sağ | 11 | altı | Konum belirsiz | Yeni dönüş yok |
| 12.91 | 12.92 | Sol | 65 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.95 | 12.95 | Sol | 71 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.97 | 13.01 | Sol | 65 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.03 | 13.04 | Sağ | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 13.23 | 13.23 | Sağ | 63 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.48 | 13.52 | Sol | 63 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.58 | 13.59 | Sol | 13 | altı | Konum belirsiz | Yeni dönüş yok |
| 13.93 | 13.94 | Sol | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 13.96 | 13.96 | Sol | 25 | altı | Konum belirsiz | Yeni dönüş yok |
| 14.32 | 14.32 | Sağ | 18 | altı | Konum belirsiz | 14.32 sn dönüş başladı (okuma 18), 87° / 399 ms |
| 14.35 | 14.35 | Sağ | 46 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.45 | 14.46 | Sol | 56 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.65 | 14.65 | Sağ | 40 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.68 | 14.68 | Sağ | 51 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.03 | 15.05 | Sol | 61 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 55 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.12 | 15.12 | Sol | 55 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.40 | 15.41 | Sol | 10 | altı | Konum belirsiz | Yeni dönüş yok |
| 15.43 | 15.43 | Sol | 30 | altı | Konum belirsiz | Yeni dönüş yok |
| 15.92 | 15.92 | Sağ | 12 | altı | üst kenar sonu köşesi | 15.92 sn dönüş başladı (okuma 12), 140° / 568 ms, keskin köşe |
| 15.95 | 15.96 | Sağ | 16 | altı | üst kenar sonu köşesi | Yeni dönüş yok |
| 16.41 | 16.41 | Sağ | 38 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 16.45 | 16.45 | Sağ | 46 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.24 | 17.29 | Sağ | 17 | altı | iç basamak | 17.29 sn dönüş başladı (okuma 17), 92° / 415 ms, keskin köşe |
| 17.31 | 17.31 | Sağ | 30 | altı | iç basamak | Yeni dönüş yok |
| 17.62 | 17.62 | Sağ | 58 | üstü veya eşit | sol üst köşe (bitişten önce) ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 17.66 | 17.66 | Sağ | 39 | üstü veya eşit | sol üst köşe (bitişten önce) ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 18.00 | 18.00 | Sol | 29 | altı | sol üst köşe (bitişten önce) | 18.00 sn dönüş başladı (okuma 29), 85° / 382 ms, keskin köşe |
| 18.02 | 18.02 | Sol | 27 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 18.34 | 18.34 | Sol | 37 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.75 | 18.78 | Sağ | 69 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 18.79 | 18.79 | Sol | 23 | altı | zikzak çıkışı | 18.79 sn dönüş başladı (okuma 23), 44° / 213 ms, keskin köşe |
| 18.83 | 18.83 | Sol | 70 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 18.92 | 18.93 | Sol | 30 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 18.95 | 18.96 | Sol | 8 | altı | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 19.53 | 19.54 | Sağ | 27 | altı | zikzak 3. köşe | 19.54 sn dönüş başladı (okuma 27), 50° / 243 ms, keskin köşe |
| 19.56 | 19.57 | Sağ | 10 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 19.70 | 19.71 | Sağ | 24 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 19.74 | 19.74 | Sağ | 32 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 19.99 | 20.00 | Sağ | 64 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 20.10 | 20.10 | Sağ | 38 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 20.50 | 20.50 | Sol | 64 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 20.51 | 20.51 | Sol | 14 | altı | Konum belirsiz | Yeni dönüş yok |
| 21.29 | 21.29 | Sol | 46 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.31 | 21.31 | Sol | 17 | altı | Konum belirsiz | Yeni dönüş yok |
| 21.36 | 21.37 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 21.39 | 21.45 | Sağ | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 21.51 | 21.54 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 21.52 | 21.55 | Sağ | 9 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
20 R90C 0.3, 21 R90C 1.5, 22 L90C 2.2, 23 X 5.3, 24 R90C 5.6, 25 R90C 5.6, 26 R90C 5.6, 27 X 5.6, 28 R90S 6.2, 29 R45S 7.1, 30 L90S 15.9, 31 R90S 15.9, 32 L90S 15.9, 33 R45S 15.9, 34 R90S 15.9, 1 R90S 16.2, 2 L90S 17.5

Gorseller:
- docs/analiz/kuzeyking_r3_cw_kosu6/2026-11-27-kuzeyking-r3-cw-kosu6_kart.png
- docs/analiz/kuzeyking_r3_cw_kosu6/2026-11-27-kuzeyking-r3-cw-kosu6_donusler.png
- docs/analiz/kuzeyking_r3_cw_kosu6/2026-11-27-kuzeyking-r3-cw-kosu6_genel.png
- docs/analiz/kuzeyking_r3_cw_kosu6/2026-11-27-kuzeyking-r3-cw-kosu6_yon.png
- docs/analiz/kuzeyking_r3_cw_kosu6/2026-11-27-kuzeyking-r3-cw-kosu6_olay1.png
