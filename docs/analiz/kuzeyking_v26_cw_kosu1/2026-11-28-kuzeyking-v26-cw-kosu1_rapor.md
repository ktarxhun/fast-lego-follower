# Kosu analizi: 2026-11-28-kuzeyking-v26-cw-kosu1

Kaynak: YOGUN bellek kaydi (2166 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 23.4 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 89, siyah 27.
Hizalama: robot ve rota yonu arasinda ortalama 3.5 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -3 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11670 / 14096 mm ilerledi).
Son durum: SAG_BIT. Donus 31 (kose 26, duzlukte duzeltme 2, kavsakta 2, ters taraf kipirtisi 1, TERS 0), donuslerde toplam 10.8 sn. Ani teker komut degisimi 119 (5.1/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA  (20.91 - 22.09 sn)
Yer: rota 11490 mm: onceki eleman 4 R60S (326 mm geride), sonraki 6 GAP (122 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotanin 1224 mm GERISINE girdi: bir bolumu tekrar ya da TERS gezdi
- kopus aninda robotun yonu rotadan +96 derece farkli
- geri girdigi yer: rota 10504 mm, eleman 2 L90S'den 80 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota -920 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -118 ms SAG      D/C/E/F  92  94  95  89  komut 1000/   0  yon  -1021 rota  -1022 hata   +1  rota 11438 mm
    -108 ms SAG      D/C/E/F  93  95  98  94  komut 1000/   0  yon  -1023 rota  -1025 hata   +1  rota 11443 mm
     -98 ms SAG      D/C/E/F  94  96  99  93  komut 1000/   0  yon  -1026 rota  -1027 hata   +1  rota 11447 mm
     -77 ms SAG      D/C/E/F  94  97  98  89  komut 1000/   0  yon  -1032 rota  -1031 hata   -0  rota 11454 mm
     -66 ms SAG      D/C/E/F  94  97  96  89  komut 1000/   0  yon  -1035 rota  -1034 hata   -1  rota 11458 mm
     -55 ms SAG      D/C/E/F  95  96  95  91  komut 1000/   0  yon  -1038 rota  -1036 hata   -1  rota 11462 mm
     -43 ms SAG      D/C/E/F  94  94  97  90  komut 1000/   0  yon  -1042 rota  -1041 hata   -0  rota 11472 mm
     -32 ms SAG      D/C/E/F  95  94  96  87  komut 1000/   0  yon  -1045 rota  -1045 hata   +0  rota 11478 mm
     -21 ms SAG      D/C/E/F  93  93  96  88  komut 1000/   0  yon  -1048 rota  -1048 hata   -0  rota 11483 mm
     -10 ms SAG      D/C/E/F  95  90  95  88  komut 1000/   0  yon  -1052 rota  -1050 hata   -1  rota 11487 mm
      +0 ms SAG      D/C/E/F  97  91  94  89  komut 1000/   0  yon  -1055 rota  -1053 hata   -2  rota 11490 mm
     +10 ms SAG      D/C/E/F  96  90  92  89  komut 1000/   0  yon  -1058 rota  -1055 hata   -2  rota 11495 mm
     +22 ms SAG      D/C/E/F  95  89  88  89  komut 1000/   0  yon  -1061 rota  -1060 hata   -1  rota 11504 mm
     +33 ms SAG      D/C/E/F  94  87  89  90  komut 1000/   0  yon  -1065 rota  -1065 hata   -0  rota 11512 mm
     +43 ms SAG      D/C/E/F  95  85  89  89  komut 1000/   0  yon  -1068 rota  -1066 hata   -2  rota 11517 mm
     +53 ms SAG      D/C/E/F  92  81  86  87  komut 1000/   0  yon  -1071 rota  -1069 hata   -2  rota 11520 mm
     +63 ms SAG      D/C/E/F  94  80  86  91  komut 1000/   0  yon  -1074 rota  -1073 hata   -1  rota 11532 mm
     +73 ms SAG      D/C/E/F  96  81  86  88  komut 1000/   0  yon  -1077 rota  -1077 hata   +0  rota 11544 mm
     +84 ms SAG      D/C/E/F  95  80  87  92  komut 1000/   0  yon  -1080 rota  -1079 hata   -1  rota 11554 mm
     +94 ms SAG      D/C/E/F  96  80  85  89  komut 1000/   0  yon  -1083 rota  -1080 hata   -3  rota 11561 mm
    +104 ms SAG      D/C/E/F  95  79  85  91  komut 1000/   0  yon  -1086 rota  -1081 hata   -5  rota 11565 mm
    +114 ms SAG      D/C/E/F  93  80  85  90  komut 1000/   0  yon  -1089 rota  -1081 hata   -8  rota 11569 mm
    +126 ms SAG      D/C/E/F  91  82  86  94  komut 1000/   0  yon  -1092 rota  -1082 hata  -11  rota 11573 mm
    +136 ms SAG      D/C/E/F  35  80  86  92  komut 1000/   0  yon  -1096 rota  -1081 hata  -15  rota 11579 mm
    +141 ms SAG      D/C/E/F   0  80  86  92  komut 1000/   0  yon  -1097 rota  -1082 hata  -15  rota 11579 mm
    +154 ms SAG_BIT  D/C/E/F  50  76  85  91  komut -850/1000  yon  -1102 rota  -1082 hata  -20  rota 11585 mm
    +166 ms T        D/C/E/F  87  78  81  86  komut -850/1000  yon  -1105 rota  -1082 hata  -23  rota 11590 mm
    +176 ms T        D/C/E/F  91  79  82  88  komut -850/1000  yon  -1108 rota  -1083 hata  -25  rota 11593 mm
    +188 ms T        D/C/E/F  88  76  83  88  komut -850/1000  yon  -1111 rota  -1083 hata  -28  rota 11597 mm
    +198 ms T        D/C/E/F  91  81  82  85  komut -850/1000  yon  -1112 rota  -1083 hata  -29  rota 11599 mm
    +209 ms T        D/C/E/F  95  83  84  87  komut -850/1000  yon  -1113 rota  -1084 hata  -29  rota 11601 mm
    +220 ms T        D/C/E/F  92  84  88  90  komut -850/1000  yon  -1113 rota  -1084 hata  -28  rota 11603 mm
    +232 ms T        D/C/E/F  97  90  89  90  komut -850/1000  yon  -1112 rota  -1085 hata  -28  rota 11605 mm
    +244 ms T        D/C/E/F  93  89  90  91  komut    0/1000  yon  -1112 rota  -1084 hata  -27  rota 11607 mm
    +254 ms T        D/C/E/F 100  91  91  87  komut    0/1000  yon  -1111 rota  -1084 hata  -26  rota 11609 mm
    +264 ms T        D/C/E/F 100  96  94  94  komut    0/1000  yon  -1109 rota  -1085 hata  -24  rota 11612 mm
    +276 ms T        D/C/E/F  97  95  92  90  komut    0/1000  yon  -1108 rota  -1085 hata  -23  rota 11615 mm
    +286 ms T        D/C/E/F 100  96  93  86  komut    0/1000  yon  -1106 rota  -1085 hata  -21  rota 11617 mm
    +296 ms T        D/C/E/F 100  98  92  95  komut    0/1000  yon  -1104 rota  -1086 hata  -19  rota 11622 mm
    +307 ms T        D/C/E/F  97  95  90  87  komut    0/1000  yon  -1103 rota  -1086 hata  -17  rota 11625 mm
    +317 ms T        D/C/E/F 100  97  92  89  komut    0/1000  yon  -1101 rota  -1086 hata  -15  rota 11629 mm
    +327 ms T        D/C/E/F  95  96  95  90  komut    0/1000  yon  -1099 rota  -1087 hata  -12  rota 11635 mm
    +337 ms T        D/C/E/F  98  97  94  86  komut    0/1000  yon  -1097 rota  -1087 hata  -10  rota 11638 mm
    +347 ms T        D/C/E/F  96  96  96  90  komut    0/1000  yon  -1094 rota  -1087 hata   -7  rota 11642 mm
    +359 ms T        D/C/E/F 100  98  95  89  komut    0/1000  yon  -1092 rota  -1086 hata   -5  rota 11645 mm
    +372 ms T        D/C/E/F  95  98  93  88  komut 1000/ 495  yon  -1089 rota  -1086 hata   -3  rota 11649 mm
    +382 ms T        D/C/E/F  98  98  93  88  komut 1000/ 560  yon  -1086 rota  -1086 hata   +0  rota 11654 mm
    +394 ms T        D/C/E/F  86  96  92  88  komut 1000/ 639  yon  -1083 rota  -1085 hata   +1  rota 11656 mm
    +407 ms T        D/C/E/F   2  92  94  86  komut 1000/ 903  yon  -1080 rota  -1083 hata   +3  rota 11661 mm
    +412 ms SOL_BAS  D/C/E/F   2  92  94  86  komut -1000/1000  yon  -1079 rota  -1082 hata   +3  rota 11663 mm
    +422 ms SOL      D/C/E/F   0  91  96  89  komut    0/1000  yon  -1078 rota  -1081 hata   +3  rota 11670 mm
    +432 ms SOL      D/C/E/F  35  92  98  90  komut    0/1000  yon  -1077 rota  -1080 hata   +3  rota 11675 mm
    +443 ms SOL      D/C/E/F  52  92  97  88  komut    0/1000  yon  -1076 rota  -1078 hata   +3  rota 11679 mm
    +455 ms SOL      D/C/E/F  77  90  97  82  komut    0/1000  yon  -1075 rota  -1077 hata   +3  rota 11685 mm
    +465 ms SOL      D/C/E/F  92  90  96  82  komut    0/1000  yon  -1074 rota  -1077 hata   +3  rota 11689 mm
    +476 ms SOL      D/C/E/F  95  89  93  87  komut    0/1000  yon  -1072 rota  -1077 hata   +5  rota 11693 mm
    +486 ms SOL      D/C/E/F 100  88  91  91  komut    0/1000  yon  -1070 rota  -1077 hata   +8  rota 11698 mm
    +496 ms SOL      D/C/E/F  95  86  92  88  komut    0/1000  yon  -1068 rota  -1077 hata   +9  rota 11700 mm
    +507 ms SOL      D/C/E/F 100  86  92  89  komut    0/1000  yon  -1065 rota  -1078 hata  +12  rota 11704 mm
    +517 ms SOL      D/C/E/F  98  84  93  87  komut    0/1000  yon  -1063 rota  -1079 hata  +16  rota 11710 mm
    +528 ms SOL      D/C/E/F  99  84  92  87  komut    0/1000  yon  -1060 rota  -1079 hata  +19  rota 11714 mm
    +538 ms SOL      D/C/E/F  93  83  90  86  komut    0/1000  yon  -1057 rota  -1080 hata  +23  rota 11718 mm
    +549 ms SOL      D/C/E/F  99  85  87  87  komut    0/1000  yon  -1054 rota  -1080 hata  +26  rota 11722 mm
    +559 ms SOL      D/C/E/F  97  84  85  88  komut    0/1000  yon  -1051 rota  -1080 hata  +29  rota 11726 mm
    +569 ms SOL      D/C/E/F  96  82  84  85  komut    0/1000  yon  -1048 rota  -1077 hata  +29  rota 11678 mm
    +579 ms SOL      D/C/E/F 100  84  83  85  komut    0/1000  yon  -1045 rota  -1070 hata  +25  rota 11578 mm
    +589 ms SOL      D/C/E/F  97  84  83  64  komut    0/1000  yon  -1043  (ROTADAN KOPUK)
    +600 ms SOL      D/C/E/F 100  86  83  38  komut    0/1000  yon  -1039  (ROTADAN KOPUK)
    +611 ms SOL      D/C/E/F  95  84  84  64  komut    0/1000  yon  -1036  (ROTADAN KOPUK)
    +622 ms SOL      D/C/E/F  98  84  80  86  komut    0/1000  yon  -1033  (ROTADAN KOPUK)
    +632 ms SOL      D/C/E/F  96  83  83  87  komut    0/1000  yon  -1030  (ROTADAN KOPUK)
    +642 ms SOL      D/C/E/F 100  86  81  86  komut    0/1000  yon  -1027  (ROTADAN KOPUK)
    +653 ms SOL      D/C/E/F  94  86  81  87  komut    0/1000  yon  -1023  (ROTADAN KOPUK)
    +663 ms SOL      D/C/E/F  98  87  82  86  komut    0/1000  yon  -1020  (ROTADAN KOPUK)
    +674 ms SOL      D/C/E/F  97  87  83  87  komut    0/1000  yon  -1017  (ROTADAN KOPUK)
    +686 ms SOL      D/C/E/F  96  87  83  84  komut    0/1000  yon  -1013  (ROTADAN KOPUK)
    +697 ms SOL      D/C/E/F  97  88  82  85  komut    0/1000  yon  -1010 rota   -992 hata  -18  rota 10531 mm
    +708 ms SOL      D/C/E/F  96  88  83  85  komut    0/1000  yon  -1007 rota   -992 hata  -14  rota 10536 mm
    +719 ms SOL      D/C/E/F  96  89  82  87  komut    0/1000  yon  -1003 rota   -992 hata  -11  rota 10540 mm
    +729 ms SOL      D/C/E/F  96  89  82  87  komut    0/1000  yon  -1000 rota   -992 hata   -8  rota 10544 mm
    +739 ms SOL      D/C/E/F 100  91  85  87  komut    0/1000  yon   -997 rota   -991 hata   -6  rota 10547 mm
    +749 ms SOL      D/C/E/F 100  90  87  86  komut    0/1000  yon   -994 rota   -992 hata   -2  rota 10552 mm
    +759 ms SOL      D/C/E/F 100  93  87  87  komut    0/1000  yon   -991 rota   -991 hata   +1  rota 10555 mm
    +769 ms SOL      D/C/E/F 100  97  90  91  komut    0/1000  yon   -988 rota   -992 hata   +4  rota 10559 mm
    +779 ms SOL      D/C/E/F 100 100  91 100  komut    0/1000  yon   -985 rota   -991 hata   +6  rota 10564 mm
    +790 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -985 rota   -992 hata   +7  rota 10567 mm
    +817 ms SOL      D/C/E/F 100 100  98  96  komut    0/1000  yon   -986 rota   -992 hata   +6  rota 10572 mm
    +827 ms SOL      D/C/E/F  98  92  96  89  komut    0/1000  yon   -988 rota   -992 hata   +5  rota 10582 mm
    +837 ms SOL      D/C/E/F  84  88  90  91  komut    0/1000  yon   -988 rota   -992 hata   +4  rota 10586 mm
    +848 ms SOL      D/C/E/F  84  72  74  82  komut    0/1000  yon   -987 rota   -992 hata   +5  rota 10590 mm
    +859 ms SOL      D/C/E/F  58  61  67  54  komut    0/1000  yon   -987 rota   -993 hata   +6  rota 10595 mm
    +869 ms SOL      D/C/E/F  54  61  65  53  komut    0/1000  yon   -986 rota   -992 hata   +6  rota 10595 mm
    +879 ms SOL      D/C/E/F  58  62  65  56  komut    0/1000  yon   -985 rota   -992 hata   +7  rota 10599 mm
    +887 ms SOL      D/C/E/F  56  57  62  56  komut    0/1000  yon   -984 rota   -992 hata   +8  rota 10601 mm
    +898 ms SOL_BIT  D/C/E/F  50  56  58  56  komut 1000/   0  yon   -982 rota   -992 hata  +10  rota 10605 mm
    +908 ms T        D/C/E/F  49  58  60  56  komut 1000/   0  yon   -980 rota   -992 hata  +12  rota 10609 mm
    +918 ms T        D/C/E/F  54  61  64 100  komut 1000/   0  yon   -979 rota   -992 hata  +13  rota 10611 mm
    +931 ms T        D/C/E/F  68  72  76 100  komut  888/ 871  yon   -978 rota   -992 hata  +14  rota 10615 mm
    +943 ms T        D/C/E/F  83  83  91  40  komut  983/ 896  yon   -977 rota   -992 hata  +15  rota 10618 mm
    +956 ms T        D/C/E/F  82  92  51  49  komut 1000/ 789  yon   -977 rota   -992 hata  +15  rota 10624 mm
    +966 ms T        D/C/E/F  66  60  12  73  komut 1000/ 677  yon   -978 rota   -992 hata  +14  rota 10628 mm
    +978 ms T        D/C/E/F  57  37  31 100  komut  707/1000  yon   -978 rota   -992 hata  +14  rota 10634 mm
    +991 ms T        D/C/E/F 100  63  37  72  komut 1000/ 904  yon   -979 rota   -990 hata  +11  rota 10642 mm
   +1004 ms T        D/C/E/F 100  40  16  29  komut 1000/ 903  yon   -980 rota   -988 hata   +8  rota 10647 mm
   +1016 ms T        D/C/E/F 100  68  20  36  komut 1000/ 723  yon   -981 rota   -981 hata   +0  rota 10656 mm
   +1027 ms T        D/C/E/F  97  46  25  37  komut 1000/ 750  yon   -982 rota   -981 hata   -0  rota 10656 mm
   +1036 ms SOL_BAS  D/C/E/F  27  22  21  94  komut -1000/1000  yon   -982 rota   -982 hata   +0  rota 10656 mm
   +1046 ms SOL      D/C/E/F  14  46  16  62  komut -1000/1000  yon   -980 rota   -981 hata   +1  rota 10656 mm
   +1056 ms SOL      D/C/E/F 100 100 100 100  komut -1000/1000  yon   -979 rota   -980 hata   +1  rota 10657 mm
   +1066 ms SOL      D/C/E/F 100 100 100 100  komut -1000/1000  yon   -977 rota   -977 hata   -1  rota 10662 mm
   +1076 ms SOL      D/C/E/F 100 100 100 100  komut -1000/1000  yon   -976 rota   -974 hata   -1  rota 10663 mm
   +1087 ms SOL      D/C/E/F 100 100 100 100  komut    0/1000  yon   -973 rota   -971 hata   -2  rota 10666 mm
   +1097 ms SOL      D/C/E/F  71 100  55 100  komut    0/1000  yon   -970 rota   -969 hata   -2  rota 10668 mm
   +1108 ms SOL      D/C/E/F  97  52  36  27  komut    0/1000  yon   -967 rota   -966 hata   -2  rota 10671 mm
   +1121 ms SOL      D/C/E/F  82  63  24  42  komut    0/1000  yon   -963 rota   -962 hata   -2  rota 10673 mm
   +1131 ms SOL      D/C/E/F  79  64  36  63  komut    0/1000  yon   -960 rota   -959 hata   -2  rota 10677 mm
   +1141 ms SOL      D/C/E/F  75  85  32  17  komut    0/1000  yon   -957 rota   -955 hata   -2  rota 10678 mm
   +1151 ms SOL      D/C/E/F  69  82  35  23  komut    0/1000  yon   -955 rota   -952 hata   -3  rota 10683 mm
   +1161 ms SOL      D/C/E/F  70  76  30   8  komut    0/1000  yon   -951 rota   -948 hata   -3  rota 10684 mm
   +1162 ms SOL      D/C/E/F  70  76  30   8  komut    0/1000  yon   -951 rota   -948 hata   -3  rota 10684 mm
   +1173 ms SOL_BIT  D/C/E/F  68  72  36   8  komut 1000/ 280  yon   -949 rota   -945 hata   -4  rota 10690 mm
   +1187 ms T        D/C/E/F  66  74  34   0  komut 1000/ 340  yon   -945 rota   -941 hata   -4  rota 10694 mm
   +1199 ms T        D/C/E/F  66  71  50   0  komut 1000/ 490  yon   -943 rota   -939 hata   -4  rota 10698 mm
   +1211 ms SAG_BAS  D/C/E/F  67  67  40   0  komut 1000/-1000  yon   -941 rota   -936 hata   -4  rota 10703 mm
   +1221 ms SAG      D/C/E/F  68  66  34   0  komut 1000/-1000  yon   -939 rota   -935 hata   -4  rota 10708 mm
```

## Kavsaklar
- eleman 13 X, 3.1 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 5.6 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 23 X, 9.8 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 27 X, 12.2 sn: K algisi yok, donus [('SOL', 0)], yon degisimi -1 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  772 |  4.6 /  1.5 |  0.0 | 2 |  98% | 1
12 R90S  -> 13 X     |  388 |  742 |  7.8 /  2.3 |  0.0 | 4 |  94% | 0
13 X     -> 14 R90S  |  288 |  800 |  1.4 /  0.4 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  733 |  1.5 /  0.3 |  0.0 | 3 |  90% | 1
18 L90S  -> 19 R90S  |  340 |  686 | 16.9 /  5.7 |  5.3 | 1 | 100% | 0
19 R90S  -> 20 R90C  |  540 |  732 |  7.9 /  1.9 |  0.0 | 3 | 100% | 0
22 L90C  -> 23 X     |  452 |  712 |  8.8 /  3.0 |  3.8 | 1 |  94% | 1
23 X     -> 24 R90C  |  280 |  765 |  3.4 /  1.2 |  0.0 | 1 | 100% | 0
27 X     -> 28 R90S  |  344 |  787 |  1.3 /  0.5 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  754 |  2.3 /  0.9 |  0.0 | 1 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  625 |  7.8 /  1.5 |  6.2 | 2 |  60% | 1
31 R90S  -> 32 L90S  |  316 |  740 |  2.8 /  0.7 |  0.0 | 0 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  749 |  2.7 /  0.6 |  0.0 | 0 | 100% | 0
34 R90S  ->  1 R90S  |  616 |  793 |  3.6 /  0.9 |  2.1 | 0 |  98% | 1
 1 R90S  ->  2 L90S  |  316 |  527 | 13.7 /  4.3 | 14.4 | 1 |  96% | 0
 3 L60S  ->  4 R60S  |  396 |  733 |  6.4 /  2.2 |  3.8 | 2 |  97% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.11 | SAG |   -0 |    4 | - | duzeltme | 37/26/24/31
  1.05 | SAG |  -65 |  282 | 11 R90C (+1) | kose | 94/83/82/8
  2.21 | SAG |  -89 |  402 | 12 R90S (-62) | kose | 94/89/6/0
  3.48 | SAG |  -96 |  436 | 14 R90S (-54) | kose | 89/78/77/19
  4.21 | SAG |  -83 |  378 | 15 R90S (-50) | kose | 97/4/47/33
  4.86 | SAG |  -88 |  374 | 16 R90S (-53) | kose | 94/85/50/10
  5.51 | SOL |   +0 |    6 | 17 X (-138) | kavsakta | 13/62/80/48
  5.91 | SOL |  +97 |  453 | 18 L90S (-32) | kose | 0/18/80/87
  6.76 | SAG |  -89 |  399 | 19 R90S (-51) | kose | 92/64/62/0
  7.78 | SAG |  -72 |  309 | 20 R90C (-19) | kose | 93/85/56/33
  8.34 | SAG |  -72 |  291 | 21 R90C (-34) | kose | 94/84/82/20
  8.96 | SOL |  +75 |  336 | 22 L90C (-22) | kose | 0/73/84/85
  9.60 | SOL |   +0 |   10 | 22 L90C (+354) | kose | 8/75/79/44
 10.14 | SAG |  -59 |  257 | 24 R90C (-40) | kose | 93/93/91/14
 10.77 | SAG |  -87 |  385 | 25 R90C (-51) | kose | 93/76/82/4
 11.55 | SAG |  -69 |  297 | 26 R90C (-5) | kose | 94/93/66/13
 12.24 | SOL |   +0 |    5 | 27 X (-58) | kavsakta | 7/77/74/44
 12.68 | SAG | -100 |  464 | 28 R90S (-56) | kose | 91/81/37/2
 13.52 | SAG |  -45 |  229 | 29 R45S (-19) | kose | 94/95/87/14
 14.20 | SOL | +101 |  446 | 30 L90S (-58) | kose | 31/83/74/88
 14.94 | SAG |  -92 |  418 | 31 R90S (-142) | kose | 96/76/90/21
 15.73 | SOL |  +93 |  415 | 32 L90S (-42) | kose | 0/49/83/85
 16.56 | SAG | -136 |  531 | 33 R45S (-50) | kose | 89/85/81/3
 17.85 | SAG |  -93 |  409 | 1 R90S (-63) | kose | 94/70/77/0
 18.57 | SOL |  +80 |  366 | 2 L90S (-35) | kose | 31/70/82/89
 19.32 | SOL |  +48 |  237 | 3 L60S (+0) | kose | 19/32/91/86
 20.07 | SAG |  -53 |  252 | 4 R60S (-67) | kose | 87/81/55/0
 20.62 | SAG | -113 |  450 | 5 R90C (-30) | kose | 93/84/58/9
 21.33 | SOL |  +97 |  486 | 6 GAP (+51) | duzeltme | 2/92/94/86
 21.95 | SOL |  +33 |  137 | 3 L60S (+16) | kose | 27/22/21/94
 22.13 | SAG |   -6 | 1316 | 3 L60S (+63) | ters_kipirti | 67/67/40/0

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 31 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.11 | Sağ | 31 | 24 | Keskin | S viraj sonu ile sağ alt yuvarlak köşe arası |
| 2 | 1.05 | Sağ | 8 | 82 | Yay | sağ alt yuvarlak köşe |
| 3 | 2.21 | Sağ | 0 | 6 | Keskin | sağ kare girişi |
| 4 | 3.48 | Sağ | 19 | 77 | Yay | sağ kare 1. köşe |
| 5 | 4.21 | Sağ | 33 | 47 | Keskin | sağ kare 2. köşe |
| 6 | 4.86 | Sağ | 10 | 50 | Yay | sağ kare 3. köşe |
| 7 | 5.51 | Sol | 13 | 62 | Yay | sağ kare kavşağı (2. geçiş) |
| 8 | 5.91 | Sol | 0 | 18 | Keskin | kare çıkışı |
| 9 | 6.76 | Sağ | 0 | 62 | Yay | alt basamak |
| 10 | 7.78 | Sağ | 33 | 56 | Yay | sol alt yuvarlak köşe |
| 11 | 8.34 | Sağ | 20 | 82 | Yay | sol alt yuvarlak köşe 2 |
| 12 | 8.96 | Sol | 0 | 73 | Yay | yuvarlak kare girişi |
| 13 | 9.60 | Sol | 8 | 75 | Yay | yuvarlak kare girişi |
| 14 | 10.14 | Sağ | 14 | 91 | Yay | yuvarlak kare 1. köşe |
| 15 | 10.77 | Sağ | 4 | 82 | Yay | yuvarlak kare 2. köşe |
| 16 | 11.55 | Sağ | 13 | 66 | Yay | yuvarlak kare 3. köşe |
| 17 | 12.24 | Sol | 7 | 77 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 18 | 12.68 | Sağ | 2 | 37 | Keskin | sol kenar köşesi |
| 19 | 13.52 | Sağ | 14 | 87 | Yay | zikzak girişi |
| 20 | 14.20 | Sol | 31 | 83 | Yay | zikzak 1. köşe |
| 21 | 14.94 | Sağ | 21 | 90 | Yay | zikzak 2. köşe |
| 22 | 15.73 | Sol | 0 | 49 | Keskin | zikzak 3. köşe |
| 23 | 16.56 | Sağ | 3 | 81 | Yay | zikzak çıkışı |
| 24 | 17.85 | Sağ | 0 | 77 | Yay | üst kenar sonu köşesi |
| 25 | 18.57 | Sol | 31 | 70 | Yay | iç basamak |
| 26 | 19.32 | Sol | 19 | 32 | Keskin | çapraz başlangıcı |
| 27 | 20.07 | Sağ | 0 | 55 | Yay | çapraz sonu |
| 28 | 20.62 | Sağ | 9 | 58 | Yay | sağ üst yuvarlak köşe |
| 29 | 21.33 | Sol | 2 | 92 | Yay | kesikli bölüm |
| 30 | 21.95 | Sol | 27 | 22 | Keskin | çapraz başlangıcı |
| 31 | 22.13 | Sağ | 0 | 40 | Keskin | çapraz başlangıcı |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.17 | Sağ | 31 | altı | S viraj sonu ile sağ alt yuvarlak köşe arası | 0.11 sn dönüş başladı (okuma 31), 0° / 4 ms |
| 0.08 | 0.15 | Sol | 35 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.98 | 1.00 | Sağ | 55 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.05 | 1.05 | Sağ | 8 | altı | sağ alt yuvarlak köşe | 1.05 sn dönüş başladı (okuma 8), 65° / 282 ms |
| 1.07 | 1.08 | Sağ | 25 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.25 | 1.25 | Sağ | 40 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.29 | 1.30 | Sağ | 13 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.20 | 2.20 | Sağ | 37 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.22 | 2.22 | Sağ | 22 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.54 | 2.54 | Sağ | 32 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.56 | 2.57 | Sağ | 10 | altı | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.97 | 3.00 | Sağ | 52 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.02 | 3.02 | Sol | 44 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.02 | 3.04 | Sağ | 9 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.04 | 3.04 | Sol | 22 | altı | sağ kare kavşağı (1. geçiş) | Kavşak |
| 3.06 | 3.06 | Sağ | 62 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.48 | 3.48 | Sağ | 19 | altı | sağ kare 1. köşe | 3.48 sn dönüş başladı (okuma 19), 96° / 436 ms, keskin köşe |
| 3.50 | 3.50 | Sağ | 46 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 3.84 | 3.86 | Sağ | 12 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.06 | 4.07 | Sağ | 72 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.21 | 4.21 | Sağ | 33 | altı | sağ kare 2. köşe | 4.21 sn dönüş başladı (okuma 33), 83° / 378 ms, keskin köşe |
| 4.23 | 4.23 | Sağ | 30 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.51 | 4.52 | Sağ | 11 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.54 | 4.54 | Sağ | 36 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.85 | 4.86 | Sağ | 10 | altı | sağ kare 3. köşe | 4.86 sn dönüş başladı (okuma 10), 88° / 374 ms, keskin köşe |
| 4.88 | 4.88 | Sağ | 59 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.16 | 5.16 | Sağ | 51 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.19 | 5.19 | Sağ | 42 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.44 | 5.46 | Sol | 68 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.51 | 5.52 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.51 | 5.53 | Sol | 13 | altı | sağ kare kavşağı (2. geçiş) | 5.51 sn dönüş başladı (okuma 13), 0° / 6 ms |
| 5.54 | 5.54 | Sağ | 65 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.90 | 5.90 | Sol | 38 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 5.92 | 5.92 | Sol | 28 | altı | kare çıkışı | Yeni dönüş yok |
| 6.28 | 6.28 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.31 | 6.31 | Sol | 60 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.75 | 6.75 | Sağ | 40 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 6.77 | 6.78 | Sağ | 10 | altı | alt basamak | Yeni dönüş yok |
| 7.08 | 7.09 | Sağ | 12 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.11 | 7.11 | Sağ | 27 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.78 | 7.78 | Sağ | 33 | altı | sol alt yuvarlak köşe | 7.78 sn dönüş başladı (okuma 33), 72° / 309 ms |
| 7.81 | 7.81 | Sağ | 42 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 7.99 | 8.01 | Sağ | 15 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.04 | 8.05 | Sağ | 32 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.34 | 8.34 | Sağ | 20 | altı | sol alt yuvarlak köşe 2 | 8.34 sn dönüş başladı (okuma 20), 72° / 291 ms |
| 8.38 | 8.39 | Sağ | 26 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.55 | 8.56 | Sağ | 18 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.59 | 8.59 | Sağ | 16 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.95 | 8.95 | Sol | 41 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 8.98 | 8.98 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.23 | 9.23 | Sol | 31 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.26 | 9.26 | Sol | 57 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.59 | 9.60 | Sol | 8 | altı | yuvarlak kare girişi | 9.60 sn dönüş başladı (okuma 8), 0° / 10 ms |
| 9.60 | 9.60 | Sağ | 44 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.62 | 9.62 | Sağ | 25 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.62 | 9.62 | Sol | 61 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.07 | 10.09 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.13 | 10.14 | Sağ | 14 | altı | yuvarlak kare 1. köşe | 10.14 sn dönüş başladı (okuma 14), 59° / 257 ms |
| 10.16 | 10.17 | Sağ | 12 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.21 | 10.21 | Sol | 65 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.33 | 10.33 | Sağ | 59 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.36 | 10.37 | Sağ | 20 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.79 | 10.79 | Sağ | 47 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 10.95 | 10.96 | Sol | 69 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.08 | 11.08 | Sağ | 40 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.11 | 11.11 | Sağ | 45 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.55 | 11.55 | Sağ | 13 | altı | yuvarlak kare 3. köşe | 11.55 sn dönüş başladı (okuma 13), 69° / 297 ms |
| 11.57 | 11.59 | Sağ | 28 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.77 | 11.78 | Sağ | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 11.80 | 11.80 | Sağ | 39 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.23 | 12.23 | Sol | 69 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.24 | 12.24 | Sağ | 44 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.26 | 12.26 | Sol | 64 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.26 | 12.27 | Sağ | 14 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.67 | 12.67 | Sağ | 54 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 12.69 | 12.70 | Sağ | 8 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.06 | 13.08 | Sağ | 16 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.10 | 13.11 | Sağ | 18 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.44 | 13.46 | Sağ | 65 | üstü veya eşit | zikzak girişi | Yeni dönüş yok |
| 13.51 | 13.52 | Sağ | 14 | altı | zikzak girişi | 13.52 sn dönüş başladı (okuma 14), 45° / 229 ms, keskin köşe |
| 13.54 | 13.67 | Sağ | 13 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.55 | 13.56 | Sol | 60 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.60 | 13.61 | Sol | 73 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.63 | 13.66 | Sol | 68 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.70 | 13.70 | Sağ | 28 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.88 | 13.89 | Sağ | 61 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.12 | 14.15 | Sol | 60 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.20 | 14.20 | Sol | 31 | altı | zikzak 1. köşe | 14.20 sn dönüş başladı (okuma 31), 101° / 446 ms, keskin köşe |
| 14.22 | 14.22 | Sol | 30 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 14.57 | 14.58 | Sol | 11 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.60 | 14.60 | Sol | 33 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.94 | 14.94 | Sağ | 21 | altı | zikzak 2. köşe | 14.94 sn dönüş başladı (okuma 21), 92° / 418 ms, keskin köşe |
| 14.96 | 14.96 | Sağ | 48 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.07 | 15.09 | Sol | 58 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.30 | 15.31 | Sağ | 8 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.66 | 15.67 | Sol | 65 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 15.74 | 15.75 | Sol | 13 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.08 | 16.08 | Sol | 53 | üstü veya eşit | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.56 | 16.56 | Sağ | 37 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 16.58 | 16.59 | Sağ | 30 | altı | zikzak çıkışı | Yeni dönüş yok |
| 17.02 | 17.03 | Sağ | 8 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.05 | 17.06 | Sağ | 25 | altı | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.85 | 17.85 | Sağ | 49 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 17.88 | 17.88 | Sağ | 64 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.20 | 18.20 | Sağ | 30 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.22 | 18.22 | Sağ | 73 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.57 | 18.57 | Sol | 31 | altı | iç basamak | 18.57 sn dönüş başladı (okuma 31), 80° / 366 ms, keskin köşe |
| 18.59 | 18.59 | Sol | 21 | altı | iç basamak | Yeni dönüş yok |
| 18.86 | 18.86 | Sol | 48 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 18.89 | 18.91 | Sol | 18 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.30 | 19.30 | Sağ | 72 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.31 | 19.32 | Sol | 19 | altı | çapraz başlangıcı | 19.32 sn dönüş başladı (okuma 19), 48° / 237 ms, keskin köşe |
| 19.34 | 19.35 | Sol | 9 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 19.48 | 19.49 | Sol | 24 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 19.51 | 19.52 | Sol | 12 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.06 | 20.06 | Sağ | 35 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 20.09 | 20.09 | Sağ | 46 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 20.25 | 20.26 | Sağ | 32 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.29 | 20.29 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.52 | 20.56 | Sağ | 57 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 20.61 | 20.62 | Sağ | 9 | altı | sağ üst yuvarlak köşe | 20.62 sn dönüş başladı (okuma 9), 113° / 450 ms |
| 20.64 | 20.64 | Sağ | 43 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.05 | 21.05 | Sol | 35 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.07 | 21.07 | Sol | 50 | üstü veya eşit | kesikli bölüm | Yeni dönüş yok |
| 21.35 | 21.36 | Sol | 35 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 21.50 | 21.53 | Sağ | 38 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 21.77 | 21.82 | Sağ | 53 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 21.77 | 21.85 | Sol | 49 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 21.86 | 21.88 | Sağ | 40 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 21.88 | 21.89 | Sol | 57 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 21.91 | 21.94 | Sağ | 29 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 21.95 | 21.96 | Sol | 14 | altı | çapraz başlangıcı | 21.95 sn dönüş başladı (okuma 27), 33° / 137 ms, keskin köşe |
| 21.96 | 21.96 | Sağ | 62 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 22.01 | 22.01 | Sol | 71 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 22.02 | 22.09 | Sağ | 8 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 22.07 | 22.19 | Sol | 64 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.21 | 22.27 | Sol | 61 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.29 | 22.31 | Sol | 63 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.33 | 22.34 | Sol | 70 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.36 | 22.38 | Sol | 63 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.40 | 22.41 | Sol | 61 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.44 | 22.46 | Sol | 62 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.48 | 22.53 | Sol | 61 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.56 | 22.57 | Sol | 61 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.59 | 22.61 | Sol | 62 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.63 | 22.64 | Sol | 67 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.66 | 22.68 | Sol | 64 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.70 | 22.71 | Sol | 64 | üstü veya eşit | çapraz başlangıcı sonrası | Yeni dönüş yok |
| 22.74 | 22.84 | Sol | 56 | üstü veya eşit | çapraz başlangıcı ile çapraz sonu arası | Yeni dönüş yok |
| 22.86 | 22.88 | Sol | 58 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 22.90 | 22.91 | Sol | 65 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 22.93 | 22.96 | Sol | 54 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 22.98 | 22.99 | Sol | 56 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 23.02 | 23.04 | Sağ | 13 | altı | çapraz sonu | Yeni dönüş yok |
| 23.02 | 23.07 | Sol | 52 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 23.08 | 23.08 | Sağ | 11 | altı | çapraz sonu | Yeni dönüş yok |
| 23.09 | 23.13 | Sol | 47 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 23.10 | 23.10 | Sağ | 11 | altı | çapraz sonu | Yeni dönüş yok |
| 23.12 | 23.12 | Sağ | 8 | altı | çapraz sonu | Yeni dönüş yok |
| 23.15 | 23.16 | Sol | 48 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 23.17 | 23.20 | Sağ | 8 | altı | çapraz sonu | Yeni dönüş yok |
| 23.18 | 23.22 | Sol | 50 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 23.24 | 23.29 | Sol | 60 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 23.29 | 23.31 | Sağ | 14 | altı | çapraz sonu | Yeni dönüş yok |
| 23.31 | 23.39 | Sol | 9 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 23.34 | 23.36 | Sağ | 29 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.1, 12 R90S 2.3, 13 X 3.2, 14 R90S 3.6, 15 R90S 4.3, 16 R90S 5.0, 17 X 5.7, 18 L90S 5.9, 19 R90S 6.9, 20 R90C 7.8, 21 R90C 8.4, 22 L90C 9.0, 23 X 9.9, 24 R90C 10.2, 25 R90C 10.9, 26 R90C 11.6, 27 X 12.3, 28 R90S 12.8, 29 R45S 13.6, 30 L90S 14.3, 31 R90S 15.1, 32 L90S 15.8, 33 R45S 16.7, 34 R90S 16.9, 1 R90S 18.0, 2 L90S 18.6, 3 L60S 19.3, 4 R60S 20.1, 5 R90C 20.7, 6 GAP 21.2

Gorseller:
- docs/analiz/kuzeyking_v26_cw_kosu1/2026-11-28-kuzeyking-v26-cw-kosu1_kart.png
- docs/analiz/kuzeyking_v26_cw_kosu1/2026-11-28-kuzeyking-v26-cw-kosu1_donusler.png
- docs/analiz/kuzeyking_v26_cw_kosu1/2026-11-28-kuzeyking-v26-cw-kosu1_genel.png
- docs/analiz/kuzeyking_v26_cw_kosu1/2026-11-28-kuzeyking-v26-cw-kosu1_yon.png
- docs/analiz/kuzeyking_v26_cw_kosu1/2026-11-28-kuzeyking-v26-cw-kosu1_olay1.png
