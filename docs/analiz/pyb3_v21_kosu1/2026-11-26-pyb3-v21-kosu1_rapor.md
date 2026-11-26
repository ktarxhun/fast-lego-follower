# Kosu analizi: 2026-11-26-pyb3-v21-kosu1

Kaynak: YOGUN bellek kaydi (935 ornek, eksik parca 0). Yon: saat yonu tersi (CCW). Sure 10.3 sn. Sensor geometrisi (VARSAYIM, cetvelle olculmeli): ileri 104 mm, ic +-12, dis +-36. Beyaz 98, siyah 21.
Hizalama: robot ve rota yonu arasinda ortalama 5.2 derece fark (koseler dahil), jiroskop kaymasi tur boyunca -1 derece (duzeltildi).
TUR SURESI: TAMAMLANMADI (sensor dizisi rotada 2592 / 14096 mm ilerledi).
Son durum: DUR. Donus 20 (kose 12, duzlukte duzeltme 0, kavsakta 0, ters taraf kipirtisi 6, TERS 0), donuslerde toplam 3.2 sn. Ani teker komut degisimi 83 (8.0/sn).

## Kritik olaylar

### 1. FAZLA_YOL  (2.39 - 3.38 sn)
Yer: rota 1088 mm: onceki eleman 11 L90C (1200 mm geride), sonraki 9 R90C (472 mm ileride)
- 300 mm robot yolunda rota 24 mm ilerledi (robot rotada olmayan yol gitti: cizgiden cikti ya da bir bolumu ters/tekrar gezdi)
- olaydan once cizgi: -71 ms robotun SOLUNDA 34 mm, -53 ms robotun SOLUNDA 12 mm, -43 ms robotun SOLUNDA 12 mm, -22 ms robotun SAGINDA 12 mm, -12 ms robotun SAGINDA 12 mm
- olaydan onceki 7 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -102 ms SOL      D/C/E/F  98  96  96  97  komut    0/ 640  yon    +50 rota    +58 hata   -7  rota  1061 mm
     -92 ms SOL      D/C/E/F  87  96  96  97  komut    0/ 640  yon    +53 rota    +59 hata   -6  rota  1064 mm
     -82 ms SOL      D/C/E/F   3  97  97  98  komut    0/ 640  yon    +57 rota    +61 hata   -4  rota  1067 mm
     -71 ms SOL      D/C/E/F   0  97  96  97  komut    0/ 640  yon    +60 rota    +62 hata   -2  rota  1070 mm
     -61 ms SOL      D/C/E/F 100  97  96  97  komut    0/ 640  yon    +65 rota    +64 hata   +1  rota  1073 mm
     -53 ms SOL      D/C/E/F 100   3  97  98  komut    0/ 640  yon    +67 rota    +64 hata   +3  rota  1075 mm
     -43 ms SOL_BIT  D/C/E/F 100   1  98  98  komut  800/-200  yon    +71 rota    +65 hata   +6  rota  1078 mm
     -32 ms T        D/C/E/F  99  94  99  98  komut  800/-200  yon    +76 rota    +68 hata   +7  rota  1079 mm
     -22 ms T        D/C/E/F  99 100  74  98  komut  800/-200  yon    +79 rota    +70 hata  +10  rota  1082 mm
     -12 ms T        D/C/E/F 100 100   0  99  komut  800/-200  yon    +83 rota    +71 hata  +11  rota  1085 mm
      +0 ms T        D/C/E/F 100 100   2  99  komut  919/ 230  yon    +87 rota    +73 hata  +13  rota  1088 mm
     +12 ms T        D/C/E/F 100  99  77  99  komut  937/ 282  yon    +89 rota    +73 hata  +16  rota  1088 mm
     +22 ms T        D/C/E/F 100  99 100  96  komut  962/ 317  yon    +92 rota    +73 hata  +19  rota  1088 mm
     +35 ms T        D/C/E/F 100  99  99  42  komut 1000/ 224  yon    +95 rota    +73 hata  +21  rota  1088 mm
     +39 ms SAG_BAS  D/C/E/F 100 100 100   3  komut  640/-1000  yon    +95 rota    +74 hata  +22  rota  1088 mm
     +50 ms SAG      D/C/E/F 100 100 100   0  komut  640/-1000  yon    +97 rota    +73 hata  +24  rota  1088 mm
     +61 ms SAG      D/C/E/F 100  99 100   0  komut  640/-1000  yon    +98 rota    +73 hata  +25  rota  1088 mm
     +73 ms SAG      D/C/E/F 100  99  99   0  komut  640/   0  yon    +98 rota    +73 hata  +25  rota  1088 mm
     +83 ms SAG      D/C/E/F 100  98  99   1  komut  640/   0  yon    +98 rota    +74 hata  +25  rota  1088 mm
     +94 ms SAG      D/C/E/F 100  98  99   0  komut  640/   0  yon    +97 rota    +74 hata  +24  rota  1088 mm
    +105 ms SAG      D/C/E/F 100  94  99   0  komut  640/   0  yon    +96 rota    +73 hata  +23  rota  1088 mm
    +115 ms SAG      D/C/E/F  99  81  98   1  komut  640/   0  yon    +95 rota    +74 hata  +21  rota  1088 mm
    +125 ms SAG      D/C/E/F  99  97  97  48  komut  640/   0  yon    +93 rota    +73 hata  +20  rota  1088 mm
    +136 ms SAG      D/C/E/F  99  96  97 100  komut  640/   0  yon    +90 rota    +74 hata  +17  rota  1088 mm
    +146 ms SAG      D/C/E/F  99  95  98 100  komut  640/   0  yon    +88 rota    +74 hata  +14  rota  1088 mm
    +151 ms SAG      D/C/E/F  99  95  31  99  komut  640/   0  yon    +87 rota    +75 hata  +12  rota  1088 mm
    +162 ms SAG_BIT  D/C/E/F  95  95   0  99  komut -200/ 800  yon    +84 rota    +73 hata  +11  rota  1088 mm
    +174 ms T        D/C/E/F  83  96   0  99  komut -200/ 800  yon    +81 rota    +73 hata   +7  rota  1088 mm
    +185 ms T        D/C/E/F  98  96  59  99  komut -200/ 800  yon    +78 rota    +70 hata   +7  rota  1088 mm
    +198 ms T        D/C/E/F  97  80  99  99  komut  145/ 934  yon    +75 rota    +73 hata   +3  rota  1088 mm
    +208 ms T        D/C/E/F  97   4  99 100  komut  175/ 974  yon    +73 rota    +72 hata   +0  rota  1088 mm
    +220 ms T        D/C/E/F  98   0  99  99  komut  259/ 961  yon    +71 rota    +72 hata   -1  rota  1088 mm
    +239 ms T        D/C/E/F  98   4  99  99  komut  267/ 952  yon    +70 rota    +73 hata   -3  rota  1088 mm
    +252 ms T        D/C/E/F  99  95  99  99  komut  635/ 644  yon    +67 rota    +73 hata   -5  rota  1088 mm
    +262 ms T        D/C/E/F  99  99 100 100  komut  596/ 683  yon    +67 rota    +73 hata   -6  rota  1088 mm
    +275 ms T        D/C/E/F  99  98  99  99  komut  682/ 597  yon    +67 rota    +73 hata   -6  rota  1088 mm
    +286 ms T        D/C/E/F  80  97  99  99  komut  696/ 583  yon    +67 rota    +73 hata   -6  rota  1088 mm
    +296 ms T        D/C/E/F  79  97  99  99  komut  690/ 589  yon    +68 rota    +73 hata   -5  rota  1088 mm
    +308 ms T        D/C/E/F  83  97  98  99  komut  805/ 474  yon    +68 rota    +73 hata   -5  rota  1088 mm
    +320 ms T        D/C/E/F  85  97  97  99  komut  811/ 468  yon    +69 rota    +73 hata   -4  rota  1088 mm
    +332 ms T        D/C/E/F  91  97  97  99  komut  782/ 497  yon    +70 rota    +73 hata   -3  rota  1088 mm
    +343 ms T        D/C/E/F  99  97  97  99  komut  746/ 533  yon    +71 rota    +73 hata   -2  rota  1088 mm
    +353 ms T        D/C/E/F  99  97  97  99  komut  746/ 533  yon    +71 rota    +73 hata   -2  rota  1088 mm
    +364 ms T        D/C/E/F  85  97  97  99  komut  658/ 621  yon    +71 rota    +73 hata   -2  rota  1088 mm
    +375 ms T        D/C/E/F  71  97  97  99  komut  550/ 729  yon    +71 rota    +73 hata   -2  rota  1088 mm
    +386 ms T        D/C/E/F  53  98  98  99  komut  502/ 777  yon    +71 rota    +73 hata   -2  rota  1088 mm
    +395 ms SOL_BAS  D/C/E/F  17  99  98 100  komut -1000/ 640  yon    +71 rota    +73 hata   -2  rota  1088 mm
    +406 ms SOL      D/C/E/F   0  99  98  99  komut -1000/ 640  yon    +70 rota    +73 hata   -2  rota  1088 mm
    +416 ms SOL      D/C/E/F   0  99  98  99  komut -1000/ 640  yon    +70 rota    +73 hata   -3  rota  1088 mm
    +426 ms SOL      D/C/E/F   0  99  99  99  komut -1000/ 640  yon    +70 rota    +73 hata   -3  rota  1088 mm
    +436 ms SOL      D/C/E/F   3  99  99  99  komut -1000/ 640  yon    +70 rota    +73 hata   -3  rota  1089 mm
    +446 ms SOL      D/C/E/F  35  99  99  99  komut    0/ 640  yon    +70 rota    +73 hata   -3  rota  1089 mm
    +457 ms SOL      D/C/E/F  80  99  99  99  komut    0/ 640  yon    +70 rota    +73 hata   -3  rota  1089 mm
    +468 ms SOL      D/C/E/F 100  99  99  99  komut    0/ 640  yon    +71 rota    +74 hata   -3  rota  1091 mm
    +478 ms SOL      D/C/E/F  87  99  99  99  komut    0/ 640  yon    +73 rota    +76 hata   -3  rota  1094 mm
    +488 ms SOL      D/C/E/F   1  99  99  99  komut    0/ 640  yon    +75 rota    +78 hata   -3  rota  1097 mm
    +498 ms SOL      D/C/E/F   0  98  99 100  komut    0/ 640  yon    +78 rota    +80 hata   -2  rota  1100 mm
    +508 ms SOL      D/C/E/F  56  98  98  99  komut    0/ 640  yon    +81 rota    +82 hata   -1  rota  1104 mm
    +518 ms SOL      D/C/E/F 100  97  97  99  komut    0/ 640  yon    +84 rota    +83 hata   +1  rota  1107 mm
    +529 ms SOL      D/C/E/F 100  97  97  99  komut    0/ 640  yon    +87 rota    +84 hata   +3  rota  1110 mm
    +534 ms SOL      D/C/E/F 100   5  97  99  komut    0/ 640  yon    +89 rota    +85 hata   +4  rota  1111 mm
    +544 ms SOL_BIT  D/C/E/F  99   0  97  99  komut  800/-200  yon    +92 rota    +85 hata   +7  rota  1112 mm
    +555 ms T        D/C/E/F  99  52  97  99  komut  800/-200  yon    +96 rota    +85 hata  +11  rota  1112 mm
    +567 ms T        D/C/E/F  97  97  86  99  komut  800/-200  yon   +100 rota    +85 hata  +15  rota  1112 mm
    +580 ms T        D/C/E/F  92  96   1  99  komut  879/ 200  yon   +103 rota    +85 hata  +18  rota  1112 mm
    +592 ms T        D/C/E/F  97  96   0  99  komut  917/ 233  yon   +107 rota    +85 hata  +21  rota  1112 mm
    +603 ms T        D/C/E/F  96  95  97  99  komut  895/ 324  yon   +109 rota    +85 hata  +24  rota  1112 mm
    +614 ms T        D/C/E/F  95  93  97  40  komut 1000/ 242  yon   +112 rota    +85 hata  +27  rota  1112 mm
    +619 ms SAG_BAS  D/C/E/F  95  93  97   0  komut  640/-1000  yon   +112 rota    +85 hata  +27  rota  1112 mm
    +630 ms SAG      D/C/E/F  95  87  97   0  komut  640/-1000  yon   +114 rota    +85 hata  +28  rota  1112 mm
    +642 ms SAG      D/C/E/F  96  92  99   0  komut  640/-1000  yon   +114 rota    +85 hata  +29  rota  1112 mm
    +652 ms SAG      D/C/E/F  96  87  99   0  komut  640/   0  yon   +114 rota    +86 hata  +28  rota  1112 mm
    +662 ms SAG      D/C/E/F  95  85  98   0  komut  640/   0  yon   +113 rota    +86 hata  +28  rota  1112 mm
    +672 ms SAG      D/C/E/F  96  83  98   0  komut  640/   0  yon   +112 rota    +86 hata  +27  rota  1112 mm
    +682 ms SAG      D/C/E/F  96  93  98   1  komut  640/   0  yon   +111 rota    +85 hata  +26  rota  1112 mm
    +692 ms SAG      D/C/E/F  97  98  98  44  komut  640/   0  yon   +109 rota    +86 hata  +23  rota  1112 mm
    +702 ms SAG      D/C/E/F  98  98  99 100  komut  640/   0  yon   +107 rota    +86 hata  +21  rota  1112 mm
    +712 ms SAG      D/C/E/F  98  98  49  99  komut  640/   0  yon   +105 rota    +86 hata  +19  rota  1112 mm
    +717 ms SAG      D/C/E/F  98  98   0  99  komut  640/   0  yon   +103 rota    +85 hata  +18  rota  1112 mm
    +727 ms SAG_BIT  D/C/E/F  98  98   0  98  komut -200/ 800  yon   +101 rota    +85 hata  +15  rota  1112 mm
    +738 ms T        D/C/E/F  78  98  25  98  komut -200/ 800  yon    +97 rota    +85 hata  +12  rota  1112 mm
    +749 ms T        D/C/E/F  99  98  92  97  komut -200/ 800  yon    +95 rota    +84 hata  +11  rota  1112 mm
    +759 ms T        D/C/E/F  99  49  95  97  komut -200/ 800  yon    +92 rota    +83 hata   +9  rota  1112 mm
    +770 ms T        D/C/E/F  99   0  95  97  komut  235/ 914  yon    +89 rota    +85 hata   +4  rota  1112 mm
    +781 ms T        D/C/E/F  99   0  94  97  komut  234/ 986  yon    +87 rota    +85 hata   +2  rota  1112 mm
    +793 ms T        D/C/E/F  99  26  93  96  komut  363/ 916  yon    +85 rota    +84 hata   +0  rota  1112 mm
    +805 ms T        D/C/E/F 100  87  93  96  komut  499/ 780  yon    +83 rota    +85 hata   -2  rota  1112 mm
    +816 ms T        D/C/E/F 100  99  95  97  komut  516/ 763  yon    +82 rota    +85 hata   -3  rota  1112 mm
    +828 ms T        D/C/E/F  84  99  95  97  komut  566/ 713  yon    +82 rota    +85 hata   -3  rota  1112 mm
    +840 ms T        D/C/E/F  62  99  95  96  komut  570/ 709  yon    +81 rota    +85 hata   -4  rota  1112 mm
    +852 ms T        D/C/E/F  57  99  95  96  komut  624/ 655  yon    +81 rota    +85 hata   -4  rota  1112 mm
    +864 ms T        D/C/E/F  61  99  96  96  komut  707/ 572  yon    +82 rota    +85 hata   -3  rota  1112 mm
    +876 ms T        D/C/E/F  78  98  96  96  komut  771/ 508  yon    +83 rota    +85 hata   -3  rota  1112 mm
    +888 ms T        D/C/E/F  89  98  96  96  komut  763/ 516  yon    +83 rota    +85 hata   -2  rota  1112 mm
    +899 ms T        D/C/E/F  99  98  96  96  komut  783/ 496  yon    +84 rota    +85 hata   -1  rota  1112 mm
    +912 ms T        D/C/E/F  99  95  96  96  komut  762/ 518  yon    +85 rota    +85 hata   -0  rota  1112 mm
    +923 ms T        D/C/E/F  98  83  96  96  komut  681/ 598  yon    +85 rota    +85 hata   +0  rota  1112 mm
    +936 ms T        D/C/E/F  98  81  95  96  komut  616/ 663  yon    +86 rota    +85 hata   +0  rota  1112 mm
    +948 ms T        D/C/E/F  98  96  95  97  komut  606/ 673  yon    +86 rota    +85 hata   +0  rota  1112 mm
    +960 ms T        D/C/E/F  98  96  95  97  komut  641/ 638  yon    +85 rota    +85 hata   +0  rota  1112 mm
    +973 ms T        D/C/E/F  99  96  94  96  komut  601/ 678  yon    +85 rota    +85 hata   -0  rota  1112 mm
    +984 ms T        D/C/E/F  86  96  94  96  komut  603/ 676  yon    +85 rota    +85 hata   -0  rota  1112 mm
    +996 ms T        D/C/E/F  65  95  94  96  komut  569/ 710  yon    +85 rota    +85 hata   -0  rota  1112 mm
   +1008 ms T        D/C/E/F  51  95  93  96  komut  527/ 752  yon    +84 rota    +85 hata   -1  rota  1112 mm
   +1019 ms SOL_BAS  D/C/E/F  30  96  94  96  komut -1000/ 640  yon    +84 rota    +85 hata   -1  rota  1112 mm
   +1030 ms SOL      D/C/E/F  17  97  94  96  komut -1000/ 640  yon    +84 rota    +85 hata   -1  rota  1112 mm
