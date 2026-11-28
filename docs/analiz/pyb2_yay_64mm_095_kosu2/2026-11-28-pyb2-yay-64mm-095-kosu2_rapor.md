# Kosu analizi: 2026-11-28-pyb2-yay-64mm-095-kosu2

Kaynak: YOGUN bellek kaydi (1980 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 23.1 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 150 mm, ic +-16, dis +-64. Beyaz 97, siyah 23.
Hizalama: robot ve rota yonu arasinda ortalama 5.7 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +2 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 11376 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 29 (kose 22, duzlukte duzeltme 0, kavsakta 3, ters taraf kipirtisi 0, TERS 1), donuslerde toplam 11.1 sn. Ani teker komut degisimi 87 (3.8/sn).

## Kritik olaylar

### 1. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA  (12.49 - 16.17 sn)
Yer: rota 6728 mm: onceki eleman 31 L90S (372 mm geride), sonraki 29 L45S (340 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 1728 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -35 derece farkli
- geri girdigi yer: rota 8544 mm, eleman 25 L90C'den 80 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 1880 mm ilerledi (robot bir bolumu kestirdi/atladi)
- olaydan once cizgi: -143 ms robotun SOLUNDA 4 mm, -106 ms robotun SOLUNDA 3 mm, -93 ms robotun SOLUNDA 5 mm, -82 ms robotun SOLUNDA 12 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -119 ms SAG      D/C/E/F  92  97  93  96  komut  850/ 272  yon   +194 rota   +192 hata   +1  rota  6708 mm
    -106 ms SAG      D/C/E/F  91  93  89  93  komut  850/ 272  yon   +190 rota   +185 hata   +5  rota  6712 mm
     -93 ms SAG      D/C/E/F  84  89  86  88  komut  850/ 272  yon   +186 rota   +185 hata   +1  rota  6712 mm
     -82 ms SAG      D/C/E/F  86  94  90  92  komut  850/ 272  yon   +183 rota   +185 hata   -1  rota  6712 mm
     -71 ms SAG      D/C/E/F  87  96  92  95  komut  850/ 272  yon   +180 rota   +180 hata   +0  rota  6715 mm
     -59 ms SAG      D/C/E/F  90  96  94  96  komut  850/ 272  yon   +177 rota   +171 hata   +6  rota  6720 mm
     -47 ms SAG      D/C/E/F  90  96  94  95  komut  850/ 272  yon   +174 rota   +170 hata   +3  rota  6720 mm
     -34 ms SAG      D/C/E/F  95 100  96  97  komut  850/ 272  yon   +170 rota   +171 hata   -1  rota  6720 mm
     -22 ms SAG      D/C/E/F  95 100  97 100  komut  850/ 272  yon   +167 rota   +171 hata   -3  rota  6720 mm
     -11 ms SAG      D/C/E/F  91  99  98 100  komut  850/ 272  yon   +164 rota   +164 hata   +0  rota  6724 mm
      +0 ms SAG      D/C/E/F  91  98  94  97  komut  850/ 272  yon   +161 rota   +158 hata   +3  rota  6728 mm
     +11 ms SAG      D/C/E/F  89  99  96  97  komut  850/ 272  yon   +158 rota   +158 hata   +0  rota  6728 mm
     +23 ms SAG      D/C/E/F  68  99  97  98  komut  850/ 272  yon   +155 rota   +158 hata   -3  rota  6728 mm
     +34 ms SAG      D/C/E/F  65  97  95  96  komut  850/ 272  yon   +152 rota   +153 hata   -2  rota  6732 mm
     +46 ms SAG      D/C/E/F  94 100  93  96  komut  850/ 272  yon   +148 rota   +147 hata   +1  rota  6737 mm
     +57 ms SAG      D/C/E/F  97  99  97  98  komut  850/ 272  yon   +146 rota   +144 hata   +2  rota  6741 mm
     +69 ms SAG      D/C/E/F  95  97  95  97  komut  850/ 272  yon   +143 rota   +141 hata   +1  rota  6749 mm
     +81 ms SAG      D/C/E/F  91  94  92  93  komut  850/ 272  yon   +139 rota   +140 hata   -1  rota  6754 mm
     +93 ms SAG      D/C/E/F  92  91  90  90  komut  850/ 272  yon   +136 rota   +139 hata   -3  rota  6758 mm
    +106 ms SAG      D/C/E/F  93  95  94  87  komut  850/ 272  yon   +133 rota   +139 hata   -7  rota  6766 mm
    +118 ms SAG      D/C/E/F  91  96  94  43  komut  850/ 272  yon   +130 rota   +139 hata   -9  rota  6770 mm
    +128 ms SAG      D/C/E/F  90  95  92   0  komut  850/ 272  yon   +127 rota   +139 hata  -11  rota  6774 mm
    +138 ms SAG      D/C/E/F  91  95  92   0  komut  850/ 272  yon   +125 rota   +139 hata  -14  rota  6779 mm
    +150 ms SAG      D/C/E/F  90  95  92  87  komut  850/ 272  yon   +121 rota   +140 hata  -18  rota  6787 mm
    +161 ms SAG      D/C/E/F  90  94  92  91  komut  850/ 272  yon   +118 rota   +139 hata  -21  rota  6791 mm
    +172 ms SAG      D/C/E/F  89  95  92  89  komut  850/ 272  yon   +116 rota   +139 hata  -23  rota  6795 mm
    +183 ms SAG      D/C/E/F  91  93  90  90  komut  850/ 272  yon   +113 rota   +139 hata  -26  rota  6800 mm
    +193 ms SAG      D/C/E/F  92  95  68  93  komut  850/ 272  yon   +111 rota   +139 hata  -29  rota  6805 mm
    +199 ms SAG      D/C/E/F  89  95   8  94  komut  850/ 272  yon   +109 rota   +139 hata  -30  rota  6808 mm
    +226 ms SAG_BIT  D/C/E/F  75  84  92  91  komut -240/ 816  yon   +102 rota   +135 hata  -33  rota  6877 mm
    +238 ms T        D/C/E/F  85  20  94  93  komut -240/ 816  yon    +98  (ROTADAN KOPUK)
    +249 ms T        D/C/E/F  87   0  94  90  komut -240/ 816  yon    +96  (ROTADAN KOPUK)
    +260 ms T        D/C/E/F  90  47  95  91  komut -240/ 816  yon    +94  (ROTADAN KOPUK)
    +272 ms T        D/C/E/F  91  99  97  92  komut  595/ 924  yon    +92  (ROTADAN KOPUK)
    +285 ms T        D/C/E/F  81 100  98  92  komut  767/ 822  yon    +91  (ROTADAN KOPUK)
    +295 ms T        D/C/E/F  46 100 100  91  komut  861/ 798  yon    +91  (ROTADAN KOPUK)
    +308 ms T        D/C/E/F  23 100 100  96  komut  972/ 757  yon    +92  (ROTADAN KOPUK)
    +318 ms T        D/C/E/F  27 100 100  97  komut 1000/ 719  yon    +93  (ROTADAN KOPUK)
    +329 ms T        D/C/E/F  40 100 100  97  komut 1000/ 679  yon    +95  (ROTADAN KOPUK)
    +339 ms T        D/C/E/F  58 100 100  98  komut 1000/ 665  yon    +96  (ROTADAN KOPUK)
    +349 ms T        D/C/E/F  74 100 100 100  komut 1000/ 675  yon    +98  (ROTADAN KOPUK)
    +362 ms T        D/C/E/F  88 100 100 100  komut 1000/ 520  yon   +100  (ROTADAN KOPUK)
    +374 ms T        D/C/E/F  85 100 100 100  komut 1000/ 735  yon   +102  (ROTADAN KOPUK)
    +387 ms T        D/C/E/F  81 100 100  97  komut 1000/ 810  yon   +103  (ROTADAN KOPUK)
    +400 ms T        D/C/E/F  83 100 100  96  komut 1000/ 875  yon   +105  (ROTADAN KOPUK)
    +413 ms T        D/C/E/F  96 100 100  94  komut 1000/ 850  yon   +105  (ROTADAN KOPUK)
    +424 ms T        D/C/E/F  95 100 100  96  komut 1000/ 905  yon   +106  (ROTADAN KOPUK)
    +437 ms T        D/C/E/F  88 100 100  97  komut  991/ 965  yon   +106  (ROTADAN KOPUK)
    +448 ms T        D/C/E/F  82  99  99  97  komut  976/ 980  yon   +106  (ROTADAN KOPUK)
    +458 ms T        D/C/E/F  69  92  98  95  komut  960/ 996  yon   +106  (ROTADAN KOPUK)
    +472 ms SOL_BAS  D/C/E/F  21  90 100 100  komut  272/ 850  yon   +106  (ROTADAN KOPUK)
    +483 ms SOL      D/C/E/F   4  89 100 100  komut  272/ 850  yon   +106 rota    +95 hata  +11  rota  8572 mm
    +495 ms SOL      D/C/E/F   7  85 100  96  komut  272/ 850  yon   +106 rota    +96 hata  +10  rota  8581 mm
    +507 ms SOL      D/C/E/F  29  80  96  92  komut  272/ 850  yon   +105 rota    +97 hata   +8  rota  8587 mm
    +518 ms SOL      D/C/E/F  56  80  91  91  komut  272/ 850  yon   +106 rota    +99 hata   +7  rota  8593 mm
    +528 ms SOL      D/C/E/F  78  77  84  87  komut  272/ 850  yon   +106 rota   +101 hata   +5  rota  8599 mm
    +540 ms SOL      D/C/E/F  87  82  83  81  komut  272/ 850  yon   +106 rota   +104 hata   +2  rota  8606 mm
    +552 ms SOL      D/C/E/F  98  90  88  84  komut  272/ 850  yon   +106 rota   +105 hata   +2  rota  8608 mm
    +564 ms SOL      D/C/E/F 100  93  93  92  komut  272/ 850  yon   +107 rota   +106 hata   +1  rota  8610 mm
    +574 ms SOL      D/C/E/F 100  89  91  89  komut  272/ 850  yon   +108 rota   +109 hata   -1  rota  8616 mm
    +586 ms SOL      D/C/E/F 100  74  95  90  komut  272/ 850  yon   +110 rota   +109 hata   +1  rota  8616 mm
    +598 ms SOL      D/C/E/F 100  89  97  95  komut  272/ 850  yon   +112 rota   +113 hata   -1  rota  8623 mm
    +608 ms SOL      D/C/E/F  92 100  96  93  komut  272/ 850  yon   +114 rota   +113 hata   +1  rota  8624 mm
    +620 ms SOL      D/C/E/F  70 100  93  93  komut  272/ 850  yon   +117 rota   +116 hata   +0  rota  8629 mm
    +633 ms SOL      D/C/E/F  27 100  91  93  komut  272/ 850  yon   +120 rota   +120 hata   -1  rota  8635 mm
    +645 ms SOL      D/C/E/F   0 100 100  88  komut  272/ 850  yon   +123 rota   +125 hata   -2  rota  8644 mm
    +657 ms SOL      D/C/E/F   2 100 100  82  komut  272/ 850  yon   +127 rota   +129 hata   -2  rota  8650 mm
    +668 ms SOL      D/C/E/F  20 100 100  85  komut  272/ 850  yon   +130 rota   +133 hata   -3  rota  8658 mm
    +679 ms SOL      D/C/E/F  53 100 100  69  komut  272/ 850  yon   +133 rota   +136 hata   -2  rota  8663 mm
    +690 ms SOL      D/C/E/F  83 100 100 100  komut  272/ 850  yon   +137 rota   +139 hata   -2  rota  8667 mm
    +702 ms SOL      D/C/E/F  82  97 100 100  komut  272/ 850  yon   +141 rota   +141 hata   -0  rota  8671 mm
    +714 ms SOL      D/C/E/F  81  37 100 100  komut  272/ 850  yon   +145 rota   +145 hata   +0  rota  8678 mm
    +716 ms SOL      D/C/E/F  81  37 100 100  komut  272/ 850  yon   +145 rota   +145 hata   +0  rota  8678 mm
    +727 ms SOL_BIT  D/C/E/F  84   3 100 100  komut  816/-240  yon   +149 rota   +148 hata   +1  rota  8684 mm
    +738 ms T        D/C/E/F  80   0 100 100  komut  816/-240  yon   +153 rota   +152 hata   +1  rota  8689 mm
    +748 ms T        D/C/E/F  81  18  98 100  komut  816/-240  yon   +155 rota   +154 hata   +1  rota  8694 mm
    +759 ms T        D/C/E/F  72  54  86 100  komut  816/-240  yon   +159 rota   +156 hata   +3  rota  8696 mm
    +770 ms T        D/C/E/F  72  82  58 100  komut  816/-240  yon   +162 rota   +156 hata   +6  rota  8696 mm
    +780 ms T        D/C/E/F  74  87  58  99  komut  987/ 532  yon   +163 rota   +156 hata   +7  rota  8696 mm
    +790 ms T        D/C/E/F  74  86  29  95  komut 1000/ 545  yon   +165 rota   +157 hata   +8  rota  8696 mm
    +803 ms T        D/C/E/F  73  84   1  95  komut 1000/ 657  yon   +167 rota   +156 hata  +11  rota  8696 mm
    +816 ms T        D/C/E/F  73  86   4  99  komut  937/ 792  yon   +168 rota   +156 hata  +12  rota  8696 mm
    +830 ms T        D/C/E/F  73  84  19  91  komut  880/ 919  yon   +167 rota   +156 hata  +11  rota  8696 mm
    +843 ms T        D/C/E/F  69  65  36  72  komut  801/1000  yon   +166 rota   +156 hata  +10  rota  8696 mm
    +853 ms T        D/C/E/F  54  55  46  55  komut  719/1000  yon   +164 rota   +156 hata   +9  rota  8696 mm
    +866 ms T        D/C/E/F  54  41  53  56  komut  616/1000  yon   +163 rota   +156 hata   +7  rota  8696 mm
    +876 ms T        D/C/E/F  62  25  59  60  komut  634/1000  yon   +161 rota   +156 hata   +5  rota  8696 mm
    +889 ms T        D/C/E/F  68   5  67  64  komut  605/1000  yon   +160 rota   +156 hata   +4  rota  8696 mm
    +899 ms T        D/C/E/F  66   0  60  62  komut  625/1000  yon   +158 rota   +156 hata   +2  rota  8696 mm
    +909 ms T        D/C/E/F  58   0  54  55  komut  694/1000  yon   +157 rota   +156 hata   +1  rota  8696 mm
    +919 ms T        D/C/E/F  54   6  55  50  komut  672/1000  yon   +156 rota   +156 hata   +0  rota  8696 mm
    +929 ms T        D/C/E/F  66  56  63  61  komut  864/1000  yon   +155 rota   +156 hata   -1  rota  8696 mm
    +942 ms T        D/C/E/F  70  72  73  73  komut  837/1000  yon   +154 rota   +156 hata   -2  rota  8696 mm
    +955 ms T        D/C/E/F  68  71  74  74  komut  799/1000  yon   +152 rota   +156 hata   -3  rota  8696 mm
    +965 ms T        D/C/E/F  63  65  61  65  komut  792/1000  yon   +152 rota   +156 hata   -4  rota  8696 mm
    +975 ms SOL_BAS  D/C/E/F  12  62  61  58  komut  272/ 850  yon   +150 rota   +156 hata   -5  rota  8696 mm
    +986 ms SOL      D/C/E/F   0  63  67  65  komut  272/ 850  yon   +150 rota   +156 hata   -6  rota  8696 mm
    +999 ms SOL      D/C/E/F   0  68  68  65  komut  272/ 850  yon   +149 rota   +156 hata   -7  rota  8696 mm
   +1009 ms SOL      D/C/E/F   2  67  65  62  komut  272/ 850  yon   +149 rota   +156 hata   -7  rota  8696 mm
   +1020 ms SOL      D/C/E/F  19  73  65  59  komut  272/ 850  yon   +149 rota   +156 hata   -7  rota  8696 mm
   +1031 ms SOL      D/C/E/F  70  95  86  98  komut  272/ 850  yon   +149 rota   +156 hata   -7  rota  8696 mm
   +1043 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +149 rota   +156 hata   -7  rota  8696 mm
   +1054 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +149 rota   +156 hata   -6  rota  8696 mm
   +1065 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +150 rota   +156 hata   -6  rota  8696 mm
   +1077 ms SOL      D/C/E/F 100 100 100  99  komut  272/ 850  yon   +150 rota   +156 hata   -6  rota  8696 mm
   +1089 ms SOL      D/C/E/F 100 100  94  89  komut  272/ 850  yon   +151 rota   +156 hata   -5  rota  8696 mm
   +1100 ms SOL      D/C/E/F  95  96  88  82  komut  272/ 850  yon   +152 rota   +156 hata   -4  rota  8696 mm
   +1111 ms SOL      D/C/E/F  97  96  92  84  komut  272/ 850  yon   +153 rota   +156 hata   -3  rota  8696 mm
   +1124 ms SOL      D/C/E/F 100 100  98  92  komut  272/ 850  yon   +154 rota   +156 hata   -1  rota  8696 mm
   +1134 ms SOL      D/C/E/F 100 100  99  96  komut  272/ 850  yon   +156 rota   +156 hata   +0  rota  8696 mm
   +1146 ms SOL      D/C/E/F 100 100  95  92  komut  272/ 850  yon   +158 rota   +158 hata   +0  rota  8700 mm
   +1157 ms SOL      D/C/E/F  96 100  94  90  komut  272/ 850  yon   +161 rota   +161 hata   -1  rota  8705 mm
   +1169 ms SOL      D/C/E/F  71 100  94  93  komut  272/ 850  yon   +163 rota   +165 hata   -2  rota  8712 mm
   +1180 ms SOL      D/C/E/F  31 100  97  95  komut  272/ 850  yon   +166 rota   +168 hata   -3  rota  8718 mm
   +1205 ms SOL      D/C/E/F   0 100  97  91  komut  272/ 850  yon   +168 rota   +170 hata   -3  rota  8722 mm
   +1218 ms SOL      D/C/E/F  71 100 100  95  komut  272/ 850  yon   +176 rota   +177 hata   -1  rota  8735 mm
   +1228 ms SOL      D/C/E/F 100 100  98  96  komut  272/ 850  yon   +178 rota   +178 hata   -0  rota  8741 mm
   +1239 ms SOL      D/C/E/F  99 100 100  98  komut  272/ 850  yon   +182 rota   +180 hata   +1  rota  8746 mm
   +1250 ms SOL      D/C/E/F  98  98 100 100  komut  272/ 850  yon   +185 rota   +181 hata   +4  rota  8751 mm
   +1255 ms SOL      D/C/E/F  98  34 100 100  komut  272/ 850  yon   +186 rota   +182 hata   +4  rota  8752 mm
   +1267 ms SOL_BIT  D/C/E/F  99   0  96  93  komut  816/-240  yon   +189 rota   +183 hata   +7  rota  8758 mm
   +1278 ms T        D/C/E/F  99   7  94  92  komut  816/-240  yon   +193 rota   +183 hata  +10  rota  8764 mm
   +1288 ms T        D/C/E/F  96  74  86  96  komut  816/-240  yon   +195 rota   +184 hata  +12  rota  8768 mm
   +1299 ms T        D/C/E/F  96 100  24  98  komut  816/-240  yon   +198 rota   +183 hata  +15  rota  8774 mm
   +1310 ms T        D/C/E/F  97 100   0  97  komut  816/-240  yon   +201 rota   +184 hata  +17  rota  8777 mm
   +1322 ms T        D/C/E/F  95  98  10  97  komut 1000/ 520  yon   +203 rota   +184 hata  +19  rota  8780 mm
   +1332 ms T        D/C/E/F  91  97  57  96  komut  994/ 595  yon   +205 rota   +184 hata  +21  rota  8783 mm
   +1345 ms T        D/C/E/F  91  98  88  97  komut  854/ 805  yon   +206 rota   +184 hata  +22  rota  8788 mm
   +1358 ms T        D/C/E/F  96 100  96  97  komut  762/ 967  yon   +206 rota   +183 hata  +22  rota  8793 mm
   +1368 ms T        D/C/E/F  96 100  93  97  komut  660/1000  yon   +205 rota   +183 hata  +22  rota  8800 mm
   +1378 ms T        D/C/E/F  93  97  88  92  komut  575/1000  yon   +204 rota   +183 hata  +21  rota  8805 mm
   +1389 ms T        D/C/E/F  90  95  84  87  komut  750/1000  yon   +202 rota   +183 hata  +19  rota  8811 mm
   +1401 ms T        D/C/E/F  92  95  71  89  komut  534/1000  yon   +200 rota   +183 hata  +17  rota  8816 mm
   +1411 ms T        D/C/E/F  95  96  62  95  komut  605/1000  yon   +199 rota   +183 hata  +16  rota  8821 mm
   +1425 ms T        D/C/E/F  93  95  29  96  komut  719/1000  yon   +197 rota   +184 hata  +13  rota  8831 mm
   +1438 ms T        D/C/E/F  88  91  15  84  komut  959/ 997  yon   +195 rota   +185 hata  +11  rota  8842 mm
   +1448 ms T        D/C/E/F  87  89   6  82  komut  980/ 976  yon   +194 rota   +185 hata   +9  rota  8848 mm
   +1458 ms T        D/C/E/F  86  88   2  85  komut 1000/ 944  yon   +194 rota   +185 hata   +8  rota  8854 mm
   +1472 ms T        D/C/E/F  86  94   2  91  komut 1000/ 919  yon   +193 rota   +185 hata   +7  rota  8863 mm
   +1485 ms T        D/C/E/F  91  95   0  91  komut 1000/ 953  yon   +192 rota   +185 hata   +7  rota  8873 mm
   +1495 ms T        D/C/E/F  91  91   0  86  komut 1000/ 901  yon   +192 rota   +185 hata   +7  rota  8880 mm
   +1505 ms T        D/C/E/F  88  66   0  86  komut 1000/ 954  yon   +191 rota   +185 hata   +7  rota  8888 mm
   +1518 ms T        D/C/E/F  86  53   0  88  komut  992/ 964  yon   +191 rota   +184 hata   +6  rota  8897 mm
   +1529 ms T        D/C/E/F  89  67   0  88  komut  989/ 967  yon   +190 rota   +184 hata   +6  rota  8904 mm
   +1541 ms T        D/C/E/F  92  94   0  86  komut 1000/ 847  yon   +190 rota   +184 hata   +6  rota  8911 mm
   +1551 ms T        D/C/E/F  89  85   0  88  komut 1000/ 941  yon   +190 rota   +184 hata   +6  rota  8918 mm
   +1564 ms T        D/C/E/F  63  25   0  88  komut  944/1000  yon   +189 rota   +184 hata   +5  rota  8929 mm
   +1569 ms SOL_BAS  D/C/E/F   5   0   0  95  komut  170/ 850  yon   +189 rota   +184 hata   +5  rota  8932 mm
   +1581 ms SOL      D/C/E/F   8  54 100 100  komut    0/ 850  yon   +189 rota   +184 hata   +5  rota  8941 mm
   +1593 ms SOL      D/C/E/F  89 100 100 100  komut    0/ 850  yon   +188 rota   +184 hata   +4  rota  8949 mm
   +1605 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 850  yon   +188 rota   +184 hata   +4  rota  8954 mm
   +1618 ms SOL      D/C/E/F 100 100  96  96  komut  170/ 850  yon   +188 rota   +184 hata   +4  rota  8963 mm
   +1630 ms SOL      D/C/E/F 100 100 100  99  komut  170/ 850  yon   +188 rota   +184 hata   +4  rota  8967 mm
   +1641 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +188 rota   +184 hata   +4  rota  8972 mm
   +1652 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +189 rota   +184 hata   +5  rota  8980 mm
   +1664 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +190 rota   +184 hata   +6  rota  8985 mm
   +1677 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +192 rota   +184 hata   +8  rota  8992 mm
   +1689 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +194 rota   +184 hata  +10  rota  9000 mm
   +1701 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +198 rota   +184 hata  +14  rota  9008 mm
   +1712 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +201 rota   +184 hata  +17  rota  9016 mm
   +1723 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +204 rota   +184 hata  +20  rota  9022 mm
   +1734 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +208 rota   +184 hata  +24  rota  9028 mm
   +1746 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +212 rota   +184 hata  +28  rota  9034 mm
   +1758 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +217 rota   +185 hata  +32  rota  9034 mm
   +1769 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +221 rota   +189 hata  +32  rota  9008 mm
   +1782 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +226  (ROTADAN KOPUK)
   +1793 ms SOL      D/C/E/F  84  90  91  78  komut  170/ 850  yon   +230  (ROTADAN KOPUK)
   +1805 ms SOL      D/C/E/F  81  88  80  76  komut  170/ 850  yon   +235  (ROTADAN KOPUK)
   +1816 ms SOL      D/C/E/F  83  95  88  82  komut  170/ 850  yon   +239  (ROTADAN KOPUK)
   +1828 ms SOL      D/C/E/F  98 100 100 100  komut  170/ 850  yon   +243  (ROTADAN KOPUK)
   +1839 ms SOL      D/C/E/F  77 100 100 100  komut  170/ 850  yon   +247  (ROTADAN KOPUK)
   +1851 ms SOL      D/C/E/F   7 100 100  90  komut  170/ 850  yon   +251  (ROTADAN KOPUK)
   +1864 ms SOL      D/C/E/F   1  89  87  84  komut  170/ 850  yon   +255  (ROTADAN KOPUK)
   +1876 ms SOL      D/C/E/F  46  95  92  89  komut  170/ 850  yon   +259  (ROTADAN KOPUK)
   +1889 ms SOL      D/C/E/F 100 100 100  94  komut  170/ 850  yon   +263  (ROTADAN KOPUK)
   +1901 ms SOL      D/C/E/F 100  98 100  97  komut  170/ 850  yon   +267  (ROTADAN KOPUK)
   +1913 ms SOL      D/C/E/F  95  51  96  93  komut  170/ 850  yon   +270  (ROTADAN KOPUK)
   +1915 ms SOL      D/C/E/F  95  51  96  93  komut  170/ 850  yon   +270  (ROTADAN KOPUK)
   +1927 ms SOL_BIT  D/C/E/F  94   2  99  92  komut  816/-240  yon   +275  (ROTADAN KOPUK)
   +1937 ms T        D/C/E/F  98  19 100  96  komut  816/-240  yon   +278  (ROTADAN KOPUK)
   +1949 ms T        D/C/E/F  98  97 100 100  komut  816/-240  yon   +281  (ROTADAN KOPUK)
   +1961 ms T        D/C/E/F  95 100   2  95  komut  816/-240  yon   +285  (ROTADAN KOPUK)
   +1972 ms T        D/C/E/F  90 100   8  98  komut  816/-240  yon   +287  (ROTADAN KOPUK)
   +1982 ms T        D/C/E/F  97 100  66 100  komut 1000/ 520  yon   +290  (ROTADAN KOPUK)
   +1995 ms T        D/C/E/F  96 100 100 100  komut  926/ 663  yon   +291  (ROTADAN KOPUK)
   +2008 ms T        D/C/E/F  96 100 100 100  komut  848/ 811  yon   +292  (ROTADAN KOPUK)
   +2020 ms T        D/C/E/F  94 100 100 100  komut  768/ 961  yon   +292  (ROTADAN KOPUK)
   +2032 ms T        D/C/E/F  94 100  99 100  komut  633/1000  yon   +291  (ROTADAN KOPUK)
   +2042 ms T        D/C/E/F  94 100  97  98  komut  556/1000  yon   +290  (ROTADAN KOPUK)
   +2055 ms T        D/C/E/F  91 100  95  95  komut  546/1000  yon   +288  (ROTADAN KOPUK)
   +2065 ms T        D/C/E/F  90  99  92  98  komut  520/1000  yon   +287  (ROTADAN KOPUK)
   +2078 ms T        D/C/E/F  93 100  78 100  komut  596/1000  yon   +285  (ROTADAN KOPUK)
   +2091 ms T        D/C/E/F  95 100  35  98  komut  801/1000  yon   +283  (ROTADAN KOPUK)
   +2104 ms T        D/C/E/F  92  99  20  89  komut  918/1000  yon   +282  (ROTADAN KOPUK)
   +2117 ms T        D/C/E/F  91  97  10  87  komut 1000/ 917  yon   +281  (ROTADAN KOPUK)
   +2130 ms T        D/C/E/F  90  98   4  91  komut 1000/ 899  yon   +281  (ROTADAN KOPUK)
   +2140 ms T        D/C/E/F  90  99   4  92  komut 1000/ 869  yon   +280  (ROTADAN KOPUK)
   +2153 ms T        D/C/E/F  94  94   4  92  komut 1000/ 859  yon   +280  (ROTADAN KOPUK)
   +2163 ms T        D/C/E/F  93  77   4  93  komut 1000/ 903  yon   +280  (ROTADAN KOPUK)
   +2176 ms T        D/C/E/F  90  71   5  90  komut 1000/ 888  yon   +280  (ROTADAN KOPUK)
   +2198 ms T        D/C/E/F  92  83   8  49  komut 1000/ 863  yon   +280  (ROTADAN KOPUK)
   +2205 ms SAG_BAS  D/C/E/F  92  83   8   1  komut  850/ 170  yon   +279  (ROTADAN KOPUK)
   +2216 ms SAG_BIT  D/C/E/F  21   0   0   2  komut  912/ 912  yon   +279  (ROTADAN KOPUK)
   +2227 ms T        D/C/E/F   0  13   2  56  komut  958/ 998  yon   +279  (ROTADAN KOPUK)
   +2237 ms T        D/C/E/F  38  82  13  90  komut 1000/ 899  yon   +279  (ROTADAN KOPUK)
   +2250 ms T        D/C/E/F  94 100  11  93  komut 1000/ 895  yon   +278 rota   +274 hata   +4  rota  7485 mm
   +2263 ms T        D/C/E/F  94 100   9  97  komut  984/ 972  yon   +277 rota   +274 hata   +3  rota  7496 mm
   +2276 ms T        D/C/E/F  94 100   2  94  komut  980/ 976  yon   +277 rota   +274 hata   +3  rota  7503 mm
   +2290 ms T        D/C/E/F  96 100   1  97  komut  988/ 968  yon   +276 rota   +274 hata   +2  rota  7516 mm
   +2303 ms T        D/C/E/F 100 100   0  98  komut  986/ 970  yon   +275 rota   +274 hata   +1  rota  7530 mm
   +2316 ms T        D/C/E/F  98 100   0  96  komut 1000/ 953  yon   +275 rota   +274 hata   +1  rota  7539 mm
   +2326 ms T        D/C/E/F  94  97   1  91  komut 1000/ 936  yon   +274 rota   +274 hata   +0  rota  7547 mm
   +2338 ms T        D/C/E/F  92  98   6  91  komut 1000/ 935  yon   +274 rota   +274 hata   -0  rota  7561 mm
   +2348 ms T        D/C/E/F  98 100  12  96  komut 1000/ 938  yon   +273 rota   +274 hata   -1  rota  7569 mm
   +2361 ms T        D/C/E/F 100 100  22  97  komut 1000/ 952  yon   +273 rota   +274 hata   -1  rota  7577 mm
   +2374 ms T        D/C/E/F 100 100  35  97  komut  999/ 957  yon   +272 rota   +274 hata   -1  rota  7590 mm
   +2385 ms T        D/C/E/F  93 100  42  95  komut  993/ 963  yon   +272 rota   +274 hata   -2  rota  7598 mm
   +2395 ms T        D/C/E/F  96  99  49  92  komut  993/ 963  yon   +272 rota   +274 hata   -2  rota  7606 mm
   +2405 ms T        D/C/E/F  98 100  59  93  komut  983/ 973  yon   +272 rota   +274 hata   -2  rota  7615 mm
   +2416 ms T        D/C/E/F 100 100  70 100  komut  959/ 997  yon   +271 rota   +274 hata   -2  rota  7626 mm
   +2426 ms T        D/C/E/F  98 100  79 100  komut  946/1000  yon   +271 rota   +274 hata   -3  rota  7633 mm
   +2436 ms T        D/C/E/F  95 100  83  99  komut  954/1000  yon   +271 rota   +274 hata   -3  rota  7642 mm
   +2449 ms T        D/C/E/F  95 100  86 100  komut  957/ 999  yon   +271 rota   +274 hata   -3  rota  7655 mm
   +2462 ms T        D/C/E/F 100 100 100 100  komut  909/1000  yon   +270 rota   +274 hata   -4  rota  7666 mm
   +2475 ms T        D/C/E/F 100 100 100 100  komut  951/1000  yon   +270 rota   +274 hata   -4  rota  7677 mm
   +2485 ms T        D/C/E/F 100 100 100  98  komut  915/1000  yon   +270 rota   +274 hata   -4  rota  7687 mm
   +2498 ms T        D/C/E/F 100 100 100 100  komut  961/ 995  yon   +270 rota   +274 hata   -4  rota  7701 mm
   +2511 ms T        D/C/E/F 100  80 100 100  komut  908/1000  yon   +270 rota   +274 hata   -4  rota  7710 mm
   +2525 ms T        D/C/E/F  90  60  89  81  komut  937/1000  yon   +270 rota   +274 hata   -4  rota  7725 mm
   +2536 ms T        D/C/E/F  82  50  83  84  komut  926/1000  yon   +270 rota   +274 hata   -4  rota  7734 mm
   +2549 ms T        D/C/E/F 100  55 100  97  komut  919/1000  yon   +270 rota   +274 hata   -4  rota  7748 mm
   +2562 ms T        D/C/E/F 100  42 100 100  komut  901/1000  yon   +270 rota   +274 hata   -4  rota  7759 mm
   +2575 ms T        D/C/E/F  90  29  96  91  komut  871/1000  yon   +270 rota   +274 hata   -4  rota  7771 mm
   +2588 ms T        D/C/E/F  91  23  97  89  komut  905/1000  yon   +270 rota   +274 hata   -4  rota  7785 mm
   +2598 ms T        D/C/E/F 100  18 100  96  komut  877/1000  yon   +270 rota   +274 hata   -4  rota  7794 mm
   +2610 ms T        D/C/E/F 100   4 100 100  komut  887/1000  yon   +270 rota   +274 hata   -4  rota  7804 mm
   +2623 ms T        D/C/E/F 100   0 100  97  komut  874/1000  yon   +271 rota   +274 hata   -3  rota  7817 mm
   +2637 ms T        D/C/E/F  94   0  90  94  komut  938/1000  yon   +271 rota   +274 hata   -3  rota  7826 mm
   +2650 ms T        D/C/E/F 100  59  71 100  komut 1000/ 857  yon   +272 rota   +274 hata   -2  rota  7840 mm
   +2663 ms T        D/C/E/F 100 100  76 100  komut 1000/ 731  yon   +272 rota   +274 hata   -2  rota  7854 mm
   +2676 ms T        D/C/E/F  76 100  87 100  komut 1000/ 845  yon   +273 rota   +274 hata   -1  rota  7864 mm
   +2681 ms SOL_BAS  D/C/E/F   0 100  87 100  komut  272/ 850  yon   +273 rota   +274 hata   -1  rota  7869 mm
   +2693 ms SOL      D/C/E/F  22 100 100 100  komut  272/ 850  yon   +274 rota   +274 hata   -0  rota  7882 mm
   +2705 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +274 rota   +274 hata   +0  rota  7891 mm
   +2718 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +274 rota   +274 hata   +1  rota  7903 mm
   +2731 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +275 rota   +274 hata   +1  rota  7911 mm
   +2741 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +275 rota   +274 hata   +2  rota  7923 mm
   +2751 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +276 rota   +274 hata   +2  rota  7930 mm
   +2763 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +277 rota   +275 hata   +2  rota  7938 mm
   +2776 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +278 rota   +276 hata   +2  rota  7947 mm
   +2789 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +279 rota   +278 hata   +1  rota  7954 mm
   +2802 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +282 rota   +282 hata   -0  rota  7965 mm
   +2812 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +284 rota   +285 hata   -1  rota  7972 mm
   +2824 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +287 rota   +288 hata   -1  rota  7977 mm
   +2835 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +290 rota   +292 hata   -2  rota  7984 mm
   +2847 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +293 rota   +297 hata   -4  rota  7994 mm
   +2858 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +297 rota   +301 hata   -4  rota  8000 mm
   +2869 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +300 rota   +304 hata   -3  rota  8005 mm
   +2879 ms SOL      D/C/E/F 100 100 100 100  komut  272/ 850  yon   +304 rota   +307 hata   -3  rota  8012 mm
   +2892 ms SOL      D/C/E/F 100 100  77  95  komut  272/ 850  yon   +308 rota   +311 hata   -3  rota  8019 mm
   +2904 ms SOL      D/C/E/F  84  81  59  54  komut  272/ 850  yon   +313 rota   +315 hata   -2  rota  8025 mm
   +2916 ms SOL      D/C/E/F  78  78  62  40  komut  272/ 850  yon   +317 rota   +318 hata   -2  rota  8032 mm
   +2928 ms SOL      D/C/E/F  80  85  90  35  komut  272/ 850  yon   +321 rota   +321 hata   -1  rota  8037 mm
   +2940 ms SOL      D/C/E/F 100  97  99  37  komut  272/ 850  yon   +325 rota   +325 hata   -1  rota  8043 mm
   +2951 ms SOL      D/C/E/F 100 100  96  51  komut  272/ 850  yon   +328 rota   +329 hata   -1  rota  8051 mm
   +2964 ms SOL      D/C/E/F  90  87  86  86  komut  272/ 850  yon   +332 rota   +332 hata   +0  rota  8055 mm
   +2976 ms SOL      D/C/E/F  83  84  82  88  komut  272/ 850  yon   +336 rota   +336 hata   -0  rota  8062 mm
   +2988 ms SOL      D/C/E/F  91  90  90  90  komut  272/ 850  yon   +339 rota   +339 hata   -0  rota  8067 mm
   +2998 ms SOL      D/C/E/F  93  94  91  90  komut  272/ 850  yon   +342 rota   +342 hata   +0  rota  8071 mm
   +3008 ms SOL      D/C/E/F  89  94  89  90  komut  272/ 850  yon   +344 rota   +344 hata   +0  rota  8076 mm
   +3020 ms SOL      D/C/E/F  86  92  89  93  komut  272/ 850  yon   +348 rota   +347 hata   +1  rota  8080 mm
   +3033 ms SOL      D/C/E/F  87  95  89  90  komut  272/ 850  yon   +351 rota   +350 hata   +0  rota  8087 mm
   +3043 ms SOL      D/C/E/F  51  96  91  90  komut  272/ 850  yon   +353 rota   +353 hata   +0  rota  8091 mm
   +3056 ms SOL      D/C/E/F   6  96  94  93  komut  272/ 850  yon   +356 rota   +355 hata   +1  rota  8098 mm
   +3067 ms SOL      D/C/E/F   2  97  96  95  komut  272/ 850  yon   +359 rota   +357 hata   +2  rota  8102 mm
   +3079 ms SOL      D/C/E/F  39  93  92  86  komut  272/ 850  yon   +362 rota   +360 hata   +2  rota  8140 mm
   +3089 ms SOL      D/C/E/F  81  93  85  80  komut  272/ 850  yon   +364 rota   +363 hata   +1  rota  8188 mm
   +3102 ms SOL      D/C/E/F  91  93  88  88  komut  272/ 850  yon   +367 rota   +365 hata   +2  rota  8260 mm
   +3115 ms SOL      D/C/E/F  98 100 100  99  komut  272/ 850  yon   +371 rota   +367 hata   +4  rota  8300 mm
   +3126 ms SOL      D/C/E/F 100  96  98  93  komut  272/ 850  yon   +374 rota   +368 hata   +5  rota  8305 mm
   +3132 ms SOL      D/C/E/F 100  39  98  93  komut  272/ 850  yon   +375 rota   +369 hata   +6  rota  8307 mm
   +3144 ms SOL_BIT  D/C/E/F  94   0  93  92  komut  816/-240  yon   +378 rota   +371 hata   +7  rota  8312 mm
   +3155 ms T        D/C/E/F  96  21  97  97  komut  816/-240  yon   +381 rota   +374 hata   +7  rota  8319 mm
   +3165 ms T        D/C/E/F 100  87  96  96  komut  816/-240  yon   +383 rota   +376 hata   +7  rota  8323 mm
   +3185 ms T        D/C/E/F  90  97   0  93  komut  816/-240  yon   +388 rota   +378 hata   +9  rota  8328 mm
   +3197 ms T        D/C/E/F  85  93  19  92  komut  993/ 526  yon   +390 rota   +379 hata  +11  rota  8328 mm
   +3210 ms T        D/C/E/F  85  93  68  93  komut  874/ 715  yon   +392 rota   +379 hata  +13  rota  8328 mm
   +3222 ms T        D/C/E/F  94 100  95  97  komut  833/ 826  yon   +392 rota   +379 hata  +13  rota  8328 mm
   +3232 ms T        D/C/E/F  92 100  96 100  komut  767/ 962  yon   +392 rota   +379 hata  +13  rota  8328 mm
   +3245 ms T        D/C/E/F  92 100  92  98  komut  641/1000  yon   +391 rota   +379 hata  +13  rota  8328 mm
   +3258 ms T        D/C/E/F  93  97  88  88  komut  538/1000  yon   +390 rota   +379 hata  +11  rota  8328 mm
   +3268 ms T        D/C/E/F  92  98  88  92  komut  520/1000  yon   +388 rota   +379 hata  +10  rota  8328 mm
   +3281 ms T        D/C/E/F  95 100  93  96  komut  520/1000  yon   +386 rota   +379 hata   +8  rota  8328 mm
   +3291 ms T        D/C/E/F  99 100  86 100  komut  522/1000  yon   +385 rota   +378 hata   +7  rota  8328 mm
   +3301 ms T        D/C/E/F  99 100  68  96  komut  632/1000  yon   +383 rota   +379 hata   +5  rota  8328 mm
   +3314 ms T        D/C/E/F  96  98  55  85  komut  896/1000  yon   +382 rota   +379 hata   +3  rota  8328 mm
   +3325 ms T        D/C/E/F  96  98  47  84  komut  956/1000  yon   +381 rota   +379 hata   +2  rota  8328 mm
   +3338 ms T        D/C/E/F  92  99  43  87  komut  987/ 969  yon   +380 rota   +379 hata   +1  rota  8328 mm
   +3351 ms T        D/C/E/F  90  97  44  88  komut  988/ 968  yon   +379 rota   +379 hata   +1  rota  8328 mm
   +3364 ms T        D/C/E/F  93  96  45  88  komut 1000/ 939  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3377 ms T        D/C/E/F  94  99  45  91  komut 1000/ 905  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3390 ms T        D/C/E/F  94  98  42  93  komut 1000/ 867  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3403 ms T        D/C/E/F  94  99  38  93  komut 1000/ 863  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3413 ms T        D/C/E/F  93  95  29  94  komut 1000/ 829  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3426 ms T        D/C/E/F  92 100   1  93  komut 1000/ 802  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3438 ms T        D/C/E/F  96 100   0  95  komut 1000/ 817  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3451 ms T        D/C/E/F  98 100   5  97  komut 1000/ 885  yon   +378 rota   +379 hata   -0  rota  8328 mm
   +3464 ms T        D/C/E/F  95  58  49  94  komut  860/1000  yon   +378 rota   +379 hata   -1  rota  8328 mm
   +3477 ms T        D/C/E/F  90   1  94  92  komut  530/1000  yon   +378 rota   +379 hata   -1  rota  8328 mm
   +3490 ms T        D/C/E/F  70  11 100  99  komut  714/1000  yon   +377 rota   +379 hata   -2  rota  8328 mm
   +3496 ms SOL_BAS  D/C/E/F   0  89 100  99  komut  272/ 850  yon   +377 rota   +379 hata   -2  rota  8328 mm
   +3507 ms SOL      D/C/E/F   6 100 100  74  komut  272/ 850  yon   +376 rota   +379 hata   -2  rota  8328 mm
   +3518 ms SOL      D/C/E/F  88 100  75  94  komut  272/ 850  yon   +376 rota   +379 hata   -3  rota  8328 mm
   +3530 ms SOL      D/C/E/F 100  85  85  92  komut  272/ 850  yon   +375 rota   +379 hata   -3  rota  8328 mm
   +3542 ms SOL      D/C/E/F  70 100  93  92  komut  272/ 850  yon   +375 rota   +379 hata   -3  rota  8328 mm
   +3554 ms SOL      D/C/E/F  97 100  95  92  komut  272/ 850  yon   +375 rota   +379 hata   -3  rota  8328 mm
   +3565 ms SOL      D/C/E/F  99 100  97  94  komut  272/ 850  yon   +376 rota   +379 hata   -3  rota  8328 mm
   +3576 ms SOL      D/C/E/F 100 100  99  95  komut  272/ 850  yon   +376 rota   +378 hata   -2  rota  8328 mm
   +3589 ms SOL      D/C/E/F 100 100  99  94  komut  272/ 850  yon   +377 rota   +378 hata   -1  rota  8328 mm
   +3600 ms SOL      D/C/E/F 100 100  98  92  komut  272/ 850  yon   +379 rota   +379 hata   +0  rota  8328 mm
   +3610 ms SOL      D/C/E/F 100 100 100  92  komut  272/ 850  yon   +381 rota   +379 hata   +2  rota  8330 mm
   +3622 ms SOL      D/C/E/F 100 100 100  97  komut  272/ 850  yon   +384 rota   +384 hata   +0  rota  8337 mm
   +3633 ms SOL      D/C/E/F 100 100 100  99  komut  272/ 850  yon   +386 rota   +388 hata   -2  rota  8345 mm
   +3646 ms SOL      D/C/E/F 100 100 100  97  komut  272/ 850  yon   +390 rota   +393 hata   -3  rota  8353 mm
   +3658 ms SOL      D/C/E/F 100 100 100  90  komut  272/ 850  yon   +394 rota   +397 hata   -3  rota  8360 mm
   +3668 ms SOL      D/C/E/F  97 100  97  87  komut  272/ 850  yon   +397 rota   +400 hata   -3  rota  8365 mm
   +3678 ms SOL      D/C/E/F  93 100  94  84  komut  272/ 850  yon   +400 rota   +403 hata   -3  rota  8371 mm
   +3690 ms SOL      D/C/E/F  97 100  98  88  komut  272/ 850  yon   +403 rota   +407 hata   -3  rota  8377 mm
   +3702 ms SOL      D/C/E/F 100 100  99  90  komut  272/ 850  yon   +408 rota   +410 hata   -2  rota  8382 mm
   +3714 ms SOL      D/C/E/F 100 100  98  90  komut  272/ 850  yon   +411 rota   +414 hata   -2  rota  8389 mm
   +3727 ms SOL      D/C/E/F  99 100 100  94  komut  272/ 850  yon   +415 rota   +418 hata   -2  rota  8396 mm
```

### 2. TERS_DONUS + ROTADAN_KOPMA  (20.93 - 23.10 sn)
Yer: rota 11035 mm: onceki eleman 19 L90S (179 mm geride), sonraki 18 R90S (161 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan -98 derece farkli
- robot SAG dondu (-44 derece, 259 ms); burada beklenen eleman 19 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 91/94/87/28
- olaydan once cizgi: -55 ms robotun SAGINDA 10 mm, -45 ms robotun SAGINDA 14 mm, -34 ms robotun SAGINDA 46 mm, -20 ms robotun SAGINDA 41 mm, -10 ms robotun SAGINDA 37 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -111 ms T        D/C/E/F  86  91  83  83  komut  889/1000  yon   +745 rota   +724 hata  +20  rota 10959 mm
    -101 ms T        D/C/E/F  85  94  84  88  komut  911/1000  yon   +744 rota   +724 hata  +20  rota 10965 mm
     -91 ms T        D/C/E/F  89  94  90  92  komut  807/1000  yon   +743 rota   +724 hata  +19  rota 10972 mm
     -78 ms T        D/C/E/F  95  96  87  89  komut  905/1000  yon   +743 rota   +724 hata  +18  rota 10981 mm
     -65 ms T        D/C/E/F  89  92  83  81  komut  963/ 993  yon   +742 rota   +724 hata  +18  rota 10990 mm
     -55 ms T        D/C/E/F  87  91  83  82  komut  968/ 988  yon   +742 rota   +724 hata  +18  rota 10995 mm
     -45 ms T        D/C/E/F  90  95  87  85  komut  986/ 970  yon   +742 rota   +724 hata  +18  rota 11002 mm
     -34 ms T        D/C/E/F  99  99  90  85  komut  989/ 967  yon   +742 rota   +724 hata  +18  rota 11011 mm
     -20 ms T        D/C/E/F  95  97  91  81  komut  990/ 966  yon   +742 rota   +724 hata  +18  rota 11019 mm
     -10 ms T        D/C/E/F  91  95  88  63  komut  997/ 959  yon   +742 rota   +724 hata  +18  rota 11026 mm
      +0 ms SAG_BAS  D/C/E/F  91  94  87  28  komut  850/ 272  yon   +742 rota   +724 hata  +18  rota 11035 mm
     +12 ms SAG      D/C/E/F 100 100  95  12  komut  850/ 272  yon   +742 rota   +724 hata  +18  rota 11045 mm
     +25 ms SAG      D/C/E/F 100 100  97   2  komut  850/ 272  yon   +742 rota   +724 hata  +18  rota 11051 mm
     +38 ms SAG      D/C/E/F  95  97  92   0  komut  850/ 272  yon   +742 rota   +724 hata  +18  rota 11060 mm
     +49 ms SAG      D/C/E/F 100 100  94   0  komut  850/ 272  yon   +742 rota   +724 hata  +18  rota 11068 mm
     +59 ms SAG      D/C/E/F 100 100 100   7  komut  850/ 272  yon   +742 rota   +724 hata  +18  rota 11074 mm
     +71 ms SAG      D/C/E/F 100 100 100  26  komut  850/ 272  yon   +741 rota   +724 hata  +17  rota 11083 mm
     +84 ms SAG      D/C/E/F  97 100 100  36  komut  850/ 272  yon   +741 rota   +724 hata  +17  rota 11088 mm
     +96 ms SAG      D/C/E/F  91  97  91  37  komut  850/ 272  yon   +740 rota   +724 hata  +16  rota 11097 mm
    +109 ms SAG      D/C/E/F  95 100  95  33  komut  850/ 272  yon   +738 rota   +724 hata  +14  rota 11103 mm
    +119 ms SAG      D/C/E/F 100 100  99  22  komut  850/ 272  yon   +737 rota   +724 hata  +13  rota 11109 mm
    +130 ms SAG      D/C/E/F 100 100  92   4  komut  850/ 272  yon   +735 rota   +725 hata  +10  rota 11118 mm
    +143 ms SAG      D/C/E/F 100 100  71   8  komut  850/ 272  yon   +732 rota   +724 hata   +8  rota 11124 mm
    +155 ms SAG      D/C/E/F 100 100  69  44  komut  850/ 272  yon   +729 rota   +725 hata   +4  rota 11134 mm
    +168 ms SAG      D/C/E/F 100 100  82  64  komut  850/ 272  yon   +726 rota   +724 hata   +2  rota 11148 mm
    +180 ms SAG      D/C/E/F 100 100 100  29  komut  850/ 272  yon   +723 rota   +725 hata   -2  rota 11184 mm
    +193 ms SAG      D/C/E/F  92  96 100  17  komut  850/ 272  yon   +719 rota   +722 hata   -3  rota 11203 mm
    +203 ms SAG      D/C/E/F  88  95  66  13  komut  850/ 272  yon   +715 rota   +720 hata   -5  rota 11208 mm
    +213 ms SAG      D/C/E/F  93 100  15  14  komut  850/ 272  yon   +713 rota   +716 hata   -3  rota 11214 mm
    +224 ms SAG      D/C/E/F 100 100  30  34  komut  850/ 272  yon   +709 rota   +709 hata   -0  rota 11219 mm
    +237 ms SAG      D/C/E/F 100 100  39  45  komut  850/ 272  yon   +705 rota   +704 hata   +2  rota 11224 mm
    +246 ms SAG      D/C/E/F  92  99  41  56  komut  850/ 272  yon   +703 rota   +704 hata   -1  rota 11224 mm
    +259 ms SAG_BIT  D/C/E/F  89  96  39  73  komut -240/ 816  yon   +699 rota   +695 hata   +4  rota 11229 mm
    +272 ms T        D/C/E/F  94 100  33  95  komut -240/ 816  yon   +695 rota   +690 hata   +5  rota 11232 mm
    +284 ms T        D/C/E/F 100 100  26  97  komut -240/ 816  yon   +691 rota   +690 hata   +1  rota 11232 mm
    +297 ms T        D/C/E/F  99 100  18  91  komut -240/ 816  yon   +688 rota   +690 hata   -2  rota 11232 mm
    +309 ms T        D/C/E/F  98 100  14  88  komut  550/ 969  yon   +686 rota   +690 hata   -4  rota 11232 mm
    +323 ms T        D/C/E/F  97 100  24  88  komut  717/ 872  yon   +683 rota   +689 hata   -5  rota 11232 mm
    +337 ms T        D/C/E/F 100 100  44  89  komut  874/ 785  yon   +683 rota   +690 hata   -7  rota 11232 mm
    +347 ms T        D/C/E/F 100 100  69  91  komut  962/ 767  yon   +683 rota   +690 hata   -7  rota 11232 mm
    +360 ms T        D/C/E/F  97 100  96  91  komut 1000/ 699  yon   +684 rota   +690 hata   -6  rota 11232 mm
    +370 ms T        D/C/E/F  95 100  96  69  komut 1000/ 759  yon   +685 rota   +690 hata   -5  rota 11232 mm
    +375 ms SAG_BAS  D/C/E/F  95 100  96  26  komut  850/ 272  yon   +685 rota   +689 hata   -4  rota 11232 mm
    +388 ms SAG      D/C/E/F 100 100  99   0  komut  850/ 272  yon   +687 rota   +690 hata   -3  rota 11232 mm
    +398 ms SAG      D/C/E/F 100 100 100   2  komut  850/ 272  yon   +688 rota   +690 hata   -2  rota 11232 mm
    +409 ms SAG      D/C/E/F 100 100 100  47  komut  850/ 272  yon   +690 rota   +690 hata   -0  rota 11232 mm
    +419 ms SAG      D/C/E/F  95 100  99  90  komut  850/ 272  yon   +691 rota   +690 hata   +1  rota 11232 mm
    +431 ms SAG      D/C/E/F  90 100  97  94  komut  850/ 272  yon   +692 rota   +690 hata   +2  rota 11232 mm
    +444 ms SAG      D/C/E/F  89 100  97  93  komut  850/ 272  yon   +692 rota   +690 hata   +2  rota 11232 mm
    +456 ms SAG      D/C/E/F  94 100  98  93  komut  850/ 272  yon   +693 rota   +690 hata   +3  rota 11232 mm
    +468 ms SAG      D/C/E/F  94 100 100  97  komut  850/ 272  yon   +693 rota   +690 hata   +3  rota 11232 mm
    +494 ms SAG      D/C/E/F  93 100 100  98  komut  850/ 272  yon   +692 rota   +690 hata   +2  rota 11232 mm
    +507 ms SAG      D/C/E/F  90 100 100  97  komut  850/ 272  yon   +690 rota   +690 hata   -0  rota 11232 mm
    +519 ms SAG      D/C/E/F  92 100 100 100  komut  850/ 272  yon   +688 rota   +690 hata   -2  rota 11232 mm
    +529 ms SAG      D/C/E/F  92 100 100  97  komut  850/ 272  yon   +687 rota   +690 hata   -3  rota 11232 mm
    +541 ms SAG      D/C/E/F  92 100  99  95  komut  850/ 272  yon   +685 rota   +685 hata   -0  rota 11235 mm
    +554 ms SAG      D/C/E/F  93 100 100  99  komut  850/ 272  yon   +682 rota   +677 hata   +5  rota 11239 mm
    +564 ms SAG      D/C/E/F  95 100 100 100  komut  850/ 272  yon   +680 rota   +676 hata   +4  rota 11240 mm
    +575 ms SAG      D/C/E/F  97 100 100  97  komut  850/ 272  yon   +678 rota   +675 hata   +2  rota 11240 mm
    +587 ms SAG      D/C/E/F  92 100  99  96  komut  850/ 272  yon   +675 rota   +675 hata   -1  rota 11240 mm
    +597 ms SAG      D/C/E/F  92 100 100  97  komut  850/ 272  yon   +672 rota   +675 hata   -3  rota 11240 mm
    +609 ms SAG      D/C/E/F  93 100  98  97  komut  850/ 272  yon   +669 rota   +675 hata   -6  rota 11240 mm
    +619 ms SAG      D/C/E/F  93 100  97  97  komut  850/ 272  yon   +667 rota   +668 hata   -1  rota 11244 mm
    +631 ms SAG      D/C/E/F  93 100  98  97  komut  850/ 272  yon   +664 rota   +662 hata   +2  rota 11248 mm
    +644 ms SAG      D/C/E/F  95 100  99  97  komut  850/ 272  yon   +660 rota   +661 hata   -1  rota 11248 mm
    +656 ms SAG      D/C/E/F  96 100 100  84  komut  850/ 272  yon   +657 rota   +661 hata   -5  rota 11248 mm
    +667 ms SAG      D/C/E/F  94 100 100   0  komut  850/ 272  yon   +654 rota   +656 hata   -2  rota 11252 mm
    +679 ms SAG      D/C/E/F  99 100 100   5  komut  850/ 272  yon   +650 rota   +649 hata   +1  rota 11256 mm
    +689 ms SAG      D/C/E/F 100 100 100  51  komut  850/ 272  yon   +648 rota   +649 hata   -1  rota 11256 mm
    +701 ms SAG      D/C/E/F  97 100 100  96  komut  850/ 272  yon   +645 rota   +648 hata   -3  rota 11257 mm
    +712 ms SAG      D/C/E/F  90 100  94  95  komut  850/ 272  yon   +642 rota   +641 hata   +1  rota 11264 mm
    +725 ms SAG      D/C/E/F  90  96  94  91  komut  850/ 272  yon   +638 rota   +638 hata   +0  rota 11268 mm
    +737 ms SAG      D/C/E/F  99 100  88  95  komut  850/ 272  yon   +635 rota   +636 hata   -1  rota 11275 mm
    +743 ms SAG      D/C/E/F  99 100  39  98  komut  850/ 272  yon   +634 rota   +636 hata   -2  rota 11277 mm
    +753 ms SAG_BIT  D/C/E/F 100 100   0  97  komut -240/ 816  yon   +631 rota   +635 hata   -3  rota 11281 mm
    +766 ms T        D/C/E/F  92 100   4  94  komut -240/ 816  yon   +628 rota   +635 hata   -6  rota 11287 mm
    +778 ms T        D/C/E/F  91  97  53  93  komut -240/ 816  yon   +625 rota   +634 hata   -8  rota 11290 mm
    +790 ms T        D/C/E/F  95  93  97  94  komut -240/ 816  yon   +623 rota   +634 hata  -11  rota 11295 mm
    +800 ms T        D/C/E/F  98  50 100  94  komut -240/ 816  yon   +621 rota   +634 hata  -13  rota 11298 mm
    +812 ms T        D/C/E/F  75   0  98  92  komut  537/ 982  yon   +619 rota   +633 hata  -14  rota 11300 mm
    +826 ms T        D/C/E/F  27  12  91  85  komut  679/ 910  yon   +618 rota   +634 hata  -16  rota 11303 mm
    +839 ms T        D/C/E/F   0  30  91  89  komut  813/ 846  yon   +618 rota   +634 hata  -16  rota 11309 mm
    +852 ms T        D/C/E/F   1  19 100  94  komut  901/ 828  yon   +619 rota   +634 hata  -15  rota 11317 mm
    +863 ms T        D/C/E/F  20   0  96  92  komut  945/ 854  yon   +620 rota   +634 hata  -14  rota 11323 mm
    +873 ms T        D/C/E/F  48   0  75  87  komut 1000/ 831  yon   +622 rota   +634 hata  -12  rota 11330 mm
    +886 ms T        D/C/E/F  90   0  30  85  komut 1000/ 685  yon   +624 rota   +634 hata  -10  rota 11337 mm
    +896 ms T        D/C/E/F  99   0   0  66  komut 1000/ 568  yon   +626 rota   +634 hata   -8  rota 11342 mm
    +901 ms SAG_BAS  D/C/E/F  99  17   0  12  komut  850/ 170  yon   +627 rota   +634 hata   -8  rota 11345 mm
    +913 ms SAG      D/C/E/F 100  60  26   0  komut  850/   0  yon   +629 rota   +634 hata   -5  rota 11355 mm
    +926 ms SAG      D/C/E/F  88  86  70  24  komut  850/   0  yon   +631 rota   +634 hata   -3  rota 11362 mm
    +938 ms SAG      D/C/E/F  85  89  76  88  komut  850/ 170  yon   +633 rota   +634 hata   -2  rota 11368 mm
    +950 ms SAG      D/C/E/F  86  93  59  89  komut  850/ 170  yon   +634 rota   +634 hata   -0  rota 11373 mm
    +960 ms SAG      D/C/E/F  89  94  45  89  komut  850/ 170  yon   +635 rota   +634 hata   +0  rota 11376 mm
    +972 ms SAG      D/C/E/F  91  95  36  91  komut  850/ 170  yon   +635 rota   +635 hata   +1  rota 11382 mm
    +985 ms SAG      D/C/E/F  90  95  29  83  komut  850/ 170  yon   +635 rota   +635 hata   +1  rota 11385 mm
    +997 ms SAG      D/C/E/F  91  93  41  73  komut  850/ 170  yon   +635 rota   +635 hata   +0  rota 11390 mm
   +1007 ms SAG      D/C/E/F  90  93  56  82  komut  850/ 170  yon   +634 rota   +635 hata   -0  rota 11395 mm
   +1020 ms SAG      D/C/E/F  91  95  81  90  komut  850/ 170  yon   +632 rota   +635 hata   -2  rota 11401 mm
   +1032 ms SAG      D/C/E/F  91  83  88  88  komut  850/ 170  yon   +630 rota   +634 hata   -4  rota 11405 mm
   +1044 ms SAG      D/C/E/F  89  38  85  87  komut  850/ 170  yon   +627 rota   +634 hata   -7  rota 11411 mm
   +1054 ms SAG      D/C/E/F  87   0  78  88  komut  850/ 170  yon   +625 rota   +634 hata   -9  rota 11416 mm
   +1064 ms SAG      D/C/E/F  86  10  76  91  komut  850/ 170  yon   +623 rota   +635 hata  -12  rota 11420 mm
   +1075 ms SAG      D/C/E/F  88  66  78  91  komut  850/ 170  yon   +619 rota   +634 hata  -15  rota 11425 mm
   +1087 ms SAG      D/C/E/F  89  91  82  89  komut  850/ 170  yon   +616 rota   +635 hata  -19  rota 11431 mm
   +1099 ms SAG      D/C/E/F  74  92  88  93  komut  850/ 170  yon   +612 rota   +634 hata  -22  rota 11435 mm
   +1112 ms SAG      D/C/E/F  12  93  90  94  komut  850/ 170  yon   +608 rota   +635 hata  -27  rota 11441 mm
   +1125 ms SAG      D/C/E/F  83  93  90  95  komut  850/ 170  yon   +604 rota   +633 hata  -29  rota 11444 mm
   +1137 ms SAG      D/C/E/F  86  92  90  94  komut  850/ 170  yon   +600 rota   +633 hata  -33  rota 11448 mm
   +1150 ms SAG      D/C/E/F  87  94  90  93  komut  850/ 170  yon   +596 rota   +629 hata  -33  rota 11448 mm
   +1162 ms SAG      D/C/E/F  89  95  91  92  komut  850/ 170  yon   +592  (ROTADAN KOPUK)
   +1175 ms SAG      D/C/E/F  91  94  92  93  komut  850/ 170  yon   +588  (ROTADAN KOPUK)
   +1187 ms SAG      D/C/E/F  94  95  91  71  komut  850/ 170  yon   +584  (ROTADAN KOPUK)
   +1197 ms SAG      D/C/E/F  96  98  91  23  komut  850/ 170  yon   +581  (ROTADAN KOPUK)
   +1210 ms SAG      D/C/E/F  98  99  93   0  komut  850/ 170  yon   +578  (ROTADAN KOPUK)
   +1223 ms SAG      D/C/E/F  97 100  95  35  komut  850/ 170  yon   +574  (ROTADAN KOPUK)
   +1235 ms SAG      D/C/E/F  92  97  94  81  komut  850/ 170  yon   +571  (ROTADAN KOPUK)
   +1246 ms SAG      D/C/E/F  90  94  91  92  komut  850/ 170  yon   +567  (ROTADAN KOPUK)
   +1256 ms SAG      D/C/E/F  91  95  90  91  komut  850/ 170  yon   +565  (ROTADAN KOPUK)
   +1268 ms SAG      D/C/E/F  99 100  93  98  komut  850/ 170  yon   +561  (ROTADAN KOPUK)
   +1280 ms SAG      D/C/E/F  97 100  23  99  komut  850/ 170  yon   +558  (ROTADAN KOPUK)
   +1282 ms SAG      D/C/E/F  97 100  23  99  komut  850/ 170  yon   +558  (ROTADAN KOPUK)
   +1294 ms SAG_BIT  D/C/E/F  89  93   0  88  komut -240/ 816  yon   +554  (ROTADAN KOPUK)
   +1304 ms T        D/C/E/F  89  95   5  88  komut -240/ 816  yon   +551  (ROTADAN KOPUK)
   +1315 ms T        D/C/E/F  94  99  61  93  komut -240/ 816  yon   +548  (ROTADAN KOPUK)
   +1326 ms T        D/C/E/F 100  77 100 100  komut -240/ 816  yon   +545  (ROTADAN KOPUK)
   +1339 ms T        D/C/E/F 100  11  97 100  komut -240/ 816  yon   +542  (ROTADAN KOPUK)
   +1351 ms T        D/C/E/F  91   0  85  80  komut  465/1000  yon   +540  (ROTADAN KOPUK)
   +1361 ms T        D/C/E/F  88  17  81  80  komut  600/ 989  yon   +538  (ROTADAN KOPUK)
   +1374 ms T        D/C/E/F  97  89  89  89  komut  746/ 913  yon   +537  (ROTADAN KOPUK)
   +1387 ms T        D/C/E/F 100 100 100  97  komut  929/ 800  yon   +536  (ROTADAN KOPUK)
   +1397 ms T        D/C/E/F 100  93  93  96  komut  994/ 805  yon   +537  (ROTADAN KOPUK)
   +1407 ms T        D/C/E/F  92  78  85  88  komut 1000/ 738  yon   +537  (ROTADAN KOPUK)
   +1417 ms T        D/C/E/F  91  62  84  84  komut 1000/ 869  yon   +538  (ROTADAN KOPUK)
   +1430 ms T        D/C/E/F  91  47  89  89  komut 1000/ 746  yon   +539  (ROTADAN KOPUK)
   +1451 ms T        D/C/E/F  99   0  98  96  komut 1000/ 883  yon   +542  (ROTADAN KOPUK)
   +1461 ms T        D/C/E/F  91   0  93  91  komut 1000/ 809  yon   +543  (ROTADAN KOPUK)
   +1474 ms T        D/C/E/F  87   0  87  88  komut  986/ 970  yon   +544  (ROTADAN KOPUK)
   +1487 ms T        D/C/E/F  90   0  93  93  komut 1000/ 909  yon   +546  (ROTADAN KOPUK)
   +1497 ms T        D/C/E/F 100   8  96  95  komut 1000/ 909  yon   +546  (ROTADAN KOPUK)
   +1507 ms T        D/C/E/F  95  21  94  93  komut 1000/ 914  yon   +547  (ROTADAN KOPUK)
   +1521 ms T        D/C/E/F  85  45  86  84  komut 1000/ 922  yon   +548  (ROTADAN KOPUK)
   +1534 ms T        D/C/E/F  83  60  85  87  komut 1000/ 935  yon   +549  (ROTADAN KOPUK)
   +1547 ms T        D/C/E/F  99  83  94  93  komut 1000/ 837  yon   +550  (ROTADAN KOPUK)
   +1557 ms T        D/C/E/F 100 100 100 100  komut 1000/ 845  yon   +550  (ROTADAN KOPUK)
   +1570 ms T        D/C/E/F  95  93  93  94  komut 1000/ 845  yon   +551  (ROTADAN KOPUK)
   +1583 ms T        D/C/E/F  85  89  68  86  komut 1000/ 889  yon   +551  (ROTADAN KOPUK)
   +1593 ms T        D/C/E/F  89  91  64  88  komut 1000/ 848  yon   +551  (ROTADAN KOPUK)
   +1607 ms T        D/C/E/F  94  97  58  95  komut 1000/ 898  yon   +552  (ROTADAN KOPUK)
   +1620 ms T        D/C/E/F  90  96  42  91  komut 1000/ 869  yon   +552  (ROTADAN KOPUK)
   +1633 ms T        D/C/E/F  89  95  35  89  komut 1000/ 892  yon   +552  (ROTADAN KOPUK)
   +1646 ms T        D/C/E/F  93  97  33  94  komut 1000/ 914  yon   +552  (ROTADAN KOPUK)
   +1656 ms T        D/C/E/F  98 100  31  97  komut 1000/ 906  yon   +551  (ROTADAN KOPUK)
   +1666 ms T        D/C/E/F  93 100  27  93  komut 1000/ 924  yon   +551  (ROTADAN KOPUK)
   +1676 ms T        D/C/E/F  93  97  24  88  komut 1000/ 920  yon   +551  (ROTADAN KOPUK)
   +1690 ms T        D/C/E/F  91  97  23  93  komut 1000/ 925  yon   +551  (ROTADAN KOPUK)
   +1703 ms T        D/C/E/F  98 100  24  97  komut 1000/ 914  yon   +550  (ROTADAN KOPUK)
   +1716 ms T        D/C/E/F  96  97  23  96  komut 1000/ 913  yon   +550  (ROTADAN KOPUK)
   +1726 ms T        D/C/E/F  94  97  24  93  komut 1000/ 937  yon   +550  (ROTADAN KOPUK)
   +1739 ms T        D/C/E/F  96  99  31  93  komut 1000/ 939  yon   +549  (ROTADAN KOPUK)
   +1751 ms T        D/C/E/F  85  95  38  92  komut 1000/ 929  yon   +549  (ROTADAN KOPUK)
   +1764 ms SOL_BAS  D/C/E/F   9  15  47  89  komut  170/ 850  yon   +549  (ROTADAN KOPUK)
   +1776 ms SOL      D/C/E/F   7  77  92  94  komut    0/ 850  yon   +549  (ROTADAN KOPUK)
   +1786 ms SOL      D/C/E/F  84 100  92  98  komut    0/ 850  yon   +548  (ROTADAN KOPUK)
   +1796 ms SOL      D/C/E/F 100 100 100 100  komut    0/ 850  yon   +548  (ROTADAN KOPUK)
   +1807 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +548  (ROTADAN KOPUK)
   +1819 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +548  (ROTADAN KOPUK)
   +1829 ms SOL      D/C/E/F  95 100  97  97  komut  170/ 850  yon   +548  (ROTADAN KOPUK)
   +1841 ms SOL      D/C/E/F  94 100  95  95  komut  170/ 850  yon   +549  (ROTADAN KOPUK)
   +1854 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +550  (ROTADAN KOPUK)
   +1866 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +551  (ROTADAN KOPUK)
   +1877 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +553  (ROTADAN KOPUK)
   +1890 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +556  (ROTADAN KOPUK)
   +1903 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +560  (ROTADAN KOPUK)
   +1914 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +563  (ROTADAN KOPUK)
   +1925 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +567  (ROTADAN KOPUK)
   +1937 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +570  (ROTADAN KOPUK)
   +1947 ms SOL      D/C/E/F  87  77  66  60  komut  170/ 850  yon   +571  (ROTADAN KOPUK)
   +1960 ms SOL      D/C/E/F  65  57  51  41  komut  170/ 850  yon   +573  (ROTADAN KOPUK)
   +1972 ms SOL      D/C/E/F  96 100  96  64  komut  170/ 850  yon   +574  (ROTADAN KOPUK)
   +1983 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +575  (ROTADAN KOPUK)
   +1993 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +576  (ROTADAN KOPUK)
   +2005 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +577  (ROTADAN KOPUK)
   +2019 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +577  (ROTADAN KOPUK)
   +2031 ms SOL      D/C/E/F 100 100 100 100  komut  170/ 850  yon   +578  (ROTADAN KOPUK)
   +2043 ms SOL      D/C/E/F  71 100 100 100  komut  170/ 850  yon   +580  (ROTADAN KOPUK)
   +2055 ms SOL      D/C/E/F  32  90 100 100  komut  170/ 850  yon   +582  (ROTADAN KOPUK)
   +2068 ms SOL      D/C/E/F   0  52  72  97  komut  170/ 850  yon   +584  (ROTADAN KOPUK)
   +2079 ms SOL      D/C/E/F   0  11  20  51  komut  170/ 850  yon   +586  (ROTADAN KOPUK)
   +2091 ms SOL      D/C/E/F   0   0   8  22  komut  170/ 850  yon   +589  (ROTADAN KOPUK)
   +2102 ms SOL      D/C/E/F   0   0   1   0  komut  170/ 850  yon   +591  (ROTADAN KOPUK)
   +2114 ms SOL      D/C/E/F   0   0   0   0  komut  170/ 850  yon   +594  (ROTADAN KOPUK)
   +2126 ms SOL      D/C/E/F   0   0   0   0  komut  170/ 850  yon   +596  (ROTADAN KOPUK)
   +2138 ms SOL      D/C/E/F   0   0   0   0  komut  170/ 850  yon   +600  (ROTADAN KOPUK)
   +2151 ms SOL      D/C/E/F   0   0   0   0  komut  170/ 850  yon   +602  (ROTADAN KOPUK)
   +2162 ms SOL      D/C/E/F   0   0   0   0  komut  170/ 850  yon   +605  (ROTADAN KOPUK)
   +2170 ms SOL_BIT  D/C/E/F   0   0   0   0  komut    0/   0  yon   +607 rota   +641 hata  -33  rota 11448 mm
```

## Kavsaklar
- eleman 27 X, 14.9 sn: K algisi yok, donus -, yon degisimi -1 -> duz gecti
- eleman 23 X, 14.1 sn: K algisi yok, donus [('SOL', 86), ('SAG', 0), ('SOL', 105), ('SOL', 85), ('SOL', 92), ('SAG', -1)], yon degisimi +354 -> ZIKZAKLA gecti (6 donus)
- eleman 17 X, 21.9 sn: K algisi yok, donus [('SOL', 58)], yon degisimi -28 -> ZIKZAKLA gecti (1 donus)
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  784 | 20.7 /  5.6 |  3.3 | 1 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  789 | 14.3 /  3.6 |  3.4 | 0 | 100% | 0
 4 L60S  ->  3 R60S  |  396 |  704 | 17.1 /  4.5 |  3.7 | 0 |  75% | 1
 2 R90S  ->  1 L90S  |  316 |  562 | 11.4 /  3.9 | 10.6 | 4 |  79% | 1
 1 L90S  -> 34 L90S  |  616 |  805 | 29.6 /  7.3 |  2.0 | 1 | 100% | 0
33 L45S  -> 32 R90S  |  324 |  711 | 14.7 /  3.9 |  5.2 | 1 | 100% | 0
32 R90S  -> 31 L90S  |  316 |  703 |  6.2 /  1.5 |  0.0 | 3 |  91% | 1
31 L90S  -> 30 R90S  |  316 |  603 | 14.4 /  5.3 |  5.4 | 2 |  93% | 1
30 R90S  -> 29 L45S  |  324 |  485 |  8.8 /  3.8 | 20.0 | 1 |   0% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.09 | SOL |  +97 |  427 | 10 L90C (-8) | kose | 10/93/95/96
  2.25 | SAG | -101 |  439 | 9 R90C (-24) | kose | 99/100/69/33
  3.02 | SAG |  -86 |  396 | 8 R90C (+28) | kose | 91/97/88/0
  4.14 | SOL |  +85 |  391 | 7 L90C (+0) | kose | 0/100/95/95
  5.29 | SOL |  +93 |  384 | 5 L90C (-29) | kose | 1/100/96/95
  6.05 | SOL |  +66 |  329 | 4 L60S (-5) | kose | 0/100/97/95
  6.78 | SAG |  -75 |  368 | 3 R60S (-124) | kose | 100/100/96/12
  7.56 | SAG |  -87 |  351 | 2 R90S (+12) | kose | 98/0/0/11
  8.21 | SOL | +115 |  503 | 1 L90S (-99) | kose | 3/94/89/86
  9.46 | SOL | +144 |  521 | 34 L90S (-24) | kose | 0/24/100/99
 10.47 | SAG |  -93 |  362 | 32 R90S (-12) | kose | 96/70/0/0
 11.22 | SOL | +120 |  534 | 31 L90S (-79) | kose | 19/100/100/100
 12.08 | SAG | -148 |  636 | 30 R90S (-81) | kose | 95/100/95/0
 12.96 | SOL |  +43 |  255 | - | kopukken | 21/90/100/100
 13.47 | SOL |  +39 |  292 | 24 L90C (+116) | kose | 12/62/61/58
 14.06 | SOL |  +86 |  358 | 23 X (-96) | kavsakta | 5/0/0/95
 14.70 | SAG |   -0 |   11 | - | kopukken | 92/83/8/1
 15.17 | SOL | +105 |  463 | 26 L90C (-75) | kose | 0/100/87/100
 15.99 | SOL |  +85 |  403 | 25 L90C (+32) | kose | 0/89/100/99
 16.69 | SOL |  +92 |  426 | 24 L90C (+20) | kose | 2/100/100/94
 17.41 | SAG |   -1 |   29 | 23 X (-84) | kavsakta | 89/95/56/21
 17.86 | SAG |  -98 |  450 | 22 R90C (-71) | kose | 100/100/99/27
 18.48 | SOL | +111 |  520 | 21 L90C (-79) | kose | 0/100/100/95
 19.19 | SOL |  +91 |  480 | 20 L90C (-8) | kose | 16/90/82/79
 20.27 | SOL |  +97 |  366 | 19 L90S (-82) | kose | 0/0/100/98
 20.93 | SAG |  -44 |  259 | 19 L90S (+251) | TERS | 91/94/87/28
 21.30 | SAG |  -54 |  378 | 18 R90S (+36) | kose | 95/100/96/26
 21.83 | SAG |  -73 |  393 | 17 X (-123) | kavsakta | 99/17/0/12
 22.69 | SOL |  +58 |  406 | - | kopukken | 9/15/47/89

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 29 tetik, 8 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.09 | Sol | 10 | 93 | Yay | S viraj sonu |
| 2 | 2.25 | Sağ | 33 | 69 | Yay | S viraj 2 |
| 3 | 3.02 | Sağ | 0 | 88 | Yay | S viraj 1 |
| 4 | 4.14 | Sol | 0 | 100 | Yay | kesikli bölümün alt köşesi |
| 5 | 5.29 | Sol | 1 | 100 | Yay | sağ üst yuvarlak köşe |
| 6 | 6.05 | Sol | 0 | 100 | Yay | çapraz sonu |
| 7 | 6.78 | Sağ | 12 | 96 | Yay | çapraz başlangıcı |
| 8 | 7.56 | Sağ | 11 | 0 | Keskin | iç basamak |
| 9 | 8.21 | Sol | 3 | 94 | Yay | üst kenar sonu köşesi |
| 10 | 9.46 | Sol | 0 | 24 | Keskin | sol üst köşe (bitişten önce) |
| 11 | 10.47 | Sağ | 0 | 0 | Keskin | zikzak 3. köşe |
| 12 | 11.22 | Sol | 19 | 100 | Yay | zikzak 2. köşe |
| 13 | 12.08 | Sağ | 0 | 95 | Yay | zikzak 1. köşe |
| 14 | 12.96 | Sol | 21 | 90 | Yay | Konum belirsiz |
| 15 | 13.47 | Sol | 12 | 62 | Yay | yuvarlak kare 1. köşe |
| 16 | 14.06 | Sol | 5 | 0 | Keskin | yuvarlak kare kavşağı (1. geçiş) |
| 17 | 14.70 | Sağ | 1 | 8 | Keskin | Konum belirsiz |
| 18 | 15.17 | Sol | 0 | 100 | Yay | yuvarlak kare 3. köşe |
| 19 | 15.99 | Sol | 0 | 89 | Yay | yuvarlak kare 2. köşe |
| 20 | 16.69 | Sol | 2 | 100 | Yay | yuvarlak kare 1. köşe |
| 21 | 17.41 | Sağ | 21 | 56 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 22 | 17.86 | Sağ | 27 | 99 | Yay | yuvarlak kare girişi |
| 23 | 18.48 | Sol | 0 | 100 | Yay | sol alt yuvarlak köşe 2 |
| 24 | 19.19 | Sol | 16 | 90 | Yay | sol alt yuvarlak köşe |
| 25 | 20.27 | Sol | 0 | 0 | Keskin | alt basamak |
| 26 | 20.93 | Sağ | 28 | 87 | Yay | alt basamak |
| 27 | 21.30 | Sağ | 26 | 96 | Yay | kare çıkışı |
| 28 | 21.83 | Sağ | 12 | 0 | Keskin | sağ kare kavşağı (2. geçiş) |
| 29 | 22.69 | Sol | 9 | 15 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.09 | 1.09 | Sol | 10 | altı | S viraj sonu | 1.09 sn dönüş başladı (okuma 10), 97° / 427 ms |
| 1.12 | 1.12 | Sol | 39 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.15 | 1.15 | Sol | 72 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.30 | 1.30 | Sağ | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.30 | 1.31 | Sol | 72 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.42 | 1.43 | Sol | 28 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.47 | 1.53 | Sol | 63 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 1.58 | 1.60 | Sol | 71 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 2.25 | 2.25 | Sağ | 33 | altı | S viraj 2 | 2.25 sn dönüş başladı (okuma 33), 101° / 439 ms |
| 2.28 | 2.28 | Sağ | 62 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 2.37 | 2.37 | Sol | 72 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 2.59 | 2.60 | Sağ | 16 | altı | S viraj 1 | Yeni dönüş yok |
| 3.01 | 3.01 | Sağ | 42 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 3.35 | 3.35 | Sağ | 13 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 4.07 | 4.09 | Sol | 59 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.13 | 4.13 | Sol | 45 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.15 | 4.15 | Sol | 43 | üstü veya eşit | kesikli bölümün alt köşesi | Yeni dönüş yok |
| 4.41 | 4.44 | Sol | 20 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.42 | 4.44 | Sağ | 50 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.47 | 4.47 | Sol | 56 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 4.89 | 4.90 | Sol | 60 | üstü veya eşit | kesikli bölümün alt köşesi sonrası | Yeni dönüş yok |
| 5.28 | 5.28 | Sol | 67 | üstü veya eşit | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.31 | 5.31 | Sol | 15 | altı | sağ üst yuvarlak köşe | Yeni dönüş yok |
| 5.59 | 5.60 | Sol | 24 | altı | kesikli bölüm sonrası | Yeni dönüş yok |
| 5.63 | 5.63 | Sol | 42 | üstü veya eşit | kesikli bölüm ile çapraz sonu arası | Yeni dönüş yok |
| 6.04 | 6.04 | Sol | 41 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.07 | 6.07 | Sol | 64 | üstü veya eşit | çapraz sonu | Yeni dönüş yok |
| 6.29 | 6.29 | Sol | 54 | üstü veya eşit | sağ üst yuvarlak köşe ile çapraz başlangıcı arası | Yeni dönüş yok |
| 6.32 | 6.32 | Sol | 48 | üstü veya eşit | çapraz sonu sonrası | Yeni dönüş yok |
| 6.77 | 6.78 | Sağ | 12 | altı | çapraz başlangıcı | 6.78 sn dönüş başladı (okuma 12), 75° / 368 ms, keskin köşe |
| 6.80 | 6.80 | Sağ | 32 | altı | çapraz başlangıcı | Yeni dönüş yok |
| 7.06 | 7.06 | Sağ | 19 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.08 | 7.09 | Sağ | 11 | altı | çapraz sonu ile iç basamak arası | Yeni dönüş yok |
| 7.56 | 7.56 | Sağ | 11 | altı | iç basamak | 7.56 sn dönüş başladı (okuma 11), 87° / 351 ms, keskin köşe |
| 7.57 | 7.58 | Sol | 65 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.58 | 7.58 | Sağ | 69 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.80 | 7.80 | Sol | 73 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.82 | 7.82 | Sağ | 42 | üstü veya eşit | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 7.84 | 7.84 | Sağ | 18 | altı | çapraz başlangıcı ile üst kenar sonu köşesi arası | Yeni dönüş yok |
| 8.14 | 8.16 | Sol | 67 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.23 | 8.23 | Sol | 47 | üstü veya eşit | üst kenar sonu köşesi | Yeni dönüş yok |
| 8.65 | 8.65 | Sol | 28 | altı | üst kenar sonu köşesi sonrası | Yeni dönüş yok |
| 9.42 | 9.42 | Sol | 64 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.45 | 9.45 | Sol | 52 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.47 | 9.47 | Sol | 46 | üstü veya eşit | sol üst köşe (bitişten önce) | Yeni dönüş yok |
| 9.71 | 9.71 | Sağ | 69 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.71 | 9.72 | Sol | 69 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 9.89 | 9.89 | Sol | 14 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 9.91 | 9.91 | Sol | 14 | altı | sol üst köşe (bitişten önce) sonrası | Yeni dönüş yok |
| 10.41 | 10.42 | Sağ | 63 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.47 | 10.47 | Sağ | 55 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.49 | 10.49 | Sağ | 35 | üstü veya eşit | zikzak 3. köşe | Yeni dönüş yok |
| 10.73 | 10.73 | Sol | 74 | üstü veya eşit | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 10.78 | 10.78 | Sağ | 19 | altı | zikzak çıkışı ile zikzak 2. köşe arası | Yeni dönüş yok |
| 11.20 | 11.22 | Sol | 19 | altı | zikzak 2. köşe | 11.22 sn dönüş başladı (okuma 19), 120° / 534 ms, keskin köşe |
| 11.26 | 11.26 | Sol | 16 | altı | zikzak 2. köşe | Yeni dönüş yok |
| 12.08 | 12.08 | Sağ | 52 | üstü veya eşit | zikzak 1. köşe | Yeni dönüş yok |
| 12.52 | 12.53 | Sol | 65 | üstü veya eşit | zikzak 2. köşe ile zikzak girişi arası | Yeni dönüş yok |
| 12.61 | 12.61 | Sağ | 43 | üstü veya eşit | zikzak 1. köşe sonrası | Yeni dönüş yok |
| 12.79 | 12.84 | Sol | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 12.95 | 12.96 | Sol | 21 | altı | Konum belirsiz | 12.96 sn dönüş başladı (okuma 21), 43° / 255 ms |
| 13.00 | 13.01 | Sol | 29 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.11 | 13.13 | Sol | 27 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.16 | 13.17 | Sol | 20 | altı | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.17 | 13.17 | Sağ | 69 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 13.25 | 13.47 | Sol | 12 | altı | yuvarlak kare 1. köşe | 13.47 sn dönüş başladı (okuma 12), 39° / 292 ms |
| 13.34 | 13.51 | Sağ | 50 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 13.51 | 13.52 | Sol | 19 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 13.66 | 13.67 | Sol | 31 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 13.71 | 13.71 | Sol | 71 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 14.06 | 14.06 | Sol | 63 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 14.07 | 14.07 | Sol | 8 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 14.37 | 14.37 | Sol | 46 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.69 | 14.69 | Sağ | 49 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.71 | 14.71 | Sol | 21 | altı | Konum belirsiz | Yeni dönüş yok |
| 14.72 | 14.72 | Sağ | 56 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 14.73 | 14.73 | Sol | 38 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 15.19 | 15.19 | Sol | 22 | altı | yuvarlak kare 3. köşe | Yeni dönüş yok |
| 15.40 | 15.44 | Sağ | 35 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.54 | 15.54 | Sol | 51 | üstü veya eşit | yuvarlak kare kavşağı (2. geçiş) ile yuvarlak kare 2. köşe arası | Yeni dönüş yok |
| 15.57 | 15.57 | Sol | 39 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 15.98 | 15.98 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.00 | 16.00 | Sağ | 74 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.04 | 16.04 | Sol | 70 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.24 | 16.24 | Sol | 73 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 16.29 | 16.30 | Sol | 8 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.32 | 16.33 | Sol | 18 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.46 | 16.47 | Sağ | 71 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.52 | 16.53 | Sağ | 69 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 16.69 | 16.69 | Sol | 56 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.72 | 16.72 | Sol | 49 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 16.74 | 16.75 | Sağ | 72 | üstü veya eşit | yuvarlak kare 2. köşe sonrası | Yeni dönüş yok |
| 17.02 | 17.02 | Sol | 16 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.05 | 17.06 | Sol | 9 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 17.37 | 17.41 | Sağ | 21 | altı | yuvarlak kare kavşağı (1. geçiş) | 17.41 sn dönüş başladı (okuma 21), 1° / 29 ms |
| 17.43 | 17.43 | Sağ | 42 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.44 | 17.44 | Sol | 10 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.46 | 17.46 | Sol | 74 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 17.86 | 17.86 | Sağ | 27 | altı | yuvarlak kare girişi | 17.86 sn dönüş başladı (okuma 27), 98° / 450 ms |
| 17.89 | 17.89 | Sağ | 57 | üstü veya eşit | yuvarlak kare girişi | Yeni dönüş yok |
| 18.21 | 18.21 | Sağ | 38 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.25 | 18.26 | Sağ | 19 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 18.34 | 18.36 | Sol | 58 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.41 | 18.42 | Sol | 15 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.49 | 18.51 | Sol | 10 | altı | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 18.89 | 18.90 | Sol | 12 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.18 | 19.19 | Sol | 16 | altı | sol alt yuvarlak köşe | 19.19 sn dönüş başladı (okuma 16), 91° / 480 ms |
| 19.22 | 19.22 | Sol | 53 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 19.56 | 19.56 | Sol | 23 | altı | sol alt yuvarlak köşe 2 sonrası | Yeni dönüş yok |
| 19.59 | 19.60 | Sol | 12 | altı | sol alt yuvarlak köşe 2 ile alt basamak arası | Yeni dönüş yok |
| 20.26 | 20.26 | Sol | 53 | üstü veya eşit | alt basamak | Yeni dönüş yok |
| 20.28 | 20.28 | Sol | 30 | altı | alt basamak | Yeni dönüş yok |
| 20.53 | 20.54 | Sağ | 64 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.53 | 20.54 | Sol | 66 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.56 | 20.59 | Sol | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 20.92 | 20.94 | Sağ | 12 | altı | alt basamak | 20.93 sn dönüş başladı (okuma 28), 44° / 259 ms, keskin köşe |
| 21.00 | 21.05 | Sağ | 22 | altı | kare çıkışı | Yeni dönüş yok |
| 21.07 | 21.19 | Sağ | 8 | altı | kare çıkışı | Yeni dönüş yok |
| 21.30 | 21.30 | Sağ | 26 | altı | kare çıkışı | 21.30 sn dönüş başladı (okuma 26), 54° / 378 ms, keskin köşe |
| 21.34 | 21.34 | Sağ | 47 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.62 | 21.62 | Sağ | 51 | üstü veya eşit | alt basamak ile sağ kare kavşağı (2. geçiş) arası | Yeni dönüş yok |
| 21.75 | 21.75 | Sol | 27 | altı | kare çıkışı sonrası | Yeni dönüş yok |
| 21.79 | 21.80 | Sol | 20 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.82 | 21.83 | Sağ | 12 | altı | sağ kare kavşağı (2. geçiş) | 21.83 sn dönüş başladı (okuma 12), 73° / 393 ms |
| 21.85 | 21.85 | Sağ | 24 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 21.93 | 21.93 | Sağ | 73 | üstü veya eşit | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.03 | 22.04 | Sol | 12 | altı | sağ kare kavşağı (2. geçiş) | Yeni dönüş yok |
| 22.11 | 22.12 | Sağ | 23 | altı | Konum belirsiz | Yeni dönüş yok |
| 22.15 | 22.15 | Sağ | 35 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 22.69 | 22.69 | Sol | 9 | altı | Konum belirsiz | 22.69 sn dönüş başladı (okuma 9), 58° / 406 ms |
| 22.88 | 22.90 | Sağ | 41 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 65 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 22.97 | 22.98 | Sol | 32 | altı | Konum belirsiz | Yeni dönüş yok |
| 23.01 | 23.02 | Sağ | 22 | altı | Konum belirsiz | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.1, 9 R90C 2.3, 8 R90C 2.9, 7 L90C 4.0, 6 GAP 4.8, 5 L90C 5.4, 4 L60S 6.1, 3 R60S 6.9, 2 R90S 7.5, 1 L90S 8.4, 34 L90S 9.6, 33 L45S 9.8, 32 R90S 10.6, 31 L90S 11.4, 30 R90S 12.3, 29 L45S 13.0, 28 L90S 13.0, 27 X 13.0, 26 L90C 13.0, 25 L90C 13.0, 24 L90C 13.0, 23 X 14.2, 22 R90C 18.0, 21 L90C 18.6, 20 L90C 19.3, 19 L90S 20.4, 18 R90S 21.1

Gorseller:
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-095-kosu2_kart.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-095-kosu2_donusler.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-095-kosu2_genel.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-095-kosu2_yon.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-095-kosu2_olay1.png
- docs/analiz/pyb2_yay_64mm_095_kosu2/2026-11-28-pyb2-yay-64mm-095-kosu2_olay2.png
