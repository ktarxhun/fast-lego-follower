# Kosu analizi: 2026-11-28-kuzeyking-yarisma-cw-kosu1

Kaynak: YOGUN bellek kaydi (2387 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 25.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 88, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 5.9 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11960 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 40 (kose 29, duzlukte duzeltme 3, kavsakta 2, ters taraf kipirtisi 3, TERS 3), donuslerde toplam 13.2 sn. Ani teker komut degisimi 161 (6.3/sn).

## Kritik olaylar

### 1. TERS_DONUS  (2.77 - 2.96 sn)
Yer: rota 1557 mm: onceki eleman 12 R90S (65 mm geride), sonraki 13 X (323 mm ileride)
- robot SOL dondu (+32 derece, 184 ms); burada beklenen eleman 12 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 0/82/87/84
- olaydan once cizgi: -53 ms robotun SOLUNDA 53 mm, -42 ms robotun SOLUNDA 50 mm, -30 ms robotun SOLUNDA 47 mm, -18 ms robotun SOLUNDA 53 mm, -8 ms robotun SOLUNDA 49 mm
```
    -113 ms T        D/C/E/F  89  57  90  84  komut    0/1000  yon   -200 rota   -180 hata  -20  rota  1512 mm
    -101 ms T        D/C/E/F  89   5  93  86  komut    0/1000  yon   -203 rota   -180 hata  -22  rota  1512 mm
     -89 ms T        D/C/E/F  93  50  94  83  komut  735/1000  yon   -204 rota   -180 hata  -24  rota  1512 mm
     -77 ms T        D/C/E/F  86  80  95  89  komut  924/1000  yon   -205 rota   -181 hata  -25  rota  1514 mm
     -65 ms T        D/C/E/F  85  90  93  79  komut 1000/ 970  yon   -206 rota   -180 hata  -26  rota  1522 mm
     -53 ms T        D/C/E/F  34  87  92  87  komut  745/1000  yon   -206 rota   -180 hata  -26  rota  1527 mm
     -42 ms T        D/C/E/F  18  91  93  84  komut  692/1000  yon   -206 rota   -180 hata  -27  rota  1533 mm
     -30 ms T        D/C/E/F   2  86  93  81  komut  642/1000  yon   -206 rota   -179 hata  -27  rota  1539 mm
     -18 ms T        D/C/E/F   0  85  92  87  komut  614/1000  yon   -206 rota   -179 hata  -27  rota  1547 mm
      -8 ms T        D/C/E/F   0  83  92  84  komut  638/1000  yon   -206 rota   -179 hata  -26  rota  1552 mm
      +0 ms SOL_BAS  D/C/E/F   0  82  87  84  komut -850/1000  yon   -205 rota   -179 hata  -26  rota  1557 mm
     +10 ms SOL      D/C/E/F   0  82  88  84  komut -850/1000  yon   -205 rota   -179 hata  -26  rota  1563 mm
     +20 ms SOL      D/C/E/F   9  81  84  82  komut -850/1000  yon   -204 rota   -179 hata  -25  rota  1570 mm
     +30 ms SOL      D/C/E/F  26  80  84  83  komut -850/1000  yon   -203 rota   -179 hata  -24  rota  1575 mm
     +40 ms SOL      D/C/E/F  27  79  88  82  komut -850/1000  yon   -202 rota   -179 hata  -23  rota  1578 mm
     +50 ms SOL      D/C/E/F  28  81  87  86  komut    0/1000  yon   -201 rota   -179 hata  -22  rota  1581 mm
     +60 ms SOL      D/C/E/F  17  80  87  84  komut    0/1000  yon   -200 rota   -179 hata  -21  rota  1583 mm
     +70 ms SOL      D/C/E/F   8  84  88  85  komut    0/1000  yon   -198 rota   -179 hata  -19  rota  1587 mm
     +80 ms SOL      D/C/E/F   0  83  87  86  komut    0/1000  yon   -196 rota   -178 hata  -18  rota  1590 mm
     +91 ms SOL      D/C/E/F   0  83  82  85  komut    0/1000  yon   -194 rota   -179 hata  -15  rota  1595 mm
    +101 ms SOL      D/C/E/F   0  85  85  83  komut    0/1000  yon   -192 rota   -179 hata  -13  rota  1599 mm
    +111 ms SOL      D/C/E/F  12  82  83  83  komut    0/1000  yon   -190 rota   -179 hata  -12  rota  1603 mm
    +122 ms SOL      D/C/E/F  38  82  82  85  komut    0/1000  yon   -188 rota   -179 hata   -9  rota  1608 mm
    +132 ms SOL      D/C/E/F  79  85  83  86  komut    0/1000  yon   -185 rota   -178 hata   -8  rota  1611 mm
    +144 ms SOL      D/C/E/F  90  85  81  82  komut    0/1000  yon   -183 rota   -179 hata   -4  rota  1617 mm
    +154 ms SOL      D/C/E/F  95  82  82  86  komut    0/1000  yon   -180 rota   -178 hata   -2  rota  1620 mm
    +166 ms SOL      D/C/E/F  93  59  82  83  komut    0/1000  yon   -178 rota   -178 hata   +1  rota  1625 mm
    +174 ms SOL      D/C/E/F 100  28  82  84  komut    0/1000  yon   -176 rota   -178 hata   +2  rota  1627 mm
    +184 ms SOL_BIT  D/C/E/F  92   0  84  85  komut 1000/   0  yon   -173 rota   -179 hata   +5  rota  1633 mm
    +197 ms T        D/C/E/F  95   0  83  81  komut 1000/   0  yon   -170 rota   -179 hata   +8  rota  1637 mm
    +207 ms T        D/C/E/F 100  24  85  83  komut 1000/   0  yon   -168 rota   -178 hata  +10  rota  1639 mm
    +220 ms T        D/C/E/F  93  65  85  80  komut 1000/   0  yon   -166 rota   -179 hata  +12  rota  1646 mm
    +232 ms T        D/C/E/F  90  87  78  88  komut 1000/ 886  yon   -165 rota   -178 hata  +13  rota  1650 mm
```

### 2. TERS_DONUS  (15.83 - 16.04 sn)
Yer: rota 8080 mm: onceki eleman 30 L90S (112 mm geride), sonraki 31 R90S (204 mm ileride)
- robot SAG dondu (-31 derece, 209 ms); burada beklenen eleman 30 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 85/77/86/29
- olaydan once cizgi: -108 ms robotun SAGINDA 15 mm, -97 ms robotun SAGINDA 14 mm, -85 ms robotun SAGINDA 10 mm, -20 ms robotun SAGINDA 31 mm, -8 ms robotun SAGINDA 41 mm
- olaydan onceki 8 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -118 ms T        D/C/E/F  91  86  11  86  komut 1000/   0  yon   -823 rota   -853 hata  +30  rota  8013 mm
    -108 ms T        D/C/E/F  90  86   0  91  komut 1000/ 448  yon   -822 rota   -854 hata  +32  rota  8017 mm
     -97 ms T        D/C/E/F  89  83  15  87  komut 1000/ 641  yon   -821 rota   -854 hata  +33  rota  8021 mm
     -85 ms T        D/C/E/F  88  83  68  92  komut 1000/ 977  yon   -820 rota   -854 hata  +34  rota  8028 mm
     -74 ms T        D/C/E/F  92  82  86  85  komut  913/1000  yon   -820 rota   -854 hata  +34  rota  8033 mm
     -63 ms T        D/C/E/F  84  83  91  94  komut  932/1000  yon   -821 rota   -855 hata  +34  rota  8038 mm
     -52 ms T        D/C/E/F  89  80  88  86  komut  862/1000  yon   -821 rota   -855 hata  +34  rota  8045 mm
     -30 ms T        D/C/E/F  88  80  90  87  komut  872/1000  yon   -821 rota   -855 hata  +34  rota  8047 mm
     -20 ms T        D/C/E/F  87  82  88  73  komut 1000/ 958  yon   -822 rota   -855 hata  +33  rota  8066 mm
      -8 ms T        D/C/E/F  93  79  86  49  komut 1000/ 839  yon   -822 rota   -855 hata  +33  rota  8074 mm
      +0 ms SAG_BAS  D/C/E/F  85  77  86  29  komut 1000/-850  yon   -822 rota   -855 hata  +33  rota  8080 mm
     +10 ms SAG      D/C/E/F  90  81  86  10  komut 1000/-850  yon   -822 rota   -855 hata  +33  rota  8086 mm
     +20 ms SAG      D/C/E/F  92  84  87   0  komut 1000/-850  yon   -822 rota   -855 hata  +33  rota  8093 mm
     +30 ms SAG      D/C/E/F  88  80  85   0  komut 1000/-850  yon   -822 rota   -855 hata  +33  rota  8098 mm
     +40 ms SAG      D/C/E/F  93  81  86   0  komut 1000/-850  yon   -823 rota   -855 hata  +32  rota  8104 mm
     +50 ms SAG      D/C/E/F  92  82  85   0  komut 1000/   0  yon   -823 rota   -855 hata  +31  rota  8107 mm
     +60 ms SAG      D/C/E/F  94  82  88   4  komut 1000/   0  yon   -824 rota   -855 hata  +30  rota  8111 mm
     +72 ms SAG      D/C/E/F  95  85  89   2  komut 1000/   0  yon   -826 rota   -855 hata  +29  rota  8115 mm
     +82 ms SAG      D/C/E/F  92  85  89   0  komut 1000/   0  yon   -827 rota   -855 hata  +28  rota  8121 mm
     +93 ms SAG      D/C/E/F  92  87  88   0  komut 1000/   0  yon   -829 rota   -855 hata  +26  rota  8124 mm
    +104 ms SAG      D/C/E/F  94  88  90   0  komut 1000/   0  yon   -831 rota   -855 hata  +24  rota  8128 mm
    +114 ms SAG      D/C/E/F  90  85  91  10  komut 1000/   0  yon   -833 rota   -855 hata  +22  rota  8132 mm
    +124 ms SAG      D/C/E/F  92  88  89  36  komut 1000/   0  yon   -835 rota   -855 hata  +20  rota  8136 mm
    +135 ms SAG      D/C/E/F  97  90  92  60  komut 1000/   0  yon   -837 rota   -855 hata  +18  rota  8140 mm
    +146 ms SAG      D/C/E/F  93  89  89  80  komut 1000/   0  yon   -839 rota   -855 hata  +16  rota  8145 mm
    +157 ms SAG      D/C/E/F  92  89  95  90  komut 1000/   0  yon   -841 rota   -855 hata  +13  rota  8151 mm
    +168 ms SAG      D/C/E/F  94  91  93  91  komut 1000/   0  yon   -844 rota   -855 hata  +12  rota  8154 mm
    +179 ms SAG      D/C/E/F  88  90  92  92  komut 1000/   0  yon   -846 rota   -854 hata   +8  rota  8161 mm
    +191 ms SAG      D/C/E/F  91  94  78  96  komut 1000/   0  yon   -849 rota   -855 hata   +6  rota  8164 mm
    +196 ms SAG      D/C/E/F  91  94  41  90  komut 1000/   0  yon   -850 rota   -855 hata   +6  rota  8165 mm
    +209 ms SAG_BIT  D/C/E/F  84  90  11  90  komut    0/1000  yon   -853 rota   -855 hata   +2  rota  8176 mm
    +219 ms T        D/C/E/F  91  89   0  96  komut    0/1000  yon   -855 rota   -855 hata   -0  rota  8184 mm
    +229 ms T        D/C/E/F  86  88  10  96  komut    0/1000  yon   -858 rota   -856 hata   -2  rota  8193 mm
    +241 ms T        D/C/E/F  88  87  86  91  komut    0/1000  yon   -860 rota   -855 hata   -5  rota  8209 mm
    +251 ms T        D/C/E/F  88  71  93  85  komut  738/1000  yon   -861 rota   -856 hata   -6  rota  8211 mm
```

### 3. TERS_DONUS  (17.61 - 17.80 sn)
Yer: rota 8813 mm: onceki eleman 32 L90S (65 mm geride), sonraki 33 R45S (259 mm ileride)
- robot SAG dondu (-30 derece, 192 ms); burada beklenen eleman 32 L90S (+90 derece)
- donusu tetikleyen okuma D/C/E/F = 90/88/89/15
- olaydan once cizgi: -102 ms robotun SAGINDA 20 mm, -91 ms robotun SAGINDA 16 mm, -79 ms robotun SAGINDA 18 mm, -36 ms robotun SAGINDA 56 mm, -7 ms robotun SAGINDA 55 mm
- olaydan onceki 4 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -123 ms T        D/C/E/F  90  28  89  85  komut 1000/   0  yon   -824 rota   -853 hata  +30  rota  8768 mm
    -113 ms T        D/C/E/F  91  83  84  84  komut 1000/   0  yon   -821 rota   -853 hata  +33  rota  8768 mm
    -102 ms T        D/C/E/F  91  89  32  81  komut 1000/   0  yon   -819 rota   -853 hata  +35  rota  8768 mm
     -91 ms T        D/C/E/F  91  90   0  87  komut 1000/ 405  yon   -817 rota   -853 hata  +37  rota  8768 mm
     -79 ms T        D/C/E/F  92  91  11  85  komut 1000/ 532  yon   -815 rota   -853 hata  +38  rota  8769 mm
     -68 ms T        D/C/E/F  92  93  80  83  komut  990/1000  yon   -814 rota   -853 hata  +39  rota  8774 mm
     -58 ms T        D/C/E/F  89  90  91  88  komut 1000/ 984  yon   -814 rota   -854 hata  +39  rota  8779 mm
     -47 ms T        D/C/E/F  89  88  93  75  komut 1000/ 964  yon   -814 rota   -854 hata  +40  rota  8783 mm
     -36 ms T        D/C/E/F  90  88  96  48  komut 1000/ 874  yon   -814 rota   -854 hata  +40  rota  8792 mm
      -7 ms T        D/C/E/F  92  87  95  32  komut 1000/ 849  yon   -814 rota   -854 hata  +40  rota  8797 mm
      +0 ms SAG_BAS  D/C/E/F  90  88  89  15  komut 1000/-850  yon   -816 rota   -855 hata  +39  rota  8813 mm
     +10 ms SAG      D/C/E/F  88  81  87   7  komut 1000/-850  yon   -816 rota   -855 hata  +39  rota  8819 mm
     +21 ms SAG      D/C/E/F  94  83  90   0  komut 1000/-850  yon   -816 rota   -855 hata  +38  rota  8824 mm
     +31 ms SAG      D/C/E/F  86  79  90   0  komut 1000/-850  yon   -817 rota   -855 hata  +38  rota  8830 mm
     +41 ms SAG      D/C/E/F  96  83  87   0  komut 1000/-850  yon   -818 rota   -854 hata  +37  rota  8835 mm
     +53 ms SAG      D/C/E/F  93  82  87   2  komut 1000/   0  yon   -819 rota   -855 hata  +36  rota  8840 mm
     +63 ms SAG      D/C/E/F  94  82  87   6  komut 1000/   0  yon   -820 rota   -855 hata  +35  rota  8842 mm
     +73 ms SAG      D/C/E/F  91  81  86   2  komut 1000/   0  yon   -821 rota   -855 hata  +34  rota  8846 mm
     +83 ms SAG      D/C/E/F  97  81  87   0  komut 1000/   0  yon   -822 rota   -854 hata  +32  rota  8850 mm
     +93 ms SAG      D/C/E/F  92  79  89   0  komut 1000/   0  yon   -824 rota   -854 hata  +30  rota  8854 mm
    +103 ms SAG      D/C/E/F  91  78  89   0  komut 1000/   0  yon   -826 rota   -855 hata  +29  rota  8857 mm
    +115 ms SAG      D/C/E/F  95  78  86   0  komut 1000/   0  yon   -827 rota   -855 hata  +27  rota  8861 mm
    +125 ms SAG      D/C/E/F  87  81  87   3  komut 1000/   0  yon   -829 rota   -855 hata  +25  rota  8865 mm
    +135 ms SAG      D/C/E/F  91  78  88  22  komut 1000/   0  yon   -832 rota   -854 hata  +23  rota  8870 mm
    +145 ms SAG      D/C/E/F  92  83  86  54  komut 1000/   0  yon   -834 rota   -855 hata  +21  rota  8873 mm
    +156 ms SAG      D/C/E/F  87  80  88  84  komut 1000/   0  yon   -837 rota   -855 hata  +18  rota  8879 mm
    +167 ms SAG      D/C/E/F  95  82  85  83  komut 1000/   0  yon   -839 rota   -855 hata  +15  rota  8883 mm
    +177 ms SAG      D/C/E/F  88  82  86  97  komut 1000/   0  yon   -842 rota   -853 hata  +12  rota  8888 mm
    +182 ms SAG      D/C/E/F  92  82  54  97  komut 1000/   0  yon   -843 rota   -855 hata  +12  rota  8888 mm
    +192 ms SAG_BIT  D/C/E/F  89  84  10  86  komut    0/1000  yon   -846 rota   -854 hata   +9  rota  8894 mm
    +204 ms T        D/C/E/F  85  82   0  88  komut    0/1000  yon   -849 rota   -855 hata   +5  rota  8899 mm
    +215 ms T        D/C/E/F  90  83   7  85  komut    0/1000  yon   -852 rota   -855 hata   +3  rota  8903 mm
    +225 ms T        D/C/E/F  85  83  43  90  komut    0/1000  yon   -854 rota   -855 hata   +1  rota  8906 mm
    +235 ms T        D/C/E/F  87  83  82  82  komut  851/1000  yon   -855 rota   -855 hata   -1  rota  8911 mm
```

### 4. ROTADAN_KOPMA  (24.61 - 25.74 sn)
Yer: rota 12016 mm: onceki eleman 6 GAP (52 mm geride), sonraki 7 R90C (84 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +90 derece farkli
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -106 ms SOL      D/C/E/F  99  96 100  88  komut    0/1000  yon  -1068 rota  -1072 hata   +4  rota 11997 mm
     -95 ms SOL      D/C/E/F  96  92  99  89  komut    0/1000  yon  -1065 rota  -1071 hata   +6  rota 12000 mm
     -83 ms SOL      D/C/E/F  92  92  99  89  komut    0/1000  yon  -1062 rota  -1071 hata   +9  rota 12000 mm
     -72 ms SOL      D/C/E/F 100  92 100  88  komut    0/1000  yon  -1060 rota  -1071 hata  +11  rota 12000 mm
     -62 ms SOL      D/C/E/F  89  89  99  91  komut    0/1000  yon  -1057 rota  -1071 hata  +14  rota 12000 mm
     -52 ms SOL      D/C/E/F 100  92  98  87  komut    0/1000  yon  -1055 rota  -1071 hata  +17  rota 12003 mm
     -42 ms SOL      D/C/E/F  94  86  98  90  komut    0/1000  yon  -1052 rota  -1074 hata  +21  rota 12009 mm
     -32 ms SOL      D/C/E/F  90  86  97  88  komut    0/1000  yon  -1050 rota  -1074 hata  +25  rota 12012 mm
     -21 ms SOL      D/C/E/F  95  88  99  87  komut    0/1000  yon  -1047 rota  -1075 hata  +28  rota 12015 mm
     -10 ms SOL      D/C/E/F  93  85  96  87  komut    0/1000  yon  -1044 rota  -1073 hata  +29  rota 12016 mm
      +0 ms SOL      D/C/E/F  98  83  95  89  komut    0/1000  yon  -1042  (ROTADAN KOPUK)
     +10 ms SOL      D/C/E/F  89  84  93  86  komut    0/1000  yon  -1039  (ROTADAN KOPUK)
     +22 ms SOL      D/C/E/F  96  81  92  86  komut    0/1000  yon  -1036  (ROTADAN KOPUK)
     +32 ms SOL      D/C/E/F  95  83  91  85  komut    0/1000  yon  -1034  (ROTADAN KOPUK)
     +42 ms SOL      D/C/E/F  91  82  90  88  komut    0/1000  yon  -1031  (ROTADAN KOPUK)
     +52 ms SOL      D/C/E/F  96  83  89  86  komut    0/1000  yon  -1028  (ROTADAN KOPUK)
     +63 ms SOL      D/C/E/F  93  81  87  86  komut    0/1000  yon  -1025  (ROTADAN KOPUK)
     +73 ms SOL      D/C/E/F  94  82  87  86  komut    0/1000  yon  -1022  (ROTADAN KOPUK)
     +85 ms SOL      D/C/E/F  93  83  88  88  komut    0/1000  yon  -1019  (ROTADAN KOPUK)
     +96 ms SOL      D/C/E/F  95  84  87  88  komut    0/1000  yon  -1015  (ROTADAN KOPUK)
    +107 ms SOL      D/C/E/F  94  83  87  84  komut    0/1000  yon  -1012  (ROTADAN KOPUK)
    +118 ms SOL      D/C/E/F  94  82  87  88  komut    0/1000  yon  -1009  (ROTADAN KOPUK)
    +128 ms SOL      D/C/E/F  93  81  86  86  komut    0/1000  yon  -1006  (ROTADAN KOPUK)
    +138 ms SOL      D/C/E/F  95  84  87  86  komut    0/1000  yon  -1003  (ROTADAN KOPUK)
    +148 ms SOL      D/C/E/F  93  84  87  87  komut    0/1000  yon   -999  (ROTADAN KOPUK)
    +159 ms SOL      D/C/E/F  96  85  86  87  komut    0/1000  yon   -996  (ROTADAN KOPUK)
    +170 ms SOL      D/C/E/F  95  87  85  87  komut    0/1000  yon   -993  (ROTADAN KOPUK)
    +182 ms SOL      D/C/E/F  95  87  83  85  komut    0/1000  yon   -989  (ROTADAN KOPUK)
    +192 ms SOL      D/C/E/F  96  87  84  87  komut    0/1000  yon   -986  (ROTADAN KOPUK)
    +202 ms SOL      D/C/E/F  96  88  85  90  komut    0/1000  yon   -983  (ROTADAN KOPUK)
    +213 ms SOL      D/C/E/F  97  89  88 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +224 ms SOL      D/C/E/F 100  94  93 100  komut    0/1000  yon   -978  (ROTADAN KOPUK)
    +234 ms SOL      D/C/E/F 100  99  99 100  komut    0/1000  yon   -979  (ROTADAN KOPUK)
    +244 ms SOL      D/C/E/F 100  99 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +255 ms SOL      D/C/E/F  88  97  95 100  komut    0/1000  yon   -983  (ROTADAN KOPUK)
    +265 ms SOL      D/C/E/F  88  90  89  91  komut    0/1000  yon   -984  (ROTADAN KOPUK)
    +275 ms SOL      D/C/E/F  88  90  92  96  komut    0/1000  yon   -984  (ROTADAN KOPUK)
    +286 ms SOL      D/C/E/F  85  85  90  87  komut    0/1000  yon   -984  (ROTADAN KOPUK)
    +297 ms SOL      D/C/E/F  94  94  97  95  komut    0/1000  yon   -984  (ROTADAN KOPUK)
    +307 ms SOL      D/C/E/F  93  90  96  96  komut    0/1000  yon   -984  (ROTADAN KOPUK)
    +317 ms SOL      D/C/E/F  87  86  93  86  komut    0/1000  yon   -984  (ROTADAN KOPUK)
    +328 ms SOL      D/C/E/F  84  84  92  91  komut    0/1000  yon   -983  (ROTADAN KOPUK)
    +339 ms SOL      D/C/E/F  86  93  98 100  komut    0/1000  yon   -982  (ROTADAN KOPUK)
    +349 ms SOL      D/C/E/F 100  95  98 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +359 ms SOL      D/C/E/F  93  95 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +371 ms SOL      D/C/E/F  93  95 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +382 ms SOL      D/C/E/F  93  94 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +393 ms SOL      D/C/E/F  95  95 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +404 ms SOL      D/C/E/F  88  93 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +414 ms SOL      D/C/E/F  99  93 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +425 ms SOL      D/C/E/F  94  93 100 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +435 ms SOL      D/C/E/F  94  91  99 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +445 ms SOL      D/C/E/F  96  88  97 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +455 ms SOL      D/C/E/F  95  89  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +465 ms SOL      D/C/E/F  98  89  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +476 ms SOL      D/C/E/F  95  86  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +487 ms SOL      D/C/E/F  95  85  92 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +498 ms SOL      D/C/E/F  97  86  94 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +509 ms SOL      D/C/E/F  96  86  91 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +520 ms SOL      D/C/E/F  96  84  90 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +530 ms SOL      D/C/E/F  97  84  89 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +540 ms SOL      D/C/E/F  99  84  90 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +551 ms SOL      D/C/E/F  93  85  90 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +562 ms SOL      D/C/E/F  97  83  88 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +572 ms SOL      D/C/E/F  96  82  89 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +583 ms SOL      D/C/E/F  94  82  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +593 ms SOL      D/C/E/F  95  80  90 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +603 ms SOL      D/C/E/F  94  79  86 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +614 ms SOL      D/C/E/F  96  82  95 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +625 ms SOL      D/C/E/F  96  81  87 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +638 ms SOL      D/C/E/F  95  83  94 100  komut    0/1000  yon   -981  (ROTADAN KOPUK)
    +648 ms SOL      D/C/E/F  93  86  89 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +659 ms SOL      D/C/E/F  95  86  88 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +670 ms SOL      D/C/E/F  92  88  91 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +680 ms SOL      D/C/E/F  94  88  93 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +691 ms SOL      D/C/E/F  93  89  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +702 ms SOL      D/C/E/F  94  91  99 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +726 ms SOL      D/C/E/F  94  90  99 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +737 ms SOL      D/C/E/F  94  95  98 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +747 ms SOL      D/C/E/F  93  93  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +759 ms SOL      D/C/E/F  95  96 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +770 ms SOL      D/C/E/F  95  95 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +781 ms SOL      D/C/E/F  96  97 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +792 ms SOL      D/C/E/F  95  96 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +803 ms SOL      D/C/E/F  99  96 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +814 ms SOL      D/C/E/F  96  96 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +825 ms SOL      D/C/E/F 100  97 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +836 ms SOL      D/C/E/F  99  97 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +846 ms SOL      D/C/E/F  97  97 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +857 ms SOL      D/C/E/F  98  95 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +868 ms SOL      D/C/E/F  98  93 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +879 ms SOL      D/C/E/F  96  92 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +890 ms SOL      D/C/E/F 100  91 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +901 ms SOL      D/C/E/F  96  89 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +911 ms SOL      D/C/E/F  97  88 100 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +923 ms SOL      D/C/E/F  96  86  97 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +933 ms SOL      D/C/E/F  96  85  96 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +943 ms SOL      D/C/E/F  96  84  94 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +954 ms SOL      D/C/E/F  96  83  98 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +965 ms SOL      D/C/E/F  97  80  99 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +975 ms SOL      D/C/E/F  93  80  93 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +987 ms SOL      D/C/E/F  95  80  87 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
    +998 ms SOL      D/C/E/F  95  81  94 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1008 ms SOL      D/C/E/F  94  81  91 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1019 ms SOL      D/C/E/F  94  78  93 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1029 ms SOL      D/C/E/F  96  82  95 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1039 ms SOL      D/C/E/F  93  82  91 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1051 ms SOL      D/C/E/F  94  80  92 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1061 ms SOL      D/C/E/F  94  82  93 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1071 ms SOL      D/C/E/F  95  84  93 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1082 ms SOL      D/C/E/F  94  85  93 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1093 ms SOL      D/C/E/F  99  87  92 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1103 ms SOL      D/C/E/F  96  88  88 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1114 ms SOL      D/C/E/F  97  89  88 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1125 ms SOL      D/C/E/F  99  90  88 100  komut    0/1000  yon   -980  (ROTADAN KOPUK)
   +1134 ms SOL_BIT  D/C/E/F  31  60  88  87  komut    0/   0  yon   -980  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X, 3.3 sn: K algisi yok, donus -, yon degisimi +0 -> duz gecti
- eleman 17 X, 5.9 sn: K algisi yok, donus -, yon degisimi -6 -> duz gecti
- eleman 23 X, 10.4 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 27 X, 12.8 sn: K algisi yok, donus [('SAG', 0)], yon degisimi -2 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  803 |  4.3 /  0.9 |  2.6 | 2 | 100% | 0
12 R90S  -> 13 X     |  388 |  527 | 40.7 / 13.0 |  7.8 | 4 |  54% | 2
13 X     -> 14 R90S  |  288 |  821 |  2.0 /  0.8 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  707 | 11.5 /  3.8 |  6.1 | 1 |  91% | 0
18 L90S  -> 19 R90S  |  340 |  552 | 16.2 /  4.2 |  6.3 | 1 |  74% | 1
19 R90S  -> 20 R90C  |  540 |  772 |  8.7 /  3.0 |  2.8 | 2 | 100% | 0
22 L90C  -> 23 X     |  452 |  719 |  7.7 /  2.7 |  3.5 | 2 |  92% | 1
23 X     -> 24 R90C  |  280 |  798 |  1.9 /  0.6 |  0.0 | 0 |  94% | 1
27 X     -> 28 R90S  |  344 |  824 |  0.5 /  0.1 |  0.0 | 0 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  581 | 20.1 /  5.3 |  5.0 | 0 |  59% | 1
30 L90S  -> 31 R90S  |  316 |  473 | 42.0 / 14.7 |  6.1 | 1 |  36% | 1
31 R90S  -> 32 L90S  |  316 |  705 |  7.5 /  2.2 | 10.6 | 3 | 100% | 0
32 L90S  -> 33 R45S  |  324 |  475 | 41.3 / 15.0 |  5.1 | 2 |  50% | 1
34 R90S  ->  1 R90S  |  616 |  635 | 35.0 / 11.4 |  2.0 | 1 |  75% | 1
 1 R90S  ->  2 L90S  |  316 |  468 | 21.2 /  5.8 | 15.2 | 3 |  50% | 1
 3 L60S  ->  4 R60S  |  396 |  750 |  7.4 /  1.5 |  3.7 | 0 |  97% | 1

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  0.99 | SAG |  -77 |  339 | 11 R90C (+0) | kose | 96/84/83/13
  2.17 | SAG | -103 |  472 | 12 R90S (-40) | kose | 89/80/24/1
  2.77 | SOL |  +32 |  184 | 12 R90S (+137) | TERS | 0/82/87/84
  3.18 | SAG |   -0 |   10 | 13 X (-123) | kavsakta | 87/79/89/19
  3.65 | SAG | -106 |  477 | 14 R90S (-50) | kose | 89/87/79/10
  4.25 | SOL |  +30 |  177 | 14 R90S (+157) | ters_kipirti | 0/81/88/90
  4.46 | SAG |  -78 |  397 | 15 R90S (-64) | kose | 94/58/88/14
  5.16 | SAG |  -95 |  413 | 16 R90S (-92) | kose | 91/74/0/6
  6.27 | SOL |  +96 |  449 | 18 L90S (-15) | kose | 5/73/84/85
  6.95 | SAG |  -26 |  204 | 19 R90S (-84) | kose | 94/85/93/23
  7.23 | SAG |  -50 |  270 | 19 R90S (+24) | kose | 89/63/2/14
  8.19 | SAG |  -83 |  381 | 20 R90C (-20) | kose | 94/91/76/4
  8.85 | SAG |  -76 |  324 | 21 R90C (-10) | kose | 91/79/67/18
  9.49 | SOL |  +73 |  335 | 22 L90C (+2) | kose | 3/71/88/87
 10.14 | SOL |   +0 |    9 | 22 L90C (+367) | kose | 24/56/91/64
 10.67 | SAG |  -74 |  338 | 24 R90C (-73) | kose | 88/81/90/2
 11.40 | SAG |  -84 |  379 | 25 R90C (-17) | kose | 85/90/53/30
 12.12 | SAG |  -92 |  418 | 26 R90C (-20) | kose | 92/83/53/16
 12.91 | SAG |   -0 |    6 | 27 X (-36) | kavsakta | 34/68/53/7
 13.34 | SAG | -100 |  432 | 28 R90S (-47) | kose | 89/86/35/0
 13.94 | SOL |  +29 |  201 | 28 R90S (+96) | ters_kipirti | 31/81/92/88
 14.20 | SAG |  -25 |  145 | 29 R45S (-41) | kose | 94/88/1/30
 14.55 | SAG |  -42 |  257 | 29 R45S (+28) | kose | 95/87/93/20
 15.09 | SOL | +129 |  585 | 30 L90S (-125) | kose | 17/88/94/86
 15.83 | SAG |  -31 |  209 | 30 L90S (+184) | TERS | 85/77/86/29
 16.17 | SAG |  -71 |  348 | 31 R90S (-32) | kose | 85/9/15/27
 16.94 | SOL | +111 |  539 | 32 L90S (-49) | kose | 0/42/71/80
 17.61 | SAG |  -30 |  192 | 32 L90S (+137) | TERS | 90/88/89/15
 18.05 | SAG | -142 |  589 | 33 R45S (-45) | kose | 87/80/82/16
 18.89 | SOL |  +25 |  175 | 34 R90S (+226) | ters_kipirti | 22/95/100/90
 19.56 | SAG | -107 |  490 | 1 R90S (-50) | kose | 88/79/43/0
 20.20 | SOL |  +31 |  198 | 2 L90S (-107) | kose | 25/91/94/88
 20.42 | SOL |  +32 |  173 | 2 L90S (+17) | kose | 24/0/88/82
 20.73 | SOL |  +33 |  196 | 2 L90S (+44) | kose | 17/90/97/82
 21.26 | SOL |  +53 |  273 | 3 L60S (-2) | kose | 2/75/95/88
 22.00 | SAG |  -60 |  302 | 4 R60S (-67) | kose | 90/85/61/11
 22.59 | SAG |  -92 |  421 | 5 R90C (-20) | kose | 90/91/16/3
 23.14 | SOL |  +58 |  289 | 6 GAP (-4) | duzeltme | 1/89/95/83
 23.70 | SAG |  -52 |  241 | 6 GAP (+203) | duzeltme | 94/84/88/18
 24.34 | SOL | +109 | 1402 | 6 GAP (+346) | duzeltme | 31/60/88/87

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 40 tetik, 10 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 0.99 | Sağ | 13 | 83 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.17 | Sağ | 1 | 24 | Keskin | sağ kare girişi |
| 3 | 2.77 | Sol | 0 | 82 | Yay | sağ kare girişi |
| 4 | 3.18 | Sağ | 19 | 89 | Yay | sağ kare kavşağı (1. geçiş) |
| 5 | 3.65 | Sağ | 10 | 79 | Yay | sağ kare 1. köşe |
| 6 | 4.25 | Sol | 0 | 81 | Yay | sağ kare 1. köşe |
| 7 | 4.46 | Sağ | 14 | 88 | Yay | sağ kare 2. köşe |
| 8 | 5.16 | Sağ | 6 | 0 | Keskin | sağ kare 3. köşe |
| 9 | 6.27 | Sol | 5 | 73 | Yay | kare çıkışı |
| 10 | 6.95 | Sağ | 23 | 93 | Yay | alt basamak |
| 11 | 7.23 | Sağ | 14 | 2 | Keskin | alt basamak |
| 12 | 8.19 | Sağ | 4 | 76 | Yay | sol alt yuvarlak köşe |
| 13 | 8.85 | Sağ | 18 | 67 | Yay | sol alt yuvarlak köşe 2 |
| 14 | 9.49 | Sol | 3 | 71 | Yay | yuvarlak kare girişi |
| 15 | 10.14 | Sol | 24 | 56 | Yay | yuvarlak kare girişi |
| 16 | 10.67 | Sağ | 2 | 90 | Yay | yuvarlak kare 1. köşe |
| 17 | 11.40 | Sağ | 30 | 53 | Yay | yuvarlak kare 2. köşe |
| 18 | 12.12 | Sağ | 16 | 53 | Yay | yuvarlak kare 3. köşe |
| 19 | 12.91 | Sağ | 7 | 53 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 20 | 13.34 | Sağ | 0 | 35 | Keskin | sol kenar köşesi |
| 21 | 13.94 | Sol | 31 | 81 | Yay | sol kenar köşesi |
| 22 | 14.20 | Sağ | 30 | 1 | Keskin | zikzak girişi |
| 23 | 14.55 | Sağ | 20 | 93 | Yay | zikzak girişi |
| 24 | 15.09 | Sol | 17 | 88 | Yay | zikzak 1. köşe |
| 25 | 15.83 | Sağ | 29 | 86 | Yay | zikzak 1. köşe |
| 26 | 16.17 | Sağ | 27 | 15 | Keskin | zikzak 2. köşe |
| 27 | 16.94 | Sol | 0 | 42 | Keskin | zikzak 3. köşe |
| 28 | 17.61 | Sağ | 15 | 89 | Yay | zikzak 3. köşe |
| 29 | 18.05 | Sağ | 16 | 82 | Yay | zikzak çıkışı |
| 30 | 18.89 | Sol | 22 | 95 | Yay | sol üst köşe (bitişten önce) |
| 31 | 19.56 | Sağ | 0 | 43 | Keskin | üst kenar sonu köşesi |
| 32 | 20.20 | Sol | 25 | 91 | Yay | iç basamak |
| 33 | 20.42 | Sol | 24 | 0 | Keskin | iç basamak |
| 34 | 20.73 | Sol | 17 | 90 | Yay | iç basamak |
| 35 | 21.26 | Sol | 2 | 75 | Yay | çapraz başlangıcı |
| 36 | 22.00 | Sağ | 11 | 61 | Yay | çapraz sonu |
| 37 | 22.59 | Sağ | 3 | 16 | Keskin | sağ üst yuvarlak köşe |
| 38 | 23.14 | Sol | 1 | 89 | Yay | kesikli bölüm |
| 39 | 23.70 | Sağ | 18 | 88 | Yay | kesikli bölüm |
| 40 | 24.34 | Sol | 31 | 60 | Yay | kesikli bölüm |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.06 | 0.12 | Sağ | 59 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.07 | 0.12 | Sol | 63 | üstü veya eşit | S viraj sonu ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 0.93 | 0.95 | Sağ | 57 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.98 | 0.99 | Sağ | 13 | altı | sağ alt yuvarlak köşe | 0.99 sn dönüş başladı (okuma 13), 77° / 339 ms |
| 1.01 | 1.02 | Sağ | 9 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.24 | 1.25 | Sağ | 32 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.28 | 1.29 | Sağ | 18 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.15 | 2.15 | Sağ | 53 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.17 | 2.19 | Sağ | 11 | altı | sağ kare girişi | Yeni dönüş yok |
| 2.56 | 2.56 | Sağ | 43 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.59 | 2.59 | Sağ | 61 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.72 | 2.73 | Sol | 18 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.79 | 2.84 | Sol | 8 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 2.88 | 2.90 | Sol | 12 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 3.12 | 3.14 | Sağ | 52 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.17 | 3.18 | Sağ | 19 | altı | sağ kare kavşağı (1. geçiş) | 3.18 sn dönüş başladı (okuma 19), 0° / 10 ms |
| 3.19 | 3.19 | Sol | 9 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.21 | 3.21 | Sağ | 33 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.22 | 3.22 | Sol | 50 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.64 | 3.65 | Sağ | 10 | altı | sağ kare 1. köşe | 3.65 sn dönüş başladı (okuma 10), 106° / 477 ms, keskin köşe |
| 3.67 | 3.67 | Sağ | 55 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 4.05 | 4.05 | Sağ | 21 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.07 | 4.07 | Sağ | 38 | üstü veya eşit | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 4.21 | 4.25 | Sol | 9 | altı | sağ kare 1. köşe sonrası | Yeni dönüş yok |
| 4.35 | 4.37 | Sol | 8 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.45 | 4.46 | Sağ | 14 | altı | sağ kare 2. köşe | 4.46 sn dönüş başladı (okuma 14), 78° / 397 ms, keskin köşe |
| 4.49 | 4.51 | Sağ | 17 | altı | sağ kare 2. köşe | Yeni dönüş yok |
| 4.77 | 4.78 | Sağ | 40 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.81 | 4.82 | Sağ | 16 | altı | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.15 | 5.15 | Sağ | 50 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.18 | 5.18 | Sağ | 47 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.49 | 5.49 | Sağ | 46 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.52 | 5.52 | Sağ | 39 | üstü veya eşit | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.79 | 5.81 | Sol | 58 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.87 | 5.87 | Sağ | 36 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.87 | 5.87 | Sol | 48 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.89 | 5.89 | Sağ | 21 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 5.90 | 5.90 | Sol | 62 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 6.27 | 6.27 | Sol | 57 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.29 | 6.29 | Sol | 62 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.64 | 6.65 | Sol | 8 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.67 | 6.67 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.92 | 6.96 | Sağ | 9 | altı | alt basamak | 6.95 sn dönüş başladı (okuma 23), 26° / 204 ms, keskin köşe |
| 7.07 | 7.08 | Sağ | 16 | altı | alt basamak | Yeni dönüş yok |
| 7.21 | 7.23 | Sağ | 14 | altı | alt basamak | 7.23 sn dönüş başladı (okuma 14), 50° / 270 ms, keskin köşe |
| 7.26 | 7.28 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.40 | 7.42 | Sağ | 11 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.45 | 7.46 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 8.18 | 8.18 | Sağ | 48 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.21 | 8.22 | Sağ | 22 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.49 | 8.50 | Sağ | 13 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.53 | 8.53 | Sağ | 46 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.77 | 8.80 | Sağ | 43 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.84 | 8.85 | Sağ | 18 | altı | sol alt yuvarlak köşe 2 | 8.85 sn dönüş başladı (okuma 18), 76° / 324 ms |
| 8.87 | 8.88 | Sağ | 12 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.08 | 9.10 | Sağ | 9 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.12 | 9.12 | Sağ | 42 | üstü veya eşit | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.42 | 9.43 | Sol | 70 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.49 | 9.49 | Sol | 48 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.52 | 9.52 | Sol | 33 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 9.75 | 9.76 | Sol | 30 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.79 | 9.79 | Sol | 37 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.14 | 10.14 | Sol | 24 | altı | yuvarlak kare girişi | 10.14 sn dönüş başladı (okuma 24), 0° / 9 ms |
| 10.14 | 10.15 | Sağ | 9 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.16 | 10.16 | Sol | 29 | altı | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Kavşak |
| 10.18 | 10.18 | Sağ | 58 | üstü veya eşit | yuvarlak kare girişi ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 10.61 | 10.63 | Sağ | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.69 | 10.69 | Sağ | 47 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.74 | 10.74 | Sol | 67 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.78 | 10.85 | Sağ | 60 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.93 | 10.93 | Sağ | 63 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.96 | 10.97 | Sağ | 31 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.39 | 11.40 | Sağ | 30 | altı | yuvarlak kare 2. köşe | 11.40 sn dönüş başladı (okuma 30), 84° / 379 ms |
| 11.43 | 11.44 | Sağ | 35 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.46 | 11.47 | Sol | 64 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.69 | 11.70 | Sağ | 21 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.72 | 11.74 | Sağ | 24 | altı | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 12.11 | 12.12 | Sağ | 16 | altı | yuvarlak kare 3. köşe | 12.12 sn dönüş başladı (okuma 16), 92° / 418 ms |
| 12.14 | 12.14 | Sağ | 41 | üstü veya eşit | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 12.46 | 12.47 | Sağ | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.49 | 12.49 | Sağ | 30 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.90 | 12.90 | Sağ | 64 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.91 | 12.91 | Sol | 34 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.92 | 12.92 | Sağ | 57 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.97 | 12.97 | Sağ | 74 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) sonrası | Yeni dönüş yok |
| 13.34 | 13.34 | Sağ | 37 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.35 | 13.35 | Sağ | 27 | altı | sol kenar köşesi | Yeni dönüş yok |
| 13.70 | 13.70 | Sağ | 10 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.72 | 13.72 | Sağ | 24 | altı | yuvarlak kare kavşağı (2. geçiş) ile zikzak girişi arası | Yeni dönüş yok |
| 13.92 | 13.95 | Sol | 14 | altı | sol kenar köşesi | 13.94 sn dönüş başladı (okuma 31), 29° / 201 ms, keskin köşe |
| 14.06 | 14.07 | Sol | 12 | altı | zikzak girişi | Yeni dönüş yok |
| 14.19 | 14.21 | Sağ | 18 | altı | zikzak girişi | 14.20 sn dönüş başladı (okuma 30), 25° / 145 ms, keskin köşe |
| 14.27 | 14.30 | Sağ | 8 | altı | zikzak girişi | Yeni dönüş yok |
| 14.35 | 14.50 | Sağ | 57 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.36 | 14.51 | Sol | 53 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.55 | 14.55 | Sağ | 20 | altı | zikzak girişi | 14.55 sn dönüş başladı (okuma 20), 42° / 257 ms, keskin köşe |
| 14.58 | 14.60 | Sağ | 9 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.63 | 14.63 | Sağ | 73 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 14.66 | 14.70 | Sağ | 37 | üstü veya eşit | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.74 | 14.75 | Sağ | 29 | altı | zikzak girişi sonrası | Yeni dönüş yok |
| 15.09 | 15.09 | Sol | 17 | altı | zikzak 1. köşe | 15.09 sn dönüş başladı (okuma 17), 129° / 585 ms, keskin köşe |
| 15.11 | 15.11 | Sol | 27 | altı | zikzak 1. köşe | Yeni dönüş yok |
| 15.62 | 15.62 | Sol | 23 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.64 | 15.64 | Sol | 32 | altı | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 15.81 | 15.84 | Sağ | 10 | altı | zikzak 1. köşe | 15.83 sn dönüş başladı (okuma 29), 31° / 209 ms, keskin köşe |
| 15.95 | 15.97 | Sağ | 10 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 16.16 | 16.17 | Sağ | 27 | altı | zikzak 2. köşe | 16.17 sn dönüş başladı (okuma 27), 71° / 348 ms, keskin köşe |
| 16.19 | 16.20 | Sağ | 14 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 16.28 | 16.30 | Sol | 64 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.43 | 16.44 | Sağ | 32 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.47 | 16.47 | Sağ | 51 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 16.85 | 16.88 | Sol | 60 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.93 | 16.93 | Sol | 40 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 16.95 | 16.95 | Sol | 19 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 17.41 | 17.41 | Sol | 52 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 17.44 | 17.44 | Sol | 54 | üstü veya eşit | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 17.57 | 17.61 | Sağ | 15 | altı | zikzak 3. köşe | 17.61 sn dönüş başladı (okuma 15), 30° / 192 ms, keskin köşe |
| 17.74 | 17.75 | Sağ | 22 | altı | zikzak 3. köşe sonrası | Yeni dönüş yok |
| 17.87 | 17.91 | Sol | 61 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.98 | 17.99 | Sağ | 58 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 18.04 | 18.05 | Sağ | 16 | altı | zikzak çıkışı | 18.05 sn dönüş başladı (okuma 16), 142° / 589 ms, keskin köşe |
| 18.08 | 18.09 | Sağ | 29 | altı | zikzak çıkışı | Yeni dönüş yok |
| 18.57 | 18.57 | Sağ | 36 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.60 | 18.60 | Sağ | 60 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.86 | 18.90 | Sol | 10 | altı | sol üst köşe (bitişten önce) | 18.89 sn dönüş başladı (okuma 22), 25° / 175 ms, keskin köşe |
| 18.98 | 19.00 | Sol | 19 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 19.51 | 19.53 | Sağ | 60 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 19.55 | 19.55 | Sağ | 41 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 19.58 | 19.58 | Sağ | 65 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 19.98 | 19.98 | Sağ | 50 | üstü veya eşit | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 20.17 | 20.20 | Sol | 25 | altı | iç basamak | 20.20 sn dönüş başladı (okuma 25), 31° / 198 ms, keskin köşe |
| 20.27 | 20.28 | Sol | 10 | altı | iç basamak | Yeni dönüş yok |
| 20.33 | 20.34 | Sol | 28 | altı | iç basamak | Yeni dönüş yok |
| 20.36 | 20.45 | Sol | 11 | altı | iç basamak | 20.42 sn dönüş başladı (okuma 24), 32° / 173 ms, keskin köşe |
| 20.47 | 20.50 | Sağ | 59 | üstü veya eşit | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 20.56 | 20.58 | Sol | 15 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 20.72 | 20.73 | Sol | 17 | altı | iç basamak | 20.73 sn dönüş başladı (okuma 17), 33° / 196 ms, keskin köşe |
| 20.80 | 20.80 | Sol | 8 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 20.87 | 20.88 | Sol | 28 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 21.22 | 21.23 | Sağ | 66 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 21.25 | 21.25 | Sol | 42 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 21.28 | 21.29 | Sol | 21 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 21.43 | 21.44 | Sol | 26 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 21.48 | 21.48 | Sol | 67 | üstü veya eşit | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 22.00 | 22.00 | Sağ | 11 | altı | çapraz sonu | 22.00 sn dönüş başladı (okuma 11), 60° / 302 ms, keskin köşe |
| 22.02 | 22.04 | Sağ | 18 | altı | çapraz sonu | Yeni dönüş yok |
| 22.21 | 22.26 | Sağ | 9 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 22.61 | 22.61 | Sağ | 58 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 23.09 | 23.11 | Sol | 27 | altı | kesikli bölüm | Yeni dönüş yok |
| 23.19 | 23.20 | Sol | 20 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 23.33 | 23.34 | Sağ | 53 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 23.41 | 23.41 | Sağ | 42 | üstü veya eşit | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 23.43 | 23.43 | Sağ | 28 | altı | sağ üst yuvarlak köşe sonrası | Yeni dönüş yok |
| 23.69 | 23.70 | Sağ | 18 | altı | kesikli bölüm | 23.70 sn dönüş başladı (okuma 18), 52° / 241 ms |
| 23.74 | 23.75 | Sağ | 21 | altı | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 23.92 | 23.92 | Sol | 33 | altı | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 23.94 | 23.94 | Sol | 52 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 24.27 | 24.27 | Sol | 73 | üstü veya eşit | sağ üst yuvarlak köşe ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 24.33 | 24.35 | Sol | 11 | altı | kesikli bölüm | 24.34 sn dönüş başladı (okuma 31), 109° / 1402 ms |
| 24.39 | 24.40 | Sol | 28 | altı | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 24.43 | 24.43 | Sağ | 51 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 24.46 | 24.46 | Sağ | 62 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 25.74 | 25.74 | Sol | 31 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.0, 12 R90S 2.2, 13 X 3.4, 14 R90S 3.7, 15 R90S 4.6, 16 R90S 5.3, 17 X 6.0, 18 L90S 6.3, 19 R90S 7.1, 20 R90C 8.2, 21 R90C 8.9, 22 L90C 9.5, 23 X 10.4, 24 R90C 10.7, 25 R90C 11.4, 26 R90C 12.2, 27 X 13.0, 28 R90S 13.4, 29 R45S 14.3, 30 L90S 15.3, 31 R90S 16.2, 32 L90S 17.0, 33 R45S 18.2, 34 R90S 18.4, 1 R90S 19.7, 2 L90S 20.4, 3 L60S 21.3, 4 R60S 22.1, 5 R90C 22.6, 6 GAP 23.2

Gorseller:
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_kart.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_donusler.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_genel.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_yon.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_olay1.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_olay2.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_olay3.png
- docs/analiz/kuzeyking_yarisma_cw_kosu1/2026-11-28-kuzeyking-yarisma-cw-kosu1_olay4.png