```

### 2. ROTADAN_KOPMA  (8.73 - 10.35 sn)
Yer: rota 2616 mm: onceki eleman 7 L90C (4 mm geride), sonraki 6 GAP (132 mm ileride)
- ROBOT ROTADAN KOPTU: robot rotaya bir daha GERI DONMEDI (log sonuna kadar)
- kopus aninda robotun yonu rotadan +87 derece farkli
- olaydan onceki 12 ornekte 4 sensor de beyaz (robot cizgiyi gormeden gidiyor)
```
    -105 ms SOL      D/C/E/F  97  95  98  99  komut    0/ 640  yon    +12 rota     -5 hata  +18  rota  2598 mm
     -95 ms SOL      D/C/E/F  97  94  98  99  komut    0/ 640  yon    +16 rota     -4 hata  +21  rota  2600 mm
     -85 ms SOL      D/C/E/F  97  94  98  99  komut    0/ 640  yon    +20 rota     -4 hata  +23  rota  2603 mm
     -75 ms SOL      D/C/E/F  96  93  97  99  komut    0/ 640  yon    +23 rota     -3 hata  +26  rota  2606 mm
     -65 ms SOL      D/C/E/F  96  93  97  99  komut    0/ 640  yon    +26 rota     -3 hata  +29  rota  2609 mm
     -54 ms SOL      D/C/E/F  96  93  97  99  komut    0/ 640  yon    +30 rota     -2 hata  +31  rota  2612 mm
     -43 ms SOL      D/C/E/F  96  94  97  99  komut    0/ 640  yon    +33 rota     -2 hata  +34  rota  2615 mm
     -33 ms SOL      D/C/E/F  96  95  97  99  komut    0/ 640  yon    +35 rota     +0 hata  +35  rota  2616 mm
     -21 ms SOL      D/C/E/F  96  96  97  99  komut    0/ 640  yon    +38 rota     +3 hata  +35  rota  2616 mm
     -11 ms SOL      D/C/E/F  96  97  98  99  komut    0/ 640  yon    +40 rota     +6 hata  +35  rota  2616 mm
      +0 ms SOL      D/C/E/F  97  98  98  99  komut    0/ 640  yon    +43  (ROTADAN KOPUK)
     +10 ms SOL      D/C/E/F  97  99  99  99  komut    0/ 640  yon    +45  (ROTADAN KOPUK)
     +20 ms SOL      D/C/E/F  97  99  99  99  komut    0/ 640  yon    +48  (ROTADAN KOPUK)
     +30 ms SOL      D/C/E/F  98  99  99  99  komut    0/ 640  yon    +50  (ROTADAN KOPUK)
     +40 ms SOL      D/C/E/F  98  99  99  99  komut    0/ 640  yon    +52  (ROTADAN KOPUK)
     +50 ms SOL      D/C/E/F  99  99  99  99  komut    0/ 640  yon    +55  (ROTADAN KOPUK)
     +60 ms SOL      D/C/E/F  99  99  99  99  komut    0/ 640  yon    +57  (ROTADAN KOPUK)
     +70 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 640  yon    +59  (ROTADAN KOPUK)
     +80 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 640  yon    +61  (ROTADAN KOPUK)
     +90 ms SOL      D/C/E/F  99  98  99  99  komut    0/ 640  yon    +64  (ROTADAN KOPUK)
    +100 ms SOL_BIT  D/C/E/F  99  97  98  99  komut  520/ 520  yon    +66  (ROTADAN KOPUK)
    +110 ms T        D/C/E/F  99  96  98  99  komut  520/ 520  yon    +68  (ROTADAN KOPUK)
    +123 ms T        D/C/E/F  99  97  97  99  komut  520/ 520  yon    +71  (ROTADAN KOPUK)
    +135 ms T        D/C/E/F  99  97  97  99  komut  520/ 520  yon    +74  (ROTADAN KOPUK)
    +146 ms T        D/C/E/F  99  96  97  99  komut  520/ 520  yon    +76  (ROTADAN KOPUK)
    +159 ms T        D/C/E/F  99  96  97  99  komut  520/ 520  yon    +79  (ROTADAN KOPUK)
    +171 ms T        D/C/E/F  99  96  96  99  komut  520/ 520  yon    +81  (ROTADAN KOPUK)
    +184 ms T        D/C/E/F  99  96  97  99  komut  520/ 520  yon    +83  (ROTADAN KOPUK)
    +194 ms T        D/C/E/F  98  96  97  99  komut  520/ 520  yon    +84  (ROTADAN KOPUK)
    +204 ms T        D/C/E/F  98  96  98  99  komut  520/ 520  yon    +85  (ROTADAN KOPUK)
    +230 ms T        D/C/E/F  97  96  99  99  komut  520/ 520  yon    +86  (ROTADAN KOPUK)
    +242 ms T        D/C/E/F  97  96  99  99  komut  520/ 520  yon    +88  (ROTADAN KOPUK)
    +252 ms T        D/C/E/F  97  96  99  99  komut  520/ 520  yon    +88  (ROTADAN KOPUK)
    +262 ms T        D/C/E/F  96  96  99  99  komut  520/ 520  yon    +89  (ROTADAN KOPUK)
    +273 ms T        D/C/E/F  96  96  99  99  komut  520/ 520  yon    +89  (ROTADAN KOPUK)
    +283 ms T        D/C/E/F  96  95  99  99  komut  520/ 520  yon    +89  (ROTADAN KOPUK)
    +293 ms T        D/C/E/F  96  95  98  99  komut  520/ 520  yon    +90  (ROTADAN KOPUK)
    +304 ms T        D/C/E/F  96  94  98  99  komut  520/ 520  yon    +90  (ROTADAN KOPUK)
    +314 ms T        D/C/E/F  96  94  97  99  komut  520/ 520  yon    +90  (ROTADAN KOPUK)
    +326 ms T        D/C/E/F  96  94  97  99  komut  520/ 520  yon    +90  (ROTADAN KOPUK)
    +336 ms T        D/C/E/F  96  94  96  99  komut  520/ 520  yon    +90  (ROTADAN KOPUK)
    +346 ms T        D/C/E/F  96  95  96  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +357 ms T        D/C/E/F  96  95  96  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +367 ms T        D/C/E/F  97  96  96  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +377 ms T        D/C/E/F  97  96  96  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +387 ms T        D/C/E/F  98  97  96  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +398 ms T        D/C/E/F  98  98  96  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +410 ms T        D/C/E/F  98  99  97  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +422 ms T        D/C/E/F  99  99  97  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +432 ms T        D/C/E/F  99  99  97  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +442 ms T        D/C/E/F  99  99  98  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +452 ms T        D/C/E/F  99  99  98  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +464 ms T        D/C/E/F 100  99  97  99  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +476 ms T        D/C/E/F 100  99  97  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +486 ms T        D/C/E/F 100  99  97  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +498 ms T        D/C/E/F  99  98  97  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +510 ms T        D/C/E/F  99  98  97  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +520 ms T        D/C/E/F  99  97  96  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +530 ms T        D/C/E/F  99  96  95  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +540 ms T        D/C/E/F  99  96  95  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +553 ms T        D/C/E/F  99  95  94  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +565 ms T        D/C/E/F  99  95  94  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +575 ms T        D/C/E/F  98  94  94  98  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +586 ms T        D/C/E/F  98  94  94  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +599 ms T        D/C/E/F  98  95  94  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +609 ms T        D/C/E/F  97  95  94  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +619 ms T        D/C/E/F  97  95  95  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +632 ms T        D/C/E/F  97  96  95  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +642 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +652 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +662 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +674 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +684 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +92  (ROTADAN KOPUK)
    +695 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +705 ms T        D/C/E/F  96  96  97  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +715 ms T        D/C/E/F  96  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +725 ms T        D/C/E/F  97  96  96  97  komut  520/ 520  yon    +91  (ROTADAN KOPUK)
    +738 ms SOL_BAS  D/C/E/F  97  96  95  97  komut  380/-380  yon    +92  (ROTADAN KOPUK)
    +751 ms SOL      D/C/E/F  98  96  95  97  komut  380/-380  yon    +93  (ROTADAN KOPUK)
    +761 ms SOL      D/C/E/F  98  97  95  97  komut  380/-380  yon    +95  (ROTADAN KOPUK)
    +771 ms SOL      D/C/E/F  98  97  95  97  komut  380/-380  yon    +97  (ROTADAN KOPUK)
    +783 ms SOL      D/C/E/F  99  98  95  98  komut  380/-380  yon    +98  (ROTADAN KOPUK)
    +794 ms SOL      D/C/E/F  99  98  96  98  komut  380/-380  yon    +99  (ROTADAN KOPUK)
    +804 ms SOL      D/C/E/F  99  98  96  98  komut  380/-380  yon   +100  (ROTADAN KOPUK)
    +814 ms SOL      D/C/E/F 100  99  97  98  komut  380/-380  yon   +100  (ROTADAN KOPUK)
    +827 ms SOL      D/C/E/F 100  99  98  99  komut  380/-380  yon   +100  (ROTADAN KOPUK)
    +837 ms SOL      D/C/E/F 100  99  98  99  komut  380/-380  yon   +100  (ROTADAN KOPUK)
    +850 ms SOL      D/C/E/F 100 100  99  99  komut  380/-380  yon   +100  (ROTADAN KOPUK)
    +860 ms SOL      D/C/E/F 100 100  99 100  komut  380/-380  yon   +100  (ROTADAN KOPUK)
    +870 ms SOL      D/C/E/F 100 100 100 100  komut  380/-380  yon    +99  (ROTADAN KOPUK)
    +880 ms SOL      D/C/E/F 100 100 100  97  komut  380/-380  yon    +99  (ROTADAN KOPUK)
    +890 ms SOL      D/C/E/F 100 100  90  49  komut  380/-380  yon    +98  (ROTADAN KOPUK)
    +900 ms SOL      D/C/E/F 100 100  95  46  komut  380/-380  yon    +97  (ROTADAN KOPUK)
    +911 ms SOL      D/C/E/F 100 100  89  47  komut  380/-380  yon    +96  (ROTADAN KOPUK)
    +921 ms SOL      D/C/E/F 100 100  96  52  komut  380/-380  yon    +95  (ROTADAN KOPUK)
    +933 ms SOL      D/C/E/F 100 100 100  71  komut  380/-380  yon    +93  (ROTADAN KOPUK)
    +943 ms SOL      D/C/E/F 100 100 100 100  komut  380/-380  yon    +91  (ROTADAN KOPUK)
    +953 ms SOL      D/C/E/F 100  99 100 100  komut  380/-380  yon    +90  (ROTADAN KOPUK)
    +964 ms SOL      D/C/E/F 100  98  99  99  komut  380/-380  yon    +90  (ROTADAN KOPUK)
    +977 ms SOL      D/C/E/F  98  96  97  98  komut  380/-380  yon    +89  (ROTADAN KOPUK)
    +987 ms SOL      D/C/E/F  98  94  96  98  komut  380/-380  yon    +89  (ROTADAN KOPUK)
    +998 ms SOL      D/C/E/F  97  95  97  98  komut  380/-380  yon    +89  (ROTADAN KOPUK)
   +1008 ms SOL      D/C/E/F  97  95  97  98  komut  380/-380  yon    +89  (ROTADAN KOPUK)
   +1018 ms SOL      D/C/E/F  96  94  96  98  komut  380/-380  yon    +89  (ROTADAN KOPUK)
   +1028 ms SOL      D/C/E/F  96  95  96  98  komut  380/-380  yon    +88  (ROTADAN KOPUK)
   +1038 ms SOL      D/C/E/F  96  95  97  98  komut  380/-380  yon    +88  (ROTADAN KOPUK)
   +1049 ms SOL      D/C/E/F  96  96  97  98  komut  380/-380  yon    +88  (ROTADAN KOPUK)
   +1059 ms SOL      D/C/E/F  96  96  98  98  komut  380/-380  yon    +87  (ROTADAN KOPUK)
   +1070 ms SOL      D/C/E/F  96  97  99  98  komut  380/-380  yon    +87  (ROTADAN KOPUK)
   +1080 ms SOL      D/C/E/F  97  97  99  98  komut  380/-380  yon    +86  (ROTADAN KOPUK)
   +1093 ms SOL      D/C/E/F  97  98  99  98  komut  380/-380  yon    +87  (ROTADAN KOPUK)
   +1106 ms SOL      D/C/E/F  97  98  99  99  komut  380/-380  yon    +87  (ROTADAN KOPUK)
   +1116 ms SOL      D/C/E/F  98  99  99  99  komut  380/-380  yon    +88  (ROTADAN KOPUK)
   +1126 ms SOL      D/C/E/F 100  99 100 100  komut  380/-380  yon    +88  (ROTADAN KOPUK)
   +1136 ms SOL      D/C/E/F 100 100  96 100  komut  380/-380  yon    +88  (ROTADAN KOPUK)
   +1146 ms SOL      D/C/E/F 100 100  78  54  komut  380/-380  yon    +89  (ROTADAN KOPUK)
   +1158 ms SOL      D/C/E/F 100 100  84  59  komut  380/-380  yon    +89  (ROTADAN KOPUK)
   +1168 ms SOL      D/C/E/F 100 100  83  63  komut  380/-380  yon    +89  (ROTADAN KOPUK)
   +1195 ms SOL_BIT  D/C/E/F 100  82  60  58  komut  540/ 539  yon    +89  (ROTADAN KOPUK)
   +1206 ms T        D/C/E/F  75  94 100 100  komut  407/ 742  yon    +88  (ROTADAN KOPUK)
   +1219 ms T        D/C/E/F  96 100 100 100  komut  527/ 692  yon    +87  (ROTADAN KOPUK)
   +1231 ms T        D/C/E/F  99 100 100 100  komut  550/ 729  yon    +87  (ROTADAN KOPUK)
   +1244 ms T        D/C/E/F 100 100 100 100  komut  533/ 746  yon    +86  (ROTADAN KOPUK)
   +1255 ms T        D/C/E/F 100 100 100 100  komut  547/ 732  yon    +85  (ROTADAN KOPUK)
   +1266 ms T        D/C/E/F 100 100 100 100  komut  558/ 721  yon    +85  (ROTADAN KOPUK)
   +1277 ms T        D/C/E/F 100 100 100 100  komut  554/ 725  yon    +85  (ROTADAN KOPUK)
   +1289 ms T        D/C/E/F 100 100 100 100  komut  565/ 714  yon    +84  (ROTADAN KOPUK)
   +1300 ms T        D/C/E/F 100 100 100 100  komut  537/ 742  yon    +84  (ROTADAN KOPUK)
   +1311 ms T        D/C/E/F 100 100 100 100  komut  488/ 791  yon    +83  (ROTADAN KOPUK)
   +1323 ms T        D/C/E/F 100  99 100 100  komut  439/ 840  yon    +82  (ROTADAN KOPUK)
   +1335 ms T        D/C/E/F 100  99 100  95  komut  391/ 888  yon    +81  (ROTADAN KOPUK)
   +1346 ms T        D/C/E/F 100  97  99  88  komut  342/ 937  yon    +79  (ROTADAN KOPUK)
   +1358 ms T        D/C/E/F  99  96  99  81  komut  358/ 921  yon    +78  (ROTADAN KOPUK)
   +1370 ms T        D/C/E/F  99  95  98  73  komut  367/ 912  yon    +76  (ROTADAN KOPUK)
   +1382 ms T        D/C/E/F  97  93  78  57  komut  434/ 845  yon    +74  (ROTADAN KOPUK)
   +1394 ms T        D/C/E/F  96  91  67  50  komut  524/ 755  yon    +72  (ROTADAN KOPUK)
   +1405 ms T        D/C/E/F  88  58  55  43  komut  501/ 778  yon    +71  (ROTADAN KOPUK)
   +1419 ms T        D/C/E/F  64  39  44  36  komut  487/ 792  yon    +70  (ROTADAN KOPUK)
   +1423 ms SAG_BAS  D/C/E/F  45  39  34  30  komut  640/-1000  yon    +70  (ROTADAN KOPUK)
   +1428 ms SAG_BIT  D/C/E/F  45  25  34  30  komut  620/ 620  yon    +69  (ROTADAN KOPUK)
   +1439 ms K        D/C/E/F  18  15  19  18  komut  620/ 620  yon    +68  (ROTADAN KOPUK)
   +1449 ms K        D/C/E/F   9   9  14  13  komut  620/ 620  yon    +67  (ROTADAN KOPUK)
   +1459 ms K        D/C/E/F   3   8  12  10  komut  620/ 620  yon    +66  (ROTADAN KOPUK)
   +1469 ms K        D/C/E/F   0   7  10   7  komut  620/ 620  yon    +65  (ROTADAN KOPUK)
   +1479 ms K        D/C/E/F   0   8   9   4  komut  620/ 620  yon    +64  (ROTADAN KOPUK)
   +1489 ms K        D/C/E/F   0   7   8   2  komut  620/ 620  yon    +63  (ROTADAN KOPUK)
   +1499 ms K        D/C/E/F   0   5   6   0  komut  620/ 620  yon    +62  (ROTADAN KOPUK)
   +1510 ms K        D/C/E/F   0   3   3   0  komut  620/ 620  yon    +61  (ROTADAN KOPUK)
   +1521 ms K        D/C/E/F   0   2   0   0  komut  620/ 620  yon    +60  (ROTADAN KOPUK)
   +1532 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon    +59  (ROTADAN KOPUK)
   +1542 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon    +58  (ROTADAN KOPUK)
   +1552 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon    +58  (ROTADAN KOPUK)
   +1562 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon    +57  (ROTADAN KOPUK)
   +1572 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon    +56  (ROTADAN KOPUK)
   +1583 ms K        D/C/E/F   0   0   0   0  komut  620/ 620  yon    +56  (ROTADAN KOPUK)
   +1597 ms T        D/C/E/F   0   0   0   0  komut  516/ 763  yon    +55  (ROTADAN KOPUK)
   +1610 ms T        D/C/E/F   0   0   0   0  komut  535/ 744  yon    +54  (ROTADAN KOPUK)
   +1617 ms DUR      D/C/E/F   0   0   0   0  komut    0/   0  yon    +54  (ROTADAN KOPUK)
