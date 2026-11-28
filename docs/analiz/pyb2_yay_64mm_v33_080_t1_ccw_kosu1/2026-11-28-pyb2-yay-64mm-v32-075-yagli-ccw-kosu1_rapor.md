# Kosu analizi: 2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1

Kaynak: YOGUN bellek kaydi (2746 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 29.7 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 120 mm, ic +-16, dis +-40. Beyaz 99, siyah 24.
Hizalama: robot ve rota yonu arasinda ortalama 5.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca +6 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 10952 / 14096 mm ilerledi).
Son durum: SOL_BIT. Donus 33 (kose 15, duzlukte duzeltme 2, kavsakta 1, ters taraf kipirtisi 3, TERS 8), donuslerde toplam 12.5 sn. Ani teker komut degisimi 94 (3.2/sn).

## Kritik olaylar

### 1. FAZLA_YOL + FAZLA_YOL, ROTADAN_KOPMA, TERS_DONUS  (0.00 - 7.72 sn)
Yer: rota 40 mm: onceki eleman 1 L90S (624 mm geride), sonraki 33 L45S (188 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 2472 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -84 derece farkli
- geri girdigi yer: rota 2696 mm, eleman 27 X'den 264 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 0 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- robot SAG dondu (-90 derece, 436 ms); burada beklenen eleman 33 L45S (+44 derece)
- donusu tetikleyen okuma D/C/E/F = 100/100/100/0
```
      +0 ms T        D/C/E/F  91  95  34  90  komut  410/ 289  yon     +3 rota     +4 hata   -1  rota    40 mm
     +11 ms T        D/C/E/F  91  93  34  90  komut  463/ 296  yon     +3 rota     +4 hata   -1  rota    40 mm
     +23 ms T        D/C/E/F  91  93  33  91  komut  469/ 350  yon     +3 rota     +4 hata   -1  rota    40 mm
     +33 ms T        D/C/E/F  90  94  33  91  komut  500/ 379  yon     +3 rota     +4 hata   -1  rota    40 mm
     +44 ms T        D/C/E/F  90  92  33  90  komut  527/ 412  yon     +3 rota     +4 hata   -1  rota    40 mm
     +55 ms T        D/C/E/F  89  92  32  90  komut  552/ 447  yon     +3 rota     +4 hata   -1  rota    40 mm
     +66 ms T        D/C/E/F  88  91  33  89  komut  574/ 485  yon     +3 rota     +4 hata   -1  rota    40 mm
     +77 ms T        D/C/E/F  87  90  35  89  komut  592/ 527  yon     +3 rota     +4 hata   -1  rota    40 mm
     +89 ms T        D/C/E/F  86  90  37  85  komut  616/ 563  yon     +3 rota     +4 hata   -1  rota    40 mm
    +100 ms T        D/C/E/F  83  89  39  84  komut  636/ 603  yon     +3 rota     +4 hata   -1  rota    40 mm
    +111 ms T        D/C/E/F  84  90  48  84  komut  658/ 641  yon     +2 rota     +4 hata   -2  rota    40 mm
    +121 ms T        D/C/E/F  85  93  54  85  komut  682/ 677  yon     +2 rota     +4 hata   -2  rota    40 mm
    +132 ms T        D/C/E/F  86  95  58  87  komut  715/ 704  yon     +2 rota     +4 hata   -2  rota    40 mm
    +142 ms T        D/C/E/F  90  97  65  91  komut  735/ 744  yon     +2 rota     +4 hata   -2  rota    40 mm
    +153 ms T        D/C/E/F  91  99  72  91  komut  743/ 756  yon     +2 rota     +4 hata   -3  rota    40 mm
    +164 ms T        D/C/E/F  87  95  71  87  komut  737/ 762  yon     +1 rota     +4 hata   -3  rota    40 mm
    +175 ms T        D/C/E/F  87  90  74  85  komut  730/ 769  yon     +1 rota     +4 hata   -3  rota    40 mm
    +186 ms T        D/C/E/F  85  94  77  86  komut  734/ 765  yon     +1 rota     +4 hata   -3  rota    40 mm
    +197 ms T        D/C/E/F  89  95  83  90  komut  729/ 770  yon     +1 rota     +4 hata   -3  rota    40 mm
    +208 ms T        D/C/E/F  89  94  85  90  komut  729/ 770  yon     +0 rota     +4 hata   -4  rota    40 mm
    +218 ms T        D/C/E/F  88  93  85  90  komut  736/ 763  yon     +0 rota     +4 hata   -4  rota    40 mm
    +229 ms T        D/C/E/F  90  94  91  91  komut  725/ 774  yon     +0 rota     +4 hata   -4  rota    40 mm
    +239 ms T        D/C/E/F  92  96  92  91  komut  732/ 767  yon     +0 rota     +4 hata   -4  rota    40 mm
    +249 ms T        D/C/E/F  93  96  92  92  komut  733/ 766  yon     -0 rota     +4 hata   -4  rota    40 mm
    +259 ms T        D/C/E/F  93  97  93  92  komut  743/ 756  yon     -0 rota     +4 hata   -4  rota    40 mm
    +271 ms T        D/C/E/F  94  95  92  90  komut  739/ 760  yon     -0 rota     +4 hata   -4  rota    40 mm
    +282 ms T        D/C/E/F  94  92  93  90  komut  752/ 747  yon     -0 rota     +4 hata   -4  rota    40 mm
    +292 ms T        D/C/E/F  93  92  94  92  komut  747/ 752  yon     -0 rota     +4 hata   -4  rota    40 mm
    +302 ms T        D/C/E/F  93  93  95  92  komut  755/ 744  yon     -0 rota     +4 hata   -4  rota    40 mm
    +313 ms T        D/C/E/F  90  85  92  90  komut  746/ 753  yon     -0 rota     +4 hata   -4  rota    40 mm
    +323 ms T        D/C/E/F  90  86  90  90  komut  751/ 748  yon     -0 rota     +4 hata   -4  rota    40 mm
    +334 ms T        D/C/E/F  94  88  93  92  komut  748/ 751  yon     -0 rota     +4 hata   -4  rota    40 mm
    +346 ms T        D/C/E/F  99  89  98  98  komut  741/ 758  yon     -0 rota     +4 hata   -4  rota    40 mm
    +358 ms T        D/C/E/F  95  88  98  96  komut  739/ 760  yon     -0 rota     +4 hata   -4  rota    40 mm
    +370 ms T        D/C/E/F  96  84  97  93  komut  734/ 765  yon     -0 rota     +4 hata   -4  rota    40 mm
    +381 ms T        D/C/E/F  98  83  97  95  komut  728/ 771  yon     -0 rota     +4 hata   -4  rota    40 mm
    +392 ms T        D/C/E/F  99  84 100  98  komut  726/ 773  yon     -0 rota     +4 hata   -4  rota    40 mm
    +404 ms T        D/C/E/F  99  81 100  99  komut  726/ 773  yon     -0 rota     +4 hata   -4  rota    40 mm
    +414 ms T        D/C/E/F 100  78 100  97  komut  720/ 779  yon     -0 rota     +4 hata   -4  rota    40 mm
    +424 ms T        D/C/E/F  96  74  96  94  komut  729/ 770  yon     -0 rota     +4 hata   -4  rota    40 mm
    +434 ms T        D/C/E/F  99  76 100  99  komut  723/ 776  yon     -0 rota     +4 hata   -4  rota    40 mm
    +447 ms T        D/C/E/F 100  77 100 100  komut  732/ 767  yon     -0 rota     +4 hata   -4  rota    40 mm
    +458 ms T        D/C/E/F 100  76 100  99  komut  734/ 765  yon     -0 rota     +4 hata   -4  rota    40 mm
    +468 ms T        D/C/E/F 100  75 100  96  komut  735/ 764  yon     -0 rota     +4 hata   -4  rota    40 mm
    +478 ms T        D/C/E/F 100  74 100  95  komut  738/ 761  yon     -0 rota     +4 hata   -4  rota    40 mm
    +489 ms T        D/C/E/F 100  77 100  96  komut  745/ 754  yon     +0 rota     +4 hata   -4  rota    40 mm
    +499 ms T        D/C/E/F 100  81 100  94  komut  751/ 748  yon     +0 rota     +4 hata   -4  rota    40 mm
    +509 ms T        D/C/E/F  98  80  98  93  komut  754/ 745  yon     +0 rota     +4 hata   -4  rota    40 mm
    +520 ms T        D/C/E/F 100  86  97  94  komut  757/ 742  yon     +0 rota     +4 hata   -4  rota    40 mm
    +530 ms T        D/C/E/F 100  93 100  98  komut  757/ 742  yon     +1 rota     +4 hata   -4  rota    40 mm
    +542 ms T        D/C/E/F 100  92 100 100  komut  761/ 738  yon     +1 rota     +4 hata   -4  rota    40 mm
    +552 ms T        D/C/E/F  97  89  98  95  komut  751/ 748  yon     +1 rota     +4 hata   -4  rota    40 mm
    +564 ms T        D/C/E/F  96  88  97  92  komut  746/ 753  yon     +1 rota     +4 hata   -3  rota    40 mm
    +575 ms T        D/C/E/F 100  93  98  97  komut  751/ 748  yon     +1 rota     +4 hata   -3  rota    40 mm
    +587 ms T        D/C/E/F  99  95  99  96  komut  749/ 750  yon     +1 rota     +4 hata   -3  rota    40 mm
    +599 ms T        D/C/E/F  94  86  96  91  komut  732/ 767  yon     +1 rota     +4 hata   -3  rota    40 mm
    +609 ms T        D/C/E/F  94  87  96  91  komut  732/ 767  yon     +1 rota     +4 hata   -3  rota    40 mm
    +620 ms T        D/C/E/F  96  90 100  96  komut  733/ 766  yon     +1 rota     +4 hata   -4  rota    40 mm
    +631 ms T        D/C/E/F  98  88 100  96  komut  733/ 766  yon     +1 rota     +4 hata   -4  rota    40 mm
    +642 ms T        D/C/E/F  97  84  99  94  komut  729/ 770  yon     +1 rota     +4 hata   -4  rota    40 mm
    +653 ms T        D/C/E/F  98  84 100  95  komut  731/ 768  yon     +1 rota     +4 hata   -4  rota    40 mm
    +664 ms T        D/C/E/F 100  83 100  97  komut  732/ 767  yon     +1 rota     +4 hata   -4  rota    40 mm
    +674 ms T        D/C/E/F 100  83 100  97  komut  734/ 765  yon     +1 rota     +4 hata   -4  rota    40 mm
    +684 ms T        D/C/E/F  99  82 100  95  komut  737/ 762  yon     +1 rota     +4 hata   -4  rota    40 mm
    +694 ms T        D/C/E/F  94  79  98  93  komut  736/ 763  yon     +1 rota     +4 hata   -4  rota    40 mm
    +705 ms T        D/C/E/F  95  79 100  96  komut  736/ 763  yon     +1 rota     +4 hata   -4  rota    40 mm
    +727 ms T        D/C/E/F  97  82 100  99  komut  747/ 752  yon     +1 rota     +4 hata   -4  rota    40 mm
    +739 ms T        D/C/E/F 100  88 100  99  komut  756/ 743  yon     +1 rota     +4 hata   -3  rota    40 mm
    +749 ms T        D/C/E/F 100  91 100  98  komut  763/ 736  yon     +1 rota     +4 hata   -3  rota    40 mm
    +759 ms T        D/C/E/F 100  94 100  99  komut  764/ 735  yon     +1 rota     +4 hata   -3  rota    40 mm
    +769 ms T        D/C/E/F 100  95 100  99  komut  765/ 734  yon     +1 rota     +4 hata   -3  rota    40 mm
    +781 ms T        D/C/E/F 100  98 100 100  komut  767/ 732  yon     +2 rota     +4 hata   -3  rota    40 mm
    +794 ms T        D/C/E/F 100 100 100 100  komut  759/ 740  yon     +2 rota     +4 hata   -3  rota    40 mm
    +804 ms T        D/C/E/F  98  98 100  97  komut  753/ 746  yon     +2 rota     +4 hata   -3  rota    40 mm
    +815 ms T        D/C/E/F  99 100 100  99  komut  749/ 750  yon     +2 rota     +4 hata   -3  rota    40 mm
    +826 ms T        D/C/E/F 100 100 100 100  komut  744/ 755  yon     +2 rota     +4 hata   -3  rota    40 mm
    +838 ms T        D/C/E/F 100 100 100  99  komut  742/ 757  yon     +2 rota     +4 hata   -3  rota    40 mm
    +849 ms T        D/C/E/F 100  99 100  99  komut  740/ 759  yon     +2 rota     +5 hata   -3  rota    40 mm
    +860 ms T        D/C/E/F 100 100 100  98  komut  740/ 759  yon     +2 rota     +5 hata   -3  rota    40 mm
    +871 ms T        D/C/E/F 100 100 100 100  komut  741/ 758  yon     +1 rota     +5 hata   -3  rota    40 mm
    +882 ms T        D/C/E/F 100 100 100 100  komut  737/ 762  yon     +1 rota     +5 hata   -3  rota    40 mm
    +893 ms T        D/C/E/F  99  98 100  97  komut  740/ 759  yon     +1 rota     +5 hata   -3  rota    40 mm
    +903 ms T        D/C/E/F 100  99 100  99  komut  737/ 762  yon     +1 rota     +5 hata   -3  rota    40 mm
    +913 ms T        D/C/E/F 100 100 100 100  komut  746/ 753  yon     +1 rota     +5 hata   -3  rota    40 mm
    +924 ms T        D/C/E/F 100  98 100 100  komut  750/ 749  yon     +1 rota     +5 hata   -3  rota    40 mm
    +935 ms T        D/C/E/F  99  95 100  96  komut  747/ 752  yon     +1 rota     +5 hata   -3  rota    40 mm
    +946 ms T        D/C/E/F 100  96 100  95  komut  755/ 744  yon     +1 rota     +5 hata   -3  rota    40 mm
    +958 ms T        D/C/E/F 100 100 100  98  komut  755/ 744  yon     +1 rota     +5 hata   -3  rota    40 mm
    +968 ms T        D/C/E/F 100 100 100  98  komut  761/ 738  yon     +1 rota     +5 hata   -3  rota    40 mm
    +978 ms T        D/C/E/F  98  98 100  94  komut  756/ 743  yon     +1 rota     +5 hata   -3  rota    40 mm
    +990 ms T        D/C/E/F  96  96 100  95  komut  757/ 742  yon     +1 rota     +5 hata   -3  rota    40 mm
   +1000 ms T        D/C/E/F  99 100 100 100  komut  756/ 743  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1010 ms T        D/C/E/F 100 100 100 100  komut  756/ 743  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1021 ms T        D/C/E/F  99 100 100 100  komut  758/ 741  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1033 ms T        D/C/E/F 100 100 100  98  komut  758/ 741  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1044 ms T        D/C/E/F 100 100 100 100  komut  754/ 745  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1056 ms T        D/C/E/F 100 100 100  99  komut  746/ 753  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1068 ms T        D/C/E/F  99 100 100  99  komut  745/ 754  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1078 ms T        D/C/E/F  98 100 100 100  komut  738/ 761  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1089 ms T        D/C/E/F  99 100 100 100  komut  736/ 763  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1099 ms T        D/C/E/F 100 100 100 100  komut  734/ 765  yon     +1 rota     +5 hata   -3  rota    40 mm
   +1110 ms T        D/C/E/F 100 100 100 100  komut  735/ 764  yon     +1 rota     +5 hata   -3  rota    40 mm
   +1121 ms T        D/C/E/F 100 100 100 100  komut  735/ 764  yon     +1 rota     +5 hata   -3  rota    40 mm
   +1133 ms T        D/C/E/F 100 100 100 100  komut  738/ 761  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1144 ms T        D/C/E/F 100 100 100 100  komut  742/ 757  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1154 ms T        D/C/E/F 100 100 100 100  komut  741/ 758  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1166 ms T        D/C/E/F 100 100 100 100  komut  743/ 756  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1177 ms T        D/C/E/F  99  98 100 100  komut  743/ 756  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1188 ms T        D/C/E/F  99  88 100 100  komut  732/ 767  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1200 ms T        D/C/E/F 100  88 100 100  komut  734/ 765  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1210 ms T        D/C/E/F 100  84 100 100  komut  733/ 766  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1221 ms T        D/C/E/F 100  83 100 100  komut  737/ 762  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1234 ms T        D/C/E/F  99  81 100  98  komut  738/ 761  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1244 ms T        D/C/E/F 100  80 100  98  komut  735/ 764  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1254 ms T        D/C/E/F 100  81 100  98  komut  737/ 762  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1267 ms T        D/C/E/F  98  69 100  96  komut  726/ 773  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1277 ms T        D/C/E/F  98  65 100  95  komut  717/ 782  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1287 ms T        D/C/E/F 100  59 100  98  komut  715/ 784  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1300 ms T        D/C/E/F 100  49 100 100  komut  711/ 788  yon     +1 rota     +5 hata   -4  rota    40 mm
   +1312 ms T        D/C/E/F  99  35 100  97  komut  694/ 805  yon     +1 rota     +5 hata   -3  rota    40 mm
   +1323 ms T        D/C/E/F 100  21 100  94  komut  686/ 813  yon     +1 rota     +5 hata   -3  rota    40 mm
   +1334 ms T        D/C/E/F 100   6 100  98  komut  675/ 824  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1345 ms T        D/C/E/F  79   0 100  98  komut  678/ 821  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1355 ms T        D/C/E/F  67   2  96  89  komut  691/ 808  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1366 ms T        D/C/E/F  77  15  85  82  komut  732/ 767  yon     +2 rota     +5 hata   -3  rota    40 mm
   +1377 ms T        D/C/E/F  89  35  91  87  komut  749/ 750  yon     +3 rota     +5 hata   -2  rota    40 mm
   +1387 ms T        D/C/E/F  92  61  92  87  komut  782/ 717  yon     +3 rota     +5 hata   -2  rota    40 mm
   +1399 ms T        D/C/E/F  87  86  88  84  komut  821/ 678  yon     +3 rota     +5 hata   -2  rota    40 mm
   +1410 ms T        D/C/E/F  91  97  91  86  komut  825/ 674  yon     +4 rota     +5 hata   -1  rota    40 mm
   +1420 ms T        D/C/E/F  90  98  92  99  komut  818/ 681  yon     +4 rota     +5 hata   -1  rota    40 mm
   +1432 ms SOL_BAS  D/C/E/F  29  98  93 100  komut  264/ 800  yon     +5 rota     +5 hata   -0  rota    40 mm
   +1443 ms SOL      D/C/E/F   2  96  97 100  komut  264/ 800  yon     +5 rota     +5 hata   +0  rota    40 mm
   +1455 ms SOL      D/C/E/F   4  98 100 100  komut  264/ 800  yon     +5 rota     +5 hata   +0  rota    40 mm
   +1479 ms SOL      D/C/E/F  83  95 100 100  komut  264/ 800  yon     +6 rota     +5 hata   +1  rota    40 mm
   +1489 ms SOL      D/C/E/F  80  89 100  98  komut  264/ 800  yon     +6 rota     +5 hata   +1  rota    40 mm
   +1501 ms SOL      D/C/E/F  81  89  97  95  komut  264/ 800  yon     +6 rota     +5 hata   +2  rota    40 mm
   +1512 ms SOL      D/C/E/F  84 100  97  93  komut  264/ 800  yon     +7 rota     +5 hata   +2  rota    40 mm
   +1522 ms SOL      D/C/E/F  87 100 100 100  komut  264/ 800  yon     +7 rota     +6 hata   +1  rota    42 mm
   +1533 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon     +8 rota    +11 hata   -3  rota    48 mm
   +1543 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon     +9 rota    +11 hata   -2  rota    48 mm
   +1555 ms SOL      D/C/E/F  93  95  89  85  komut  264/ 800  yon    +11 rota    +11 hata   -0  rota    48 mm
   +1565 ms SOL      D/C/E/F  88  93  85  83  komut  264/ 800  yon    +12 rota    +11 hata   +2  rota    48 mm
   +1575 ms SOL      D/C/E/F  87  89  84  81  komut  264/ 800  yon    +14 rota    +14 hata   +1  rota    50 mm
   +1585 ms SOL      D/C/E/F  86  87  78  75  komut  264/ 800  yon    +16 rota    +21 hata   -5  rota    56 mm
   +1595 ms SOL      D/C/E/F  86  86  79  76  komut  264/ 800  yon    +19 rota    +21 hata   -2  rota    56 mm
   +1605 ms SOL      D/C/E/F  83  85  79  76  komut  264/ 800  yon    +21 rota    +21 hata   +1  rota    56 mm
   +1616 ms SOL      D/C/E/F  83  86  78  75  komut  264/ 800  yon    +25 rota    +23 hata   +2  rota    57 mm
   +1626 ms SOL      D/C/E/F  84  85  80  78  komut  264/ 800  yon    +27 rota    +31 hata   -3  rota    62 mm
   +1636 ms SOL      D/C/E/F  86  86  82  81  komut  264/ 800  yon    +30 rota    +34 hata   -4  rota    64 mm
   +1646 ms SOL      D/C/E/F  88  88  86  83  komut  264/ 800  yon    +33 rota    +34 hata   -1  rota    64 mm
   +1656 ms SOL      D/C/E/F  91  90  87  83  komut  264/ 800  yon    +36 rota    +35 hata   +2  rota    64 mm
   +1666 ms SOL      D/C/E/F  92  92  87  83  komut  264/ 800  yon    +39 rota    +34 hata   +5  rota    64 mm
   +1676 ms SOL      D/C/E/F  90  92  87  87  komut  264/ 800  yon    +42 rota    +41 hata   +1  rota    68 mm
   +1686 ms SOL      D/C/E/F  91  94  89  88  komut  264/ 800  yon    +45 rota    +48 hata   -3  rota    72 mm
   +1696 ms SOL      D/C/E/F  93  95  90  89  komut  264/ 800  yon    +48 rota    +48 hata   +0  rota    72 mm
   +1706 ms SOL      D/C/E/F  97  97  93  93  komut  264/ 800  yon    +51 rota    +53 hata   -2  rota    75 mm
   +1716 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon    +54 rota    +59 hata   -5  rota    78 mm
   +1726 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +57 rota    +62 hata   -5  rota    80 mm
   +1736 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +60 rota    +62 hata   -2  rota    80 mm
   +1746 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +62 rota    +62 hata   +0  rota    80 mm
   +1756 ms SOL      D/C/E/F  96 100 100 100  komut  264/ 800  yon    +65 rota    +62 hata   +2  rota    80 mm
   +1767 ms SOL      D/C/E/F  56 100  96  91  komut  264/ 800  yon    +67 rota    +65 hata   +2  rota    82 mm
   +1777 ms SOL      D/C/E/F  19 100  95  96  komut  264/ 800  yon    +70 rota    +71 hata   -1  rota    86 mm
   +1787 ms SOL      D/C/E/F   2 100 100 100  komut  264/ 800  yon    +73 rota    +74 hata   -2  rota    88 mm
   +1797 ms SOL      D/C/E/F  44 100 100 100  komut  264/ 800  yon    +75 rota    +74 hata   +1  rota    88 mm
   +1807 ms SOL      D/C/E/F  92 100 100  95  komut  264/ 800  yon    +78 rota    +77 hata   +1  rota    90 mm
   +1819 ms SOL      D/C/E/F  98 100  96  96  komut  264/ 800  yon    +81 rota    +83 hata   -2  rota    97 mm
   +1831 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +85 rota    +86 hata   -2  rota   101 mm
   +1841 ms SOL      D/C/E/F  92 100 100  99  komut  264/ 800  yon    +87 rota    +88 hata   -1  rota   107 mm
   +1851 ms SOL      D/C/E/F  85  65  98  95  komut  264/ 800  yon    +90 rota    +89 hata   +1  rota   112 mm
   +1859 ms SOL      D/C/E/F  77   5  98  95  komut  264/ 800  yon    +92 rota    +89 hata   +3  rota   117 mm
   +1869 ms SOL_BIT  D/C/E/F  81   0  96  95  komut  740/-200  yon    +95 rota    +90 hata   +5  rota   120 mm
   +1879 ms T        D/C/E/F  91  53  99  98  komut  740/-200  yon    +98 rota    +90 hata   +8  rota   120 mm
   +1891 ms T        D/C/E/F  93 100  93  98  komut  740/-200  yon   +101 rota    +91 hata  +11  rota   120 mm
   +1903 ms T        D/C/E/F  90 100  30  96  komut  740/-200  yon   +104 rota    +90 hata  +15  rota   120 mm
   +1913 ms T        D/C/E/F  87  89   0  93  komut  740/-200  yon   +106 rota    +90 hata  +16  rota   120 mm
   +1925 ms T        D/C/E/F  84  79  15  96  komut  875/ 475  yon   +109 rota    +90 hata  +18  rota   120 mm
   +1935 ms T        D/C/E/F  82  78  59  94  komut  851/ 558  yon   +110 rota    +91 hata  +19  rota   120 mm
   +1946 ms T        D/C/E/F  84  80  88  95  komut  766/ 703  yon   +111 rota    +90 hata  +20  rota   120 mm
   +1958 ms T        D/C/E/F  89  82 100  99  komut  689/ 810  yon   +111 rota    +90 hata  +20  rota   120 mm
   +1968 ms T        D/C/E/F  90  81  98 100  komut  618/ 881  yon   +110 rota    +90 hata  +20  rota   120 mm
   +1978 ms T        D/C/E/F  90  72  91  93  komut  563/ 936  yon   +110 rota    +90 hata  +19  rota   120 mm
   +1989 ms T        D/C/E/F  90  65  86  88  komut  550/ 950  yon   +108 rota    +90 hata  +18  rota   120 mm
   +2000 ms T        D/C/E/F  90  60  84  88  komut  550/ 950  yon   +107 rota    +90 hata  +17  rota   120 mm
   +2010 ms T        D/C/E/F  93  65  75 100  komut  550/ 950  yon   +106 rota    +90 hata  +15  rota   120 mm
   +2020 ms T        D/C/E/F  97  69  58  94  komut  570/ 929  yon   +104 rota    +90 hata  +14  rota   120 mm
   +2031 ms T        D/C/E/F  95  73  36  88  komut  626/ 873  yon   +103 rota    +90 hata  +13  rota   120 mm
   +2041 ms T        D/C/E/F  85  80  19  85  komut  675/ 824  yon   +102 rota    +90 hata  +12  rota   120 mm
   +2051 ms T        D/C/E/F  85  83   9  83  komut  705/ 794  yon   +101 rota    +90 hata  +11  rota   120 mm
   +2063 ms T        D/C/E/F  87  92   4  86  komut  776/ 723  yon   +101 rota    +90 hata  +10  rota   120 mm
   +2076 ms T        D/C/E/F  89  95   3  91  komut  792/ 707  yon   +100 rota    +90 hata  +10  rota   120 mm
   +2088 ms T        D/C/E/F  87  93   4  88  komut  819/ 680  yon   +100 rota    +90 hata  +10  rota   120 mm
   +2099 ms T        D/C/E/F  85  89   3  84  komut  808/ 691  yon   +100 rota    +90 hata   +9  rota   120 mm
   +2109 ms T        D/C/E/F  90  88   5  90  komut  820/ 679  yon    +99 rota    +90 hata   +9  rota   120 mm
   +2119 ms T        D/C/E/F  95  94   8  97  komut  831/ 668  yon    +99 rota    +90 hata   +9  rota   120 mm
   +2129 ms T        D/C/E/F  97  95  12  96  komut  818/ 681  yon    +99 rota    +90 hata   +9  rota   120 mm
   +2141 ms T        D/C/E/F  90  73  15  90  komut  782/ 717  yon    +99 rota    +90 hata   +9  rota   120 mm
   +2151 ms T        D/C/E/F  84  69  20  87  komut  754/ 745  yon    +99 rota    +90 hata   +9  rota   120 mm
   +2161 ms T        D/C/E/F  86  72  34  94  komut  749/ 750  yon    +99 rota    +90 hata   +9  rota   120 mm
   +2172 ms T        D/C/E/F  96  74  36  97  komut  734/ 765  yon    +99 rota    +90 hata   +8  rota   120 mm
   +2182 ms T        D/C/E/F  95  72  37  98  komut  731/ 768  yon    +98 rota    +90 hata   +8  rota   120 mm
   +2192 ms T        D/C/E/F  93  72  36  97  komut  723/ 776  yon    +98 rota    +90 hata   +8  rota   120 mm
   +2203 ms T        D/C/E/F  99  76  36  96  komut  729/ 770  yon    +98 rota    +90 hata   +7  rota   120 mm
   +2213 ms T        D/C/E/F 100  78  35 100  komut  732/ 767  yon    +97 rota    +90 hata   +7  rota   120 mm
   +2223 ms T        D/C/E/F 100  78  32 100  komut  740/ 759  yon    +97 rota    +90 hata   +6  rota   120 mm
   +2235 ms T        D/C/E/F 100  76  28  98  komut  747/ 752  yon    +96 rota    +90 hata   +6  rota   120 mm
   +2245 ms T        D/C/E/F 100  76  25  96  komut  760/ 739  yon    +96 rota    +90 hata   +6  rota   120 mm
   +2255 ms T        D/C/E/F 100  79  24  99  komut  772/ 727  yon    +96 rota    +90 hata   +6  rota   121 mm
   +2267 ms T        D/C/E/F 100  83  25 100  komut  778/ 721  yon    +96 rota    +90 hata   +5  rota   128 mm
   +2291 ms T        D/C/E/F 100  85  25 100  komut  790/ 709  yon    +95 rota    +90 hata   +5  rota   128 mm
   +2301 ms T        D/C/E/F 100  82  34 100  komut  777/ 722  yon    +95 rota    +90 hata   +5  rota   128 mm
   +2312 ms T        D/C/E/F 100  79  35 100  komut  773/ 726  yon    +95 rota    +90 hata   +5  rota   128 mm
   +2323 ms T        D/C/E/F 100  76  35  99  komut  768/ 731  yon    +95 rota    +90 hata   +5  rota   128 mm
   +2333 ms T        D/C/E/F 100  74  36 100  komut  761/ 738  yon    +95 rota    +90 hata   +4  rota   128 mm
   +2346 ms T        D/C/E/F 100  76  36 100  komut  760/ 739  yon    +95 rota    +90 hata   +4  rota   128 mm
   +2357 ms T        D/C/E/F 100  78  36 100  komut  762/ 737  yon    +94 rota    +90 hata   +4  rota   128 mm
   +2367 ms T        D/C/E/F 100  78  31  99  komut  766/ 733  yon    +94 rota    +90 hata   +4  rota   128 mm
   +2379 ms T        D/C/E/F 100  79  31 100  komut  765/ 734  yon    +94 rota    +90 hata   +3  rota   128 mm
   +2390 ms T        D/C/E/F 100  81  30 100  komut  767/ 732  yon    +94 rota    +90 hata   +3  rota   128 mm
   +2401 ms T        D/C/E/F 100  83  27 100  komut  772/ 727  yon    +93 rota    +90 hata   +3  rota   128 mm
   +2413 ms T        D/C/E/F 100  81  23 100  komut  777/ 722  yon    +93 rota    +90 hata   +3  rota   128 mm
   +2423 ms T        D/C/E/F 100  79  18  97  komut  776/ 723  yon    +93 rota    +90 hata   +3  rota   128 mm
   +2433 ms T        D/C/E/F 100  81  15  99  komut  784/ 715  yon    +93 rota    +90 hata   +2  rota   128 mm
   +2444 ms T        D/C/E/F 100  86  10 100  komut  796/ 703  yon    +92 rota    +90 hata   +2  rota   128 mm
   +2454 ms T        D/C/E/F 100  83   8  98  komut  795/ 704  yon    +92 rota    +90 hata   +2  rota   128 mm
   +2465 ms T        D/C/E/F 100  86   6  95  komut  795/ 704  yon    +92 rota    +90 hata   +2  rota   128 mm
   +2476 ms T        D/C/E/F 100  94   4  98  komut  808/ 691  yon    +92 rota    +90 hata   +1  rota   128 mm
   +2486 ms T        D/C/E/F 100  99   2 100  komut  814/ 685  yon    +92 rota    +90 hata   +1  rota   128 mm
   +2497 ms T        D/C/E/F 100  98   0 100  komut  810/ 689  yon    +91 rota    +90 hata   +1  rota   128 mm
   +2508 ms T        D/C/E/F 100  97   0  94  komut  802/ 697  yon    +91 rota    +90 hata   +1  rota   128 mm
   +2519 ms T        D/C/E/F  98  98   0  96  komut  800/ 699  yon    +91 rota    +91 hata   +0  rota   128 mm
   +2529 ms T        D/C/E/F  99 100   0  98  komut  796/ 703  yon    +90 rota    +90 hata   +0  rota   134 mm
   +2542 ms T        D/C/E/F  98 100   0  98  komut  788/ 711  yon    +90 rota    +90 hata   +0  rota   144 mm
   +2552 ms T        D/C/E/F  97 100   0  95  komut  786/ 713  yon    +90 rota    +89 hata   +0  rota   151 mm
   +2563 ms T        D/C/E/F  99 100   0  98  komut  779/ 720  yon    +89 rota    +89 hata   -0  rota   152 mm
   +2574 ms T        D/C/E/F 100 100   7 100  komut  769/ 730  yon    +89 rota    +89 hata   -0  rota   159 mm
   +2586 ms T        D/C/E/F 100 100  20 100  komut  745/ 754  yon    +88 rota    +88 hata   -0  rota   168 mm
   +2596 ms T        D/C/E/F  98 100  35 100  komut  731/ 768  yon    +88 rota    +88 hata   -1  rota   175 mm
   +2607 ms T        D/C/E/F  99 100  53 100  komut  712/ 787  yon    +87 rota    +88 hata   -1  rota   176 mm
   +2618 ms T        D/C/E/F 100 100  67 100  komut  701/ 798  yon    +87 rota    +88 hata   -2  rota   176 mm
   +2629 ms T        D/C/E/F 100 100  83 100  komut  690/ 809  yon    +86 rota    +88 hata   -2  rota   176 mm
   +2639 ms T        D/C/E/F 100 100  91  99  komut  688/ 811  yon    +86 rota    +88 hata   -3  rota   176 mm
   +2650 ms T        D/C/E/F 100 100  94  95  komut  699/ 800  yon    +85 rota    +88 hata   -3  rota   176 mm
   +2661 ms T        D/C/E/F 100 100  90  94  komut  705/ 794  yon    +85 rota    +88 hata   -3  rota   176 mm
   +2672 ms T        D/C/E/F 100 100  73  97  komut  739/ 760  yon    +85 rota    +88 hata   -4  rota   176 mm
   +2682 ms T        D/C/E/F 100 100  47  95  komut  777/ 722  yon    +84 rota    +88 hata   -4  rota   176 mm
   +2693 ms T        D/C/E/F 100 100  22 100  komut  825/ 674  yon    +84 rota    +88 hata   -4  rota   176 mm
   +2704 ms T        D/C/E/F 100 100   0 100  komut  839/ 660  yon    +84 rota    +88 hata   -4  rota   176 mm
   +2716 ms T        D/C/E/F 100 100   0 100  komut  834/ 665  yon    +84 rota    +88 hata   -5  rota   176 mm
   +2727 ms T        D/C/E/F 100 100  16 100  komut  811/ 688  yon    +84 rota    +88 hata   -5  rota   176 mm
   +2737 ms T        D/C/E/F 100 100 100  57  komut  716/ 783  yon    +84 rota    +88 hata   -5  rota   176 mm
   +2744 ms SAG_BAS  D/C/E/F 100 100 100   0  komut  800/ 264  yon    +84 rota    +88 hata   -5  rota   176 mm
   +2755 ms SAG      D/C/E/F 100 100 100   4  komut  800/ 264  yon    +83 rota    +88 hata   -5  rota   176 mm
   +2765 ms SAG      D/C/E/F  95 100 100  69  komut  800/ 264  yon    +83 rota    +88 hata   -5  rota   176 mm
   +2775 ms SAG      D/C/E/F  84 100 100  99  komut  800/ 264  yon    +83 rota    +88 hata   -5  rota   176 mm
   +2785 ms SAG      D/C/E/F  78 100 100 100  komut  800/ 264  yon    +83 rota    +88 hata   -5  rota   176 mm
   +2795 ms SAG      D/C/E/F  78 100 100 100  komut  800/ 264  yon    +83 rota    +88 hata   -6  rota   176 mm
   +2805 ms SAG      D/C/E/F  69 100 100 100  komut  800/ 264  yon    +83 rota    +88 hata   -6  rota   176 mm
   +2816 ms SAG      D/C/E/F  67 100 100 100  komut  800/ 264  yon    +82 rota    +88 hata   -6  rota   176 mm
   +2826 ms SAG      D/C/E/F  68 100 100 100  komut  800/ 264  yon    +82 rota    +89 hata   -7  rota   176 mm
   +2836 ms SAG      D/C/E/F  85 100 100 100  komut  800/ 264  yon    +81 rota    +88 hata   -7  rota   176 mm
   +2846 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    +80 rota    +89 hata   -8  rota   177 mm
   +2856 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    +79 rota    +89 hata  -10  rota   183 mm
   +2866 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    +77 rota    +89 hata  -11  rota   189 mm
   +2876 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon    +75 rota    +89 hata  -14  rota   196 mm
   +2886 ms SAG      D/C/E/F  94 100 100 100  komut  800/ 264  yon    +73 rota    +90 hata  -17  rota   202 mm
   +2896 ms SAG      D/C/E/F  93 100 100 100  komut  800/ 264  yon    +71 rota    +90 hata  -19  rota   207 mm
   +2908 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon    +68 rota    +91 hata  -23  rota   213 mm
   +2918 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon    +65 rota    +92 hata  -27  rota   219 mm
   +2928 ms SAG      D/C/E/F  96 100 100 100  komut  800/ 264  yon    +62 rota    +92 hata  -30  rota   224 mm
   +2938 ms SAG      D/C/E/F  94 100 100 100  komut  800/ 264  yon    +60 rota    +89 hata  -30  rota   237 mm
   +2948 ms SAG      D/C/E/F  94 100 100  98  komut  800/ 264  yon    +57  (ROTADAN KOPUK)
   +2958 ms SAG      D/C/E/F  97 100 100 100  komut  800/ 264  yon    +54  (ROTADAN KOPUK)
   +2968 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon    +51  (ROTADAN KOPUK)
   +2979 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon    +47  (ROTADAN KOPUK)
   +2989 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon    +44  (ROTADAN KOPUK)
   +2999 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon    +41  (ROTADAN KOPUK)
   +3009 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    +38  (ROTADAN KOPUK)
   +3019 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon    +36  (ROTADAN KOPUK)
   +3029 ms SAG      D/C/E/F  96 100 100  98  komut  800/ 264  yon    +33  (ROTADAN KOPUK)
   +3039 ms SAG      D/C/E/F  97 100  99  96  komut  800/ 264  yon    +30  (ROTADAN KOPUK)
   +3049 ms SAG      D/C/E/F  98 100  98  96  komut  800/ 264  yon    +27  (ROTADAN KOPUK)
   +3059 ms SAG      D/C/E/F  98 100 100  97  komut  800/ 264  yon    +24  (ROTADAN KOPUK)
   +3069 ms SAG      D/C/E/F  98 100 100  96  komut  800/ 264  yon    +22  (ROTADAN KOPUK)
   +3079 ms SAG      D/C/E/F 100 100 100  75  komut  800/ 264  yon    +19  (ROTADAN KOPUK)
   +3105 ms SAG      D/C/E/F 100 100 100   0  komut  800/ 264  yon    +17  (ROTADAN KOPUK)
   +3116 ms SAG      D/C/E/F 100 100 100  36  komut  800/ 264  yon    +10  (ROTADAN KOPUK)
   +3126 ms SAG      D/C/E/F  99 100 100  85  komut  800/ 264  yon     +7  (ROTADAN KOPUK)
   +3136 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon     +5  (ROTADAN KOPUK)
   +3146 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon     +2  (ROTADAN KOPUK)
   +3158 ms SAG      D/C/E/F 100 100  89 100  komut  800/ 264  yon     -1  (ROTADAN KOPUK)
   +3168 ms SAG      D/C/E/F  98 100  29  99  komut  800/ 264  yon     -3  (ROTADAN KOPUK)
   +3170 ms SAG      D/C/E/F  98 100  29  99  komut  800/ 264  yon     -3  (ROTADAN KOPUK)
   +3180 ms SAG_BIT  D/C/E/F  99 100   0  97  komut -200/ 740  yon     -6  (ROTADAN KOPUK)
   +3192 ms T        D/C/E/F 100 100  11 100  komut -200/ 740  yon    -10  (ROTADAN KOPUK)
   +3205 ms T        D/C/E/F 100 100  75  95  komut -200/ 740  yon    -13  (ROTADAN KOPUK)
   +3215 ms T        D/C/E/F  93  64  93  92  komut -200/ 740  yon    -15  (ROTADAN KOPUK)
   +3227 ms T        D/C/E/F  96   5  93  90  komut  445/ 845  yon    -18  (ROTADAN KOPUK)
   +3240 ms T        D/C/E/F  98   0  93  89  komut  475/ 875  yon    -19  (ROTADAN KOPUK)
   +3250 ms T        D/C/E/F 100  56  93  88  komut  583/ 826  yon    -20  (ROTADAN KOPUK)
   +3262 ms T        D/C/E/F 100  78  92  87  komut  759/ 710  yon    -21  (ROTADAN KOPUK)
   +3274 ms T        D/C/E/F  99  83  94  89  komut  859/ 640  yon    -20  (ROTADAN KOPUK)
   +3285 ms T        D/C/E/F  96  78  93  89  komut  915/ 584  yon    -19  (ROTADAN KOPUK)
   +3297 ms T        D/C/E/F  96  62  94  89  komut  921/ 578  yon    -18  (ROTADAN KOPUK)
   +3307 ms T        D/C/E/F  96  45  96  91  komut  912/ 587  yon    -17  (ROTADAN KOPUK)
   +3319 ms T        D/C/E/F  99  25 100  94  komut  890/ 609  yon    -15  (ROTADAN KOPUK)
   +3331 ms T        D/C/E/F  99   0 100  97  komut  842/ 657  yon    -13  (ROTADAN KOPUK)
   +3341 ms T        D/C/E/F  93   0  98  95  komut  819/ 680  yon    -12  (ROTADAN KOPUK)
   +3351 ms T        D/C/E/F  90   0  93  91  komut  798/ 701  yon    -11  (ROTADAN KOPUK)
   +3362 ms T        D/C/E/F  87   5  89  90  komut  760/ 739  yon    -10  (ROTADAN KOPUK)
   +3373 ms T        D/C/E/F  87   9  88  84  komut  719/ 780  yon    -10  (ROTADAN KOPUK)
   +3384 ms T        D/C/E/F  88  11  88  85  komut  686/ 813  yon    -10  (ROTADAN KOPUK)
   +3395 ms T        D/C/E/F  90  16  87  87  komut  685/ 814  yon     -9  (ROTADAN KOPUK)
   +3406 ms T        D/C/E/F  89  25  88  90  komut  682/ 817  yon     -9  (ROTADAN KOPUK)
   +3417 ms T        D/C/E/F  91  49  89  90  komut  705/ 794  yon    -10  (ROTADAN KOPUK)
   +3427 ms T        D/C/E/F  92  65  90  92  komut  721/ 778  yon    -10  (ROTADAN KOPUK)
   +3440 ms T        D/C/E/F  92  82  90  93  komut  749/ 750  yon    -10  (ROTADAN KOPUK)
   +3450 ms T        D/C/E/F  93  96  88  93  komut  775/ 724  yon    -10  (ROTADAN KOPUK)
   +3460 ms T        D/C/E/F  94 100  83  95  komut  791/ 708  yon    -10  (ROTADAN KOPUK)
   +3473 ms T        D/C/E/F  93 100   1  94  komut  893/ 606  yon     -9  (ROTADAN KOPUK)
   +3483 ms T        D/C/E/F  92 100   0  89  komut  877/ 622  yon     -9  (ROTADAN KOPUK)
   +3493 ms T        D/C/E/F  93  99  34  44  komut  827/ 672  yon     -9  (ROTADAN KOPUK)
   +3503 ms SAG_BAS  D/C/E/F  97 100  84   0  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3513 ms SAG      D/C/E/F 100 100 100   0  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3523 ms SAG      D/C/E/F 100 100 100  44  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3533 ms SAG      D/C/E/F 100 100 100  91  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3543 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3553 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3563 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon     -9  (ROTADAN KOPUK)
   +3573 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon    -10  (ROTADAN KOPUK)
   +3583 ms SAG      D/C/E/F  96 100  97  99  komut  800/ 264  yon    -10  (ROTADAN KOPUK)
   +3593 ms SAG      D/C/E/F 100 100  98 100  komut  800/ 264  yon    -11  (ROTADAN KOPUK)
   +3603 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -13  (ROTADAN KOPUK)
   +3613 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -14  (ROTADAN KOPUK)
   +3623 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon    -16  (ROTADAN KOPUK)
   +3633 ms SAG      D/C/E/F  99 100  99 100  komut  800/ 264  yon    -18  (ROTADAN KOPUK)
   +3643 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -20  (ROTADAN KOPUK)
   +3653 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -23  (ROTADAN KOPUK)
   +3663 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon    -25  (ROTADAN KOPUK)
   +3673 ms SAG      D/C/E/F  97 100 100  96  komut  800/ 264  yon    -28  (ROTADAN KOPUK)
   +3683 ms SAG      D/C/E/F  94  98  95  93  komut  800/ 264  yon    -31  (ROTADAN KOPUK)
   +3693 ms SAG      D/C/E/F  92 100  94  97  komut  800/ 264  yon    -34  (ROTADAN KOPUK)
   +3703 ms SAG      D/C/E/F  95 100  98 100  komut  800/ 264  yon    -37  (ROTADAN KOPUK)
   +3713 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -40  (ROTADAN KOPUK)
   +3723 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 264  yon    -43  (ROTADAN KOPUK)
   +3733 ms SAG      D/C/E/F  98 100  99 100  komut  800/ 264  yon    -46  (ROTADAN KOPUK)
   +3744 ms SAG      D/C/E/F  98 100  99 100  komut  800/ 264  yon    -49  (ROTADAN KOPUK)
   +3754 ms SAG      D/C/E/F  99 100  97  99  komut  800/ 264  yon    -53  (ROTADAN KOPUK)
   +3765 ms SAG      D/C/E/F  98 100  99  98  komut  800/ 264  yon    -56  (ROTADAN KOPUK)
   +3777 ms SAG      D/C/E/F  96 100  98  97  komut  800/ 264  yon    -59  (ROTADAN KOPUK)
   +3789 ms SAG      D/C/E/F 100 100  98  93  komut  800/ 264  yon    -63  (ROTADAN KOPUK)
   +3799 ms SAG      D/C/E/F  98 100  99  66  komut  800/ 264  yon    -65  (ROTADAN KOPUK)
   +3809 ms SAG      D/C/E/F  98 100 100  22  komut  800/ 264  yon    -68  (ROTADAN KOPUK)
   +3819 ms SAG      D/C/E/F  99 100 100   0  komut  800/ 264  yon    -70  (ROTADAN KOPUK)
   +3829 ms SAG      D/C/E/F  99 100  99   0  komut  800/ 264  yon    -73  (ROTADAN KOPUK)
   +3839 ms SAG      D/C/E/F  98 100 100  28  komut  800/ 264  yon    -75  (ROTADAN KOPUK)
   +3849 ms SAG      D/C/E/F  98 100 100  98  komut  800/ 264  yon    -78  (ROTADAN KOPUK)
   +3859 ms SAG      D/C/E/F  97 100 100  98  komut  800/ 264  yon    -80  (ROTADAN KOPUK)
   +3869 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon    -83  (ROTADAN KOPUK)
   +3879 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -85  (ROTADAN KOPUK)
   +3889 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    -88  (ROTADAN KOPUK)
   +3899 ms SAG      D/C/E/F 100 100  61 100  komut  800/ 264  yon    -90  (ROTADAN KOPUK)
   +3903 ms SAG      D/C/E/F 100 100   6 100  komut  800/ 264  yon    -91  (ROTADAN KOPUK)
   +3914 ms SAG_BIT  D/C/E/F 100 100   0 100  komut -200/ 740  yon    -94  (ROTADAN KOPUK)
   +3932 ms T        D/C/E/F 100 100  94 100  komut -200/ 740  yon    -95  (ROTADAN KOPUK)
   +3943 ms T        D/C/E/F 100  91 100  98  komut -200/ 740  yon   -102  (ROTADAN KOPUK)
   +3954 ms T        D/C/E/F 100  24 100  97  komut -200/ 740  yon   -104  (ROTADAN KOPUK)
   +3964 ms T        D/C/E/F 100   0 100  95  komut  445/ 845  yon   -106  (ROTADAN KOPUK)
   +3974 ms T        D/C/E/F 100  14 100  91  komut  475/ 875  yon   -107  (ROTADAN KOPUK)
   +3984 ms T        D/C/E/F 100  59 100  89  komut  598/ 811  yon   -108  (ROTADAN KOPUK)
   +3995 ms T        D/C/E/F 100  93 100  94  komut  754/ 715  yon   -109  (ROTADAN KOPUK)
   +4006 ms T        D/C/E/F 100 100 100  95  komut  878/ 621  yon   -108  (ROTADAN KOPUK)
   +4018 ms T        D/C/E/F  99  92 100  92  komut  932/ 567  yon   -107  (ROTADAN KOPUK)
   +4028 ms T        D/C/E/F  97  73  98  91  komut  950/ 550  yon   -106  (ROTADAN KOPUK)
   +4039 ms T        D/C/E/F  96  52  99  92  komut  932/ 567  yon   -104  (ROTADAN KOPUK)
   +4050 ms T        D/C/E/F  97  30 100  95  komut  911/ 588  yon   -103  (ROTADAN KOPUK)
   +4062 ms T        D/C/E/F 100   8 100  97  komut  872/ 627  yon   -101  (ROTADAN KOPUK)
   +4072 ms T        D/C/E/F  91   0 100  98  komut  821/ 678  yon    -99  (ROTADAN KOPUK)
   +4084 ms T        D/C/E/F  84   0  98  97  komut  809/ 690  yon    -98  (ROTADAN KOPUK)
   +4094 ms T        D/C/E/F  82   0  94  90  komut  778/ 721  yon    -97  (ROTADAN KOPUK)
   +4104 ms T        D/C/E/F  84   5  93  90  komut  737/ 762  yon    -97  (ROTADAN KOPUK)
   +4115 ms T        D/C/E/F  88   6  96  91  komut  731/ 768  yon    -96  (ROTADAN KOPUK)
   +4125 ms T        D/C/E/F  91   6  95  91  komut  698/ 801  yon    -96  (ROTADAN KOPUK)
   +4135 ms T        D/C/E/F  89   7  94  90  komut  702/ 797  yon    -95  (ROTADAN KOPUK)
   +4147 ms T        D/C/E/F  88   7  94  90  komut  675/ 824  yon    -95  (ROTADAN KOPUK)
   +4159 ms T        D/C/E/F  89   7  96  92  komut  671/ 828  yon    -95  (ROTADAN KOPUK)
   +4169 ms T        D/C/E/F  89   6  97  92  komut  662/ 837  yon    -95  (ROTADAN KOPUK)
   +4179 ms T        D/C/E/F  88   4  97  95  komut  658/ 841  yon    -95  (ROTADAN KOPUK)
   +4189 ms T        D/C/E/F  92   2  98  96  komut  662/ 837  yon    -95  (ROTADAN KOPUK)
   +4200 ms T        D/C/E/F  94   0 100  97  komut  669/ 830  yon    -95  (ROTADAN KOPUK)
   +4212 ms T        D/C/E/F  92   0 100  98  komut  683/ 816  yon    -95  (ROTADAN KOPUK)
   +4222 ms T        D/C/E/F  96   0 100  96  komut  690/ 809  yon    -95  (ROTADAN KOPUK)
   +4232 ms T        D/C/E/F  99   0 100  95  komut  704/ 795  yon    -94  (ROTADAN KOPUK)
   +4243 ms T        D/C/E/F  99   0 100  98  komut  713/ 786  yon    -94  (ROTADAN KOPUK)
   +4253 ms T        D/C/E/F 100   0 100  98  komut  720/ 779  yon    -93  (ROTADAN KOPUK)
   +4264 ms T        D/C/E/F 100   0 100  99  komut  728/ 771  yon    -93  (ROTADAN KOPUK)
   +4275 ms T        D/C/E/F 100   0 100  99  komut  731/ 768  yon    -92  (ROTADAN KOPUK)
   +4286 ms T        D/C/E/F 100   2 100 100  komut  731/ 768  yon    -92  (ROTADAN KOPUK)
   +4297 ms T        D/C/E/F 100   6 100 100  komut  737/ 762  yon    -91  (ROTADAN KOPUK)
   +4307 ms T        D/C/E/F 100  12 100 100  komut  743/ 756  yon    -91  (ROTADAN KOPUK)
   +4319 ms T        D/C/E/F 100  20 100 100  komut  746/ 753  yon    -90  (ROTADAN KOPUK)
   +4330 ms T        D/C/E/F  99  29 100  98  komut  745/ 754  yon    -90  (ROTADAN KOPUK)
   +4340 ms T        D/C/E/F 100  46 100  98  komut  756/ 743  yon    -89  (ROTADAN KOPUK)
   +4350 ms T        D/C/E/F 100  56 100  99  komut  758/ 741  yon    -89  (ROTADAN KOPUK)
   +4362 ms T        D/C/E/F 100  66 100 100  komut  765/ 734  yon    -89  (ROTADAN KOPUK)
   +4373 ms T        D/C/E/F 100  74 100  98  komut  760/ 739  yon    -88  (ROTADAN KOPUK)
   +4383 ms T        D/C/E/F 100  83 100 100  komut  768/ 731  yon    -88  (ROTADAN KOPUK)
   +4394 ms T        D/C/E/F 100  89 100 100  komut  762/ 737  yon    -88 rota   -147 hata  +59  rota  2725 mm
   +4404 ms T        D/C/E/F 100  93 100 100  komut  765/ 734  yon    -88 rota   -142 hata  +54  rota  2734 mm
   +4416 ms T        D/C/E/F 100  94 100  97  komut  748/ 751  yon    -88 rota   -138 hata  +50  rota  2741 mm
   +4428 ms T        D/C/E/F 100  97 100  97  komut  761/ 738  yon    -88 rota   -133 hata  +45  rota  2750 mm
   +4438 ms T        D/C/E/F 100 100 100 100  komut  750/ 749  yon    -88 rota   -129 hata  +41  rota  2757 mm
   +4449 ms T        D/C/E/F 100 100 100 100  komut  747/ 752  yon    -88 rota   -125 hata  +37  rota  2764 mm
   +4460 ms T        D/C/E/F 100 100 100  99  komut  747/ 752  yon    -88 rota   -119 hata  +32  rota  2773 mm
   +4471 ms T        D/C/E/F 100 100 100 100  komut  741/ 758  yon    -88 rota   -115 hata  +27  rota  2780 mm
   +4484 ms T        D/C/E/F 100 100 100 100  komut  744/ 755  yon    -88 rota   -110 hata  +22  rota  2789 mm
   +4494 ms T        D/C/E/F 100 100 100 100  komut  742/ 757  yon    -88 rota   -105 hata  +17  rota  2797 mm
   +4504 ms T        D/C/E/F 100 100 100  98  komut  750/ 749  yon    -88 rota   -101 hata  +14  rota  2804 mm
   +4514 ms T        D/C/E/F  98 100 100  98  komut  745/ 754  yon    -88 rota    -98 hata  +10  rota  2811 mm
   +4525 ms T        D/C/E/F 100 100 100 100  komut  745/ 754  yon    -88 rota    -94 hata   +6  rota  2820 mm
   +4536 ms T        D/C/E/F 100 100 100  99  komut  749/ 750  yon    -88 rota    -92 hata   +4  rota  2827 mm
   +4547 ms T        D/C/E/F  98 100  98  99  komut  749/ 750  yon    -88 rota    -90 hata   +2  rota  2837 mm
   +4558 ms T        D/C/E/F  99 100 100 100  komut  751/ 748  yon    -88 rota    -89 hata   +1  rota  2844 mm
   +4569 ms T        D/C/E/F 100 100 100 100  komut  748/ 751  yon    -88 rota    -88 hata   +0  rota  2854 mm
   +4580 ms T        D/C/E/F 100 100 100 100  komut  750/ 749  yon    -88 rota    -88 hata   +0  rota  2862 mm
   +4591 ms T        D/C/E/F 100 100  97 100  komut  748/ 751  yon    -88 rota    -88 hata   +0  rota  2870 mm
   +4603 ms T        D/C/E/F 100 100  88 100  komut  761/ 738  yon    -88 rota    -88 hata   +1  rota  2878 mm
   +4614 ms T        D/C/E/F 100 100  87  99  komut  760/ 739  yon    -88 rota    -89 hata   +1  rota  2886 mm
   +4625 ms T        D/C/E/F 100 100  92 100  komut  755/ 744  yon    -88 rota    -89 hata   +1  rota  2894 mm
   +4635 ms T        D/C/E/F 100 100  97 100  komut  745/ 754  yon    -88 rota    -89 hata   +1  rota  2901 mm
   +4645 ms T        D/C/E/F 100 100 100 100  komut  741/ 758  yon    -88 rota    -89 hata   +1  rota  2908 mm
   +4671 ms T        D/C/E/F 100 100 100 100  komut  746/ 753  yon    -88 rota    -89 hata   +1  rota  2915 mm
   +4681 ms T        D/C/E/F  75  80 100 100  komut  714/ 785  yon    -88 rota    -89 hata   +0  rota  2933 mm
   +4691 ms T        D/C/E/F  72  46 100 100  komut  678/ 821  yon    -88 rota    -89 hata   +0  rota  2940 mm
   +4703 ms T        D/C/E/F  67  13 100  97  komut  647/ 852  yon    -88 rota    -89 hata   +0  rota  2949 mm
   +4713 ms T        D/C/E/F  95   0 100  97  komut  647/ 852  yon    -88 rota    -89 hata   +0  rota  2957 mm
   +4723 ms T        D/C/E/F 100  52 100  97  komut  714/ 785  yon    -88 rota    -88 hata   +0  rota  2963 mm
   +4735 ms T        D/C/E/F 100  99 100  98  komut  786/ 713  yon    -88 rota    -88 hata   +0  rota  2972 mm
   +4746 ms T        D/C/E/F  67 100 100  98  komut  793/ 706  yon    -88 rota    -88 hata   +0  rota  2979 mm
   +4750 ms SOL_BAS  D/C/E/F   9 100 100 100  komut  264/ 800  yon    -88 rota    -88 hata   +0  rota  2983 mm
   +4761 ms SOL      D/C/E/F   1 100 100 100  komut  264/ 800  yon    -88 rota    -88 hata   +0  rota  2991 mm
   +4771 ms SOL      D/C/E/F  49 100 100 100  komut  264/ 800  yon    -87 rota    -88 hata   +0  rota  2998 mm
   +4781 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -87 rota    -87 hata   -0  rota  3005 mm
   +4791 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon    -87 rota    -87 hata   -0  rota  3008 mm
   +4803 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon    -86 rota    -87 hata   +0  rota  3008 mm
   +4814 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon    -86 rota    -87 hata   +1  rota  3008 mm
   +4824 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon    -85 rota    -85 hata   -0  rota  3016 mm
   +4834 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon    -85 rota    -85 hata   +1  rota  3016 mm
   +4844 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -84 rota    -84 hata   +0  rota  3020 mm
   +4854 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -83 rota    -82 hata   -0  rota  3026 mm
   +4866 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -81 rota    -80 hata   -1  rota  3032 mm
   +4876 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -79 rota    -80 hata   +1  rota  3032 mm
   +4888 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -76 rota    -77 hata   +1  rota  3037 mm
   +4898 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -74 rota    -74 hata   +0  rota  3043 mm
   +4908 ms SOL      D/C/E/F 100 100  96  97  komut  264/ 800  yon    -72 rota    -71 hata   -1  rota  3049 mm
   +4918 ms SOL      D/C/E/F  99 100  95  92  komut  264/ 800  yon    -69 rota    -68 hata   -1  rota  3054 mm
   +4928 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon    -66 rota    -65 hata   -2  rota  3061 mm
   +4938 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -63 rota    -61 hata   -2  rota  3066 mm
   +4948 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -60 rota    -59 hata   -2  rota  3070 mm
   +4958 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon    -57 rota    -56 hata   -1  rota  3075 mm
   +4968 ms SOL      D/C/E/F 100 100  99  98  komut  264/ 800  yon    -54 rota    -53 hata   -1  rota  3079 mm
   +4980 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon    -51 rota    -50 hata   -1  rota  3085 mm
   +4992 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    -47 rota    -47 hata   -1  rota  3091 mm
   +5002 ms SOL      D/C/E/F  99 100 100 100  komut  264/ 800  yon    -44 rota    -44 hata   -1  rota  3096 mm
   +5013 ms SOL      D/C/E/F  98 100  96  98  komut  264/ 800  yon    -41 rota    -41 hata   -0  rota  3101 mm
   +5023 ms SOL      D/C/E/F  96 100  99  98  komut  264/ 800  yon    -38 rota    -38 hata   -0  rota  3105 mm
   +5033 ms SOL      D/C/E/F  97 100 100 100  komut  264/ 800  yon    -36 rota    -35 hata   -0  rota  3110 mm
   +5044 ms SOL      D/C/E/F 100 100  98  98  komut  264/ 800  yon    -33 rota    -33 hata   -0  rota  3116 mm
   +5056 ms SOL      D/C/E/F 100 100  93  91  komut  264/ 800  yon    -30 rota    -30 hata   -0  rota  3120 mm
   +5067 ms SOL      D/C/E/F  93  98  93  92  komut  264/ 800  yon    -27 rota    -27 hata   -0  rota  3125 mm
   +5077 ms SOL      D/C/E/F  88  99  92  92  komut  264/ 800  yon    -25 rota    -24 hata   -1  rota  3130 mm
   +5087 ms SOL      D/C/E/F  73 100  93  91  komut  264/ 800  yon    -22 rota    -21 hata   -1  rota  3134 mm
   +5097 ms SOL      D/C/E/F  73  98  93  90  komut  264/ 800  yon    -20 rota    -19 hata   -1  rota  3139 mm
   +5109 ms SOL      D/C/E/F  90 100  91  92  komut  264/ 800  yon    -17 rota    -15 hata   -2  rota  3145 mm
   +5120 ms SOL      D/C/E/F  93 100  94  93  komut  264/ 800  yon    -14 rota    -13 hata   -2  rota  3149 mm
   +5130 ms SOL      D/C/E/F 100 100  95  92  komut  264/ 800  yon    -12 rota    -10 hata   -1  rota  3154 mm
   +5142 ms SOL      D/C/E/F  99 100  91  93  komut  264/ 800  yon     -9 rota     -8 hata   -1  rota  3159 mm
   +5152 ms SOL      D/C/E/F  95  97  90  90  komut  264/ 800  yon     -7 rota     -6 hata   -1  rota  3163 mm
   +5162 ms SOL      D/C/E/F  96  97  91  88  komut  264/ 800  yon     -4 rota     -4 hata   -0  rota  3168 mm
   +5172 ms SOL      D/C/E/F  96 100  94  89  komut  264/ 800  yon     -2 rota     -3 hata   +1  rota  3173 mm
   +5182 ms SOL      D/C/E/F  97  98  95  90  komut  264/ 800  yon     +1 rota     -1 hata   +2  rota  3176 mm
   +5192 ms SOL      D/C/E/F  96  97  93  90  komut  264/ 800  yon     +3 rota     -2 hata   +5  rota  3176 mm
   +5202 ms SOL      D/C/E/F  96 100  95  92  komut  264/ 800  yon     +6 rota     -1 hata   +7  rota  3176 mm
   +5213 ms SOL      D/C/E/F  97 100  95  93  komut  264/ 800  yon     +8 rota     -1 hata  +10  rota  3176 mm
   +5224 ms SOL      D/C/E/F  99 100  94  94  komut  264/ 800  yon    +12 rota     -1 hata  +13  rota  3176 mm
   +5236 ms SOL      D/C/E/F  99 100  93  92  komut  264/ 800  yon    +15 rota     -1 hata  +16  rota  3176 mm
   +5246 ms SOL      D/C/E/F  98 100  72  90  komut  264/ 800  yon    +17 rota     -1 hata  +18  rota  3176 mm
   +5250 ms SOL      D/C/E/F  98 100  26  91  komut  264/ 800  yon    +18 rota     -1 hata  +19  rota  3176 mm
   +5260 ms SOL_BIT  D/C/E/F  98 100  27  92  komut  740/-200  yon    +21 rota     -1 hata  +22  rota  3176 mm
   +5272 ms T        D/C/E/F  99 100  87  93  komut  740/-200  yon    +24 rota     -2 hata  +26  rota  3176 mm
   +5282 ms T        D/C/E/F 100 100  97  96  komut  740/-200  yon    +26 rota     -1 hata  +27  rota  3176 mm
   +5292 ms T        D/C/E/F 100 100 100  95  komut  740/-200  yon    +28 rota     -1 hata  +29  rota  3176 mm
   +5302 ms T        D/C/E/F 100 100 100  54  komut  740/-200  yon    +30 rota     -1 hata  +32  rota  3176 mm
   +5304 ms SAG_BAS  D/C/E/F  99 100 100   0  komut  800/ 264  yon    +31 rota     -1 hata  +32  rota  3176 mm
   +5315 ms SAG      D/C/E/F  97 100 100  11  komut  800/ 264  yon    +33 rota     -0 hata  +33  rota  3176 mm
   +5326 ms SAG      D/C/E/F  95 100 100  62  komut  800/ 264  yon    +34 rota     -1 hata  +35  rota  3176 mm
   +5337 ms SAG      D/C/E/F  96 100 100  94  komut  800/ 264  yon    +35 rota     -1 hata  +36  rota  3176 mm
   +5347 ms SAG      D/C/E/F  97 100 100 100  komut  800/ 264  yon    +35 rota     -1 hata  +36  rota  3176 mm
   +5357 ms SAG      D/C/E/F  95 100 100 100  komut  800/ 264  yon    +34 rota     -1 hata  +35  rota  3176 mm
   +5367 ms SAG      D/C/E/F  95 100 100 100  komut  800/ 264  yon    +33 rota     -1 hata  +34  rota  3176 mm
   +5378 ms SAG      D/C/E/F  95 100 100  97  komut  800/ 264  yon    +31 rota     -1 hata  +32  rota  3176 mm
   +5388 ms SAG      D/C/E/F  93 100  98  66  komut  800/ 264  yon    +29 rota     -1 hata  +30  rota  3176 mm
   +5400 ms SAG      D/C/E/F  91 100  99  28  komut  800/ 264  yon    +26 rota     -1 hata  +28  rota  3176 mm
   +5410 ms SAG      D/C/E/F  93 100 100   0  komut  800/ 264  yon    +24 rota     -1 hata  +25  rota  3176 mm
   +5420 ms SAG      D/C/E/F  96 100 100   2  komut  800/ 264  yon    +21 rota     -1 hata  +22  rota  3176 mm
   +5432 ms SAG      D/C/E/F  95 100 100  38  komut  800/ 264  yon    +18 rota     -2 hata  +20  rota  3176 mm
   +5442 ms SAG      D/C/E/F  96 100 100  92  komut  800/ 264  yon    +15 rota     -1 hata  +16  rota  3176 mm
   +5452 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon    +12 rota     -2 hata  +14  rota  3176 mm
   +5462 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon     +9 rota     -1 hata  +10  rota  3176 mm
   +5472 ms SAG      D/C/E/F  95 100  70 100  komut  800/ 264  yon     +6 rota     -1 hata   +8  rota  3176 mm
   +5482 ms SAG      D/C/E/F  89  98  12  90  komut  800/ 264  yon     +4 rota     -1 hata   +5  rota  3176 mm
   +5483 ms SAG      D/C/E/F  89  98  12  90  komut  800/ 264  yon     +4 rota     -1 hata   +5  rota  3176 mm
   +5495 ms SAG_BIT  D/C/E/F  80  97   0  86  komut -200/ 740  yon     +0 rota     -1 hata   +1  rota  3176 mm
   +5507 ms T        D/C/E/F  63 100  26  90  komut -200/ 740  yon     -3 rota     -1 hata   -2  rota  3176 mm
   +5518 ms T        D/C/E/F  53 100  76  92  komut -200/ 740  yon     -5 rota     -1 hata   -4  rota  3176 mm
   +5528 ms T        D/C/E/F  91  96  96  90  komut -200/ 740  yon     -8 rota     -1 hata   -7  rota  3176 mm
   +5540 ms T        D/C/E/F  96  99  95  87  komut  445/ 845  yon    -10 rota     -2 hata   -7  rota  3176 mm
   +5569 ms T        D/C/E/F  93  98  92  85  komut  486/ 863  yon    -11 rota     -2 hata   -9  rota  3176 mm
   +5579 ms T        D/C/E/F  97 100  94  84  komut  748/ 661  yon    -13 rota     -2 hata  -11  rota  3176 mm
   +5590 ms T        D/C/E/F  95 100  93  86  komut  853/ 616  yon    -13 rota     -1 hata  -11  rota  3176 mm
   +5600 ms T        D/C/E/F  93  99  92  84  komut  921/ 578  yon    -12 rota     -1 hata  -10  rota  3176 mm
   +5610 ms T        D/C/E/F  91  97  91  84  komut  950/ 550  yon    -11 rota     -1 hata   -9  rota  3176 mm
   +5620 ms T        D/C/E/F  89  97  92  84  komut  950/ 550  yon     -9 rota     -1 hata   -8  rota  3176 mm
   +5630 ms T        D/C/E/F  92  99  96  87  komut  950/ 550  yon     -8 rota     -1 hata   -7  rota  3176 mm
   +5643 ms T        D/C/E/F  93 100  97  85  komut  950/ 550  yon     -6 rota     -1 hata   -5  rota  3176 mm
   +5653 ms T        D/C/E/F  87  99  94  83  komut  947/ 552  yon     -5 rota     -1 hata   -4  rota  3176 mm
   +5664 ms T        D/C/E/F  83  90  90  81  komut  911/ 588  yon     -4 rota     -1 hata   -2  rota  3176 mm
   +5675 ms T        D/C/E/F  81  76  89  82  komut  858/ 641  yon     -3 rota     -1 hata   -2  rota  3176 mm
   +5685 ms T        D/C/E/F  83  60  87  81  komut  808/ 691  yon     -2 rota     -1 hata   -1  rota  3176 mm
   +5697 ms T        D/C/E/F  87  65  92  82  komut  750/ 749  yon     -1 rota     -1 hata   -0  rota  3176 mm
   +5707 ms T        D/C/E/F  91  67  93  85  komut  748/ 751  yon     -1 rota     -1 hata   -0  rota  3176 mm
   +5718 ms T        D/C/E/F  87  64  91  84  komut  710/ 789  yon     -1 rota     -1 hata   -0  rota  3176 mm
   +5728 ms T        D/C/E/F  85  61  89  82  komut  696/ 803  yon     -1 rota     -1 hata   -0  rota  3176 mm
   +5738 ms T        D/C/E/F  88  54  90  83  komut  666/ 833  yon     -2 rota     -1 hata   -0  rota  3176 mm
   +5748 ms T        D/C/E/F  89  47  92  86  komut  655/ 844  yon     -2 rota     -1 hata   -1  rota  3176 mm
   +5760 ms T        D/C/E/F  89  38  91  85  komut  649/ 850  yon     -2 rota     -1 hata   -1  rota  3176 mm
   +5770 ms T        D/C/E/F  85  27  89  81  komut  645/ 854  yon     -2 rota     -1 hata   -1  rota  3176 mm
   +5782 ms T        D/C/E/F  85  19  88  80  komut  656/ 843  yon     -3 rota     -1 hata   -1  rota  3176 mm
   +5792 ms T        D/C/E/F  85  13  90  81  komut  659/ 840  yon     -3 rota     -1 hata   -1  rota  3176 mm
   +5803 ms T        D/C/E/F  95   6  95  89  komut  670/ 829  yon     -3 rota     -1 hata   -1  rota  3176 mm
   +5814 ms T        D/C/E/F  96   4  95  89  komut  678/ 821  yon     -3 rota     -1 hata   -1  rota  3176 mm
   +5826 ms T        D/C/E/F  92   3  93  88  komut  708/ 791  yon     -2 rota     -1 hata   -1  rota  3176 mm
   +5836 ms T        D/C/E/F  92   4  96  87  komut  714/ 785  yon     -2 rota     -1 hata   -1  rota  3176 mm
   +5847 ms T        D/C/E/F  96  32 100  90  komut  757/ 742  yon     -2 rota     -1 hata   -0  rota  3176 mm
   +5858 ms T        D/C/E/F  98  96 100  91  komut  854/ 645  yon     -1 rota     -1 hata   +0  rota  3176 mm
   +5869 ms T        D/C/E/F  94 100  98  88  komut  827/ 672  yon     -1 rota     -0 hata   -1  rota  3182 mm
   +5881 ms T        D/C/E/F  95  98  97  89  komut  830/ 669  yon     +0 rota     +1 hata   -0  rota  3184 mm
   +5891 ms T        D/C/E/F 100 100 100  95  komut  831/ 668  yon     +1 rota     +0 hata   +0  rota  3184 mm
   +5901 ms T        D/C/E/F 100 100 100  98  komut  820/ 679  yon     +1 rota     +1 hata   +0  rota  3187 mm
   +5914 ms T        D/C/E/F 100 100 100  95  komut  809/ 690  yon     +2 rota     +2 hata   +0  rota  3198 mm
   +5925 ms T        D/C/E/F 100 100 100  98  komut  796/ 703  yon     +2 rota     +2 hata   +0  rota  3200 mm
   +5936 ms T        D/C/E/F 100  88 100 100  komut  768/ 731  yon     +2 rota     +2 hata   +1  rota  3200 mm
   +5948 ms T        D/C/E/F 100  78 100 100  komut  740/ 759  yon     +2 rota     +2 hata   +1  rota  3200 mm
   +5959 ms T        D/C/E/F  99  76 100  94  komut  721/ 778  yon     +3 rota     +2 hata   +1  rota  3200 mm
   +5970 ms T        D/C/E/F  99  77 100  98  komut  721/ 778  yon     +3 rota     +2 hata   +1  rota  3200 mm
   +5981 ms T        D/C/E/F 100  82 100 100  komut  709/ 790  yon     +2 rota     +2 hata   +1  rota  3200 mm
   +5992 ms T        D/C/E/F 100  77 100 100  komut  702/ 797  yon     +2 rota     +2 hata   +1  rota  3200 mm
   +6003 ms T        D/C/E/F 100  70 100  98  komut  687/ 812  yon     +2 rota     +2 hata   +0  rota  3200 mm
   +6014 ms T        D/C/E/F 100  67 100  97  komut  680/ 819  yon     +2 rota     +2 hata   +0  rota  3205 mm
   +6024 ms T        D/C/E/F 100  67 100 100  komut  678/ 821  yon     +2 rota     +2 hata   +0  rota  3211 mm
   +6035 ms T        D/C/E/F 100  62 100 100  komut  672/ 827  yon     +1 rota     +1 hata   -0  rota  3220 mm
   +6047 ms T        D/C/E/F  98  44 100  96  komut  647/ 852  yon     +1 rota     +1 hata   -0  rota  3227 mm
   +6059 ms T        D/C/E/F  85   6  98  89  komut  613/ 886  yon     +1 rota     +1 hata   -1  rota  3232 mm
   +6070 ms T        D/C/E/F  94   0 100  98  komut  610/ 889  yon     +1 rota     +1 hata   -1  rota  3232 mm
   +6080 ms T        D/C/E/F 100   7 100 100  komut  633/ 866  yon     +0 rota     +1 hata   -1  rota  3232 mm
   +6090 ms T        D/C/E/F 100  46 100  98  komut  684/ 815  yon     +0 rota     +1 hata   -1  rota  3232 mm
   +6101 ms T        D/C/E/F  95  85  99  92  komut  750/ 749  yon     +0 rota     +1 hata   -1  rota  3238 mm
   +6111 ms T        D/C/E/F  58 100 100  97  komut  782/ 717  yon     +0 rota     +1 hata   -1  rota  3246 mm
   +6121 ms SOL_BAS  D/C/E/F   1 100 100 100  komut  264/ 800  yon     +0 rota     +1 hata   -1  rota  3253 mm
   +6131 ms SOL      D/C/E/F   6 100 100  97  komut  264/ 800  yon     +1 rota     +1 hata   -1  rota  3261 mm
   +6141 ms SOL      D/C/E/F  62 100 100  90  komut  264/ 800  yon     +1 rota     +1 hata   -1  rota  3268 mm
   +6151 ms SOL      D/C/E/F  96 100  98  90  komut  264/ 800  yon     +1 rota     +2 hata   -0  rota  3274 mm
   +6161 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon     +2 rota     +2 hata   +0  rota  3279 mm
   +6171 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon     +2 rota     +2 hata   +0  rota  3286 mm
   +6181 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon     +3 rota     +3 hata   +0  rota  3292 mm
   +6191 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon     +4 rota     +4 hata   +0  rota  3298 mm
   +6201 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon     +5 rota     +5 hata   +0  rota  3305 mm
   +6211 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon     +7 rota     +7 hata   -0  rota  3310 mm
   +6221 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon     +8 rota     +9 hata   -1  rota  3316 mm
   +6231 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +10 rota    +11 hata   -0  rota  3320 mm
   +6242 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon    +13 rota    +11 hata   +2  rota  3320 mm
   +6254 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon    +16 rota    +15 hata   +1  rota  3328 mm
   +6264 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +18 rota    +18 hata   +1  rota  3334 mm
   +6276 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +22 rota    +21 hata   +0  rota  3340 mm
   +6286 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +24 rota    +24 hata   +0  rota  3345 mm
   +6298 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +28 rota    +28 hata   -1  rota  3352 mm
   +6308 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +31 rota    +31 hata   -0  rota  3356 mm
   +6320 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +34 rota    +34 hata   +1  rota  3361 mm
   +6345 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +37 rota    +36 hata   +1  rota  3365 mm
   +6356 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +45 rota    +44 hata   +1  rota  3379 mm
   +6366 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +48 rota    +47 hata   +1  rota  3384 mm
   +6376 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +51 rota    +49 hata   +2  rota  3388 mm
   +6386 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +54 rota    +52 hata   +2  rota  3393 mm
   +6396 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon    +57 rota    +55 hata   +2  rota  3398 mm
   +6406 ms SOL      D/C/E/F  88 100 100  98  komut  264/ 800  yon    +59 rota    +58 hata   +2  rota  3402 mm
   +6417 ms SOL      D/C/E/F  47 100 100  97  komut  264/ 800  yon    +62 rota    +61 hata   +1  rota  3408 mm
   +6427 ms SOL      D/C/E/F  13 100 100  96  komut  264/ 800  yon    +65 rota    +64 hata   +1  rota  3412 mm
   +6437 ms SOL      D/C/E/F   0 100  99  96  komut  264/ 800  yon    +67 rota    +66 hata   +2  rota  3416 mm
   +6448 ms SOL      D/C/E/F   3 100 100  95  komut  264/ 800  yon    +70 rota    +68 hata   +2  rota  3421 mm
   +6458 ms SOL      D/C/E/F  35 100 100  98  komut  264/ 800  yon    +72 rota    +71 hata   +2  rota  3424 mm
   +6468 ms SOL      D/C/E/F  98 100 100  98  komut  264/ 800  yon    +75 rota    +73 hata   +2  rota  3429 mm
   +6479 ms SOL      D/C/E/F  98 100 100  98  komut  264/ 800  yon    +78 rota    +76 hata   +2  rota  3433 mm
   +6489 ms SOL      D/C/E/F  96 100 100  98  komut  264/ 800  yon    +80 rota    +78 hata   +2  rota  3438 mm
   +6499 ms SOL      D/C/E/F  99 100  98  95  komut  264/ 800  yon    +83 rota    +80 hata   +2  rota  3442 mm
   +6509 ms SOL      D/C/E/F  99  93  97  95  komut  264/ 800  yon    +85 rota    +83 hata   +3  rota  3447 mm
   +6515 ms SOL      D/C/E/F  99  46  97  95  komut  264/ 800  yon    +86 rota    +83 hata   +3  rota  3448 mm
   +6527 ms SOL_BIT  D/C/E/F  97   2 100  96  komut  740/-200  yon    +90 rota    +86 hata   +4  rota  3455 mm
   +6537 ms T        D/C/E/F  98   2  99  98  komut  740/-200  yon    +93 rota    +87 hata   +6  rota  3460 mm
   +6547 ms T        D/C/E/F  98  46  99  98  komut  740/-200  yon    +95 rota    +89 hata   +7  rota  3464 mm
   +6558 ms T        D/C/E/F  96  96  92  99  komut  740/-200  yon    +98 rota    +90 hata   +8  rota  3470 mm
   +6570 ms T        D/C/E/F  93 100  39  99  komut  845/ 445  yon   +100 rota    +91 hata  +10  rota  3474 mm
   +6580 ms T        D/C/E/F  93  97   0  96  komut  875/ 475  yon   +102 rota    +91 hata  +11  rota  3477 mm
   +6590 ms T        D/C/E/F  91  96   0  97  komut  905/ 505  yon   +103 rota    +91 hata  +12  rota  3480 mm
   +6601 ms T        D/C/E/F  93 100  10 100  komut  862/ 607  yon   +104 rota    +92 hata  +12  rota  3484 mm
   +6613 ms T        D/C/E/F  92 100  24 100  komut  758/ 741  yon   +104 rota    +91 hata  +13  rota  3490 mm
   +6624 ms T        D/C/E/F  91  97  18  96  komut  670/ 829  yon   +103 rota    +91 hata  +12  rota  3496 mm
   +6635 ms T        D/C/E/F  91  98   5  95  komut  635/ 864  yon   +102 rota    +91 hata  +11  rota  3502 mm
   +6646 ms T        D/C/E/F  91  98   0  94  komut  605/ 894  yon   +101 rota    +91 hata  +10  rota  3508 mm
   +6656 ms T        D/C/E/F  91  99   0  96  komut  587/ 912  yon    +99 rota    +91 hata   +9  rota  3513 mm
   +6669 ms T        D/C/E/F  91 100   5  97  komut  578/ 921  yon    +97 rota    +90 hata   +6  rota  3521 mm
   +6680 ms T        D/C/E/F  91  99  30  97  komut  551/ 948  yon    +95 rota    +90 hata   +5  rota  3527 mm
   +6690 ms T        D/C/E/F  91  98  62  97  komut  550/ 950  yon    +93 rota    +91 hata   +3  rota  3533 mm
   +6701 ms T        D/C/E/F  94  97  92  93  komut  550/ 950  yon    +92 rota    +91 hata   +1  rota  3541 mm
   +6713 ms T        D/C/E/F  94  89  94  91  komut  593/ 906  yon    +91 rota    +91 hata   -0  rota  3546 mm
   +6724 ms T        D/C/E/F  92  74  96  95  komut  622/ 877  yon    +90 rota    +92 hata   -2  rota  3555 mm
   +6736 ms T        D/C/E/F  95  61  97  95  komut  646/ 853  yon    +89 rota    +92 hata   -3  rota  3560 mm
   +6746 ms T        D/C/E/F  96  38  96  91  komut  653/ 846  yon    +89 rota    +93 hata   -4  rota  3567 mm
   +6756 ms T        D/C/E/F  93  19  95  89  komut  649/ 850  yon    +89 rota    +93 hata   -4  rota  3573 mm
   +6768 ms T        D/C/E/F  95   2  97  92  komut  675/ 824  yon    +89 rota    +93 hata   -4  rota  3579 mm
   +6779 ms T        D/C/E/F  96   0  94  92  komut  687/ 812  yon    +89 rota    +93 hata   -4  rota  3586 mm
   +6789 ms T        D/C/E/F  90   8  86  85  komut  734/ 765  yon    +89 rota    +93 hata   -4  rota  3592 mm
   +6799 ms T        D/C/E/F  88  42  80  90  komut  812/ 687  yon    +90 rota    +93 hata   -3  rota  3598 mm
   +6810 ms T        D/C/E/F  70  89  72  96  komut  874/ 625  yon    +90 rota    +92 hata   -2  rota  3605 mm
   +6818 ms SOL_BAS  D/C/E/F  32 100  71 100  komut  264/ 800  yon    +91 rota    +92 hata   -2  rota  3609 mm
   +6828 ms SOL      D/C/E/F   0 100  69  95  komut  264/ 800  yon    +91 rota    +92 hata   -1  rota  3615 mm
   +6838 ms SOL      D/C/E/F   0  96  78  87  komut  264/ 800  yon    +92 rota    +92 hata   -0  rota  3621 mm
   +6850 ms SOL      D/C/E/F   2 100  94  90  komut  264/ 800  yon    +92 rota    +92 hata   +1  rota  3629 mm
   +6861 ms SOL      D/C/E/F  34 100  99  94  komut  264/ 800  yon    +93 rota    +92 hata   +1  rota  3636 mm
   +6871 ms SOL      D/C/E/F  74 100  97  95  komut  264/ 800  yon    +94 rota    +92 hata   +2  rota  3641 mm
   +6881 ms SOL      D/C/E/F  96 100  93  92  komut  264/ 800  yon    +94 rota    +92 hata   +3  rota  3648 mm
   +6891 ms SOL      D/C/E/F  95  99  92  93  komut  264/ 800  yon    +95 rota    +92 hata   +3  rota  3653 mm
   +6901 ms SOL      D/C/E/F 100 100  97  98  komut  264/ 800  yon    +96 rota    +92 hata   +4  rota  3661 mm
   +6914 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon    +96 rota    +92 hata   +5  rota  3666 mm
   +6925 ms SOL      D/C/E/F  97 100  97  94  komut  264/ 800  yon    +97 rota    +92 hata   +6  rota  3672 mm
   +6936 ms SOL      D/C/E/F  94  99  92  89  komut  264/ 800  yon    +99 rota    +92 hata   +7  rota  3679 mm
   +6948 ms SOL      D/C/E/F  99 100  96  93  komut  264/ 800  yon   +100 rota    +92 hata   +9  rota  3685 mm
   +6958 ms SOL      D/C/E/F 100 100  98  95  komut  264/ 800  yon   +102 rota    +91 hata  +11  rota  3691 mm
   +6968 ms SOL      D/C/E/F  99 100  97  92  komut  264/ 800  yon   +104 rota    +92 hata  +12  rota  3695 mm
   +6979 ms SOL      D/C/E/F  98 100  97  94  komut  264/ 800  yon   +106 rota    +92 hata  +14  rota  3701 mm
   +6991 ms SOL      D/C/E/F  99 100  98  95  komut  264/ 800  yon   +109 rota    +92 hata  +17  rota  3709 mm
   +7001 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon   +111 rota    +92 hata  +20  rota  3714 mm
   +7011 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +114 rota    +92 hata  +22  rota  3720 mm
   +7021 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon   +117 rota    +92 hata  +25  rota  3725 mm
   +7031 ms SOL      D/C/E/F 100 100  99  94  komut  264/ 800  yon   +119 rota    +92 hata  +28  rota  3730 mm
   +7041 ms SOL      D/C/E/F 100 100  99  97  komut  264/ 800  yon   +122 rota    +91 hata  +31  rota  3735 mm
   +7051 ms SOL      D/C/E/F  28 100 100  99  komut  264/ 800  yon   +125 rota    +94 hata  +32  rota  3736 mm
   +7061 ms SOL      D/C/E/F   0 100 100 100  komut  264/ 800  yon   +128 rota    +96 hata  +32  rota  3737 mm
   +7072 ms SOL      D/C/E/F   6 100 100  98  komut  264/ 800  yon   +131  (ROTADAN KOPUK)
   +7082 ms SOL      D/C/E/F  63 100 100 100  komut  264/ 800  yon   +134  (ROTADAN KOPUK)
   +7095 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +138  (ROTADAN KOPUK)
   +7105 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +141  (ROTADAN KOPUK)
   +7117 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +145  (ROTADAN KOPUK)
   +7128 ms SOL      D/C/E/F 100  62 100 100  komut  264/ 800  yon   +148  (ROTADAN KOPUK)
   +7132 ms SOL      D/C/E/F 100   3 100 100  komut  264/ 800  yon   +149  (ROTADAN KOPUK)
   +7142 ms SOL_BIT  D/C/E/F 100   0 100  97  komut  740/-200  yon   +152  (ROTADAN KOPUK)
   +7152 ms T        D/C/E/F  99  45 100  95  komut  740/-200  yon   +155  (ROTADAN KOPUK)
   +7164 ms T        D/C/E/F  96  97  95  97  komut  740/-200  yon   +158  (ROTADAN KOPUK)
   +7176 ms T        D/C/E/F  97 100  43 100  komut  740/-200  yon   +161  (ROTADAN KOPUK)
   +7186 ms T        D/C/E/F  99 100   0 100  komut  740/-200  yon   +163  (ROTADAN KOPUK)
   +7208 ms T        D/C/E/F  91 100  26  93  komut  866/ 483  yon   +166  (ROTADAN KOPUK)
   +7220 ms T        D/C/E/F  92 100  87  98  komut  706/ 703  yon   +167  (ROTADAN KOPUK)
   +7230 ms T        D/C/E/F  92 100  94  97  komut  680/ 789  yon   +166  (ROTADAN KOPUK)
   +7241 ms T        D/C/E/F  90 100  89  94  komut  623/ 876  yon   +166  (ROTADAN KOPUK)
   +7252 ms T        D/C/E/F  87  97  81  90  komut  564/ 935  yon   +165  (ROTADAN KOPUK)
   +7264 ms T        D/C/E/F  89  97  65  90  komut  563/ 936  yon   +163  (ROTADAN KOPUK)
   +7274 ms T        D/C/E/F  93 100  49  92  komut  563/ 936  yon   +162  (ROTADAN KOPUK)
   +7287 ms T        D/C/E/F  99 100   7  98  komut  608/ 891  yon   +160  (ROTADAN KOPUK)
   +7298 ms T        D/C/E/F  95 100   0  94  komut  634/ 865  yon   +158  (ROTADAN KOPUK)
   +7308 ms T        D/C/E/F  95 100   0  88  komut  663/ 836  yon   +157  (ROTADAN KOPUK)
   +7319 ms T        D/C/E/F  96  98   0  84  komut  699/ 800  yon   +155  (ROTADAN KOPUK)
   +7330 ms T        D/C/E/F  92  97   0  84  komut  743/ 756  yon   +154  (ROTADAN KOPUK)
   +7342 ms T        D/C/E/F  93  98   4  91  komut  771/ 728  yon   +154  (ROTADAN KOPUK)
   +7352 ms T        D/C/E/F  95 100   6  92  komut  807/ 692  yon   +153  (ROTADAN KOPUK)
   +7363 ms T        D/C/E/F  92 100   5  88  komut  831/ 668  yon   +153  (ROTADAN KOPUK)
   +7374 ms T        D/C/E/F  86  96   4  87  komut  834/ 665  yon   +153  (ROTADAN KOPUK)
   +7384 ms T        D/C/E/F  87  97   2  87  komut  850/ 649  yon   +153  (ROTADAN KOPUK)
   +7396 ms T        D/C/E/F  91  98   0  90  komut  847/ 652  yon   +153  (ROTADAN KOPUK)
   +7407 ms T        D/C/E/F  92  99   0  90  komut  840/ 659  yon   +153  (ROTADAN KOPUK)
   +7418 ms T        D/C/E/F  92  99   0  92  komut  823/ 676  yon   +153  (ROTADAN KOPUK)
   +7429 ms T        D/C/E/F  94 100   0  92  komut  804/ 695  yon   +153  (ROTADAN KOPUK)
   +7440 ms T        D/C/E/F  98 100   0  95  komut  789/ 710  yon   +152  (ROTADAN KOPUK)
   +7450 ms T        D/C/E/F  96 100   0  97  komut  778/ 721  yon   +152  (ROTADAN KOPUK)
   +7460 ms T        D/C/E/F  95 100   0  96  komut  769/ 730  yon   +152  (ROTADAN KOPUK)
   +7470 ms T        D/C/E/F  94 100   3  96  komut  754/ 745  yon   +151  (ROTADAN KOPUK)
   +7480 ms T        D/C/E/F  95 100   8  96  komut  744/ 755  yon   +150  (ROTADAN KOPUK)
   +7490 ms T        D/C/E/F  98 100  16  98  komut  729/ 770  yon   +150  (ROTADAN KOPUK)
   +7502 ms T        D/C/E/F  96 100  35  97  komut  711/ 788  yon   +149  (ROTADAN KOPUK)
   +7513 ms T        D/C/E/F  98 100  47  94  komut  704/ 795  yon   +148  (ROTADAN KOPUK)
   +7524 ms T        D/C/E/F 100 100  60  95  komut  696/ 803  yon   +148  (ROTADAN KOPUK)
   +7534 ms T        D/C/E/F 100 100  71  98  komut  695/ 804  yon   +147  (ROTADAN KOPUK)
   +7545 ms T        D/C/E/F 100 100  80  98  komut  702/ 797  yon   +147  (ROTADAN KOPUK)
   +7555 ms T        D/C/E/F 100 100  83  98  komut  714/ 785  yon   +146  (ROTADAN KOPUK)
   +7567 ms T        D/C/E/F  99 100  87  97  komut  721/ 778  yon   +146  (ROTADAN KOPUK)
   +7577 ms T        D/C/E/F  99 100  89  97  komut  729/ 770  yon   +146  (ROTADAN KOPUK)
   +7588 ms T        D/C/E/F  99 100  91  98  komut  742/ 757  yon   +146  (ROTADAN KOPUK)
   +7600 ms T        D/C/E/F  98 100  35  94  komut  818/ 681  yon   +146  (ROTADAN KOPUK)
   +7613 ms T        D/C/E/F  99 100   0 100  komut  874/ 625  yon   +146  (ROTADAN KOPUK)
   +7623 ms T        D/C/E/F 100 100   0 100  komut  871/ 628  yon   +146  (ROTADAN KOPUK)
   +7634 ms T        D/C/E/F 100  92  25  98  komut  826/ 673  yon   +146  (ROTADAN KOPUK)
   +7648 ms T        D/C/E/F  98  96  82  92  komut  747/ 752  yon   +146  (ROTADAN KOPUK)
   +7659 ms T        D/C/E/F 100 100 100  50  komut  747/ 752  yon   +146  (ROTADAN KOPUK)
   +7663 ms SAG_BAS  D/C/E/F 100 100 100   3  komut  800/ 264  yon   +146  (ROTADAN KOPUK)
   +7673 ms SAG      D/C/E/F 100 100 100   0  komut  800/ 264  yon   +146  (ROTADAN KOPUK)
   +7683 ms SAG      D/C/E/F 100 100 100  18  komut  800/ 264  yon   +146  (ROTADAN KOPUK)
   +7693 ms SAG      D/C/E/F  97 100 100  68  komut  800/ 264  yon   +146  (ROTADAN KOPUK)
   +7703 ms SAG      D/C/E/F 100 100 100  92  komut  800/ 264  yon   +146  (ROTADAN KOPUK)
   +7714 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 264  yon   +146 rota    +92 hata  +54  rota  3801 mm
   +7724 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 264  yon   +145 rota    +92 hata  +54  rota  3807 mm
   +7734 ms SAG      D/C/E/F  99 100 100  97  komut  800/ 264  yon   +145 rota    +92 hata  +53  rota  3813 mm
   +7744 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon   +144 rota    +92 hata  +53  rota  3818 mm
   +7755 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +143 rota    +92 hata  +52  rota  3824 mm
```

### 2. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (10.33 - 13.62 sn)
Yer: rota 4784 mm: onceki eleman 21 L90C (56 mm geride), sonraki 20 L90C (8 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotada 2080 mm ILERIYE atladi: bir bolumu kestirdi
- kopus aninda robotun yonu rotadan -78 derece farkli
- geri girdigi yer: rota 7624 mm, eleman 13 X'den 144 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 760 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SAG dondu (-110 derece, 516 ms); burada beklenen eleman 19 L90S (+91 derece)
- donusu tetikleyen okuma D/C/E/F = 98/100/100/35
- olaydan once cizgi: -53 ms robotun SOLUNDA 40 mm, -42 ms robotun SOLUNDA 40 mm, -31 ms robotun SOLUNDA 40 mm
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
- TESHIS: cizgi az once robotun SOL tarafindaydi ama robot SAG dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -108 ms T        D/C/E/F 100  99 100 100  komut  773/ 726  yon    +93 rota    +93 hata   +0  rota  4781 mm
     -98 ms T        D/C/E/F 100 100 100 100  komut  768/ 731  yon    +93 rota    +93 hata   -0  rota  4784 mm
     -85 ms T        D/C/E/F 100 100 100 100  komut  768/ 731  yon    +93 rota    +93 hata   -0  rota  4784 mm
     -75 ms T        D/C/E/F 100 100 100 100  komut  764/ 735  yon    +93 rota    +93 hata   +0  rota  4784 mm
     -64 ms T        D/C/E/F  83 100 100 100  komut  762/ 737  yon    +93 rota    +93 hata   +0  rota  4784 mm
     -53 ms T        D/C/E/F  62 100 100 100  komut  755/ 744  yon    +93 rota    +93 hata   +0  rota  4784 mm
     -42 ms T        D/C/E/F  62 100 100 100  komut  750/ 749  yon    +93 rota    +93 hata   +0  rota  4784 mm
     -31 ms T        D/C/E/F  76 100 100 100  komut  746/ 753  yon    +93 rota    +93 hata   +0  rota  4784 mm
     -20 ms T        D/C/E/F 100 100 100 100  komut  746/ 753  yon    +93 rota    +93 hata   +0  rota  4784 mm
     -10 ms T        D/C/E/F 100 100 100 100  komut  739/ 760  yon    +93 rota    +93 hata   +0  rota  4784 mm
      +0 ms T        D/C/E/F  97 100 100  99  komut  737/ 762  yon    +93 rota    +93 hata   +0  rota  4784 mm
     +11 ms SOL_BAS  D/C/E/F  24  43 100 100  komut  168/ 800  yon    +93 rota    +93 hata   +0  rota  4784 mm
     +22 ms SOL      D/C/E/F   0   0 100 100  komut  168/ 800  yon    +93 rota    +93 hata   -0  rota  4784 mm
     +34 ms SOL      D/C/E/F  35  28 100 100  komut  168/ 800  yon    +93 rota    +93 hata   -0  rota  4784 mm
     +44 ms SOL      D/C/E/F  97  97 100  98  komut  168/ 800  yon    +93 rota    +93 hata   -0  rota  4784 mm
     +67 ms SOL      D/C/E/F  98 100  99  96  komut  168/ 800  yon    +93 rota    +93 hata   -0  rota  4784 mm
     +77 ms SOL      D/C/E/F 100 100  97  95  komut  168/ 800  yon    +93 rota    +93 hata   +0  rota  4784 mm
     +87 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon    +94 rota    +93 hata   +0  rota  4784 mm
     +97 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon    +94 rota    +94 hata   +0  rota  4789 mm
    +109 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon    +95 rota    +95 hata   +0  rota  4795 mm
    +119 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon    +97 rota    +97 hata   +0  rota  4801 mm
    +129 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon    +99 rota    +99 hata   -0  rota  4806 mm
    +139 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +101 rota   +101 hata   -0  rota  4812 mm
    +149 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +104 rota   +104 hata   -0  rota  4817 mm
    +159 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +107 rota   +107 hata   -0  rota  4823 mm
    +169 ms SOL      D/C/E/F 100 100 100  92  komut  168/ 800  yon   +110 rota   +110 hata   -0  rota  4829 mm
    +181 ms SOL      D/C/E/F 100 100  98  92  komut  168/ 800  yon   +114 rota   +114 hata   +0  rota  4834 mm
    +192 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +118 rota   +117 hata   +1  rota  4840 mm
    +202 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +121 rota   +120 hata   +2  rota  4846 mm
    +212 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +125 rota   +123 hata   +1  rota  4852 mm
    +222 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +128 rota   +127 hata   +1  rota  4860 mm
    +233 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +132 rota   +131 hata   +1  rota  4865 mm
    +243 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +136 rota   +133 hata   +2  rota  4870 mm
    +253 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +139 rota   +137 hata   +2  rota  4876 mm
    +263 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +142 rota   +142 hata   +0  rota  4886 mm
    +275 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +147 rota   +146 hata   +1  rota  4891 mm
    +287 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +150 rota   +148 hata   +2  rota  4896 mm
    +297 ms SOL      D/C/E/F  90 100 100 100  komut  168/ 800  yon   +153 rota   +152 hata   +1  rota  4902 mm
    +307 ms SOL      D/C/E/F  86 100 100  99  komut  168/ 800  yon   +156 rota   +157 hata   -1  rota  4910 mm
    +317 ms SOL      D/C/E/F  94 100 100  98  komut  168/ 800  yon   +159 rota   +160 hata   -1  rota  4915 mm
    +327 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +162 rota   +162 hata   -0  rota  4919 mm
    +337 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +164 rota   +164 hata   -0  rota  4922 mm
    +347 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +167 rota   +166 hata   +0  rota  4926 mm
    +357 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +169 rota   +168 hata   +1  rota  4931 mm
    +369 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +173 rota   +171 hata   +2  rota  4935 mm
    +379 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +175 rota   +174 hata   +1  rota  4945 mm
    +390 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +178 rota   +179 hata   -1  rota  4957 mm
    +400 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +181 rota   +181 hata   -0  rota  5030 mm
    +410 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +184 rota   +182 hata   +1  rota  5170 mm
    +420 ms SOL      D/C/E/F 100 100 100  93  komut  168/ 800  yon   +186 rota   +183 hata   +4  rota  5339 mm
    +430 ms SOL      D/C/E/F 100 100 100  92  komut  168/ 800  yon   +189 rota   +184 hata   +5  rota  5438 mm
    +440 ms SOL      D/C/E/F 100 100 100  94  komut  168/ 800  yon   +192 rota   +185 hata   +7  rota  5507 mm
    +450 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +195 rota   +188 hata   +8  rota  5510 mm
    +460 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +198 rota   +191 hata   +8  rota  5514 mm
    +473 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +202 rota   +196 hata   +6  rota  5520 mm
    +483 ms SOL      D/C/E/F  54 100 100  98  komut  168/ 800  yon   +205 rota   +202 hata   +4  rota  5523 mm
    +493 ms SOL      D/C/E/F   2 100 100  99  komut  168/ 800  yon   +208 rota   +207 hata   +1  rota  5527 mm
    +503 ms SOL      D/C/E/F   1 100 100  96  komut  168/ 800  yon   +212 rota   +215 hata   -3  rota  5532 mm
    +513 ms SOL      D/C/E/F  57 100 100  96  komut  168/ 800  yon   +215 rota   +221 hata   -6  rota  5535 mm
    +525 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +219 rota   +223 hata   -4  rota  5536 mm
    +535 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +222 rota   +223 hata   -0  rota  5536 mm
    +545 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +226 rota   +227 hata   -1  rota  5538 mm
    +550 ms SOL      D/C/E/F 100  40 100  98  komut  168/ 800  yon   +227 rota   +230 hata   -3  rota  5540 mm
    +560 ms SOL_BIT  D/C/E/F 100   0 100  99  komut  740/-200  yon   +231 rota   +237 hata   -6  rota  5544 mm
    +570 ms T        D/C/E/F 100  37 100  97  komut  740/-200  yon   +234 rota   +237 hata   -3  rota  5544 mm
    +580 ms T        D/C/E/F 100 100 100  99  komut  740/-200  yon   +238 rota   +238 hata   -0  rota  5544 mm
    +590 ms T        D/C/E/F 100 100  63  99  komut  740/-200  yon   +240 rota   +237 hata   +3  rota  5544 mm
    +600 ms T        D/C/E/F  93 100   0 100  komut  740/-200  yon   +243 rota   +237 hata   +6  rota  5544 mm
    +611 ms T        D/C/E/F  88 100   9  96  komut  875/ 475  yon   +246 rota   +238 hata   +8  rota  5544 mm
    +622 ms T        D/C/E/F  85 100  65  97  komut  905/ 505  yon   +248 rota   +238 hata  +10  rota  5544 mm
    +632 ms T        D/C/E/F  85 100  97  98  komut  865/ 604  yon   +250 rota   +238 hata  +12  rota  5544 mm
    +642 ms T        D/C/E/F  88 100 100  98  komut  807/ 692  yon   +250 rota   +238 hata  +13  rota  5544 mm
    +655 ms T        D/C/E/F  90 100 100  96  komut  705/ 794  yon   +251 rota   +238 hata  +13  rota  5544 mm
    +666 ms T        D/C/E/F  89  98  97  96  komut  645/ 854  yon   +250 rota   +237 hata  +13  rota  5544 mm
    +678 ms T        D/C/E/F  88  97  95  89  komut  599/ 900  yon   +249 rota   +238 hata  +12  rota  5544 mm
    +689 ms T        D/C/E/F  88  97  92  89  komut  604/ 895  yon   +248 rota   +237 hata  +11  rota  5544 mm
    +701 ms T        D/C/E/F  91 100  99  95  komut  571/ 928  yon   +247 rota   +237 hata   +9  rota  5544 mm
    +711 ms T        D/C/E/F  94 100 100 100  komut  574/ 925  yon   +246 rota   +237 hata   +8  rota  5544 mm
    +722 ms T        D/C/E/F  96 100  86  97  komut  609/ 890  yon   +245 rota   +237 hata   +7  rota  5544 mm
    +732 ms T        D/C/E/F  92 100  72  91  komut  659/ 840  yon   +244 rota   +237 hata   +6  rota  5544 mm
    +744 ms T        D/C/E/F  97 100  69  95  komut  710/ 789  yon   +243 rota   +237 hata   +5  rota  5544 mm
    +754 ms T        D/C/E/F  98 100  62  94  komut  734/ 765  yon   +242 rota   +237 hata   +5  rota  5544 mm
    +764 ms T        D/C/E/F  95 100  64  93  komut  775/ 724  yon   +242 rota   +237 hata   +5  rota  5544 mm
    +775 ms T        D/C/E/F  90 100  65  93  komut  789/ 710  yon   +242 rota   +237 hata   +5  rota  5544 mm
    +786 ms T        D/C/E/F  91 100  71  93  komut  798/ 701  yon   +242 rota   +237 hata   +5  rota  5544 mm
    +797 ms T        D/C/E/F  94 100  81  94  komut  799/ 700  yon   +242 rota   +237 hata   +5  rota  5544 mm
    +808 ms T        D/C/E/F  91 100  89  92  komut  793/ 706  yon   +242 rota   +238 hata   +5  rota  5544 mm
    +819 ms T        D/C/E/F  92 100  96  93  komut  791/ 708  yon   +243 rota   +237 hata   +5  rota  5544 mm
    +829 ms T        D/C/E/F  98 100 100  96  komut  775/ 724  yon   +243 rota   +237 hata   +5  rota  5544 mm
    +840 ms T        D/C/E/F  99 100 100  97  komut  770/ 729  yon   +243 rota   +238 hata   +6  rota  5544 mm
    +850 ms T        D/C/E/F  96 100  97  94  komut  751/ 748  yon   +243 rota   +238 hata   +6  rota  5544 mm
    +861 ms T        D/C/E/F  93 100  96  90  komut  744/ 755  yon   +243 rota   +238 hata   +6  rota  5544 mm
    +872 ms T        D/C/E/F  95 100  99  91  komut  731/ 768  yon   +243 rota   +238 hata   +6  rota  5544 mm
    +883 ms T        D/C/E/F  96 100 100  95  komut  723/ 776  yon   +243 rota   +238 hata   +5  rota  5544 mm
    +905 ms T        D/C/E/F  96 100  98  95  komut  716/ 783  yon   +243 rota   +238 hata   +5  rota  5544 mm
    +917 ms T        D/C/E/F  98 100 100  96  komut  712/ 787  yon   +242 rota   +238 hata   +5  rota  5544 mm
    +930 ms T        D/C/E/F  96 100 100  95  komut  717/ 782  yon   +242 rota   +238 hata   +4  rota  5544 mm
    +941 ms T        D/C/E/F  93 100  96  91  komut  726/ 773  yon   +242 rota   +238 hata   +4  rota  5544 mm
    +952 ms T        D/C/E/F  98 100  98  95  komut  734/ 765  yon   +242 rota   +238 hata   +4  rota  5544 mm
    +962 ms T        D/C/E/F 100 100 100  98  komut  749/ 750  yon   +241 rota   +238 hata   +4  rota  5544 mm
    +973 ms T        D/C/E/F  99 100 100  96  komut  751/ 748  yon   +241 rota   +238 hata   +4  rota  5544 mm
    +983 ms T        D/C/E/F  94  99  97  91  komut  760/ 739  yon   +241 rota   +238 hata   +4  rota  5544 mm
    +994 ms T        D/C/E/F  93  95  94  90  komut  767/ 732  yon   +242 rota   +238 hata   +4  rota  5544 mm
   +1004 ms T        D/C/E/F  93  99  97  92  komut  772/ 727  yon   +242 rota   +238 hata   +4  rota  5544 mm
   +1014 ms T        D/C/E/F  97 100 100  98  komut  774/ 725  yon   +242 rota   +238 hata   +4  rota  5544 mm
   +1026 ms T        D/C/E/F  96 100 100  94  komut  774/ 725  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1038 ms T        D/C/E/F  96 100 100  90  komut  768/ 731  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1042 ms SAG_BAS  D/C/E/F  98 100 100  35  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1054 ms SAG      D/C/E/F 100 100 100   0  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1064 ms SAG      D/C/E/F  98 100 100  14  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1074 ms SAG      D/C/E/F  96 100  98  71  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1085 ms SAG      D/C/E/F  96 100 100  97  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1096 ms SAG      D/C/E/F  98 100 100  98  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1106 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +242 rota   +238 hata   +5  rota  5544 mm
   +1117 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +242 rota   +238 hata   +4  rota  5544 mm
   +1129 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +241 rota   +238 hata   +3  rota  5544 mm
   +1139 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +240 rota   +238 hata   +3  rota  5544 mm
   +1150 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +239 rota   +238 hata   +1  rota  5544 mm
   +1160 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +237 rota   +237 hata   +0  rota  5544 mm
   +1170 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +236 rota   +238 hata   -2  rota  5544 mm
   +1180 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +233 rota   +238 hata   -4  rota  5544 mm
   +1190 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +231 rota   +238 hata   -7  rota  5544 mm
   +1200 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +228 rota   +237 hata   -9  rota  5544 mm
   +1210 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +226 rota   +238 hata  -12  rota  5544 mm
   +1220 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +223 rota   +238 hata  -15  rota  5544 mm
   +1230 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +220 rota   +237 hata  -18  rota  5544 mm
   +1240 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +217 rota   +238 hata  -21  rota  5544 mm
   +1252 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +213 rota   +238 hata  -24  rota  5544 mm
   +1262 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +210 rota   +235 hata  -25  rota  5552 mm
   +1272 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +207  (ROTADAN KOPUK)
   +1282 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +204  (ROTADAN KOPUK)
   +1293 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +201  (ROTADAN KOPUK)
   +1303 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +198  (ROTADAN KOPUK)
   +1313 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +195  (ROTADAN KOPUK)
   +1323 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +192  (ROTADAN KOPUK)
   +1333 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +190  (ROTADAN KOPUK)
   +1343 ms SAG      D/C/E/F  95 100  99  99  komut  800/ 264  yon   +187  (ROTADAN KOPUK)
   +1355 ms SAG      D/C/E/F  95 100  98  97  komut  800/ 264  yon   +184  (ROTADAN KOPUK)
   +1365 ms SAG      D/C/E/F  96 100  98  98  komut  800/ 264  yon   +182  (ROTADAN KOPUK)
   +1376 ms SAG      D/C/E/F  95 100  99 100  komut  800/ 264  yon   +179  (ROTADAN KOPUK)
   +1386 ms SAG      D/C/E/F  94 100  96  98  komut  800/ 264  yon   +176  (ROTADAN KOPUK)
   +1396 ms SAG      D/C/E/F  96 100  99  98  komut  800/ 264  yon   +174  (ROTADAN KOPUK)
   +1408 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon   +171  (ROTADAN KOPUK)
   +1418 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 264  yon   +168  (ROTADAN KOPUK)
   +1428 ms SAG      D/C/E/F  97 100  99  98  komut  800/ 264  yon   +166  (ROTADAN KOPUK)
   +1439 ms SAG      D/C/E/F  95 100  99  96  komut  800/ 264  yon   +163  (ROTADAN KOPUK)
   +1449 ms SAG      D/C/E/F  95 100  99  88  komut  800/ 264  yon   +160  (ROTADAN KOPUK)
   +1459 ms SAG      D/C/E/F  96 100 100  43  komut  800/ 264  yon   +158  (ROTADAN KOPUK)
   +1471 ms SAG      D/C/E/F  98 100  99   1  komut  800/ 264  yon   +155  (ROTADAN KOPUK)
   +1483 ms SAG      D/C/E/F 100 100 100  40  komut  800/ 264  yon   +152  (ROTADAN KOPUK)
   +1493 ms SAG      D/C/E/F 100 100 100  92  komut  800/ 264  yon   +149  (ROTADAN KOPUK)
   +1505 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 264  yon   +146  (ROTADAN KOPUK)
   +1517 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 264  yon   +143  (ROTADAN KOPUK)
   +1527 ms SAG      D/C/E/F  99 100  99 100  komut  800/ 264  yon   +140  (ROTADAN KOPUK)
   +1537 ms SAG      D/C/E/F  99 100  94 100  komut  800/ 264  yon   +138  (ROTADAN KOPUK)
   +1545 ms SAG      D/C/E/F 100 100  35 100  komut  800/ 264  yon   +136  (ROTADAN KOPUK)
   +1558 ms SAG_BIT  D/C/E/F 100 100   0 100  komut -200/ 740  yon   +132  (ROTADAN KOPUK)
   +1570 ms T        D/C/E/F 100 100  83 100  komut -200/ 740  yon   +129  (ROTADAN KOPUK)
   +1580 ms T        D/C/E/F 100 100 100 100  komut -200/ 740  yon   +127  (ROTADAN KOPUK)
   +1592 ms T        D/C/E/F 100  64 100 100  komut -200/ 740  yon   +124  (ROTADAN KOPUK)
   +1605 ms T        D/C/E/F 100   4 100  98  komut  445/ 845  yon   +122  (ROTADAN KOPUK)
   +1617 ms T        D/C/E/F 100  43  98  90  komut  475/ 875  yon   +120  (ROTADAN KOPUK)
   +1628 ms T        D/C/E/F 100  76  97  91  komut  655/ 754  yon   +119  (ROTADAN KOPUK)
   +1639 ms T        D/C/E/F 100  97 100  92  komut  805/ 664  yon   +119  (ROTADAN KOPUK)
   +1651 ms T        D/C/E/F 100  96  97  94  komut  907/ 592  yon   +119  (ROTADAN KOPUK)
   +1662 ms T        D/C/E/F  96  82  93  87  komut  950/ 550  yon   +121  (ROTADAN KOPUK)
   +1673 ms T        D/C/E/F  93  60  92  87  komut  949/ 550  yon   +122  (ROTADAN KOPUK)
   +1683 ms T        D/C/E/F  97  40  95  90  komut  939/ 560  yon   +124  (ROTADAN KOPUK)
   +1693 ms T        D/C/E/F 100  16  99  95  komut  907/ 592  yon   +125  (ROTADAN KOPUK)
   +1705 ms T        D/C/E/F 100   2 100  98  komut  880/ 619  yon   +127  (ROTADAN KOPUK)
   +1715 ms T        D/C/E/F  96   1  98  95  komut  856/ 643  yon   +129  (ROTADAN KOPUK)
   +1727 ms T        D/C/E/F  88  10  93  92  komut  838/ 661  yon   +130  (ROTADAN KOPUK)
   +1747 ms T        D/C/E/F  92  30  92  90  komut  779/ 720  yon   +132  (ROTADAN KOPUK)
   +1759 ms T        D/C/E/F  92  32  92  89  komut  746/ 753  yon   +132  (ROTADAN KOPUK)
   +1770 ms T        D/C/E/F  87  31  91  89  komut  719/ 780  yon   +133  (ROTADAN KOPUK)
   +1781 ms T        D/C/E/F  85  29  88  87  komut  697/ 802  yon   +133  (ROTADAN KOPUK)
   +1793 ms T        D/C/E/F  87  26  87  84  komut  684/ 815  yon   +133  (ROTADAN KOPUK)
   +1804 ms T        D/C/E/F  86  21  88  87  komut  662/ 837  yon   +133  (ROTADAN KOPUK)
   +1815 ms T        D/C/E/F  86  11  90  87  komut  650/ 849  yon   +133  (ROTADAN KOPUK)
   +1826 ms T        D/C/E/F  89   6  90  85  komut  649/ 850  yon   +133  (ROTADAN KOPUK)
   +1837 ms T        D/C/E/F  91   2  93  87  komut  658/ 841  yon   +133  (ROTADAN KOPUK)
   +1847 ms T        D/C/E/F  92   0  96  92  komut  664/ 835  yon   +133  (ROTADAN KOPUK)
   +1859 ms T        D/C/E/F  95   0  96  91  komut  683/ 816  yon   +133  (ROTADAN KOPUK)
   +1869 ms T        D/C/E/F  96   0  95  89  komut  697/ 802  yon   +133  (ROTADAN KOPUK)
   +1881 ms T        D/C/E/F  92   0  95  90  komut  707/ 792  yon   +133  (ROTADAN KOPUK)
   +1892 ms T        D/C/E/F  93   0  95  91  komut  731/ 768  yon   +134  (ROTADAN KOPUK)
   +1902 ms T        D/C/E/F  97   0  98  91  komut  730/ 769  yon   +134  (ROTADAN KOPUK)
   +1912 ms T        D/C/E/F  99   0 100  96  komut  739/ 760  yon   +135  (ROTADAN KOPUK)
   +1924 ms T        D/C/E/F  97   0 100  95  komut  739/ 760  yon   +135  (ROTADAN KOPUK)
   +1934 ms T        D/C/E/F  98   0 100  99  komut  742/ 757  yon   +136  (ROTADAN KOPUK)
   +1945 ms T        D/C/E/F 100   0 100 100  komut  740/ 759  yon   +137  (ROTADAN KOPUK)
   +1956 ms T        D/C/E/F 100   1 100 100  komut  736/ 763  yon   +137  (ROTADAN KOPUK)
   +1967 ms T        D/C/E/F  53   2 100 100  komut  729/ 770  yon   +138  (ROTADAN KOPUK)
   +1974 ms SOL_BAS  D/C/E/F   0   2 100  98  komut  168/ 800  yon   +138  (ROTADAN KOPUK)
   +1984 ms SOL      D/C/E/F   2   0 100  92  komut  168/ 800  yon   +138  (ROTADAN KOPUK)
   +1996 ms SOL      D/C/E/F  59   4 100  98  komut  168/ 800  yon   +139  (ROTADAN KOPUK)
   +2006 ms SOL      D/C/E/F 100  76 100  91  komut  168/ 800  yon   +139  (ROTADAN KOPUK)
   +2016 ms SOL      D/C/E/F 100 100 100  76  komut  168/ 800  yon   +140  (ROTADAN KOPUK)
   +2026 ms SOL      D/C/E/F 100 100 100  71  komut  168/ 800  yon   +140  (ROTADAN KOPUK)
   +2036 ms SOL      D/C/E/F 100 100 100  92  komut  168/ 800  yon   +141  (ROTADAN KOPUK)
   +2046 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +141  (ROTADAN KOPUK)
   +2056 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +142  (ROTADAN KOPUK)
   +2066 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +143  (ROTADAN KOPUK)
   +2078 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +144  (ROTADAN KOPUK)
   +2089 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +146  (ROTADAN KOPUK)
   +2099 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +148  (ROTADAN KOPUK)
   +2109 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +151  (ROTADAN KOPUK)
   +2119 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +153  (ROTADAN KOPUK)
   +2129 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +157  (ROTADAN KOPUK)
   +2139 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +160  (ROTADAN KOPUK)
   +2149 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +163  (ROTADAN KOPUK)
   +2159 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +166  (ROTADAN KOPUK)
   +2169 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +170  (ROTADAN KOPUK)
   +2179 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +173  (ROTADAN KOPUK)
   +2189 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +177  (ROTADAN KOPUK)
   +2199 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +180  (ROTADAN KOPUK)
   +2209 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +184  (ROTADAN KOPUK)
   +2219 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +187  (ROTADAN KOPUK)
   +2231 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +192  (ROTADAN KOPUK)
   +2241 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +195  (ROTADAN KOPUK)
   +2251 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +198  (ROTADAN KOPUK)
   +2261 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +201  (ROTADAN KOPUK)
   +2271 ms SOL      D/C/E/F  74 100 100  98  komut  168/ 800  yon   +204  (ROTADAN KOPUK)
   +2281 ms SOL      D/C/E/F  20 100 100  99  komut  168/ 800  yon   +207  (ROTADAN KOPUK)
   +2292 ms SOL      D/C/E/F   8 100 100 100  komut  168/ 800  yon   +210  (ROTADAN KOPUK)
   +2302 ms SOL      D/C/E/F  57 100 100 100  komut  168/ 800  yon   +213  (ROTADAN KOPUK)
   +2312 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +215  (ROTADAN KOPUK)
   +2322 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +218  (ROTADAN KOPUK)
   +2332 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +221  (ROTADAN KOPUK)
   +2342 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +223  (ROTADAN KOPUK)
   +2352 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +226  (ROTADAN KOPUK)
   +2362 ms SOL      D/C/E/F 100  63 100 100  komut  168/ 800  yon   +228  (ROTADAN KOPUK)
   +2367 ms SOL      D/C/E/F 100   4 100  98  komut  168/ 800  yon   +230  (ROTADAN KOPUK)
   +2379 ms SOL_BIT  D/C/E/F 100   1 100  96  komut  740/-200  yon   +234  (ROTADAN KOPUK)
   +2389 ms T        D/C/E/F 100  59 100 100  komut  740/-200  yon   +236  (ROTADAN KOPUK)
   +2402 ms T        D/C/E/F 100 100  72 100  komut  740/-200  yon   +240  (ROTADAN KOPUK)
   +2414 ms T        D/C/E/F 100 100   2  98  komut  740/-200  yon   +243  (ROTADAN KOPUK)
   +2426 ms T        D/C/E/F  96 100   2  97  komut  845/ 445  yon   +246  (ROTADAN KOPUK)
   +2439 ms T        D/C/E/F  93 100  56  96  komut  875/ 475  yon   +248  (ROTADAN KOPUK)
   +2450 ms T        D/C/E/F  93 100 100  97  komut  815/ 594  yon   +250  (ROTADAN KOPUK)
   +2463 ms T        D/C/E/F  93 100 100  98  komut  736/ 733  yon   +250  (ROTADAN KOPUK)
   +2474 ms T        D/C/E/F  93 100 100  98  komut  660/ 839  yon   +250  (ROTADAN KOPUK)
   +2485 ms T        D/C/E/F  92  99  98  94  komut  600/ 899  yon   +249  (ROTADAN KOPUK)
   +2496 ms T        D/C/E/F  90  97  95  90  komut  550/ 950  yon   +248  (ROTADAN KOPUK)
   +2508 ms T        D/C/E/F  88  95  94  90  komut  550/ 950  yon   +247  (ROTADAN KOPUK)
   +2518 ms T        D/C/E/F  92 100  94  95  komut  551/ 948  yon   +246  (ROTADAN KOPUK)
   +2528 ms T        D/C/E/F  98 100  73  98  komut  580/ 919  yon   +244  (ROTADAN KOPUK)
   +2539 ms T        D/C/E/F  94 100  52  93  komut  635/ 864  yon   +243  (ROTADAN KOPUK)
   +2551 ms T        D/C/E/F  90  95  35  87  komut  678/ 821  yon   +242  (ROTADAN KOPUK)
   +2571 ms T        D/C/E/F  91  95  25  87  komut  720/ 779  yon   +241  (ROTADAN KOPUK)
   +2583 ms T        D/C/E/F  90  97  20  91  komut  797/ 702  yon   +240  (ROTADAN KOPUK)
   +2593 ms T        D/C/E/F  88  93  21  85  komut  800/ 699  yon   +240  (ROTADAN KOPUK)
   +2605 ms T        D/C/E/F  86  93  21  84  komut  823/ 676  yon   +240  (ROTADAN KOPUK)
   +2615 ms T        D/C/E/F  86  92  26  87  komut  824/ 675  yon   +240  (ROTADAN KOPUK)
   +2625 ms T        D/C/E/F  89  96  37  88  komut  818/ 681  yon   +240  (ROTADAN KOPUK)
   +2638 ms T        D/C/E/F  91  95  45  76  komut  805/ 694  yon   +240  (ROTADAN KOPUK)
   +2648 ms T        D/C/E/F  91  97  55  79  komut  787/ 712  yon   +240  (ROTADAN KOPUK)
   +2658 ms T        D/C/E/F  91  96  61  91  komut  766/ 733  yon   +240  (ROTADAN KOPUK)
   +2668 ms T        D/C/E/F  92 100  67  93  komut  755/ 744  yon   +240  (ROTADAN KOPUK)
   +2681 ms T        D/C/E/F  93 100  71  95  komut  734/ 765  yon   +239  (ROTADAN KOPUK)
   +2693 ms T        D/C/E/F  91  98  74  95  komut  717/ 782  yon   +239  (ROTADAN KOPUK)
   +2703 ms T        D/C/E/F  92  98  78  83  komut  710/ 789  yon   +239  (ROTADAN KOPUK)
   +2714 ms SAG_BAS  D/C/E/F  94 100  87  30  komut  800/ 264  yon   +238  (ROTADAN KOPUK)
   +2725 ms SAG      D/C/E/F  97 100  92   0  komut  800/ 264  yon   +238  (ROTADAN KOPUK)
   +2735 ms SAG      D/C/E/F  98 100  94   7  komut  800/ 264  yon   +238  (ROTADAN KOPUK)
   +2746 ms SAG      D/C/E/F 100 100  98  64  komut  800/ 264  yon   +237  (ROTADAN KOPUK)
   +2757 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +237  (ROTADAN KOPUK)
   +2767 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +236  (ROTADAN KOPUK)
   +2779 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +236  (ROTADAN KOPUK)
   +2790 ms SAG      D/C/E/F 100 100 100  99  komut  800/ 264  yon   +235  (ROTADAN KOPUK)
   +2800 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon   +235  (ROTADAN KOPUK)
   +2811 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +234  (ROTADAN KOPUK)
   +2821 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +233  (ROTADAN KOPUK)
   +2834 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +231  (ROTADAN KOPUK)
   +2846 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +229  (ROTADAN KOPUK)
   +2857 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +227  (ROTADAN KOPUK)
   +2867 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +225  (ROTADAN KOPUK)
   +2877 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +223  (ROTADAN KOPUK)
   +2887 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +220  (ROTADAN KOPUK)
   +2897 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +217  (ROTADAN KOPUK)
   +2907 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +214  (ROTADAN KOPUK)
   +2917 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +212  (ROTADAN KOPUK)
   +2927 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +209  (ROTADAN KOPUK)
   +2937 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +206  (ROTADAN KOPUK)
   +2947 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +203  (ROTADAN KOPUK)
   +2957 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +200  (ROTADAN KOPUK)
   +2969 ms SAG      D/C/E/F  98 100 100  99  komut  800/ 264  yon   +196  (ROTADAN KOPUK)
   +2981 ms SAG      D/C/E/F  97 100 100  99  komut  800/ 264  yon   +192  (ROTADAN KOPUK)
   +2992 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon   +189  (ROTADAN KOPUK)
   +3002 ms SAG      D/C/E/F  97 100  98  99  komut  800/ 264  yon   +186  (ROTADAN KOPUK)
   +3012 ms SAG      D/C/E/F  98 100  98  98  komut  800/ 264  yon   +183  (ROTADAN KOPUK)
   +3022 ms SAG      D/C/E/F  98 100  96  97  komut  800/ 264  yon   +180  (ROTADAN KOPUK)
   +3032 ms SAG      D/C/E/F  98 100  95  97  komut  800/ 264  yon   +178  (ROTADAN KOPUK)
   +3042 ms SAG      D/C/E/F  98 100  96  98  komut  800/ 264  yon   +175  (ROTADAN KOPUK)
   +3052 ms SAG      D/C/E/F  97 100  98  98  komut  800/ 264  yon   +173  (ROTADAN KOPUK)
   +3062 ms SAG      D/C/E/F  96 100  96  98  komut  800/ 264  yon   +170  (ROTADAN KOPUK)
   +3073 ms SAG      D/C/E/F  96 100  97  98  komut  800/ 264  yon   +167  (ROTADAN KOPUK)
   +3083 ms SAG      D/C/E/F 100 100 100  99  komut  800/ 264  yon   +165  (ROTADAN KOPUK)
   +3093 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +162  (ROTADAN KOPUK)
   +3103 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +160  (ROTADAN KOPUK)
   +3115 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +157  (ROTADAN KOPUK)
   +3125 ms SAG      D/C/E/F  98 100 100 100  komut  800/ 264  yon   +154  (ROTADAN KOPUK)
   +3137 ms SAG      D/C/E/F  82 100 100  98  komut  800/ 264  yon   +151  (ROTADAN KOPUK)
   +3147 ms SAG      D/C/E/F  73 100  99  98  komut  800/ 264  yon   +148  (ROTADAN KOPUK)
   +3158 ms SAG      D/C/E/F  91 100  99  98  komut  800/ 264  yon   +145  (ROTADAN KOPUK)
   +3168 ms SAG      D/C/E/F 100 100 100  88  komut  800/ 264  yon   +143  (ROTADAN KOPUK)
   +3178 ms SAG      D/C/E/F 100 100 100  40  komut  800/ 264  yon   +140  (ROTADAN KOPUK)
   +3190 ms SAG      D/C/E/F 100 100 100   0  komut  800/ 264  yon   +137  (ROTADAN KOPUK)
   +3200 ms SAG      D/C/E/F 100 100 100   0  komut  800/ 264  yon   +134  (ROTADAN KOPUK)
   +3210 ms SAG      D/C/E/F 100 100 100  91  komut  800/ 264  yon   +132  (ROTADAN KOPUK)
   +3220 ms SAG      D/C/E/F 100 100  99  98  komut  800/ 264  yon   +129  (ROTADAN KOPUK)
   +3230 ms SAG      D/C/E/F 100 100  99  98  komut  800/ 264  yon   +127  (ROTADAN KOPUK)
   +3240 ms SAG      D/C/E/F 100 100  97  98  komut  800/ 264  yon   +124  (ROTADAN KOPUK)
   +3250 ms SAG      D/C/E/F 100 100  71  99  komut  800/ 264  yon   +121  (ROTADAN KOPUK)
   +3261 ms SAG      D/C/E/F 100 100  10  98  komut  800/ 264  yon   +119  (ROTADAN KOPUK)
   +3262 ms SAG      D/C/E/F 100 100  10  98  komut  800/ 264  yon   +119  (ROTADAN KOPUK)
   +3274 ms SAG_BIT  D/C/E/F 100 100   0  93  komut -200/ 740  yon   +115  (ROTADAN KOPUK)
   +3284 ms T        D/C/E/F  98 100  38  96  komut -200/ 740  yon   +112  (ROTADAN KOPUK)
   +3294 ms T        D/C/E/F  80 100  95  98  komut -200/ 740  yon   +110 rota    +93 hata  +17  rota  7648 mm
   +3306 ms T        D/C/E/F  74  13  99  96  komut -200/ 740  yon   +107 rota    +93 hata  +14  rota  7652 mm
   +3316 ms T        D/C/E/F  74  13  95  90  komut  445/ 845  yon   +105 rota    +93 hata  +12  rota  7654 mm
   +3327 ms T        D/C/E/F  91  37  90  85  komut  475/ 875  yon   +103 rota    +93 hata  +10  rota  7658 mm
   +3337 ms T        D/C/E/F  87  81  90  85  komut  563/ 846  yon   +102 rota    +93 hata   +9  rota  7664 mm
```

### 3. ROTA_ATLAMA + FAZLA_YOL, ROTADAN_KOPMA, ROTA_ATLAMA, TERS_DONUS  (15.77 - 28.91 sn)
Yer: rota 8956 mm: onceki eleman 11 L90C (324 mm geride), sonraki 10 L90C (748 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya TERS YONDE girdi: rotayi geriye dogru geziyor
- kopus aninda robotun yonu rotadan +87 derece farkli
- geri girdigi yer: rota 10688 mm, eleman 9 R90C'den 208 mm sonra (robot arada 296 mm yol gitti)
- 300 mm robot yolunda rota 728 mm ilerledi (robot bir bolumu kestirdi/atladi)
- robot SOL dondu (+89 derece, 433 ms); burada beklenen eleman 8 R90C (-88 derece)
- donusu tetikleyen okuma D/C/E/F = 21/100/100/97
- olaydan once cizgi: -57 ms robotun SAGINDA 16 mm, -47 ms robotun SAGINDA 17 mm, -34 ms robotun SAGINDA 17 mm, -23 ms robotun SAGINDA 17 mm, -13 ms robotun SAGINDA 17 mm
- TESHIS: cizgi az once robotun SAG tarafindaydi ama robot SOL dondu => robot cizgiyi ASTI, cizgi karsi dis sensore dustu
```
    -111 ms T        D/C/E/F 100 100   6 100  komut  740/ 759  yon   +275 rota   +274 hata   +1  rota  8878 mm
    -100 ms T        D/C/E/F  96 100   1 100  komut  748/ 751  yon   +274 rota   +274 hata   -0  rota  8886 mm
     -89 ms T        D/C/E/F  99 100   0  98  komut  759/ 740  yon   +273 rota   +274 hata   -1  rota  8894 mm
     -78 ms T        D/C/E/F 100 100   0  98  komut  777/ 722  yon   +273 rota   +274 hata   -1  rota  8903 mm
     -68 ms T        D/C/E/F  99 100   0  98  komut  788/ 711  yon   +272 rota   +274 hata   -2  rota  8910 mm
     -57 ms T        D/C/E/F 100 100   2  97  komut  805/ 694  yon   +272 rota   +274 hata   -2  rota  8917 mm
     -47 ms T        D/C/E/F 100 100   7  93  komut  815/ 684  yon   +272 rota   +274 hata   -2  rota  8924 mm
     -34 ms T        D/C/E/F  99 100  14  94  komut  821/ 678  yon   +271 rota   +274 hata   -3  rota  8931 mm
     -23 ms T        D/C/E/F  96 100  16  90  komut  830/ 669  yon   +271 rota   +274 hata   -3  rota  8940 mm
     -13 ms T        D/C/E/F  97 100  18  90  komut  824/ 675  yon   +271 rota   +274 hata   -3  rota  8948 mm
      +0 ms T        D/C/E/F 100 100  20 100  komut  824/ 675  yon   +271 rota   +274 hata   -3  rota  8956 mm
     +10 ms T        D/C/E/F 100 100  22 100  komut  807/ 692  yon   +271 rota   +274 hata   -3  rota  8963 mm
     +21 ms T        D/C/E/F  99 100  24  97  komut  806/ 693  yon   +271 rota   +274 hata   -3  rota  8970 mm
     +32 ms T        D/C/E/F  98 100  27  96  komut  792/ 707  yon   +271 rota   +274 hata   -3  rota  8979 mm
     +42 ms T        D/C/E/F 100 100  42 100  komut  759/ 740  yon   +271 rota   +274 hata   -3  rota  8988 mm
     +52 ms T        D/C/E/F 100 100  52 100  komut  739/ 760  yon   +270 rota   +274 hata   -4  rota  8995 mm
     +62 ms T        D/C/E/F 100 100  60 100  komut  721/ 778  yon   +270 rota   +274 hata   -4  rota  9002 mm
     +74 ms T        D/C/E/F 100 100  68  99  komut  714/ 785  yon   +270 rota   +274 hata   -5  rota  9010 mm
     +85 ms T        D/C/E/F 100 100  87 100  komut  665/ 834  yon   +269 rota   +274 hata   -5  rota  9017 mm
     +96 ms T        D/C/E/F 100 100 100 100  komut  654/ 845  yon   +269 rota   +274 hata   -6  rota  9024 mm
    +107 ms T        D/C/E/F 100 100 100 100  komut  669/ 830  yon   +268 rota   +274 hata   -6  rota  9035 mm
    +117 ms T        D/C/E/F  99 100 100  97  komut  677/ 822  yon   +267 rota   +274 hata   -7  rota  9042 mm
    +127 ms T        D/C/E/F  91  91  96  93  komut  678/ 821  yon   +267 rota   +274 hata   -7  rota  9050 mm
    +137 ms T        D/C/E/F  96  87 100  99  komut  679/ 820  yon   +267 rota   +274 hata   -7  rota  9058 mm
    +149 ms T        D/C/E/F 100  77 100 100  komut  679/ 820  yon   +266 rota   +274 hata   -8  rota  9065 mm
    +159 ms T        D/C/E/F  99  57 100  96  komut  669/ 830  yon   +266 rota   +274 hata   -8  rota  9073 mm
    +170 ms T        D/C/E/F  92  23  97  93  komut  647/ 852  yon   +266 rota   +274 hata   -8  rota  9081 mm
    +182 ms T        D/C/E/F  97  11 100  96  komut  649/ 850  yon   +266 rota   +274 hata   -8  rota  9091 mm
    +194 ms T        D/C/E/F 100   4 100 100  komut  663/ 836  yon   +266 rota   +274 hata   -8  rota  9099 mm
    +205 ms T        D/C/E/F  97   0 100 100  komut  675/ 824  yon   +266 rota   +274 hata   -8  rota  9105 mm
    +215 ms T        D/C/E/F  99   0 100  99  komut  689/ 810  yon   +266 rota   +274 hata   -8  rota  9112 mm
    +226 ms T        D/C/E/F 100   0 100 100  komut  708/ 791  yon   +266 rota   +274 hata   -7  rota  9119 mm
    +236 ms T        D/C/E/F 100   0 100 100  komut  724/ 775  yon   +267 rota   +274 hata   -7  rota  9126 mm
    +246 ms T        D/C/E/F 100   0 100 100  komut  733/ 766  yon   +267 rota   +274 hata   -7  rota  9133 mm
    +256 ms T        D/C/E/F 100   0 100 100  komut  741/ 758  yon   +268 rota   +274 hata   -6  rota  9141 mm
    +267 ms T        D/C/E/F 100   2 100 100  komut  747/ 752  yon   +268 rota   +274 hata   -6  rota  9152 mm
    +277 ms T        D/C/E/F 100   7 100 100  komut  757/ 742  yon   +269 rota   +274 hata   -5  rota  9160 mm
    +288 ms T        D/C/E/F 100  42  85 100  komut  811/ 688  yon   +270 rota   +274 hata   -4  rota  9167 mm
    +299 ms T        D/C/E/F 100  71  73 100  komut  867/ 632  yon   +270 rota   +274 hata   -4  rota  9174 mm
    +310 ms T        D/C/E/F 100 100  73 100  komut  904/ 595  yon   +271 rota   +274 hata   -3  rota  9181 mm
    +320 ms T        D/C/E/F  93 100  77 100  komut  895/ 604  yon   +272 rota   +274 hata   -2  rota  9188 mm
    +331 ms T        D/C/E/F  39 100  81 100  komut  877/ 622  yon   +273 rota   +274 hata   -2  rota  9196 mm
    +336 ms SOL_BAS  D/C/E/F   1 100 100 100  komut  264/ 800  yon   +273 rota   +274 hata   -1  rota  9199 mm
    +358 ms SOL      D/C/E/F   1 100 100 100  komut  264/ 800  yon   +273 rota   +274 hata   -1  rota  9207 mm
    +368 ms SOL      D/C/E/F  99 100 100 100  komut  264/ 800  yon   +275 rota   +274 hata   +1  rota  9656 mm
    +378 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +275 rota   +274 hata   +1  rota  9662 mm
    +390 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +276 rota   +274 hata   +2  rota  9667 mm
    +400 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +277 rota   +274 hata   +2  rota  9674 mm
    +410 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +277 rota   +274 hata   +3  rota  9681 mm
    +420 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +278 rota   +275 hata   +3  rota  9688 mm
    +430 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +278 rota   +275 hata   +3  rota  9693 mm
    +440 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +279 rota   +276 hata   +3  rota  9699 mm
    +451 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +280 rota   +277 hata   +3  rota  9706 mm
    +461 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +281 rota   +279 hata   +2  rota  9711 mm
    +473 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +283 rota   +281 hata   +1  rota  9718 mm
    +483 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +284 rota   +284 hata   +0  rota  9724 mm
    +493 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +286 rota   +287 hata   -0  rota  9729 mm
    +504 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +289 rota   +290 hata   -1  rota  9735 mm
    +514 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +291 rota   +293 hata   -2  rota  9740 mm
    +524 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +293 rota   +296 hata   -2  rota  9746 mm
    +534 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +296 rota   +299 hata   -3  rota  9751 mm
    +544 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +299 rota   +302 hata   -3  rota  9756 mm
    +554 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +301 rota   +305 hata   -3  rota  9761 mm
    +566 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +305 rota   +308 hata   -3  rota  9767 mm
    +576 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +308 rota   +311 hata   -3  rota  9772 mm
    +588 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +311 rota   +314 hata   -3  rota  9777 mm
    +598 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +315 rota   +318 hata   -3  rota  9783 mm
    +608 ms SOL      D/C/E/F 100 100 100  83  komut  264/ 800  yon   +317 rota   +320 hata   -3  rota  9788 mm
    +620 ms SOL      D/C/E/F 100 100 100  87  komut  264/ 800  yon   +321 rota   +323 hata   -2  rota  9792 mm
    +630 ms SOL      D/C/E/F 100 100 100  93  komut  264/ 800  yon   +324 rota   +326 hata   -2  rota  9797 mm
    +640 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +327 rota   +329 hata   -2  rota  9802 mm
    +651 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +330 rota   +332 hata   -2  rota  9808 mm
    +662 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +332 rota   +335 hata   -3  rota  9813 mm
    +672 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +335 rota   +338 hata   -3  rota  9818 mm
    +682 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +337 rota   +340 hata   -2  rota  9821 mm
    +693 ms SOL      D/C/E/F  97 100  99  94  komut  264/ 800  yon   +340 rota   +342 hata   -2  rota  9825 mm
    +705 ms SOL      D/C/E/F  81 100  98  94  komut  264/ 800  yon   +343 rota   +345 hata   -2  rota  9829 mm
    +715 ms SOL      D/C/E/F  39 100  98  90  komut  264/ 800  yon   +345 rota   +347 hata   -2  rota  9833 mm
    +726 ms SOL      D/C/E/F   1 100  96  90  komut  264/ 800  yon   +348 rota   +350 hata   -2  rota  9839 mm
    +736 ms SOL      D/C/E/F   5 100 100  94  komut  264/ 800  yon   +350 rota   +352 hata   -2  rota  9843 mm
    +746 ms SOL      D/C/E/F  48 100 100  96  komut  264/ 800  yon   +353 rota   +355 hata   -2  rota  9848 mm
    +756 ms SOL      D/C/E/F  99 100 100  97  komut  264/ 800  yon   +355 rota   +357 hata   -2  rota  9853 mm
    +766 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +357 rota   +359 hata   -1  rota  9857 mm
    +777 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +360 rota   +360 hata   -0  rota  9861 mm
    +787 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +363 rota   +361 hata   +1  rota  9866 mm
    +797 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +365 rota   +362 hata   +3  rota  9870 mm
    +807 ms SOL      D/C/E/F 100  55 100  96  komut  264/ 800  yon   +368 rota   +363 hata   +5  rota  9875 mm
    +812 ms SOL      D/C/E/F 100   1 100  96  komut  264/ 800  yon   +369 rota   +363 hata   +6  rota  9877 mm
    +822 ms SOL_BIT  D/C/E/F 100   5 100  98  komut  740/-200  yon   +372 rota   +364 hata   +8  rota  9882 mm
    +834 ms T        D/C/E/F 100  66 100 100  komut  740/-200  yon   +375 rota   +364 hata  +11  rota  9887 mm
    +845 ms T        D/C/E/F 100 100  89 100  komut  740/-200  yon   +377 rota   +365 hata  +13  rota  9891 mm
    +855 ms T        D/C/E/F 100 100  25  98  komut  740/-200  yon   +380 rota   +364 hata  +16  rota  9898 mm
    +867 ms T        D/C/E/F 100 100   0  98  komut  845/ 445  yon   +382 rota   +364 hata  +18  rota  9901 mm
    +880 ms T        D/C/E/F  97 100  40  99  komut  875/ 475  yon   +384 rota   +364 hata  +20  rota  9904 mm
    +891 ms T        D/C/E/F  95 100  87 100  komut  799/ 610  yon   +385 rota   +365 hata  +21  rota  9907 mm
    +901 ms T        D/C/E/F  97 100  99 100  komut  735/ 734  yon   +386 rota   +364 hata  +21  rota  9911 mm
    +911 ms T        D/C/E/F  98 100 100 100  komut  661/ 838  yon   +386 rota   +364 hata  +21  rota  9917 mm
    +923 ms T        D/C/E/F  99 100 100 100  komut  577/ 922  yon   +385 rota   +364 hata  +20  rota  9923 mm
    +933 ms T        D/C/E/F  98 100  99 100  komut  550/ 950  yon   +384 rota   +364 hata  +19  rota  9929 mm
    +943 ms T        D/C/E/F  98 100  96  98  komut  550/ 950  yon   +382 rota   +364 hata  +18  rota  9935 mm
    +953 ms T        D/C/E/F  98 100  97 100  komut  550/ 950  yon   +381 rota   +364 hata  +16  rota  9941 mm
    +963 ms T        D/C/E/F 100 100  89 100  komut  550/ 950  yon   +379 rota   +364 hata  +15  rota  9946 mm
    +974 ms T        D/C/E/F  98 100  68 100  komut  557/ 942  yon   +378 rota   +364 hata  +13  rota  9953 mm
    +984 ms T        D/C/E/F  96 100  47  95  komut  617/ 882  yon   +376 rota   +364 hata  +12  rota  9959 mm
    +994 ms T        D/C/E/F  93  99  25  90  komut  651/ 848  yon   +375 rota   +364 hata  +11  rota  9964 mm
   +1006 ms T        D/C/E/F  91  95  11  86  komut  721/ 778  yon   +374 rota   +364 hata  +10  rota  9972 mm
   +1016 ms T        D/C/E/F  92  96   4  90  komut  762/ 737  yon   +373 rota   +364 hata   +9  rota  9978 mm
   +1027 ms T        D/C/E/F  93  99   1  91  komut  796/ 703  yon   +373 rota   +364 hata   +8  rota  9984 mm
   +1037 ms T        D/C/E/F  94  99   0  90  komut  825/ 674  yon   +372 rota   +364 hata   +8  rota  9991 mm
   +1048 ms T        D/C/E/F  92  98   0  90  komut  843/ 656  yon   +372 rota   +364 hata   +8  rota  9998 mm
   +1060 ms T        D/C/E/F  90  97   0  90  komut  854/ 645  yon   +372 rota   +364 hata   +8  rota 10003 mm
   +1071 ms T        D/C/E/F  91  97   0  90  komut  860/ 639  yon   +372 rota   +364 hata   +8  rota 10011 mm
   +1083 ms T        D/C/E/F  91  96   0  92  komut  853/ 646  yon   +372 rota   +364 hata   +8  rota 10018 mm
   +1094 ms T        D/C/E/F  90  96   8  94  komut  837/ 662  yon   +372 rota   +364 hata   +8  rota 10024 mm
   +1104 ms T        D/C/E/F  92  98  32  92  komut  791/ 708  yon   +372 rota   +364 hata   +8  rota 10030 mm
   +1115 ms T        D/C/E/F  95  92  61  93  komut  740/ 759  yon   +372 rota   +364 hata   +8  rota 10037 mm
   +1125 ms T        D/C/E/F  94  42  93  92  komut  636/ 863  yon   +372 rota   +364 hata   +8  rota 10043 mm
   +1135 ms T        D/C/E/F  94   0  95  92  komut  575/ 924  yon   +372 rota   +364 hata   +7  rota 10049 mm
   +1146 ms T        D/C/E/F  84   4  97  93  komut  574/ 925  yon   +371 rota   +364 hata   +7  rota 10057 mm
   +1155 ms SOL_BAS  D/C/E/F  18  60  97  94  komut  264/ 800  yon   +371 rota   +364 hata   +7  rota 10062 mm
   +1165 ms SOL      D/C/E/F   0 100  95  94  komut  264/ 800  yon   +370 rota   +364 hata   +6  rota 10068 mm
   +1175 ms SOL      D/C/E/F  31 100  93  90  komut  264/ 800  yon   +370 rota   +364 hata   +6  rota 10076 mm
   +1185 ms SOL      D/C/E/F  92 100  90  60  komut  264/ 800  yon   +370 rota   +364 hata   +5  rota 10080 mm
   +1203 ms SOL      D/C/E/F  92 100  90  60  komut  264/ 800  yon   +370 rota   +364 hata   +5  rota 10084 mm
   +1215 ms SOL      D/C/E/F  74 100  96  92  komut  264/ 800  yon   +369 rota   +364 hata   +5  rota 10100 mm
   +1227 ms SOL      D/C/E/F 100 100  96  91  komut  264/ 800  yon   +369 rota   +364 hata   +5  rota 10106 mm
   +1237 ms SOL      D/C/E/F 100 100  99  93  komut  264/ 800  yon   +370 rota   +364 hata   +6  rota 10112 mm
   +1248 ms SOL      D/C/E/F 100 100  99  92  komut  264/ 800  yon   +371 rota   +364 hata   +7  rota 10119 mm
   +1258 ms SOL      D/C/E/F 100 100  98  92  komut  264/ 800  yon   +372 rota   +364 hata   +8  rota 10125 mm
   +1268 ms SOL      D/C/E/F 100 100  98  92  komut  264/ 800  yon   +374 rota   +364 hata  +10  rota 10130 mm
   +1278 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +376 rota   +364 hata  +12  rota 10136 mm
   +1288 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +379 rota   +364 hata  +14  rota 10142 mm
   +1298 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon   +381 rota   +364 hata  +17  rota 10148 mm
   +1308 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +384 rota   +364 hata  +19  rota 10153 mm
   +1318 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +386 rota   +364 hata  +22  rota 10158 mm
   +1328 ms SOL      D/C/E/F 100 100 100  91  komut  264/ 800  yon   +389 rota   +364 hata  +26  rota 10164 mm
   +1338 ms SOL      D/C/E/F 100 100  98  89  komut  264/ 800  yon   +392 rota   +364 hata  +28  rota 10168 mm
   +1349 ms SOL      D/C/E/F 100 100  99  89  komut  264/ 800  yon   +396 rota   +365 hata  +31  rota 10172 mm
   +1359 ms SOL      D/C/E/F 100 100 100  93  komut  264/ 800  yon   +399 rota   +364 hata  +34  rota 10176 mm
   +1369 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +402 rota   +367 hata  +35  rota 10201 mm
   +1379 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon   +405  (ROTADAN KOPUK)
   +1390 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +408  (ROTADAN KOPUK)
   +1400 ms SOL      D/C/E/F  81 100 100  98  komut  264/ 800  yon   +411  (ROTADAN KOPUK)
   +1410 ms SOL      D/C/E/F  77 100 100  98  komut  264/ 800  yon   +414  (ROTADAN KOPUK)
   +1420 ms SOL      D/C/E/F  93 100 100  97  komut  264/ 800  yon   +417  (ROTADAN KOPUK)
   +1432 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +420  (ROTADAN KOPUK)
   +1442 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +423  (ROTADAN KOPUK)
   +1453 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +426  (ROTADAN KOPUK)
   +1463 ms SOL      D/C/E/F  35 100 100  98  komut  264/ 800  yon   +428  (ROTADAN KOPUK)
   +1473 ms SOL      D/C/E/F   1 100 100 100  komut  264/ 800  yon   +430  (ROTADAN KOPUK)
   +1485 ms SOL      D/C/E/F   0 100 100 100  komut  264/ 800  yon   +434  (ROTADAN KOPUK)
   +1495 ms SOL      D/C/E/F  20 100 100  98  komut  264/ 800  yon   +436  (ROTADAN KOPUK)
   +1507 ms SOL      D/C/E/F  68  85 100  97  komut  264/ 800  yon   +439  (ROTADAN KOPUK)
   +1519 ms SOL      D/C/E/F 100  92 100  98  komut  264/ 800  yon   +442  (ROTADAN KOPUK)
   +1529 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +444  (ROTADAN KOPUK)
   +1539 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +447  (ROTADAN KOPUK)
   +1549 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +449  (ROTADAN KOPUK)
   +1561 ms SOL      D/C/E/F 100  59 100 100  komut  264/ 800  yon   +452  (ROTADAN KOPUK)
   +1566 ms SOL      D/C/E/F 100   4  82 100  komut  264/ 800  yon   +453  (ROTADAN KOPUK)
   +1578 ms SOL_BIT  D/C/E/F 100   2  90 100  komut  740/-200  yon   +457 rota   +407 hata  +50  rota 10662 mm
   +1590 ms T        D/C/E/F 100  55 100 100  komut  740/-200  yon   +460 rota   +410 hata  +50  rota 10656 mm
   +1600 ms T        D/C/E/F 100 100 100 100  komut  740/-200  yon   +462 rota   +412 hata  +50  rota 10652 mm
   +1613 ms T        D/C/E/F 100 100   7 100  komut  740/-200  yon   +465 rota   +416 hata  +49  rota 10646 mm
   +1624 ms T        D/C/E/F  94 100   0 100  komut  845/ 445  yon   +467 rota   +418 hata  +49  rota 10642 mm
   +1635 ms T        D/C/E/F  93 100  31 100  komut  875/ 475  yon   +469 rota   +420 hata  +48  rota 10639 mm
   +1646 ms T        D/C/E/F  93 100  72  84  komut  803/ 606  yon   +470 rota   +423 hata  +47  rota 10635 mm
   +1657 ms T        D/C/E/F  92 100  96  76  komut  694/ 775  yon   +470 rota   +425 hata  +45  rota 10630 mm
   +1669 ms T        D/C/E/F  92 100 100  75  komut  625/ 874  yon   +470 rota   +428 hata  +42  rota 10625 mm
   +1679 ms T        D/C/E/F  95 100  99  78  komut  569/ 930  yon   +469 rota   +431 hata  +38  rota 10620 mm
   +1690 ms T        D/C/E/F  95 100  81  79  komut  573/ 926  yon   +468 rota   +434 hata  +34  rota 10615 mm
   +1701 ms T        D/C/E/F  97 100  30  93  komut  613/ 886  yon   +466 rota   +438 hata  +28  rota 10607 mm
   +1711 ms T        D/C/E/F  99 100   7 100  komut  613/ 886  yon   +465 rota   +440 hata  +24  rota 10603 mm
   +1721 ms T        D/C/E/F  99 100   0 100  komut  635/ 864  yon   +463 rota   +443 hata  +20  rota 10598 mm
   +1733 ms T        D/C/E/F  98 100   0 100  komut  645/ 854  yon   +461 rota   +445 hata  +16  rota 10592 mm
   +1743 ms T        D/C/E/F  95 100  16  97  komut  642/ 857  yon   +460 rota   +448 hata  +13  rota 10586 mm
   +1754 ms T        D/C/E/F  95 100  45  95  komut  653/ 846  yon   +459 rota   +451 hata   +8  rota 10577 mm
   +1764 ms T        D/C/E/F  98 100  69  97  komut  663/ 836  yon   +458 rota   +452 hata   +7  rota 10572 mm
   +1776 ms T        D/C/E/F  98 100  91  99  komut  682/ 817  yon   +458 rota   +453 hata   +4  rota 10564 mm
   +1786 ms T        D/C/E/F  98 100 100  99  komut  700/ 799  yon   +457 rota   +454 hata   +3  rota 10557 mm
   +1797 ms T        D/C/E/F  90 100 100 100  komut  732/ 767  yon   +457 rota   +454 hata   +3  rota 10552 mm
   +1808 ms T        D/C/E/F  80  90 100 100  komut  737/ 762  yon   +457 rota   +454 hata   +3  rota 10546 mm
   +1819 ms T        D/C/E/F  79  66 100 100  komut  725/ 774  yon   +457 rota   +454 hata   +3  rota 10538 mm
   +1829 ms T        D/C/E/F  79  16 100 100  komut  681/ 818  yon   +457 rota   +454 hata   +3  rota 10532 mm
   +1839 ms T        D/C/E/F  81   0 100  99  komut  667/ 832  yon   +457 rota   +454 hata   +3  rota 10525 mm
   +1850 ms T        D/C/E/F  93   0 100  97  komut  673/ 826  yon   +458 rota   +454 hata   +3  rota 10518 mm
   +1860 ms T        D/C/E/F  98   8 100  96  komut  687/ 812  yon   +458 rota   +454 hata   +3  rota 10513 mm
   +1872 ms T        D/C/E/F 100  47 100  98  komut  726/ 773  yon   +458 rota   +454 hata   +4  rota 10507 mm
   +1883 ms T        D/C/E/F 100  89 100 100  komut  805/ 694  yon   +458 rota   +454 hata   +4  rota 10500 mm
   +1895 ms T        D/C/E/F  83 100 100 100  komut  779/ 720  yon   +458 rota   +455 hata   +4  rota 10492 mm
   +1899 ms SOL_BAS  D/C/E/F  21 100 100  97  komut  264/ 800  yon   +458 rota   +455 hata   +3  rota 10491 mm
   +1909 ms SOL      D/C/E/F   0 100 100  97  komut  264/ 800  yon   +459 rota   +456 hata   +3  rota 10482 mm
   +1921 ms SOL      D/C/E/F  14 100 100 100  komut  264/ 800  yon   +459 rota   +457 hata   +2  rota 10475 mm
   +1931 ms SOL      D/C/E/F  78 100 100 100  komut  264/ 800  yon   +459 rota   +459 hata   +0  rota 10469 mm
   +1941 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +459 rota   +460 hata   -1  rota 10464 mm
   +1952 ms SOL      D/C/E/F 100 100 100  89  komut  264/ 800  yon   +459 rota   +460 hata   -1  rota 10464 mm
   +1962 ms SOL      D/C/E/F 100 100 100  80  komut  264/ 800  yon   +460 rota   +460 hata   -1  rota 10464 mm
   +1972 ms SOL      D/C/E/F 100 100 100  74  komut  264/ 800  yon   +460 rota   +460 hata   -0  rota 10464 mm
   +1982 ms SOL      D/C/E/F 100 100 100  69  komut  264/ 800  yon   +460 rota   +460 hata   +0  rota 10464 mm
   +1993 ms SOL      D/C/E/F 100 100 100  69  komut  264/ 800  yon   +461 rota   +460 hata   +1  rota 10464 mm
   +2004 ms SOL      D/C/E/F 100 100 100  78  komut  264/ 800  yon   +462 rota   +462 hata   +0  rota 10460 mm
   +2014 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +463 rota   +463 hata   +0  rota 10456 mm
   +2024 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +465 rota   +464 hata   +1  rota 10455 mm
   +2034 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +467 rota   +466 hata   +1  rota 10452 mm
   +2057 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +472 rota   +472 hata   +0  rota 10438 mm
   +2067 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +475 rota   +475 hata   -0  rota 10432 mm
   +2077 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +478 rota   +478 hata   -1  rota 10426 mm
   +2087 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +481 rota   +481 hata   -1  rota 10421 mm
   +2097 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +483 rota   +484 hata   -0  rota 10417 mm
   +2107 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +486 rota   +487 hata   -0  rota 10412 mm
   +2117 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +489 rota   +489 hata   +0  rota 10407 mm
   +2127 ms SOL      D/C/E/F  99 100  95  86  komut  264/ 800  yon   +492 rota   +492 hata   +0  rota 10403 mm
   +2137 ms SOL      D/C/E/F  98 100  99  92  komut  264/ 800  yon   +495 rota   +494 hata   +1  rota 10398 mm
   +2147 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +498 rota   +498 hata   +1  rota 10393 mm
   +2157 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +501 rota   +500 hata   +1  rota 10388 mm
   +2167 ms SOL      D/C/E/F 100 100 100  93  komut  264/ 800  yon   +504 rota   +503 hata   +1  rota 10383 mm
   +2177 ms SOL      D/C/E/F  95 100  98  99  komut  264/ 800  yon   +507 rota   +506 hata   +2  rota 10379 mm
   +2187 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +510 rota   +508 hata   +2  rota 10375 mm
   +2197 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +513 rota   +511 hata   +2  rota 10370 mm
   +2207 ms SOL      D/C/E/F  99 100 100  96  komut  264/ 800  yon   +516 rota   +514 hata   +2  rota 10365 mm
   +2217 ms SOL      D/C/E/F  83 100 100  93  komut  264/ 800  yon   +518 rota   +516 hata   +2  rota 10361 mm
   +2227 ms SOL      D/C/E/F  44 100  98  92  komut  264/ 800  yon   +521 rota   +520 hata   +1  rota 10354 mm
   +2237 ms SOL      D/C/E/F   6 100  99  94  komut  264/ 800  yon   +523 rota   +523 hata   -0  rota 10348 mm
   +2247 ms SOL      D/C/E/F   0 100 100  97  komut  264/ 800  yon   +526 rota   +527 hata   -1  rota 10341 mm
   +2257 ms SOL      D/C/E/F  15 100 100  97  komut  264/ 800  yon   +528 rota   +529 hata   -1  rota 10337 mm
   +2267 ms SOL      D/C/E/F  60 100 100  94  komut  264/ 800  yon   +531 rota   +531 hata   -1  rota 10332 mm
   +2277 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +533 rota   +533 hata   -0  rota 10328 mm
   +2288 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +536 rota   +536 hata   +0  rota 10324 mm
   +2298 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +538 rota   +537 hata   +1  rota 10318 mm
   +2308 ms SOL      D/C/E/F 100 100  98  93  komut  264/ 800  yon   +541 rota   +539 hata   +2  rota 10314 mm
   +2318 ms SOL      D/C/E/F 100  76  96  94  komut  264/ 800  yon   +543 rota   +540 hata   +3  rota 10309 mm
   +2322 ms SOL      D/C/E/F  99  22  96  94  komut  264/ 800  yon   +544 rota   +541 hata   +4  rota 10306 mm
   +2332 ms SOL_BIT  D/C/E/F 100   0  98  95  komut  740/-200  yon   +547 rota   +542 hata   +5  rota 10301 mm
   +2345 ms T        D/C/E/F  99  18  98  93  komut  740/-200  yon   +550 rota   +543 hata   +7  rota 10295 mm
   +2357 ms T        D/C/E/F  96  76  94  95  komut  740/-200  yon   +553 rota   +544 hata  +10  rota 10290 mm
   +2368 ms T        D/C/E/F  99 100  56  97  komut  740/-200  yon   +556 rota   +543 hata  +12  rota 10285 mm
   +2380 ms T        D/C/E/F 100 100   2  97  komut  845/ 445  yon   +558 rota   +544 hata  +14  rota 10281 mm
   +2391 ms T        D/C/E/F  96  99   0  96  komut  875/ 475  yon   +560 rota   +545 hata  +15  rota 10278 mm
   +2404 ms T        D/C/E/F  91  96  24  94  komut  865/ 544  yon   +561 rota   +545 hata  +17  rota 10274 mm
   +2414 ms T        D/C/E/F  92  98  74  96  komut  736/ 733  yon   +562 rota   +545 hata  +17  rota 10268 mm
   +2424 ms T        D/C/E/F  95  99  79  99  komut  659/ 840  yon   +561 rota   +544 hata  +17  rota 10264 mm
   +2436 ms T        D/C/E/F  94  99  71  97  komut  590/ 909  yon   +560 rota   +544 hata  +16  rota 10264 mm
   +2446 ms T        D/C/E/F  93  98  54  93  komut  561/ 938  yon   +559 rota   +544 hata  +15  rota 10264 mm
   +2456 ms T        D/C/E/F  93  96  35  91  komut  569/ 930  yon   +558 rota   +544 hata  +13  rota 10264 mm
   +2467 ms T        D/C/E/F  93  96  15  92  komut  580/ 919  yon   +556 rota   +544 hata  +12  rota 10264 mm
   +2478 ms T        D/C/E/F  94  99   0  94  komut  601/ 898  yon   +554 rota   +544 hata  +10  rota 10264 mm
   +2490 ms T        D/C/E/F  91  96   0  91  komut  619/ 880  yon   +552 rota   +544 hata   +8  rota 10264 mm
   +2501 ms T        D/C/E/F  91  94   0  88  komut  636/ 863  yon   +551 rota   +544 hata   +7  rota 10261 mm
   +2511 ms T        D/C/E/F  91  93   6  85  komut  655/ 844  yon   +549 rota   +544 hata   +5  rota 10255 mm
   +2522 ms T        D/C/E/F  89  92  35  83  komut  647/ 852  yon   +548 rota   +544 hata   +4  rota 10249 mm
   +2533 ms T        D/C/E/F  87  94  46  88  komut  696/ 803  yon   +548 rota   +544 hata   +3  rota 10243 mm
   +2543 ms T        D/C/E/F  90  95  53  90  komut  719/ 780  yon   +547 rota   +544 hata   +3  rota 10237 mm
   +2554 ms T        D/C/E/F  91  96  56  88  komut  740/ 759  yon   +547 rota   +544 hata   +2  rota 10229 mm
   +2564 ms T        D/C/E/F  89  94  58  88  komut  762/ 737  yon   +546 rota   +544 hata   +2  rota 10223 mm
   +2574 ms T        D/C/E/F  89  94  60  90  komut  780/ 719  yon   +546 rota   +544 hata   +2  rota 10217 mm
   +2585 ms T        D/C/E/F  93  96  61  90  komut  801/ 698  yon   +546 rota   +544 hata   +2  rota 10211 mm
   +2596 ms T        D/C/E/F  93  96  56  90  komut  813/ 686  yon   +546 rota   +544 hata   +2  rota 10206 mm
   +2607 ms T        D/C/E/F  91  96  50  92  komut  830/ 669  yon   +547 rota   +544 hata   +2  rota 10199 mm
   +2618 ms T        D/C/E/F  91  98  47  93  komut  826/ 673  yon   +547 rota   +544 hata   +3  rota 10193 mm
   +2628 ms T        D/C/E/F  95 100  42  96  komut  829/ 670  yon   +547 rota   +544 hata   +3  rota 10186 mm
   +2638 ms T        D/C/E/F  95 100  38  92  komut  813/ 686  yon   +547 rota   +544 hata   +3  rota 10179 mm
   +2649 ms T        D/C/E/F  86  97  19  38  komut  817/ 682  yon   +547 rota   +544 hata   +3  rota 10170 mm
   +2657 ms K        D/C/E/F  30  45  19   0  komut  712/ 712  yon   +547 rota   +544 hata   +3  rota 10166 mm
   +2667 ms K        D/C/E/F   0   0   0  14  komut  712/ 712  yon   +547 rota   +544 hata   +3  rota 10159 mm
   +2678 ms T        D/C/E/F  30  24  21  72  komut  700/ 799  yon   +546 rota   +544 hata   +2  rota 10152 mm
   +2690 ms T        D/C/E/F  89  92  40  98  komut  747/ 752  yon   +546 rota   +544 hata   +2  rota 10143 mm
   +2700 ms T        D/C/E/F  98 100  50  99  komut  707/ 792  yon   +545 rota   +544 hata   +1  rota 10136 mm
   +2711 ms T        D/C/E/F  98 100  59  96  komut  703/ 796  yon   +545 rota   +544 hata   +1  rota 10129 mm
   +2721 ms T        D/C/E/F  98 100  74  99  komut  688/ 811  yon   +544 rota   +544 hata   +0  rota 10122 mm
   +2733 ms T        D/C/E/F 100 100  89 100  komut  682/ 817  yon   +544 rota   +544 hata   -0  rota 10115 mm
   +2746 ms T        D/C/E/F 100 100 100 100  komut  677/ 822  yon   +543 rota   +544 hata   -1  rota 10104 mm
   +2756 ms T        D/C/E/F 100 100  99 100  komut  697/ 802  yon   +543 rota   +544 hata   -1  rota 10097 mm
   +2768 ms T        D/C/E/F 100 100  97  98  komut  704/ 795  yon   +543 rota   +544 hata   -2  rota 10089 mm
   +2778 ms T        D/C/E/F 100 100  96  95  komut  723/ 776  yon   +542 rota   +544 hata   -2  rota 10082 mm
   +2788 ms T        D/C/E/F 100  96  97  95  komut  731/ 768  yon   +542 rota   +544 hata   -2  rota 10076 mm
   +2799 ms T        D/C/E/F 100  92  98  95  komut  735/ 764  yon   +542 rota   +544 hata   -2  rota 10067 mm
   +2811 ms T        D/C/E/F 100  89  99  97  komut  745/ 754  yon   +542 rota   +544 hata   -2  rota 10057 mm
   +2821 ms T        D/C/E/F 100  81  99  98  komut  746/ 753  yon   +542 rota   +544 hata   -2  rota 10050 mm
   +2831 ms T        D/C/E/F  99  81  99  98  komut  743/ 756  yon   +542 rota   +544 hata   -2  rota 10043 mm
   +2854 ms T        D/C/E/F 100  78  97  96  komut  762/ 737  yon   +542 rota   +544 hata   -2  rota 10040 mm
   +2865 ms T        D/C/E/F  93  73  92  91  komut  751/ 748  yon   +543 rota   +544 hata   -1  rota 10019 mm
   +2876 ms T        D/C/E/F  96  76  95  91  komut  760/ 739  yon   +543 rota   +544 hata   -1  rota 10011 mm
   +2886 ms T        D/C/E/F 100  84 100  98  komut  767/ 732  yon   +543 rota   +544 hata   -1  rota 10005 mm
   +2897 ms T        D/C/E/F 100  89 100 100  komut  765/ 734  yon   +543 rota   +544 hata   -1  rota  9997 mm
   +2910 ms T        D/C/E/F  97  87  97  95  komut  771/ 728  yon   +543 rota   +544 hata   -1  rota  9987 mm
   +2920 ms T        D/C/E/F 100  93  96  98  komut  783/ 716  yon   +544 rota   +544 hata   -0  rota  9978 mm
   +2930 ms T        D/C/E/F 100 100 100 100  komut  780/ 719  yon   +544 rota   +544 hata   -0  rota  9970 mm
   +2941 ms T        D/C/E/F 100 100 100 100  komut  778/ 721  yon   +544 rota   +544 hata   -0  rota  9962 mm
   +2952 ms T        D/C/E/F 100 100  99 100  komut  775/ 724  yon   +544 rota   +544 hata   +0  rota  9954 mm
   +2963 ms T        D/C/E/F 100 100 100  98  komut  773/ 726  yon   +544 rota   +544 hata   +0  rota  9945 mm
   +2974 ms T        D/C/E/F 100 100 100 100  komut  766/ 733  yon   +544 rota   +544 hata   +0  rota  9937 mm
   +2985 ms T        D/C/E/F 100 100 100 100  komut  749/ 750  yon   +545 rota   +544 hata   +0  rota  9928 mm
   +2996 ms T        D/C/E/F  97 100 100 100  komut  747/ 752  yon   +545 rota   +544 hata   +0  rota  9921 mm
   +3007 ms T        D/C/E/F  98 100  98  99  komut  733/ 766  yon   +544 rota   +544 hata   +0  rota  9914 mm
   +3018 ms T        D/C/E/F 100 100 100 100  komut  737/ 762  yon   +544 rota   +544 hata   +0  rota  9906 mm
   +3030 ms T        D/C/E/F 100 100 100 100  komut  724/ 775  yon   +544 rota   +544 hata   +0  rota  9896 mm
   +3042 ms T        D/C/E/F 100 100 100 100  komut  731/ 768  yon   +544 rota   +544 hata   +0  rota  9888 mm
   +3052 ms T        D/C/E/F 100 100 100 100  komut  724/ 775  yon   +544 rota   +544 hata   -0  rota  9888 mm
   +3063 ms T        D/C/E/F 100 100 100  98  komut  732/ 767  yon   +544 rota   +544 hata   +0  rota  9881 mm
   +3074 ms T        D/C/E/F 100 100 100 100  komut  733/ 766  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3084 ms T        D/C/E/F 100 100 100 100  komut  739/ 760  yon   +544 rota   +544 hata   -0  rota  9880 mm
   +3094 ms T        D/C/E/F 100 100  91  99  komut  754/ 745  yon   +543 rota   +544 hata   -0  rota  9880 mm
   +3106 ms T        D/C/E/F 100 100  67  89  komut  790/ 709  yon   +543 rota   +544 hata   -0  rota  9880 mm
   +3117 ms T        D/C/E/F 100 100  39  94  komut  826/ 673  yon   +543 rota   +544 hata   -0  rota  9880 mm
   +3127 ms T        D/C/E/F 100 100   0 100  komut  876/ 623  yon   +543 rota   +544 hata   -0  rota  9880 mm
   +3138 ms T        D/C/E/F 100 100   0  99  komut  862/ 637  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3149 ms T        D/C/E/F 100 100  38  95  komut  804/ 695  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3159 ms T        D/C/E/F 100 100  87  94  komut  743/ 756  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3169 ms T        D/C/E/F 100 100 100  45  komut  735/ 764  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3174 ms SAG_BAS  D/C/E/F 100 100 100   0  komut  800/ 264  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3184 ms SAG      D/C/E/F 100 100 100   1  komut  800/ 264  yon   +544 rota   +544 hata   +0  rota  9880 mm
   +3194 ms SAG      D/C/E/F 100 100 100  58  komut  800/ 264  yon   +543 rota   +544 hata   -0  rota  9880 mm
   +3204 ms SAG      D/C/E/F 100 100 100  96  komut  800/ 264  yon   +543 rota   +544 hata   -0  rota  9880 mm
   +3214 ms SAG      D/C/E/F 100 100 100  99  komut  800/ 264  yon   +543 rota   +543 hata   -0  rota  9876 mm
   +3224 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +543 rota   +543 hata   +0  rota  9872 mm
   +3234 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +542 rota   +543 hata   -0  rota  9872 mm
   +3245 ms SAG      D/C/E/F  99 100 100  98  komut  800/ 264  yon   +542 rota   +543 hata   -1  rota  9872 mm
   +3255 ms SAG      D/C/E/F  97 100 100  96  komut  800/ 264  yon   +541 rota   +541 hata   -0  rota  9865 mm
   +3265 ms SAG      D/C/E/F  96 100 100  98  komut  800/ 264  yon   +540 rota   +540 hata   +0  rota  9860 mm
   +3275 ms SAG      D/C/E/F  96 100 100 100  komut  800/ 264  yon   +539 rota   +538 hata   +0  rota  9856 mm
   +3287 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +537 rota   +538 hata   -1  rota  9856 mm
   +3299 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +535 rota   +535 hata   -1  rota  9849 mm
   +3309 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +533 rota   +532 hata   +0  rota  9843 mm
   +3321 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +530 rota   +531 hata   -1  rota  9840 mm
   +3331 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +527 rota   +528 hata   -1  rota  9836 mm
   +3341 ms SAG      D/C/E/F  97 100 100 100  komut  800/ 264  yon   +524 rota   +525 hata   -1  rota  9830 mm
   +3352 ms SAG      D/C/E/F  96 100 100 100  komut  800/ 264  yon   +521 rota   +521 hata   -0  rota  9824 mm
   +3364 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +517 rota   +518 hata   -0  rota  9818 mm
   +3376 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +514 rota   +515 hata   -1  rota  9813 mm
   +3386 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +511 rota   +512 hata   -1  rota  9808 mm
   +3396 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +508 rota   +510 hata   -2  rota  9803 mm
   +3406 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +505 rota   +507 hata   -2  rota  9799 mm
   +3416 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +502 rota   +504 hata   -2  rota  9794 mm
   +3428 ms SAG      D/C/E/F 100 100 100  99  komut  800/ 264  yon   +498 rota   +498 hata   -0  rota  9784 mm
   +3438 ms SAG      D/C/E/F 100 100 100  99  komut  800/ 264  yon   +495 rota   +493 hata   +2  rota  9776 mm
   +3449 ms SAG      D/C/E/F 100 100 100  99  komut  800/ 264  yon   +492 rota   +490 hata   +2  rota  9771 mm
   +3459 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +489 rota   +487 hata   +2  rota  9766 mm
   +3469 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +487 rota   +485 hata   +2  rota  9762 mm
   +3479 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +484 rota   +482 hata   +2  rota  9757 mm
   +3490 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +481 rota   +480 hata   +2  rota  9753 mm
   +3502 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 264  yon   +478 rota   +476 hata   +2  rota  9747 mm
   +3512 ms SAG      D/C/E/F 100 100 100  83  komut  800/ 264  yon   +476 rota   +474 hata   +2  rota  9743 mm
   +3522 ms SAG      D/C/E/F 100 100 100  39  komut  800/ 264  yon   +473 rota   +471 hata   +2  rota  9738 mm
   +3534 ms SAG      D/C/E/F 100 100 100   3  komut  800/ 264  yon   +470 rota   +469 hata   +2  rota  9734 mm
   +3546 ms SAG      D/C/E/F 100 100 100   9  komut  800/ 264  yon   +467 rota   +466 hata   +2  rota  9727 mm
   +3556 ms SAG      D/C/E/F 100 100 100  53  komut  800/ 264  yon   +465 rota   +463 hata   +1  rota  9723 mm
   +3567 ms SAG      D/C/E/F 100 100 100  96  komut  800/ 264  yon   +462 rota   +461 hata   +1  rota  9718 mm
   +3578 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +459 rota   +459 hata   +0  rota  9713 mm
   +3588 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 264  yon   +457 rota   +458 hata   -1  rota  9709 mm
   +3598 ms SAG      D/C/E/F  96 100 100 100  komut  800/ 264  yon   +454 rota   +457 hata   -3  rota  9705 mm
   +3608 ms SAG      D/C/E/F  94 100  73  98  komut  800/ 264  yon   +452 rota   +456 hata   -5  rota  9700 mm
   +3616 ms SAG      D/C/E/F  94 100  19 100  komut  800/ 264  yon   +450 rota   +456 hata   -6  rota  9697 mm
   +3628 ms SAG_BIT  D/C/E/F  94 100   0  98  komut -200/ 740  yon   +446 rota   +455 hata   -9  rota  9691 mm
   +3640 ms T        D/C/E/F  94 100  28  97  komut -200/ 740  yon   +443 rota   +454 hata  -11  rota  9687 mm
   +3651 ms T        D/C/E/F  99 100  90  97  komut -200/ 740  yon   +440 rota   +454 hata  -14  rota  9681 mm
   +3676 ms T        D/C/E/F  83   1 100  96  komut -200/ 740  yon   +438 rota   +454 hata  -16  rota  9678 mm
   +3687 ms T        D/C/E/F  92  36  98  87  komut  445/ 845  yon   +433 rota   +453 hata  -20  rota  9671 mm
   +3697 ms T        D/C/E/F  98  73  96  88  komut  596/ 753  yon   +432 rota   +453 hata  -21  rota  9667 mm
   +3709 ms T        D/C/E/F  99  95  98  89  komut  772/ 637  yon   +432 rota   +454 hata  -22  rota  9664 mm
   +3719 ms T        D/C/E/F  99 100 100  91  komut  884/ 585  yon   +433 rota   +454 hata  -21  rota  9660 mm
   +3729 ms T        D/C/E/F  96  97 100  93  komut  950/ 550  yon   +434 rota   +454 hata  -20  rota  9655 mm
   +3740 ms T        D/C/E/F  94  87  99  92  komut  950/ 550  yon   +435 rota   +454 hata  -19  rota  9650 mm
   +3751 ms T        D/C/E/F  93  70 100  92  komut  950/ 550  yon   +437 rota   +454 hata  -17  rota  9643 mm
   +3761 ms T        D/C/E/F  92  60 100  93  komut  950/ 550  yon   +439 rota   +454 hata  -15  rota  9638 mm
   +3772 ms T        D/C/E/F  91  46 100  99  komut  940/ 559  yon   +441 rota   +454 hata  -13  rota  9630 mm
   +3783 ms T        D/C/E/F  91  32 100  97  komut  903/ 596  yon   +442 rota   +454 hata  -12  rota  9624 mm
   +3793 ms T        D/C/E/F  91  17  98  94  komut  856/ 643  yon   +444 rota   +454 hata  -10  rota  9619 mm
   +3804 ms T        D/C/E/F  84  11  93  92  komut  830/ 669  yon   +445 rota   +454 hata   -9  rota  9612 mm
   +3816 ms T        D/C/E/F  90  16  94  90  komut  792/ 707  yon   +446 rota   +454 hata   -8  rota  9605 mm
   +3826 ms T        D/C/E/F  98  32  98  92  komut  778/ 721  yon   +447 rota   +454 hata   -7  rota  9599 mm
   +3837 ms T        D/C/E/F  98  53 100  95  komut  779/ 720  yon   +447 rota   +454 hata   -6  rota  9592 mm
   +3849 ms T        D/C/E/F  89  71  94  92  komut  793/ 706  yon   +448 rota   +454 hata   -6  rota  9585 mm
   +3860 ms T        D/C/E/F  72  84  92  87  komut  791/ 708  yon   +448 rota   +454 hata   -6  rota  9579 mm
   +3872 ms SOL_BAS  D/C/E/F  10  93  92  86  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9571 mm
   +3882 ms SOL      D/C/E/F   0  94  95  91  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9564 mm
   +3892 ms SOL      D/C/E/F  10  95  95  93  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9559 mm
   +3903 ms SOL      D/C/E/F  55  97  95  90  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9555 mm
   +3913 ms SOL      D/C/E/F  92  99  96  93  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9550 mm
   +3925 ms SOL      D/C/E/F  96 100  99  94  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9546 mm
   +3935 ms SOL      D/C/E/F  98 100  99  93  komut  264/ 800  yon   +448 rota   +454 hata   -6  rota  9540 mm
   +3946 ms SOL      D/C/E/F 100 100  98  91  komut  264/ 800  yon   +448 rota   +454 hata   -5  rota  9534 mm
   +3956 ms SOL      D/C/E/F  99 100  98  93  komut  264/ 800  yon   +449 rota   +454 hata   -5  rota  9529 mm
   +3966 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +449 rota   +454 hata   -4  rota  9524 mm
   +3976 ms SOL      D/C/E/F 100 100  99  92  komut  264/ 800  yon   +450 rota   +454 hata   -4  rota  9520 mm
   +3986 ms SOL      D/C/E/F 100 100 100  92  komut  264/ 800  yon   +451 rota   +454 hata   -3  rota  9514 mm
   +3997 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +452 rota   +454 hata   -1  rota  9507 mm
   +4007 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +454 rota   +454 hata   +0  rota  9502 mm
   +4019 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +456 rota   +454 hata   +2  rota  9498 mm
   +4029 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +458 rota   +454 hata   +4  rota  9493 mm
   +4039 ms SOL      D/C/E/F 100 100  99  98  komut  264/ 800  yon   +460 rota   +454 hata   +7  rota  9487 mm
   +4049 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +463 rota   +454 hata   +9  rota  9483 mm
   +4061 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +466 rota   +454 hata  +12  rota  9477 mm
   +4071 ms SOL      D/C/E/F  98  99  96  95  komut  264/ 800  yon   +469 rota   +454 hata  +15  rota  9472 mm
   +4082 ms SOL      D/C/E/F  99 100  94  96  komut  264/ 800  yon   +472 rota   +454 hata  +18  rota  9466 mm
   +4092 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +474 rota   +454 hata  +20  rota  9462 mm
   +4102 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +477 rota   +454 hata  +23  rota  9457 mm
   +4112 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +480 rota   +454 hata  +26  rota  9452 mm
   +4122 ms SOL      D/C/E/F 100 100  98  93  komut  264/ 800  yon   +483 rota   +454 hata  +29  rota  9447 mm
   +4132 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +486 rota   +454 hata  +32  rota  9442 mm
   +4142 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +489 rota   +459 hata  +29  rota  9366 mm
   +4152 ms SOL      D/C/E/F 100 100  99  96  komut  264/ 800  yon   +492  (ROTADAN KOPUK)
   +4163 ms SOL      D/C/E/F 100 100  96  94  komut  264/ 800  yon   +495  (ROTADAN KOPUK)
   +4175 ms SOL      D/C/E/F  99 100  98  98  komut  264/ 800  yon   +498  (ROTADAN KOPUK)
   +4186 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +501  (ROTADAN KOPUK)
   +4196 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +503  (ROTADAN KOPUK)
   +4208 ms SOL      D/C/E/F 100 100  98  96  komut  264/ 800  yon   +506  (ROTADAN KOPUK)
   +4220 ms SOL      D/C/E/F 100 100  99  94  komut  264/ 800  yon   +510  (ROTADAN KOPUK)
   +4230 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +512  (ROTADAN KOPUK)
   +4240 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +514  (ROTADAN KOPUK)
   +4251 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +517 rota   +544 hata  -27  rota  8256 mm
   +4261 ms SOL      D/C/E/F  85 100  99  95  komut  264/ 800  yon   +519 rota   +544 hata  -24  rota  8261 mm
   +4273 ms SOL      D/C/E/F  39 100 100  97  komut  264/ 800  yon   +522 rota   +544 hata  -21  rota  8267 mm
   +4283 ms SOL      D/C/E/F   1 100 100 100  komut  264/ 800  yon   +525 rota   +544 hata  -19  rota  8272 mm
   +4293 ms SOL      D/C/E/F   9 100 100 100  komut  264/ 800  yon   +527 rota   +544 hata  -16  rota  8277 mm
   +4303 ms SOL      D/C/E/F  53 100  99  95  komut  264/ 800  yon   +530 rota   +544 hata  -14  rota  8281 mm
   +4313 ms SOL      D/C/E/F  94 100  95  92  komut  264/ 800  yon   +532 rota   +544 hata  -11  rota  8286 mm
   +4323 ms SOL      D/C/E/F 100 100  96  92  komut  264/ 800  yon   +535 rota   +544 hata   -9  rota  8290 mm
   +4333 ms SOL      D/C/E/F 100 100  99  95  komut  264/ 800  yon   +537 rota   +544 hata   -7  rota  8296 mm
   +4343 ms SOL      D/C/E/F 100 100  99  96  komut  264/ 800  yon   +540 rota   +544 hata   -4  rota  8300 mm
   +4353 ms SOL      D/C/E/F  99  65  96  95  komut  264/ 800  yon   +542 rota   +544 hata   -1  rota  8305 mm
   +4363 ms SOL      D/C/E/F  99  14  97  94  komut  264/ 800  yon   +545 rota   +544 hata   +1  rota  8310 mm
   +4364 ms SOL      D/C/E/F  99  14  97  94  komut  264/ 800  yon   +545 rota   +544 hata   +1  rota  8310 mm
   +4376 ms SOL_BIT  D/C/E/F 100   0  99  93  komut  740/-200  yon   +548 rota   +544 hata   +4  rota  8317 mm
   +4386 ms T        D/C/E/F 100   7  98  94  komut  740/-200  yon   +551 rota   +544 hata   +7  rota  8322 mm
   +4398 ms T        D/C/E/F  95  56  94  93  komut  740/-200  yon   +554 rota   +544 hata  +10  rota  8326 mm
   +4408 ms T        D/C/E/F  97  97  88  91  komut  740/-200  yon   +556 rota   +543 hata  +13  rota  8332 mm
   +4421 ms T        D/C/E/F  97 100  50  96  komut  845/ 445  yon   +558 rota   +544 hata  +15  rota  8335 mm
   +4431 ms T        D/C/E/F  93 100   7  97  komut  875/ 475  yon   +560 rota   +544 hata  +16  rota  8339 mm
   +4441 ms T        D/C/E/F  91 100   0  98  komut  905/ 505  yon   +562 rota   +545 hata  +17  rota  8340 mm
   +4452 ms T        D/C/E/F  91 100   0  98  komut  872/ 597  yon   +562 rota   +544 hata  +18  rota  8346 mm
   +4462 ms T        D/C/E/F  92 100   0 100  komut  796/ 703  yon   +562 rota   +544 hata  +19  rota  8351 mm
   +4475 ms T        D/C/E/F  92 100   0  98  komut  697/ 802  yon   +562 rota   +544 hata  +18  rota  8356 mm
   +4485 ms T        D/C/E/F  93 100  27  95  komut  614/ 885  yon   +560 rota   +544 hata  +17  rota  8362 mm
   +4496 ms T        D/C/E/F  93 100  62  94  komut  550/ 950  yon   +559 rota   +543 hata  +15  rota  8369 mm
   +4523 ms T        D/C/E/F  92 100  96  97  komut  550/ 950  yon   +557 rota   +543 hata  +13  rota  8377 mm
   +4536 ms T        D/C/E/F  97   0  97  97  komut  550/ 950  yon   +553 rota   +543 hata   +9  rota  8390 mm
   +4546 ms T        D/C/E/F  93   5  93  92  komut  550/ 950  yon   +551 rota   +543 hata   +8  rota  8398 mm
   +4556 ms T        D/C/E/F  87  52  89  86  komut  557/ 942  yon   +550 rota   +543 hata   +6  rota  8404 mm
   +4566 ms T        D/C/E/F  87  87  85  82  komut  609/ 890  yon   +549 rota   +543 hata   +5  rota  8408 mm
   +4569 ms SOL_BAS  D/C/E/F  37  91  85  82  komut  264/ 800  yon   +548 rota   +543 hata   +5  rota  8411 mm
   +4579 ms SOL      D/C/E/F   0  97  86  89  komut  264/ 800  yon   +548 rota   +543 hata   +4  rota  8418 mm
   +4589 ms SOL      D/C/E/F   0 100  91  93  komut  264/ 800  yon   +547 rota   +543 hata   +4  rota  8424 mm
   +4599 ms SOL      D/C/E/F  22 100  96  97  komut  264/ 800  yon   +546 rota   +543 hata   +3  rota  8429 mm
   +4609 ms SOL      D/C/E/F  77 100  97  95  komut  264/ 800  yon   +546 rota   +544 hata   +3  rota  8435 mm
   +4620 ms SOL      D/C/E/F  97 100  97  96  komut  264/ 800  yon   +546 rota   +544 hata   +2  rota  8440 mm
   +4630 ms SOL      D/C/E/F  97 100  98  98  komut  264/ 800  yon   +546 rota   +544 hata   +2  rota  8444 mm
   +4640 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +546 rota   +545 hata   +2  rota  8449 mm
   +4651 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +547 rota   +546 hata   +2  rota  8455 mm
   +4663 ms SOL      D/C/E/F  99 100  97  93  komut  264/ 800  yon   +548 rota   +547 hata   +2  rota  8461 mm
   +4675 ms SOL      D/C/E/F  97 100  97  94  komut  264/ 800  yon   +550 rota   +548 hata   +2  rota  8465 mm
   +4685 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +552 rota   +550 hata   +2  rota  8470 mm
   +4695 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +554 rota   +552 hata   +2  rota  8476 mm
   +4705 ms SOL      D/C/E/F 100 100 100  93  komut  264/ 800  yon   +556 rota   +554 hata   +2  rota  8480 mm
   +4715 ms SOL      D/C/E/F  98 100 100  95  komut  264/ 800  yon   +558 rota   +557 hata   +2  rota  8485 mm
   +4725 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +561 rota   +560 hata   +1  rota  8491 mm
   +4735 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon   +563 rota   +562 hata   +1  rota  8496 mm
   +4746 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +566 rota   +565 hata   +1  rota  8500 mm
   +4756 ms SOL      D/C/E/F  99 100  97  92  komut  264/ 800  yon   +569 rota   +568 hata   +1  rota  8506 mm
   +4766 ms SOL      D/C/E/F 100 100  98  91  komut  264/ 800  yon   +572 rota   +571 hata   +0  rota  8511 mm
   +4776 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon   +574 rota   +574 hata   +1  rota  8515 mm
   +4786 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon   +577 rota   +576 hata   +1  rota  8519 mm
   +4796 ms SOL      D/C/E/F 100 100 100  93  komut  264/ 800  yon   +580 rota   +579 hata   +1  rota  8524 mm
   +4808 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon   +583 rota   +582 hata   +1  rota  8530 mm
   +4818 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +586 rota   +585 hata   +1  rota  8534 mm
   +4828 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon   +589 rota   +587 hata   +1  rota  8539 mm
   +4840 ms SOL      D/C/E/F  98 100  99  93  komut  264/ 800  yon   +592 rota   +590 hata   +2  rota  8543 mm
   +4851 ms SOL      D/C/E/F  95 100  97  92  komut  264/ 800  yon   +595 rota   +593 hata   +1  rota  8550 mm
   +4862 ms SOL      D/C/E/F  91 100 100  94  komut  264/ 800  yon   +598 rota   +596 hata   +1  rota  8554 mm
   +4872 ms SOL      D/C/E/F  66 100 100  94  komut  264/ 800  yon   +600 rota   +598 hata   +2  rota  8558 mm
   +4884 ms SOL      D/C/E/F  32 100 100  97  komut  264/ 800  yon   +603 rota   +601 hata   +2  rota  8562 mm
   +4894 ms SOL      D/C/E/F   1 100 100  96  komut  264/ 800  yon   +605 rota   +603 hata   +2  rota  8566 mm
   +4907 ms SOL      D/C/E/F   0 100 100 100  komut  264/ 800  yon   +608 rota   +606 hata   +2  rota  8572 mm
   +4917 ms SOL      D/C/E/F  29 100 100  98  komut  264/ 800  yon   +611 rota   +609 hata   +2  rota  8577 mm
   +4929 ms SOL      D/C/E/F  70 100 100  98  komut  264/ 800  yon   +614 rota   +612 hata   +2  rota  8582 mm
   +4941 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +617 rota   +615 hata   +1  rota  8588 mm
   +4952 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon   +619 rota   +618 hata   +1  rota  8593 mm
   +4962 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon   +622 rota   +621 hata   +1  rota  8598 mm
   +4972 ms SOL      D/C/E/F 100  87 100 100  komut  264/ 800  yon   +624 rota   +623 hata   +1  rota  8603 mm
   +4982 ms SOL      D/C/E/F 100  32 100 100  komut  264/ 800  yon   +627 rota   +625 hata   +2  rota  8608 mm
   +4983 ms SOL      D/C/E/F 100  32 100 100  komut  264/ 800  yon   +627 rota   +625 hata   +2  rota  8608 mm
   +4993 ms SOL_BIT  D/C/E/F 100   0 100 100  komut  740/-200  yon   +630 rota   +629 hata   +1  rota  8618 mm
   +5003 ms T        D/C/E/F 100   2 100 100  komut  740/-200  yon   +632 rota   +631 hata   +1  rota  8628 mm
   +5015 ms T        D/C/E/F 100  51 100 100  komut  740/-200  yon   +635 rota   +633 hata   +2  rota  8638 mm
   +5025 ms T        D/C/E/F 100 100 100 100  komut  740/-200  yon   +637 rota   +633 hata   +4  rota  8643 mm
   +5036 ms T        D/C/E/F 100 100  87 100  komut  845/ 445  yon   +639 rota   +633 hata   +6  rota  8648 mm
   +5048 ms T        D/C/E/F 100 100  33 100  komut  875/ 475  yon   +641 rota   +635 hata   +7  rota  8650 mm
   +5060 ms T        D/C/E/F 100 100   0 100  komut  905/ 505  yon   +643 rota   +634 hata   +9  rota  8654 mm
   +5070 ms T        D/C/E/F  98 100   0 100  komut  848/ 621  yon   +643 rota   +634 hata  +10  rota  8658 mm
   +5080 ms T        D/C/E/F  97 100   0 100  komut  780/ 719  yon   +643 rota   +634 hata  +10  rota  8663 mm
   +5091 ms T        D/C/E/F  95 100   0 100  komut  699/ 800  yon   +643 rota   +634 hata   +9  rota  8668 mm
   +5101 ms T        D/C/E/F  97 100   0  98  komut  640/ 859  yon   +642 rota   +634 hata   +8  rota  8673 mm
   +5113 ms T        D/C/E/F  94 100   0  95  komut  599/ 900  yon   +640 rota   +634 hata   +6  rota  8682 mm
   +5123 ms T        D/C/E/F  97 100  22  98  komut  561/ 938  yon   +638 rota   +633 hata   +5  rota  8688 mm
   +5133 ms T        D/C/E/F 100 100  57  99  komut  550/ 950  yon   +636 rota   +633 hata   +3  rota  8692 mm
   +5145 ms T        D/C/E/F  97 100  87  97  komut  550/ 950  yon   +635 rota   +633 hata   +1  rota  8697 mm
   +5157 ms T        D/C/E/F  95  98  98  94  komut  550/ 950  yon   +633 rota   +633 hata   -1  rota  8705 mm
   +5167 ms T        D/C/E/F  97  75  98  90  komut  550/ 950  yon   +631 rota   +633 hata   -2  rota  8711 mm
   +5177 ms T        D/C/E/F  95  44  96  87  komut  550/ 950  yon   +630 rota   +633 hata   -3  rota  8717 mm
   +5190 ms T        D/C/E/F  92   5  93  85  komut  550/ 950  yon   +629 rota   +633 hata   -4  rota  8724 mm
   +5202 ms T        D/C/E/F  91   0  95  87  komut  591/ 908  yon   +628 rota   +633 hata   -5  rota  8733 mm
   +5212 ms T        D/C/E/F  91   0  96  88  komut  605/ 894  yon   +628 rota   +633 hata   -5  rota  8741 mm
   +5223 ms T        D/C/E/F  89   0  94  85  komut  635/ 864  yon   +628 rota   +633 hata   -6  rota  8745 mm
   +5233 ms T        D/C/E/F  88   0  92  83  komut  670/ 829  yon   +628 rota   +633 hata   -6  rota  8751 mm
   +5243 ms T        D/C/E/F  89   0  92  84  komut  680/ 819  yon   +628 rota   +633 hata   -6  rota  8758 mm
   +5254 ms T        D/C/E/F  91   0  94  85  komut  712/ 787  yon   +628 rota   +633 hata   -5  rota  8764 mm
   +5264 ms T        D/C/E/F  92   0  95  87  komut  730/ 769  yon   +628 rota   +633 hata   -5  rota  8769 mm
   +5274 ms T        D/C/E/F  93   0  94  89  komut  753/ 746  yon   +629 rota   +633 hata   -4  rota  8775 mm
   +5284 ms T        D/C/E/F  93   0  95  89  komut  764/ 735  yon   +630 rota   +633 hata   -4  rota  8782 mm
   +5296 ms T        D/C/E/F  96   0  96  88  komut  779/ 720  yon   +630 rota   +633 hata   -3  rota  8790 mm
   +5307 ms T        D/C/E/F  95   2  97  88  komut  778/ 721  yon   +631 rota   +633 hata   -2  rota  8797 mm
   +5317 ms T        D/C/E/F  94  11  97  90  komut  786/ 713  yon   +632 rota   +633 hata   -1  rota  8803 mm
   +5342 ms T        D/C/E/F  96  41  98  95  komut  792/ 707  yon   +634 rota   +633 hata   +1  rota  9264 mm
   +5354 ms T        D/C/E/F  94  56  98  95  komut  778/ 721  yon   +634 rota   +633 hata   +1  rota  9421 mm
   +5365 ms T        D/C/E/F  92  76  97  94  komut  781/ 718  yon   +635 rota   +633 hata   +1  rota  9429 mm
   +5376 ms T        D/C/E/F  94  84  97  92  komut  773/ 726  yon   +635 rota   +633 hata   +2  rota  9436 mm
   +5386 ms T        D/C/E/F  96  88  98  94  komut  761/ 738  yon   +635 rota   +633 hata   +2  rota  9442 mm
   +5398 ms T        D/C/E/F  98  93  98  95  komut  758/ 741  yon   +635 rota   +633 hata   +2  rota  9451 mm
   +5408 ms T        D/C/E/F  99  96  99  97  komut  755/ 744  yon   +635 rota   +633 hata   +2  rota  9457 mm
   +5418 ms T        D/C/E/F 100 100 100  99  komut  753/ 746  yon   +635 rota   +633 hata   +2  rota  9464 mm
   +5430 ms T        D/C/E/F 100 100 100 100  komut  743/ 756  yon   +635 rota   +633 hata   +2  rota  9472 mm
   +5440 ms T        D/C/E/F 100 100 100 100  komut  745/ 754  yon   +635 rota   +633 hata   +2  rota  9479 mm
   +5451 ms T        D/C/E/F 100 100 100 100  komut  743/ 756  yon   +635 rota   +633 hata   +2  rota  9487 mm
   +5463 ms T        D/C/E/F 100 100 100 100  komut  739/ 760  yon   +635 rota   +633 hata   +2  rota  9496 mm
   +5473 ms T        D/C/E/F 100 100 100  99  komut  739/ 760  yon   +635 rota   +633 hata   +2  rota  9503 mm
   +5483 ms T        D/C/E/F 100 100 100 100  komut  743/ 756  yon   +635 rota   +633 hata   +2  rota  9510 mm
   +5495 ms T        D/C/E/F 100 100 100 100  komut  743/ 756  yon   +635 rota   +633 hata   +2  rota  9517 mm
   +5505 ms T        D/C/E/F 100 100 100 100  komut  746/ 753  yon   +635 rota   +633 hata   +2  rota  9527 mm
   +5515 ms T        D/C/E/F 100 100 100 100  komut  748/ 751  yon   +635 rota   +633 hata   +2  rota  9534 mm
   +5525 ms T        D/C/E/F 100 100 100 100  komut  747/ 752  yon   +635 rota   +633 hata   +2  rota  9542 mm
   +5536 ms T        D/C/E/F 100 100 100 100  komut  752/ 747  yon   +635 rota   +633 hata   +2  rota  9548 mm
   +5546 ms T        D/C/E/F 100 100 100 100  komut  750/ 749  yon   +635 rota   +633 hata   +2  rota  9556 mm
   +5557 ms T        D/C/E/F 100 100 100 100  komut  757/ 742  yon   +635 rota   +633 hata   +2  rota  9563 mm
   +5567 ms T        D/C/E/F 100 100  94  99  komut  761/ 738  yon   +635 rota   +633 hata   +2  rota  9570 mm
   +5577 ms T        D/C/E/F  99 100  92  97  komut  767/ 732  yon   +635 rota   +633 hata   +2  rota  9578 mm
   +5587 ms T        D/C/E/F 100 100  93  97  komut  764/ 735  yon   +635 rota   +633 hata   +2  rota  9585 mm
   +5599 ms T        D/C/E/F 100 100  91  99  komut  760/ 739  yon   +635 rota   +633 hata   +2  rota  9594 mm
   +5610 ms T        D/C/E/F 100 100  88 100  komut  760/ 739  yon   +635 rota   +633 hata   +2  rota  9603 mm
   +5620 ms T        D/C/E/F 100 100  85  99  komut  758/ 741  yon   +635 rota   +633 hata   +2  rota  9610 mm
   +5631 ms T        D/C/E/F  99 100  84  97  komut  760/ 739  yon   +635 rota   +633 hata   +2  rota  9618 mm
   +5642 ms T        D/C/E/F  97 100  87  98  komut  751/ 748  yon   +635 rota   +633 hata   +2  rota  9625 mm
   +5653 ms T        D/C/E/F  97 100  89  98  komut  740/ 759  yon   +635 rota   +633 hata   +2  rota  9635 mm
   +5664 ms T        D/C/E/F  98  99  90  97  komut  738/ 761  yon   +635 rota   +633 hata   +2  rota  9641 mm
   +5675 ms SOL_BAS  D/C/E/F  14  37  94  95  komut  168/ 800  yon   +635 rota   +633 hata   +2  rota  9650 mm
   +5685 ms SOL      D/C/E/F   0   0  96  98  komut  168/ 800  yon   +635 rota   +633 hata   +2  rota  9657 mm
   +5695 ms SOL      D/C/E/F  32   9 100 100  komut  168/ 800  yon   +635 rota   +633 hata   +1  rota  9664 mm
   +5707 ms SOL      D/C/E/F  98  86 100 100  komut  168/ 800  yon   +635 rota   +633 hata   +1  rota  9671 mm
   +5717 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +635 rota   +633 hata   +1  rota  9677 mm
   +5727 ms SOL      D/C/E/F 100  83 100 100  komut  168/ 800  yon   +635 rota   +633 hata   +1  rota  9682 mm
   +5737 ms SOL      D/C/E/F 100  66 100 100  komut  168/ 800  yon   +635 rota   +634 hata   +1  rota  9687 mm
   +5747 ms SOL      D/C/E/F 100  69 100 100  komut  168/ 800  yon   +635 rota   +634 hata   +1  rota  9693 mm
   +5758 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +636 rota   +635 hata   +1  rota  9699 mm
   +5768 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +637 rota   +636 hata   +1  rota  9704 mm
   +5778 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +638 rota   +637 hata   +1  rota  9709 mm
   +5788 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +640 rota   +639 hata   +0  rota  9715 mm
   +5798 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +642 rota   +642 hata   +0  rota  9721 mm
   +5808 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +644 rota   +645 hata   -0  rota  9727 mm
   +5818 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +647 rota   +647 hata   -0  rota  9732 mm
   +5830 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +651 rota   +651 hata   -0  rota  9739 mm
   +5840 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +654 rota   +654 hata   -0  rota  9745 mm
   +5851 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +658 rota   +658 hata   -1  rota  9752 mm
   +5861 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +661 rota   +661 hata   +0  rota  9755 mm
   +5871 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +665 rota   +663 hata   +2  rota  9760 mm
   +5882 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +669 rota   +668 hata   +1  rota  9768 mm
   +5892 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +672 rota   +672 hata   +0  rota  9774 mm
   +5902 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +676 rota   +675 hata   +1  rota  9780 mm
   +5912 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +679 rota   +678 hata   +1  rota  9786 mm
   +5922 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +682 rota   +682 hata   +0  rota  9792 mm
   +5932 ms SOL      D/C/E/F  96 100  96  92  komut  168/ 800  yon   +686 rota   +686 hata   -1  rota  9800 mm
   +5942 ms SOL      D/C/E/F  91 100  95  95  komut  168/ 800  yon   +689 rota   +689 hata   -0  rota  9804 mm
   +5953 ms SOL      D/C/E/F  62  98  95  91  komut  168/ 800  yon   +692 rota   +691 hata   +0  rota  9809 mm
   +5963 ms SOL      D/C/E/F  15  97  94  91  komut  168/ 800  yon   +695 rota   +694 hata   +1  rota  9812 mm
   +5973 ms SOL      D/C/E/F   0  97  94  91  komut  168/ 800  yon   +698 rota   +696 hata   +2  rota  9816 mm
   +5983 ms SOL      D/C/E/F   6  97  93  92  komut  168/ 800  yon   +700 rota   +700 hata   +1  rota  9822 mm
   +5993 ms SOL      D/C/E/F  50 100  94  92  komut  168/ 800  yon   +703 rota   +704 hata   -1  rota  9830 mm
   +6003 ms SOL      D/C/E/F  93 100  95  91  komut  168/ 800  yon   +706 rota   +707 hata   -1  rota  9834 mm
   +6013 ms SOL      D/C/E/F  96  99  94  92  komut  168/ 800  yon   +709 rota   +709 hata   -0  rota  9838 mm
   +6024 ms SOL      D/C/E/F  97  96  92  90  komut  168/ 800  yon   +711 rota   +711 hata   +0  rota  9842 mm
   +6035 ms SOL      D/C/E/F  97  69  91  90  komut  168/ 800  yon   +714 rota   +714 hata   +0  rota  9848 mm
   +6043 ms SOL      D/C/E/F  99  17  92  90  komut  168/ 800  yon   +716 rota   +716 hata   +0  rota  9850 mm
   +6053 ms SOL_BIT  D/C/E/F  96   0  92  89  komut  740/-200  yon   +720 rota   +719 hata   +0  rota  9862 mm
   +6065 ms T        D/C/E/F  97  18  95  91  komut  740/-200  yon   +723 rota   +721 hata   +2  rota  9870 mm
   +6076 ms T        D/C/E/F  98  82  95  94  komut  740/-200  yon   +725 rota   +722 hata   +3  rota  9878 mm
   +6086 ms T        D/C/E/F  98 100  72  98  komut  740/-200  yon   +728 rota   +723 hata   +5  rota  9883 mm
   +6099 ms T        D/C/E/F  98 100  13  97  komut  845/ 445  yon   +731 rota   +723 hata   +8  rota  9887 mm
   +6118 ms T        D/C/E/F  98 100  13  97  komut  845/ 445  yon   +732 rota   +723 hata   +9  rota  9888 mm
   +6130 ms T        D/C/E/F  91 100  41  95  komut  821/ 528  yon   +736 rota   +723 hata  +12  rota  9897 mm
   +6140 ms T        D/C/E/F  90 100  58  95  komut  711/ 698  yon   +736 rota   +724 hata  +12  rota  9901 mm
   +6153 ms T        D/C/E/F  91  98  63  94  komut  652/ 817  yon   +735 rota   +723 hata  +12  rota  9906 mm
   +6163 ms T        D/C/E/F  89  96  57  92  komut  625/ 874  yon   +735 rota   +723 hata  +11  rota  9911 mm
   +6174 ms T        D/C/E/F  89  94  20  89  komut  618/ 881  yon   +733 rota   +723 hata  +10  rota  9918 mm
   +6186 ms T        D/C/E/F  89  97   4  90  komut  626/ 873  yon   +732 rota   +723 hata   +8  rota  9925 mm
   +6198 ms T        D/C/E/F  92 100   0  95  komut  634/ 865  yon   +730 rota   +723 hata   +7  rota  9930 mm
   +6211 ms T        D/C/E/F  99 100   0  97  komut  635/ 864  yon   +728 rota   +723 hata   +5  rota  9939 mm
   +6221 ms T        D/C/E/F  98 100  16  92  komut  655/ 844  yon   +727 rota   +723 hata   +4  rota  9944 mm
   +6232 ms T        D/C/E/F  96 100  33  88  komut  659/ 840  yon   +726 rota   +723 hata   +3  rota  9950 mm
   +6243 ms T        D/C/E/F  94  98  50  89  komut  695/ 804  yon   +725 rota   +723 hata   +2  rota  9956 mm
   +6254 ms T        D/C/E/F  96 100  64  92  komut  704/ 795  yon   +724 rota   +723 hata   +1  rota  9964 mm
   +6264 ms T        D/C/E/F  97 100  74  96  komut  715/ 784  yon   +724 rota   +723 hata   +1  rota  9970 mm
   +6277 ms T        D/C/E/F  92 100  75  94  komut  738/ 761  yon   +723 rota   +723 hata   +0  rota  9976 mm
   +6290 ms T        D/C/E/F  91  95  76  88  komut  755/ 744  yon   +723 rota   +723 hata   +0  rota  9984 mm
   +6301 ms T        D/C/E/F  91  98  83  90  komut  761/ 738  yon   +723 rota   +723 hata   +0  rota  9990 mm
   +6313 ms T        D/C/E/F  96 100  88  92  komut  762/ 737  yon   +723 rota   +723 hata   +0  rota  9996 mm
   +6324 ms T        D/C/E/F  96 100  90  94  komut  764/ 735  yon   +723 rota   +723 hata   +0  rota 10001 mm
   +6334 ms T        D/C/E/F  91  96  84  86  komut  764/ 735  yon   +723 rota   +723 hata   +0  rota 10010 mm
   +6346 ms T        D/C/E/F  92  92  82  85  komut  758/ 741  yon   +723 rota   +723 hata   +0  rota 10015 mm
   +6358 ms T        D/C/E/F  97 100  87  92  komut  759/ 740  yon   +723 rota   +723 hata   +0  rota 10021 mm
   +6370 ms T        D/C/E/F 100 100  95  96  komut  739/ 760  yon   +723 rota   +723 hata   -0  rota 10072 mm
   +6381 ms T        D/C/E/F  95  98  92  88  komut  738/ 761  yon   +723 rota   +723 hata   -0  rota 10128 mm
   +6392 ms T        D/C/E/F  92  94  89  88  komut  730/ 769  yon   +723 rota   +723 hata   -0  rota 10155 mm
   +6404 ms T        D/C/E/F  94  95  91  90  komut  719/ 780  yon   +723 rota   +723 hata   -0  rota 10161 mm
   +6416 ms T        D/C/E/F  95  93  95  90  komut  721/ 778  yon   +722 rota   +723 hata   -1  rota 10172 mm
   +6427 ms T        D/C/E/F  93  89  92  88  komut  724/ 775  yon   +722 rota   +723 hata   -1  rota 10178 mm
   +6438 ms T        D/C/E/F  93  88  93  88  komut  718/ 781  yon   +722 rota   +723 hata   -1  rota 10185 mm
   +6449 ms T        D/C/E/F  97  88  96  90  komut  724/ 775  yon   +722 rota   +723 hata   -1  rota 10196 mm
   +6461 ms T        D/C/E/F 100  87  98  93  komut  726/ 773  yon   +722 rota   +723 hata   -1  rota 10203 mm
   +6473 ms T        D/C/E/F 100  82 100  93  komut  724/ 775  yon   +722 rota   +723 hata   -1  rota 10210 mm
   +6484 ms T        D/C/E/F  98  77  98  93  komut  733/ 766  yon   +722 rota   +723 hata   -1  rota 10217 mm
   +6496 ms T        D/C/E/F  99  69  98  92  komut  732/ 767  yon   +722 rota   +723 hata   -1  rota 10227 mm
   +6508 ms T        D/C/E/F  97  65  76  88  komut  758/ 741  yon   +722 rota   +723 hata   -1  rota 10234 mm
   +6518 ms T        D/C/E/F  98  62  12  38  komut  830/ 669  yon   +722 rota   +723 hata   -1  rota 10240 mm
   +6523 ms SAG_BAS  D/C/E/F  97  62  12   0  komut  800/ 168  yon   +722 rota   +723 hata   -1  rota 10243 mm
   +6533 ms SAG      D/C/E/F  99  89   0  14  komut  800/ 168  yon   +722 rota   +723 hata   -1  rota 10251 mm
   +6543 ms SAG      D/C/E/F 100 100  50  76  komut  800/ 168  yon   +722 rota   +723 hata   -1  rota 10257 mm
   +6555 ms SAG      D/C/E/F 100 100 100  98  komut  800/ 168  yon   +723 rota   +723 hata   -0  rota 10267 mm
   +6567 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +723 rota   +723 hata   -0  rota 10275 mm
   +6577 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +723 rota   +723 hata   +0  rota 10282 mm
   +6587 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +723 rota   +722 hata   +0  rota 10288 mm
   +6598 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 168  yon   +722 rota   +722 hata   +0  rota 10292 mm
   +6608 ms SAG      D/C/E/F  97 100 100 100  komut  800/ 168  yon   +722 rota   +721 hata   +0  rota 10298 mm
   +6618 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 168  yon   +721 rota   +720 hata   +0  rota 10303 mm
   +6629 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +719 rota   +718 hata   +1  rota 10311 mm
   +6640 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +717 rota   +717 hata   +0  rota 10316 mm
   +6652 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +715 rota   +715 hata   -0  rota 10321 mm
   +6663 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +711 rota   +712 hata   -1  rota 10327 mm
   +6674 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +708 rota   +709 hata   -1  rota 10335 mm
   +6684 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +705 rota   +706 hata   -1  rota 10340 mm
   +6696 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +701 rota   +702 hata   -1  rota 10348 mm
   +6709 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +697 rota   +697 hata   +1  rota 10358 mm
   +6719 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +694 rota   +694 hata   +0  rota 10363 mm
   +6729 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +690 rota   +691 hata   -1  rota 10367 mm
   +6741 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +686 rota   +688 hata   -2  rota 10372 mm
   +6752 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +682 rota   +685 hata   -3  rota 10378 mm
   +6762 ms SAG      D/C/E/F 100 100 100 100  komut  800/ 168  yon   +679 rota   +680 hata   -2  rota 10386 mm
   +6773 ms SAG      D/C/E/F  99 100 100 100  komut  800/ 168  yon   +675 rota   +676 hata   -1  rota 10393 mm
   +6784 ms SAG      D/C/E/F  95 100 100  93  komut  800/ 168  yon   +671 rota   +673 hata   -1  rota 10399 mm
   +6794 ms SAG      D/C/E/F  96 100 100  92  komut  800/ 168  yon   +668 rota   +670 hata   -2  rota 10403 mm
   +6804 ms SAG      D/C/E/F  94 100  99  78  komut  800/ 168  yon   +665 rota   +668 hata   -3  rota 10407 mm
   +6814 ms SAG      D/C/E/F  94 100  99  28  komut  800/ 168  yon   +662 rota   +664 hata   -2  rota 10414 mm
   +6824 ms SAG      D/C/E/F  96 100 100   0  komut  800/ 168  yon   +659 rota   +661 hata   -1  rota 10420 mm
   +6836 ms SAG      D/C/E/F  98 100 100   4  komut  800/ 168  yon   +656 rota   +657 hata   -1  rota 10426 mm
   +6861 ms SAG      D/C/E/F  96 100 100  47  komut  800/ 168  yon   +654 rota   +655 hata   -1  rota 10430 mm
   +6871 ms SAG      D/C/E/F  97 100 100  94  komut  800/ 168  yon   +647 rota   +650 hata   -3  rota 10440 mm
   +6881 ms SAG      D/C/E/F  96 100 100  98  komut  800/ 168  yon   +644 rota   +648 hata   -4  rota 10443 mm
   +6891 ms SAG      D/C/E/F  96 100  98  98  komut  800/ 168  yon   +641 rota   +646 hata   -5  rota 10447 mm
   +6896 ms SAG      D/C/E/F  96 100  48  98  komut  800/ 168  yon   +640 rota   +646 hata   -5  rota 10449 mm
   +6907 ms SAG_BIT  D/C/E/F  96 100   1  97  komut -200/ 740  yon   +637 rota   +644 hata   -7  rota 10453 mm
   +6918 ms T        D/C/E/F  99 100   2 100  komut -200/ 740  yon   +634 rota   +642 hata   -8  rota 10456 mm
   +6930 ms T        D/C/E/F 100 100  57 100  komut -200/ 740  yon   +631 rota   +640 hata   -9  rota 10461 mm
   +6943 ms T        D/C/E/F 100 100 100  98  komut -200/ 740  yon   +628 rota   +639 hata  -11  rota 10466 mm
   +6955 ms T        D/C/E/F  98  51 100  96  komut  445/ 845  yon   +625 rota   +637 hata  -13  rota 10469 mm
   +6966 ms T        D/C/E/F 100   2 100  93  komut  475/ 875  yon   +623 rota   +636 hata  -14  rota 10471 mm
   +6977 ms T        D/C/E/F 100  23 100  92  komut  505/ 905  yon   +621 rota   +635 hata  -14  rota 10475 mm
   +6988 ms T        D/C/E/F 100  46 100  93  komut  690/ 779  yon   +621 rota   +635 hata  -14  rota 10480 mm
   +7000 ms T        D/C/E/F 100  54 100  94  komut  785/ 714  yon   +621 rota   +634 hata  -13  rota 10487 mm
   +7012 ms T        D/C/E/F  99  47 100  93  komut  852/ 647  yon   +622 rota   +634 hata  -12  rota 10488 mm
   +7024 ms T        D/C/E/F  96  10  99  93  komut  866/ 633  yon   +623 rota   +633 hata  -10  rota 10488 mm
   +7034 ms T        D/C/E/F  95   1 100  94  komut  863/ 636  yon   +625 rota   +634 hata   -9  rota 10488 mm
   +7047 ms T        D/C/E/F  98   0 100  93  komut  872/ 627  yon   +626 rota   +634 hata   -8  rota 10488 mm
   +7057 ms T        D/C/E/F 100   1 100  95  komut  871/ 628  yon   +628 rota   +634 hata   -6  rota 10488 mm
   +7070 ms T        D/C/E/F  93  14 100  94  komut  843/ 656  yon   +629 rota   +634 hata   -4  rota 10488 mm
   +7080 ms T        D/C/E/F  90  33  95  92  komut  854/ 645  yon   +631 rota   +634 hata   -3  rota 10488 mm
   +7091 ms T        D/C/E/F  90  53  95  93  komut  820/ 679  yon   +631 rota   +634 hata   -2  rota 10488 mm
   +7103 ms T        D/C/E/F  93  70  94  93  komut  823/ 676  yon   +632 rota   +634 hata   -2  rota 10488 mm
   +7113 ms T        D/C/E/F  66  77  92  87  komut  798/ 701  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7123 ms SOL_BAS  D/C/E/F  24  47  71  81  komut  264/ 800  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7134 ms SOL      D/C/E/F   0   7  26  36  komut  168/ 800  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7141 ms SOL_BIT  D/C/E/F   0   7   0   0  komut  712/ 712  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7153 ms K        D/C/E/F  29  14   0   0  komut  712/ 712  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7163 ms T        D/C/E/F  75  64  37  24  komut  763/ 736  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7175 ms T        D/C/E/F  89  86  84  71  komut  751/ 748  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7185 ms T        D/C/E/F  94  90  91  88  komut  775/ 724  yon   +633 rota   +634 hata   -1  rota 10488 mm
   +7197 ms T        D/C/E/F  98  94  93  91  komut  771/ 728  yon   +633 rota   +634 hata   -0  rota 10488 mm
   +7208 ms T        D/C/E/F  92  93  92  91  komut  784/ 715  yon   +633 rota   +634 hata   -0  rota 10488 mm
   +7219 ms T        D/C/E/F  93  90  88  88  komut  790/ 709  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7230 ms T        D/C/E/F  92  92  92  87  komut  799/ 700  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7240 ms T        D/C/E/F  92  95  92  90  komut  791/ 708  yon   +634 rota   +634 hata   +1  rota 10488 mm
   +7253 ms T        D/C/E/F  92  95  91  88  komut  787/ 712  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7263 ms T        D/C/E/F  90  95  88  88  komut  789/ 710  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7273 ms T        D/C/E/F  91  94  89  90  komut  776/ 723  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7284 ms T        D/C/E/F  92  97  89  88  komut  765/ 734  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7296 ms T        D/C/E/F  95  97  88  87  komut  755/ 744  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7307 ms T        D/C/E/F  94  96  89  89  komut  741/ 758  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7318 ms T        D/C/E/F  95  97  91  90  komut  727/ 772  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7328 ms T        D/C/E/F  97  97  92  91  komut  723/ 776  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7338 ms T        D/C/E/F  97  97  92  93  komut  718/ 781  yon   +635 rota   +634 hata   +1  rota 10488 mm
   +7350 ms T        D/C/E/F  95  95  92  93  komut  712/ 787  yon   +634 rota   +634 hata   +1  rota 10488 mm
   +7361 ms T        D/C/E/F  94  93  90  90  komut  719/ 780  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7373 ms T        D/C/E/F  96  94  89  90  komut  727/ 772  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7384 ms T        D/C/E/F  99  97 100  93  komut  735/ 764  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7397 ms T        D/C/E/F 100 100 100  99  komut  741/ 758  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7407 ms T        D/C/E/F 100  96  96  96  komut  752/ 747  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7418 ms T        D/C/E/F  99  96  94  96  komut  756/ 743  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7429 ms T        D/C/E/F 100 100  99 100  komut  757/ 742  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7441 ms T        D/C/E/F 100 100 100 100  komut  765/ 734  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7451 ms T        D/C/E/F 100 100 100 100  komut  763/ 736  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7463 ms T        D/C/E/F 100 100 100 100  komut  767/ 732  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7473 ms T        D/C/E/F 100 100 100 100  komut  762/ 737  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7484 ms T        D/C/E/F 100 100 100 100  komut  761/ 738  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7496 ms T        D/C/E/F 100 100 100 100  komut  757/ 742  yon   +634 rota   +634 hata   +1  rota 10488 mm
   +7507 ms T        D/C/E/F 100 100 100 100  komut  745/ 754  yon   +634 rota   +634 hata   +1  rota 10488 mm
   +7519 ms T        D/C/E/F 100 100 100  99  komut  744/ 755  yon   +634 rota   +634 hata   +1  rota 10488 mm
   +7529 ms T        D/C/E/F 100 100 100 100  komut  738/ 761  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7540 ms T        D/C/E/F 100 100 100 100  komut  732/ 767  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7553 ms T        D/C/E/F 100 100 100 100  komut  733/ 766  yon   +634 rota   +634 hata   +0  rota 10488 mm
   +7576 ms T        D/C/E/F  98  96  99  97  komut  734/ 765  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7588 ms T        D/C/E/F  98  95  96  95  komut  738/ 761  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7598 ms T        D/C/E/F 100 100 100  98  komut  744/ 755  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7610 ms T        D/C/E/F 100 100  99  98  komut  743/ 756  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7620 ms T        D/C/E/F  93  94  95  94  komut  748/ 751  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7632 ms T        D/C/E/F  97  90  96  96  komut  742/ 757  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7643 ms T        D/C/E/F  98  84 100 100  komut  737/ 762  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7656 ms T        D/C/E/F  59  25 100 100  komut  662/ 837  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7660 ms SOL_BAS  D/C/E/F   0  25  99  98  komut  168/ 800  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7670 ms SOL      D/C/E/F   4   0  98  94  komut  168/ 800  yon   +634 rota   +634 hata   -0  rota 10488 mm
   +7680 ms SOL      D/C/E/F  66  27  99  94  komut  168/ 800  yon   +634 rota   +634 hata   +0  rota 10491 mm
   +7690 ms SOL      D/C/E/F 100  97 100  98  komut  168/ 800  yon   +634 rota   +633 hata   +1  rota 10498 mm
   +7701 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +634 rota   +633 hata   +1  rota 10505 mm
   +7711 ms SOL      D/C/E/F 100  82 100  98  komut  168/ 800  yon   +634 rota   +633 hata   +1  rota 10512 mm
   +7721 ms SOL      D/C/E/F 100  73  98  97  komut  168/ 800  yon   +635 rota   +633 hata   +2  rota 10517 mm
   +7731 ms SOL      D/C/E/F  99  83  98  97  komut  168/ 800  yon   +635 rota   +633 hata   +2  rota 10522 mm
   +7741 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +636 rota   +633 hata   +3  rota 10527 mm
   +7753 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +637 rota   +633 hata   +4  rota 10534 mm
   +7763 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +638 rota   +633 hata   +5  rota 10539 mm
   +7773 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +640 rota   +633 hata   +7  rota 10544 mm
   +7784 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +642 rota   +633 hata   +9  rota 10549 mm
   +7796 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +645 rota   +632 hata  +13  rota 10555 mm
   +7806 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +648 rota   +632 hata  +16  rota 10560 mm
   +7816 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +651 rota   +632 hata  +19  rota 10565 mm
   +7827 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +655 rota   +630 hata  +25  rota 10572 mm
   +7837 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +658 rota   +632 hata  +27  rota 10585 mm
   +7849 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +662 rota   +643 hata  +20  rota 10637 mm
   +7859 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +666  (ROTADAN KOPUK)
   +7869 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +670  (ROTADAN KOPUK)
   +7879 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +673  (ROTADAN KOPUK)
   +7889 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +677  (ROTADAN KOPUK)
   +7901 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +681  (ROTADAN KOPUK)
   +7911 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +684  (ROTADAN KOPUK)
   +7921 ms SOL      D/C/E/F  99 100  99  98  komut  168/ 800  yon   +688  (ROTADAN KOPUK)
   +7933 ms SOL      D/C/E/F  91 100  97  95  komut  168/ 800  yon   +691  (ROTADAN KOPUK)
   +7945 ms SOL      D/C/E/F  45 100  95  93  komut  168/ 800  yon   +694 rota   +723 hata  -29  rota 10992 mm
   +7955 ms SOL      D/C/E/F   4 100  95  93  komut  168/ 800  yon   +697 rota   +723 hata  -26  rota 10988 mm
   +7965 ms SOL      D/C/E/F   0 100  94  91  komut  168/ 800  yon   +700 rota   +723 hata  -23  rota 10984 mm
   +7976 ms SOL      D/C/E/F  15 100  93  88  komut  168/ 800  yon   +703 rota   +724 hata  -21  rota 10981 mm
   +7986 ms SOL      D/C/E/F  58 100  93  90  komut  168/ 800  yon   +705 rota   +723 hata  -18  rota 10977 mm
   +7997 ms SOL      D/C/E/F  99 100  97  92  komut  168/ 800  yon   +708 rota   +723 hata  -15  rota 10972 mm
   +8008 ms SOL      D/C/E/F 100 100  96  91  komut  168/ 800  yon   +711 rota   +723 hata  -12  rota 10968 mm
   +8018 ms SOL      D/C/E/F  99 100  97  91  komut  168/ 800  yon   +713 rota   +723 hata  -10  rota 10965 mm
   +8029 ms SOL      D/C/E/F 100  79  97  91  komut  168/ 800  yon   +717 rota   +723 hata   -6  rota 10961 mm
   +8037 ms SOL      D/C/E/F 100  23  97  93  komut  168/ 800  yon   +718 rota   +723 hata   -5  rota 10959 mm
   +8047 ms SOL_BIT  D/C/E/F 100   0  98  93  komut  740/-200  yon   +721 rota   +723 hata   -2  rota 10954 mm
   +8059 ms T        D/C/E/F  98  20  98  93  komut  740/-200  yon   +725 rota   +723 hata   +2  rota 10949 mm
   +8069 ms T        D/C/E/F  98  81 100  95  komut  740/-200  yon   +727 rota   +723 hata   +4  rota 10946 mm
   +8081 ms T        D/C/E/F 100 100  90  98  komut  740/-200  yon   +730 rota   +723 hata   +7  rota 10941 mm
   +8093 ms T        D/C/E/F 100 100  28  98  komut  845/ 445  yon   +733 rota   +723 hata  +10  rota 10936 mm
   +8103 ms T        D/C/E/F  96 100   0  98  komut  875/ 475  yon   +735 rota   +724 hata  +11  rota 10933 mm
   +8115 ms T        D/C/E/F  92 100   7  97  komut  905/ 505  yon   +737 rota   +723 hata  +13  rota 10929 mm
   +8128 ms T        D/C/E/F  92 100  62  98  komut  799/ 670  yon   +738 rota   +724 hata  +14  rota 10923 mm
   +8139 ms T        D/C/E/F  97 100  70  98  komut  705/ 794  yon   +738 rota   +723 hata  +15  rota 10919 mm
   +8151 ms T        D/C/E/F  95 100  64  94  komut  629/ 870  yon   +737 rota   +723 hata  +14  rota 10913 mm
   +8163 ms T        D/C/E/F  91  99  48  90  komut  619/ 880  yon   +736 rota   +723 hata  +13  rota 10906 mm
   +8174 ms T        D/C/E/F  90  97   9  90  komut  628/ 871  yon   +735 rota   +723 hata  +11  rota 10901 mm
   +8185 ms T        D/C/E/F  92 100   0  92  komut  628/ 871  yon   +733 rota   +723 hata  +10  rota 10896 mm
   +8196 ms T        D/C/E/F  93 100   0  95  komut  631/ 868  yon   +731 rota   +723 hata   +8  rota 10891 mm
   +8207 ms T        D/C/E/F  90 100   0  91  komut  647/ 852  yon   +730 rota   +723 hata   +7  rota 10883 mm
   +8218 ms T        D/C/E/F  92 100  16  89  komut  667/ 832  yon   +729 rota   +723 hata   +5  rota 10876 mm
   +8228 ms T        D/C/E/F  94 100  36  88  komut  673/ 826  yon   +728 rota   +723 hata   +4  rota 10870 mm
   +8238 ms T        D/C/E/F  94 100  54  90  komut  684/ 815  yon   +727 rota   +723 hata   +4  rota 10864 mm
   +8249 ms T        D/C/E/F  96 100  66  96  komut  711/ 788  yon   +726 rota   +723 hata   +3  rota 10858 mm
   +8261 ms T        D/C/E/F  99 100  76  93  komut  729/ 770  yon   +726 rota   +723 hata   +3  rota 10851 mm
   +8272 ms T        D/C/E/F  98 100  81  94  komut  750/ 749  yon   +726 rota   +723 hata   +3  rota 10845 mm
   +8282 ms T        D/C/E/F  95 100  81  95  komut  772/ 727  yon   +726 rota   +723 hata   +3  rota 10839 mm
   +8294 ms T        D/C/E/F  95 100  78  93  komut  786/ 713  yon   +726 rota   +723 hata   +3  rota 10833 mm
   +8306 ms T        D/C/E/F  94 100  76  91  komut  793/ 706  yon   +726 rota   +723 hata   +3  rota 10827 mm
   +8316 ms T        D/C/E/F  95 100  74  88  komut  791/ 708  yon   +726 rota   +723 hata   +3  rota 10821 mm
   +8338 ms T        D/C/E/F  95 100  75  88  komut  787/ 712  yon   +726 rota   +723 hata   +3  rota 10816 mm
   +8351 ms T        D/C/E/F  90  85  60  81  komut  771/ 728  yon   +726 rota   +723 hata   +3  rota 10801 mm
   +8361 ms T        D/C/E/F  64  27  62  87  komut  683/ 816  yon   +726 rota   +723 hata   +3  rota 10793 mm
   +8366 ms SOL_BAS  D/C/E/F   9  27  62  87  komut  168/ 800  yon   +726 rota   +723 hata   +3  rota 10792 mm
   +8376 ms SOL      D/C/E/F   0   0  68  96  komut  168/ 800  yon   +726 rota   +723 hata   +3  rota 10782 mm
   +8386 ms SOL      D/C/E/F  44  20  82  99  komut  168/ 800  yon   +725 rota   +723 hata   +3  rota 10778 mm
   +8396 ms SOL      D/C/E/F  91  88  99  96  komut  168/ 800  yon   +725 rota   +723 hata   +2  rota 10772 mm
   +8406 ms SOL      D/C/E/F  94 100 100  94  komut  168/ 800  yon   +725 rota   +723 hata   +2  rota 10767 mm
   +8416 ms SOL      D/C/E/F  96 100 100  95  komut  168/ 800  yon   +725 rota   +723 hata   +2  rota 10761 mm
   +8426 ms SOL      D/C/E/F  96 100 100  95  komut  168/ 800  yon   +725 rota   +723 hata   +1  rota 10757 mm
   +8436 ms SOL      D/C/E/F  94 100  98  90  komut  168/ 800  yon   +725 rota   +724 hata   +1  rota 10753 mm
   +8448 ms SOL      D/C/E/F 100 100 100  92  komut  168/ 800  yon   +725 rota   +725 hata   +1  rota 10747 mm
   +8459 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +726 rota   +726 hata   +0  rota 10741 mm
   +8470 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +727 rota   +727 hata   +0  rota 10736 mm
   +8481 ms SOL      D/C/E/F 100 100 100  94  komut  168/ 800  yon   +729 rota   +729 hata   +0  rota 10731 mm
   +8493 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +731 rota   +731 hata   +0  rota 10724 mm
   +8503 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +734 rota   +734 hata   -0  rota 10718 mm
   +8513 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +737 rota   +737 hata   +0  rota 10713 mm
   +8525 ms SOL      D/C/E/F 100 100 100  92  komut  168/ 800  yon   +741 rota   +740 hata   +1  rota 10708 mm
   +8535 ms SOL      D/C/E/F 100 100 100  92  komut  168/ 800  yon   +744 rota   +743 hata   +1  rota 10702 mm
   +8546 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +747 rota   +746 hata   +1  rota 10696 mm
   +8556 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +751 rota   +749 hata   +2  rota 10691 mm
   +8566 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +754 rota   +752 hata   +2  rota 10686 mm
   +8576 ms SOL      D/C/E/F 100 100 100  94  komut  168/ 800  yon   +758 rota   +758 hata   -0  rota 10674 mm
   +8586 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +761 rota   +761 hata   -0  rota 10669 mm
   +8596 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +765 rota   +764 hata   +1  rota 10664 mm
   +8606 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +768 rota   +768 hata   +0  rota 10656 mm
   +8616 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +772 rota   +772 hata   -0  rota 10650 mm
   +8626 ms SOL      D/C/E/F  99 100 100 100  komut  168/ 800  yon   +775 rota   +775 hata   +0  rota 10645 mm
   +8638 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +779 rota   +778 hata   +1  rota 10641 mm
   +8648 ms SOL      D/C/E/F  90 100 100 100  komut  168/ 800  yon   +782 rota   +780 hata   +2  rota 10637 mm
   +8660 ms SOL      D/C/E/F  39 100 100 100  komut  168/ 800  yon   +785 rota   +782 hata   +3  rota 10633 mm
   +8670 ms SOL      D/C/E/F   0 100 100  98  komut  168/ 800  yon   +788 rota   +786 hata   +2  rota 10628 mm
   +8680 ms SOL      D/C/E/F   0 100 100  97  komut  168/ 800  yon   +791 rota   +790 hata   +1  rota 10620 mm
   +8690 ms SOL      D/C/E/F  25 100 100  97  komut  168/ 800  yon   +793 rota   +793 hata   +0  rota 10615 mm
   +8700 ms SOL      D/C/E/F  72 100 100  98  komut  168/ 800  yon   +796 rota   +796 hata   +0  rota 10611 mm
   +8711 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +799 rota   +798 hata   +1  rota 10605 mm
   +8721 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +801 rota   +800 hata   +1  rota 10602 mm
   +8731 ms SOL      D/C/E/F  99 100 100  94  komut  168/ 800  yon   +804 rota   +802 hata   +1  rota 10596 mm
   +8742 ms SOL      D/C/E/F  99  96 100  95  komut  168/ 800  yon   +806 rota   +806 hata   +1  rota 10588 mm
   +8753 ms SOL      D/C/E/F 100   5 100  98  komut  168/ 800  yon   +809 rota   +808 hata   +1  rota 10582 mm
   +8754 ms SOL      D/C/E/F 100   5 100  98  komut  168/ 800  yon   +809 rota   +808 hata   +1  rota 10582 mm
   +8764 ms SOL_BIT  D/C/E/F 100   0 100  94  komut  740/-200  yon   +812 rota   +809 hata   +3  rota 10578 mm
   +8775 ms T        D/C/E/F  99  41  97  90  komut  740/-200  yon   +815 rota   +810 hata   +5  rota 10574 mm
   +8785 ms T        D/C/E/F  97  96  96  96  komut  740/-200  yon   +818 rota   +811 hata   +7  rota 10570 mm
   +8795 ms T        D/C/E/F 100 100  91 100  komut  740/-200  yon   +821 rota   +812 hata   +9  rota 10566 mm
   +8807 ms T        D/C/E/F  99 100  25  98  komut  845/ 445  yon   +823 rota   +813 hata  +11  rota 10560 mm
   +8817 ms T        D/C/E/F  89  96   0  91  komut  875/ 475  yon   +826 rota   +814 hata  +12  rota 10558 mm
   +8827 ms T        D/C/E/F  86  94  17  92  komut  905/ 505  yon   +828 rota   +813 hata  +14  rota 10554 mm
   +8838 ms T        D/C/E/F  86  95  90  96  komut  845/ 624  yon   +829 rota   +813 hata  +16  rota 10550 mm
   +8851 ms T        D/C/E/F  89  96  93  95  komut  763/ 736  yon   +830 rota   +814 hata  +16  rota 10546 mm
   +8861 ms T        D/C/E/F  86  94  90  93  komut  691/ 808  yon   +830 rota   +813 hata  +16  rota 10539 mm
   +8871 ms T        D/C/E/F  85  91  88  90  komut  635/ 864  yon   +829 rota   +813 hata  +16  rota 10534 mm
   +8884 ms T        D/C/E/F  86  90  85  87  komut  608/ 891  yon   +828 rota   +813 hata  +15  rota 10528 mm
   +8896 ms T        D/C/E/F  86  91  78  85  komut  605/ 894  yon   +827 rota   +813 hata  +14  rota 10522 mm
   +8908 ms T        D/C/E/F  88  93  56  90  komut  611/ 888  yon   +826 rota   +813 hata  +13  rota 10515 mm
   +8920 ms T        D/C/E/F  92  95  41  90  komut  650/ 849  yon   +825 rota   +813 hata  +11  rota 10509 mm
   +8930 ms T        D/C/E/F  91  95  26  87  komut  687/ 812  yon   +824 rota   +813 hata  +10  rota 10503 mm
   +8942 ms T        D/C/E/F  91  93  16  85  komut  735/ 764  yon   +823 rota   +813 hata   +9  rota 10495 mm
   +8952 ms T        D/C/E/F  92  94  11  88  komut  770/ 729  yon   +822 rota   +814 hata   +8  rota 10489 mm
   +8963 ms T        D/C/E/F  92  93   9  86  komut  795/ 704  yon   +822 rota   +814 hata   +7  rota 10484 mm
   +8973 ms T        D/C/E/F  90  90  10  85  komut  812/ 687  yon   +821 rota   +815 hata   +6  rota 10479 mm
   +8983 ms T        D/C/E/F  89  91  12  87  komut  819/ 680  yon   +821 rota   +817 hata   +5  rota 10473 mm
   +8995 ms T        D/C/E/F  91  93  19  89  komut  819/ 680  yon   +821 rota   +818 hata   +3  rota 10467 mm
   +9005 ms T        D/C/E/F  90  95  22  90  komut  815/ 684  yon   +821 rota   +819 hata   +2  rota 10464 mm
   +9017 ms T        D/C/E/F  90  95  24  90  komut  807/ 692  yon   +821 rota   +819 hata   +2  rota 10464 mm
   +9027 ms T        D/C/E/F  90  95  27  90  komut  796/ 703  yon   +821 rota   +819 hata   +2  rota 10464 mm
   +9037 ms T        D/C/E/F  93  96  29  92  komut  781/ 718  yon   +821 rota   +819 hata   +2  rota 10464 mm
   +9050 ms T        D/C/E/F  94 100  30  94  komut  769/ 730  yon   +821 rota   +819 hata   +2  rota 10464 mm
   +9061 ms T        D/C/E/F  95  99  28  92  komut  761/ 738  yon   +820 rota   +819 hata   +1  rota 10464 mm
   +9072 ms T        D/C/E/F  93  97  26  94  komut  753/ 746  yon   +820 rota   +819 hata   +1  rota 10464 mm
   +9096 ms T        D/C/E/F  64  46   8  97  komut  721/ 778  yon   +820 rota   +819 hata   +0  rota 10464 mm
   +9102 ms SOL_BAS  D/C/E/F   0  16   6  99  komut  168/ 800  yon   +819 rota   +819 hata   -1  rota 10464 mm
   +9112 ms SOL      D/C/E/F  60  87 100 100  komut  168/ 800  yon   +818 rota   +819 hata   -1  rota 10464 mm
   +9124 ms SOL      D/C/E/F  98 100  94 100  komut  168/ 800  yon   +817 rota   +819 hata   -2  rota 10464 mm
   +9134 ms SOL      D/C/E/F  99 100  72  98  komut  168/ 800  yon   +817 rota   +819 hata   -2  rota 10464 mm
   +9145 ms SOL      D/C/E/F 100  95  73  97  komut  168/ 800  yon   +817 rota   +819 hata   -3  rota 10464 mm
   +9156 ms SOL      D/C/E/F 100  93  78  96  komut  168/ 800  yon   +816 rota   +819 hata   -3  rota 10464 mm
   +9168 ms SOL      D/C/E/F 100  97  88  95  komut  168/ 800  yon   +816 rota   +819 hata   -3  rota 10464 mm
   +9178 ms SOL      D/C/E/F 100 100  96  94  komut  168/ 800  yon   +816 rota   +819 hata   -3  rota 10464 mm
   +9188 ms SOL      D/C/E/F 100 100  96  94  komut  168/ 800  yon   +817 rota   +819 hata   -2  rota 10464 mm
   +9198 ms SOL      D/C/E/F 100 100  97  94  komut  168/ 800  yon   +818 rota   +819 hata   -1  rota 10464 mm
   +9208 ms SOL      D/C/E/F  99 100  97  96  komut  168/ 800  yon   +819 rota   +821 hata   -1  rota 10461 mm
   +9218 ms SOL      D/C/E/F 100 100  98  98  komut  168/ 800  yon   +821 rota   +823 hata   -2  rota 10455 mm
   +9228 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +823 rota   +826 hata   -2  rota 10449 mm
   +9238 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +826 rota   +828 hata   -2  rota 10443 mm
   +9249 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +829 rota   +831 hata   -2  rota 10438 mm
   +9259 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +832 rota   +834 hata   -2  rota 10433 mm
   +9269 ms SOL      D/C/E/F 100 100  95  97  komut  168/ 800  yon   +835 rota   +836 hata   -1  rota 10428 mm
   +9279 ms SOL      D/C/E/F  97  99  89  89  komut  168/ 800  yon   +839 rota   +839 hata   -0  rota 10423 mm
   +9290 ms SOL      D/C/E/F  95  97  91  87  komut  168/ 800  yon   +842 rota   +841 hata   +2  rota 10419 mm
   +9300 ms SOL      D/C/E/F 100 100  97  96  komut  168/ 800  yon   +846 rota   +843 hata   +3  rota 10416 mm
   +9310 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +850 rota   +849 hata   +1  rota 10406 mm
   +9321 ms SOL      D/C/E/F 100 100  96  93  komut  168/ 800  yon   +853 rota   +853 hata   +0  rota 10399 mm
   +9331 ms SOL      D/C/E/F  96 100  92  90  komut  168/ 800  yon   +857 rota   +856 hata   +1  rota 10394 mm
   +9341 ms SOL      D/C/E/F  97  98  93  90  komut  168/ 800  yon   +861 rota   +860 hata   +1  rota 10388 mm
   +9352 ms SOL      D/C/E/F  99 100  94  93  komut  168/ 800  yon   +864 rota   +865 hata   -1  rota 10378 mm
   +9364 ms SOL      D/C/E/F  97 100  95  93  komut  168/ 800  yon   +868 rota   +868 hata   -1  rota 10374 mm
   +9374 ms SOL      D/C/E/F  94 100  93  93  komut  168/ 800  yon   +871 rota   +870 hata   +1  rota 10370 mm
   +9384 ms SOL      D/C/E/F  92  97  92  94  komut  168/ 800  yon   +874 rota   +873 hata   +2  rota 10366 mm
   +9395 ms SOL      D/C/E/F  92  97  93  92  komut  168/ 800  yon   +877 rota   +876 hata   +1  rota 10360 mm
   +9406 ms SOL      D/C/E/F  47  99  93  92  komut  168/ 800  yon   +880 rota   +878 hata   +2  rota 10356 mm
   +9416 ms SOL      D/C/E/F   7 100  92  91  komut  168/ 800  yon   +883 rota   +880 hata   +3  rota 10352 mm
   +9426 ms SOL      D/C/E/F   0  99  91  90  komut  168/ 800  yon   +885 rota   +884 hata   +1  rota 10344 mm
   +9436 ms SOL      D/C/E/F  11 100  93  89  komut  168/ 800  yon   +888 rota   +888 hata   +0  rota 10338 mm
   +9446 ms SOL      D/C/E/F  59  99  93  89  komut  168/ 800  yon   +890 rota   +890 hata   +1  rota 10332 mm
   +9458 ms SOL      D/C/E/F  95 100  93  90  komut  168/ 800  yon   +894 rota   +893 hata   +2  rota 10328 mm
   +9468 ms SOL      D/C/E/F  98 100  96  92  komut  168/ 800  yon   +897 rota   +894 hata   +3  rota 10325 mm
   +9478 ms SOL      D/C/E/F 100 100  97  97  komut  168/ 800  yon   +899 rota   +895 hata   +4  rota 10321 mm
   +9488 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +902 rota   +897 hata   +5  rota 10317 mm
   +9499 ms SOL      D/C/E/F 100   7 100 100  komut  168/ 800  yon   +905 rota   +898 hata   +7  rota 10313 mm
   +9501 ms SOL      D/C/E/F 100   7 100 100  komut  168/ 800  yon   +905 rota   +898 hata   +7  rota 10313 mm
   +9511 ms SOL_BIT  D/C/E/F  95   0  93  96  komut  740/-200  yon   +908 rota   +899 hata   +9  rota 10308 mm
   +9522 ms T        D/C/E/F  96  43  94  90  komut  740/-200  yon   +912 rota   +901 hata  +11  rota 10303 mm
   +9532 ms T        D/C/E/F 100 100  95  94  komut  740/-200  yon   +915 rota   +902 hata  +13  rota 10299 mm
   +9542 ms T        D/C/E/F 100 100  33 100  komut  740/-200  yon   +917 rota   +902 hata  +16  rota 10295 mm
   +9553 ms T        D/C/E/F 100 100   0  98  komut  740/-200  yon   +920 rota   +902 hata  +18  rota 10291 mm
   +9565 ms T        D/C/E/F  98 100  23  92  komut  875/ 475  yon   +923 rota   +903 hata  +20  rota 10288 mm
   +9576 ms T        D/C/E/F  86  98  78  96  komut  905/ 505  yon   +925 rota   +903 hata  +21  rota 10284 mm
   +9587 ms T        D/C/E/F  90 100  96 100  komut  810/ 659  yon   +926 rota   +903 hata  +23  rota 10280 mm
   +9597 ms T        D/C/E/F  91 100  98 100  komut  748/ 751  yon   +926 rota   +903 hata  +23  rota 10276 mm
   +9608 ms T        D/C/E/F  91  98  97  96  komut  655/ 844  yon   +926 rota   +904 hata  +23  rota 10271 mm
   +9619 ms T        D/C/E/F  88  95  94  95  komut  591/ 908  yon   +925 rota   +904 hata  +22  rota 10266 mm
   +9629 ms T        D/C/E/F  89  95  89  88  komut  561/ 938  yon   +924 rota   +904 hata  +21  rota 10261 mm
   +9640 ms T        D/C/E/F  91  98  92  87  komut  550/ 950  yon   +923 rota   +904 hata  +19  rota 10255 mm
   +9651 ms T        D/C/E/F  92 100  93  91  komut  550/ 950  yon   +921 rota   +903 hata  +18  rota 10251 mm
   +9663 ms T        D/C/E/F  91 100  82  93  komut  568/ 931  yon   +920 rota   +904 hata  +16  rota 10244 mm
   +9673 ms T        D/C/E/F  90  97  61  87  komut  619/ 880  yon   +918 rota   +903 hata  +15  rota 10238 mm
   +9685 ms T        D/C/E/F  86  94  45  81  komut  653/ 846  yon   +917 rota   +904 hata  +14  rota 10232 mm
   +9697 ms T        D/C/E/F  85  94  35  82  komut  717/ 782  yon   +916 rota   +904 hata  +13  rota 10224 mm
   +9707 ms T        D/C/E/F  88  95  30  83  komut  750/ 749  yon   +916 rota   +903 hata  +12  rota 10218 mm
   +9717 ms T        D/C/E/F  89  96  32  84  komut  770/ 729  yon   +915 rota   +904 hata  +12  rota 10211 mm
   +9728 ms T        D/C/E/F  91  96  34  86  komut  789/ 710  yon   +915 rota   +903 hata  +12  rota 10204 mm
   +9739 ms T        D/C/E/F  92  97  39  86  komut  805/ 694  yon   +915 rota   +903 hata  +11  rota 10198 mm
   +9749 ms T        D/C/E/F  91  98  45  86  komut  814/ 685  yon   +915 rota   +904 hata  +12  rota 10192 mm
   +9761 ms T        D/C/E/F  92 100  53  84  komut  810/ 689  yon   +915 rota   +904 hata  +12  rota 10185 mm
   +9772 ms T        D/C/E/F  94 100  62  56  komut  801/ 698  yon   +915 rota   +904 hata  +12  rota 10180 mm
   +9779 ms SAG_BAS  D/C/E/F  94 100  70  10  komut  800/ 264  yon   +915 rota   +904 hata  +12  rota 10175 mm
   +9791 ms SAG      D/C/E/F  94  98  50   0  komut  800/ 264  yon   +915 rota   +904 hata  +12  rota 10168 mm
   +9801 ms SAG      D/C/E/F  76  70   9  22  komut  800/ 168  yon   +915 rota   +904 hata  +12  rota 10164 mm
   +9811 ms SAG_BIT  D/C/E/F  25  12   1  71  komut  712/ 712  yon   +915 rota   +904 hata  +12  rota 10159 mm
   +9821 ms T        D/C/E/F   0   0  39  91  komut  659/ 840  yon   +915 rota   +904 hata  +11  rota 10154 mm
   +9833 ms T        D/C/E/F  23  40  91  91  komut  612/ 887  yon   +915 rota   +904 hata  +11  rota 10147 mm
   +9843 ms T        D/C/E/F  80  95  96  92  komut  693/ 806  yon   +914 rota   +904 hata  +11  rota 10141 mm
   +9864 ms T        D/C/E/F  96  86 100 100  komut  635/ 864  yon   +913 rota   +904 hata  +10  rota 10131 mm
   +9876 ms T        D/C/E/F 100  71  97  99  komut  623/ 876  yon   +912 rota   +904 hata   +9  rota 10122 mm
   +9890 ms T        D/C/E/F  97  71  86  98  komut  639/ 860  yon   +911 rota   +904 hata   +8  rota 10114 mm
   +9901 ms T        D/C/E/F  95  85  74  96  komut  672/ 827  yon   +911 rota   +904 hata   +7  rota 10106 mm
   +9912 ms T        D/C/E/F  97 100  64  96  komut  707/ 792  yon   +910 rota   +904 hata   +7  rota 10099 mm
   +9924 ms T        D/C/E/F  98 100  42  96  komut  736/ 763  yon   +909 rota   +904 hata   +6  rota 10091 mm
   +9935 ms T        D/C/E/F  95 100  34  93  komut  773/ 726  yon   +909 rota   +904 hata   +5  rota 10082 mm
   +9946 ms T        D/C/E/F  97 100  28  92  komut  792/ 707  yon   +909 rota   +904 hata   +5  rota 10075 mm
   +9957 ms T        D/C/E/F 100 100  26  98  komut  813/ 686  yon   +909 rota   +904 hata   +5  rota 10067 mm
   +9968 ms T        D/C/E/F 100 100  27  98  komut  830/ 669  yon   +909 rota   +904 hata   +5  rota 10060 mm
   +9979 ms T        D/C/E/F  99 100  29  97  komut  845/ 654  yon   +909 rota   +904 hata   +5  rota 10052 mm
   +9991 ms T        D/C/E/F  97 100  39  95  komut  836/ 663  yon   +909 rota   +904 hata   +5  rota 10045 mm
  +10001 ms T        D/C/E/F  97 100  44  95  komut  830/ 669  yon   +909 rota   +904 hata   +5  rota 10037 mm
  +10012 ms T        D/C/E/F  93 100  48  93  komut  819/ 680  yon   +909 rota   +904 hata   +5  rota 10028 mm
  +10022 ms T        D/C/E/F  90  97  53  90  komut  796/ 703  yon   +909 rota   +904 hata   +6  rota 10022 mm
  +10032 ms T        D/C/E/F  90 100  60  97  komut  780/ 719  yon   +909 rota   +904 hata   +6  rota 10013 mm
  +10043 ms T        D/C/E/F  96 100  65  98  komut  758/ 741  yon   +909 rota   +904 hata   +5  rota 10006 mm
  +10055 ms T        D/C/E/F  98 100  62  97  komut  743/ 756  yon   +909 rota   +904 hata   +5  rota  9997 mm
  +10065 ms T        D/C/E/F  94 100  58  96  komut  734/ 765  yon   +909 rota   +904 hata   +5  rota  9991 mm
  +10077 ms T        D/C/E/F  94 100  55  98  komut  727/ 772  yon   +908 rota   +904 hata   +5  rota  9983 mm
  +10088 ms T        D/C/E/F  99 100  38  97  komut  742/ 757  yon   +908 rota   +904 hata   +4  rota  9975 mm
  +10100 ms T        D/C/E/F  98 100  27  95  komut  749/ 750  yon   +907 rota   +904 hata   +3  rota  9967 mm
  +10111 ms T        D/C/E/F  92 100  17  93  komut  762/ 737  yon   +907 rota   +904 hata   +3  rota  9959 mm
  +10122 ms T        D/C/E/F  98 100   8  93  komut  777/ 722  yon   +906 rota   +904 hata   +2  rota  9950 mm
  +10133 ms T        D/C/E/F 100 100   2  93  komut  789/ 710  yon   +906 rota   +904 hata   +2  rota  9944 mm
  +10143 ms T        D/C/E/F 100 100   0 100  komut  791/ 708  yon   +905 rota   +904 hata   +2  rota  9935 mm
  +10154 ms T        D/C/E/F 100 100   0  98  komut  808/ 691  yon   +905 rota   +904 hata   +1  rota  9926 mm
  +10166 ms T        D/C/E/F 100 100   0  92  komut  810/ 689  yon   +905 rota   +904 hata   +1  rota  9919 mm
  +10177 ms T        D/C/E/F  96 100   0  92  komut  812/ 687  yon   +904 rota   +904 hata   +1  rota  9910 mm
  +10188 ms T        D/C/E/F 100 100   0  97  komut  816/ 683  yon   +904 rota   +904 hata   +0  rota  9904 mm
  +10200 ms T        D/C/E/F 100 100   0  98  komut  815/ 684  yon   +904 rota   +904 hata   +0  rota  9896 mm
  +10210 ms T        D/C/E/F 100 100   1  93  komut  806/ 693  yon   +904 rota   +904 hata   -0  rota  9888 mm
  +10224 ms T        D/C/E/F  98 100   6  94  komut  798/ 701  yon   +903 rota   +903 hata   -0  rota  9880 mm
  +10235 ms T        D/C/E/F 100 100  27  98  komut  761/ 738  yon   +903 rota   +903 hata   -0  rota  9880 mm
  +10246 ms T        D/C/E/F 100 100  40  98  komut  744/ 755  yon   +903 rota   +902 hata   +0  rota  9872 mm
  +10258 ms T        D/C/E/F 100 100  53  98  komut  729/ 770  yon   +902 rota   +902 hata   -0  rota  9872 mm
  +10271 ms T        D/C/E/F 100 100  66  98  komut  708/ 791  yon   +902 rota   +902 hata   -0  rota  9869 mm
  +10282 ms T        D/C/E/F 100 100  85 100  komut  687/ 812  yon   +901 rota   +901 hata   +0  rota  9864 mm
  +10294 ms T        D/C/E/F 100 100 100 100  komut  680/ 819  yon   +901 rota   +901 hata   -0  rota  9864 mm
  +10304 ms T        D/C/E/F 100 100 100  99  komut  692/ 807  yon   +900 rota   +901 hata   -0  rota  9864 mm
  +10315 ms T        D/C/E/F  99  85 100  95  komut  685/ 814  yon   +900 rota   +901 hata   -1  rota  9864 mm
  +10327 ms T        D/C/E/F 100  71 100  95  komut  682/ 817  yon   +900 rota   +901 hata   -1  rota  9864 mm
  +10337 ms T        D/C/E/F 100  58 100  96  komut  684/ 815  yon   +899 rota   +901 hata   -1  rota  9864 mm
  +10348 ms T        D/C/E/F 100  45 100  98  komut  681/ 818  yon   +899 rota   +901 hata   -1  rota  9864 mm
  +10358 ms T        D/C/E/F  98  33 100  98  komut  679/ 820  yon   +899 rota   +901 hata   -1  rota  9864 mm
  +10370 ms T        D/C/E/F  98  23 100  96  komut  687/ 812  yon   +899 rota   +901 hata   -1  rota  9864 mm
  +10381 ms T        D/C/E/F  97  15 100  98  komut  689/ 810  yon   +899 rota   +901 hata   -1  rota  9864 mm
  +10392 ms T        D/C/E/F  89  11 100  98  komut  700/ 799  yon   +900 rota   +901 hata   -1  rota  9864 mm
  +10404 ms T        D/C/E/F  69   4 100  97  komut  703/ 796  yon   +900 rota   +901 hata   -1  rota  9864 mm
  +10416 ms T        D/C/E/F  70   3 100  94  komut  708/ 791  yon   +900 rota   +901 hata   -0  rota  9864 mm
  +10428 ms T        D/C/E/F  75   3 100 100  komut  721/ 778  yon   +901 rota   +901 hata   +0  rota  9864 mm
  +10439 ms T        D/C/E/F  84   3 100 100  komut  722/ 777  yon   +901 rota   +901 hata   +1  rota  9864 mm
  +10449 ms T        D/C/E/F  75   3 100  98  komut  726/ 773  yon   +902 rota   +901 hata   +1  rota  9864 mm
  +10459 ms SOL_BAS  D/C/E/F  14   1 100  97  komut  168/ 800  yon   +902 rota   +901 hata   +2  rota  9864 mm
  +10470 ms SOL      D/C/E/F   0   0 100 100  komut  168/ 800  yon   +903 rota   +901 hata   +2  rota  9864 mm
  +10480 ms SOL      D/C/E/F  40   0 100 100  komut  168/ 800  yon   +903 rota   +901 hata   +2  rota  9864 mm
  +10491 ms SOL      D/C/E/F  96  44 100  99  komut  168/ 800  yon   +904 rota   +901 hata   +3  rota  9864 mm
  +10503 ms SOL      D/C/E/F  94 100  97  93  komut  168/ 800  yon   +904 rota   +901 hata   +4  rota  9864 mm
  +10513 ms SOL      D/C/E/F  96 100 100  97  komut  168/ 800  yon   +905 rota   +901 hata   +4  rota  9864 mm
  +10523 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +906 rota   +901 hata   +5  rota  9864 mm
  +10533 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +906 rota   +901 hata   +6  rota  9864 mm
  +10543 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +907 rota   +901 hata   +6  rota  9864 mm
  +10562 ms SOL      D/C/E/F 100 100 100  99  komut  168/ 800  yon   +908 rota   +901 hata   +7  rota  9864 mm
  +10573 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +912 rota   +901 hata  +11  rota  9864 mm
  +10583 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +913 rota   +901 hata  +13  rota  9864 mm
  +10593 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +916 rota   +901 hata  +15  rota  9864 mm
  +10603 ms SOL      D/C/E/F 100 100 100  95  komut  168/ 800  yon   +918 rota   +901 hata  +18  rota  9864 mm
  +10613 ms SOL      D/C/E/F 100 100  99  93  komut  168/ 800  yon   +921 rota   +901 hata  +21  rota  9864 mm
  +10623 ms SOL      D/C/E/F 100 100 100  96  komut  168/ 800  yon   +924 rota   +900 hata  +24  rota  9862 mm
  +10634 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +928 rota   +899 hata  +30  rota  9857 mm
  +10644 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +931 rota   +901 hata  +30  rota  9846 mm
  +10655 ms SOL      D/C/E/F 100 100 100 100  komut  168/ 800  yon   +935  (ROTADAN KOPUK)
  +10665 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +939  (ROTADAN KOPUK)
  +10675 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +942  (ROTADAN KOPUK)
  +10685 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +945  (ROTADAN KOPUK)
  +10695 ms SOL      D/C/E/F 100 100 100  97  komut  168/ 800  yon   +949  (ROTADAN KOPUK)
  +10706 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +953  (ROTADAN KOPUK)
  +10716 ms SOL      D/C/E/F 100 100 100  98  komut  168/ 800  yon   +956  (ROTADAN KOPUK)
  +10726 ms SOL      D/C/E/F  97 100 100  98  komut  168/ 800  yon   +959  (ROTADAN KOPUK)
  +10736 ms SOL      D/C/E/F  48 100 100  98  komut  168/ 800  yon   +963  (ROTADAN KOPUK)
  +10746 ms SOL      D/C/E/F   1 100 100  98  komut  168/ 800  yon   +965  (ROTADAN KOPUK)
  +10756 ms SOL      D/C/E/F   1 100  98  95  komut  168/ 800  yon   +968  (ROTADAN KOPUK)
  +10766 ms SOL      D/C/E/F  44 100  96  94  komut  168/ 800  yon   +971  (ROTADAN KOPUK)
  +10776 ms SOL      D/C/E/F  91  99  96  93  komut  168/ 800  yon   +974  (ROTADAN KOPUK)
  +10786 ms SOL      D/C/E/F 100 100  96  93  komut  168/ 800  yon   +977  (ROTADAN KOPUK)
  +10796 ms SOL      D/C/E/F 100  99  96  94  komut  168/ 800  yon   +980  (ROTADAN KOPUK)
  +10806 ms SOL      D/C/E/F  99  90  94  90  komut  168/ 800  yon   +982  (ROTADAN KOPUK)
  +10816 ms SOL      D/C/E/F  97  40  95  91  komut  168/ 800  yon   +985  (ROTADAN KOPUK)
  +10817 ms SOL      D/C/E/F  97  40  95  91  komut  168/ 800  yon   +985  (ROTADAN KOPUK)
  +10827 ms SOL_BIT  D/C/E/F  96   0  95  96  komut  740/-200  yon   +988  (ROTADAN KOPUK)
  +10838 ms T        D/C/E/F  99   6  96  90  komut  740/-200  yon   +991  (ROTADAN KOPUK)
  +10848 ms T        D/C/E/F  98  63  92  91  komut  740/-200  yon   +994  (ROTADAN KOPUK)
  +10858 ms T        D/C/E/F  94  97  92  91  komut  740/-200  yon   +996  (ROTADAN KOPUK)
  +10868 ms T        D/C/E/F  93  99  81  90  komut  740/-200  yon   +998  (ROTADAN KOPUK)
  +10879 ms T        D/C/E/F  94  99   0  87  komut  875/ 475  yon  +1001  (ROTADAN KOPUK)
  +10889 ms T        D/C/E/F  90  96   0  87  komut  905/ 505  yon  +1002  (ROTADAN KOPUK)
  +10901 ms T        D/C/E/F  84  94  23  90  komut  897/ 572  yon  +1004  (ROTADAN KOPUK)
  +10913 ms T        D/C/E/F  87  93  38  92  komut  787/ 712  yon  +1004  (ROTADAN KOPUK)
  +10923 ms T        D/C/E/F  90  95  42  92  komut  706/ 793  yon  +1004  (ROTADAN KOPUK)
  +10935 ms T        D/C/E/F  89  92  33  89  komut  662/ 837  yon  +1003  (ROTADAN KOPUK)
  +10946 ms T        D/C/E/F  88  90  17  86  komut  627/ 872  yon  +1002  (ROTADAN KOPUK)
  +10958 ms T        D/C/E/F  89  91   0  86  komut  628/ 871  yon  +1000  (ROTADAN KOPUK)
  +10969 ms T        D/C/E/F  95  98   0  90  komut  636/ 863  yon   +999  (ROTADAN KOPUK)
  +10979 ms T        D/C/E/F  98 100   6  95  komut  621/ 878  yon   +997  (ROTADAN KOPUK)
  +10990 ms T        D/C/E/F  95 100  29  88  komut  618/ 881  yon   +996  (ROTADAN KOPUK)
  +11003 ms T        D/C/E/F  89  91  48  83  komut  614/ 885  yon   +995  (ROTADAN KOPUK)
  +11013 ms T        D/C/E/F  89  91  66  82  komut  637/ 862  yon   +994  (ROTADAN KOPUK)
  +11026 ms T        D/C/E/F  92  93  86  83  komut  671/ 828  yon   +993  (ROTADAN KOPUK)
  +11037 ms T        D/C/E/F  91  92  86  86  komut  697/ 802  yon   +992  (ROTADAN KOPUK)
  +11050 ms T        D/C/E/F  91  93  87  85  komut  738/ 761  yon   +992  (ROTADAN KOPUK)
  +11060 ms T        D/C/E/F  90  89  88  85  komut  745/ 754  yon   +992  (ROTADAN KOPUK)
  +11070 ms T        D/C/E/F  88  90  87  85  komut  769/ 730  yon   +992  (ROTADAN KOPUK)
  +11082 ms T        D/C/E/F  92  92  88  88  komut  785/ 714  yon   +992  (ROTADAN KOPUK)
  +11093 ms T        D/C/E/F  93  95  90  90  komut  794/ 705  yon   +992  (ROTADAN KOPUK)
  +11103 ms T        D/C/E/F  94  96  91  91  komut  798/ 701  yon   +993  (ROTADAN KOPUK)
  +11115 ms T        D/C/E/F  93  95  90  91  komut  782/ 717  yon   +993  (ROTADAN KOPUK)
  +11126 ms T        D/C/E/F  92  94  88  90  komut  776/ 723  yon   +993  (ROTADAN KOPUK)
  +11138 ms T        D/C/E/F  89  93  88  91  komut  760/ 739  yon   +993  (ROTADAN KOPUK)
  +11150 ms T        D/C/E/F  89  93  87  90  komut  741/ 758  yon   +993 rota   +994 hata   -1  rota  9243 mm
  +11162 ms T        D/C/E/F  89  94  89  91  komut  733/ 766  yon   +993 rota   +994 hata   -1  rota  9249 mm
  +11174 ms T        D/C/E/F  91  95  94  94  komut  716/ 783  yon   +993 rota   +994 hata   -2  rota  9259 mm
  +11185 ms T        D/C/E/F  93  96  95  97  komut  715/ 784  yon   +992 rota   +994 hata   -2  rota  9266 mm
  +11198 ms T        D/C/E/F  97  95  96  98  komut  719/ 780  yon   +992 rota   +994 hata   -2  rota  9273 mm
  +11208 ms T        D/C/E/F  98  93 100 100  komut  709/ 790  yon   +992 rota   +994 hata   -2  rota  9281 mm
  +11219 ms T        D/C/E/F  98  84 100  99  komut  705/ 794  yon   +992 rota   +994 hata   -3  rota  9290 mm
  +11230 ms T        D/C/E/F  97  75  97  96  komut  704/ 795  yon   +992 rota   +994 hata   -3  rota  9297 mm
  +11242 ms T        D/C/E/F  96  68  98  95  komut  709/ 790  yon   +992 rota   +994 hata   -3  rota  9304 mm
  +11252 ms T        D/C/E/F  97  64 100  98  komut  712/ 787  yon   +991 rota   +994 hata   -3  rota  9310 mm
  +11263 ms T        D/C/E/F 100  63 100  99  komut  719/ 780  yon   +991 rota   +994 hata   -3  rota  9319 mm
  +11292 ms T        D/C/E/F  99  60 100  99  komut  737/ 762  yon   +992 rota   +994 hata   -3  rota  9338 mm
  +11302 ms T        D/C/E/F 100  66 100 100  komut  757/ 742  yon   +992 rota   +994 hata   -2  rota  9344 mm
  +11315 ms T        D/C/E/F 100  71 100 100  komut  762/ 737  yon   +992 rota   +994 hata   -2  rota  9355 mm
  +11328 ms T        D/C/E/F  99  73  97  94  komut  763/ 736  yon   +993 rota   +994 hata   -2  rota  9363 mm
  +11340 ms T        D/C/E/F  97  77  99  95  komut  771/ 728  yon   +993 rota   +994 hata   -1  rota  9372 mm
  +11352 ms T        D/C/E/F 100  86 100  96  komut  772/ 727  yon   +993 rota   +994 hata   -1  rota  9378 mm
  +11364 ms T        D/C/E/F 100  91 100  96  komut  765/ 734  yon   +993 rota   +994 hata   -1  rota  9389 mm
  +11375 ms T        D/C/E/F  98  93  99  97  komut  762/ 737  yon   +994 rota   +994 hata   -1  rota  9396 mm
  +11387 ms T        D/C/E/F 100  99 100  98  komut  761/ 738  yon   +994 rota   +994 hata   -1  rota  9403 mm
  +11399 ms T        D/C/E/F 100 100 100 100  komut  752/ 747  yon   +994 rota   +994 hata   -1  rota  9413 mm
  +11409 ms T        D/C/E/F 100 100 100 100  komut  747/ 752  yon   +994 rota   +994 hata   -1  rota  9420 mm
  +11423 ms T        D/C/E/F 100 100 100  97  komut  737/ 762  yon   +994 rota   +995 hata   -1  rota  9428 mm
  +11434 ms T        D/C/E/F  99 100  98  96  komut  738/ 761  yon   +994 rota   +994 hata   -1  rota  9436 mm
  +11446 ms T        D/C/E/F 100 100  98  97  komut  729/ 770  yon   +994 rota   +995 hata   -1  rota  9446 mm
  +11458 ms T        D/C/E/F 100 100 100  98  komut  730/ 769  yon   +993 rota   +995 hata   -1  rota  9453 mm
  +11470 ms T        D/C/E/F 100 100 100  98  komut  738/ 761  yon   +993 rota   +995 hata   -1  rota  9464 mm
  +11480 ms T        D/C/E/F  96  97 100  98  komut  737/ 762  yon   +993 rota   +995 hata   -1  rota  9472 mm
  +11493 ms T        D/C/E/F  98 100 100 100  komut  741/ 758  yon   +993 rota   +995 hata   -1  rota  9479 mm
  +11503 ms T        D/C/E/F 100  99 100 100  komut  748/ 751  yon   +993 rota   +995 hata   -1  rota  9486 mm
  +11515 ms T        D/C/E/F 100  89 100  99  komut  742/ 757  yon   +993 rota   +995 hata   -1  rota  9497 mm
  +11526 ms T        D/C/E/F  95  79  99  94  komut  730/ 769  yon   +993 rota   +995 hata   -1  rota  9504 mm
  +11537 ms T        D/C/E/F  95  73 100  94  komut  723/ 776  yon   +993 rota   +995 hata   -1  rota  9511 mm
  +11549 ms T        D/C/E/F  98  72 100  99  komut  734/ 765  yon   +993 rota   +995 hata   -1  rota  9521 mm
  +11559 ms T        D/C/E/F  97  69 100 100  komut  727/ 772  yon   +993 rota   +995 hata   -1  rota  9529 mm
  +11571 ms T        D/C/E/F  97  64 100  97  komut  727/ 772  yon   +993 rota   +995 hata   -1  rota  9536 mm
  +11581 ms T        D/C/E/F 100  60 100 100  komut  719/ 780  yon   +993 rota   +995 hata   -1  rota  9543 mm
  +11591 ms T        D/C/E/F 100  57 100 100  komut  723/ 776  yon   +994 rota   +995 hata   -1  rota  9550 mm
  +11602 ms T        D/C/E/F 100  49 100 100  komut  713/ 786  yon   +994 rota   +995 hata   -1  rota  9558 mm
  +11613 ms T        D/C/E/F 100  39 100  98  komut  703/ 796  yon   +994 rota   +994 hata   -1  rota  9565 mm
  +11623 ms T        D/C/E/F  99  31 100  97  komut  692/ 807  yon   +994 rota   +994 hata   -1  rota  9572 mm
  +11634 ms T        D/C/E/F  98  19 100  98  komut  685/ 814  yon   +994 rota   +994 hata   -0  rota  9583 mm
  +11645 ms T        D/C/E/F 100   9 100 100  komut  677/ 822  yon   +994 rota   +994 hata   -0  rota  9590 mm
  +11656 ms T        D/C/E/F  92   1 100  96  komut  672/ 827  yon   +994 rota   +994 hata   +0  rota  9597 mm
  +11667 ms T        D/C/E/F  61   0 100  96  komut  686/ 813  yon   +995 rota   +994 hata   +0  rota  9605 mm
  +11680 ms T        D/C/E/F  57  16 100 100  komut  708/ 791  yon   +995 rota   +994 hata   +1  rota  9615 mm
  +11690 ms T        D/C/E/F  71  52 100 100  komut  759/ 740  yon   +995 rota   +994 hata   +1  rota  9623 mm
  +11700 ms T        D/C/E/F  90  86 100 100  komut  806/ 693  yon   +995 rota   +994 hata   +1  rota  9630 mm
  +11711 ms T        D/C/E/F  98 100 100  94  komut  822/ 677  yon   +996 rota   +994 hata   +1  rota  9637 mm
  +11721 ms T        D/C/E/F  72 100 100  95  komut  817/ 682  yon   +996 rota   +995 hata   +2  rota  9645 mm
  +11728 ms SOL_BAS  D/C/E/F  23 100 100  95  komut  264/ 800  yon   +996 rota   +995 hata   +2  rota  9650 mm
  +11738 ms SOL      D/C/E/F   0 100 100  98  komut  264/ 800  yon   +997 rota   +995 hata   +2  rota  9658 mm
  +11750 ms SOL      D/C/E/F   8 100 100  98  komut  264/ 800  yon   +997 rota   +995 hata   +3  rota  9666 mm
  +11760 ms SOL      D/C/E/F  61 100 100  99  komut  264/ 800  yon   +998 rota   +995 hata   +3  rota  9672 mm
  +11770 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +998 rota   +995 hata   +3  rota  9679 mm
  +11780 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +998 rota   +995 hata   +3  rota  9686 mm
  +11790 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +999 rota   +996 hata   +3  rota  9692 mm
  +11800 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon   +999 rota   +996 hata   +3  rota  9696 mm
  +11810 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1000 rota   +997 hata   +3  rota  9702 mm
  +11822 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon  +1000 rota   +998 hata   +2  rota  9707 mm
  +11832 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon  +1001 rota  +1000 hata   +1  rota  9713 mm
  +11842 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1002 rota  +1002 hata   +0  rota  9718 mm
  +11852 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1004 rota  +1005 hata   -1  rota  9724 mm
  +11862 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1005 rota  +1007 hata   -1  rota  9728 mm
  +11872 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1007 rota  +1007 hata   +1  rota  9728 mm
  +11882 ms SOL      D/C/E/F 100 100 100  99  komut  264/ 800  yon  +1010 rota  +1009 hata   +0  rota  9733 mm
  +11893 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1012 rota  +1013 hata   -1  rota  9740 mm
  +11904 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon  +1015 rota  +1017 hata   -1  rota  9747 mm
  +11914 ms SOL      D/C/E/F 100 100 100  94  komut  264/ 800  yon  +1018 rota  +1020 hata   -2  rota  9752 mm
  +11924 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon  +1021 rota  +1023 hata   -2  rota  9757 mm
  +11934 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon  +1024 rota  +1026 hata   -2  rota  9763 mm
  +11945 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon  +1027 rota  +1029 hata   -3  rota  9768 mm
  +11956 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon  +1030 rota  +1032 hata   -2  rota  9772 mm
  +11966 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon  +1033 rota  +1035 hata   -1  rota  9777 mm
  +11977 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1037 rota  +1038 hata   -1  rota  9782 mm
  +11988 ms SOL      D/C/E/F 100 100 100  96  komut  264/ 800  yon  +1040 rota  +1043 hata   -2  rota  9790 mm
  +12011 ms SOL      D/C/E/F 100 100 100 100  komut  264/ 800  yon  +1042 rota  +1046 hata   -4  rota  9799 mm
  +12021 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon  +1050 rota  +1052 hata   -2  rota  9804 mm
  +12031 ms SOL      D/C/E/F  97 100 100 100  komut  264/ 800  yon  +1052 rota  +1053 hata   -0  rota  9807 mm
  +12041 ms SOL      D/C/E/F  79 100 100 100  komut  264/ 800  yon  +1055 rota  +1054 hata   +1  rota  9812 mm
  +12052 ms SOL      D/C/E/F  41 100 100  96  komut  264/ 800  yon  +1058 rota  +1057 hata   +1  rota  9815 mm
  +12062 ms SOL      D/C/E/F   6 100 100  93  komut  264/ 800  yon  +1060 rota  +1060 hata   +0  rota  9821 mm
  +12072 ms SOL      D/C/E/F   0 100 100  93  komut  264/ 800  yon  +1063 rota  +1063 hata   +0  rota  9825 mm
  +12082 ms SOL      D/C/E/F  13 100 100  93  komut  264/ 800  yon  +1065 rota  +1065 hata   +0  rota  9829 mm
  +12092 ms SOL      D/C/E/F  57 100 100  92  komut  264/ 800  yon  +1068 rota  +1068 hata   +0  rota  9834 mm
  +12102 ms SOL      D/C/E/F  98 100 100  92  komut  264/ 800  yon  +1070 rota  +1070 hata   +0  rota  9837 mm
  +12112 ms SOL      D/C/E/F 100 100 100  95  komut  264/ 800  yon  +1073 rota  +1072 hata   +1  rota  9842 mm
  +12122 ms SOL      D/C/E/F 100 100 100  98  komut  264/ 800  yon  +1075 rota  +1074 hata   +1  rota  9846 mm
  +12132 ms SOL      D/C/E/F 100 100 100  97  komut  264/ 800  yon  +1078 rota  +1077 hata   +1  rota  9850 mm
  +12142 ms SOL      D/C/E/F 100  61 100  98  komut  264/ 800  yon  +1080 rota  +1079 hata   +2  rota  9855 mm
  +12151 ms SOL      D/C/E/F 100  61 100  97  komut  264/ 800  yon  +1082 rota  +1080 hata   +2  rota  9859 mm
  +12161 ms SOL_BIT  D/C/E/F 100   0 100  95  komut  740/-200  yon  +1085 rota  +1082 hata   +3  rota  9864 mm
  +12173 ms T        D/C/E/F 100  36 100  93  komut  740/-200  yon  +1088 rota  +1083 hata   +5  rota  9872 mm
  +12185 ms T        D/C/E/F 100  94  97  97  komut  740/-200  yon  +1091 rota  +1084 hata   +7  rota  9876 mm
  +12195 ms T        D/C/E/F 100 100  47  97  komut  740/-200  yon  +1093 rota  +1084 hata   +9  rota  9880 mm
  +12208 ms T        D/C/E/F  99 100   0  97  komut  845/ 445  yon  +1096 rota  +1085 hata  +11  rota  9880 mm
  +12219 ms T        D/C/E/F  94 100   0 100  komut  875/ 475  yon  +1098 rota  +1085 hata  +13  rota  9880 mm
  +12229 ms T        D/C/E/F  91  99  29  98  komut  890/ 519  yon  +1099 rota  +1085 hata  +14  rota  9880 mm
  +12239 ms T        D/C/E/F  91 100  56  98  komut  811/ 658  yon  +1099 rota  +1084 hata  +15  rota  9880 mm
  +12249 ms T        D/C/E/F  92  99  69  99  komut  730/ 769  yon  +1100 rota  +1085 hata  +15  rota  9880 mm
  +12261 ms T        D/C/E/F  92 100  70  99  komut  649/ 850  yon  +1099 rota  +1084 hata  +15  rota  9880 mm
  +12271 ms T        D/C/E/F  92  98  59  98  komut  613/ 886  yon  +1098 rota  +1084 hata  +14  rota  9880 mm
  +12281 ms T        D/C/E/F  91  96  39  94  komut  613/ 886  yon  +1097 rota  +1084 hata  +13  rota  9880 mm
  +12293 ms T        D/C/E/F  92  95  19  91  komut  615/ 884  yon  +1095 rota  +1084 hata  +11  rota  9880 mm
  +12303 ms T        D/C/E/F  94  99   2  92  komut  631/ 868  yon  +1094 rota  +1084 hata  +10  rota  9880 mm
  +12313 ms T        D/C/E/F  97 100   0  97  komut  639/ 860  yon  +1093 rota  +1084 hata   +9  rota  9880 mm
  +12323 ms T        D/C/E/F  98 100   0  92  komut  654/ 845  yon  +1092 rota  +1084 hata   +7  rota  9880 mm
  +12333 ms T        D/C/E/F  97  99  16  89  komut  659/ 840  yon  +1090 rota  +1084 hata   +6  rota  9880 mm
  +12343 ms T        D/C/E/F  94  96  30  86  komut  660/ 839  yon  +1089 rota  +1084 hata   +5  rota  9880 mm
  +12353 ms T        D/C/E/F  91  94  45  87  komut  678/ 821  yon  +1088 rota  +1084 hata   +4  rota  9880 mm
  +12366 ms T        D/C/E/F  91  96  57  91  komut  718/ 781  yon  +1088 rota  +1084 hata   +3  rota  9880 mm
  +12377 ms T        D/C/E/F  97 100  65  98  komut  725/ 774  yon  +1087 rota  +1084 hata   +3  rota  9880 mm
  +12390 ms T        D/C/E/F  93 100  67  94  komut  752/ 747  yon  +1087 rota  +1084 hata   +2  rota  9880 mm
  +12402 ms T        D/C/E/F  89  95  68  90  komut  762/ 737  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12414 ms T        D/C/E/F  89  96  74  90  komut  764/ 735  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12425 ms T        D/C/E/F  96 100  77  94  komut  776/ 723  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12437 ms T        D/C/E/F  95 100  75  95  komut  782/ 717  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12450 ms T        D/C/E/F  94 100  73  95  komut  780/ 719  yon  +1087 rota  +1084 hata   +2  rota  9880 mm
  +12461 ms T        D/C/E/F  95 100  70  94  komut  781/ 718  yon  +1087 rota  +1084 hata   +2  rota  9880 mm
  +12473 ms T        D/C/E/F  91  98  68  95  komut  772/ 727  yon  +1087 rota  +1084 hata   +2  rota  9880 mm
  +12484 ms T        D/C/E/F  91 100  68  95  komut  765/ 734  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12495 ms T        D/C/E/F  94 100  73  96  komut  753/ 746  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12507 ms T        D/C/E/F  96 100  75  95  komut  738/ 761  yon  +1086 rota  +1084 hata   +2  rota  9880 mm
  +12518 ms T        D/C/E/F  93  96  76  93  komut  729/ 770  yon  +1086 rota  +1084 hata   +1  rota  9880 mm
  +12528 ms T        D/C/E/F  97  98  86  92  komut  713/ 786  yon  +1086 rota  +1084 hata   +1  rota  9880 mm
  +12539 ms T        D/C/E/F 100 100  92  93  komut  702/ 797  yon  +1085 rota  +1084 hata   +1  rota  9880 mm
  +12550 ms T        D/C/E/F 100 100  95  93  komut  707/ 792  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12561 ms T        D/C/E/F  99 100  91  92  komut  715/ 784  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12572 ms T        D/C/E/F  98  99  93  92  komut  722/ 777  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12583 ms T        D/C/E/F  99 100  94  93  komut  729/ 770  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12593 ms T        D/C/E/F  99 100  96  94  komut  732/ 767  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12603 ms T        D/C/E/F 100  99  98  94  komut  739/ 760  yon  +1084 rota  +1084 hata   -1  rota  9880 mm
  +12614 ms T        D/C/E/F 100  95  98  93  komut  755/ 744  yon  +1084 rota  +1084 hata   -1  rota  9880 mm
  +12625 ms T        D/C/E/F  97  93  95  91  komut  761/ 738  yon  +1084 rota  +1084 hata   -1  rota  9880 mm
  +12636 ms T        D/C/E/F  98  95  96  91  komut  767/ 732  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12649 ms T        D/C/E/F 100  98  99  94  komut  775/ 724  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12661 ms T        D/C/E/F  99  99 100  95  komut  776/ 723  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12671 ms T        D/C/E/F  96  98  96  94  komut  772/ 727  yon  +1084 rota  +1084 hata   -0  rota  9880 mm
  +12681 ms T        D/C/E/F  95  99  95  94  komut  766/ 733  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12691 ms T        D/C/E/F  95 100  97  96  komut  766/ 733  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12702 ms T        D/C/E/F  97 100  97  97  komut  756/ 743  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12714 ms T        D/C/E/F  95 100  96  95  komut  749/ 750  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12724 ms T        D/C/E/F  94  98  94  93  komut  753/ 746  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12734 ms T        D/C/E/F  98 100  96  98  komut  737/ 762  yon  +1085 rota  +1084 hata   +0  rota  9880 mm
  +12759 ms T        D/C/E/F  98 100  96  98  komut  742/ 757  yon  +1085 rota  +1085 hata   +0  rota  9880 mm
  +12771 ms T        D/C/E/F  96 100  98  98  komut  731/ 768  yon  +1085 rota  +1085 hata   +0  rota  9880 mm
  +12781 ms T        D/C/E/F  97 100 100  99  komut  737/ 762  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12791 ms T        D/C/E/F  99 100 100 100  komut  736/ 763  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12803 ms T        D/C/E/F 100 100  99  98  komut  741/ 758  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12814 ms T        D/C/E/F  99  95  97  96  komut  740/ 759  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12827 ms T        D/C/E/F 100  96 100  96  komut  743/ 756  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12837 ms T        D/C/E/F 100  98 100 100  komut  748/ 751  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12849 ms T        D/C/E/F 100  95 100  98  komut  744/ 755  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12859 ms T        D/C/E/F  98  88  99  94  komut  742/ 757  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12870 ms T        D/C/E/F  96  90 100  97  komut  738/ 761  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12882 ms T        D/C/E/F 100  94 100 100  komut  746/ 753  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12894 ms T        D/C/E/F 100  94 100 100  komut  749/ 750  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12907 ms T        D/C/E/F  98  90  98  93  komut  742/ 757  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12918 ms T        D/C/E/F  99  89  97  94  komut  745/ 754  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12929 ms T        D/C/E/F 100  93 100  98  komut  745/ 754  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12940 ms T        D/C/E/F 100  90 100  98  komut  733/ 766  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12952 ms T        D/C/E/F  96  85  98  96  komut  730/ 769  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12963 ms T        D/C/E/F  99  84  99  97  komut  728/ 771  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12975 ms T        D/C/E/F 100  86 100 100  komut  732/ 767  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12985 ms T        D/C/E/F 100  80 100 100  komut  725/ 774  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +12996 ms T        D/C/E/F 100  75 100  98  komut  728/ 771  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +13007 ms T        D/C/E/F  97  72  99  95  komut  725/ 774  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +13019 ms T        D/C/E/F 100  74 100  96  komut  730/ 769  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +13029 ms T        D/C/E/F 100  79 100  99  komut  746/ 753  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +13040 ms T        D/C/E/F 100  80 100 100  komut  747/ 752  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +13051 ms T        D/C/E/F 100  80 100  98  komut  751/ 748  yon  +1084 rota  +1085 hata   -0  rota  9880 mm
  +13063 ms T        D/C/E/F 100  82 100  98  komut  751/ 748  yon  +1085 rota  +1085 hata   +0  rota  9880 mm
  +13075 ms T        D/C/E/F  99  88 100  99  komut  763/ 736  yon  +1085 rota  +1085 hata   +0  rota  9880 mm
  +13085 ms T        D/C/E/F  99  88 100  99  komut  760/ 739  yon  +1085 rota  +1085 hata   -0  rota  9886 mm
  +13097 ms T        D/C/E/F  98  88 100  96  komut  759/ 740  yon  +1085 rota  +1085 hata   -0  rota  9888 mm
  +13107 ms T        D/C/E/F  99  91 100  96  komut  758/ 741  yon  +1085 rota  +1085 hata   +0  rota  9895 mm
  +13117 ms T        D/C/E/F  99  96 100  98  komut  767/ 732  yon  +1085 rota  +1085 hata   +0  rota  9896 mm
  +13127 ms T        D/C/E/F 100 100 100 100  komut  763/ 736  yon  +1085 rota  +1085 hata   +0  rota  9896 mm
  +13138 ms T        D/C/E/F  99 100 100 100  komut  757/ 742  yon  +1085 rota  +1085 hata   +0  rota  9896 mm
  +13150 ms T        D/C/E/F  99 100 100 100  komut  751/ 748  yon  +1086 rota  +1085 hata   +0  rota  9896 mm
  +13160 ms T        D/C/E/F 100 100 100 100  komut  753/ 746  yon  +1086 rota  +1085 hata   +0  rota  9896 mm
  +13171 ms T        D/C/E/F 100 100 100 100  komut  750/ 749  yon  +1086 rota  +1085 hata   +0  rota  9896 mm
  +13182 ms T        D/C/E/F 100 100 100 100  komut  749/ 750  yon  +1085 rota  +1085 hata   +0  rota  9896 mm
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X, 6.9 sn: K algisi yok, donus [('SAG', -60)], yon degisimi +45 -> ZIKZAKLA gecti (1 donus)
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.44 | SOL |  +91 |  437 | 34 L90S (+8) | kose | 29/98/93/100
  2.75 | SAG |  -90 |  436 | 33 L45S (-52) | TERS | 100/100/100/0
  3.51 | SAG |  -85 |  411 | - | kopukken | 97/100/84/0
  4.75 | SOL | +109 |  510 | 25 L90C (-33) | kose | 9/100/100/100
  5.31 | SAG |  -31 |  191 | 24 L90C (-124) | TERS | 99/100/100/0
  6.12 | SOL |  +90 |  406 | 24 L90C (-47) | kose | 1/100/100/100
  6.82 | SOL |  +62 |  324 | 23 X (-139) | kavsakta | 32/100/71/100
  7.67 | SAG |  -60 |  313 | - | kopukken | 100/100/100/3
  8.37 | SAG |  -87 |  401 | 22 R90C (-53) | kose | 98/2/0/0
  9.13 | SOL |  +84 |  368 | 21 L90C (-47) | kose | 4/56/100/95
 10.34 | SOL | +138 |  549 | 20 L90C (-8) | kose | 24/43/100/100
 11.37 | SAG | -110 |  516 | 19 L90S (+40) | TERS | 98/100/100/35
 12.30 | SOL |  +96 |  405 | - | kopukken | 0/2/100/98
 13.04 | SAG | -123 |  560 | - | kopukken | 94/100/87/30
 13.92 | SOL |  +55 |  297 | 12 L90S (-46) | kose | 31/80/93/84
 14.73 | SOL | +112 |  517 | - | duzeltme | 30/100/100/99
 15.51 | SAG |   -0 |   34 | 11 L90C (+327) | ters_kipirti | 96/72/31/16
 16.11 | SOL |  +99 |  486 | - | duzeltme | 1/100/100/100
 16.93 | SOL |  +86 |  423 | 10 L90C (+358) | kose | 18/60/97/94
 17.67 | SOL |  +89 |  433 | 8 R90C (-81) | TERS | 21/100/100/97
 18.95 | SAG |  -98 |  454 | 10 L90C (+176) | TERS | 100/100/100/0
 19.64 | SOL | +100 |  504 | 10 L90C (-133) | kose | 10/93/92/86
 20.34 | SOL |  +81 |  424 | 11 L90C (-45) | kose | 37/91/85/82
 21.45 | SOL |  +85 |  378 | 10 L90C (-54) | kose | 14/37/94/95
 22.30 | SAG |  -85 |  384 | 9 R90C (-61) | kose | 97/62/12/0
 22.89 | SOL |   +0 |   18 | 8 R90C (-84) | ters_kipirti | 24/47/71/81
 23.43 | SOL |  +88 |  387 | 8 R90C (-84) | TERS | 0/25/99/98
 24.14 | SOL |  +87 |  398 | 8 R90C (+220) | TERS | 9/27/62/87
 24.87 | SOL |  +90 |  409 | 8 R90C (-108) | TERS | 0/16/6/99
 25.55 | SAG |   -0 |   32 | 9 R90C (-129) | kose | 94/100/70/10
 26.23 | SOL |  +86 |  368 | 10 L90C (+160) | kose | 14/1/100/97
 27.50 | SOL |  +88 |  433 | 10 L90C (-54) | kose | 23/100/100/95
 29.37 | SOL |  +15 |  285 | 9 R90C (-149) | ters_kipirti | 12/100/100/100

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 33 tetik, 11 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.44 | Sol | 29 | 98 | Yay | sol üst köşe (bitişten önce) |
| 2 | 2.75 | Sağ | 0 | 100 | Yay | zikzak çıkışı |
| 3 | 3.51 | Sağ | 0 | 84 | Yay | Konum belirsiz |
| 4 | 4.75 | Sol | 9 | 100 | Yay | yuvarlak kare 2. köşe |
| 5 | 5.31 | Sağ | 0 | 100 | Yay | yuvarlak kare 1. köşe |
| 6 | 6.12 | Sol | 1 | 100 | Yay | yuvarlak kare 1. köşe |
| 7 | 6.82 | Sol | 32 | 100 | Yay | yuvarlak kare kavşağı (1. geçiş) |
| 8 | 7.67 | Sağ | 3 | 100 | Yay | Konum belirsiz |
| 9 | 8.37 | Sağ | 0 | 0 | Keskin | yuvarlak kare girişi |
| 10 | 9.13 | Sol | 4 | 56 | Yay | sol alt yuvarlak köşe 2 |
| 11 | 10.34 | Sol | 24 | 43 | Keskin | sol alt yuvarlak köşe |
| 12 | 11.37 | Sağ | 35 | 100 | Yay | alt basamak |
| 13 | 12.30 | Sol | 0 | 2 | Keskin | Konum belirsiz |
| 14 | 13.04 | Sağ | 30 | 87 | Yay | Konum belirsiz |
| 15 | 13.92 | Sol | 31 | 80 | Yay | sağ kare girişi |
| 16 | 14.73 | Sol | 30 | 100 | Yay | sağ kare girişi ile sağ alt yuvarlak köşe arası |
| 17 | 15.51 | Sağ | 16 | 31 | Keskin | sağ alt yuvarlak köşe |
| 18 | 16.11 | Sol | 1 | 100 | Yay | sağ alt yuvarlak köşe ile S viraj sonu arası |
| 19 | 16.93 | Sol | 18 | 60 | Yay | S viraj sonu |
| 20 | 17.67 | Sol | 21 | 100 | Yay | S viraj 1 |
| 21 | 18.95 | Sağ | 0 | 100 | Yay | S viraj sonu |
| 22 | 19.64 | Sol | 10 | 93 | Yay | S viraj sonu |
| 23 | 20.34 | Sol | 37 | 91 | Yay | sağ alt yuvarlak köşe |
| 24 | 21.45 | Sol | 14 | 37 | Keskin | S viraj sonu |
| 25 | 22.30 | Sağ | 0 | 12 | Keskin | S viraj 2 |
| 26 | 22.89 | Sol | 24 | 47 | Keskin | S viraj 1 |
| 27 | 23.43 | Sol | 0 | 25 | Keskin | S viraj 1 |
| 28 | 24.14 | Sol | 9 | 27 | Keskin | S viraj 1 |
| 29 | 24.87 | Sol | 0 | 16 | Keskin | S viraj 1 |
| 30 | 25.55 | Sağ | 10 | 70 | Yay | S viraj 2 |
| 31 | 26.23 | Sol | 14 | 1 | Keskin | S viraj sonu |
| 32 | 27.50 | Sol | 23 | 100 | Yay | S viraj sonu |
| 33 | 29.37 | Sol | 12 | 100 | Yay | S viraj 2 |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.36 | 1.36 | Sol | 67 | üstü veya eşit | üst kenar sonu köşesi ile zikzak çıkışı arası | Yeni dönüş yok |
| 1.44 | 1.44 | Sol | 29 | altı | sol üst köşe (bitişten önce) | 1.44 sn dönüş başladı (okuma 29), 91° / 437 ms, keskin köşe |
| 1.77 | 1.78 | Sol | 19 | altı | zikzak çıkışı | Yeni dönüş yok |
| 1.80 | 1.80 | Sol | 44 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 2.74 | 2.74 | Sağ | 57 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 2.77 | 2.77 | Sağ | 69 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 2.81 | 2.83 | Sol | 67 | üstü veya eşit | zikzak çıkışı | Yeni dönüş yok |
| 3.12 | 3.12 | Sağ | 36 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.50 | 3.50 | Sağ | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.53 | 3.53 | Sağ | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 3.80 | 3.81 | Sağ | 22 | altı | Konum belirsiz | Yeni dönüş yok |
| 3.84 | 3.84 | Sağ | 28 | altı | Konum belirsiz | Yeni dönüş yok |
| 4.70 | 4.71 | Sol | 67 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 4.75 | 4.75 | Sol | 9 | altı | yuvarlak kare 2. köşe | 4.75 sn dönüş başladı (okuma 9), 109° / 510 ms |
| 4.78 | 4.78 | Sol | 49 | üstü veya eşit | yuvarlak kare 2. köşe | Yeni dönüş yok |
| 5.09 | 5.10 | Sol | 73 | üstü veya eşit | yuvarlak kare 3. köşe ile yuvarlak kare 1. köşe arası | Yeni dönüş yok |
| 5.31 | 5.31 | Sağ | 54 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 5.32 | 5.33 | Sağ | 11 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 5.39 | 5.40 | Sağ | 28 | altı | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 5.44 | 5.44 | Sağ | 38 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 5.51 | 5.52 | Sol | 53 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 6.12 | 6.12 | Sol | 58 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 6.14 | 6.14 | Sol | 62 | üstü veya eşit | yuvarlak kare 1. köşe | Yeni dönüş yok |
| 6.42 | 6.43 | Sol | 13 | altı | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 6.46 | 6.46 | Sol | 35 | üstü veya eşit | yuvarlak kare 2. köşe ile yuvarlak kare kavşağı (1. geçiş) arası | Yeni dönüş yok |
| 6.81 | 6.82 | Sol | 32 | altı | yuvarlak kare kavşağı (1. geçiş) | 6.82 sn dönüş başladı (okuma 32), 62° / 324 ms |
| 6.87 | 6.88 | Sol | 34 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 7.05 | 7.05 | Sol | 28 | altı | yuvarlak kare kavşağı (1. geçiş) | Yeni dönüş yok |
| 7.09 | 7.09 | Sol | 63 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 7.66 | 7.66 | Sağ | 50 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 7.69 | 7.70 | Sağ | 18 | altı | Konum belirsiz | Yeni dönüş yok |
| 7.89 | 7.89 | Sağ | 37 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 7.92 | 7.92 | Sağ | 60 | üstü veya eşit | yuvarlak kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 8.38 | 8.38 | Sağ | 11 | altı | yuvarlak kare girişi | Yeni dönüş yok |
| 8.66 | 8.67 | Sağ | 22 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 8.70 | 8.70 | Sağ | 8 | altı | yuvarlak kare kavşağı (1. geçiş) ile sol alt yuvarlak köşe 2 arası | Yeni dönüş yok |
| 9.15 | 9.15 | Sol | 45 | üstü veya eşit | sol alt yuvarlak köşe 2 | Yeni dönüş yok |
| 9.39 | 9.39 | Sol | 38 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 9.42 | 9.42 | Sol | 31 | altı | sol alt yuvarlak köşe | Yeni dönüş yok |
| 10.28 | 10.29 | Sol | 62 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 10.34 | 10.34 | Sol | 24 | altı | sol alt yuvarlak köşe | 10.34 sn dönüş başladı (okuma 24), 138° / 549 ms |
| 10.36 | 10.36 | Sol | 35 | üstü veya eşit | sol alt yuvarlak köşe | Yeni dönüş yok |
| 10.81 | 10.81 | Sol | 54 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 10.84 | 10.84 | Sol | 57 | üstü veya eşit | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 11.37 | 11.37 | Sağ | 35 | üstü veya eşit | alt basamak | 11.37 sn dönüş başladı (okuma 35), 110° / 516 ms, keskin köşe |
| 11.39 | 11.40 | Sağ | 14 | altı | sol alt yuvarlak köşe ile kare çıkışı arası | Yeni dönüş yok |
| 11.79 | 11.79 | Sağ | 43 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 11.81 | 11.81 | Sağ | 40 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.29 | 12.29 | Sol | 53 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.32 | 12.32 | Sol | 59 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.35 | 12.35 | Sağ | 71 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 12.60 | 12.63 | Sol | 8 | altı | Konum belirsiz | Yeni dönüş yok |
| 13.04 | 13.04 | Sağ | 30 | altı | Konum belirsiz | 13.04 sn dönüş başladı (okuma 30), 123° / 560 ms |
| 13.07 | 13.07 | Sağ | 64 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.47 | 13.47 | Sol | 73 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.51 | 13.51 | Sağ | 40 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 13.63 | 13.64 | Sol | 74 | üstü veya eşit | sağ kare kavşağı (1. geçiş) sonrası | Yeni dönüş yok |
| 13.90 | 13.93 | Sol | 14 | altı | sağ kare girişi | 13.92 sn dönüş başladı (okuma 31), 55° / 297 ms, keskin köşe |
| 13.99 | 14.02 | Sol | 11 | altı | sağ kare girişi | Yeni dönüş yok |
| 14.11 | 14.13 | Sol | 8 | altı | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 14.16 | 14.16 | Sol | 43 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 14.22 | 14.39 | Sağ | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 14.22 | 14.39 | Sol | 48 | üstü veya eşit | sağ kare kavşağı (1. geçiş) ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 14.43 | 14.44 | Sağ | 69 | üstü veya eşit | sağ kare girişi sonrası | Yeni dönüş yok |
| 14.71 | 14.74 | Sol | 8 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | 14.73 sn dönüş başladı (okuma 30), 112° / 517 ms |
| 15.14 | 15.14 | Sol | 40 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 15.17 | 15.17 | Sol | 35 | üstü veya eşit | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 15.50 | 15.51 | Sağ | 16 | altı | sağ alt yuvarlak köşe | 15.51 sn dönüş başladı (okuma 16), 0° / 34 ms |
| 15.53 | 15.53 | Sağ | 23 | altı | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 15.54 | 15.54 | Sol | 40 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 15.56 | 15.56 | Sol | 64 | üstü veya eşit | sağ alt yuvarlak köşe sonrası | Yeni dönüş yok |
| 16.10 | 16.10 | Sol | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj sonu arası | Yeni dönüş yok |
| 16.49 | 16.49 | Sol | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 16.52 | 16.52 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 16.93 | 16.93 | Sol | 18 | altı | S viraj sonu | 16.93 sn dönüş başladı (okuma 18), 86° / 423 ms |
| 16.95 | 16.95 | Sol | 31 | altı | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 16.96 | 16.98 | Sağ | 60 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 16.99 | 16.99 | Sol | 74 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 17.23 | 17.23 | Sol | 35 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 17.27 | 17.28 | Sol | 20 | altı | Konum belirsiz | Yeni dönüş yok |
| 17.67 | 17.67 | Sol | 21 | altı | S viraj 1 | 17.67 sn dönüş başladı (okuma 21), 89° / 433 ms |
| 17.69 | 17.69 | Sol | 14 | altı | S viraj 1 | Yeni dönüş yok |
| 17.74 | 17.77 | Sağ | 69 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 18.00 | 18.00 | Sol | 44 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 18.03 | 18.04 | Sol | 15 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 18.42 | 18.42 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 18.43 | 18.43 | Sol | 30 | altı | S viraj 2 | Kavşak |
| 18.44 | 18.45 | Sağ | 14 | altı | S viraj 2 | Kavşak |
| 18.45 | 18.45 | Sol | 30 | altı | S viraj 2 | Yeni dönüş yok |
| 18.94 | 18.94 | Sağ | 45 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 18.97 | 18.97 | Sağ | 58 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 19.29 | 19.29 | Sağ | 39 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 19.32 | 19.33 | Sağ | 9 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 19.63 | 19.64 | Sol | 10 | altı | S viraj sonu | 19.64 sn dönüş başladı (okuma 10), 100° / 504 ms |
| 19.66 | 19.68 | Sol | 10 | altı | S viraj sonu | Yeni dönüş yok |
| 20.05 | 20.05 | Sol | 39 | üstü veya eşit | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.07 | 20.07 | Sol | 9 | altı | sağ kare girişi ile sağ alt yuvarlak köşe arası | Yeni dönüş yok |
| 20.34 | 20.34 | Sol | 37 | üstü veya eşit | sağ alt yuvarlak köşe | 20.34 sn dönüş başladı (okuma 37), 81° / 424 ms |
| 20.37 | 20.37 | Sol | 22 | altı | sağ alt yuvarlak köşe | Yeni dönüş yok |
| 20.64 | 20.66 | Sol | 32 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 20.69 | 20.70 | Sol | 29 | altı | sağ kare girişi ile S viraj sonu arası | Yeni dönüş yok |
| 21.45 | 21.45 | Sol | 14 | altı | S viraj sonu | 21.45 sn dönüş başladı (okuma 14), 85° / 378 ms |
| 21.47 | 21.47 | Sol | 32 | altı | S viraj sonu | Yeni dönüş yok |
| 21.73 | 21.73 | Sol | 15 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 21.77 | 21.77 | Sol | 50 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 22.29 | 22.29 | Sağ | 38 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 22.30 | 22.30 | Sağ | 14 | altı | S viraj 2 | Yeni dönüş yok |
| 22.59 | 22.59 | Sağ | 28 | altı | S viraj 1 | Yeni dönüş yok |
| 22.63 | 22.63 | Sağ | 47 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.89 | 22.89 | Sol | 24 | altı | S viraj 1 | 22.89 sn dönüş başladı (okuma 24), 0° / 18 ms |
| 22.91 | 22.91 | Sağ | 36 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 22.93 | 22.93 | Sol | 29 | altı | S viraj 1 | Kavşak |
| 22.93 | 22.95 | Sağ | 24 | altı | S viraj 1 | Yeni dönüş yok |
| 23.43 | 23.43 | Sol | 59 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.45 | 23.45 | Sol | 66 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 23.72 | 23.72 | Sol | 45 | üstü veya eşit | S viraj 1 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 23.75 | 23.76 | Sol | 15 | altı | S viraj 1 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 24.13 | 24.14 | Sol | 9 | altı | S viraj 1 | 24.14 sn dönüş başladı (okuma 9), 87° / 398 ms |
| 24.16 | 24.16 | Sol | 44 | üstü veya eşit | S viraj 1 sonrası | Yeni dönüş yok |
| 24.43 | 24.43 | Sol | 39 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 24.46 | 24.47 | Sol | 25 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 24.87 | 24.87 | Sol | 64 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 24.88 | 24.88 | Sol | 60 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 25.18 | 25.18 | Sol | 47 | üstü veya eşit | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 25.21 | 25.22 | Sol | 11 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 25.54 | 25.55 | Sağ | 10 | altı | S viraj 2 | 25.55 sn dönüş başladı (okuma 10), 0° / 32 ms |
| 25.57 | 25.58 | Sağ | 22 | altı | S viraj 2 | Yeni dönüş yok |
| 25.58 | 25.58 | Sol | 25 | altı | S viraj 2 | Yeni dönüş yok |
| 25.61 | 25.61 | Sol | 23 | altı | S viraj 2 | Yeni dönüş yok |
| 26.18 | 26.19 | Sol | 69 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.23 | 26.23 | Sol | 14 | altı | S viraj sonu | 26.23 sn dönüş başladı (okuma 14), 86° / 368 ms |
| 26.25 | 26.25 | Sol | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 26.51 | 26.51 | Sol | 48 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 26.54 | 26.54 | Sol | 44 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 27.44 | 27.46 | Sol | 57 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 27.49 | 27.50 | Sol | 23 | altı | S viraj sonu | 27.50 sn dönüş başladı (okuma 23), 88° / 433 ms |
| 27.52 | 27.53 | Sol | 8 | altı | S viraj sonu | Yeni dönüş yok |
| 27.82 | 27.82 | Sol | 41 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 27.85 | 27.86 | Sol | 13 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 29.30 | 29.30 | Sol | 71 | üstü veya eşit | S viraj sonu ile S viraj 2 arası | Yeni dönüş yok |
| 29.37 | 29.37 | Sol | 12 | altı | S viraj 2 | 29.37 sn dönüş başladı (okuma 12), 15° / 285 ms |
| 29.39 | 29.39 | Sol | 55 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 29.43 | 29.43 | Sol | 74 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 29.46 | 29.59 | Sol | 13 | altı | S viraj 2 | Yeni dönüş yok |
| 29.50 | 29.56 | Sağ | 9 | altı | S viraj 2 | Yeni dönüş yok |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
34 L90S 0.0, 33 L45S 2.9, 32 R90S 4.4, 31 L90S 4.4, 30 R90S 4.4, 29 L45S 4.4, 28 L90S 4.4, 27 X 4.4, 26 L90C 4.4, 25 L90C 4.8, 24 L90C 6.2, 23 X 7.7, 22 R90C 8.5, 21 L90C 9.2, 20 L90C 10.4, 19 L90S 10.8, 18 R90S 13.6, 17 X 13.6, 16 L90S 13.6, 15 L90S 13.6, 14 L90S 13.6, 13 X 13.6, 12 L90S 14.0, 11 L90C 14.9, 10 L90C 16.2, 9 R90C 17.4, 8 R90C 17.4

Gorseller:
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_kart.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_donusler.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_genel.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_yon.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_olay1.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_olay2.png
- docs/analiz/pyb2_yay_64mm_v33_080_t1_ccw_kosu1/2026-11-28-pyb2-yay-64mm-v32-075-yagli-ccw-kosu1_olay3.png
