# Kosu analizi: 2026-11-28-kuzeyking-pil-cw-kosu1

Kaynak: YOGUN bellek kaydi (2132 ornek, eksik parca 0). Yon: saat yonu (CW). Sure 23.8 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 130 mm, ic +-16, dis +-56. Beyaz 91, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 4.1 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11512 / 14096 mm ilerledi).
Son durum: DUR. Donus 33 (kose 25, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 0, TERS 3), donuslerde toplam 11.0 sn. Ani teker komut degisimi 208 (8.8/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL  (0.01 - 1.03 sn)
Yer: rota 56 mm: onceki eleman 10 R90C (1016 mm geride), sonraki 11 R90C (56 mm ileride)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
```
      +0 ms T        D/C/E/F  93  88  86  92  komut  999/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
     +13 ms T        D/C/E/F  88  86  82  91  komut  999/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
     +25 ms T        D/C/E/F  89  84  83  89  komut  997/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
     +36 ms T        D/C/E/F  93  88  85  90  komut  984/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
     +48 ms T        D/C/E/F  94  86  82  90  komut  939/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
     +60 ms T        D/C/E/F  68  72  71  72  komut  952/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
     +70 ms T        D/C/E/F  57  58  62  63  komut  928/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
     +81 ms T        D/C/E/F  44  45  52  49  komut  895/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
     +93 ms T        D/C/E/F  39  37  44  38  komut  969/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +105 ms T        D/C/E/F  38  32  42  36  komut  956/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +117 ms T        D/C/E/F  37  31  41  35  komut  950/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +129 ms T        D/C/E/F  37  33  43  36  komut  956/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +142 ms T        D/C/E/F  43  36  50  44  komut  938/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +155 ms T        D/C/E/F  63  49  58  52  komut 1000/ 905  yon     -0 rota     -1 hata   +1  rota    56 mm
    +166 ms T        D/C/E/F  84  65  75  67  komut 1000/ 866  yon     -0 rota     -1 hata   +1  rota    56 mm
    +178 ms T        D/C/E/F 100  81  94  88  komut  944/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +190 ms T        D/C/E/F  91  75  86  85  komut  952/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +202 ms T        D/C/E/F 100  79  90  90  komut  953/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +212 ms T        D/C/E/F  95  76  88  89  komut  941/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +224 ms T        D/C/E/F  99  78  89  92  komut  960/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +236 ms T        D/C/E/F  95  76  87  90  komut  963/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +247 ms T        D/C/E/F 100  75  84  89  komut  963/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +257 ms T        D/C/E/F  95  75  85  89  komut  971/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +267 ms T        D/C/E/F  96  75  85  90  komut  958/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +279 ms T        D/C/E/F  96  73  85  90  komut  945/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +289 ms T        D/C/E/F  96  72  85  90  komut  946/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +302 ms T        D/C/E/F  98  73  85  89  komut  950/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +313 ms T        D/C/E/F  96  74  86  90  komut  966/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +325 ms T        D/C/E/F  95  75  85  91  komut  980/1000  yon     +0 rota     -1 hata   +1  rota    56 mm
    +336 ms T        D/C/E/F  96  75  84  90  komut  974/1000  yon     +1 rota     -1 hata   +2  rota    56 mm
    +349 ms T        D/C/E/F  97  80  85  91  komut 1000/ 979  yon     +1 rota     -1 hata   +2  rota    56 mm
    +361 ms T        D/C/E/F  95  81  84  90  komut 1000/ 971  yon     +1 rota     -1 hata   +2  rota    56 mm
    +372 ms T        D/C/E/F  96  83  82  91  komut 1000/ 992  yon     +1 rota     -1 hata   +2  rota    56 mm
    +384 ms T        D/C/E/F  94  83  83  91  komut 1000/ 998  yon     +1 rota     -1 hata   +2  rota    56 mm
    +395 ms T        D/C/E/F  94  84  81  92  komut 1000/ 999  yon     +1 rota     -1 hata   +2  rota    56 mm
    +408 ms T        D/C/E/F  97  87  81  92  komut 1000/ 961  yon     +1 rota     -1 hata   +2  rota    56 mm
    +420 ms T        D/C/E/F  96  89  81  91  komut 1000/ 967  yon     +1 rota     -1 hata   +2  rota    56 mm
    +431 ms T        D/C/E/F  94  91  80  89  komut 1000/ 953  yon     +1 rota     -1 hata   +2  rota    56 mm
    +442 ms T        D/C/E/F  95  91  80  90  komut 1000/ 954  yon     +1 rota     -1 hata   +2  rota    56 mm
    +453 ms T        D/C/E/F  97  92  79  90  komut 1000/ 944  yon     +1 rota     -1 hata   +2  rota    56 mm
    +463 ms T        D/C/E/F  96  93  80  92  komut 1000/ 951  yon     +1 rota     -1 hata   +2  rota    56 mm
    +475 ms T        D/C/E/F  95  93  80  92  komut 1000/ 954  yon     +1 rota     -1 hata   +2  rota    56 mm
    +486 ms T        D/C/E/F  98  94  81  91  komut 1000/ 965  yon     +1 rota     -1 hata   +2  rota    56 mm
    +497 ms T        D/C/E/F  99  94  82  90  komut 1000/ 978  yon     +0 rota     -1 hata   +1  rota    56 mm
    +508 ms T        D/C/E/F  97  95  86  90  komut 1000/ 996  yon     +0 rota     -1 hata   +1  rota    56 mm
    +519 ms T        D/C/E/F  97  92  89  90  komut  945/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +530 ms T        D/C/E/F  99  92  92  91  komut  969/1000  yon     -0 rota     -1 hata   +1  rota    56 mm
    +543 ms T        D/C/E/F  98  90  92  91  komut  972/1000  yon     -1 rota     -1 hata   +1  rota    56 mm
    +554 ms T        D/C/E/F  99  84  94  89  komut  917/1000  yon     -1 rota     -1 hata   +0  rota    56 mm
    +565 ms T        D/C/E/F  99  80  94  90  komut  906/1000  yon     -1 rota     -1 hata   +0  rota    56 mm
    +577 ms T        D/C/E/F  98  77  93  87  komut  901/1000  yon     -1 rota     -1 hata   +0  rota    56 mm
    +588 ms T        D/C/E/F  98  71  94  91  komut  870/1000  yon     -1 rota     -1 hata   -0  rota    56 mm
    +598 ms T        D/C/E/F 100  66  93  91  komut  869/1000  yon     -1 rota     -1 hata   -0  rota    61 mm
    +608 ms T        D/C/E/F  99  63  96  91  komut  845/1000  yon     -1 rota     -1 hata   -0  rota    68 mm
    +621 ms T        D/C/E/F  98  62  96  87  komut  854/1000  yon     -1 rota     -1 hata   -0  rota    72 mm
    +632 ms T        D/C/E/F  97  57  94  89  komut  843/1000  yon     -1 rota     -1 hata   -0  rota    72 mm
    +643 ms T        D/C/E/F  97  54  94  87  komut  832/1000  yon     -1 rota     -1 hata   +0  rota    72 mm
    +654 ms T        D/C/E/F  96  55  95  85  komut  847/1000  yon     -1 rota     -1 hata   +0  rota    72 mm
    +665 ms T        D/C/E/F  97  54  94  88  komut  857/1000  yon     -1 rota     -1 hata   +0  rota    72 mm
    +677 ms T        D/C/E/F  97  54  93  91  komut  870/1000  yon     -1 rota     -1 hata   +1  rota    72 mm
    +690 ms T        D/C/E/F  98  56  91  89  komut  894/1000  yon     -0 rota     -1 hata   +1  rota    72 mm
    +701 ms T        D/C/E/F  98  63  91  89  komut  935/1000  yon     +0 rota     -1 hata   +1  rota    72 mm
    +712 ms T        D/C/E/F  95  70  90  89  komut  989/1000  yon     +0 rota     -1 hata   +2  rota    72 mm
    +724 ms T        D/C/E/F  97  76  90  89  komut 1000/ 979  yon     +1 rota     -1 hata   +2  rota    72 mm
    +737 ms T        D/C/E/F  98  79  85  90  komut 1000/ 942  yon     +1 rota     -1 hata   +3  rota    72 mm
    +749 ms T        D/C/E/F  95  82  82  91  komut 1000/ 948  yon     +2 rota     -1 hata   +3  rota    72 mm
    +759 ms T        D/C/E/F  95  85  80  91  komut 1000/ 974  yon     +2 rota     -1 hata   +3  rota    72 mm
    +770 ms T        D/C/E/F  95  84  75  91  komut 1000/ 932  yon     +2 rota     -1 hata   +4  rota    72 mm
    +781 ms T        D/C/E/F  95  85  72  90  komut 1000/ 934  yon     +2 rota     -1 hata   +4  rota    72 mm
    +794 ms T        D/C/E/F  94  85  68  90  komut 1000/ 920  yon     +2 rota     -1 hata   +4  rota    74 mm
    +807 ms T        D/C/E/F  96  86  65  91  komut 1000/ 909  yon     +2 rota     -1 hata   +3  rota    80 mm
    +819 ms T        D/C/E/F  96  87  64  90  komut 1000/ 909  yon     +2 rota     -1 hata   +3  rota    80 mm
    +829 ms T        D/C/E/F  98  86  66  92  komut 1000/ 936  yon     +2 rota     -1 hata   +3  rota    80 mm
    +851 ms T        D/C/E/F  97  87  67  90  komut 1000/ 944  yon     +2 rota     -1 hata   +3  rota    80 mm
    +861 ms T        D/C/E/F  98  89  70  90  komut 1000/ 947  yon     +1 rota     -1 hata   +3  rota    80 mm
    +874 ms T        D/C/E/F  95  89  67  90  komut 1000/ 924  yon     +1 rota     -1 hata   +3  rota    80 mm
    +884 ms T        D/C/E/F  95  89  63  89  komut 1000/ 890  yon     +1 rota     -1 hata   +2  rota    80 mm
    +896 ms T        D/C/E/F  96  89  56  91  komut 1000/ 857  yon     +1 rota     -1 hata   +2  rota    80 mm
    +909 ms T        D/C/E/F  93  90  45  88  komut 1000/ 798  yon     +1 rota     -1 hata   +2  rota    80 mm
    +919 ms T        D/C/E/F  95  93  29  89  komut 1000/ 697  yon     +1 rota     -1 hata   +2  rota    85 mm
    +931 ms T        D/C/E/F  92  92  20  84  komut 1000/ 685  yon     +1 rota     -1 hata   +2  rota    88 mm
    +943 ms T        D/C/E/F  93  94   6  64  komut 1000/ 364  yon     +0 rota     -1 hata   +2  rota    88 mm
    +957 ms T        D/C/E/F  95  93   0  58  komut 1000/ 292  yon     +0 rota     -1 hata   +2  rota    88 mm
    +969 ms T        D/C/E/F  94  92   3  72  komut 1000/ 490  yon     -0 rota     -1 hata   +1  rota    88 mm
    +981 ms T        D/C/E/F  93  94  18  83  komut 1000/ 793  yon     -1 rota     -1 hata   +1  rota    90 mm
    +991 ms T        D/C/E/F  95  93  40  86  komut 1000/ 939  yon     -1 rota     -1 hata   +0  rota    96 mm
   +1004 ms T        D/C/E/F  98  95  64  85  komut  966/1000  yon     -2 rota     -2 hata   -0  rota   105 mm
   +1014 ms T        D/C/E/F  96  95  85  58  komut 1000/ 710  yon     -3 rota     -3 hata   -0  rota   111 mm
   +1019 ms SAG_BAS  D/C/E/F  96  94  97  29  komut 1000/-800  yon     -4 rota     -3 hata   -0  rota   115 mm
   +1029 ms SAG      D/C/E/F  92  95  95   3  komut 1000/-800  yon     -5 rota     -4 hata   -0  rota   120 mm
   +1039 ms SAG      D/C/E/F  96  95  97   0  komut 1000/-800  yon     -5 rota     -4 hata   -1  rota   120 mm
   +1049 ms SAG      D/C/E/F  95  95  96  16  komut 1000/-800  yon     -7 rota     -6 hata   -0  rota   127 mm
   +1059 ms SAG      D/C/E/F  96  95  98  50  komut 1000/-800  yon     -8 rota     -8 hata   +0  rota   132 mm
```

### 2. TERS_DONUS  (2.86 - 3.06 sn)
Yer: rota 1004 mm: onceki eleman 12 R90S (128 mm geride), sonraki 13 X (260 mm ileride)
- robot SOL dondu (+30 derece, 199 ms); burada beklenen eleman 12 R90S (-90 derece)
- donusu tetikleyen okuma D/C/E/F = 17/93/89/93
- olaydan once cizgi: -62 ms robotun SAGINDA 10 mm, -52 ms robotun SAGINDA 16 mm, -28 ms robotun SOLUNDA 34 mm, -16 ms robotun SOLUNDA 48 mm, -4 ms robotun SOLUNDA 50 mm
- olaydan onceki 6 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -107 ms T        D/C/E/F  96  18  83  85  komut  660/1000  yon   -202 rota   -182 hata  -20  rota   933 mm
     -95 ms T        D/C/E/F  99  46  85  90  komut  862/1000  yon   -202 rota   -182 hata  -20  rota   941 mm
     -83 ms T        D/C/E/F  95  66  85  88  komut 1000/ 948  yon   -202 rota   -182 hata  -20  rota   947 mm
     -72 ms T        D/C/E/F  95  83  84  88  komut 1000/ 915  yon   -202 rota   -182 hata  -20  rota   956 mm
     -62 ms T        D/C/E/F  94  84  83  88  komut 1000/ 908  yon   -201 rota   -182 hata  -20  rota   962 mm
     -52 ms T        D/C/E/F  93  86  83  87  komut 1000/ 915  yon   -201 rota   -182 hata  -19  rota   969 mm
     -40 ms T        D/C/E/F  88  86  86  90  komut 1000/ 936  yon   -200 rota   -182 hata  -19  rota   975 mm
     -28 ms T        D/C/E/F  73  88  88  89  komut  892/1000  yon   -200 rota   -182 hata  -18  rota   982 mm
     -16 ms T        D/C/E/F  54  88  88  92  komut  663/1000  yon   -200 rota   -182 hata  -18  rota   993 mm
      -4 ms T        D/C/E/F  36  90  88  90  komut  448/1000  yon   -200 rota   -182 hata  -18  rota  1000 mm
      +0 ms SOL_BAS  D/C/E/F  17  93  89  93  komut -800/1000  yon   -200 rota   -182 hata  -18  rota  1004 mm
     +11 ms SOL      D/C/E/F   2  91  89  88  komut -800/1000  yon   -199 rota   -182 hata  -18  rota  1011 mm
     +21 ms SOL      D/C/E/F   0  93  88  90  komut -800/1000  yon   -199 rota   -182 hata  -18  rota  1019 mm
     +31 ms SOL      D/C/E/F   0  95  89  88  komut -800/1000  yon   -199 rota   -182 hata  -17  rota  1025 mm
     +41 ms SOL      D/C/E/F   0  95  92  90  komut -800/1000  yon   -199 rota   -182 hata  -17  rota  1028 mm
     +51 ms SOL      D/C/E/F   3  97  93  91  komut    0/1000  yon   -198 rota   -182 hata  -16  rota  1032 mm
     +63 ms SOL      D/C/E/F   2  99  95  90  komut    0/1000  yon   -197 rota   -181 hata  -16  rota  1035 mm
     +73 ms SOL      D/C/E/F   2 100  98  90  komut    0/1000  yon   -196 rota   -182 hata  -14  rota  1041 mm
     +85 ms SOL      D/C/E/F   0 100  99  90  komut    0/1000  yon   -194 rota   -181 hata  -13  rota  1044 mm
     +96 ms SOL      D/C/E/F   0 100  99  89  komut    0/1000  yon   -192 rota   -182 hata  -10  rota  1050 mm
    +106 ms SOL      D/C/E/F   0 100  99  94  komut    0/1000  yon   -191 rota   -182 hata   -9  rota  1054 mm
    +116 ms SOL      D/C/E/F  11 100  97  90  komut    0/1000  yon   -189 rota   -182 hata   -7  rota  1057 mm
    +126 ms SOL      D/C/E/F  37 100  99  94  komut    0/1000  yon   -187 rota   -182 hata   -5  rota  1062 mm
    +136 ms SOL      D/C/E/F  68  99  96  91  komut    0/1000  yon   -185 rota   -181 hata   -3  rota  1065 mm
    +146 ms SOL      D/C/E/F  98 100 100  92  komut    0/1000  yon   -182 rota   -181 hata   -1  rota  1069 mm
    +158 ms SOL      D/C/E/F 100 100 100  92  komut    0/1000  yon   -180 rota   -182 hata   +2  rota  1075 mm
    +170 ms SOL      D/C/E/F  98  98  98  91  komut    0/1000  yon   -177 rota   -182 hata   +5  rota  1079 mm
    +181 ms SOL      D/C/E/F  98  78  97  93  komut    0/1000  yon   -174 rota   -181 hata   +7  rota  1083 mm
    +186 ms SOL      D/C/E/F  98  33  97  93  komut    0/1000  yon   -173 rota   -182 hata   +9  rota  1086 mm
    +199 ms SOL_BIT  D/C/E/F  99   2  97  74  komut 1000/   0  yon   -170 rota   -182 hata  +12  rota  1091 mm
    +211 ms T        D/C/E/F  96  29  95  71  komut 1000/   0  yon   -167 rota   -182 hata  +15  rota  1095 mm
    +221 ms T        D/C/E/F 100  70  93  83  komut 1000/   0  yon   -165 rota   -181 hata  +17  rota  1097 mm
    +231 ms T        D/C/E/F  98  85  83  86  komut 1000/ 784  yon   -163 rota   -181 hata  +19  rota  1102 mm
    +243 ms T        D/C/E/F  92  84  47  89  komut 1000/ 681  yon   -161 rota   -181 hata  +20  rota  1108 mm
```

### 3. ROTA_ATLAMA + ROTA_ATLAMA  (9.92 - 10.52 sn)
Yer: rota 4601 mm: onceki eleman 22 L90C (57 mm geride), sonraki 23 X (395 mm ileride)
- 300 mm robot yolunda rota 552 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -58 ms robotun SOLUNDA 13 mm, -47 ms robotun SOLUNDA 13 mm, -35 ms robotun SOLUNDA 14 mm, -23 ms robotun SOLUNDA 13 mm, -9 ms robotun SOLUNDA 26 mm
```
    -113 ms T        D/C/E/F  98  26  98  88  komut  808/1000  yon   -555 rota   -556 hata   +0  rota  4513 mm
    -103 ms T        D/C/E/F  97  21  97  88  komut  792/1000  yon   -553 rota   -549 hata   -4  rota  4529 mm
     -93 ms T        D/C/E/F  98  16  97  87  komut  748/1000  yon   -552 rota   -546 hata   -6  rota  4538 mm
     -80 ms T        D/C/E/F  97  12  97  89  komut  721/1000  yon   -551 rota   -544 hata   -7  rota  4546 mm
     -70 ms T        D/C/E/F  98   9  96  88  komut  714/1000  yon   -550 rota   -543 hata   -7  rota  4553 mm
     -58 ms T        D/C/E/F  99   7  93  87  komut  725/1000  yon   -550 rota   -542 hata   -7  rota  4562 mm
     -47 ms T        D/C/E/F 100   5  91  87  komut  718/1000  yon   -549 rota   -542 hata   -7  rota  4569 mm
     -35 ms T        D/C/E/F  98   0  91  88  komut  700/1000  yon   -548 rota   -542 hata   -6  rota  4577 mm
     -23 ms T        D/C/E/F  97   0  90  87  komut  722/1000  yon   -547 rota   -542 hata   -5  rota  4584 mm
      -9 ms T        D/C/E/F  45   0  90  85  komut  160/1000  yon   -546 rota   -542 hata   -4  rota  4594 mm
      +0 ms SOL_BAS  D/C/E/F   2   0  69  68  komut -800/1000  yon   -546 rota   -542 hata   -4  rota  4601 mm
      +5 ms SOL_BIT  D/C/E/F   2   0  69  12  komut 1000/1000  yon   -545 rota   -542 hata   -3  rota  4605 mm
     +16 ms T        D/C/E/F  53   0  15   3  komut 1000/ 496  yon   -544 rota   -542 hata   -2  rota  4612 mm
     +28 ms T        D/C/E/F  89   0  42  57  komut 1000/ 938  yon   -543 rota   -542 hata   -1  rota  4622 mm
     +41 ms T        D/C/E/F  89  12  83  85  komut  716/1000  yon   -542 rota   -542 hata   -1  rota  4629 mm
     +52 ms T        D/C/E/F  93  24  83  86  komut  840/1000  yon   -542 rota   -542 hata   +0  rota  4636 mm
     +64 ms T        D/C/E/F  86  40  77  77  komut  941/1000  yon   -541 rota   -542 hata   +1  rota  4645 mm
     +76 ms T        D/C/E/F  97  53  78  84  komut 1000/ 980  yon   -540 rota   -542 hata   +2  rota  4652 mm
     +89 ms T        D/C/E/F  92  59  80  80  komut  939/1000  yon   -540 rota   -542 hata   +2  rota  4662 mm
    +100 ms T        D/C/E/F  97  73  82  88  komut 1000/ 966  yon   -539 rota   -542 hata   +3  rota  4670 mm
    +111 ms T        D/C/E/F  95  84  78  90  komut 1000/ 909  yon   -539 rota   -542 hata   +3  rota  4677 mm
    +123 ms T        D/C/E/F  95  84  73  87  komut 1000/ 917  yon   -539 rota   -542 hata   +3  rota  4689 mm
    +134 ms T        D/C/E/F  96  86  61  87  komut 1000/ 856  yon   -538 rota   -542 hata   +4  rota  4695 mm
    +147 ms T        D/C/E/F  98  86  57  85  komut 1000/ 873  yon   -538 rota   -542 hata   +4  rota  4703 mm
    +160 ms T        D/C/E/F  96  88  52  85  komut 1000/ 837  yon   -539 rota   -542 hata   +3  rota  4714 mm
    +172 ms T        D/C/E/F  96  90  46  88  komut 1000/ 809  yon   -539 rota   -542 hata   +3  rota  4722 mm
    +182 ms T        D/C/E/F  95  89  40  86  komut 1000/ 805  yon   -539 rota   -542 hata   +3  rota  4730 mm
    +195 ms T        D/C/E/F  97  89  40  87  komut 1000/ 826  yon   -539 rota   -542 hata   +3  rota  4740 mm
    +205 ms T        D/C/E/F  96  90  40  86  komut 1000/ 824  yon   -539 rota   -542 hata   +3  rota  4747 mm
    +218 ms T        D/C/E/F  93  90  41  86  komut 1000/ 834  yon   -540 rota   -542 hata   +2  rota  4757 mm
    +228 ms T        D/C/E/F  96  91  44  87  komut 1000/ 852  yon   -540 rota   -542 hata   +2  rota  4764 mm
    +240 ms T        D/C/E/F  95  93  54  85  komut 1000/ 910  yon   -541 rota   -542 hata   +1  rota  4774 mm
    +251 ms T        D/C/E/F  94  93  59  86  komut 1000/ 920  yon   -541 rota   -542 hata   +1  rota  4781 mm
    +262 ms T        D/C/E/F  96  92  65  86  komut 1000/ 967  yon   -542 rota   -542 hata   +1  rota  4789 mm
    +274 ms T        D/C/E/F  94  91  71  86  komut 1000/ 990  yon   -542 rota   -542 hata   -0  rota  4928 mm
    +286 ms T        D/C/E/F  94  90  76  88  komut 1000/ 998  yon   -543 rota   -542 hata   -1  rota  5064 mm
    +296 ms T        D/C/E/F  94  90  82  87  komut  982/1000  yon   -543 rota   -542 hata   -1  rota  5071 mm
    +308 ms T        D/C/E/F  94  89  86  86  komut  953/1000  yon   -543 rota   -542 hata   -1  rota  5082 mm
    +320 ms T        D/C/E/F  96  88  86  85  komut  980/1000  yon   -543 rota   -542 hata   -1  rota  5090 mm
    +332 ms T        D/C/E/F  98  88  89  85  komut  985/1000  yon   -544 rota   -542 hata   -1  rota  5102 mm
    +343 ms T        D/C/E/F  96  87  88  86  komut  991/1000  yon   -544 rota   -542 hata   -1  rota  5109 mm
    +355 ms T        D/C/E/F  96  86  89  88  komut  992/1000  yon   -544 rota   -542 hata   -2  rota  5117 mm
    +366 ms T        D/C/E/F  96  87  89  87  komut  995/1000  yon   -544 rota   -542 hata   -2  rota  5124 mm
    +378 ms T        D/C/E/F  93  85  90  86  komut  998/1000  yon   -544 rota   -542 hata   -2  rota  5137 mm
    +391 ms T        D/C/E/F  96  85  89  86  komut  992/1000  yon   -544 rota   -541 hata   -3  rota  5145 mm
    +403 ms T        D/C/E/F  95  85  90  86  komut  986/1000  yon   -544 rota   -541 hata   -3  rota  5157 mm
    +415 ms T        D/C/E/F  95  81  91  88  komut  926/1000  yon   -544 rota   -541 hata   -3  rota  5165 mm
    +427 ms T        D/C/E/F  98  80  89  88  komut  961/1000  yon   -544 rota   -541 hata   -3  rota  5173 mm
    +438 ms T        D/C/E/F  96  76  89  88  komut  934/1000  yon   -544 rota   -542 hata   -2  rota  5185 mm
    +450 ms T        D/C/E/F  96  76  88  87  komut  945/1000  yon   -544 rota   -542 hata   -2  rota  5193 mm
    +462 ms T        D/C/E/F  98  79  87  86  komut  975/1000  yon   -544 rota   -543 hata   -1  rota  5201 mm
    +474 ms T        D/C/E/F  95  80  80  73  komut 1000/ 876  yon   -544 rota   -543 hata   -1  rota  5213 mm
    +485 ms T        D/C/E/F 100  83  66  60  komut 1000/ 627  yon   -544 rota   -543 hata   -1  rota  5221 mm
    +496 ms T        D/C/E/F  97  85  37  77  komut 1000/ 666  yon   -544 rota   -543 hata   -1  rota  5229 mm
    +507 ms T        D/C/E/F  98  87   8  88  komut 1000/ 605  yon   -544 rota   -543 hata   -1  rota  5240 mm
    +520 ms T        D/C/E/F  96  85   6  87  komut 1000/ 669  yon   -544 rota   -543 hata   -2  rota  5248 mm
    +530 ms T        D/C/E/F  98  86  37  84  komut 1000/ 882  yon   -544 rota   -543 hata   -2  rota  5255 mm
    +541 ms T        D/C/E/F  95  84  74  36  komut 1000/ 482  yon   -545 rota   -543 hata   -2  rota  5263 mm
    +546 ms SAG_BAS  D/C/E/F  95  83  74   1  komut 1000/-800  yon   -545 rota   -543 hata   -2  rota  5267 mm
    +556 ms SAG      D/C/E/F  98  83  83   3  komut 1000/-800  yon   -546 rota   -544 hata   -1  rota  5275 mm
    +566 ms SAG      D/C/E/F  96  83  83  45  komut 1000/-800  yon   -546 rota   -546 hata   -1  rota  5281 mm
    +577 ms SAG      D/C/E/F  95  82  85  78  komut 1000/-800  yon   -547 rota   -548 hata   +0  rota  5288 mm
    +587 ms SAG      D/C/E/F  96  84  84  85  komut 1000/-800  yon   -549 rota   -549 hata   +1  rota  5293 mm
    +597 ms SAG      D/C/E/F  85  85  83  88  komut 1000/   0  yon   -550 rota   -551 hata   +1  rota  5296 mm
    +607 ms SAG      D/C/E/F  70  88  86  91  komut 1000/   0  yon   -552 rota   -552 hata   +1  rota  5299 mm
    +619 ms SAG      D/C/E/F  88  89  87  94  komut 1000/   0  yon   -554 rota   -555 hata   +1  rota  5304 mm
    +629 ms SAG      D/C/E/F  95  71  86  97  komut 1000/   0  yon   -556 rota   -557 hata   +0  rota  5307 mm
    +639 ms SAG      D/C/E/F  91  64  80  90  komut 1000/   0  yon   -558 rota   -558 hata   -0  rota  5310 mm
```

### 4. TERS_DONUS  (15.94 - 16.24 sn)
Yer: rota 7897 mm: onceki eleman 31 R90S (153 mm geride), sonraki 32 L90S (163 mm ileride)
- robot SOL dondu (+60 derece, 303 ms); burada beklenen eleman 31 R90S (-91 derece)
- donusu tetikleyen okuma D/C/E/F = 29/94/90/88
- olaydan once cizgi: -93 ms robotun SAGINDA 5 mm, -82 ms robotun SAGINDA 9 mm, -70 ms robotun SAGINDA 11 mm, -19 ms robotun SOLUNDA 22 mm, -8 ms robotun SOLUNDA 41 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -115 ms T        D/C/E/F  95  40  86  90  komut  845/1000  yon   -968 rota   -949 hata  -19  rota  7819 mm
    -104 ms T        D/C/E/F  95  57  84  88  komut 1000/ 984  yon   -968 rota   -949 hata  -19  rota  7826 mm
     -93 ms T        D/C/E/F  95  77  82  87  komut 1000/ 898  yon   -968 rota   -949 hata  -19  rota  7833 mm
     -82 ms T        D/C/E/F  94  81  83  87  komut 1000/ 905  yon   -967 rota   -949 hata  -18  rota  7839 mm
     -70 ms T        D/C/E/F  94  83  84  87  komut 1000/ 902  yon   -966 rota   -949 hata  -17  rota  7848 mm
     -57 ms T        D/C/E/F  95  85  85  88  komut 1000/ 935  yon   -966 rota   -949 hata  -17  rota  7854 mm
     -45 ms T        D/C/E/F  93  86  85  91  komut 1000/ 973  yon   -965 rota   -949 hata  -16  rota  7864 mm
     -33 ms T        D/C/E/F  91  87  85  89  komut 1000/ 996  yon   -965 rota   -949 hata  -16  rota  7871 mm
     -19 ms T        D/C/E/F  77  89  87  87  komut  940/1000  yon   -965 rota   -949 hata  -16  rota  7881 mm
      -8 ms T        D/C/E/F  53  93  88  87  komut  663/1000  yon   -965 rota   -949 hata  -16  rota  7889 mm
      +0 ms SOL_BAS  D/C/E/F  29  94  90  88  komut -800/1000  yon   -965 rota   -949 hata  -16  rota  7897 mm
     +11 ms SOL      D/C/E/F   8  96  88  86  komut -800/1000  yon   -965 rota   -949 hata  -16  rota  7904 mm
     +21 ms SOL      D/C/E/F   0  95  91  85  komut -800/1000  yon   -965 rota   -949 hata  -16  rota  7911 mm
     +31 ms SOL      D/C/E/F   0  95  91  85  komut -800/1000  yon   -965 rota   -949 hata  -16  rota  7918 mm
     +42 ms SOL      D/C/E/F   2  95  94  88  komut -800/1000  yon   -965 rota   -949 hata  -16  rota  7923 mm
     +53 ms SOL      D/C/E/F  11  97  94  86  komut    0/1000  yon   -964 rota   -949 hata  -15  rota  7929 mm
     +63 ms SOL      D/C/E/F  12 100  94  91  komut    0/1000  yon   -963 rota   -949 hata  -14  rota  7932 mm
     +75 ms SOL      D/C/E/F  10 100  97  87  komut    0/1000  yon   -961 rota   -949 hata  -12  rota  7936 mm
     +87 ms SOL      D/C/E/F   2 100  97  90  komut    0/1000  yon   -959 rota   -949 hata  -10  rota  7941 mm
     +98 ms SOL      D/C/E/F   0 100  97  88  komut    0/1000  yon   -957 rota   -949 hata   -8  rota  7946 mm
    +108 ms SOL      D/C/E/F   0 100  98  89  komut    0/1000  yon   -955 rota   -950 hata   -6  rota  7951 mm
    +127 ms SOL      D/C/E/F   3  94  95  89  komut    0/1000  yon   -955 rota   -949 hata   -6  rota  7951 mm
    +137 ms SOL      D/C/E/F   8  97  94  88  komut    0/1000  yon   -949 rota   -949 hata   -0  rota  8007 mm
    +148 ms SOL      D/C/E/F   2  95  97  86  komut    0/1000  yon   -946 rota   -948 hata   +2  rota  8049 mm
    +158 ms SOL      D/C/E/F   0  97  96  89  komut    0/1000  yon   -944 rota   -947 hata   +3  rota  8059 mm
    +168 ms SOL      D/C/E/F   2  87  94  85  komut    0/1000  yon   -941 rota   -945 hata   +4  rota  8063 mm
    +178 ms SOL      D/C/E/F   4  62  94  87  komut    0/1000  yon   -939 rota   -942 hata   +3  rota  8067 mm
    +188 ms SOL      D/C/E/F   7  26  94  90  komut    0/1000  yon   -937 rota   -939 hata   +2  rota  8071 mm
    +199 ms SOL      D/C/E/F   7   4  93  90  komut    0/1000  yon   -934 rota   -934 hata   -0  rota  8075 mm
    +210 ms SOL      D/C/E/F   7  19  91  87  komut    0/1000  yon   -931 rota   -929 hata   -2  rota  8078 mm
    +221 ms SOL      D/C/E/F   8  29  89  89  komut    0/1000  yon   -928 rota   -927 hata   -1  rota  8080 mm
    +231 ms SOL      D/C/E/F   3  37  87  85  komut    0/1000  yon   -926 rota   -927 hata   +1  rota  8080 mm
    +241 ms SOL      D/C/E/F   2  43  88  86  komut    0/1000  yon   -923 rota   -923 hata   +0  rota  8082 mm
    +251 ms SOL      D/C/E/F   0  45  88  84  komut    0/1000  yon   -920 rota   -915 hata   -5  rota  8087 mm
    +262 ms SOL      D/C/E/F   0  46  88  85  komut    0/1000  yon   -917 rota   -913 hata   -4  rota  8088 mm
    +272 ms SOL      D/C/E/F   0  46  89  88  komut    0/1000  yon   -915 rota   -913 hata   -2  rota  8088 mm
    +284 ms SOL      D/C/E/F  14  45  88  86  komut    0/1000  yon   -911 rota   -914 hata   +3  rota  8088 mm
    +292 ms SOL      D/C/E/F  14  40  87  85  komut    0/1000  yon   -909 rota   -913 hata   +4  rota  8088 mm
    +303 ms SOL_BIT  D/C/E/F  62  27  85  85  komut 1000/ 180  yon   -906 rota   -907 hata   +1  rota  8092 mm
    +313 ms T        D/C/E/F  84  14  81  83  komut 1000/ 180  yon   -903 rota   -901 hata   -2  rota  8095 mm
    +325 ms T        D/C/E/F  93   7  82  85  komut 1000/ 180  yon   -899 rota   -898 hata   -1  rota  8096 mm
    +335 ms T        D/C/E/F  93   0  82  85  komut  938/1000  yon   -897 rota   -898 hata   +1  rota  8096 mm
    +345 ms T        D/C/E/F  95   0  83  86  komut  852/1000  yon   -895 rota   -899 hata   +3  rota  8096 mm
```

### 5. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (21.13 - 23.78 sn)
Yer: rota 10699 mm: onceki eleman 4 R60S (171 mm geride), sonraki 5 R90C (37 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +92 derece farkli
- 300 mm robot yolunda rota 864 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+131 derece, 592 ms); burada beklenen eleman 7 R90C (-87 derece)
- donusu tetikleyen okuma D/C/E/F = 11/93/98/89
- olaydan once cizgi: -60 ms robotun SOLUNDA 4 mm, -49 ms robotun SOLUNDA 2 mm, -37 ms robotun SOLUNDA 5 mm, -25 ms robotun SOLUNDA 8 mm, -13 ms robotun SOLUNDA 12 mm
```
    -114 ms T        D/C/E/F  89  37  86  80  komut  816/1000  yon  -1006 rota   -993 hata  -13  rota 10620 mm
    -104 ms T        D/C/E/F  90  40  86  85  komut  856/1000  yon  -1006 rota   -993 hata  -12  rota 10627 mm
     -94 ms T        D/C/E/F  98  45  91  92  komut  852/1000  yon  -1005 rota   -993 hata  -12  rota 10632 mm
     -84 ms T        D/C/E/F  95  45  88  85  komut  862/1000  yon  -1005 rota   -993 hata  -12  rota 10638 mm
     -73 ms T        D/C/E/F  98  47  90  90  komut  858/1000  yon  -1005 rota   -993 hata  -12  rota 10648 mm
     -60 ms T        D/C/E/F  96  44  74  87  komut  921/1000  yon  -1004 rota   -993 hata  -11  rota 10655 mm
     -49 ms T        D/C/E/F  95  38  54  89  komut 1000/ 997  yon  -1004 rota   -993 hata  -11  rota 10662 mm
     -37 ms T        D/C/E/F  96   8  52  90  komut  858/1000  yon  -1003 rota   -993 hata  -10  rota 10673 mm
     -25 ms T        D/C/E/F  97   0  68  88  komut  680/1000  yon  -1003 rota   -993 hata  -10  rota 10680 mm
     -13 ms T        D/C/E/F  96   0  84  89  komut  628/1000  yon  -1003 rota   -993 hata   -9  rota 10691 mm
      +0 ms T        D/C/E/F  97   9  85  89  komut  745/1000  yon  -1002 rota   -993 hata   -9  rota 10699 mm
     +11 ms T        D/C/E/F  99  69  83  90  komut 1000/ 941  yon  -1002 rota   -993 hata   -9  rota 10707 mm
     +23 ms T        D/C/E/F  97  84  53  87  komut 1000/ 667  yon  -1001 rota   -993 hata   -8  rota 10717 mm
     +35 ms T        D/C/E/F  96  89   1  50  komut 1000/ 104  yon  -1001 rota   -993 hata   -7  rota 10724 mm
     +40 ms SAG_BAS  D/C/E/F  96  88   1   2  komut 1000/-800  yon  -1001 rota   -993 hata   -7  rota 10727 mm
     +50 ms SAG      D/C/E/F  93  87  41   4  komut 1000/-800  yon  -1000 rota   -994 hata   -6  rota 10734 mm
     +60 ms SAG      D/C/E/F  95  87  78  58  komut 1000/-800  yon  -1000 rota   -995 hata   -5  rota 10740 mm
     +70 ms SAG      D/C/E/F  93  89  81  88  komut 1000/-800  yon  -1000 rota   -996 hata   -4  rota 10746 mm
     +80 ms SAG      D/C/E/F 100  92  83  88  komut 1000/-800  yon  -1001 rota   -997 hata   -4  rota 10749 mm
     +91 ms SAG      D/C/E/F  93  91  88  94  komut 1000/-300  yon  -1002 rota   -998 hata   -3  rota 10753 mm
    +102 ms SAG      D/C/E/F 100  95  91  92  komut 1000/-300  yon  -1003 rota  -1000 hata   -3  rota 10758 mm
    +113 ms SAG      D/C/E/F 100  98  92  94  komut 1000/-300  yon  -1004 rota  -1001 hata   -3  rota 10760 mm
    +123 ms SAG      D/C/E/F  98  98  92  88  komut 1000/-300  yon  -1005 rota  -1003 hata   -3  rota 10763 mm
    +133 ms SAG      D/C/E/F  96  99  95  96  komut 1000/-300  yon  -1007 rota  -1005 hata   -2  rota 10770 mm
    +144 ms SAG      D/C/E/F 100 100  95  89  komut 1000/   0  yon  -1009 rota  -1007 hata   -2  rota 10771 mm
    +154 ms SAG      D/C/E/F 100  99  93  88  komut 1000/   0  yon  -1010 rota  -1008 hata   -2  rota 10774 mm
    +164 ms SAG      D/C/E/F  94  95  97  96  komut 1000/   0  yon  -1012 rota  -1010 hata   -1  rota 10780 mm
    +174 ms SAG      D/C/E/F  99  98  96  85  komut 1000/   0  yon  -1014 rota  -1013 hata   -1  rota 10783 mm
    +184 ms SAG      D/C/E/F  99  99  98  88  komut 1000/   0  yon  -1016 rota  -1015 hata   -1  rota 10788 mm
    +196 ms SAG      D/C/E/F  97  96  96  90  komut 1000/   0  yon  -1018 rota  -1017 hata   -1  rota 10791 mm
    +206 ms SAG      D/C/E/F 100  99  99  89  komut 1000/   0  yon  -1020 rota  -1020 hata   -0  rota 10796 mm
    +218 ms SAG      D/C/E/F  91  96  97  87  komut 1000/-105  yon  -1023 rota  -1023 hata   -0  rota 10801 mm
    +229 ms SAG      D/C/E/F  98  96  97  96  komut 1000/-105  yon  -1026 rota  -1025 hata   -0  rota 10805 mm
    +239 ms SAG      D/C/E/F  95  93  94  86  komut 1000/   0  yon  -1028 rota  -1028 hata   -0  rota 10809 mm
    +249 ms SAG      D/C/E/F  91  94  96  93  komut 1000/-300  yon  -1030 rota  -1030 hata   -0  rota 10813 mm
    +260 ms SAG      D/C/E/F  97  94  96  85  komut 1000/-300  yon  -1033 rota  -1033 hata   -0  rota 10817 mm
    +271 ms SAG      D/C/E/F  90  92  96  97  komut 1000/-300  yon  -1036 rota  -1037 hata   +1  rota 10824 mm
    +282 ms SAG      D/C/E/F  95  93  99  87  komut 1000/-300  yon  -1039 rota  -1039 hata   +0  rota 10826 mm
    +294 ms SAG      D/C/E/F  89  90  98  88  komut 1000/-300  yon  -1042 rota  -1040 hata   -1  rota 10831 mm
    +305 ms SAG      D/C/E/F  94  90  94  93  komut 1000/-300  yon  -1044 rota  -1043 hata   -1  rota 10836 mm
    +324 ms SAG      D/C/E/F  93  90  94  88  komut 1000/-300  yon  -1046 rota  -1045 hata   -0  rota 10840 mm
    +334 ms SAG      D/C/E/F  92  87  94  88  komut 1000/   0  yon  -1053 rota  -1053 hata   +0  rota 10852 mm
    +346 ms SAG      D/C/E/F  92  88  94  88  komut 1000/   0  yon  -1057 rota  -1056 hata   -1  rota 10858 mm
    +356 ms SAG      D/C/E/F  95  86  90  90  komut 1000/   0  yon  -1060 rota  -1058 hata   -2  rota 10861 mm
    +366 ms SAG      D/C/E/F  95  86  93  89  komut 1000/   0  yon  -1063 rota  -1061 hata   -2  rota 10866 mm
    +377 ms SAG      D/C/E/F  90  83  92  89  komut 1000/   0  yon  -1066 rota  -1065 hata   -1  rota 10874 mm
    +388 ms SAG      D/C/E/F  95  83  91  87  komut 1000/   0  yon  -1069 rota  -1069 hata   -0  rota 10882 mm
    +399 ms SAG      D/C/E/F  93  84  89  89  komut 1000/   0  yon  -1073 rota  -1072 hata   -0  rota 10890 mm
    +410 ms SAG      D/C/E/F  95  85  86  89  komut 1000/   0  yon  -1076 rota  -1076 hata   -0  rota 10933 mm
    +420 ms SAG      D/C/E/F  93  86  86  89  komut 1000/   0  yon  -1079 rota  -1080 hata   +1  rota 11155 mm
    +430 ms SAG      D/C/E/F  96  85  83  89  komut 1000/-300  yon  -1082 rota  -1083 hata   +1  rota 11192 mm
    +441 ms SAG      D/C/E/F  94  86  82  88  komut 1000/-300  yon  -1085 rota  -1085 hata   +0  rota 11344 mm
    +453 ms SAG      D/C/E/F  96  85  79  88  komut 1000/-300  yon  -1089 rota  -1088 hata   -1  rota 11502 mm
    +464 ms SAG      D/C/E/F  97  85  69  90  komut 1000/-300  yon  -1093 rota  -1092 hata   -1  rota 11514 mm
    +474 ms SAG      D/C/E/F  97  82  73  90  komut 1000/-300  yon  -1096 rota  -1095 hata   -1  rota 11522 mm
    +483 ms SAG      D/C/E/F  95  38  83  91  komut 1000/-300  yon  -1098 rota  -1096 hata   -2  rota 11526 mm
    +494 ms SAG_BIT  D/C/E/F  96   0  83  87  komut    0/1000  yon  -1102 rota  -1098 hata   -4  rota 11531 mm
    +504 ms T        D/C/E/F  93  20  83  88  komut  400/1000  yon  -1105 rota  -1100 hata   -4  rota 11534 mm
    +515 ms T        D/C/E/F  94  74  83  87  komut  604/1000  yon  -1108 rota  -1103 hata   -5  rota 11540 mm
    +528 ms T        D/C/E/F  18  85  82  88  komut  357/1000  yon  -1111 rota  -1107 hata   -5  rota 11546 mm
    +542 ms T        D/C/E/F   0  89  85  87  komut   15/1000  yon  -1113 rota  -1110 hata   -4  rota 11552 mm
    +555 ms T        D/C/E/F  24  89  84  88  komut  315/1000  yon  -1115 rota  -1114 hata   -1  rota 11559 mm
    +567 ms T        D/C/E/F  95  90  83  84  komut 1000/ 994  yon  -1116 rota  -1115 hata   -1  rota 11560 mm
    +580 ms T        D/C/E/F  89  88  86  88  komut 1000/ 983  yon  -1116 rota  -1115 hata   -1  rota 11560 mm
    +592 ms T        D/C/E/F 100  91  88  83  komut 1000/ 998  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +604 ms T        D/C/E/F  95  88  87  86  komut 1000/ 943  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +617 ms T        D/C/E/F 100  94  89  85  komut 1000/ 953  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +629 ms T        D/C/E/F  89  92  90  88  komut  992/1000  yon  -1115 rota  -1115 hata   +0  rota 11560 mm
    +642 ms T        D/C/E/F  97  93  92  83  komut  984/1000  yon  -1115 rota  -1115 hata   +0  rota 11560 mm
    +654 ms T        D/C/E/F 100  93  92  87  komut  988/1000  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +666 ms T        D/C/E/F  90  96  92  89  komut  981/1000  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +679 ms T        D/C/E/F  95  96  94  86  komut  990/1000  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +690 ms T        D/C/E/F  95  96  95  88  komut  993/1000  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +703 ms T        D/C/E/F  96  97  95  87  komut  993/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +715 ms T        D/C/E/F  98  95  95  88  komut  992/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +727 ms T        D/C/E/F  95  93  94  90  komut  996/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +739 ms T        D/C/E/F  85  95  95  90  komut  988/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +751 ms T        D/C/E/F  61  96  93  88  komut  748/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +763 ms T        D/C/E/F  61  97  96  90  komut  748/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +773 ms T        D/C/E/F  67  96  98  90  komut  820/1000  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +785 ms T        D/C/E/F  96  95  97  90  komut 1000/ 989  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +798 ms T        D/C/E/F 100  95  94  91  komut 1000/ 982  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +810 ms T        D/C/E/F  96  94  94  88  komut 1000/ 978  yon  -1115 rota  -1115 hata   -1  rota 11560 mm
    +822 ms T        D/C/E/F 100  94  90  88  komut 1000/ 977  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +835 ms T        D/C/E/F  99  90  91  89  komut 1000/ 976  yon  -1115 rota  -1115 hata   -0  rota 11560 mm
    +847 ms T        D/C/E/F  98  90  90  90  komut 1000/ 980  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +859 ms T        D/C/E/F  98  89  92  89  komut 1000/ 988  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +869 ms T        D/C/E/F  97  89  92  89  komut 1000/ 996  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +881 ms T        D/C/E/F  98  87  88  89  komut  996/1000  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +893 ms T        D/C/E/F  98  83  87  90  komut  996/1000  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +905 ms T        D/C/E/F  97  85  85  89  komut  995/1000  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +918 ms T        D/C/E/F  97  85  83  88  komut  997/1000  yon  -1114 rota  -1115 hata   +0  rota 11560 mm
    +931 ms T        D/C/E/F  97  83  83  87  komut  998/1000  yon  -1114 rota  -1114 hata   +0  rota 11560 mm
    +943 ms T        D/C/E/F  98  84  83  89  komut  999/1000  yon  -1114 rota  -1114 hata   +0  rota 11560 mm
    +956 ms T        D/C/E/F  97  85  84  90  komut  997/1000  yon  -1114 rota  -1114 hata   +0  rota 11560 mm
    +969 ms T        D/C/E/F  95  83  85  90  komut  995/1000  yon  -1114 rota  -1114 hata   +0  rota 11560 mm
    +981 ms T        D/C/E/F  94  82  84  89  komut 1000/ 999  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
    +991 ms T        D/C/E/F  95  82  84  88  komut  994/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1003 ms T        D/C/E/F  93  83  84  90  komut  993/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1015 ms T        D/C/E/F  95  85  84  90  komut  985/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1026 ms T        D/C/E/F  97  86  85  91  komut  990/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1038 ms T        D/C/E/F  95  87  84  89  komut  988/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1050 ms T        D/C/E/F  95  89  84  88  komut 1000/ 998  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1061 ms T        D/C/E/F  94  90  87  89  komut 1000/ 993  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1072 ms T        D/C/E/F  93  91  88  90  komut 1000/ 991  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1084 ms T        D/C/E/F  94  92  88  92  komut 1000/ 997  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1097 ms T        D/C/E/F  95  93  87  90  komut 1000/ 979  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1110 ms T        D/C/E/F  95  96  91  91  komut 1000/ 985  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1121 ms T        D/C/E/F  95  97  93  93  komut  977/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1141 ms T        D/C/E/F  97  99  96  91  komut  992/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1154 ms T        D/C/E/F  96  98  97  91  komut  996/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1166 ms T        D/C/E/F  97 100  98  89  komut  991/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1176 ms T        D/C/E/F  98  99  97  90  komut  990/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1188 ms T        D/C/E/F  97  99  95  91  komut  992/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1199 ms T        D/C/E/F  98  99  96  90  komut  995/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1209 ms T        D/C/E/F  97  99  98  89  komut  992/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1221 ms T        D/C/E/F  99 100  98  90  komut  992/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1232 ms T        D/C/E/F  99  99  97  91  komut  999/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1244 ms T        D/C/E/F  96  96  97  92  komut 1000/ 995  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1256 ms T        D/C/E/F  70  94  95  91  komut  856/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1265 ms SOL_BAS  D/C/E/F  11  93  98  89  komut -800/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1275 ms SOL      D/C/E/F   1  92  95  89  komut -800/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1286 ms SOL      D/C/E/F  51  81  96  88  komut -800/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1297 ms SOL      D/C/E/F  93  26  93  89  komut -800/1000  yon  -1115 rota  -1114 hata   -1  rota 11560 mm
   +1307 ms SOL      D/C/E/F  95   0  90  90  komut -800/1000  yon  -1115 rota  -1114 hata   -0  rota 11560 mm
   +1318 ms SOL      D/C/E/F  95  29  46  87  komut    0/1000  yon  -1114 rota  -1114 hata   +0  rota 11560 mm
   +1328 ms SOL      D/C/E/F  94  79   0  38  komut    0/1000  yon  -1113 rota  -1115 hata   +1  rota 11560 mm
   +1339 ms SOL      D/C/E/F  98  86  13   0  komut    0/1000  yon  -1113 rota  -1114 hata   +2  rota 11560 mm
   +1350 ms SOL      D/C/E/F  97  86  87  19  komut    0/1000  yon  -1111 rota  -1114 hata   +3  rota 11560 mm
   +1360 ms SOL      D/C/E/F 100  85  90  78  komut    0/1000  yon  -1110 rota  -1114 hata   +5  rota 11560 mm
   +1370 ms SOL      D/C/E/F  96  86  89  90  komut    0/1000  yon  -1108 rota  -1114 hata   +6  rota 11560 mm
   +1381 ms SOL      D/C/E/F  95  83  88  90  komut    0/1000  yon  -1107 rota  -1114 hata   +8  rota 11560 mm
   +1392 ms SOL      D/C/E/F 100  86  88  88  komut    0/1000  yon  -1105 rota  -1114 hata   +9  rota 11560 mm
   +1405 ms SOL      D/C/E/F  95  83  89  90  komut    0/1000  yon  -1103 rota  -1114 hata  +11  rota 11560 mm
   +1417 ms SOL      D/C/E/F 100  84  87  91  komut    0/1000  yon  -1101 rota  -1114 hata  +14  rota 11560 mm
   +1427 ms SOL      D/C/E/F  96  88  87  93  komut    0/1000  yon  -1098 rota  -1114 hata  +16  rota 11560 mm
   +1437 ms SOL      D/C/E/F 100  86  86  88  komut    0/1000  yon  -1096 rota  -1114 hata  +18  rota 11560 mm
   +1447 ms SOL      D/C/E/F 100  89  88  92  komut    0/1000  yon  -1094 rota  -1115 hata  +21  rota 11560 mm
   +1458 ms SOL      D/C/E/F  93  84  85  90  komut    0/1000  yon  -1092 rota  -1113 hata  +22  rota 11560 mm
   +1469 ms SOL      D/C/E/F 100  90  86  88  komut    0/1000  yon  -1089 rota  -1117 hata  +28  rota 11563 mm
   +1480 ms SOL      D/C/E/F  95  88  86  92  komut    0/1000  yon  -1087 rota  -1118 hata  +31  rota 11566 mm
   +1491 ms SOL      D/C/E/F 100  90  86  89  komut    0/1000  yon  -1084 rota  -1118 hata  +34  rota 11568 mm
   +1502 ms SOL      D/C/E/F  95  89  85  88  komut    0/1000  yon  -1081  (ROTADAN KOPUK)
   +1512 ms SOL      D/C/E/F 100  92  86  88  komut    0/1000  yon  -1079  (ROTADAN KOPUK)
   +1522 ms SOL      D/C/E/F 100  94  87  91  komut    0/1000  yon  -1076  (ROTADAN KOPUK)
   +1534 ms SOL      D/C/E/F  96  90  86  88  komut    0/1000  yon  -1074  (ROTADAN KOPUK)
   +1545 ms SOL      D/C/E/F 100  95  90  87  komut    0/1000  yon  -1071  (ROTADAN KOPUK)
   +1557 ms SOL      D/C/E/F 100  95  88  88  komut    0/1000  yon  -1068  (ROTADAN KOPUK)
   +1568 ms SOL      D/C/E/F 100  97  90  90  komut    0/1000  yon  -1066  (ROTADAN KOPUK)
   +1580 ms SOL      D/C/E/F  97  95  89  90  komut    0/1000  yon  -1063  (ROTADAN KOPUK)
   +1592 ms SOL      D/C/E/F 100  99  91  89  komut    0/1000  yon  -1060  (ROTADAN KOPUK)
   +1603 ms SOL      D/C/E/F  98  97  91  90  komut    0/1000  yon  -1057  (ROTADAN KOPUK)
   +1616 ms SOL      D/C/E/F 100  99  94  87  komut    0/1000  yon  -1054  (ROTADAN KOPUK)
   +1626 ms SOL      D/C/E/F  97  99  95  89  komut    0/1000  yon  -1051  (ROTADAN KOPUK)
   +1636 ms SOL      D/C/E/F 100  97  95  89  komut    0/1000  yon  -1048  (ROTADAN KOPUK)
   +1646 ms SOL      D/C/E/F  95  95  95  88  komut    0/1000  yon  -1045  (ROTADAN KOPUK)
   +1656 ms SOL      D/C/E/F 100  96  95  88  komut    0/1000  yon  -1042  (ROTADAN KOPUK)
   +1668 ms SOL      D/C/E/F  95  94  96  90  komut    0/1000  yon  -1039  (ROTADAN KOPUK)
   +1678 ms SOL      D/C/E/F 100  95  96  89  komut    0/1000  yon  -1036  (ROTADAN KOPUK)
   +1691 ms SOL      D/C/E/F  98  95  98  91  komut    0/1000  yon  -1033  (ROTADAN KOPUK)
   +1704 ms SOL      D/C/E/F  96  95  97  87  komut    0/1000  yon  -1029  (ROTADAN KOPUK)
   +1715 ms SOL      D/C/E/F  95  94  97  89  komut    0/1000  yon  -1025  (ROTADAN KOPUK)
   +1726 ms SOL      D/C/E/F  95  94  96  91  komut    0/1000  yon  -1022  (ROTADAN KOPUK)
   +1736 ms SOL      D/C/E/F  96  93  97  89  komut    0/1000  yon  -1019  (ROTADAN KOPUK)
   +1747 ms SOL      D/C/E/F  96  92  97  89  komut    0/1000  yon  -1015  (ROTADAN KOPUK)
   +1759 ms SOL      D/C/E/F  96  92  96  90  komut    0/1000  yon  -1012  (ROTADAN KOPUK)
   +1770 ms SOL      D/C/E/F  94  92  98  89  komut    0/1000  yon  -1009  (ROTADAN KOPUK)
   +1781 ms SOL      D/C/E/F  85  91  96  90  komut    0/1000  yon  -1005  (ROTADAN KOPUK)
   +1792 ms SOL      D/C/E/F  28  90  95  89  komut  600/1000  yon  -1002  (ROTADAN KOPUK)
   +1802 ms SOL      D/C/E/F   0  89  93  87  komut  600/1000  yon   -999  (ROTADAN KOPUK)
   +1813 ms SOL      D/C/E/F  24  87  91  87  komut  600/1000  yon   -995  (ROTADAN KOPUK)
   +1823 ms SOL      D/C/E/F  81  85  90  87  komut  600/1000  yon   -992  (ROTADAN KOPUK)
   +1834 ms SOL      D/C/E/F  95  81  89  87  komut  600/1000  yon   -989  (ROTADAN KOPUK)
   +1845 ms SOL      D/C/E/F  96  42  89  88  komut  600/1000  yon   -987  (ROTADAN KOPUK)
   +1847 ms SOL      D/C/E/F  96  42  89  88  komut  600/1000  yon   -987  (ROTADAN KOPUK)
   +1857 ms SOL_BIT  D/C/E/F  95   2  87  90  komut  921/1000  yon   -984  (ROTADAN KOPUK)
   +1869 ms T        D/C/E/F  95   0  88  90  komut  765/1000  yon   -982  (ROTADAN KOPUK)
   +1882 ms T        D/C/E/F  96  58  87  89  komut 1000/ 885  yon   -980  (ROTADAN KOPUK)
   +1895 ms T        D/C/E/F  95  79  84  89  komut 1000/ 777  yon   -978  (ROTADAN KOPUK)
   +1905 ms T        D/C/E/F  96  81  78  84  komut 1000/ 820  yon   -977  (ROTADAN KOPUK)
   +1916 ms T        D/C/E/F  98  85  57  85  komut 1000/ 769  yon   -976  (ROTADAN KOPUK)
   +1929 ms T        D/C/E/F  90  82  47  90  komut 1000/ 762  yon   -976  (ROTADAN KOPUK)
   +1942 ms T        D/C/E/F  66  82  43  86  komut 1000/ 998  yon   -975  (ROTADAN KOPUK)
   +1954 ms T        D/C/E/F  66  83  53  88  komut  942/1000  yon   -975  (ROTADAN KOPUK)
   +1964 ms T        D/C/E/F  65  81  66  88  komut  843/1000  yon   -975  (ROTADAN KOPUK)
   +1986 ms T        D/C/E/F  76  67  84  90  komut  763/1000  yon   -975  (ROTADAN KOPUK)
   +1996 ms T        D/C/E/F  94  40  85  88  komut  752/1000  yon   -975  (ROTADAN KOPUK)
   +2007 ms T        D/C/E/F  92  11  85  89  komut  637/1000  yon   -975  (ROTADAN KOPUK)
   +2018 ms T        D/C/E/F  93  11  84  87  komut  710/1000  yon   -975  (ROTADAN KOPUK)
   +2031 ms T        D/C/E/F  59  43  88  88  komut  582/1000  yon   -975  (ROTADAN KOPUK)
   +2036 ms SOL_BAS  D/C/E/F  15  43  88  88  komut -800/1000  yon   -974  (ROTADAN KOPUK)
   +2046 ms SOL      D/C/E/F   0  78  88  88  komut -800/1000  yon   -974  (ROTADAN KOPUK)
   +2056 ms SOL      D/C/E/F  15  87  87  88  komut -800/1000  yon   -974  (ROTADAN KOPUK)
   +2066 ms SOL      D/C/E/F  52  91  90  93  komut -800/1000  yon   -973  (ROTADAN KOPUK)
   +2078 ms SOL      D/C/E/F  87  93  90  89  komut -800/1000  yon   -972  (ROTADAN KOPUK)
   +2089 ms SOL      D/C/E/F  93  94  94  91  komut -300/1000  yon   -970  (ROTADAN KOPUK)
   +2101 ms SOL      D/C/E/F  96  95  94  90  komut -300/1000  yon   -969  (ROTADAN KOPUK)
   +2112 ms SOL      D/C/E/F  94  95  98  92  komut -300/1000  yon   -967  (ROTADAN KOPUK)
   +2123 ms SOL      D/C/E/F  95  95  96  89  komut -300/1000  yon   -964  (ROTADAN KOPUK)
   +2135 ms SOL      D/C/E/F 100  99  99  90  komut -105/1000  yon   -962  (ROTADAN KOPUK)
   +2146 ms SOL      D/C/E/F  95  97 100  95  komut -105/1000  yon   -960  (ROTADAN KOPUK)
   +2157 ms SOL      D/C/E/F 100  99  99  87  komut    0/1000  yon   -958  (ROTADAN KOPUK)
   +2168 ms SOL      D/C/E/F  97  99 100  95  komut    0/1000  yon   -955  (ROTADAN KOPUK)
   +2180 ms SOL      D/C/E/F  96  98  98  87  komut    0/1000  yon   -953  (ROTADAN KOPUK)
   +2192 ms SOL      D/C/E/F 100 100 100  87  komut    0/1000  yon   -950  (ROTADAN KOPUK)
   +2202 ms SOL      D/C/E/F  97 100 100  91  komut    0/1000  yon   -947  (ROTADAN KOPUK)
   +2214 ms SOL      D/C/E/F  99  98  98  86  komut    0/1000  yon   -944  (ROTADAN KOPUK)
   +2226 ms SOL      D/C/E/F 100  98  98  87  komut    0/1000  yon   -941  (ROTADAN KOPUK)
   +2237 ms SOL      D/C/E/F  87  94  97  88  komut -300/1000  yon   -939  (ROTADAN KOPUK)
   +2248 ms SOL      D/C/E/F  52  96  97  87  komut -300/1000  yon   -935  (ROTADAN KOPUK)
   +2259 ms SOL      D/C/E/F   2  91  97  90  komut -300/1000  yon   -931  (ROTADAN KOPUK)
   +2271 ms SOL      D/C/E/F   6  92  95  86  komut -300/1000  yon   -928  (ROTADAN KOPUK)
   +2282 ms SOL      D/C/E/F  95  89  94  89  komut    0/1000  yon   -924  (ROTADAN KOPUK)
   +2294 ms SOL      D/C/E/F  95  63  92  90  komut    0/1000  yon   -921  (ROTADAN KOPUK)
   +2303 ms SOL      D/C/E/F  95  14  92  90  komut    0/1000  yon   -918  (ROTADAN KOPUK)
   +2315 ms SOL_BIT  D/C/E/F  93   0  90  89  komut 1000/ 180  yon   -914  (ROTADAN KOPUK)
   +2325 ms T        D/C/E/F  91  22  88  83  komut 1000/ 180  yon   -912  (ROTADAN KOPUK)
   +2335 ms T        D/C/E/F  92  61  87  86  komut 1000/ 180  yon   -910  (ROTADAN KOPUK)
   +2346 ms T        D/C/E/F  88  75  83  88  komut 1000/ 922  yon   -909  (ROTADAN KOPUK)
   +2358 ms T        D/C/E/F  87  74  71  88  komut 1000/ 963  yon   -908  (ROTADAN KOPUK)
   +2370 ms T        D/C/E/F  85  75  68  85  komut 1000/ 923  yon   -908  (ROTADAN KOPUK)
   +2382 ms T        D/C/E/F  84  74  66  84  komut 1000/ 876  yon   -908  (ROTADAN KOPUK)
   +2395 ms T        D/C/E/F  87  77  61  85  komut 1000/ 788  yon   -907  (ROTADAN KOPUK)
   +2408 ms T        D/C/E/F  86  75  44  85  komut 1000/ 735  yon   -906  (ROTADAN KOPUK)
   +2420 ms T        D/C/E/F  85  76  44  91  komut 1000/ 747  yon   -905  (ROTADAN KOPUK)
   +2431 ms T        D/C/E/F  86  81  54 100  komut 1000/ 793  yon   -904  (ROTADAN KOPUK)
   +2444 ms T        D/C/E/F  92  82  88 100  komut 1000/ 939  yon   -903  (ROTADAN KOPUK)
   +2456 ms T        D/C/E/F  84  78  80  90  komut 1000/ 874  yon   -902  (ROTADAN KOPUK)
   +2469 ms T        D/C/E/F  71  69  67  75  komut  972/1000  yon   -901  (ROTADAN KOPUK)
   +2482 ms T        D/C/E/F  37  40  51  57  komut  711/1000  yon   -899  (ROTADAN KOPUK)
   +2495 ms SOL_BAS  D/C/E/F  27  32  30  39  komut -800/1000  yon   -898  (ROTADAN KOPUK)
   +2500 ms SOL_BIT  D/C/E/F  27  26  30  39  komut 1000/1000  yon   -898  (ROTADAN KOPUK)
   +2511 ms T        D/C/E/F  16  23  20  33  komut 1000/1000  yon   -897  (ROTADAN KOPUK)
   +2522 ms K        D/C/E/F  11  19  16  26  komut 1000/1000  yon   -896  (ROTADAN KOPUK)
   +2533 ms K        D/C/E/F   8  17  11   6  komut 1000/1000  yon   -896  (ROTADAN KOPUK)
   +2543 ms K        D/C/E/F   6  14   9   0  komut 1000/1000  yon   -896  (ROTADAN KOPUK)
   +2554 ms K        D/C/E/F   4  12   7   0  komut 1000/1000  yon   -896  (ROTADAN KOPUK)
   +2564 ms K        D/C/E/F   3  11   6   0  komut 1000/1000  yon   -897  (ROTADAN KOPUK)
   +2574 ms K        D/C/E/F   1   9   4   0  komut 1000/1000  yon   -898  (ROTADAN KOPUK)
   +2584 ms K        D/C/E/F   0   7   3   0  komut 1000/1000  yon   -900  (ROTADAN KOPUK)
   +2596 ms K        D/C/E/F   0   5   2   0  komut 1000/1000  yon   -902  (ROTADAN KOPUK)
   +2607 ms T        D/C/E/F   0   1   0   0  komut 1000/1000  yon   -904  (ROTADAN KOPUK)
   +2620 ms T        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -906  (ROTADAN KOPUK)
   +2633 ms T        D/C/E/F   0   0   0   0  komut 1000/1000  yon   -909  (ROTADAN KOPUK)
   +2645 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon   -912  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 13 X, 3.3 sn: K algisi yok, donus -, yon degisimi -0 -> duz gecti
- eleman 17 X, 5.8 sn: K algisi yok, donus -, yon degisimi +1 -> duz gecti
- eleman 23 X, 10.2 sn: K algisi yok, donus -, yon degisimi -2 -> duz gecti
- eleman 27 X, 12.4 sn: K algisi VAR, donus [('SOL', 0)], yon degisimi +1 -> ZIKZAKLA gecti (1 donus)

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
11 R90C  -> 12 R90S  |  516 |  785 |  3.2 /  0.8 |  2.6 | 2 |  98% | 1
12 R90S  -> 13 X     |  388 |  468 | 41.5 / 14.5 |  3.8 | 4 |  51% | 2
13 X     -> 14 R90S  |  288 |  789 |  3.3 /  0.9 |  0.0 | 0 | 100% | 0
16 R90S  -> 17 X     |  292 |  742 |  1.8 /  0.7 |  0.0 | 2 |  86% | 1
18 L90S  -> 19 R90S  |  340 |  666 | 10.7 /  2.6 |  4.8 | 0 |  69% | 1
19 R90S  -> 20 R90C  |  540 |  713 | 11.8 /  3.4 |  2.9 | 1 | 100% | 0
22 L90C  -> 23 X     |  452 |  725 |  6.7 /  1.9 | 10.3 | 3 |  96% | 0
23 X     -> 24 R90C  |  280 |  793 |  1.5 /  0.4 |  0.0 | 0 | 100% | 0
27 X     -> 28 R90S  |  344 |  784 |  2.9 /  1.1 |  0.0 | 1 | 100% | 0
29 R45S  -> 30 L90S  |  324 |  749 | 11.9 /  3.5 |  5.1 | 2 | 100% | 0
30 L90S  -> 31 R90S  |  316 |  619 |  7.8 /  1.9 |  0.0 | 0 |  54% | 1
31 R90S  -> 32 L90S  |  316 |  557 | 13.8 /  3.8 |  7.0 | 2 |  48% | 1
32 L90S  -> 33 R45S  |  324 |  708 |  8.7 /  2.2 |  5.0 | 0 |  84% | 1
34 R90S  ->  1 R90S  |  616 |  770 |  4.8 /  1.3 |  4.3 | 2 | 100% | 0
 1 R90S  ->  2 L90S  |  316 |  635 |  8.5 /  2.4 | 10.9 | 1 |  77% | 1
 3 L60S  ->  4 R60S  |  396 |  695 |  8.3 /  2.7 |  9.0 | 2 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.03 | SAG |  -66 |  288 | 11 R90C (+3) | kose | 96/94/97/29
  2.19 | SAG | -102 |  485 | 12 R90S (-67) | kose | 94/80/71/11
  2.86 | SOL |  +30 |  199 | 12 R90S (+200) | TERS | 17/93/89/93
  3.14 | SAG |   -5 |   47 | 13 X (-137) | kavsakta | 91/81/0/10
  3.71 | SAG |  -99 |  471 | 14 R90S (-56) | kose | 93/82/70/14
  4.43 | SAG |  -92 |  462 | 15 R90S (-36) | kose | 100/5/48/22
  5.10 | SAG |  -80 |  413 | 16 R90S (-50) | kose | 81/52/68/22
  5.75 | SOL |   +0 |    5 | 17 X (-142) | kavsakta | 0/55/75/42
  6.15 | SOL |  +97 |  452 | 18 L90S (-37) | kose | 6/57/78/89
  6.91 | SAG | -107 |  510 | 19 R90S (-105) | kose | 97/97/97/27
  8.05 | SAG |  -77 |  363 | 20 R90C (-16) | kose | 94/83/47/13
  8.65 | SAG |  -82 |  379 | 21 R90C (-3) | kose | 100/94/82/8
  9.27 | SOL |  +63 |  284 | 22 L90C (-24) | kose | 0/83/97/94
  9.92 | SOL |   +0 |    5 | 22 L90C (+233) | kose | 2/0/69/68
 10.47 | SAG |  -69 |  302 | 24 R90C (-9) | kose | 95/83/74/1
 11.12 | SAG |  -77 |  349 | 25 R90C (+7) | kose | 95/96/84/3
 11.79 | SAG |  -80 |  376 | 26 R90C (+6) | kose | 96/93/85/6
 12.48 | SOL |   +0 |    5 | 27 X (-31) | kavsakta | 11/56/84/70
 12.92 | SAG | -104 |  489 | 28 R90S (-33) | kose | 94/83/67/20
 13.75 | SAG |  -54 |  311 | 29 R45S (+12) | kose | 95/83/87/14
 14.50 | SOL | +104 |  483 | 30 L90S (-58) | kose | 14/89/71/88
 15.23 | SAG | -109 |  491 | 31 R90S (-136) | kose | 94/86/66/0
 15.94 | SOL |  +60 |  303 | 31 R90S (+229) | TERS | 29/94/90/88
 16.39 | SOL |  +36 |  210 | 32 L90S (+44) | kose | 22/90/86/91
 16.95 | SAG | -136 |  550 | 33 R45S (-89) | kose | 93/93/82/19
 18.25 | SAG |  -96 |  457 | 1 R90S (-49) | kose | 93/71/68/9
 18.96 | SOL |  +94 |  453 | 2 L90S (-83) | kose | 1/21/92/86
 19.77 | SOL |  +51 |  272 | 3 L60S (-38) | kose | 8/59/86/91
 20.56 | SAG |  -60 |  297 | 4 R60S (-26) | kose | 94/83/42/14
 21.17 | SAG | -101 |  454 | 5 R90C (-9) | kose | 96/88/1/2
 22.40 | SOL | +131 |  592 | 7 R90C (+76) | TERS | 11/93/98/89
 23.17 | SOL |  +60 |  279 | - | kopukken | 15/43/88/88
 23.63 | SOL |   +0 |    5 | - | kopukken | 27/32/30/39

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 33 tetik, 9 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.03 | Sağ | 29 | 97 | Yay | sağ alt yuvarlak köşe |
| 2 | 2.19 | Sağ | 11 | 71 | Yay | sağ kare girişi |
| 3 | 2.86 | Sol | 17 | 93 | Yay | sağ kare girişi |
| 4 | 3.14 | Sağ | 10 | 0 | Keskin | sağ kare kavşağı (1. geçiş) |
| 5 | 3.71 | Sağ | 14 | 70 | Yay | sağ kare 1. köşe |
| 6 | 4.43 | Sağ | 22 | 48 | Keskin | sağ kare 2. köşe |
| 7 | 5.10 | Sağ | 22 | 68 | Yay | sağ kare 3. köşe |
| 8 | 5.75 | Sol | 0 | 55 | Yay | sağ kare kavşağı (2. geçiş) |
| 9 | 6.15 | Sol | 6 | 57 | Yay | kare çıkışı |
| 10 | 6.91 | Sağ | 27 | 97 | Yay | alt basamak |
| 11 | 8.05 | Sağ | 13 | 47 | Keskin | sol alt yuvarlak köşe |
| 12 | 8.65 | Sağ | 8 | 82 | Yay | sol alt yuvarlak köşe 2 |
| 13 | 9.27 | Sol | 0 | 83 | Yay | yuvarlak kare girişi |
| 14 | 9.92 | Sol | 2 | 0 | Keskin | yuvarlak kare girişi |
| 15 | 10.47 | Sağ | 1 | 74 | Yay | yuvarlak kare 1. köşe |
| 16 | 11.12 | Sağ | 3 | 84 | Yay | yuvarlak kare 2. köşe |
| 17 | 11.79 | Sağ | 6 | 85 | Yay | yuvarlak kare 3. köşe |
| 18 | 12.48 | Sol | 11 | 56 | Yay | yuvarlak kare kavşağı (2. geçiş) |
| 19 | 12.92 | Sağ | 20 | 67 | Yay | sol kenar köşesi |
| 20 | 13.75 | Sağ | 14 | 87 | Yay | zikzak girişi |
| 21 | 14.50 | Sol | 14 | 89 | Yay | zikzak 1. köşe |
| 22 | 15.23 | Sağ | 0 | 66 | Yay | zikzak 2. köşe |
| 23 | 15.94 | Sol | 29 | 94 | Yay | zikzak 2. köşe |
| 24 | 16.39 | Sol | 22 | 90 | Yay | zikzak 3. köşe |
| 25 | 16.95 | Sağ | 19 | 82 | Yay | zikzak çıkışı |
| 26 | 18.25 | Sağ | 9 | 68 | Yay | üst kenar sonu köşesi |
| 27 | 18.96 | Sol | 1 | 21 | Keskin | iç basamak |
| 28 | 19.77 | Sol | 8 | 59 | Yay | çapraz başlangıcı |
| 29 | 20.56 | Sağ | 14 | 42 | Keskin | çapraz sonu |
| 30 | 21.17 | Sağ | 2 | 1 | Keskin | sağ üst yuvarlak köşe |
| 31 | 22.40 | Sol | 11 | 93 | Yay | kesikli bölümün alt köşesi |
| 32 | 23.17 | Sol | 15 | 43 | Keskin | Konum belirsiz |
| 33 | 23.63 | Sol | 27 | 32 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 0.07 | 0.16 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.07 | 0.17 | Sağ | 35 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 0.95 | 0.98 | Sağ | 58 | üstü veya eşit | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 1.02 | 1.03 | Sağ | 29 | altı | sağ alt yuvarlak köşe | 1.03 sn dönüş başladı (okuma 29), 66° / 288 ms |
| 1.06 | 1.07 | Sağ | 16 | altı | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.22 | 1.23 | Sağ | 36 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 1.27 | 1.27 | Sağ | 37 | üstü veya eşit | S viraj sonu ile sağ kare girişi arası | Yeni dönüş yok |
| 2.19 | 2.19 | Sağ | 11 | altı | sağ kare girişi | 2.19 sn dönüş başladı (okuma 11), 102° / 485 ms, keskin köşe |
| 2.21 | 2.21 | Sağ | 54 | üstü veya eşit | sağ kare girişi | Yeni dönüş yok |
| 2.63 | 2.63 | Sağ | 58 | üstü veya eşit | sağ alt yuvarlak köşe ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 2.83 | 2.86 | Sol | 17 | altı | sağ kare girişi | 2.86 sn dönüş başladı (okuma 17), 30° / 199 ms, keskin köşe |
| 2.97 | 2.99 | Sol | 11 | altı | sağ kare girişi sonrası | Yeni dönüş yok |
| 3.06 | 3.07 | Sağ | 71 | üstü veya eşit | sağ kare girişi ile sağ kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 3.13 | 3.14 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) | 3.14 sn dönüş başladı (okuma 10), 5° / 47 ms |
| 3.16 | 3.17 | Sağ | 10 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.19 | 3.19 | Sol | 36 | üstü veya eşit | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.21 | 3.22 | Sol | 12 | altı | sağ kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 3.71 | 3.71 | Sağ | 14 | altı | sağ kare 1. köşe | 3.71 sn dönüş başladı (okuma 14), 99° / 471 ms, keskin köşe |
| 3.73 | 3.73 | Sağ | 49 | üstü veya eşit | sağ kare 1. köşe | Yeni dönüş yok |
| 4.11 | 4.13 | Sağ | 23 | altı | sağ kare kavşağı (1. geçiş) ile sağ kare 2. köşe arası | Yeni dönüş yok |
| 4.43 | 4.43 | Sağ | 22 | altı | sağ kare 2. köşe | 4.43 sn dönüş başladı (okuma 22), 92° / 462 ms, keskin köşe |
| 4.46 | 4.46 | Sağ | 38 | üstü veya eşit | sağ kare 2. köşe | Yeni dönüş yok |
| 4.81 | 4.81 | Sağ | 49 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 4.84 | 4.84 | Sağ | 47 | üstü veya eşit | sağ kare 1. köşe ile sağ kare 3. köşe arası | Yeni dönüş yok |
| 5.06 | 5.09 | Sol | 65 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.10 | 5.10 | Sağ | 22 | altı | sağ kare 3. köşe | 5.10 sn dönüş başladı (okuma 22), 80° / 413 ms, keskin köşe |
| 5.12 | 5.12 | Sağ | 39 | üstü veya eşit | sağ kare 3. köşe | Yeni dönüş yok |
| 5.42 | 5.43 | Sağ | 23 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.45 | 5.46 | Sağ | 18 | altı | sağ kare 2. köşe ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 5.69 | 5.70 | Sol | 74 | üstü veya eşit | sağ kare 3. köşe sonrası | Yeni dönüş yok |
| 5.75 | 5.75 | Sol | 38 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.75 | 5.76 | Sağ | 42 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 5.77 | 5.77 | Sol | 17 | altı | sağ kare kavşağı (2. geçiş) | Kavşak |
| 6.13 | 6.13 | Sol | 62 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.17 | 6.17 | Sol | 64 | üstü veya eşit | kare çıkışı | Yeni dönüş yok |
| 6.54 | 6.54 | Sol | 11 | altı | sağ kare kavşağı (2. geçiş) ile alt basamak arası | Yeni dönüş yok |
| 6.88 | 6.92 | Sağ | 14 | altı | alt basamak | 6.91 sn dönüş başladı (okuma 27), 107° / 510 ms, keskin köşe |
| 6.96 | 6.97 | Sağ | 17 | altı | alt basamak | Yeni dönüş yok |
| 7.33 | 7.34 | Sağ | 9 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 7.36 | 7.36 | Sağ | 28 | altı | kare çıkışı ile sol alt yuvarlak köşe arası | Yeni dönüş yok |
| 8.04 | 8.05 | Sağ | 13 | altı | sol alt yuvarlak köşe | 8.05 sn dönüş başladı (okuma 13), 77° / 363 ms |
| 8.07 | 8.08 | Sağ | 11 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 8.33 | 8.33 | Sağ | 13 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.36 | 8.37 | Sağ | 26 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 8.64 | 8.65 | Sağ | 8 | altı | sol alt yuvarlak köşe 2 | 8.65 sn dönüş başladı (okuma 8), 82° / 379 ms |
| 8.67 | 8.68 | Sağ | 27 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.95 | 8.96 | Sağ | 12 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 8.97 | 8.99 | Sağ | 10 | altı | sol alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 9.21 | 9.24 | Sol | 55 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.27 | 9.27 | Sol | 38 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 9.30 | 9.31 | Sol | 20 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 9.47 | 9.48 | Sol | 44 | üstü veya eşit | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.51 | 9.52 | Sol | 10 | altı | sol alt yuvarlak köşe 2 ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 9.91 | 9.91 | Sol | 45 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.92 | 9.93 | Sağ | 12 | altı | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.94 | 9.94 | Sol | 53 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 9.95 | 9.95 | Sağ | 57 | üstü veya eşit | yuvarlak kare girişi sonrası | Yeni dönüş yok |
| 10.40 | 10.41 | Sağ | 60 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.46 | 10.46 | Sağ | 36 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 10.49 | 10.49 | Sağ | 45 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.53 | 10.53 | Sol | 70 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 10.73 | 10.74 | Sağ | 34 | altı | yuvarlak kare kavşağı (1. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 11.12 | 11.12 | Sağ | 37 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 11.14 | 11.15 | Sağ | 32 | altı | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.18 | 11.19 | Sol | 66 | üstü veya eşit | yuvarlak kare 1. köşe sonrası | Yeni dönüş yok |
| 11.40 | 11.40 | Sağ | 37 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.42 | 11.42 | Sağ | 48 | üstü veya eşit | yuvarlak kare 1. köşe ile yuvarlak kare 3. köşe arası | Yeni dönüş yok |
| 11.78 | 11.78 | Sağ | 50 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 11.81 | 11.81 | Sağ | 55 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 12.08 | 12.09 | Sağ | 22 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.11 | 12.12 | Sağ | 14 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 12.48 | 12.49 | Sağ | 12 | altı | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.48 | 12.49 | Sol | 11 | altı | yuvarlak kare kavşağı (2. geçiş) | 12.48 sn dönüş başladı (okuma 11), 0° / 5 ms |
| 12.51 | 12.51 | Sağ | 54 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 12.92 | 12.92 | Sağ | 20 | altı | sol kenar köşesi | 12.92 sn dönüş başladı (okuma 20), 104° / 489 ms, keskin köşe |
| 12.94 | 12.94 | Sağ | 37 | üstü veya eşit | sol kenar köşesi | Yeni dönüş yok |
| 13.33 | 13.37 | Sağ | 13 | altı | zikzak girişi | Yeni dönüş yok |
| 13.67 | 13.68 | Sağ | 68 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.74 | 13.75 | Sağ | 14 | altı | zikzak girişi | 13.75 sn dönüş başladı (okuma 14), 54° / 311 ms, keskin köşe |
| 13.77 | 13.86 | Sağ | 11 | altı | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.78 | 13.80 | Sol | 62 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.86 | 13.86 | Sol | 71 | üstü veya eşit | sol kenar köşesi sonrası | Yeni dönüş yok |
| 13.94 | 13.95 | Sağ | 15 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 13.98 | 13.99 | Sağ | 12 | altı | sol kenar köşesi ile zikzak 1. köşe arası | Yeni dönüş yok |
| 14.08 | 14.09 | Sağ | 65 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.18 | 14.20 | Sağ | 63 | üstü veya eşit | zikzak girişi sonrası | Yeni dönüş yok |
| 14.43 | 14.44 | Sol | 59 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.50 | 14.50 | Sol | 14 | altı | zikzak 1. köşe | 14.50 sn dönüş başladı (okuma 14), 104° / 483 ms, keskin köşe |
| 14.53 | 14.53 | Sol | 44 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 14.90 | 14.90 | Sol | 37 | üstü veya eşit | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 14.93 | 14.94 | Sol | 8 | altı | zikzak girişi ile zikzak 2. köşe arası | Yeni dönüş yok |
| 15.23 | 15.23 | Sağ | 40 | üstü veya eşit | zikzak 2. köşe | Yeni dönüş yok |
| 15.25 | 15.25 | Sağ | 28 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 15.65 | 15.66 | Sağ | 9 | altı | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.68 | 15.68 | Sağ | 51 | üstü veya eşit | zikzak 1. köşe ile zikzak 3. köşe arası | Yeni dönüş yok |
| 15.93 | 15.95 | Sol | 8 | altı | zikzak 2. köşe | 15.94 sn dönüş başladı (okuma 29), 60° / 303 ms, keskin köşe |
| 15.99 | 16.01 | Sol | 10 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.07 | 16.07 | Sol | 8 | altı | zikzak 3. köşe | Yeni dönüş yok |
| 16.16 | 16.16 | Sol | 8 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.22 | 16.24 | Sol | 14 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.38 | 16.39 | Sol | 22 | altı | zikzak 3. köşe | 16.39 sn dönüş başladı (okuma 22), 36° / 210 ms, keskin köşe |
| 16.43 | 16.48 | Sol | 8 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.53 | 16.55 | Sol | 8 | altı | zikzak 2. köşe ile zikzak çıkışı arası | Yeni dönüş yok |
| 16.94 | 16.95 | Sağ | 19 | altı | zikzak çıkışı | 16.95 sn dönüş başladı (okuma 19), 136° / 550 ms, keskin köşe |
| 16.98 | 16.99 | Sağ | 36 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 17.43 | 17.43 | Sağ | 38 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 17.46 | 17.46 | Sağ | 42 | üstü veya eşit | zikzak çıkışı sonrası | Yeni dönüş yok |
| 18.21 | 18.22 | Sağ | 69 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.24 | 18.25 | Sağ | 9 | altı | üst kenar sonu köşesi | 18.25 sn dönüş başladı (okuma 9), 96° / 457 ms, keskin köşe |
| 18.27 | 18.27 | Sağ | 38 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 18.65 | 18.66 | Sağ | 19 | altı | sol üst köşe (bitişten önce) ile iç basamak arası | Yeni dönüş yok |
| 18.95 | 18.95 | Sol | 46 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 18.98 | 18.98 | Sol | 50 | üstü veya eşit | iç basamak | Yeni dönüş yok |
| 19.32 | 19.33 | Sol | 8 | altı | üst kenar sonu köşesi ile çapraz başlangıcı arası | Yeni dönüş yok |
| 19.73 | 19.74 | Sağ | 66 | üstü veya eşit | çapraz başlangıcı | Yeni dönüş yok |
| 19.77 | 19.77 | Sol | 8 | altı | çapraz başlangıcı | 19.77 sn dönüş başladı (okuma 8), 51° / 272 ms, keskin köşe |
| 19.80 | 19.81 | Sol | 24 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 19.95 | 19.96 | Sol | 16 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.00 | 20.01 | Sol | 25 | altı | iç basamak ile çapraz sonu arası | Yeni dönüş yok |
| 20.56 | 20.56 | Sağ | 14 | altı | çapraz sonu | 20.56 sn dönüş başladı (okuma 14), 60° / 297 ms, keskin köşe |
| 20.58 | 20.59 | Sağ | 16 | altı | çapraz sonu | Yeni dönüş yok |
| 20.77 | 20.78 | Sağ | 17 | altı | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 20.80 | 20.80 | Sağ | 43 | üstü veya eşit | çapraz başlangıcı ile sağ üst yuvarlak köşe arası | Yeni dönüş yok |
| 21.17 | 21.17 | Sağ | 50 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 21.19 | 21.19 | Sağ | 58 | üstü veya eşit | çapraz sonu ile kesikli bölüm arası | Yeni dönüş yok |
| 21.66 | 21.66 | Sol | 18 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 21.69 | 21.69 | Sol | 24 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 21.88 | 21.90 | Sol | 61 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.39 | 22.40 | Sol | 11 | altı | kesikli bölümün alt köşesi | 22.40 sn dönüş başladı (okuma 11), 131° / 592 ms |
| 22.42 | 22.42 | Sol | 51 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.46 | 22.46 | Sağ | 38 | üstü veya eşit | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.48 | 22.48 | Sağ | 19 | altı | kesikli bölüm ile S viraj 1 arası | Yeni dönüş yok |
| 22.92 | 22.92 | Sol | 28 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.94 | 22.94 | Sol | 24 | altı | Konum belirsiz | Yeni dönüş yok |
| 23.07 | 23.09 | Sol | 65 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 23.16 | 23.17 | Sol | 15 | altı | Konum belirsiz | 23.17 sn dönüş başladı (okuma 15), 60° / 279 ms |
| 23.19 | 23.20 | Sol | 15 | altı | Konum belirsiz | Yeni dönüş yok |
| 23.38 | 23.38 | Sol | 52 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 23.60 | 23.66 | Sol | 8 | altı | Konum belirsiz | 23.63 sn dönüş başladı (okuma 27), 0° / 5 ms |
| 23.61 | 23.65 | Sağ | 26 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
11 R90C 1.0, 12 R90S 2.3, 13 X 3.4, 14 R90S 3.8, 15 R90S 4.5, 16 R90S 5.2, 17 X 5.9, 18 L90S 6.2, 19 R90S 7.1, 20 R90C 8.1, 21 R90C 8.7, 22 L90C 9.3, 23 X 10.2, 24 R90C 10.5, 25 R90C 11.1, 26 R90C 11.8, 27 X 12.5, 28 R90S 13.0, 29 R45S 13.6, 30 L90S 14.6, 31 R90S 15.4, 32 L90S 16.1, 33 R45S 17.1, 34 R90S 17.3, 1 R90S 18.3, 2 L90S 19.1, 3 L60S 19.8, 4 R60S 20.6, 5 R90C 21.2, 6 GAP 21.6, 7 R90C 21.6

Gorseller:
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_kart.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_donusler.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_genel.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_yon.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_olay1.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_olay2.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_olay3.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_olay4.png
- docs/analiz/2026-11-28-kuzeyking-pil-cw-kosu1_olay5.png