```

## Kavsaklar
- eleman 27 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 23 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 17 X: robot (hizalamaya gore) buradan GECMEDI
- eleman 13 X: robot (hizalamaya gore) buradan GECMEDI

## Duzlukler (titreme)
Yon tepe-tepe/std: jiroskop salinimi (derece). Salinim/m: yonun sag-sol degisim sayisi. Zikzak: cizginin sensorlerde sag-sol yer degistirmesi. Duzeltme: PD'nin teker farki verdigi orneklerin orani.
eleman | uzunluk | hiz mm/s | yon tepe-tepe / std | salinim/m | zikzak | duzeltme | donus
10 L90C  ->  9 R90C  |  432 |  509 | 22.6 /  6.4 |  9.8 | 2 | 100% | 0
 8 R90C  ->  7 L90C  |  428 |  586 |  3.6 /  1.1 | 10.1 | 1 | 100% | 0

## Donusler
zaman | yon | aci | sure ms | eleman (mesafe) | tur | tetik D/C/E/F
  1.80 | SOL |  +43 |  194 | 10 L90C (-13) | kose | 4/81/98/98
  2.21 | SOL |  +26 |  143 | 10 L90C (+88) | kose | 4/80/96/91
  2.43 | SAG |  -11 |  123 | 10 L90C (+128) | ters_kipirti | 100/100/100/3
  2.79 | SOL |  +21 |  149 | 10 L90C (+128) | kose | 17/99/98/100
  3.01 | SAG |  -12 |  108 | 10 L90C (+152) | ters_kipirti | 95/93/97/0
  3.41 | SOL |  +14 |  110 | 10 L90C (+152) | kose | 30/96/94/96
  3.58 | SAG |  -13 |  130 | 10 L90C (+192) | ters_kipirti | 99/95/97/0
  4.46 | SAG |  -49 |  192 | 9 R90C (-8) | kose | 97/94/97/0
  4.90 | SAG |  -26 |  125 | 9 R90C (+112) | kose | 96/94/97/20
  5.09 | SOL |  +17 |  129 | 8 R90C (-124) | ters_kipirti | 0/97/96/99
  5.32 | SAG |  -13 |  108 | 8 R90C (-124) | kose | 97/97/98/25
  5.81 | SAG |  -42 |  149 | 8 R90C (+0) | kose | 99/99/90/23
  6.03 | SOL |   +9 |  113 | 8 R90C (+84) | ters_kipirti | 8/99/98/97
  6.22 | SAG |  -19 |  140 | 8 R90C (+84) | kose | 99/99/37/10
  6.63 | SAG |  -23 |  116 | 8 R90C (+124) | kose | 99/99/99/27
  6.81 | SOL |  +16 |  141 | 8 R90C (+156) | ters_kipirti | 0/97/94/97
  7.97 | SOL |  +39 |  143 | 7 L90C (+1) | kose | 11/98/97/99
  8.45 | SOL | +101 |  384 | 7 L90C (+112) | kose | 13/97/94/96
  9.47 | SOL |   -3 |  457 | - | kopukken | 97/96/95/97
 10.15 | SAG |   -0 |    5 | - | kopukken | 45/39/34/30

## Numaralı dış sensör dönüşleri
Yarım kalan koşu: 20 tetik, 2 keskin komut. Tam rotada 29 dönüş.

| No | sn | Yön | Dış okuma | Aynı taraftaki iç okuma | r2 türü | Tahmini yer |
| ---: | ---: | --- | ---: | ---: | --- | --- |
| 1 | 1.80 | Sol | 4 | 81 | Yay | S viraj sonu |
| 2 | 2.21 | Sol | 4 | 80 | Yay | S viraj sonu |
| 3 | 2.43 | Sağ | 3 | 100 | Yay | S viraj sonu |
| 4 | 2.79 | Sol | 17 | 99 | Yay | S viraj sonu |
| 5 | 3.01 | Sağ | 0 | 97 | Yay | S viraj sonu |
| 6 | 3.41 | Sol | 30 | 96 | Yay | S viraj sonu |
| 7 | 3.58 | Sağ | 0 | 97 | Yay | S viraj sonu |
| 8 | 4.46 | Sağ | 0 | 97 | Yay | S viraj 2 |
| 9 | 4.90 | Sağ | 20 | 97 | Yay | S viraj 2 |
| 10 | 5.09 | Sol | 0 | 97 | Yay | S viraj 1 |
| 11 | 5.32 | Sağ | 25 | 98 | Yay | S viraj 1 |
| 12 | 5.81 | Sağ | 23 | 90 | Yay | S viraj 1 |
| 13 | 6.03 | Sol | 8 | 99 | Yay | S viraj 1 |
| 14 | 6.22 | Sağ | 10 | 37 | Keskin | S viraj 1 |
| 15 | 6.63 | Sağ | 27 | 99 | Yay | S viraj 1 |
| 16 | 6.81 | Sol | 0 | 97 | Yay | S viraj 1 |
| 17 | 7.97 | Sol | 11 | 98 | Yay | kesikli bölümün alt köşesi |
| 18 | 8.45 | Sol | 13 | 97 | Yay | kesikli bölümün alt köşesi |
| 19 | 9.47 | Sol | 97 | 96 | Yay | Konum belirsiz |
| 20 | 10.15 | Sağ | 30 | 34 | Keskin | Konum belirsiz |

## Dış sensör algılamaları
Ardışık 8–74 arası okumalar tek olayda toplanır. Dönüş eşiği karşılaştırması: 35. Yer saha hizalamasından tahmin edilir.

| Başlangıç (sn) | Bitiş (sn) | Dış sensör | En düşük okuma | Eşik | Tahmini yer | Kaydedilen tepki |
| ---: | ---: | --- | ---: | --- | --- | --- |
| 1.78 | 1.78 | Sağ | 73 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.78 | 1.78 | Sol | 57 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.82 | 1.82 | Sol | 67 | üstü veya eşit | S viraj sonu | Yeni dönüş yok |
| 1.95 | 1.95 | Sol | 34 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 1.98 | 1.98 | Sol | 71 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.20 | 2.20 | Sol | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.24 | 2.25 | Sol | 14 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.43 | 2.43 | Sağ | 42 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.52 | 2.52 | Sağ | 48 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.77 | 2.79 | Sol | 17 | altı | S viraj sonu | 2.79 sn dönüş başladı (okuma 17), 21° / 149 ms |
| 2.84 | 2.84 | Sol | 35 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 2.90 | 2.90 | Sol | 56 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.00 | 3.00 | Sağ | 40 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.08 | 3.08 | Sağ | 44 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.23 | 3.25 | Sol | 57 | üstü veya eşit | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.39 | 3.43 | Sol | 10 | altı | S viraj sonu | 3.41 sn dönüş başladı (okuma 30), 14° / 110 ms |
| 3.48 | 3.48 | Sol | 10 | altı | sağ alt yuvarlak köşe ile S viraj 2 arası | Yeni dönüş yok |
| 3.58 | 3.58 | Sağ | 34 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.60 | 3.64 | Sağ | 16 | altı | S viraj sonu sonrası | Yeni dönüş yok |
| 3.68 | 3.68 | Sağ | 58 | üstü veya eşit | S viraj sonu sonrası | Yeni dönüş yok |
| 4.45 | 4.45 | Sağ | 45 | üstü veya eşit | S viraj 2 | Yeni dönüş yok |
| 4.61 | 4.61 | Sağ | 25 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.63 | 4.64 | Sağ | 20 | altı | S viraj sonu ile S viraj 1 arası | Yeni dönüş yok |
| 4.89 | 4.90 | Sağ | 20 | altı | S viraj 2 | 4.90 sn dönüş başladı (okuma 20), 26° / 125 ms |
| 4.95 | 4.95 | Sağ | 26 | altı | S viraj 1 | Yeni dönüş yok |
| 5.08 | 5.08 | Sol | 42 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.10 | 5.12 | Sol | 11 | altı | S viraj 1 | Yeni dönüş yok |
| 5.16 | 5.16 | Sol | 51 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.18 | 5.18 | Sol | 72 | üstü veya eşit | S viraj 1 | Yeni dönüş yok |
| 5.32 | 5.32 | Sağ | 25 | altı | S viraj 1 | 5.32 sn dönüş başladı (okuma 25), 13° / 108 ms |
| 5.37 | 5.38 | Sağ | 15 | altı | S viraj 1 | Yeni dönüş yok |
| 5.81 | 5.81 | Sağ | 23 | altı | S viraj 1 | 5.81 sn dönüş başladı (okuma 23), 42° / 149 ms |
| 5.84 | 5.84 | Sağ | 60 | üstü veya eşit | S viraj 2 sonrası | Yeni dönüş yok |
| 5.91 | 5.91 | Sağ | 31 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 5.94 | 5.95 | Sağ | 34 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.01 | 6.03 | Sol | 8 | altı | S viraj 1 | 6.03 sn dönüş başladı (okuma 8), 9° / 113 ms |
| 6.11 | 6.12 | Sol | 17 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.21 | 6.22 | Sağ | 10 | altı | S viraj 1 | 6.22 sn dönüş başladı (okuma 10), 19° / 140 ms |
| 6.32 | 6.32 | Sağ | 8 | altı | S viraj 2 sonrası | Yeni dönüş yok |
| 6.61 | 6.63 | Sağ | 27 | altı | S viraj 1 | 6.63 sn dönüş başladı (okuma 27), 23° / 116 ms |
| 6.70 | 6.70 | Sağ | 11 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.79 | 6.79 | Sol | 58 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.82 | 6.82 | Sol | 62 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.90 | 6.90 | Sol | 10 | altı | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 6.93 | 6.93 | Sol | 64 | üstü veya eşit | S viraj 2 ile kesikli bölümün alt köşesi arası | Yeni dönüş yok |
| 7.96 | 7.97 | Sol | 11 | altı | kesikli bölümün alt köşesi | 7.97 sn dönüş başladı (okuma 11), 39° / 143 ms |
| 8.00 | 8.00 | Sol | 32 | altı | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.09 | 8.09 | Sol | 42 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.20 | 8.27 | Sağ | 37 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 8.44 | 8.45 | Sol | 13 | altı | kesikli bölümün alt köşesi | 8.45 sn dönüş başladı (okuma 13), 101° / 384 ms |
| 8.49 | 8.50 | Sol | 37 | üstü veya eşit | S viraj 1 ile kesikli bölüm arası | Yeni dönüş yok |
| 9.62 | 9.66 | Sağ | 46 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 9.88 | 9.93 | Sağ | 54 | üstü veya eşit | Konum belirsiz | Yeni dönüş yok |
| 10.10 | 10.19 | Sağ | 10 | altı | Konum belirsiz | 10.15 sn dönüş başladı (okuma 30), 0° / 5 ms |
| 10.15 | 10.18 | Sol | 9 | altı | Konum belirsiz | Kavşak |

## Eleman gecis zamanlari (sensor dizisi eleman basina vardiginda, sn)
10 L90C 1.8, 9 R90C 4.5, 8 R90C 5.8, 7 L90C 8.0

Gorseller:
- docs/analiz/pyb3_v21_kosu1/2026-11-26-pyb3-v21-kosu1_kart.png
- docs/analiz/pyb3_v21_kosu1/2026-11-26-pyb3-v21-kosu1_donusler.png
- docs/analiz/pyb3_v21_kosu1/2026-11-26-pyb3-v21-kosu1_genel.png
- docs/analiz/pyb3_v21_kosu1/2026-11-26-pyb3-v21-kosu1_yon.png
- docs/analiz/pyb3_v21_kosu1/2026-11-26-pyb3-v21-kosu1_olay1.png
- docs/analiz/pyb3_v21_kosu1/2026-11-26-pyb3-v21-kosu1_olay2.png
