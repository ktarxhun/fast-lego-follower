# Kosu analizi: 2026-11-28-kuzeyking-yarisma-cw-kosu2

Kaynak: YOGUN bellek kaydi (2018 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 21.9 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 3.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +0 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11570 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 33 (kose 26, duzlukte duzeltme 3, kavsakta 2, ters taraf kipirtisi 2, TERS 0), donuslerde toplam 9.3 sn. Ani teker komut degisimi 122 (5.6/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (20.42 - 21.70 sn)
Yer: rota 11552 mm: onceki eleman 4 R60S (316 mm geride), sonraki 6 GAP (132 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -104 ms T        D/C/E/F  93  94  94  85  komut -850/1000  yon  -1103 rota  -1044 hata  -59  rota 11552 mm
     -94 ms T        D/C/E/F  92  94  95  81  komut -850/1000  yon  -1103 rota  -1045 hata  -58  rota 11552 mm
     -84 ms T        D/C/E/F 100  96  96  84  komut -850/1000  yon  -1102 rota  -1045 hata  -58  rota 11552 mm
     -73 ms T        D/C/E/F  95  93  97  90  komut -850/1000  yon  -1102 rota  -1045 hata  -57  rota 11552 mm
     -62 ms T        D/C/E/F  99  93  94  82  komut    0/1000  yon  -1101 rota  -1044 hata  -57  rota 11552 mm
     -52 ms T        D/C/E/F 100  96  98  91  komut    0/1000  yon  -1099 rota  -1044 hata  -56  rota 11552 mm
     -42 ms T        D/C/E/F 100  94  93  85  komut    0/1000  yon  -1098 rota  -1044 hata  -54  rota 11552 mm
     -32 ms T        D/C/E/F 100  92  96  85  komut    0/1000  yon  -1096 rota  -1043 hata  -53  rota 11552 mm
     -20 ms T        D/C/E/F  97  87  99  91  komut    0/1000  yon  -1094 rota  -1044 hata  -50  rota 11552 mm
     -10 ms T        D/C/E/F  97  89  96  91  komut    0/1000  yon  -1092 rota  -1042 hata  -50  rota 11552 mm
      +0 ms T        D/C/E/F 100  88  94  80  komut    0/1000  yon  -1090 rota  -1044 hata  -47  rota 11552 mm
     +10 ms T        D/C/E/F  91  86  93  80  komut    0/1000  yon  -1088 rota  -1043 hata  -45  rota 11552 mm
     +20 ms T        D/C/E/F 100  87  90  84  komut    0/1000  yon  -1086 rota  -1044 hata  -42  rota 11552 mm
     +33 ms T        D/C/E/F  93  85  91  84  komut    0/1000  yon  -1082 rota  -1044 hata  -39  rota 11552 mm
     +44 ms T        D/C/E/F  45  88  87  85  komut 1000/ 774  yon  -1079 rota  -1044 hata  -36  rota 11552 mm
     +56 ms SOL_BAS  D/C/E/F   0  82  86  83  komut -850/1000  yon  -1077 rota  -1043 hata  -34  rota 11552 mm
     +67 ms SOL      D/C/E/F   5  79  86  81  komut    0/1000  yon  -1073 rota  -1044 hata  -30  rota 11552 mm
     +77 ms SOL      D/C/E/F  47  80  86  82  komut    0/1000  yon  -1071 rota  -1043 hata  -28  rota 11552 mm
     +87 ms SOL      D/C/E/F  93  80  87  84  komut    0/1000  yon  -1068 rota  -1044 hata  -25  rota 11552 mm
     +98 ms SOL      D/C/E/F  93  79  86  83  komut    0/1000  yon  -1066 rota  -1044 hata  -22  rota 11552 mm
    +109 ms SOL      D/C/E/F  96  63  83  83  komut    0/1000  yon  -1063 rota  -1044 hata  -20  rota 11552 mm
    +119 ms SOL      D/C/E/F  96  16  81  83  komut    0/1000  yon  -1060 rota  -1044 hata  -17  rota 11552 mm
    +130 ms SOL      D/C/E/F  98   0  84  85  komut    0/1000  yon  -1057 rota  -1044 hata  -14  rota 11552 mm
    +135 ms SOL      D/C/E/F  98   0  84  85  komut    0/1000  yon  -1056 rota  -1044 hata  -12  rota 11552 mm
    +145 ms SOL_BIT  D/C/E/F  95  73  83  80  komut 1000/   0  yon  -1053 rota  -1044 hata   -9  rota 11552 mm
    +156 ms T        D/C/E/F  93  79  52  79  komut 1000/   0  yon  -1050 rota  -1043 hata   -7  rota 11552 mm
    +168 ms T        D/C/E/F  91  79   4  79  komut 1000/   0  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +181 ms T        D/C/E/F  92  81  51  82  komut 1000/   0  yon  -1044 rota  -1043 hata   -1  rota 11552 mm
    +193 ms T        D/C/E/F  89  80  81  81  komut 1000/ 894  yon  -1043 rota  -1044 hata   +1  rota 11552 mm
    +203 ms T        D/C/E/F  89  84  83  82  komut  962/1000  yon  -1042 rota  -1043 hata   +1  rota 11552 mm
    +214 ms T        D/C/E/F  92  88  83  87  komut  911/1000  yon  -1043 rota  -1044 hata   +1  rota 11552 mm
    +226 ms T        D/C/E/F  96  88  86  85  komut  891/1000  yon  -1044 rota  -1044 hata   +0  rota 11552 mm
    +238 ms T        D/C/E/F  91  90  87  85  komut  903/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +251 ms T        D/C/E/F  93  92  86  88  komut 1000/ 994  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +262 ms T        D/C/E/F  95  94  86  79  komut 1000/ 864  yon  -1045 rota  -1044 hata   -2  rota 11552 mm
    +273 ms T        D/C/E/F  95  89  83  71  komut 1000/ 863  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +283 ms T        D/C/E/F  94  96  83  60  komut 1000/ 813  yon  -1045 rota  -1044 hata   -2  rota 11552 mm
    +293 ms T        D/C/E/F 100  97  92  47  komut 1000/ 808  yon  -1045 rota  -1044 hata   -2  rota 11552 mm
    +304 ms T        D/C/E/F  94  96  93  56  komut 1000/ 843  yon  -1046 rota  -1044 hata   -2  rota 11552 mm
    +316 ms T        D/C/E/F 100  98  95  76  komut 1000/ 940  yon  -1046 rota  -1044 hata   -2  rota 11552 mm
    +327 ms T        D/C/E/F  98  97  96  84  komut  948/1000  yon  -1046 rota  -1044 hata   -3  rota 11552 mm
    +338 ms T        D/C/E/F 100  98  97  85  komut  948/1000  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +350 ms T        D/C/E/F 100  97  96  86  komut  970/1000  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +361 ms T        D/C/E/F 100  98  95  85  komut  995/1000  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +373 ms T        D/C/E/F 100  97  93  84  komut 1000/ 989  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +383 ms T        D/C/E/F  99  97  94  84  komut 1000/ 988  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +393 ms T        D/C/E/F  99  97  94  83  komut 1000/ 987  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +404 ms T        D/C/E/F 100  98  94  83  komut 1000/ 988  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +416 ms T        D/C/E/F 100  96  94  83  komut 1000/ 988  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +427 ms T        D/C/E/F  93  96  95  83  komut  919/1000  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +438 ms T        D/C/E/F  89  84  88  75  komut 1000/ 992  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +449 ms T        D/C/E/F  94  74  85  72  komut 1000/ 958  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +461 ms T        D/C/E/F  73  72  81  71  komut  941/1000  yon  -1047 rota  -1044 hata   -4  rota 11552 mm
    +481 ms T        D/C/E/F  63  72  81  70  komut  910/1000  yon  -1047 rota  -1044 hata   -4  rota 11552 mm
    +492 ms T        D/C/E/F  94  71  75  66  komut 1000/ 844  yon  -1048 rota  -1044 hata   -4  rota 11552 mm
    +504 ms T        D/C/E/F  98  70  75  69  komut 1000/ 842  yon  -1047 rota  -1044 hata   -4  rota 11552 mm
    +516 ms T        D/C/E/F 100  68  70  68  komut 1000/ 838  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +527 ms T        D/C/E/F  96  71  70  68  komut 1000/ 836  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +537 ms T        D/C/E/F  89  81  72  68  komut 1000/ 850  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +549 ms T        D/C/E/F  68  62  70  64  komut 1000/ 738  yon  -1047 rota  -1044 hata   -3  rota 11552 mm
    +559 ms SOL_BAS  D/C/E/F   0  37  64  85  komut -850/1000  yon  -1044 rota  -1043 hata   -1  rota 11552 mm
    +570 ms SOL      D/C/E/F   0  40  81 100  komut -850/1000  yon  -1044 rota  -1044 hata   -0  rota 11552 mm
    +580 ms SOL      D/C/E/F   0  58  89 100  komut -850/1000  yon  -1044 rota  -1044 hata   -0  rota 11552 mm
    +590 ms SOL      D/C/E/F  14 100  86 100  komut -850/1000  yon  -1044 rota  -1044 hata   -1  rota 11552 mm
    +600 ms SOL      D/C/E/F  69 100  89 100  komut -850/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +610 ms SOL      D/C/E/F  89 100  84 100  komut    0/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +621 ms SOL      D/C/E/F 100 100  95 100  komut    0/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +632 ms SOL      D/C/E/F 100  76  93 100  komut    0/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +642 ms SOL      D/C/E/F 100  83  79 100  komut    0/1000  yon  -1045 rota  -1044 hata   -2  rota 11552 mm
    +652 ms SOL      D/C/E/F 100  89  76 100  komut    0/1000  yon  -1045 rota  -1044 hata   -2  rota 11552 mm
    +662 ms SOL      D/C/E/F  44  54  74  87  komut    0/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +672 ms SOL      D/C/E/F 100  60  62  74  komut    0/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +683 ms SOL      D/C/E/F   8  80  61  53  komut    0/1000  yon  -1045 rota  -1044 hata   -1  rota 11552 mm
    +693 ms SOL      D/C/E/F   1  14  65  68  komut    0/1000  yon  -1044 rota  -1044 hata   +0  rota 11552 mm
    +704 ms SOL      D/C/E/F   0  28  68  74  komut    0/1000  yon  -1043 rota  -1044 hata   +1  rota 11552 mm
    +715 ms SOL      D/C/E/F   0  53  74  64  komut    0/1000  yon  -1042 rota  -1044 hata   +1  rota 11552 mm
    +726 ms SOL      D/C/E/F   0 100  67  59  komut    0/1000  yon  -1042 rota  -1043 hata   +2  rota 11552 mm
    +737 ms SOL      D/C/E/F   0 100  69  60  komut    0/1000  yon  -1041 rota  -1044 hata   +3  rota 11552 mm
    +747 ms SOL      D/C/E/F   0  70  72  68  komut    0/1000  yon  -1040 rota  -1044 hata   +3  rota 11552 mm
    +757 ms SOL      D/C/E/F   0  93  66  61  komut    0/1000  yon  -1040 rota  -1044 hata   +4  rota 11552 mm
    +767 ms SOL      D/C/E/F   0 100  62  51  komut    0/1000  yon  -1040 rota  -1044 hata   +4  rota 11552 mm
    +777 ms SOL      D/C/E/F   0  91  68  56  komut    0/1000  yon  -1040 rota  -1044 hata   +4  rota 11552 mm
    +787 ms SOL      D/C/E/F   0  66  74  64  komut    0/1000  yon  -1040 rota  -1044 hata   +4  rota 11552 mm
    +797 ms SOL      D/C/E/F   6  73  75  68  komut    0/1000  yon  -1040 rota  -1044 hata   +4  rota 11552 mm
    +807 ms SOL      D/C/E/F  21 100  68  58  komut    0/1000  yon  -1039 rota  -1044 hata   +4  rota 11552 mm
    +818 ms SOL      D/C/E/F   0 100  64  55  komut    0/1000  yon  -1038 rota  -1043 hata   +5  rota 11552 mm
    +830 ms SOL      D/C/E/F   0 100  59  46  komut    0/1000  yon  -1038 rota  -1044 hata   +6  rota 11552 mm
    +841 ms SOL      D/C/E/F   0  71  75  64  komut    0/1000  yon  -1038 rota  -1044 hata   +6  rota 11552 mm
    +852 ms SOL      D/C/E/F   8  85  75  65  komut    0/1000  yon  -1038 rota  -1044 hata   +6  rota 11552 mm
    +862 ms SOL      D/C/E/F  22  76  72  63  komut    0/1000  yon  -1038 rota  -1045 hata   +7  rota 11552 mm
    +872 ms SOL      D/C/E/F  15 100  68  60  komut    0/1000  yon  -1037 rota  -1044 hata   +7  rota 11552 mm
    +882 ms SOL      D/C/E/F  24 100  61  52  komut    0/1000  yon  -1036 rota  -1043 hata   +7  rota 11552 mm
    +892 ms SOL      D/C/E/F   0 100  57  44  komut    0/1000  yon  -1036 rota  -1043 hata   +7  rota 11552 mm
    +904 ms SOL      D/C/E/F   0 100  67  51  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
    +914 ms SOL      D/C/E/F  30  68  77  68  komut    0/1000  yon  -1037 rota  -1044 hata   +8  rota 11552 mm
    +924 ms SOL      D/C/E/F  26  92  75  67  komut    0/1000  yon  -1037 rota  -1044 hata   +7  rota 11552 mm
    +935 ms SOL      D/C/E/F  31 100  72  56  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
    +945 ms SOL      D/C/E/F  23 100  64  50  komut    0/1000  yon  -1035 rota  -1043 hata   +8  rota 11552 mm
    +956 ms SOL      D/C/E/F   0 100  58  43  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
    +967 ms SOL      D/C/E/F   0 100  70  56  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
    +977 ms SOL      D/C/E/F   5  70  75  71  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
    +987 ms SOL      D/C/E/F  34  90  73  66  komut    0/1000  yon  -1036 rota  -1045 hata   +9  rota 11552 mm
    +998 ms SOL      D/C/E/F  27  68  72  65  komut    0/1000  yon  -1036 rota  -1045 hata  +10  rota 11552 mm
   +1009 ms SOL      D/C/E/F   0 100  68  62  komut    0/1000  yon  -1034 rota  -1044 hata  +10  rota 11552 mm
   +1019 ms SOL      D/C/E/F   0 100  72  58  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
   +1029 ms SOL      D/C/E/F   0 100  74  61  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
   +1039 ms SOL      D/C/E/F   0 100  77  72  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
   +1049 ms SOL      D/C/E/F   0 100  70  61  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
   +1059 ms SOL      D/C/E/F   0  77  71  62  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
   +1069 ms SOL      D/C/E/F   0  92  69  57  komut    0/1000  yon  -1035 rota  -1044 hata   +9  rota 11552 mm
   +1079 ms SOL      D/C/E/F   0 100  68  62  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
   +1089 ms SOL      D/C/E/F   0  86  71  64  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
   +1099 ms SOL      D/C/E/F   0 100  69  51  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
   +1110 ms SOL      D/C/E/F   0 100  42  38  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
   +1121 ms SOL      D/C/E/F   9 100  30  30  komut    0/1000  yon  -1036 rota  -1044 hata   +8  rota 11552 mm
   +1131 ms SOL      D/C/E/F  14 100  21  22  komut    0/1000  yon  -1037 rota  -1044 hata   +7  rota 11552 mm
   +1141 ms SOL      D/C/E/F  18  98  15  19  komut    0/1000  yon  -1037 rota  -1044 hata   +6  rota 11552 mm
   +1151 ms SOL      D/C/E/F  24  71  12  16  komut    0/1000  yon  -1039 rota  -1044 hata   +5  rota 11552 mm
   +1162 ms SOL      D/C/E/F  35  52  11  16  komut    0/1000  yon  -1040 rota  -1044 hata   +4  rota 11552 mm
   +1172 ms SOL      D/C/E/F  50  35   7  14  komut    0/1000  yon  -1041 rota  -1044 hata   +3  rota 11552 mm
   +1182 ms SOL      D/C/E/F  41  23   5  12  komut    0/1000  yon  -1043 rota  -1044 hata   +1  rota 11552 mm
   +1192 ms SOL      D/C/E/F  48  16   5  11  komut    0/1000  yon  -1045 rota  -1045 hata   +1  rota 11555 mm
   +1203 ms SOL      D/C/E/F  43  13   6  10  komut    0/1000  yon  -1047 rota  -1047 hata   +0  rota 11558 mm
   +1213 ms SOL      D/C/E/F  43  13   8  11  komut    0/1000  yon  -1049 rota  -1049 hata   -0  rota 11561 mm
   +1224 ms SOL      D/C/E/F  38  13  10  12  komut    0/1000  yon  -1051 rota  -1051 hata   -0  rota 11563 mm
   +1235 ms SOL      D/C/E/F  26  14  12  13  komut    0/1000  yon  -1054 rota  -1053 hata   -1  rota 11566 mm
   +1246 ms SOL      D/C/E/F  21  13  13  13  komut    0/1000  yon  -1056 rota  -1056 hata   +0  rota 11573 mm
   +1257 ms SOL      D/C/E/F  15  13  13  14  komut    0/1000  yon  -1058 rota  -1058 hata   +0  rota 11576 mm
   +1268 ms SOL      D/C/E/F  12  12  13  13  komut    0/1000  yon  -1059 rota  -1058 hata   -1  rota 11576 mm
   +1278 ms SOL      D/C/E/F   5  11  13  13  komut    0/1000  yon  -1061 rota  -1060 hata   -1  rota 11580 mm
   +1288 ms SOL      D/C/E/F   3  10  13  11  komut    0/1000  yon  -1062 rota  -1062 hata   +0  rota 11584 mm
   +1312 ms SOL      D/C/E/F   0   6   8   7  komut    0/1000  yon  -1065 rota  -1064 hata   -1  rota 11587 mm
   +1323 ms SOL      D/C/E/F   0   5   6   5  komut    0/1000  yon  -1066 rota  -1066 hata   -0  rota 11591 mm
   +1333 ms SOL      D/C/E/F   0   4   5   4  komut    0/1000  yon  -1067 rota  -1067 hata   +0  rota 11595 mm
   +1344 ms SOL      D/C/E/F   0   2   3   2  komut    0/1000  yon  -1068 rota  -1069 hata   +1  rota 11598 mm
```

## Kavsaklar
- eleman 13 X, 3.3 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 17 X, 5.6 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 23 X, 9.8 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 27 X, 11.9 sn: K algisi VAR, donus -, yon degisimi -0 -> duz gecti

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  621 | 27.5 /  6.7 |  4.0 | 1 |  58% | 1
12 R90S  -> 13 X     |  388 |  729 | 13.1 /  4.5 |  7.8 | 4 |  94% | 1
13 X     -> 14 R90S  |  288 |  808 |  1.6 /  0.6 |  0.0 | 2 |  94% | 1
16 R90S  -> 17 X     |  292 |  752 |  2.3 /  0.5 |  0.0 | 3 |  87% | 1
18 L90S  -> 19 R90S  |  340 |  720 |  4.8 /  1.7 | 10.8 | 2 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  789 |  2.9 /  0.6 |  0.0 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 |  758 |  6.1 /  2.1 |  6.7 | 1 |  92% | 1
23 X     -> 24 R90C  |  280 |  800 |  1.0 /  0.3 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  805 |  3.2 /  1.0 |  0.0 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  784 |  3.5 /  1.3 |  0.0 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  641 |  8.6 /  1.7 |  6.7 | 2 |  59% | 1
31 R90S  -> 32 L90S  |  316 |  721 |  4.5 /  1.3 |  0.0 | 3 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  751 |  4.6 /  1.8 |  0.0 | 1 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  777 |  6.8 /  2.0 |  2.1 | 2 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  703 |  6.1 /  2.0 | 10.3 | 1 | 100% | 0
 3 L60S  ->  4 R60S  |  396 |  753 |  4.5 /  1.8 |  0.0 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.10 | SAG |   +0 |    4 | - | duzeltme | 33/24/31/30
  1.12 | SAG |  -55 |  219 | 11 R90C (-1) | kose | 97/92/84/16
  1.69 | SAG |  -25 |  156 | 11 R90C (+140) | kose | 95/92/95/28
  2.19 | SOL |  +24 |  165 | - | duzeltme | 30/93/99/89
  2.36 | SAG |  -80 |  384 | 12 R90S (-57) | kose | 92/0/80/0
  3.16 | SAG |   +0 |    5 | - | duzeltme | 81/46/90/27
  3.62 | SAG |  -96 |  408 | 14 R90S (-62) | kose | 93/88/71/0
  4.30 | SAG |  -85 |  362 | 15 R90S (-51) | kose | 89/76/73/0
  4.93 | SAG |  -86 |  360 | 16 R90S (-52) | kose | 92/87/53/12
  5.58 | SOL |   +0 |    4 | 17 X (-121) | kavsakta | 27/78/64/34
  5.97 | SOL |  +83 |  360 | 18 L90S (-20) | kose | 30/83/87/82
  6.73 | SAG |  -86 |  350 | 19 R90S (-48) | kose | 89/81/59/0
  7.70 | SAG |  -70 |  292 | 20 R90C (-18) | kose | 94/83/64/16
  8.24 | SAG |  -69 |  266 | 21 R90C (-31) | kose | 97/95/87/6
  8.82 | SOL |  +62 |  267 | 22 L90C (-84) | kose | 31/36/96/84
  9.42 | SOL |   +0 |    4 | 22 L90C (+258) | kose | 16/35/88/37
  9.94 | SAG |  -64 |  261 | 24 R90C (-60) | kose | 92/83/83/8
 10.56 | SAG |  -78 |  319 | 25 R90C (-40) | kose | 89/69/83/28
 11.25 | SAG |  -60 |  238 | 26 R90C (-6) | kose | 92/94/61/27
 11.88 | SAG |   +0 |    4 | 27 X (-133) | kavsakta | 42/62/78/14
 12.32 | SAG |  -88 |  374 | 28 R90S (-54) | kose | 91/81/74/0
 13.06 | SAG |  -44 |  209 | 29 R45S (+0) | kose | 94/94/93/16
 13.71 | SOL | +102 |  412 | 30 L90S (-59) | kose | 20/80/84/85
 14.39 | SAG |  -89 |  384 | 31 R90S (-150) | kose | 91/68/78/5
 15.14 | SOL |  +84 |  364 | 32 L90S (-42) | kose | 19/71/84/80
 15.94 | SAG | -132 |  493 | 33 R45S (-46) | kose | 95/93/93/8
 17.19 | SAG |  -90 |  388 | 1 R90S (-54) | kose | 92/77/71/12
 17.87 | SOL |  +86 |  401 | 2 L90S (-40) | kose | 0/38/83/83
 18.64 | SOL |  +49 |  232 | 3 L60S (-4) | kose | 16/59/83/85
 19.35 | SAG |  -50 |  222 | 4 R60S (-27) | kose | 91/92/75/5
 19.86 | SAG | -107 |  399 | 5 R90C (-26) | kose | 88/89/84/8
 20.47 | SOL |  +24 |   89 | 5 R90C (+108) | ters_kipirti | 0/82/86/83
 20.98 | SOL |  -26 |  899 | 5 R90C (+108) | ters_kipirti | 0/37/64/85

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 33 tetik, 5 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.10 | Sağ | 30 | 31 | Keskin | S viraj sonu ile sağ alt yuvarlak köşe arası |
| 2 | 1.12 | Sağ | 16 | 84 | Yay | sağ alt yuvarlak köşe |
| 3 | 1.69 | Sağ | 28 | 95 | Yay | sağ alt yuvarlak köşe |
| 4 | 2.19 | Sol | 30 | 93 | Yay | sağ alt yuvarlak köşe ile sağ kare girişi arası |
| 5 | 2.36 | Sağ | 0 | 80 | Yay | sağ kare girişi |
| 6 | 3.16 | Sağ | 27 | 90 | Yay | sağ kare kavşağı (1. geçiş) |
| 7 | 3.62 | Sağ | 0 | 71 | Yay | sağ kare 1. köşe |
| 8 | 4.30 | Sağ | 0 | 73 | Yay | sağ kare 2. köşe |
| 9 | 4.93 | Sağ | 12 | 53 | Yay | sağ kare 3. köşe |
| 10 | 5.58 | Sol | 27 | 78 | Yay | sağ kare kavşağı (2. geçiş) |
| 11 | 5.97 | Sol | 30 | 83 | Yay | kare çıkışı |
| 12 | 6.73 | Sağ | 0 | 59 | Yay | alt basamak |
| 13 | 7.70 | Sağ | 16 | 64 | Yay | sol alt yuvarlak köşe |
| 14 | 8.24 | Sağ | 6 | 87 | Yay | sol alt yuvarlak köşe 2 |
| 15 | 8.82 | Sol | 31 | 36 | Keskin | yuvarlak kare girişi |
| 16 | 9.42 | Sol | 16 | 35 | Keskin | yuvarlak kare girişi |
| 17 | 9.94 | Sağ | 8 | 83 | Yay | yuvarlak kare 1. köşe |
| 18 | 10.56 | Sağ | 28 | 83 | Yay | yuvarlak kare 2. köşe |
| 19 | 11.25 | Sağ | 27 | 61 | Yay | yuvarlak kare 3. köşe |
| 20 | 11.88 | Sağ | 14 | 78 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 21 | 12.32 | Sağ | 0 | 74 | Yay | sol kenar köşesi |
| 22 | 13.06 | Sağ | 16 | 93 | Yay | zikzak girişi |
| 23 | 13.71 | Sol | 20 | 80 | Yay | zikzak 1. köşe |
| 24 | 14.39 | Sağ | 5 | 78 | Yay | zikzak 2. köşe |
| 25 | 15.14 | Sol | 19 | 71 | Yay | zikzak 3. köşe |
| 26 | 15.94 | Sağ | 8 | 93 | Yay | zikzak çıkışı |
| 27 | 17.19 | Sağ | 12 | 71 | Yay | üst kenar sonu köşesi |
| 28 | 17.87 | Sol | 0 | 38 | Keskin | iç basamak |
| 29 | 18.64 | Sol | 16 | 59 | Yay | çapraz başlangıcı |
| 30 | 19.35 | Sağ | 5 | 75 | Yay | çapraz sonu |
| 31 | 19.86 | Sağ | 8 | 84 | Yay | sağ üst yuvarlak köşe |
| 32 | 20.47 | Sol | 0 | 82 | Yay | sağ üst yuvarlak köşe |
| 33 | 20.98 | Sol | 0 | 37 | Keskin | sağ üst yuvarlak köşe |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.15 | Sol | 30 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | Kavşak |
| 0.06 | 0.16 | Sağ | 29 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 0.10 sn dönüş başladı (okuma 30), 0° / 4 ms |
| 1.05 | 1.09 | Sağ | 50 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.12 | 1.12 | Sağ | 16 | altı | sağ alt yuvarlak köşe | 1.12 sn dönüş başladı (okuma 16), 55° / 219 ms |
| 1.16 | 1.17 | Sağ | 32 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.25 | 1.27 | Sağ | 24 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.30 | 1.31 | Sağ | 14 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.69 | 1.70 | Sağ | 14 | altı | sağ alt yuvarlak köşe | 1.69 sn dönüş başladı (okuma 28), 25° / 156 ms |
| 1.77 | 1.79 | Sağ | 14 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.97 | 2.01 | Sağ | 67 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 2.00 | 2.00 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 2.17 | 2.20 | Sol | 16 | altı | sağ alt yuvarlak köşe ile sağ kare girişi arası | 2.19 sn dönüş başladı (okuma 30), 24° / 165 ms |
| 2.28 | 2.28 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare girişi arası | Yeni dönüş yok |
| 2.38 | 2.39 | Sağ | 30 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.67 | 2.67 | Sağ | 28 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.70 | 2.71 | Sağ | 30 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.88 | 2.89 | Sağ | 72 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.89 | 2.89 | Sol | 74 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 3.10 | 3.12 | Sağ | 50 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 3.16 | 3.18 | Sağ | 27 | altı | sağ kare kavşağı (1. geçiş) | 3.16 sn dönüş başladı (okuma 27), 0° / 5 ms |
| 3.17 | 3.17 | Sol | 22 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.19 | 3.19 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.62 | 3.62 | Sağ | 45 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.63 | 3.64 | Sağ | 20 | altı | sağ kare 1. köşe | Yeni dönüş yok |
| 3.96 | 3.96 | Sağ | 50 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 3.99 | 3.99 | Sağ | 55 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.31 | 4.32 | Sağ | 15 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.59 | 4.59 | Sağ | 31 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.62 | 4.63 | Sağ | 13 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.92 | 4.93 | Sağ | 12 | altı | sağ kare 3. köşe | 4.93 sn dönüş başladı (okuma 12), 86° / 360 ms, keskin köşe |
| 4.95 | 4.95 | Sağ | 53 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.22 | 5.22 | Sağ | 33 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.24 | 5.25 | Sağ | 11 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.58 | 5.58 | Sağ | 34 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.58 | 5.59 | Sol | 27 | altı | sağ kare kavşağı (2. geçiş) | 5.58 sn dönüş başladı (okuma 27), 0° / 4 ms |
| 5.60 | 5.61 | Sağ | 21 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 5.61 | 5.61 | Sol | 31 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.97 | 5.97 | Sol | 30 | altı | kare çıkışı | 5.97 sn dönüş başladı (okuma 30), 83° / 360 ms, keskin köşe |
| 5.99 | 5.99 | Sol | 30 | altı | kare çıkışı | Yeni dönüş yok |
| 6.26 | 6.26 | Sol | 52 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.29 | 6.29 | Sol | 41 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.76 | 6.76 | Sağ | 58 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 7.01 | 7.02 | Sağ | 27 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.04 | 7.05 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.69 | 7.70 | Sağ | 16 | altı | sol alt yuvarlak köşe | 7.70 sn dönüş başladı (okuma 16), 70° / 292 ms |
| 7.72 | 7.73 | Sağ | 9 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.90 | 7.91 | Sağ | 42 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 7.94 | 7.95 | Sağ | 12 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.22 | 8.23 | Sağ | 35 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.26 | 8.28 | Sağ | 16 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.42 | 8.44 | Sağ | 10 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.46 | 8.47 | Sağ | 24 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.82 | 8.82 | Sol | 31 | altı | yuvarlak kare girişi | 8.82 sn dönüş başladı (okuma 31), 62° / 267 ms |
| 8.84 | 8.86 | Sol | 10 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.02 | 9.02 | Sol | 17 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.05 | 9.05 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.41 | 9.43 | Sol | 16 | altı | yuvarlak kare girişi | 9.42 sn dönüş başladı (okuma 16), 0° / 4 ms |
| 9.42 | 9.44 | Sağ | 25 | altı | yuvarlak kare girişi sonrası | Kavşak |
| 9.88 | 9.89 | Sağ | 57 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 9.94 | 9.94 | Sağ | 8 | altı | yuvarlak kare 1. köşe | 9.94 sn dönüş başladı (okuma 8), 64° / 261 ms |
| 9.96 | 9.97 | Sağ | 33 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.01 | 10.01 | Sol | 67 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.12 | 10.14 | Sağ | 9 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.16 | 10.17 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.56 | 10.56 | Sağ | 28 | altı | yuvarlak kare 2. köşe | 10.56 sn dönüş başladı (okuma 28), 78° / 319 ms |
| 10.60 | 10.60 | Sağ | 51 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.69 | 10.69 | Sol | 68 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 10.81 | 10.81 | Sağ | 8 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 10.84 | 10.84 | Sağ | 31 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.25 | 11.25 | Sağ | 27 | altı | yuvarlak kare 3. köşe | 11.25 sn dönüş başladı (okuma 27), 60° / 238 ms |
| 11.28 | 11.28 | Sağ | 44 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.42 | 11.42 | Sağ | 40 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.45 | 11.46 | Sağ | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.88 | 11.89 | Sağ | 14 | altı | yuvarlak kare kavşağı (2. geçiş) | 11.88 sn dönüş başladı (okuma 14), 0° / 4 ms |
| 11.88 | 11.88 | Sol | 42 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 11.90 | 11.90 | Sol | 25 | altı | yuvarlak kare kavşağı (2. geçiş) | Kavşak |
| 12.31 | 12.31 | Sağ | 46 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.33 | 12.34 | Sağ | 10 | altı | sol kenar köşesi | Yeni dönüş yok |
| 12.63 | 12.63 | Sağ | 18 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.65 | 12.66 | Sağ | 11 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 12.83 | 12.83 | Sağ | 72 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 12.98 | 13.01 | Sağ | 65 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.05 | 13.06 | Sağ | 16 | altı | zikzak girişi | 13.06 sn dönüş başladı (okuma 16), 44° / 209 ms, keskin köşe |
| 13.09 | 13.19 | Sağ | 18 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.11 | 13.12 | Sol | 66 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.14 | 13.14 | Sol | 70 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.16 | 13.21 | Sol | 65 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.22 | 13.23 | Sağ | 16 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.39 | 13.40 | Sağ | 63 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 13.64 | 13.65 | Sol | 56 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 13.71 | 13.71 | Sol | 20 | altı | zikzak 1. köşe | 13.71 sn dönüş başladı (okuma 20), 102° / 412 ms, keskin köşe |
| 13.73 | 13.73 | Sol | 38 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.05 | 14.05 | Sol | 41 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.07 | 14.08 | Sol | 8 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.40 | 14.41 | Sağ | 8 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 14.52 | 14.53 | Sol | 61 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.70 | 14.70 | Sağ | 49 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 14.72 | 14.72 | Sağ | 42 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.06 | 15.10 | Sol | 61 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.14 | 15.14 | Sol | 19 | altı | zikzak 3. köşe | 15.14 sn dönüş başladı (okuma 19), 84° / 364 ms, keskin köşe |
| 15.16 | 15.16 | Sol | 34 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 15.44 | 15.44 | Sol | 33 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.46 | 15.47 | Sol | 8 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 15.93 | 15.94 | Sağ | 8 | altı | zikzak çıkışı | 15.94 sn dönüş başladı (okuma 8), 132° / 493 ms, keskin köşe |
| 15.96 | 15.97 | Sağ | 26 | altı | zikzak çıkışı | Yeni dönüş yok |
| 16.36 | 16.37 | Sağ | 31 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.14 | 17.17 | Sağ | 65 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.19 | 17.19 | Sağ | 12 | altı | üst kenar sonu köşesi | 17.19 sn dönüş başladı (okuma 12), 90° / 388 ms, keskin köşe |
| 17.21 | 17.21 | Sağ | 35 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.50 | 17.50 | Sağ | 47 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.53 | 17.53 | Sağ | 47 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 17.86 | 17.86 | Sol | 38 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 17.88 | 17.88 | Sol | 23 | altı | iç basamak | Yeni dönüş yok |
| 18.19 | 18.20 | Sol | 22 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.22 | 18.23 | Sol | 9 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.60 | 18.61 | Sağ | 64 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 18.63 | 18.64 | Sol | 16 | altı | çapraz başlangıcı | 18.64 sn dönüş başladı (okuma 16), 49° / 232 ms, keskin köşe |
| 18.66 | 18.66 | Sol | 57 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 18.77 | 18.79 | Sol | 26 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 18.82 | 18.83 | Sol | 10 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.35 | 19.35 | Sağ | 42 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 19.37 | 19.39 | Sağ | 39 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 19.50 | 19.53 | Sağ | 14 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 19.77 | 19.79 | Sağ | 54 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 19.85 | 19.86 | Sağ | 8 | altı | sağ üst yuvarlak köşe | 19.86 sn dönüş başladı (okuma 8), 107° / 399 ms |
| 19.88 | 19.89 | Sağ | 35 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.07 | 20.09 | Sağ | 53 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.24 | 20.25 | Sol | 27 | altı | kesikli bölüm | Yeni dönüş yok |
| 20.27 | 20.27 | Sol | 52 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.46 | 20.46 | Sol | 45 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.49 | 20.49 | Sol | 47 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.69 | 20.72 | Sağ | 47 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.87 | 20.97 | Sağ | 64 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.88 | 20.90 | Sol | 63 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 20.97 | 20.97 | Sol | 68 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.01 | 21.02 | Sol | 14 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.08 | 21.08 | Sol | 44 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.09 | 21.70 | Sağ | 10 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.10 | 21.10 | Sol | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.22 | 21.22 | Sol | 21 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.27 | 21.30 | Sol | 8 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.33 | 21.36 | Sol | 23 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.40 | 21.41 | Sol | 27 | altı | kesikli bölüm | Yeni dönüş yok |
| 21.54 | 21.68 | Sol | 9 | altı | kesikli bölüm | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.5, 13 X 3.4, 14 R90S 3.7, 15 R90S 4.4, 16 R90S 5.0, 17 X 5.8, 18 L90S 6.0, 19 R90S 6.8, 20 R90C 7.7, 21 R90C 8.3, 22 L90C 8.8, 23 X 9.8, 24 R90C 10.0, 25 R90C 10.7, 26 R90C 11.3, 27 X 12.0, 28 R90S 12.4, 29 R45S 13.1, 30 L90S 13.8, 31 R90S 14.5, 32 L90S 15.2, 33 R45S 16.0, 34 R90S 16.2, 1 R90S 17.3, 2 L90S 17.9, 3 L60S 18.7, 4 R60S 19.4, 5 R90C 19.9

Gorseller:
- docs/analiz/kuzeyking_yarisma_cw_kosu2/2026-11-28-kuzeyking-yarisma-cw-kosu2_kart.png
- docs/analiz/kuzeyking_yarisma_cw_kosu2/2026-11-28-kuzeyking-yarisma-cw-kosu2_donusler.png
- docs/analiz/kuzeyking_yarisma_cw_kosu2/2026-11-28-kuzeyking-yarisma-cw-kosu2_genel.png
- docs/analiz/kuzeyking_yarisma_cw_kosu2/2026-11-28-kuzeyking-yarisma-cw-kosu2_yon.png
- docs/analiz/kuzeyking_yarisma_cw_kosu2/2026-11-28-kuzeyking-yarisma-cw-kosu2_olay1.png
